#!/usr/bin/env python
"""
external_set_eval.py — 段階 (iii) の最後の 1 回（OSF 追記 2）：人の判断が入らない遺伝子セットでの評価と、知名度で分けた分析

直観：登録した正解 20 は PI が確認したもので主観が入る。公的データベースの規則だけで作った 2 つのセット
（A1 ヒトの遺伝学・A2 マウスの表現型＝build_external_gene_sets.py）でも、各方法の順位の上位に何個入るかを数える。
さらに、正解 20・A1・A2 のそれぞれを「文献での知名度」（凍結日の共起頻度の点）で半分に分け、
有名な側と有名でない側で、どの方法が当てているかを数える（「答え合わせが知名度を測っていた」かを確かめる）。

1 プロセス＝1 回の評価（登録文 §7-6 の段階 (iii)）。数え方は登録済みの eval/recall_at_k.py の部品をそのまま使う
（順位＝全順序〔同点は固定の salt つきハッシュ〕・上位 k に入ったか・でたらめに選んだ場合の期待値・McNemar 片側）。

  セット   gold20（--gold の symbol 列）と、--set NAME=PATH で渡すもの（symbol 列）
  方法     --ranking（本研究の主解析）と --baseline NAME=PATH（複数）
  数える   セット×k×方法ごとの当たりの数／本研究との McNemar／外部セットは正解 20 と重なる遺伝子を除いた場合も／
           知名度の上半分・下半分ごとの当たりの数（記述のみ）／セットどうしの重なりの数
出力（--out-dir）：external_set_report.json（数だけ。遺伝子名を含まない）・per_gene_hits.csv（遺伝子ごとの当たり。寄託用・画面に出さない）
画面には数だけを出す。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from recall_at_k import build_ranking, hits_at_k, mcnemar, null_test, sha256_file  # noqa: E402  登録済みの部品

SCRIPT_VERSION = "external_set_eval/1.0"
OURS = "ours"


def read_symbols(p: Path) -> list[str]:
    df = pd.read_csv(p, dtype=str).fillna("")
    if "symbol" not in df:
        raise SystemExit(f"{p}: symbol 列が必要")
    out = []
    for s in df["symbol"].str.strip().str.upper():
        if s and s not in out:
            out.append(s)
    return out


def fame_scores(p: Path) -> dict[str, float]:
    df = pd.read_csv(p)
    return {str(s).strip().upper(): float(v) for s, v in zip(df["symbol"], df["score"])}


def split_by_fame(members: list[str], fame: dict[str, float]) -> tuple[list[str], list[str], float]:
    """セットの中の中央値より上＝有名な側、中央値以下＝有名でない側（共起頻度の点が無い遺伝子は 0）"""
    v = np.array([fame.get(g, 0.0) for g in members], dtype=float)
    m = float(np.median(v)) if len(v) else 0.0
    hi = [g for g, x in zip(members, v) if x > m]
    lo = [g for g, x in zip(members, v) if x <= m]
    return hi, lo, m


def evaluate(rankings: dict[str, pd.DataFrame], sets: dict[str, list[str]], gold: list[str], fame: dict[str, float],
             ks: list[int], n_universe: int) -> tuple[dict, list[dict]]:
    rep, rows = {"sets": {}}, []
    names = list(sets)
    rep["overlap"] = {f"{a}&{b}": len(set(sets[a]) & set(sets[b])) for i, a in enumerate(names) for b in names[i + 1:]}
    for sname, members0 in sets.items():
        members = [g for g in members0 if g in rankings[OURS].index]
        hi, lo, med = split_by_fame(members, fame)
        variants = {"all": members}
        if sname != "gold20":
            variants["excluding_gold20"] = [g for g in members if g not in set(gold)]
        srep = {"n_listed": len(members0), "n_in_universe": len(members), "fame_median": med,
                "n_fame_high": len(hi), "n_fame_low": len(lo), "by_k": []}
        for k in ks:
            krep = {"k": k, "variants": {}, "fame": {}}
            for vname, vm in variants.items():
                if not vm:
                    krep["variants"][vname] = {"n": 0}
                    continue
                hits = {m: hits_at_k(r, vm, k, "total") for m, r in rankings.items()}
                ours = hits[OURS]
                vrep = {"n": len(vm), **{f"random_{x}": y for x, y in null_test(n_universe, len(vm), int(ours.sum()), k).items()
                                         if x in ("expected_recall_random", "p_value_vs_random_onesided")},
                        "methods": {}}
                for m, h in hits.items():
                    e = {"n_hit": int(h.sum()), "recall": float(h.mean())}
                    if m != OURS:
                        e["mcnemar_vs_ours"] = mcnemar(ours, h)
                    vrep["methods"][m] = e
                    if vname == "all":
                        rows += [{"set": sname, "k": k, "method": m, "symbol": g, "hit": int(x)} for g, x in zip(vm, h)]
                krep["variants"][vname] = vrep
            for half, hm in (("high", hi), ("low", lo)):
                krep["fame"][half] = {"n": len(hm), "n_hit": {m: (int(hits_at_k(r, hm, k, "total").sum()) if hm else 0)
                                                               for m, r in rankings.items()}}
            srep["by_k"].append(krep)
        rep["sets"][sname] = srep
    return rep, rows


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ranking", type=Path, required=True)
    ap.add_argument("--baseline", action="append", default=[], metavar="NAME=PATH")
    ap.add_argument("--gold", type=Path, required=True)
    ap.add_argument("--set", action="append", default=[], metavar="NAME=PATH")
    ap.add_argument("--fame", type=Path, required=True, help="凍結日の共起頻度の表（symbol, score）")
    ap.add_argument("--universe", type=Path, required=True)
    ap.add_argument("--k", type=int, nargs="+", default=[50, 100])
    ap.add_argument("--out-dir", type=Path, required=True)
    a = ap.parse_args(argv)
    if (a.out_dir / "external_set_report.json").exists():
        print(f"{a.out_dir} に既に結果がある（上書きしない）")
        return 2
    universe = sorted({ln.strip().upper() for ln in a.universe.read_text(encoding="utf-8").splitlines() if ln.strip()})
    paths = {OURS: a.ranking}
    for spec in a.baseline:
        n, _, p = spec.partition("=")
        if not p or n in paths:
            raise SystemExit(f"--baseline の形が違う／名前が重複: {spec}")
        paths[n] = Path(p)
    rankings = {n: build_ranking(p, universe, "symbol", "score") for n, p in paths.items()}
    gold = read_symbols(a.gold)
    sets = {"gold20": gold}
    set_paths = {}
    for spec in a.set:
        n, _, p = spec.partition("=")
        if not p or n in sets:
            raise SystemExit(f"--set の形が違う／名前が重複: {spec}")
        sets[n] = read_symbols(Path(p)); set_paths[n] = Path(p)
    rep, rows = evaluate(rankings, sets, gold, fame_scores(a.fame), a.k, len(universe))
    rep["provenance"] = {"script": SCRIPT_VERSION, "code_sha256": sha256_file(Path(__file__)),
                         "recall_at_k_sha256": sha256_file(HERE / "recall_at_k.py"),
                         "rankings_sha256": {n: sha256_file(p) for n, p in paths.items()},
                         "gold_sha256": sha256_file(a.gold), "sets_sha256": {n: sha256_file(p) for n, p in set_paths.items()},
                         "fame_sha256": sha256_file(a.fame), "universe_sha256": sha256_file(a.universe),
                         "n_universe": len(universe), "k": a.k, "tie_handling": "total"}
    a.out_dir.mkdir(parents=True, exist_ok=True)
    (a.out_dir / "external_set_report.json").write_text(json.dumps(rep, indent=2, ensure_ascii=False), encoding="utf-8")
    pd.DataFrame(rows).to_csv(a.out_dir / "per_gene_hits.csv", index=False)
    print("overlap:", rep["overlap"])
    for sname, s in rep["sets"].items():
        print(f"== {sname}: listed {s['n_listed']} | in universe {s['n_in_universe']} | fame high {s['n_fame_high']} / low {s['n_fame_low']}")
        for kr in s["by_k"]:
            for vname, v in kr["variants"].items():
                if not v.get("n"):
                    continue
                print(f"  k={kr['k']} {vname} (n={v['n']}, random {v['random_expected_recall_random'] * v['n']:.2f}): "
                      + " | ".join(f"{m} {e['n_hit']}" + (f" (only ours {e['mcnemar_vs_ours']['only_ours']} / only it {e['mcnemar_vs_ours']['only_baseline']})" if m != OURS else "")
                                   for m, e in v["methods"].items()))
            print(f"  k={kr['k']} fame high (n={kr['fame']['high']['n']}): {kr['fame']['high']['n_hit']}")
            print(f"  k={kr['k']} fame low  (n={kr['fame']['low']['n']}): {kr['fame']['low']['n_hit']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
