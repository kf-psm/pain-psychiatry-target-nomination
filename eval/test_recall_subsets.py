#!/usr/bin/env python
"""
test_recall_subsets.py — recall_at_k.py の副次解析・感度分析の部分集合（OSF §7-5 ③⑤⑥）のテスト
（**作り物の正解セットだけを使う。gold_set.csv を開かない**）

  R1 --recoverable を渡しても渡さなくても、主解析（recall・McNemar）は 1 桁も変わらない
  R2 部分集合の大きさ：③ SLC6A4 除外・⑤ yes のみ・⑥ no を除く が判定の表どおり
  R3 部分集合の McNemar を、手で数えた不一致の組から独立に計算した値と一致させる
  R4 --recoverable の表が gold_set.csv の列と違う標的を、出力に記録する
  R5 表に無い正解標的・決めた語以外の判定は止める

実行:  python eval/test_recall_subsets.py
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

from scipy.stats import binomtest

HERE = Path(__file__).resolve().parent
PASS, FAIL = "✓ PASS", "✗ FAIL"
results: list[tuple[str, bool, str]] = []


def rec(name, ok, detail=""):
    results.append((name, ok, detail))
    print(f"{PASS if ok else FAIL}  {name}" + (f"  — {detail}" if detail else ""))


# 作り物の母集団 30 遺伝子・正解 6 標的（SLC6A4 を含む）
UNI = [f"SYNG{i:02d}" for i in range(24)] + ["SLC6A4", "SYNA", "SYNB", "SYNC", "SYND", "SYNE"]
GOLD = [("SLC6A4", "c1", "s1", "uncertain"), ("SYNA", "c1", "s1", "yes"), ("SYNB", "c2", "s2", "yes"),
        ("SYNC", "c2", "s3", "yes"), ("SYND", "c3", "s4", "no"), ("SYNE", "c3", "s5", "yes")]
# 自手法：SLC6A4・SYNA・SYNB・SYND が上位 / baseline：SYNA・SYNC が上位
OURS_TOP = ["SLC6A4", "SYNA", "SYNB", "SYND"]
BASE_TOP = ["SYNA", "SYNC"]


def write_rank(path: Path, top: list[str]) -> None:
    rows = ["symbol,score"]
    rest = [g for g in UNI if g not in top]
    for i, g in enumerate(top):
        rows.append(f"{g},{100 - i}")
    for i, g in enumerate(rest):
        rows.append(f"{g},{0.5 - i * 0.01:.3f}")
    path.write_text("\n".join(rows) + "\n", encoding="utf-8")


def run(td: Path, extra: list[str]) -> tuple[int, dict | None, str]:
    out = td / f"rep_{len(list(td.glob('rep_*')))}.json"
    cmd = [sys.executable, str(HERE / "recall_at_k.py"), "--ranking", str(td / "ours.csv"),
           "--baseline", f"OT={td / 'base.csv'}", "--gold", str(td / "gold_synth.csv"),
           "--universe", str(td / "uni.txt"), "--k", "4", "--out", str(out)] + extra
    p = subprocess.run(cmd, capture_output=True, text=True)
    return p.returncode, (json.loads(out.read_text(encoding="utf-8")) if out.exists() else None), p.stdout + p.stderr


def main():
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        (td / "uni.txt").write_text("\n".join(UNI) + "\n", encoding="utf-8")
        (td / "gold_synth.csv").write_text("symbol,cluster,source_id,recoverable_outside_denylist\n" +
                                           "\n".join(",".join(r) for r in GOLD) + "\n", encoding="utf-8")
        write_rank(td / "ours.csv", OURS_TOP)
        write_rank(td / "base.csv", BASE_TOP)
        # 再判定の表：SLC6A4 を uncertain → yes に（実際の 2026-10-22 の更新と同じ形）
        (td / "rj.tsv").write_text("symbol\tjudgment\n" + "\n".join(
            f"{s}\t{'yes' if s == 'SLC6A4' else j}" for s, _, _, j in GOLD) + "\n", encoding="utf-8")

        rc0, r0, log0 = run(td, [])
        rc1, r1, log1 = run(td, ["--recoverable", str(td / "rj.tsv")])
        p0, p1 = r0["primary"][0], r1["primary"][0]
        rec("R1 --recoverable の有無で主解析（recall・McNemar）は変わらない",
            rc0 == 0 and rc1 == 0 and p0["recall_at_k"] == p1["recall_at_k"]
            and p0["baselines"]["OT"]["mcnemar"] == p1["baselines"]["OT"]["mcnemar"],
            f"recall {p0['recall_at_k']:.3f}・McNemar {p0['baselines']['OT']['mcnemar']['p_onesided']:.3f}")

        s0, s1 = p0["subsets"], p1["subsets"]
        rec("R2 部分集合の大きさが判定の表どおり（③ 5・⑤ 4→5・⑥ 5）",
            (s0["exclude_SLC6A4"]["n"], s0["recoverable_yes_only"]["n"], s0["exclude_recoverable_no"]["n"]) == (5, 4, 5)
            and (s1["exclude_SLC6A4"]["n"], s1["recoverable_yes_only"]["n"], s1["exclude_recoverable_no"]["n"]) == (5, 5, 5)
            and s1["exclude_recoverable_no"]["targets_excluded"] == ["SYND"],
            f"列のまま {s0['recoverable_yes_only']['n']} → 表 {s1['recoverable_yes_only']['n']}")

        # ⑤（表）= SLC6A4, SYNA, SYNB, SYNC, SYNE。自手法の的中 = SLC6A4,SYNA,SYNB／baseline = SYNA,SYNC
        # 自手法のみ b = SLC6A4,SYNB = 2、baseline のみ c = SYNC = 1
        want = binomtest(2, 3, 0.5, alternative="greater").pvalue
        m = s1["recoverable_yes_only"]["baselines"]["OT"]["mcnemar"]
        rec("R3 部分集合の McNemar が手計算の不一致の組（自手法のみ 2・baseline のみ 1）と一致",
            m["only_ours"] == 2 and m["only_baseline"] == 1 and abs(m["p_onesided"] - want) < 1e-12,
            f"p = {m['p_onesided']:.4f}（手計算 {want:.4f}）")

        rs = r1["provenance"]["recoverable"]
        rec("R4 表が gold の列と違う標的を記録する", rs["differs_from_gold_column"] == ["SLC6A4"] and len(rs["sha256"]) == 64,
            str(rs["differs_from_gold_column"]))

        (td / "rj_bad1.tsv").write_text("symbol\tjudgment\nSYNA\tyes\n", encoding="utf-8")
        (td / "rj_bad2.tsv").write_text("symbol\tjudgment\n" + "\n".join(f"{s}\tmaybe" for s, *_ in GOLD) + "\n", encoding="utf-8")
        rc2, _, l2 = run(td, ["--recoverable", str(td / "rj_bad1.tsv")])
        rc3, _, l3 = run(td, ["--recoverable", str(td / "rj_bad2.tsv")])
        rec("R5 表に無い正解標的・決めた語以外の判定は止める", rc2 != 0 and rc3 != 0 and "無い gold" in l2 and "yes / uncertain / no" in l3)

    n_fail = sum(1 for _, ok, _ in results if not ok)
    print("\n" + "=" * 66)
    print(f"結果: {len(results) - n_fail}/{len(results)} PASS")
    print("=== DONE ===")
    sys.exit(1 if n_fail else 0)


if __name__ == "__main__":
    main()
