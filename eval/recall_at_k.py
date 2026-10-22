#!/usr/bin/env python
"""
recall_at_k.py — Direction B 成功指標（recall@k）の評価ハーネス

┌─ 事前登録（pre-registration）対象 ────────────────────────────┐
│ 本ファイルと gold_set.csv は 2026-09-01 の解析開始前に凍結し、  │
│ SHA-256 とともに OSF に登録する。以降の変更は逸脱として記録する。│
└──────────────────────────────────────────────────────────┘

主解析の定義（§2-1・すべて事前固定・結果を見てから変えない）:
  1. 母集団(universe) : 全手法で共通。--universe で明示。未スコア遺伝子は -inf（最下位）
  2. 順位付け         : **全順序**。同点は固定 salt 付き SHA-256 の昇順で決定論的に解消
                        （§5-2-1 / 改修 R8）。salt は知名度と無相関にするための選択で、
                        HGNC ID 昇順（命名年代＝知名度と相関しうる）から変更した
  3. 帰無仮説         : 超幾何分布による**厳密**検定（対ランダム＝ sanity floor）
  4. 対 baseline 比較 : 同一 gold 上の**対応のある** McNemar **片側**厳密検定（主解析）
  5. 並置の必須出力   : **出典ブロック符号反転置換検定**（§6-5）。McNemar が仮定する
                        discordant pair の独立性が成り立たない（同一文献由来の標的は
                        相関する）ため。**判定には用いないが必ず報告する**
  6. 感度分析         : tie 両 pessimistic / 両 optimistic（上下界）、クラスタ潰し(13)、
                        出典潰し(14)、recoverable 部分集合、SLC6A4 除外

置換検定に乱数を使わない理由（§6-5・v1.5 で確定）:
  ブロック数 B は出典 14 / クラスタ 13 であり、符号反転パターンは高々 2^14 = 16,384 通り。
  **全数列挙で厳密 p が計算できる**ため、モンテカルロ誤差を持ち込む理由がない。
  乱数生成器・seed・抽出手続きの再現性問題も同時に消える。

使い方:
  python recall_at_k.py \
      --ranking  out/pipeline_ranking.csv \
      --baseline opentargets=frozen/opentargets_baseline_26.06.csv \
      --baseline cooccurrence=out/cooccurrence_baseline.csv \
      --gold     gold_set.csv \
      --universe out/universe_protein_coding.txt \
      --k 50 100 --out out/recall_report.json
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import binomtest, hypergeom

# 事前固定（§5-2-1・登録後に変更しない）
TIEBREAK_SALT = "claude-science-directionB-tiebreak-20260901"
BOOTSTRAP_SEED = 20260901
MAX_ENUMERATE_BLOCKS = 20          # 2^20 = 1,048,576 まで全数列挙する

# ---------------------------------------------------------------- provenance


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def tiebreak_key(symbol: str) -> str:
    """同点内の決定論的順序キー（§5-2-1）。知名度と無相関にするため salt 付きハッシュ。"""
    return hashlib.sha256(f"{TIEBREAK_SALT}|{symbol}".encode()).hexdigest()


# ---------------------------------------------------------------- ranking


def build_ranking(csv: Path, universe: list[str] | None,
                  id_col: str, score_col: str) -> pd.DataFrame:
    """スコア表を母集団に合わせ、全順序と上下界順位を付与する。"""
    df = pd.read_csv(csv)
    if id_col not in df or score_col not in df:
        raise ValueError(f"{csv}: '{id_col}' と '{score_col}' 列が必要")
    df = df[[id_col, score_col]].dropna(subset=[id_col]).copy()
    df[id_col] = df[id_col].astype(str).str.strip().str.upper()

    ndup = int(df[id_col].duplicated().sum())
    if ndup:
        raise ValueError(f"{csv}: 重複ID {ndup} 件。上流で名寄せすること")

    if universe is not None:
        df = df[df[id_col].isin(universe)]
        missing = sorted(set(universe) - set(df[id_col]))
        if missing:                                   # 未スコア = 最下位（除外しない）
            df = pd.concat([df, pd.DataFrame({id_col: missing, score_col: -np.inf})],
                           ignore_index=True)

    s = df[score_col].to_numpy(dtype=float)

    # --- 上下界（感度分析用）: 同点集団の最後尾 / 先頭にいると仮定した順位 ---
    neg_sorted = np.sort(-s)
    n_greater = np.searchsorted(neg_sorted, -s, side="left")
    n_ge = np.searchsorted(neg_sorted, -s, side="right")
    df["rank_worst"] = n_ge                 # pessimistic
    df["rank_best"] = n_greater + 1         # optimistic

    # --- 主解析: 全順序（score 降順 → salt 付きハッシュ昇順）---
    df["_tb"] = [tiebreak_key(x) for x in df[id_col]]
    order = df.sort_values([score_col, "_tb"], ascending=[False, True]).index
    df.loc[order, "rank_total"] = np.arange(1, len(df) + 1)
    df["rank_total"] = df["rank_total"].astype(int)

    df["_score"] = s
    return df.drop(columns=["_tb"]).set_index(id_col)


RANK_COL = {"total": "rank_total", "pessimistic": "rank_worst", "optimistic": "rank_best"}


def hits_at_k(ranking: pd.DataFrame, gold: list[str], k: int, tie: str) -> np.ndarray:
    ranks = ranking[RANK_COL[tie]].reindex(gold)
    if ranks.isna().any():
        bad = ranks[ranks.isna()].index.tolist()
        raise ValueError(f"gold が母集団に不在: {bad}。universe 定義を確認せよ")
    return ranks.to_numpy() <= k


def zero_block_hits(ranking: pd.DataFrame, gold: list[str], k: int, tie: str) -> int:
    """上位k件に入った gold のうち、スコア 0（または -inf）の同点塊由来の件数（§5-2-1）。"""
    hit = hits_at_k(ranking, gold, k, tie)
    sc = ranking["_score"].reindex(gold).to_numpy()
    return int(np.sum(hit & (sc <= 0)))


# ---------------------------------------------------------------- statistics


def null_test(n_universe: int, n_gold: int, n_hit: int, k: int) -> dict:
    """ランダム順位（超幾何）に対する厳密検定。sanity floor であり主張の中心ではない。"""
    return {
        "expected_recall_random": k / n_universe,
        "expected_hits_random": n_gold * k / n_universe,
        "p_value_vs_random_onesided": float(hypergeom.sf(n_hit - 1, n_universe, n_gold, k)),
    }


def mcnemar(hits_a: np.ndarray, hits_b: np.ndarray) -> dict:
    """対応のある比較。主解析は**片側**（自手法が優る方向）。両側も参考併記。"""
    b = int(np.sum(hits_a & ~hits_b))       # 自手法のみ的中
    c = int(np.sum(~hits_a & hits_b))       # baseline のみ的中
    n = b + c
    if n == 0:
        return {"only_ours": b, "only_baseline": c,
                "p_onesided": 1.0, "p_twosided": 1.0, "n_discordant": 0}
    return {
        "only_ours": b, "only_baseline": c, "n_discordant": n,
        "p_onesided": float(binomtest(b, n, 0.5, alternative="greater").pvalue),
        "p_twosided": float(binomtest(b, n, 0.5).pvalue),
    }


def block_permutation(hits_a: np.ndarray, hits_b: np.ndarray,
                      blocks: list[str]) -> dict:
    """出典ブロック符号反転置換検定（§6-5）— 全数列挙による**厳密** p。

    McNemar は discordant pair の独立性を仮定するが、同一文献由来の gold 標的は
    相関するためこの仮定は成り立たない。そこで **ブロック単位で自手法と baseline を
    まるごと入れ替える**（ブロック内相関を保存する）符号反転置換を行う。

    B ≤ 20 なら 2^B 通りを全数列挙して厳密 p を出す（乱数不要）。
    寄与ゼロのブロック（両手法の的中が同一）は符号によらず統計量を変えないため、
    有効ブロック B_eff のみを列挙すれば数学的に等価。
    """
    d = hits_a.astype(int) - hits_b.astype(int)
    uniq = sorted(set(blocks))
    contrib = np.array([d[[i for i, b in enumerate(blocks) if b == u]].sum()
                        for u in uniq], dtype=float)
    eff = contrib[contrib != 0]                        # 有効ブロック
    B, B_eff = len(uniq), int(len(eff))
    t_obs = float(contrib.sum())

    if B_eff == 0:
        return {"n_blocks": B, "B_eff": 0, "statistic": t_obs,
                "p_onesided": 1.0, "min_attainable_p": 1.0, "method": "exact-enumeration"}
    if B_eff > MAX_ENUMERATE_BLOCKS:
        raise RuntimeError(f"B_eff={B_eff} は全数列挙の上限 {MAX_ENUMERATE_BLOCKS} を超える")

    ge = 0
    for signs in itertools.product((1.0, -1.0), repeat=B_eff):
        if float(np.dot(eff, signs)) >= t_obs:
            ge += 1
    total = 2 ** B_eff
    return {
        "n_blocks": B, "B_eff": B_eff, "statistic": t_obs,
        "p_onesided": ge / total,
        # 達成可能な最小p。検出力不足と真の非有意を区別するために必須（§6-5）
        "min_attainable_p": 1.0 / total,
        "n_enumerated": total,
        "method": "exact-enumeration",
    }


def bootstrap_diff_ci(hits_a: np.ndarray, hits_b: np.ndarray,
                      n_boot: int = 10000, alpha: float = 0.05) -> dict:
    rng = np.random.default_rng(BOOTSTRAP_SEED)
    n = len(hits_a)
    idx = rng.integers(0, n, size=(n_boot, n))
    diffs = hits_a[idx].mean(axis=1) - hits_b[idx].mean(axis=1)
    lo, hi = np.quantile(diffs, [alpha / 2, 1 - alpha / 2])
    return {"diff_point": float(hits_a.mean() - hits_b.mean()),
            "diff_ci_low": float(lo), "diff_ci_high": float(hi),
            "bootstrap_seed": BOOTSTRAP_SEED, "n_boot": n_boot}


def collapse(hits: np.ndarray, groups: list[str]) -> np.ndarray:
    """同一グループ（クラスタ/出典）内で1件でも当たればそのグループを的中とみなす。"""
    return np.array([bool(hits[[i for i, g in enumerate(groups) if g == u]].any())
                     for u in sorted(set(groups))])


# ---------------------------------------------------------------- driver


def evaluate_one(ranking, baselines, gold, meta, k, tie, n_universe) -> dict:
    hits = hits_at_k(ranking, gold, k, tie)
    n_gold, n_hit = len(gold), int(hits.sum())
    res = {
        "k": k, "tie_handling": tie, "n_gold": n_gold, "n_hit": n_hit,
        "recall_at_k": n_hit / n_gold,
        **null_test(n_universe, n_gold, n_hit, k),
        "n_zero_block_ours": zero_block_hits(ranking, gold, k, tie),
        "hits_by_target": dict(zip(gold, hits.tolist())),
    }
    # 感度分析（判定には用いない・必須併記）
    ch = collapse(hits, meta["cluster"])
    sh = collapse(hits, meta["source_id"])
    rec = np.array([r == "yes" for r in meta["recoverable"]])
    keep = np.array([s != "SLC6A4" for s in gold])
    res["sensitivity"] = {
        "cluster_collapsed": {"n": int(len(ch)), "n_hit": int(ch.sum()),
                              "recall": float(ch.mean())},
        "source_collapsed": {"n": int(len(sh)), "n_hit": int(sh.sum()),
                             "recall": float(sh.mean())},
        "recoverable_yes_only": {"n": int(rec.sum()), "n_hit": int(hits[rec].sum()),
                                 "recall": float(hits[rec].mean()) if rec.any() else None},
        "exclude_SLC6A4": {"n": int(keep.sum()), "n_hit": int(hits[keep].sum()),
                           "recall": float(hits[keep].mean())},
    }
    # 各 baseline との比較（同一 JSON に出力）
    res["baselines"] = {}
    for name, br in baselines.items():
        bh = hits_at_k(br, gold, k, tie)
        res["baselines"][name] = {
            "recall_at_k": float(bh.mean()),
            "n_zero_block_baseline": zero_block_hits(br, gold, k, tie),
            "mcnemar": mcnemar(hits, bh),
            "permutation_by_source": block_permutation(hits, bh, meta["source_id"]),
            "permutation_by_cluster": block_permutation(hits, bh, meta["cluster"]),
            **bootstrap_diff_ci(hits, bh),
            "beats_baseline_point": bool(hits.mean() > bh.mean()),
        }
    res["beats_random_point"] = bool(res["recall_at_k"] > res["expected_recall_random"])

    # ★2026-10-22：登録した副次解析・感度分析の部分集合（OSF §7-5 ③⑤⑥）。判定には用いない。
    # 各部分集合で、自手法の recall と、各 baseline の recall・McNemar（登録どおり）・出典ブロック置換検定を出す。
    # recoverable の判定は meta["recoverable"]（--recoverable を渡せばその表、無ければ gold_set.csv の列）。
    rec_j = [str(r).strip().lower() for r in meta["recoverable"]]
    masks = {
        "exclude_SLC6A4": np.array([g != "SLC6A4" for g in gold]),              # ③
        "recoverable_yes_only": np.array([r == "yes" for r in rec_j]),         # ⑤
        "exclude_recoverable_no": np.array([r != "no" for r in rec_j]),        # ⑥
    }
    res["subsets"] = {}
    for name, m in masks.items():
        sub = {"n": int(m.sum()), "n_hit": int(hits[m].sum()),
               "recall": float(hits[m].mean()) if m.any() else None,
               "targets_excluded": [g for g, keep in zip(gold, m) if not keep],
               "baselines": {}}
        for bname, br in baselines.items():
            bh = hits_at_k(br, gold, k, tie)
            src = [s_ for s_, keep in zip(meta["source_id"], m) if keep]
            sub["baselines"][bname] = {
                "recall_at_k": float(bh[m].mean()) if m.any() else None,
                "mcnemar": mcnemar(hits[m], bh[m]),
                "permutation_by_source": block_permutation(hits[m], bh[m], src),
            }
        res["subsets"][name] = sub
    return res


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ranking", type=Path, required=True)
    ap.add_argument("--baseline", action="append", default=[], metavar="NAME=PATH",
                    help="複数指定可。例 --baseline opentargets=frozen/ot.csv")
    ap.add_argument("--gold", type=Path, required=True)
    ap.add_argument("--universe", type=Path)
    ap.add_argument("--k", type=int, nargs="+", default=[50, 100])
    ap.add_argument("--id-col", default="symbol")
    ap.add_argument("--score-col", default="score")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--recoverable", type=Path, default=None,
                    help="recoverable 判定の表（タブ区切り・列 symbol, judgment）。渡すと gold_set.csv の "
                         "recoverable_outside_denylist 列の代わりに使う（2026-10-22 の再判定。gold_set.csv を書き換えないため）")
    a = ap.parse_args()

    g = pd.read_csv(a.gold, dtype=str).fillna("")
    gold = g["symbol"].str.strip().str.upper().tolist()
    meta = {"cluster": g["cluster"].tolist(),
            "source_id": g["source_id"].tolist(),
            "recoverable": g["recoverable_outside_denylist"].tolist()}
    recoverable_source = {"source": "gold_set.csv column recoverable_outside_denylist"}
    if a.recoverable:
        rj = pd.read_csv(a.recoverable, sep="\t", dtype=str).fillna("")
        rmap = {s_.strip().upper(): j.strip().lower() for s_, j in zip(rj["symbol"], rj["judgment"])}
        missing = sorted(set(gold) - set(rmap))
        if missing:
            raise SystemExit(f"--recoverable に無い gold 標的があります: {missing}")
        bad = sorted({v for v in rmap.values() if v not in ("yes", "uncertain", "no")})
        if bad:
            raise SystemExit(f"--recoverable の判定は yes / uncertain / no のどれか: {bad}")
        meta["recoverable"] = [rmap[x] for x in gold]
        recoverable_source = {"source": str(a.recoverable), "sha256": sha256_file(a.recoverable),
                              "differs_from_gold_column": sorted(
                                  x for x, c in zip(gold, g["recoverable_outside_denylist"].tolist())
                                  if rmap[x] != str(c).strip().lower())}

    universe = None
    if a.universe:
        universe = sorted({ln.strip().upper() for ln in
                           a.universe.read_text().splitlines() if ln.strip()})

    ranking = build_ranking(a.ranking, universe, a.id_col, a.score_col)
    baselines, bl_paths = {}, {}
    for spec in a.baseline:
        name, _, path = spec.partition("=")
        if not path:                                   # 旧形式（単一パス）も許容
            name, path = "baseline", spec
        baselines[name] = build_ranking(Path(path), universe, a.id_col, a.score_col)
        bl_paths[name] = Path(path)

    n_universe = len(universe) if universe else len(ranking)

    report = {
        "provenance": {
            "gold_sha256": sha256_file(a.gold),
            "code_sha256": sha256_file(Path(__file__)),
            "ranking_sha256": sha256_file(a.ranking),
            "baseline_sha256": {n: sha256_file(p) for n, p in bl_paths.items()},
            "n_universe": n_universe,
            "tiebreak_salt": TIEBREAK_SALT,
            "bootstrap_seed": BOOTSTRAP_SEED,
            "permutation": "exact enumeration over 2^B_eff sign flips (no RNG)",
            "recoverable": recoverable_source,
        },
        # 主解析：全順序
        "primary": [evaluate_one(ranking, baselines, gold, meta, k, "total", n_universe)
                    for k in a.k],
        # 感度分析：上下界（全順序を課さない場合の下界/上界）
        "bounds_pessimistic": [evaluate_one(ranking, baselines, gold, meta, k,
                                            "pessimistic", n_universe) for k in a.k],
        "bounds_optimistic": [evaluate_one(ranking, baselines, gold, meta, k,
                                           "optimistic", n_universe) for k in a.k],
    }

    # 改修 R8(ii): 主解析 recall が上下界の間に入ることを assert
    for i, k in enumerate(a.k):
        lo = report["bounds_pessimistic"][i]["recall_at_k"]
        hi = report["bounds_optimistic"][i]["recall_at_k"]
        pr = report["primary"][i]["recall_at_k"]
        assert lo - 1e-12 <= pr <= hi + 1e-12, \
            f"k={k}: 主解析 recall {pr} が上下界 [{lo}, {hi}] の外"

    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(report, indent=2, ensure_ascii=False))

    for r in report["primary"]:
        print(f"recall@{r['k']:<4} = {r['recall_at_k']:.3f} ({r['n_hit']}/{r['n_gold']})"
              f"  random={r['expected_recall_random']:.5f}"
              f" p={r['p_value_vs_random_onesided']:.3g}")
        for name, b in r["baselines"].items():
            m, ps = b["mcnemar"], b["permutation_by_source"]
            print(f"   vs {name:<13} recall={b['recall_at_k']:.3f}"
                  f" diff={b['diff_point']:+.3f}"
                  f" [{b['diff_ci_low']:+.3f},{b['diff_ci_high']:+.3f}]"
                  f" McNemar1s={m['p_onesided']:.4g}"
                  f" perm(src)={ps['p_onesided']:.4g}"
                  f" B_eff={ps['B_eff']} minp={ps['min_attainable_p']:.4g}")
    print(f"\n-> {a.out}")


if __name__ == "__main__":
    main()
