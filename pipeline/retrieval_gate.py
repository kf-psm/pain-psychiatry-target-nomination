#!/usr/bin/env python
"""
retrieval_gate.py — 証拠コーパスへの唯一の入口（事前登録 §4-2-2 項目1・2・3・5 / #5=A）

┌─ なぜ「検索の取り締まり」ではなく「入口の一本化」なのか ──────────┐
│ gold 20 標的の根拠文献 18 報 / 53 識別子が証拠コーパスに入ると、        │
│ recall@k は自明に上がる（循環論法）。事前登録 #5 は 2026-10-02 に       │
│ **選択 A（遮断を阻止要件として実装）** で確定した。                     │
│                                                                        │
│ 取得層の実体は Claude Science の `literature-review` スキル            │
│ （`kernel.py` の `search_openalex` / `crossref_lookup` /               │
│ `expand_citations`）だが、**ここに手を入れてはならない**：              │
│   `~/.claude-science/runtime/<version>/skills/` は**アップグレードで     │
│   削除される**（2026-10-09 実測：8 月に導入した 0.1.41 のディレクトリは │
│   既に存在せず、`0.1.60-release` の 1 世代のみ）。                      │
│   `orgs/<uuid>/skills/` も同期で上書きされる（同日 10-08 付で更新）。   │
│ パッチもバージョン固定の import も、**次の更新で黙って壊れる**。        │
│                                                                        │
│ そこで遮断を **データフローの側**で成立させる：                         │
│   **証拠コーパスに入れるのは本モジュールを通ったレコードだけ**とし、    │
│   スコアリングは `out/corpus_records.jsonl` のみを読む。                │
│   エージェントが `web_search` や MCP で何を見つけても、                 │
│   **ゲートを通っていない文献はコーパスに存在しない＝スコアに入りえない**。│
│   指示の遵守ではなく、**データの到達可能性**で保証される。              │
└────────────────────────────────────────────────────────┘

本モジュールが保証すること（しないことも明記する）:
  ✅ deny-list の 53 識別子は検索段・全文取得段の両方で遮断される
  ✅ 通過した全レコードに `_gate` 証印が付き、`assert_gated()` で事後検証できる
  ✅ 遮断は `out/denylist_blocks.jsonl`、取得は `out/retrieved_manifest.jsonl` に全件残る
  ✅ 全文取得段で記録（record）を渡すと、その記録の全識別子（PMID・PMCID・DOI）で照合する（1.1）
  ✅ `summary` の `*_cumulative` はログの行数から数えた累計（1.1。`*_this_process` は 1 回の実行分）
  ✅ deny-list が読めない・識別子が 0 件なら **即座に例外**（fail closed。
     「遮断リストが空のまま全通し」という最悪の静かな失敗を起こさない）
  ❌ エージェントが本ゲートを通さずに文献を**読むこと自体**は防げない
     （`web_search` は別プロセスであり、本モジュールの外にある）。
     → その経路はコーパスに入らないので**スコアには影響しない**。
       それでも混入の検出は `eval/audit_gold_contamination.py`（§4-7）が担う。
     **この限界は登録本文に明記する。**

正規化は `eval/denylist_filter.py` から import する。**複製してはならない**
（同モジュールの警告どおり、2 実装が並存すると片方だけ通り抜ける穴になる）。

使い方（Python）:
    from retrieval_gate import RetrievalGate
    gate = RetrievalGate()
    kept = gate.ingest_search(api_records, caller="ws_d.search_openalex", query=q)
    if gate.ingest_fulltext(doi, url, caller="ws_d.fetch"):
        text = fetch(url)

使い方（CLI。エージェントが毎回 Python を書かずに通せるように）:
    cat hits.json | python pipeline/retrieval_gate.py ingest-search \
        --caller litreview.search_openalex --query "airway inflammation atopic dermatitis" > kept.json
    python pipeline/retrieval_gate.py check-fulltext --identifier 10.1/x --url U \
        --caller litreview.fetch        # 通過なら exit 0 / 遮断なら exit 3
    python pipeline/retrieval_gate.py summary
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

GATE_VERSION = "retrieval_gate/1.1"
# 1.1（2026-10-21）：① summary に**ログファイルから数えた累計**を出す（1.0 の n_blocked / n_recorded は
#   1 回の実行の中だけの数で、試走のエージェントが累計と取り違えかけた）
#   ② 全文取得段で、record を渡されたら**その記録が持つ全識別子**（PMID・PMCID・DOI）も照合する
#   （1.0 は渡された identifier 1 つと URL しか照合せず、PMCID で通すと同じ論文の DOI が遮断リストに
#   あっても通過しえた）。1.0 の証印を持つ既存レコードも assert_gated は受け付ける（接頭辞で判定）。
#   ③ verify-corpus が、証印に加えて**全レコードの識別子を遮断リストと照合し直す**（遮断リストの論文が
#   コーパスに 1 件も無いことの、検問所とは独立した事後確認。汚染監査で文献由来のファイルを名前の監査から
#   外す代わりの機械的検査。2026-10-21 PI 確定）。

# repo ルート = このファイルの 1 つ上。eval/ を import 可能にする
REPO_ROOT = Path(__file__).resolve().parent.parent
EVAL_DIR = REPO_ROOT / "eval"
if str(EVAL_DIR) not in sys.path:
    sys.path.insert(0, str(EVAL_DIR))

try:
    from denylist_filter import DenylistFilter, detect_and_normalize, normalize
except ImportError as e:  # fail closed：静かに素通りさせない
    raise ImportError(
        f"遮断モジュールを import できません: {e}\n"
        f"  期待した場所: {EVAL_DIR / 'denylist_filter.py'}\n"
        "正規化規則は eval/denylist_filter.py が唯一の実装である（複製禁止）。"
        "見つからない場合は**実行を中止する**。素通りさせてはならない。"
    ) from e

DEFAULT_DENYLIST = EVAL_DIR / "denylist_gold_sources.txt"
DEFAULT_OUT = REPO_ROOT / "out"
CORPUS_NAME = "corpus_records.jsonl"


class GateError(RuntimeError):
    """ゲートが安全に動作できない状態（fail closed のための例外）。"""


class RetrievalGate:
    """証拠コーパスへの唯一の入口。`DenylistFilter` を包み、通過分に証印を付す。"""

    def __init__(self, denylist_path: Path | str = DEFAULT_DENYLIST,
                 out_dir: Path | str = DEFAULT_OUT,
                 corpus_name: str = CORPUS_NAME) -> None:
        denylist_path = Path(denylist_path)
        if not denylist_path.is_file():
            raise GateError(
                f"deny-list が見つかりません: {denylist_path}\n"
                "**遮断リスト無しでの取得は認めない**（事前登録 #5=A）。"
            )
        self.flt = DenylistFilter(denylist_path, out_dir=out_dir)
        if len(self.flt.blocked) == 0:
            raise GateError(
                f"deny-list から識別子を 1 件も読み取れませんでした: {denylist_path}\n"
                "書式が壊れている可能性がある。**空の遮断リストで全通しにしてはならない。**"
            )
        self.out_dir = Path(out_dir)
        self.corpus_path = self.out_dir / corpus_name
        self.n_ingested = 0

    # ---------------------------------------------------------------- 内部

    @staticmethod
    def _now() -> str:
        return datetime.now(timezone.utc).isoformat(timespec="seconds")

    def _stamp(self, rec: Any, caller: str, stage: str, query: str = "") -> dict:
        """通過したレコードにゲートの証印を付す（事後検証 `assert_gated` の根拠）。"""
        out = dict(rec) if isinstance(rec, dict) else {"raw": rec}
        out["_gate"] = {
            "gate": GATE_VERSION,
            "stage": stage,
            "caller": caller,
            "query": query,
            "ts": self._now(),
            "n_denylist": len(self.flt.blocked),
        }
        return out

    def _append_corpus(self, rec: dict) -> None:
        # LF 固定。CRLF はハッシュ照合と行単位パースを壊す（eval 側と同じ規約）
        self.out_dir.mkdir(parents=True, exist_ok=True)
        with open(self.corpus_path, "ab") as f:
            f.write((json.dumps(rec, ensure_ascii=False) + "\n").encode("utf-8"))

    # ---------------------------------------------------------------- 公開

    def ingest_search(self, records: Iterable[Any], caller: str,
                      query: str = "") -> list[dict]:
        """検索段。deny-list に当たるものを落とし、**通過分のみをコーパスへ書く**。"""
        kept = self.flt.filter_search_results(records, caller=caller, query=query)
        stamped = [self._stamp(r, caller, "search", query) for r in kept]
        for r in stamped:
            self._append_corpus(r)
            self.n_ingested += 1
        return stamped

    def ingest_fulltext(self, identifier: str | None, url: str = "",
                        caller: str = "", record: Any = None,
                        add_to_corpus: bool = True) -> bool:
        """全文取得段。通過したら取得マニフェストへ記録し True を返す。

        **取得の直前に呼ぶ**こと（検索段を経由しない直接取得・リダイレクト先での
        取り違えを拾うため。事前登録 §4-2-2 項目1(ii)）。

        record を渡すと、その記録が持つ全識別子でも照合する（1.1）。
        add_to_corpus=False なら照合だけに使い、コーパスへは書かない
        （検索段で既にコーパスに入っている記録を全文取得するとき。二重に入れない）。
        """
        if not self.flt.allow_fulltext(identifier, url, caller=caller):
            return False
        if record is not None:
            # 記録が持つ全識別子で照合する（1.1）。identifier と別の識別子だけが遮断リストに
            # 載っている場合を塞ぐ。遮断ログの書式は検索段と同じ（stage は fulltext）
            hit = self.flt._match(self.flt._candidates(record))
            if hit:
                self.flt._log_block(*hit, stage="fulltext", caller=caller,
                                    query_or_url=url or (identifier or ""))
                return False
        self.flt.record_retrieval(identifier, url, stage="fulltext", caller=caller)
        if record is not None and add_to_corpus:
            self._append_corpus(self._stamp(record, caller, "fulltext"))
            self.n_ingested += 1
        return True

    def summary(self) -> dict[str, Any]:
        """監査用の件数。**累計はログファイルの行数から数える**（1.1）。

        `*_this_process` は、この Python プロセスの中で数えた数（CLI なら 1 回の実行分）であり、
        累計ではない。報告には `*_cumulative` を使う。
        """
        s = dict(self.flt.summary())
        s["n_blocked_this_process"] = s.pop("n_blocked")
        s["n_recorded_this_process"] = s.pop("n_recorded")
        s.update({
            "gate": GATE_VERSION,
            "denylist_path": str(self.flt.denylist_path),
            "n_denylist_identifiers": len(self.flt.blocked),
            "corpus_path": str(self.corpus_path),
            "n_ingested_this_process": self.n_ingested,
            "n_corpus_lines": _count_lines(self.corpus_path),
            "n_blocked_cumulative": _count_lines(self.flt.blocks_path),
            "n_retrieved_cumulative": _count_lines(self.flt.manifest_path),
            "note": "*_cumulative = lines in the log files (all runs so far); "
                    "*_this_process = this run only. Report the cumulative counts.",
        })
        return s


def _count_lines(path: Path) -> int:
    """空行を除いた行数（ログ・コーパスは 1 行 1 レコード）。"""
    p = Path(path)
    if not p.exists():
        return 0
    with open(p, "rb") as f:
        return sum(1 for ln in f if ln.strip())


# -------------------------------------------------------- コーパス側の検証

def load_corpus(corpus_path: Path | str = DEFAULT_OUT / CORPUS_NAME) -> list[dict]:
    """証拠コーパスを読む。**スコアリングはこの関数以外から文献を読まない。**"""
    p = Path(corpus_path)
    if not p.exists():
        return []
    return [json.loads(ln) for ln in p.read_text(encoding="utf-8").splitlines() if ln.strip()]


def assert_gated(records: Iterable[Any]) -> int:
    """全レコードがゲートを通っていることを検証する（通っていなければ例外）。

    これが**データフローによる保証を検査可能にしている部分**である。
    スコアリングの冒頭で呼ぶことを前提とする。
    """
    n = 0
    for i, r in enumerate(records):
        g = r.get("_gate") if isinstance(r, dict) else None
        if not isinstance(g, dict) or not str(g.get("gate", "")).startswith("retrieval_gate/"):
            raise GateError(
                f"ゲートを通っていないレコードがコーパスに混在しています（index={i}）。\n"
                "**証拠コーパスに入れるのは retrieval_gate 経由のレコードのみ**という"
                "規約が破られている。原因を特定するまで解析を進めてはならない。"
            )
        n += 1
    return n


def denylist_hits(records: Iterable[Any], flt: "DenylistFilter") -> list[dict]:
    """コーパスの各レコードの識別子・URL を遮断リストと照合し直し、当たったものを返す。

    検問所は取り込みのときに照合しているので、正常なら必ず 0 件になる。0 件でなければ、
    検問所を迂回した混入か、遮断リストが取り込み後に変わったことを意味する。
    """
    hits = []
    for i, r in enumerate(records):
        cand = flt._candidates({k: v for k, v in r.items() if k != "_gate"} if isinstance(r, dict) else r)
        m = flt._match(cand)
        if m:
            hits.append({"index": i, "matched_identifier": m[0], "identifier_type": m[1]})
    return hits


# ------------------------------------------------------------------- CLI

def _read_records(path: str | None) -> list[Any]:
    raw = Path(path).read_text(encoding="utf-8") if path else sys.stdin.read()
    data = json.loads(raw)
    if isinstance(data, dict):
        for k in ("results", "records", "items", "data", "hits"):
            if isinstance(data.get(k), list):
                return data[k]
        return [data]
    if not isinstance(data, list):
        raise GateError(f"JSON 配列またはオブジェクトを期待しました: {type(data).__name__}")
    return data


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--denylist", default=str(DEFAULT_DENYLIST))
    ap.add_argument("--out-dir", default=str(DEFAULT_OUT))
    sub = ap.add_subparsers(dest="cmd", required=True)

    s1 = sub.add_parser("ingest-search", help="検索結果を遮断フィルタに通しコーパスへ入れる")
    s1.add_argument("--caller", required=True)
    s1.add_argument("--query", default="")
    s1.add_argument("--in", dest="infile", default=None, help="省略時は標準入力")

    s2 = sub.add_parser("check-fulltext", help="全文取得の可否を判定（exit 0=許可 / 3=遮断）")
    s2.add_argument("--identifier", default=None)
    s2.add_argument("--url", default="")
    s2.add_argument("--caller", required=True)

    s3 = sub.add_parser("summary", help="遮断・取得・コーパスの件数を表示（*_cumulative が累計）")
    s4 = sub.add_parser("verify-corpus", help="コーパス全件が証印を持ち、遮断リストの論文を含まないことを検証"
                                              "（exit 0=合格 / 4=遮断リストに当たるレコードあり）")

    a = ap.parse_args(argv)
    gate = RetrievalGate(a.denylist, a.out_dir)

    if a.cmd == "ingest-search":
        recs = _read_records(a.infile)
        kept = gate.ingest_search(recs, caller=a.caller, query=a.query)
        json.dump(kept, sys.stdout, ensure_ascii=False, indent=2)
        sys.stdout.write("\n")
        print(f"[gate] 入力 {len(recs)} 件 → 通過 {len(kept)} 件 / "
              f"遮断 {len(recs) - len(kept)} 件", file=sys.stderr)
        return 0

    if a.cmd == "check-fulltext":
        ok = gate.ingest_fulltext(a.identifier, a.url, caller=a.caller)
        print("ALLOW" if ok else "BLOCK")
        return 0 if ok else 3

    if a.cmd == "summary":
        json.dump(gate.summary(), sys.stdout, ensure_ascii=False, indent=2)
        sys.stdout.write("\n")
        return 0

    if a.cmd == "verify-corpus":
        corpus = load_corpus(gate.corpus_path)
        n = assert_gated(corpus)
        hits = denylist_hits(corpus, gate.flt)
        print(json.dumps({"n_records": n, "all_stamped": True,
                          "n_denylist_hits": len(hits), "hits": hits,
                          "denylist_identifiers": len(gate.flt.blocked)}, ensure_ascii=False, indent=2))
        if hits:
            print(f"✗ コーパスに遮断リストの論文が {len(hits)} 件ある。**解析を進めない**", file=sys.stderr)
            return 4
        print(f"OK: コーパス {n} 件すべてが証印を持ち、遮断リストの論文は 0 件")
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
