#!/usr/bin/env python
"""
l1_range_decomposition.py — 文献層の読みの違いを、読む順番の範囲で 2 つに分けて数える（正解リストは使わない・評価の回数に数えない）

直観：主解析の読み手は、1〜811 番目を依頼の文を明確化しながら（v1→v14）読み、812〜1,001 番目を最後の版（v15）で読んだ。
再実行 3 本（と Fable）は最初から v15 で読んだ。したがって
  812〜1,001 番目での主解析と再実行の違い ＝ 同じ規則で読んだときの読み手の揺れ
  1〜811 番目での違い                     ＝ 読み手の揺れ ＋ 依頼の版の違い
主解析と再実行の違いが 1〜811 番目でだけ大きく、812〜1,001 番目では再実行どうしの違いと同じくらいなら、
主解析が高かった理由は依頼の版の違いでおおむね説明できる。

数え方は Fable の評価の報告（逸脱の記録 #42）と同じ：
  両側の支持の組＝適格な論文で、確認役が採用した支持の所見が疼痛側と精神側の両方にある（論文, 遺伝子の記号を大文字にしたもの）
  同じ 1 文の組 ＝ そのうち両側の引用の集合が同じで、証拠の型がすべて観察（#19 の型）
  反証の組      ＝ 適格な論文で、確認役が採用した反証の（論文, 遺伝子, 側）
  適格の一致    ＝ 同じ順番の論文で eligible が同じ
  組の重なり    ＝ 2 つの読みの両側の支持の組の Jaccard（共通 ÷ どちらかにある）
画面と出力には数だけを出す（遺伝子名を出さない）。
"""
from __future__ import annotations

import argparse
import collections
import csv
import hashlib
import itertools
import json
import sys
from pathlib import Path

RANGES = {"1-811": (1, 811), "812-1001": (812, 1001), "all": (1, 1001)}
CHECK_ALL = {"main": 311, "rerun1": 175, "rerun2": 171, "rerun3": 215, "fable52": 202}   # #42 の全範囲の両側の支持の組


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def load(run_dir: Path):
    s = list(csv.DictReader(open(run_dir / "L1_screening.csv", encoding="utf-8")))
    c = list(csv.DictReader(open(run_dir / "L1_claims.csv", encoding="utf-8")))
    order = {x["pmid"]: int(x["order"]) for x in s}
    elig_by_order = {int(x["order"]): x["eligible"] for x in s}
    return s, c, order, elig_by_order


def stats(s, c, order, lo, hi):
    elig = {x["pmid"] for x in s if x["eligible"] == "yes" and lo <= int(x["order"]) <= hi}
    sup = collections.defaultdict(set)
    neg = set()
    for x in c:
        if x["verdict"] != "accept" or x["pmid"] not in elig:
            continue
        if x["kind"] == "support":
            sup[(x["pmid"], x["gene"].upper())].add((x["side"], x["quote"].strip(), x["evidence_type"]))
        elif x["kind"] == "negative":
            neg.add((x["pmid"], x["gene"].upper(), x["side"]))
    both = {k for k, v in sup.items() if {a for a, _, _ in v} >= {"pain", "psych"}}
    same = {k for k in both if {q for a, q, _ in sup[k] if a == "pain"} == {q for a, q, _ in sup[k] if a == "psych"}
            and {e for _, _, e in sup[k]} == {"observational"}}
    return {"n_screened": sum(1 for x in s if lo <= int(x["order"]) <= hi), "n_eligible": len(elig),
            "both": both, "same": same, "neg": neg}


def jac(a: set, b: set) -> float:
    return len(a & b) / len(a | b) if (a | b) else float("nan")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--agent-out", type=Path, default=Path("/home/fujimoto/claude-science-agent-out"))
    ap.add_argument("--runs", nargs="+", default=["main", "rerun1", "rerun2", "rerun3", "fable52"])
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args(argv)
    D = {r: load(a.agent_out / r) for r in a.runs}
    rep = {"definitions": __doc__.split("数え方は")[1].split("画面と")[0].strip(), "ranges": {}, "inputs_sha256": {}}
    for r in a.runs:
        rep["inputs_sha256"][r] = {f: sha256(a.agent_out / r / f) for f in ("L1_screening.csv", "L1_claims.csv")}
    S = {}
    for rn, (lo, hi) in RANGES.items():
        per = {r: stats(D[r][0], D[r][1], D[r][2], lo, hi) for r in a.runs}
        S[rn] = per
        rr = {"per_run": {r: {"n_screened": v["n_screened"], "n_eligible": v["n_eligible"], "both_side_pairs": len(v["both"]),
                              "same_sentence_pairs": len(v["same"]), "other_both_side_pairs": len(v["both"] - v["same"]),
                              "negative_pairs": len(v["neg"]),
                              "both_side_pairs_per_100_eligible": round(100 * len(v["both"]) / v["n_eligible"], 1) if v["n_eligible"] else None}
                          for r, v in per.items()},
              "pairwise": {}}
        for x, y in itertools.combinations(a.runs, 2):
            ex, ey = D[x][3], D[y][3]
            ords = [o for o in range(lo, hi + 1) if o in ex and o in ey]
            rr["pairwise"][f"{x}|{y}"] = {"eligibility_agreement": sum(ex[o] == ey[o] for o in ords), "n_papers": len(ords),
                                          "both_shared": len(per[x]["both"] & per[y]["both"]),
                                          "both_jaccard": round(jac(per[x]["both"], per[y]["both"]), 3),
                                          "neg_jaccard": round(jac(per[x]["neg"], per[y]["neg"]), 3)}
        rep["ranges"][rn] = rr
    ok = {r: len(S["all"][r]["both"]) == n for r, n in CHECK_ALL.items() if r in S["all"]}
    rep["check_all_range_equals_ledger_42"] = ok
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(rep, indent=2, ensure_ascii=False), encoding="utf-8")
    print("check (all range = ledger #42):", ok)
    for rn, rr in rep["ranges"].items():
        print(f"== {rn}")
        for r, v in rr["per_run"].items():
            print(f"   {r:8s} screened {v['n_screened']:4d} | eligible {v['n_eligible']:3d} | both {v['both_side_pairs']:3d} (same-sentence {v['same_sentence_pairs']:2d}, other {v['other_both_side_pairs']:3d}) "
                  f"| per100 {v['both_side_pairs_per_100_eligible']} | neg {v['negative_pairs']:3d}")
        for k, v in rr["pairwise"].items():
            print(f"   {k:16s} elig {v['eligibility_agreement']}/{v['n_papers']} | both shared {v['both_shared']} J {v['both_jaccard']} | neg J {v['neg_jaccard']}")
    print("=== DECOMP DONE ===")
    return 0 if all(ok.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
