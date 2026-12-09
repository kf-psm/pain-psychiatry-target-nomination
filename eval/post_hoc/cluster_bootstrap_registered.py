#!/usr/bin/env python
"""
cluster_bootstrap_registered.py — recall の差のブートストラップ 95% CI を、登録文どおり
「クラスター単位の再標本化」で計算し直す（逸脱 #51 への対応。PI 決定 2026-12-09：
登録どおりの結果を本文に、凍結スクリプトの 1 標的ずつの結果は補足資料に残す）。

作成 2026-12-09（Claude Code）。新しい評価は行わない：使うのは評価済みの出力にある
「標的ごとの当たり外れ」だけで、順位の作り直しや正解リストによる新しい順位の評価はしない。

------------------------------------------------------------------------------
登録文（OSF kdj37、vault: 資料/R01_登録文_OSF_kdj37_全文_en.md）の該当箇所（逐語）
------------------------------------------------------------------------------
§7-3 (l.720): "Effect size: cluster-level bootstrap 95% CI of the recall difference
               (seed 20260901). No sidedness. Not used for the decision (descriptive only)."
§8-3 (l.882): "Bootstrap 95%CI (for descriptive purposes only)"
§6-2 (l.386): "eval/gold_set.csv — 20 targets / 13 clusters / 14 sources"
登録文に定めの無い点（再標本化の回数 B、区間の求め方、乱数生成器）は、凍結した評価
スクリプト eval/recall_at_k.py（SHA-256 197f4702…、登録文 §10-1 l.1104）の
bootstrap_diff_ci（l.198–207）の既定に合わせた：
  B = 10,000（n_boot の既定）／乱数 numpy.random.default_rng(20260901) を比較ごとに
  新しく作る／区間 = パーセンタイル法 numpy.quantile(diffs, [0.025, 0.975])（numpy 既定の
  線形補間）／差 = 標本内の recall（当たりの平均）の差 = 自手法 − 比較相手。
凍結スクリプトとの違いは再標本化の単位だけ：
  凍結版   : 20 標的から 20 個を復元抽出（rng.integers(0, 20, size=(B, 20))）
  登録どおり: 13 クラスターから 13 個を復元抽出（rng.integers(0, 13, size=(B, 13))）し、
             選ばれたクラスターの標的をすべて含める（重複して選ばれたら重複して含める）。
             各再標本の差 = その標本での recall（自手法）− recall（比較相手）。標本の大きさ
             （標的数）は再標本ごとに変わる。クラスターの並び順は凍結スクリプトの
             collapse()/block_permutation() と同じ sorted(set(cluster))。

------------------------------------------------------------------------------
入力（すべて公開物。パスは引数で渡す。SHA-256 が合わなければ止まる）
------------------------------------------------------------------------------
--gold      eval/gold_set.csv（GitHub kf-psm/pain-psychiatry-target-nomination v1.0.0）
            SHA-256 06adf91b3e35c017fb9675ad80a7b3cd5745bdc440141c36d0e153711f15beb5（登録文 §10-1 l.1166 と一致）
--deposit   Zenodo 10.5281/zenodo.24962872 v1.0.0 の zip を展開したフォルダ
            （zip md5 9f78262737bb2524c495ffc1ec3dbda3 = Zenodo API の値、
             SHA-256 a92611731113d51c313b714cd77ac35048e29cfa263763dea4c73a93d06f1cda）。中の次の 4 ファイルを読む：
  eval_records/stage_iii_5_external_sets/per_gene_hits.csv（標的ごとの当たり外れ。gold20 の行）
            SHA-256 4bc1a7014b5bdc51b858c39c5408248cea1f0599797defa60bb1b6c4efaa038b
  eval_records/stage_iii_5_external_sets/external_set_report.json（上の出力の来歴：順位ファイルの指紋）
            SHA-256 6146d278dbdd6a787de1fbf66dc226a9687d242ad0bbc7238e30fcf558f39169
  eval_records/stage_i_20261116/recall_report.json（段階 i＝主解析の評価の出力）
            SHA-256 4cbdde90c2af3a27969bbed3ae8526c6fbfa65bcd75bfaa2332710a4d2bb39ee
  eval_records/stage_iii_3_closed_book_non_anthropic/recall_report.json（段階 iii-3）
            SHA-256 c11b5bc9271a43c044ec490ba0106e774b19e12ed3c50a24040cf623f39334d7
参照のみ（実行も import もしない）：eval/recall_at_k.py（SHA-256 197f4702…）・eval/external_set_eval.py
（SHA-256 1ec26ae6…。per_gene_hits.csv は recall_at_k.py の build_ranking/hits_at_k を tie="total" で
呼んで作られた）。

種 = 20260901、B = 10,000。
出力：--out の CSV（解析/cluster_bootstrap_results.csv）。確かめの結果は標準出力。

確かめ：
  (0) 入力の照合：per_gene_hits.csv の順位ファイルの指紋が段階 i・iii-3 で評価したものと同じか。
      per_gene_hits.csv の当たり外れから、評価の出力にある recall・McNemar の不一致数・出典／
      クラスター単位の並べ替え検定（有効ブロック数・統計量・P）・部分集合の値がすべて再現するか。
  (1) 同じ関数で単位を 1 標的ずつにすると、寄託物の既存の区間がビット単位で再現するか。
  (2) 点推定が観察された差（寄託物の diff_point）と一致するか。
  (3) クラスター単位の区間が 1 標的ずつより広いか。
  (4) 独立な検算：13 クラスターの復元抽出のすべての組合せ（C(25,12) = 5,200,300 通り）を
      多項分布の確率で重み付けして、B を無限大にしたときのクラスター単位のブートストラップ分布を
      厳密に求め、その 2.5%・97.5% 点と B = 10,000 の結果を比べる（モンテカルロ誤差の確認）。

実行：python -I cluster_bootstrap_registered.py --gold <gold_set.csv> --deposit <展開フォルダ> --out <csv>
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np

SEED = 20260901          # 登録文 §7-3、recall_at_k.py BOOTSTRAP_SEED
N_BOOT = 10000           # recall_at_k.py bootstrap_diff_ci の既定（登録文に定め無し）
ALPHA = 0.05             # 95%、両側（登録文 "No sidedness"）
KS = (50, 100)

EXPECTED_SHA256 = {
    "gold_set.csv": "06adf91b3e35c017fb9675ad80a7b3cd5745bdc440141c36d0e153711f15beb5",
    "per_gene_hits.csv": "4bc1a7014b5bdc51b858c39c5408248cea1f0599797defa60bb1b6c4efaa038b",
    "external_set_report.json": "6146d278dbdd6a787de1fbf66dc226a9687d242ad0bbc7238e30fcf558f39169",
    "stage_i/recall_report.json": "4cbdde90c2af3a27969bbed3ae8526c6fbfa65bcd75bfaa2332710a4d2bb39ee",
    "stage_iii_3/recall_report.json": "c11b5bc9271a43c044ec490ba0106e774b19e12ed3c50a24040cf623f39334d7",
}
RECALL_AT_K_SHA256 = "197f470253051603a5fab1dea2fceca403cb6475596e630cbf471aed7e531a17"

# 原稿（Table 2）で 95% CI を報告している比較。
# (per_gene_hits.csv の method 名, 原稿での名前, 出典の評価, その評価の JSON での baseline 名)
COMPARISONS = [
    ("opentargets", "Open Targets (frozen, 26.06)", "stage_i", "opentargets"),
    ("opentargets_nolit", "Open Targets without literature evidence", "stage_i", "opentargets_nolit"),
    ("cooccurrence", "PubMed co-occurrence", "stage_i", "cooccurrence"),
    ("closed_book_claude", "Closed-book Claude Opus 5 (registered)", "stage_i", "closed_book_llm"),
    ("closed_book_gpt6astra", "Closed-book GPT-6 Astra (Addendum 1)", "stage_iii_3", "closed_book_gpt6astra"),
    ("closed_book_gemma4_31b", "Closed-book Gemma 4 31B (Addendum 1)", "stage_iii_3", "closed_book_gemma4_31b"),
]
# 段階 iii-3 の closed_book_llm は段階 i と同じ順位ファイル（指紋で確認）。原稿の Claude 行は段階 i。


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def check(cond: bool, msg: str) -> None:
    if not cond:
        raise SystemExit(f"CHECK FAILED: {msg}")


# ---------------------------------------------------------------- bootstrap

def frozen_bootstrap_diff_ci(hits_a: np.ndarray, hits_b: np.ndarray,
                             n_boot: int = N_BOOT, alpha: float = ALPHA) -> tuple[float, float]:
    """eval/recall_at_k.py l.198–207 の bootstrap_diff_ci と同じ手順（書き写し。import はしない）。"""
    rng = np.random.default_rng(SEED)
    n = len(hits_a)
    idx = rng.integers(0, n, size=(n_boot, n))
    diffs = hits_a[idx].mean(axis=1) - hits_b[idx].mean(axis=1)
    lo, hi = np.quantile(diffs, [alpha / 2, 1 - alpha / 2])
    return float(lo), float(hi)


def unit_bootstrap(hits_a: np.ndarray, hits_b: np.ndarray, units: list[np.ndarray],
                   n_boot: int = N_BOOT, alpha: float = ALPHA) -> tuple[float, float, np.ndarray]:
    """単位（units：標的の添字の配列のリスト）を復元抽出し、選ばれた単位の標的をすべて含めて
    recall の差を計算する。単位が 1 標的ずつなら凍結版と同じ乱数・同じ計算になる。"""
    rng = np.random.default_rng(SEED)
    m = len(units)
    draw = rng.integers(0, m, size=(n_boot, m))
    diffs = np.empty(n_boot)
    for r in range(n_boot):
        idx = np.concatenate([units[u] for u in draw[r]])
        diffs[r] = hits_a[idx].mean() - hits_b[idx].mean()
    lo, hi = np.quantile(diffs, [alpha / 2, 1 - alpha / 2])
    return float(lo), float(hi), diffs


# ---------------------------------------------------------------- independent checks

def weak_compositions(n: int, m: int) -> np.ndarray:
    """n を m 個の非負整数に分ける組合せすべて（行 = 各クラスターが選ばれた回数）。"""
    rows = np.zeros((1, 0), dtype=np.int8)
    rem = np.array([n], dtype=np.int64)
    for _ in range(m - 1):
        reps = rem + 1
        rows = np.repeat(rows, reps, axis=0)
        starts = np.repeat(np.cumsum(reps) - reps, reps)
        vals = np.arange(int(reps.sum())) - starts
        rows = np.hstack([rows, vals[:, None].astype(np.int8)])
        rem = np.repeat(rem, reps) - vals
    return np.hstack([rows, rem[:, None].astype(np.int8)])


def coldot(comps: np.ndarray, v) -> np.ndarray:
    """comps @ v を列ごとに足す（int8 の大きな行列を丸ごと int64 に広げないため）。"""
    out = np.zeros(len(comps), dtype=np.int64)
    for j, x in enumerate(v):
        if x:
            out += comps[:, j].astype(np.int64) * int(x)
    return out


def exact_quantiles(values: np.ndarray, probs: np.ndarray, qs: tuple[float, ...]) -> list[float]:
    """離散分布の分位点（累積確率が q 以上になる最小の値）。"""
    order = np.argsort(values, kind="stable")
    v, cp = values[order], np.cumsum(probs[order])
    return [float(v[np.searchsorted(cp, q - 1e-12, side="left")]) for q in qs]


def block_perm(a: np.ndarray, b: np.ndarray, blocks: list[str]) -> tuple[int, int, float]:
    """符号反転の並べ替え検定（全数列挙）を自分で書いたもの（寄託物の値との照合用）。"""
    d = a.astype(int) - b.astype(int)
    uniq = sorted(set(blocks))
    contrib = [int(d[[i for i, x in enumerate(blocks) if x == u]].sum()) for u in uniq]
    eff = [c for c in contrib if c != 0]
    t = sum(contrib)
    if not eff:
        return 0, t, 1.0
    ge = sum(1 for s in itertools.product((1, -1), repeat=len(eff))
             if sum(e * x for e, x in zip(eff, s)) >= t)
    return len(eff), t, ge / 2 ** len(eff)


# ---------------------------------------------------------------- main

def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--gold", type=Path, required=True)
    ap.add_argument("--deposit", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()

    paths = {
        "gold_set.csv": a.gold,
        "per_gene_hits.csv": a.deposit / "eval_records/stage_iii_5_external_sets/per_gene_hits.csv",
        "external_set_report.json": a.deposit / "eval_records/stage_iii_5_external_sets/external_set_report.json",
        "stage_i/recall_report.json": a.deposit / "eval_records/stage_i_20261116/recall_report.json",
        "stage_iii_3/recall_report.json": a.deposit / "eval_records/stage_iii_3_closed_book_non_anthropic/recall_report.json",
    }
    print("== (0) inputs")
    for name, p in paths.items():
        h = sha256_file(p)
        check(h == EXPECTED_SHA256[name], f"SHA-256 of {name}: {h}")
        print(f"  {name}: SHA-256 {h}  OK")

    # gold set: CSV の行の順（recall_at_k.py と同じ順）
    with open(a.gold, encoding="utf-8", newline="") as f:
        g = list(csv.DictReader(f))
    gold = [r["symbol"].strip().upper() for r in g]
    cluster = [r["cluster"] for r in g]
    source = [r["source_id"] for r in g]
    check(len(gold) == 20 and len(set(cluster)) == 13 and len(set(source)) == 14, "20 targets / 13 clusters / 14 sources")
    clusters_sorted = sorted(set(cluster))
    cluster_units = [np.array([i for i, c in enumerate(cluster) if c == u]) for u in clusters_sorted]
    target_units = [np.array([i]) for i in range(20)]
    print(f"  gold: {len(gold)} targets, {len(clusters_sorted)} clusters (sizes "
          f"{[len(u) for u in cluster_units]}), {len(set(source))} sources")

    # 標的ごとの当たり外れ
    hits: dict[tuple[str, int], np.ndarray] = {}
    with open(paths["per_gene_hits.csv"], encoding="utf-8", newline="") as f:
        rows = [r for r in csv.DictReader(f) if r["set"] == "gold20"]
    by = {}
    for r in rows:
        by.setdefault((r["method"], int(r["k"])), {})[r["symbol"].strip().upper()] = r["hit"]
    for key, d in by.items():
        check(sorted(d) == sorted(gold) and len(d) == 20, f"per_gene_hits gold20 rows for {key}")
        check(set(d.values()) <= {"0", "1"}, f"hit values for {key}")
        hits[key] = np.array([d[s] == "1" for s in gold], dtype=bool)
    print(f"  per_gene_hits gold20: {len(rows)} rows, {len(by)} (method, k) pairs")

    rep = {"stage_i": json.loads(paths["stage_i/recall_report.json"].read_text(encoding="utf-8")),
           "stage_iii_3": json.loads(paths["stage_iii_3/recall_report.json"].read_text(encoding="utf-8"))}
    ext = json.loads(paths["external_set_report.json"].read_text(encoding="utf-8"))["provenance"]
    check(ext["tie_handling"] == "total" and ext["recall_at_k_sha256"] == RECALL_AT_K_SHA256
          and ext["gold_sha256"] == EXPECTED_SHA256["gold_set.csv"], "stage iii-5 provenance")
    for sname, r in rep.items():
        pv = r["provenance"]
        check(pv["code_sha256"] == RECALL_AT_K_SHA256 and pv["gold_sha256"] == EXPECTED_SHA256["gold_set.csv"]
              and pv["bootstrap_seed"] == SEED, f"{sname} provenance")
        check(pv["ranking_sha256"] == ext["rankings_sha256"]["ours"], f"{sname} pipeline ranking = stage iii-5 'ours'")
    for method, _, sname, bname in COMPARISONS:
        check(rep[sname]["provenance"]["baseline_sha256"][bname] == ext["rankings_sha256"][method],
              f"ranking file of {method}: stage iii-5 vs {sname}")
    check(rep["stage_iii_3"]["provenance"]["baseline_sha256"]["closed_book_llm"]
          == rep["stage_i"]["provenance"]["baseline_sha256"]["closed_book_llm"], "Claude ranking same in i and iii-3")
    print("  ranking fingerprints: stage iii-5 = stage i / iii-3 for the pipeline and all 6 comparators  OK")

    # per_gene_hits から評価の出力の値が再現するか
    n_checked = 0
    for sname, r in rep.items():
        for prim in r["primary"]:
            k = prim["k"]
            ours = hits[("ours", k)]
            hb = prim["hits_by_target"]
            check([bool(hb[s]) for s in gold] == ours.tolist(), f"{sname} k={k} pipeline hits_by_target")
            check(int(ours.sum()) == prim["n_hit"], f"{sname} k={k} n_hit")
            for cname in ("cluster_collapsed", "source_collapsed"):
                grp = cluster if cname == "cluster_collapsed" else source
                col = [bool(ours[[i for i, x in enumerate(grp) if x == u]].any()) for u in sorted(set(grp))]
                check(sum(col) == prim["sensitivity"][cname]["n_hit"], f"{sname} k={k} {cname}")
            for method, _, s2, bname in COMPARISONS:
                if bname not in prim["baselines"]:
                    continue
                bh = hits[(method, k)]
                br = prim["baselines"][bname]
                check(abs(bh.mean() - br["recall_at_k"]) < 1e-12, f"{sname} k={k} {bname} recall")
                mc = br["mcnemar"]
                check(int((ours & ~bh).sum()) == mc["only_ours"] and int((~ours & bh).sum()) == mc["only_baseline"],
                      f"{sname} k={k} {bname} McNemar counts")
                for pname, grp in (("permutation_by_source", source), ("permutation_by_cluster", cluster)):
                    be, t, p = block_perm(ours, bh, grp)
                    pr = br[pname]
                    check(be == pr["B_eff"] and t == pr["statistic"] and abs(p - pr["p_onesided"]) < 1e-12,
                          f"{sname} k={k} {bname} {pname}")
                check(ours.mean() - bh.mean() == br["diff_point"], f"{sname} k={k} {bname} diff_point")
                for subname, sub in prim["subsets"].items():
                    m = np.array([s not in set(sub["targets_excluded"]) for s in gold])
                    sb = sub["baselines"][bname]
                    check(abs(bh[m].mean() - sb["recall_at_k"]) < 1e-12
                          and int((ours[m] & ~bh[m]).sum()) == sb["mcnemar"]["only_ours"]
                          and int((~ours[m] & bh[m]).sum()) == sb["mcnemar"]["only_baseline"],
                          f"{sname} k={k} {bname} subset {subname}")
                n_checked += 1
    print(f"  per-target hits reproduce recall, McNemar counts, source/cluster permutation (B_eff, T, P), "
          f"diff_point and 3 subsets for {n_checked} (report, k, comparator) entries  OK")

    # 厳密分布（確かめ 4）の準備
    comps = weak_compositions(13, 13)
    check(len(comps) == math.comb(25, 12), "number of compositions")
    lf = np.array([math.lgamma(i + 1) for i in range(14)])
    logp = np.full(len(comps), lf[13] - 13 * math.log(13))
    for j in range(comps.shape[1]):
        logp -= lf[comps[:, j]]
    probs = np.exp(logp)
    check(abs(probs.sum() - 1) < 1e-9, "multinomial probabilities sum to 1")
    sizes = [len(u) for u in cluster_units]
    sn = coldot(comps, sizes)
    check(int(sn.min()) >= 13, "every resample has at least 13 targets")

    out_rows = []
    print("\n== bootstrap (B = %d, seed = %d, percentile 2.5%% / 97.5%%, numpy %s)" % (N_BOOT, SEED, np.__version__))
    for method, label, sname, bname in COMPARISONS:
        for k in KS:
            prim = next(p for p in rep[sname]["primary"] if p["k"] == k)
            br = prim["baselines"][bname]
            ha, hb = hits[("ours", k)], hits[(method, k)]
            # 確かめ (1)：1 標的ずつ（凍結版と同じ単位）
            t_lo, t_hi, _ = unit_bootstrap(ha, hb, target_units)
            f_lo, f_hi = frozen_bootstrap_diff_ci(ha, hb)
            same_as_frozen = (t_lo, t_hi) == (f_lo, f_hi)
            reproduced = (t_lo, t_hi) == (br["diff_ci_low"], br["diff_ci_high"]) and br["n_boot"] == N_BOOT
            # 登録どおり：クラスター単位
            c_lo, c_hi, _ = unit_bootstrap(ha, hb, cluster_units)
            # 確かめ (2)：点推定
            point = float(ha.mean() - hb.mean())
            point_ok = point == br["diff_point"] and abs(point - (int(ha.sum()) - int(hb.sum())) / 20) < 1e-12
            # 確かめ (4)：B = ∞ の厳密分布
            sa = coldot(comps, [int(ha[u].sum()) for u in cluster_units])
            sb = coldot(comps, [int(hb[u].sum()) for u in cluster_units])
            e_lo, e_hi = exact_quantiles(sa / sn - sb / sn, probs, (ALPHA / 2, 1 - ALPHA / 2))
            row = {
                "comparison": f"pipeline minus {label}",
                "comparator_key": method,
                "source_report": {"stage_i": "eval_records/stage_i_20261116/recall_report.json",
                                  "stage_iii_3": "eval_records/stage_iii_3_closed_book_non_anthropic/recall_report.json"}[sname],
                "k": k,
                "hits_pipeline": int(ha.sum()),
                "hits_comparator": int(hb.sum()),
                "diff_point": round(point, 6),
                "ci_registered_cluster_low": round(c_lo, 6),
                "ci_registered_cluster_high": round(c_hi, 6),
                "ci_target_level_deposited_low": round(br["diff_ci_low"], 6),
                "ci_target_level_deposited_high": round(br["diff_ci_high"], 6),
                "width_cluster": round(c_hi - c_lo, 6),
                "width_target_level": round(br["diff_ci_high"] - br["diff_ci_low"], 6),
                "cluster_wider": c_hi - c_lo > br["diff_ci_high"] - br["diff_ci_low"] + 1e-12,
                "check1_target_level_reproduced": reproduced and same_as_frozen,
                "check2_point_equals_observed": point_ok,
                "check4_exact_cluster_low_Binf": round(e_lo, 6),
                "check4_exact_cluster_high_Binf": round(e_hi, 6),
                "n_boot": N_BOOT,
                "seed": SEED,
                "interval": "percentile, numpy.quantile linear, 2.5%/97.5%",
                "resampling_unit_registered": "13 clusters (all targets of each drawn cluster)",
                "resampling_unit_deposited": "20 targets individually",
            }
            out_rows.append(row)
            print(f"  {method:<24} k={k:<3} diff {point:+.4f} | cluster [{c_lo:+.4f}, {c_hi:+.4f}] "
                  f"| target (deposited) [{br['diff_ci_low']:+.4f}, {br['diff_ci_high']:+.4f}] "
                  f"reproduced={reproduced and same_as_frozen} point_ok={point_ok} "
                  f"wider={row['cluster_wider']} | exact B=inf [{e_lo:+.4f}, {e_hi:+.4f}]")

    check(all(r["check1_target_level_reproduced"] for r in out_rows), "check (1) failed for some comparison")
    check(all(r["check2_point_equals_observed"] for r in out_rows), "check (2) failed for some comparison")

    a.out.parent.mkdir(parents=True, exist_ok=True)
    with open(a.out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0]))
        w.writeheader()
        w.writerows(out_rows)
    print(f"\n-> {a.out.name}  ({len(out_rows)} rows)")
    print("=== DONE ===")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
