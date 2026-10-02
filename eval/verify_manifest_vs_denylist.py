#!/usr/bin/env python
"""
verify_manifest_vs_denylist.py — 取得マニフェスト × deny-list の突合検証（§4-2-3）

目的:
  パイプラインが実際に取得した文献（`out/retrieved_manifest.jsonl`）に、
  gold set の根拠文献（deny-list）が 1 件も含まれていないことを検証する。
  遮断ログは「捕まえたもの」しか示せず、**発火しなかった漏れは不可視**であるため、
  取得側から逆向きに検証する必要がある。

★v1.5 で追加した URL レベル照合（査読指摘）:
  マニフェストは `identifier: null`（識別子が取れなかった取得）を許容する。
  識別子ベースの積集合はこの null 群に及ばず、**出版社ミラー URL や
  OpenAlex/Semantic Scholar 内部 ID 経由の取得**——まさに識別子が取れにくい経路——が
  検証の外に置かれてしまう。「積集合 0 件」という逐語報告が、null 比率が高ければ
  実質的に無内容になる。そこで deny-list 識別子を **`source_url` に対しても
  部分一致照合**し、ヒットを積集合に計上する。

マニフェスト形式（1行1JSON / JSONL）:
  {"identifier": "PMID:12345678", "source_url": "https://...", "retrieved_at": "..."}
  identifier は null 可。source_url は**必須**（null 群の唯一の検証手段のため）。

必須出力（Methods に記載する）:
  - n_retrieved / n_null_identifier / **null 比率**
  - 識別子照合による積集合件数
  - URL 照合による積集合件数
  - 合計の積集合件数（0 でなければ**汚染**）

使い方:
  python verify_manifest_vs_denylist.py \
      --manifest out/retrieved_manifest.jsonl \
      --denylist denylist_gold_sources.txt \
      --out out/manifest_verification.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

# deny-list ファイルから識別子を拾う正規表現
RE_PMID = re.compile(r"\b(?:PMID:?\s*)?(\d{7,8})\b", re.I)
RE_PMCID = re.compile(r"\b(PMC\d{6,9})\b", re.I)
RE_DOI = re.compile(r"\b(10\.\d{4,9}/[^\s\"'<>,;]+)", re.I)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


# ★v1.9：正規化は denylist_filter に一本化した（事前登録 §4-2-2 項目 2 は
# 「deny-list 側と候補側の双方に**同一関数**を適用する」ことを要求している）。
# 旧実装はここに独自の normalize を持ち、しかも 5 規則のうち 3 つ
# （bioRxiv 版番号の除去・PMC 接頭辞の吸収・dx.doi.org の剥離）が欠落していた。
# 2 つの実装が並存すると、片方だけ通り抜ける穴になる。
sys.path.insert(0, str(Path(__file__).resolve().parent))
from denylist_filter import normalize as _nf_normalize        # noqa: E402
from denylist_filter import detect_and_normalize              # noqa: E402,F401


def normalize(kind: str, value: str) -> str:
    """denylist_filter.normalize への委譲（引数順は後方互換のため維持）。"""
    return _nf_normalize(value, kind)


def load_denylist(path: Path) -> dict[str, set[str]]:
    text = path.read_text(encoding="utf-8", errors="replace")
    body = "\n".join(ln for ln in text.splitlines() if not ln.strip().startswith("#"))
    dois = {normalize("doi", d) for d in RE_DOI.findall(body)}
    pmcids = {normalize("pmcid", p) for p in RE_PMCID.findall(body)}
    # DOI 中の数字列を PMID と誤認しないよう、DOI 部分を除去してから PMID を拾う
    stripped = RE_DOI.sub(" ", body)
    pmids = {normalize("pmid", p) for p in RE_PMID.findall(stripped)}
    return {"doi": dois, "pmcid": pmcids, "pmid": pmids}


def parse_identifier(raw: str) -> tuple[str, str] | None:
    """"PMID:123" / "PMC123" / "10.xxxx/yyy" を (種別, 正規化値) に。"""
    s = raw.strip()
    if not s:
        return None
    m = RE_DOI.search(s)
    if m:
        return "doi", normalize("doi", m.group(1))
    m = RE_PMCID.search(s)
    if m:
        return "pmcid", normalize("pmcid", m.group(1))
    m = RE_PMID.search(s)
    if m:
        return "pmid", normalize("pmid", m.group(1))
    return None


def url_hits(url: str, deny: dict[str, set[str]]) -> list[str]:
    """URL 文字列に deny-list 識別子が現れるかの部分一致照合（null 群の検証）。"""
    if not url:
        return []
    low = url.lower()
    hits = []
    for d in deny["doi"]:
        if d in low:
            hits.append(f"doi:{d}")
    for p in deny["pmcid"]:
        if p.lower() in low:
            hits.append(f"pmcid:{p}")
    for p in deny["pmid"]:
        # 数字の偶然一致を避けるため、区切り文字に挟まれた形のみを採る
        if re.search(rf"(?<!\d){re.escape(p)}(?!\d)", low):
            hits.append(f"pmid:{p}")
    return hits


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", type=Path, required=True)
    ap.add_argument("--denylist", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()

    deny = load_denylist(a.denylist)
    n_deny = sum(len(v) for v in deny.values())

    n_retrieved = n_null = n_no_url = 0
    id_hits: list[dict] = []
    url_only_hits: list[dict] = []

    with open(a.manifest, encoding="utf-8") as f:
        for line_no, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            n_retrieved += 1
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                print(f"⚠ {a.manifest}:{line_no} JSON として読めない行", file=sys.stderr)
                continue
            ident, url = rec.get("identifier"), rec.get("source_url") or ""
            if not url:
                n_no_url += 1

            matched = False
            if ident:
                parsed = parse_identifier(str(ident))
                if parsed and parsed[1] in deny[parsed[0]]:
                    id_hits.append({"line": line_no, "identifier": ident,
                                    "matched": f"{parsed[0]}:{parsed[1]}",
                                    "source_url": url})
                    matched = True
            else:
                n_null += 1

            if not matched:                       # 識別子で捕まらなかったものを URL で照合
                uh = url_hits(url, deny)
                if uh:
                    url_only_hits.append({"line": line_no, "identifier": ident,
                                          "source_url": url, "matched": uh})

    total = len(id_hits) + len(url_only_hits)
    null_ratio = (n_null / n_retrieved) if n_retrieved else None

    report = {
        "provenance": {
            "manifest": str(a.manifest), "manifest_sha256": sha256_file(a.manifest),
            "denylist": str(a.denylist), "denylist_sha256": sha256_file(a.denylist),
            "code_sha256": sha256_file(Path(__file__)),
            "n_denylist_identifiers": n_deny,
        },
        "counts": {
            "n_retrieved": n_retrieved,
            "n_null_identifier": n_null,
            "null_identifier_ratio": null_ratio,     # ★必須出力（Methods 記載義務）
            "n_missing_source_url": n_no_url,
            "n_intersection_by_identifier": len(id_hits),
            "n_intersection_by_url": len(url_only_hits),
            "n_intersection_total": total,
        },
        "hits_by_identifier": id_hits,
        "hits_by_url_only": url_only_hits,
        "clean": total == 0,
    }
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(report, indent=2, ensure_ascii=False))

    c = report["counts"]
    print(f"retrieved={c['n_retrieved']}  null_id={c['n_null_identifier']}"
          f" ({(null_ratio or 0):.1%})  no_url={c['n_missing_source_url']}")
    print(f"intersection: identifier={c['n_intersection_by_identifier']}"
          f"  url-only={c['n_intersection_by_url']}"
          f"  total={c['n_intersection_total']}")
    if total:
        print("\n✗ deny-list 文献が取得されている（＝汚染）。§12 に逸脱として記録すること")
        for h in (id_hits + url_only_hits)[:10]:
            print(f"   line {h['line']}: {h.get('matched')}  {h.get('source_url','')[:90]}")
    else:
        print(f"\n✓ 積集合 0 件。ただし null 識別子 {n_null} 件は URL 照合のみで検証した"
              f"（比率 {(null_ratio or 0):.1%}）— この限界を Methods に明記すること")
    print(f"-> {a.out}")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
