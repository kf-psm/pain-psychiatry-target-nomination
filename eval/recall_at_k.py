#!/usr/bin/env python
"""
recall_at_k.py — Direction B 成功指標（recall@k）の評価ハーネス

┌─ 事前登録（pre-registration）対象 ────────────────────────────┐
│ 本ファイルと gold_set.csv は 2026-09-01 の解析開始前に凍結し、  │
│ SHA-256 とともに OSF に登録する。以降の変更は逸脱として記録する。│
└──────────────────────────────────────────────────────────┘

設計判断（すべて事前固定・結果を見てから変えない）:
  1. 母集団(universe) : 全手法で共通。--universe で明示。未スコア遺伝子は -inf（最下位）
  2. 同順位(tie)      : 既定 "pessimistic"（自群の最後尾にいると仮定）。自己に有利な
                        並べ替えを不可能にするため。best/worst 両方を必ず併記する
  3. 帰無仮説         : 超幾何分布による**厳密**検定（並べ替えシミュレーション不要）
  4. 対 baseline 比較 : 同一 gold set 上の**対応のある**比較 → McNemar 厳密検定
  5. クラスタ感度分析 : kynurenine(KMO/IDO1/TDO2) は単一文献由来。1標的に潰した
                        場合の recall も必ず併記する（3重計上による過大評価の防止）

使い方:
  python recall_at_k.py \
      --ranking  out/pipeline_ranking.csv \
      --baseline out/opentargets_baseline.csv \
      --gold     gold_set.csv \
      --universe out/universe_protein_coding.txt \
      --k 50 100 --out out/recall_report.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import binomtest, hypergeom

# ---------------------------------------------------------------- provenance


def sha256_file(path: Path) -> str:
    """事前登録した入力と実行時の入力が同一であることを証明するためのハッシュ。"""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


# ---------------------------------------------------------------- ranking


def worst_and_best_ranks(scores: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """同順位を考慮した最悪／最良の順位（1始まり）を返す。

    worst = 自分と同点の全員より後ろに並んだ場合の順位（= #{>} + #{==}）
    best  = 自分と同点の全員より前に並んだ場合の順位（= #{>} + 1）
    """
    neg_sorted = np.sort(-scores)                      # score 降順に対応
    n_greater = np.searchsorted(neg_sorted, -scores, side="left")
    n_ge = np.searchsorted(neg_sorted, -scores, side="right")
    return n_ge, n_greater + 1


def build_ranking(
    ranking_csv: Path, universe: list[str] | None, id_col: str, score_col: str
) -> pd.DataFrame:
    """スコア表を母集団に合わせて整形。未スコア遺伝子は -inf（最下位）。"""
    df = pd.read_csv(ranking_csv)
    if id_col not in df or score_col not in df:
        raise ValueError(f"{ranking_csv}: '{id_col}' と '{score_col}' 列が必要")
    df = df[[id_col, score_col]].dropna(subset=[id_col])
    df[id_col] = df[id_col].astype(str).str.strip().str.upper()

    dup = df[id_col].duplicated().sum()
    if dup:
        raise ValueError(f"{ranking_csv}: 重複ID {dup} 件。上流で名寄せすること")

    if universe is not None:
        df = df[df[id_col].isin(universe)]
        missing = sorted(set(universe) - set(df[id_col]))
        if missing:                                    # 未スコア = 最下位扱い
            df = pd.concat(
                [df, pd.DataFrame({id_col: missing, score_col: -np.inf})],
                ignore_index=True,
            )
    worst, best = worst_and_best_ranks(df[score_col].to_numpy(dtype=float))
    df["rank_worst"], df["rank_best"] = worst, best
    return df.set_index(id_col)


def hits_at_k(ranking: pd.DataFrame, gold: list[str], k: int, tie: str) -> np.ndarray:
    """gold 各標的が上位k件に入ったかの真偽ベクトル（gold の順序を保つ）。"""
    col = {"pessimistic": "rank_worst", "optimistic": "rank_best"}[tie]
    ranks = ranking[col].reindex(gold)
    if ranks.isna().any():
        bad = ranks[ranks.isna()].index.tolist()
        raise ValueError(f"gold が母集団に不在: {bad}。universe 定義を確認せよ")
    return (ranks.to_numpy() <= k)


# ---------------------------------------------------------------- statistics


def null_test(n_universe: int, n_gold: int, n_hit: int, k: int) -> dict:
    """帰無仮説（ランダム順位）の厳密評価。

    上位k件に含まれる gold 数 X ~ Hypergeometric(N, G, k)
    → E[recall] = k/N（gold の大きさに依存しない）
    """
    expected_recall = k / n_universe
    p = float(hypergeom.sf(n_hit - 1, n_universe, n_gold, k))  # P(X >= n_hit)
    return {
        "expected_recall_random": expected_recall,
        "expected_hits_random": n_gold * k / n_universe,
        "p_value_vs_random": p,
    }


def mcnemar_exact(hits_a: np.ndarray, hits_b: np.ndarray) -> dict:
    """同一 gold 上の対応のある比較（A=自手法, B=baseline）。

    b = A のみ的中, c = B のみ的中。帰無仮説 b~Binom(b+c, 0.5) の厳密二項検定。
    gold が 20 程度と小さいので χ² 近似ではなく厳密検定を使う。
    """
    b = int(np.sum(hits_a & ~hits_b))
    c = int(np.sum(~hits_a & hits_b))
    p = 1.0 if (b + c) == 0 else float(binomtest(b, b + c, 0.5).pvalue)
    return {"only_ours": b, "only_baseline": c, "p_value_vs_baseline": p}


def bootstrap_diff_ci(
    hits_a: np.ndarray, hits_b: np.ndarray, n_boot: int, seed: int, alpha: float = 0.05
) -> dict:
    """recall 差（自手法 − baseline）のブートストラップ信頼区間。gold を再標本化。"""
    rng = np.random.default_rng(seed)
    n = len(hits_a)
    idx = rng.integers(0, n, size=(n_boot, n))
    diffs = hits_a[idx].mean(axis=1) - hits_b[idx].mean(axis=1)
    lo, hi = np.quantile(diffs, [alpha / 2, 1 - alpha / 2])
    return {"diff_point": float(hits_a.mean() - hits_b.mean()),
            "diff_ci_low": float(lo), "diff_ci_high": float(hi)}


def collapse_clusters(hits: np.ndarray, clusters: list[str]) -> np.ndarray:
    """同一クラスタ（単一文献由来など）を1件に潰した的中ベクトル。

    クラスタ内で1つでも上位kに入れば「そのクラスタは的中」とみなす。
    kynurenine 3酵素の3重計上による過大評価を防ぐための感度分析。
    """
    out = []
    for cl in sorted(set(clusters)):
        mask = np.array([c == cl for c in clusters])
        out.append(bool(hits[mask].any()))
    return np.array(out)


# ---------------------------------------------------------------- driver


def evaluate(ranking, gold_ids, clusters, k, tie, n_universe, baseline=None,
             n_boot=10000, seed=20260901) -> dict:
    hits = hits_at_k(ranking, gold_ids, k, tie)
    n_gold, n_hit = len(gold_ids), int(hits.sum())

    res = {
        "k": k, "tie_handling": tie,
        "n_gold": n_gold, "n_hit": n_hit,
        "recall_at_k": n_hit / n_gold,
        **null_test(n_universe, n_gold, n_hit, k),
        "hits_by_target": dict(zip(gold_ids, hits.tolist())),
    }

    # 感度分析: クラスタを1件に潰す
    ch = collapse_clusters(hits, clusters)
    res["sensitivity_cluster_collapsed"] = {
        "n_cluster": len(ch), "n_hit": int(ch.sum()),
        "recall_at_k": float(ch.mean()),
    }

    if baseline is not None:
        b_hits = hits_at_k(baseline, gold_ids, k, tie)
        res["baseline"] = {
            "recall_at_k": float(b_hits.mean()),
            **mcnemar_exact(hits, b_hits),
            **bootstrap_diff_ci(hits, b_hits, n_boot, seed),
        }
        res["beats_baseline"] = bool(hits.mean() > b_hits.mean())
    res["beats_random"] = bool(res["recall_at_k"] > res["expected_recall_random"])
    return res


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ranking", type=Path, required=True, help="自手法: id,score のCSV")
    ap.add_argument("--baseline", type=Path, help="Open Targets: id,score のCSV")
    ap.add_argument("--gold", type=Path, required=True)
    ap.add_argument("--universe", type=Path, help="母集団ID一覧（1行1ID）")
    ap.add_argument("--k", type=int, nargs="+", default=[50, 100])
    ap.add_argument("--tie", choices=["pessimistic", "optimistic"], default="pessimistic")
    ap.add_argument("--id-col", default="symbol")
    ap.add_argument("--score-col", default="score")
    ap.add_argument("--seed", type=int, default=20260901)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()

    gold_df = pd.read_csv(a.gold)
    gold_ids = gold_df["symbol"].astype(str).str.strip().str.upper().tolist()
    clusters = gold_df["cluster"].astype(str).tolist()

    universe = None
    if a.universe:
        universe = sorted({ln.strip().upper() for ln in
                           a.universe.read_text().splitlines() if ln.strip()})

    ranking = build_ranking(a.ranking, universe, a.id_col, a.score_col)
    baseline = (build_ranking(a.baseline, universe, a.id_col, a.score_col)
                if a.baseline else None)
    n_universe = len(universe) if universe else len(ranking)

    report = {
        "provenance": {
            "gold_sha256": sha256_file(a.gold),
            "code_sha256": sha256_file(Path(__file__)),
            "ranking_sha256": sha256_file(a.ranking),
            "baseline_sha256": sha256_file(a.baseline) if a.baseline else None,
            "n_universe": n_universe,
            "seed": a.seed,
        },
        "results": [
            evaluate(ranking, gold_ids, clusters, k, a.tie, n_universe,
                     baseline, seed=a.seed)
            for k in a.k
        ],
    }
    # tie 依存性の確認（結果の頑健性）: 反対の tie でも必ず出す
    other = "optimistic" if a.tie == "pessimistic" else "pessimistic"
    report["results_alt_tie"] = [
        evaluate(ranking, gold_ids, clusters, k, other, n_universe, baseline, seed=a.seed)
        for k in a.k
    ]

    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(report, indent=2, ensure_ascii=False))

    for r in report["results"]:
        line = (f"recall@{r['k']:<4} = {r['recall_at_k']:.3f} "
                f"({r['n_hit']}/{r['n_gold']})  "
                f"random={r['expected_recall_random']:.5f} "
                f"p={r['p_value_vs_random']:.3g}")
        if "baseline" in r:
            b = r["baseline"]
            line += (f" | OT={b['recall_at_k']:.3f} "
                     f"diff={b['diff_point']:+.3f} "
                     f"[{b['diff_ci_low']:+.3f},{b['diff_ci_high']:+.3f}] "
                     f"McNemar p={b['p_value_vs_baseline']:.3g}")
        print(line)
    print(f"\n-> {a.out}")


if __name__ == "__main__":
    main()
