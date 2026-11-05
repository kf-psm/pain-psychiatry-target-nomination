#!/usr/bin/env python
"""
l1_claim_filter_sensitivity.py — 文献層（L1）の登録外の追加解析 2 つのための、主張の表のフィルタ

┌─ 位置づけ（登録外・探索的）──────────────────────────────────────┐
│ 文献層の読み（Claude Science・2026-10-30〜11-04）の途中で、読み手の判断が   │
│ 2 か所で割れていることが分かった。主解析は登録どおり、読み終えた表のままで  │
│ 計算する（行は書き換えない）。そのうえで、割れの影響の大きさを示すために、  │
│ 次の 2 つの規則を **L1 の点を一度も計算していない時点で** 定めた           │
│ （PI のノート「登録後の逸脱と出来事の記録」#19・#20）。このスクリプトは、   │
│ その規則を機械的に当てはめるだけで、判断を足さない。                       │
│                                                                          │
│   same_sentence_both_sides（#19・2026-11-04 19:43 JST に規則を確定）       │
│     （論文, 遺伝子）ごとに、支持 accept の行が疼痛側と精神側の両方にあり、  │
│     そのすべてが観察の所見（evidence_type = observational）で、疼痛側の     │
│     引用文の集合と精神側の引用文の集合が同じもの（同じ文を両側に使ったもの）│
│     → その（論文, 遺伝子）の支持 accept の行をすべて数えない。反証は変えない│
│                                                                          │
│   negative_with_same_side_support（#20・2026-11-04 21:00 JST に規則を確定） │
│     反証 accept の行のうち、同じ論文・同じ遺伝子・同じ側に支持 accept の行  │
│     があるもの → 数えない。支持は変えない                                  │
│                                                                          │
│ 「数えない」は、行を消さずに verdict を reject にし、理由の先頭に印を付けて │
│ 表す（行の数・並びを変えないので、どの行を変えたかを後から突き合わせられる）│
└──────────────────────────────────────────────────────────┘

比べ方:
  遺伝子 … gene 列の前後の空白を除いて大文字にしたもの（layer_L1_literature.py の照合と同じく
            大文字・小文字を区別しない。マウス Bdnf とヒト BDNF は同じ遺伝子として扱われる）
  引用文 … quote 列の前後の空白を除いたもの
  論文   … pmid 列

使い方（WS・登録後。主解析の out/ と版ログ out/ranking_versions.jsonl には書かない）:
  python eval/l1_claim_filter_sensitivity.py count --in-dir /home/fujimoto/claude-science-agent-out/main
      件数だけを表示する（遺伝子名・引用文は表示しない）
  python eval/l1_claim_filter_sensitivity.py make --variant same_sentence_both_sides \\
      --in-dir /home/fujimoto/claude-science-agent-out/main \\
      --out-dir /mnt/ssd_models/claude-science/L1_sensitivity/same_sentence_both_sides
      主張の表だけを書き換えた入力フォルダを作る（ほかのファイルは元へのシンボリックリンク）。
      元のフォルダは読むだけで、何も書かない。
  そのあと（評価の段階 (i) の後、§7-6 の段階 (iii) の 1 回ずつとして）:
      python pipeline/layer_L1_literature.py score --in-dir <out-dir> \\
          --out out/sensitivity/L1_<variant>/layer_L1_literature.csv --seal-dir ... --hcop-mouse ... --hcop-rat ...
      python pipeline/combine_layers.py --out-root out/sensitivity/L1_<variant> \\
          --l1 out/sensitivity/L1_<variant>/layer_L1_literature.csv \\
          --l2 out/layer_L2_pathway.csv --l3 out/layer_L3_expression.csv
      （--out-root を分けるので、版ログは out/sensitivity/L1_<variant>/ranking_versions.jsonl に別に書かれ、
        主解析の版ログ〔凍結する版を決めるもの〕には入らない。out/sensitivity/** は汚染監査の除外範囲）

このスクリプトは遺伝子名・引用文・点数を表示しない。gold_set.csv を開かない。標準ライブラリだけで動く。
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

SCRIPT_VERSION = "l1_claim_filter_sensitivity 1.0 (2026-11-05)"
CLAIMS = "L1_claims.csv"

VARIANTS = {
    "same_sentence_both_sides": {
        "ledger": "#19",
        "rule_fixed_at": "2026-11-04T19:43+09:00",
        "rule": "For each (paper, gene), if accepted support rows exist on both the pain side and the psychiatric side, "
                "all of them are observational, and the set of quotes on the pain side equals the set of quotes on the "
                "psychiatric side, all accepted support rows of that (paper, gene) are not counted. Negatives are unchanged.",
        "mark": "[追加解析 #19（同じ文の観察だけで両側）で数えない] ",
    },
    "negative_with_same_side_support": {
        "ledger": "#20",
        "rule_fixed_at": "2026-11-04T21:00+09:00",
        "rule": "An accepted negative row is not counted if the same paper has an accepted support row for the same gene "
                "on the same side. Support rows are unchanged.",
        "mark": "[追加解析 #20（同じ論文・同じ側の支持がある反証）で数えない] ",
    },
}


def _sha(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def read_claims(path: Path) -> tuple[list[str], list[dict]]:
    with open(path, encoding="utf-8", newline="") as f:
        r = csv.DictReader(f)
        fields = list(r.fieldnames or [])
        rows = list(r)
    need = {"pmid", "gene", "side", "kind", "evidence_type", "quote", "verdict", "reason"}
    if not need <= set(fields):
        raise SystemExit(f"✗ {path.name} に列が足りない: {sorted(need - set(fields))}")
    return fields, rows


def _gkey(row: dict) -> tuple[str, str]:
    return row["pmid"].strip(), row["gene"].strip().upper()


def select_same_sentence_both_sides(rows: list[dict]) -> tuple[set[int], dict]:
    """#19：変える行の番号（rows の添字）と件数。"""
    sup = defaultdict(lambda: {"pain": [], "psych": []})
    for i, r in enumerate(rows):
        if r["verdict"] == "accept" and r["kind"] == "support" and r["side"] in ("pain", "psych"):
            sup[_gkey(r)][r["side"]].append(i)
    hit_rows: set[int] = set()
    n_both = n_hit = 0
    papers = set()
    for key, d in sup.items():
        if not (d["pain"] and d["psych"]):
            continue
        n_both += 1
        idx = d["pain"] + d["psych"]
        if any(rows[i]["evidence_type"] != "observational" for i in idx):
            continue
        if {rows[i]["quote"].strip() for i in d["pain"]} != {rows[i]["quote"].strip() for i in d["psych"]}:
            continue
        n_hit += 1
        papers.add(key[0])
        hit_rows.update(idx)
    return hit_rows, {"n_paper_gene_with_both_side_support": n_both, "n_paper_gene_matched": n_hit,
                      "n_papers_matched": len(papers), "n_rows_changed": len(hit_rows)}


def select_negative_with_same_side_support(rows: list[dict]) -> tuple[set[int], dict]:
    """#20：変える行の番号と件数。"""
    sup_sides = defaultdict(set)
    for r in rows:
        if r["verdict"] == "accept" and r["kind"] == "support":
            sup_sides[_gkey(r)].add(r["side"])
    hit_rows: set[int] = set()
    neg_keys, hit_keys = set(), set()
    for i, r in enumerate(rows):
        if r["verdict"] == "accept" and r["kind"] == "negative":
            k = _gkey(r)
            neg_keys.add(k)
            if r["side"] in sup_sides.get(k, set()):
                hit_rows.add(i)
                hit_keys.add(k)
    return hit_rows, {"n_paper_gene_with_accepted_negative": len(neg_keys), "n_paper_gene_matched": len(hit_keys),
                      "n_papers_matched": len({k[0] for k in hit_keys}), "n_rows_changed": len(hit_rows)}


SELECT = {"same_sentence_both_sides": select_same_sentence_both_sides,
          "negative_with_same_side_support": select_negative_with_same_side_support}


def cmd_count(in_dir: Path) -> dict:
    fields, rows = read_claims(in_dir / CLAIMS)
    out = {"script": SCRIPT_VERSION, "claims_sha256": _sha(in_dir / CLAIMS), "n_claim_rows": len(rows), "variants": {}}
    for v, f in SELECT.items():
        _, counts = f(rows)
        out["variants"][v] = {"ledger": VARIANTS[v]["ledger"], **counts}
    return out


def cmd_make(variant: str, in_dir: Path, out_dir: Path) -> dict:
    in_dir, out_dir = in_dir.resolve(), out_dir.resolve()
    if out_dir == in_dir or in_dir in out_dir.parents:
        raise SystemExit("✗ --out-dir は --in-dir の外に置く（元のフォルダに書かない）")
    if out_dir.exists() and any(out_dir.iterdir()):
        raise SystemExit(f"✗ {out_dir} は空でない（上書きしない。作り直すなら消してから）")
    fields, rows = read_claims(in_dir / CLAIMS)
    hit, counts = SELECT[variant](rows)
    mark = VARIANTS[variant]["mark"]
    out_dir.mkdir(parents=True, exist_ok=True)
    for p in sorted(in_dir.iterdir()):
        if p.name == CLAIMS:
            continue
        os.symlink(p, out_dir / p.name, target_is_directory=p.is_dir())
    new_rows = []
    for i, r in enumerate(rows):
        r = dict(r)
        if i in hit:
            r["verdict"] = "reject"
            r["reason"] = mark + r["reason"]
        new_rows.append(r)
    with open(out_dir / CLAIMS, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(new_rows)
    # 自分で確かめる：行の数・並び・変えた行以外の中身が元と同じ
    _, back = read_claims(out_dir / CLAIMS)
    assert len(back) == len(rows)
    for i, (a, b) in enumerate(zip(rows, back)):
        if i in hit:
            assert b["verdict"] == "reject" and b["reason"] == mark + a["reason"]
            assert {k: a[k] for k in fields if k not in ("verdict", "reason")} == {k: b[k] for k in fields if k not in ("verdict", "reason")}
        else:
            assert a == b
    manifest = {
        "script": SCRIPT_VERSION, "script_sha256": _sha(Path(__file__)),
        "made_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "variant": variant, **{k: VARIANTS[variant][k] for k in ("ledger", "rule_fixed_at", "rule")},
        "in_dir": str(in_dir), "out_dir": str(out_dir),
        "input_claims_sha256": _sha(in_dir / CLAIMS), "output_claims_sha256": _sha(out_dir / CLAIMS),
        "n_claim_rows": len(rows), **counts,
    }
    (out_dir / "_filter_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
                                                   encoding="utf-8", newline="\n")
    return manifest


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("count", help="件数だけを表示する")
    c.add_argument("--in-dir", required=True)
    m = sub.add_parser("make", help="主張の表だけを書き換えた入力フォルダを作る")
    m.add_argument("--variant", required=True, choices=sorted(VARIANTS))
    m.add_argument("--in-dir", required=True)
    m.add_argument("--out-dir", required=True)
    a = ap.parse_args(argv)
    if a.cmd == "count":
        print(json.dumps(cmd_count(Path(a.in_dir)), ensure_ascii=False, indent=2))
    else:
        man = cmd_make(a.variant, Path(a.in_dir), Path(a.out_dir))
        print(json.dumps({k: man[k] for k in man if k not in ("rule",)}, ensure_ascii=False, indent=2))
    print("=== DONE ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
