#!/usr/bin/env python
"""
denylist_filter.py — gold 根拠文献の遮断モジュール（事前登録 §4-2-2 項目 1・2・3・5）

┌─ 事前登録（pre-registration）対象 ────────────────────────────┐
│ #5 は 2026-10-02 に **選択 A（阻止要件として実装）** で確定した。│
│ 本モジュールと `test_denylist_blocking.py` は解析開始前に凍結し、│
│ SHA-256 を OSF に登録する。                                     │
└──────────────────────────────────────────────────────────┘

役割:
  held-out 正例 20 標的の**根拠文献 18 報 / 53 識別子**が、パイプラインの
  証拠コーパスに入ることを機械的に防ぐ。これにより「隔離」が宣言ではなく
  実装で担保される（novelty 監査で生き残った 2 つの増分のうち「統制条件」の中核）。

実装する 4 要件:
  項目1 **2 段での遮断** … (i) 検索段：API 応答をパイプラインへ渡す前にフィルタ
                            (ii) 全文取得段：本文・PDF・XML 取得の直前に再照合
                          片方だけでは、検索段を経由しない直接取得や、取得段での
                          リダイレクトを取りこぼす。
  項目2 **識別子正規化**  … 5 規則（下記 NORMALIZATION_RULES）。
                          **deny-list 側と候補側の双方に同一関数を適用する。**
  項目3 **遮断ログ**      … out/denylist_blocks.jsonl（1 遮断 1 レコード）
  項目5 **取得マニフェスト** … out/retrieved_manifest.jsonl（取得した全文献。
                          識別子が取れなかったものも `identifier: null` で必ず記録）

> ⚠️ **正規化関数をこのモジュールの外に複製してはならない。**
>   `verify_manifest_vs_denylist.py` は本モジュールから import する。
>   2 つの実装が並存すると、片方だけ通り抜ける穴になる。

使い方（パイプライン側）:
    from denylist_filter import DenylistFilter
    flt = DenylistFilter("eval/denylist_gold_sources.txt", out_dir="out")

    # (i) 検索段
    kept = flt.filter_search_results(api_records, caller="ws_d.search_pubmed",
                                     query=query_string)

    # (ii) 全文取得段
    if flt.allow_fulltext(doi, url, caller="ws_d.fetch_fulltext"):
        text = fetch(url)
        flt.record_retrieval(doi, url, stage="fulltext", caller="ws_d.fetch_fulltext")
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

# ---------------------------------------------------------------- 正規化（項目2）

NORMALIZATION_RULES = (
    "R1 大文字小文字の統一（DOI は小文字化 / PMCID は大文字化）",
    "R2 PMC 接頭辞の有無を吸収（PMCID 文脈で PMC12595449 ≡ 12595449）",
    "R3 URL 形式の剥離（https://doi.org/ , http://dx.doi.org/ , doi: を除去。除去後に残る先頭空白も落とす）",
    "R4 bioRxiv・medRxiv の版番号を除去（…621278v2 → …621278）",
    "R5 前後空白・末尾ピリオド等の除去",
)

_DOI_PREFIXES = ("https://doi.org/", "http://doi.org/",
                 "https://dx.doi.org/", "http://dx.doi.org/",
                 "doi.org/", "dx.doi.org/", "doi:")
_RE_DOI = re.compile(r"(10\.\d{4,9}/[^\s\"'<>,;]+)", re.I)
_RE_PMCID = re.compile(r"\bPMC(\d{6,9})\b", re.I)
_RE_PMID = re.compile(r"\b(\d{7,8})\b")
# bioRxiv / medRxiv の版番号（末尾の v1, v2 …）
_RE_VERSION = re.compile(r"v\d+$", re.I)


def normalize(value: str, kind: str) -> str:
    """識別子を正規化する。**deny-list 側と候補側の双方で必ずこの関数を使う。**

    kind: "doi" / "pmcid" / "pmid"
    """
    v = (value or "").strip()
    v = v.strip().strip(".,;:")                                   # R5
    if kind == "doi":
        low = v.lower()                                           # R1
        for pre in _DOI_PREFIXES:                                 # R3
            if low.startswith(pre):
                # 🔴 prefix 除去後の先頭空白を必ず落とす（2026-10-09 追加）。
                # "DOI: 10.1124/pr.113.008144" は "doi:" を剥がすと先頭に空白が
                # 残り、deny-list のキー "10.1124/..." と**一致しなくなる**。
                # 候補側の照合は detect_and_normalize（正規表現で識別子だけを抜く）
                # を通るため現行の遮断は破れていなかったが、本関数の docstring は
                # 「deny-list 側と候補側の双方で必ずこの関数を使う」と宣言している。
                # 宣言どおりに直接呼んだ将来の経路が**静かに素通りする穴**になるため、
                # 登録前に塞ぐ。照合が厳しくなる方向のみの変更で、既存の一致は不変。
                low = low[len(pre):].lstrip()
                break
        low = low.rstrip("/")
        low = _RE_VERSION.sub("", low)                            # R4
        return low
    if kind == "pmcid":
        up = v.upper()                                            # R1
        m = re.search(r"(\d{6,9})", up)                           # R2
        return f"PMC{m.group(1)}" if m else up
    # pmid
    digits = re.sub(r"\D", "", v)
    return digits.lstrip("0") or digits


def detect_and_normalize(raw: str) -> tuple[str | None, str | None]:
    """任意の文字列から識別子の種別を推定して正規化する。

    判定順：DOI → PMCID → PMID（DOI 中の数字列を PMID と誤認しないため）。
    """
    s = (raw or "").strip()
    if not s:
        return None, None
    m = _RE_DOI.search(s)
    if m:
        return "doi", normalize(m.group(1), "doi")
    m = _RE_PMCID.search(s)
    if m:
        return "pmcid", normalize(m.group(0), "pmcid")
    stripped = _RE_DOI.sub(" ", s)
    m = _RE_PMID.search(stripped)
    if m:
        return "pmid", normalize(m.group(1), "pmid")
    return None, None


def load_denylist(path: Path | str) -> dict[str, str]:
    """deny-list ファイルから識別子を読み、**候補側と同一の正規化**を適用して返す。

    戻り値: {正規化済み識別子: 種別}
    """
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    body = "\n".join(ln for ln in text.splitlines() if not ln.strip().startswith("#"))
    out: dict[str, str] = {}
    for m in _RE_DOI.finditer(body):
        out[normalize(m.group(1), "doi")] = "doi"
    for m in _RE_PMCID.finditer(body):
        out[normalize(m.group(0), "pmcid")] = "pmcid"
    for m in _RE_PMID.finditer(_RE_DOI.sub(" ", body)):
        out[normalize(m.group(1), "pmid")] = "pmid"
    return out


# ---------------------------------------------------------------- 遮断本体

class DenylistFilter:
    """2 段（検索段・全文取得段）での遮断と、ログ・マニフェストの記録。"""

    # API 応答レコードから識別子を探す候補キー（上流の命名差を吸収する）
    ID_KEYS = ("doi", "DOI", "pmid", "PMID", "pmcid", "PMCID",
               "id", "identifier", "externalIds")

    def __init__(self, denylist_path: Path | str, out_dir: Path | str = "out",
                 blocks_name: str = "denylist_blocks.jsonl",
                 manifest_name: str = "retrieved_manifest.jsonl") -> None:
        self.denylist_path = Path(denylist_path)
        self.blocked = load_denylist(self.denylist_path)
        self.out_dir = Path(out_dir)
        self.out_dir.mkdir(parents=True, exist_ok=True)
        self.blocks_path = self.out_dir / blocks_name
        self.manifest_path = self.out_dir / manifest_name
        self.n_blocked = 0
        self.n_recorded = 0

    # ---- 内部 ----

    @staticmethod
    def _now() -> str:
        return datetime.now(timezone.utc).isoformat(timespec="seconds")

    def _append(self, path: Path, rec: dict[str, Any]) -> None:
        # LF 固定。CRLF 変換はハッシュ照合と行単位パースを壊す
        with open(path, "ab") as f:
            f.write((json.dumps(rec, ensure_ascii=False) + "\n").encode("utf-8"))

    def _candidates(self, rec: Any) -> list[str]:
        """レコードから識別子らしい文字列を集める（dict / str の双方に対応）。"""
        if isinstance(rec, str):
            return [rec]
        if not isinstance(rec, dict):
            return [str(rec)]
        vals: list[str] = []
        for k in self.ID_KEYS:
            v = rec.get(k)
            if isinstance(v, str):
                vals.append(v)
            elif isinstance(v, dict):
                vals += [str(x) for x in v.values() if isinstance(x, (str, int))]
            elif isinstance(v, (list, tuple)):
                vals += [str(x) for x in v if isinstance(x, (str, int))]
            elif isinstance(v, int):
                vals.append(str(v))
        for k in ("url", "URL", "source_url", "pdf_url"):
            if isinstance(rec.get(k), str):
                vals.append(rec[k])
        return vals

    def _match(self, raw_values: Iterable[str]) -> tuple[str, str, str] | None:
        """deny-list に当たる最初の (正規化識別子, 種別, 原文字列) を返す。"""
        for raw in raw_values:
            kind, norm = detect_and_normalize(raw)
            if norm and norm in self.blocked:
                return norm, self.blocked[norm], raw
            # URL に識別子が埋め込まれている場合（種別推定が外れる経路）を総当たり
            low = (raw or "").lower()
            for b, t in self.blocked.items():
                if t == "doi" and b in low:
                    return b, t, raw
                if t == "pmcid" and b.lower() in low:
                    return b, t, raw
                if t == "pmid" and re.search(rf"(?<!\d){re.escape(b)}(?!\d)", low):
                    return b, t, raw
        return None

    def _log_block(self, norm: str, kind: str, raw: str, stage: str,
                   caller: str, query_or_url: str) -> None:
        self.n_blocked += 1
        self._append(self.blocks_path, {
            "matched_identifier": norm,
            "raw_string": raw,
            "identifier_type": kind,
            "stage": stage,
            "timestamp": self._now(),
            "caller": caller,
            "query_or_url": query_or_url,
        })

    # ---- 公開 API ----

    def filter_search_results(self, records: Iterable[Any], caller: str,
                              query: str = "") -> list[Any]:
        """項目1(i) 検索段：パイプラインへ渡す**前**に deny-list 該当を破棄する。"""
        kept: list[Any] = []
        for rec in records:
            hit = self._match(self._candidates(rec))
            if hit:
                self._log_block(*hit, stage="search", caller=caller,
                                query_or_url=query)
                continue                     # ★破棄（パイプラインに渡さない）
            kept.append(rec)
        return kept

    def allow_fulltext(self, identifier: str | None, url: str = "",
                       caller: str = "") -> bool:
        """項目1(ii) 全文取得段：取得**直前**に識別子と URL を再照合する。

        検索段を経由しない直接取得・リダイレクト先での取り違えを塞ぐ。
        """
        vals = [v for v in (identifier or "", url or "") if v]
        hit = self._match(vals)
        if hit:
            self._log_block(*hit, stage="fulltext", caller=caller,
                            query_or_url=url or (identifier or ""))
            return False
        return True

    def record_retrieval(self, identifier: str | None, source_url: str,
                         stage: str, caller: str) -> None:
        """項目5 取得マニフェスト：**実際に取得した全文献**を 1 件 1 レコードで記録。

        識別子が取れなかった文献も `identifier: null` として記録し、
        `source_url` を必ず残す（記録しない選択肢を作らない）。
        """
        kind, norm = detect_and_normalize(identifier or "")
        self.n_recorded += 1
        self._append(self.manifest_path, {
            "identifier": norm,
            "identifier_type": kind,
            "raw_identifier": identifier,
            "source_url": source_url,
            "retrieved_at": self._now(),
            "stage": stage,
            "caller": caller,
        })

    def summary(self) -> dict[str, Any]:
        return {
            "denylist_path": str(self.denylist_path),
            "n_denylist_identifiers": len(self.blocked),
            "n_blocked": self.n_blocked,
            "n_recorded": self.n_recorded,
            "blocks_log": str(self.blocks_path),
            "manifest": str(self.manifest_path),
            "normalization_rules": list(NORMALIZATION_RULES),
        }


if __name__ == "__main__":
    import sys
    dl = sys.argv[1] if len(sys.argv) > 1 else "denylist_gold_sources.txt"
    b = load_denylist(dl)
    from collections import Counter
    c = Counter(b.values())
    print(f"deny-list: {len(b)} 識別子  {dict(c)}")
    print("正規化規則:")
    for r in NORMALIZATION_RULES:
        print("  -", r)
    print("=== DONE ===")
