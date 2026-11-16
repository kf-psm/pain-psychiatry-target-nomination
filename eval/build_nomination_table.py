#!/usr/bin/env python
"""
build_nomination_table.py — 新規の標的候補の表（事前登録 §7-8）を作る。評価（段階 (i)）の後に使う

§7-8 の定め（逐語の要旨）:
  - 候補の集合＝主解析ランキングで score > 0 かつ上位 100 位以内のうち、正解の 20 標的を除いた全件。
    件数を後から増減しない（上位 100 位に非ゼロが n 件、うち正解が h 件なら、必ず n − h 件）。
  - 全件を「記号・順位・点・層ごとの点の内訳」で表に載せる（一部だけ載せない）。
  - 候補はタンパク質をコードする遺伝子（母集団）に限る。非コード RNA・複合体・経路・細胞状態のプログラムは
    評価の対象外で、探索的な報告として別の表に全件載せ、「主解析の候補ではない」と明記する。

出力（--out-dir の下）:
  nomination_set_top100.csv        候補の表（§7-8 本体）
  gold_in_top100.csv               上位 100 位に入った正解の標的（評価の結果の確認用）
  outside_universe_exploratory.csv 母集団の外の項目（文献層で採択された所見のうち、母集団の記号に対応しなかったもの）
  nomination_summary.json          件数（n・h・n − h など）と入力の SHA-256

順位はランキングの rank 列（登録した全順序：score の降順 → 同点は固定 salt の SHA-256 の昇順）をそのまま使う。
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import defaultdict
from pathlib import Path


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def read(p: Path, key: str = "symbol") -> dict[str, dict]:
    with open(p, encoding="utf-8", newline="") as f:
        return {r[key]: r for r in csv.DictReader(f)}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ranking", default="out/pipeline_ranking.csv")
    ap.add_argument("--l1", default="out/layer_L1_literature.csv")
    ap.add_argument("--l1-audit", default="out/layer_L1_literature_claims_audit.csv")
    ap.add_argument("--l2", default="out/layer_L2_pathway.csv")
    ap.add_argument("--l3", default="out/layer_L3_expression.csv")
    ap.add_argument("--gold", default="eval/gold_set.csv")
    ap.add_argument("--top", type=int, default=100)
    ap.add_argument("--out-dir", default="out/nomination")
    a = ap.parse_args()
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)

    with open(a.ranking, encoding="utf-8", newline="") as f:
        rank = sorted(csv.DictReader(f), key=lambda r: int(r["rank"]))
    gold = set(read(Path(a.gold)))
    l1, l2, l3 = read(Path(a.l1)), read(Path(a.l2)), read(Path(a.l3))
    top = [r for r in rank if int(r["rank"]) <= a.top]
    nonzero = [r for r in top if float(r["score"]) > 0]
    gold_in = [r for r in nonzero if r["symbol"] in gold]
    cand = [r for r in nonzero if r["symbol"] not in gold]

    cols = ["rank", "symbol", "score", "s_L1", "s_L2", "s_L3", "evidence_layers",
            "L1_raw", "L1_support_papers", "L1_negative_papers", "L1_support_pmids",
            "L2_raw", "L2_shared_pathways", "L2_interaction_min", "L2_n_partners", "L2_anchor_pain", "L2_anchor_mdd",
            "L3_raw", "L3_lfc_pain", "L3_lfc_psych"]

    def row(r):
        g = r["symbol"]
        x1, x2, x3 = l1.get(g, {}), l2.get(g, {}), l3.get(g, {})
        return {"rank": r["rank"], "symbol": g, "score": r["score"], "s_L1": r["s_L1"], "s_L2": r["s_L2"], "s_L3": r["s_L3"],
                "evidence_layers": r["evidence_layers"],
                "L1_raw": x1.get("raw_score", ""), "L1_support_papers": x1.get("n_support_papers", ""),
                "L1_negative_papers": x1.get("n_negative_papers", ""), "L1_support_pmids": x1.get("support_pmids", ""),
                "L2_raw": x2.get("raw_score", ""), "L2_shared_pathways": x2.get("shared_pathways", ""),
                "L2_interaction_min": x2.get("interaction_min", ""), "L2_n_partners": x2.get("n_partners", ""),
                "L2_anchor_pain": x2.get("anchor_pain", ""), "L2_anchor_mdd": x2.get("anchor_mdd", ""),
                "L3_raw": x3.get("raw_score", ""), "L3_lfc_pain": x3.get("lfc_pain", ""), "L3_lfc_psych": x3.get("lfc_psych", "")}

    for name, rows in (("nomination_set_top100.csv", cand), ("gold_in_top100.csv", gold_in)):
        with open(out / name, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
            w.writeheader()
            w.writerows(row(r) for r in rows)

    # 母集団の外の項目（文献層で採択され、数える論文に入っていたが、母集団の記号に対応しなかった所見）
    agg = defaultdict(lambda: {"papers": set(), "sides": defaultdict(set), "neg_papers": set(), "species": set(), "status": set()})
    with open(a.l1_audit, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r["status"] not in ("out_of_universe", "unmapped_rodent"):
                continue
            k = r["gene"].strip()
            d = agg[k]
            d["papers"].add(r["pmid"]); d["species"].add(r["species"]); d["status"].add(r["status"])
            if r["kind"] == "support":
                d["sides"][r["pmid"]].add(r["side"])
            else:
                d["neg_papers"].add(r["pmid"])
    ex = []
    for k, d in agg.items():
        both = sorted((p for p, s in d["sides"].items() if s >= {"pain", "psych"}), key=int)
        ex.append({"item_as_written": k, "status": ";".join(sorted(d["status"])), "species": ";".join(sorted(d["species"])),
                   "n_papers": len(d["papers"]), "n_papers_both_sides_support": len(both), "n_papers_negative": len(d["neg_papers"]),
                   "both_sides_pmids": ";".join(both)})
    ex.sort(key=lambda x: (-x["n_papers_both_sides_support"], -x["n_papers"], x["item_as_written"].upper()))
    with open(out / "outside_universe_exploratory.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(ex[0].keys()) if ex else ["item_as_written"], lineterminator="\n")
        w.writeheader()
        w.writerows(ex)

    summ = {"top": a.top, "n_nonzero_in_top": len(nonzero), "n_gold_in_top": len(gold_in), "n_nomination": len(cand),
            "rule_check_n_minus_h": len(nonzero) - len(gold_in) == len(cand),
            "n_outside_universe_items": len(ex),
            "inputs": {p: sha(Path(p)) for p in (a.ranking, a.l1, a.l1_audit, a.l2, a.l3, a.gold)}}
    (out / "nomination_summary.json").write_text(json.dumps(summ, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in summ.items() if k != "inputs"}, ensure_ascii=False))
    print("=== DONE ===")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
