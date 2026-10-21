#!/usr/bin/env python
"""
test_combine_layers.py — 3 層の統合スクリプトのテスト（作り物の 6 遺伝子だけを使う）

確かめること:
  C1 主解析の点が、分数で独立に計算した値と一致する（順位パーセンタイル → 1/3 ずつ）
  C2 数学的に同じ点（例 4/9 を 2 通りの足し算で作る）が同じ値として書き出される
  C3 rank 列が recall_at_k.py の全順序（score の降順 → 同点は固定 salt の SHA-256 昇順）と一致する
  C4 weight 感度分析 6 通りの重みが登録どおりで、どれも分数での独立計算と一致する
  C5 層ファイルが無ければ、その層は全遺伝子 0（層クローズ規則）で、状態が記録される
  C6 層ファイルが壊れていれば 0 にせず止まる（遺伝子の欠落・負の値・3 層とも無い）
  C7 2 回の実行でバイト単位に同じ出力
  C8 出力が validate_ranking.py の契約を満たす

実行:  python pipeline/test_combine_layers.py
"""
from __future__ import annotations

import io
import sys
import tempfile
from contextlib import redirect_stdout
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "eval"))

import combine_layers as C  # noqa: E402
import recall_at_k as R  # noqa: E402
import validate_ranking as V  # noqa: E402

PASS, FAIL = "✓ PASS", "✗ FAIL"
results: list[tuple[str, bool, str]] = []


def rec(name, ok, detail=""):
    results.append((name, ok, detail))
    print(f"{PASS if ok else FAIL}  {name}" + (f"  — {detail}" if detail else ""))


UNI = ["SYNXA", "SYNXB", "SYNXC", "SYNXD", "SYNXE", "SYNXF"]
RAW = {
    "L1": {"SYNXA": 3, "SYNXB": 1, "SYNXC": 1},
    "L2": {"SYNXA": 0.2, "SYNXC": 0.9, "SYNXD": 0.5},
    "L3": {"SYNXB": 2.0, "SYNXD": 1.0, "SYNXE": 0.5},
}


def frac_percentile(raw: dict[str, float]) -> dict[str, F]:
    """§6-3-1(2) を分数で独立に実装（layer_common を使わない）。"""
    pos = sorted((v, g) for g, v in raw.items() if v > 0)
    n = len(pos)
    out = {g: F(0) for g in UNI}
    i = 0
    while i < n:
        j = i
        while j + 1 < n and pos[j + 1][0] == pos[i][0]:
            j += 1
        avg = F(i + 1 + j + 1, 2)                # 同点は平均順位
        for k in range(i, j + 1):
            out[pos[k][1]] = avg / n
        i = j + 1
    return out


def expected(weights: dict[str, float]) -> dict[str, F]:
    pct = {l: frac_percentile(RAW[l]) for l in C.LAYERS}
    w = {l: F(weights[l]) for l in C.LAYERS}
    return {g: sum(w[l] * pct[l][g] for l in C.LAYERS) for g in UNI}


def write_layers(d: Path, skip=()):
    d.mkdir(parents=True, exist_ok=True)
    for l in C.LAYERS:
        if l in skip:
            continue
        rows = ["symbol,raw_score"] + [f"{g},{RAW[l].get(g, 0)}" for g in sorted(UNI)]
        (d / C.REGISTERED_PATHS[l]).write_text("\n".join(rows) + "\n", encoding="utf-8")


def run(d: Path):
    paths = {l: d / C.REGISTERED_PATHS[l] for l in C.LAYERS}
    return C.run(d, paths, d / "universe.txt")


def read(p: Path):
    import pandas as pd
    return pd.read_csv(p, dtype={"symbol": str})


def main():
    with tempfile.TemporaryDirectory() as td:
        d = Path(td) / "out"
        write_layers(d)
        (d / "universe.txt").write_text("\n".join(UNI) + "\n", encoding="utf-8")
        prov = run(d)
        df = read(d / "pipeline_ranking.csv").set_index("symbol")

        # ---- C1 ----
        exp = expected(C.MAIN_WEIGHTS)
        txt = {ln.split(",")[0]: ln.split(",")[1] for ln in
               (d / "pipeline_ranking.csv").read_text(encoding="utf-8").splitlines()[1:]}
        bad = [g for g in UNI if txt[g] != repr(float(exp[g]))]
        rec("C1 主解析の点が、分数での独立計算を小数にしたものと 1 桁残らず一致", not bad,
            ", ".join(f"{g[-1]}={exp[g]}" for g in UNI) + (f" 不一致 {bad}" if bad else ""))

        # ---- C2 ----
        raw_text = (d / "pipeline_ranking.csv").read_text(encoding="utf-8").splitlines()
        sc = {ln.split(",")[0]: ln.split(",")[1] for ln in raw_text[1:]}
        rec("C2 数学的に同じ点（A と D は 4/9、B と C は 1/2）が同じ文字列で書き出される",
            sc["SYNXA"] == sc["SYNXD"] and sc["SYNXB"] == sc["SYNXC"],
            f"A={sc['SYNXA']} D={sc['SYNXD']} / B={sc['SYNXB']} C={sc['SYNXC']}")

        # ---- C3 ----
        rr = R.build_ranking(d / "pipeline_ranking.csv", None, "symbol", "score")
        ok3 = all(int(rr.at[g.upper(), "rank_total"]) == int(df.at[g, "rank"]) for g in UNI)
        rec("C3 rank 列が recall_at_k.py の全順序と一致し、同点の salt も同じ",
            ok3 and C.TIEBREAK_SALT == R.TIEBREAK_SALT,
            " > ".join(df.sort_values("rank").index.str[-1]))

        # ---- C4 ----
        sw = C.sensitivity_weights()
        want = {"drop_L1": (0, .5, .5), "drop_L2": (.5, 0, .5), "drop_L3": (.5, .5, 0),
                "heavy_L1": (.5, .25, .25), "heavy_L2": (.25, .5, .25), "heavy_L3": (.25, .25, .5)}
        ok4 = set(sw) == set(want) and all(tuple(sw[k][l] for l in C.LAYERS) == want[k] for k in want)
        worst = 0.0
        for k in want:
            tk = {ln.split(",")[0]: ln.split(",")[1] for ln in
                  (d / "sensitivity" / f"pipeline_ranking_{k}.csv").read_text(encoding="utf-8").splitlines()[1:]}
            ek = expected(sw[k])
            worst += sum(tk[g] != repr(float(ek[g])) for g in UNI)
        rec("C4 感度分析 6 通りの重みが登録どおりで、点が分数での独立計算と 1 桁残らず一致",
            ok4 and worst == 0, f"不一致 {int(worst)} 件（6 通り × 6 遺伝子）")

        # ---- C7 ----
        b1 = (d / "pipeline_ranking.csv").read_bytes()
        run(d)
        rec("C7 2 回の実行でバイト単位に同じ出力", b1 == (d / "pipeline_ranking.csv").read_bytes())

        # ---- C8 ----
        am = Path(td) / "alias.tsv"
        am.write_text("alias\tofficial_symbol\nSYNXOLD\tSYNXA\n", encoding="utf-8")
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = V.check(d / "pipeline_ranking.csv", None, am, d / "universe.txt")
        rec("C8 出力が validate_ranking.py の契約を満たす", rc == 0,
            buf.getvalue().strip().splitlines()[-1])

        # ---- C5 ----
        d5 = Path(td) / "out5"
        write_layers(d5, skip=("L3",))
        (d5 / "universe.txt").write_text("\n".join(UNI) + "\n", encoding="utf-8")
        p5 = run(d5)
        df5 = read(d5 / "pipeline_ranking.csv").set_index("symbol")
        rec("C5 層ファイルが無ければその層は全遺伝子 0（層クローズ規則）で、状態が記録される",
            p5["layers"]["L3"]["status"].startswith("missing") and (df5["s_L3"] == 0).all()
            and df5.at["SYNXE", "score"] == 0 and p5["layers"]["L1"]["status"] == "present",
            p5["layers"]["L3"]["status"])

        # ---- C6 ----
        msgs = []
        d6 = Path(td) / "out6"
        write_layers(d6)
        (d6 / "universe.txt").write_text("\n".join(UNI) + "\n", encoding="utf-8")
        p = d6 / C.REGISTERED_PATHS["L2"]
        good = p.read_text(encoding="utf-8")
        p.write_text("\n".join(good.splitlines()[:-1]) + "\n", encoding="utf-8")      # 1 遺伝子欠落
        for label in ("欠落", "負の値", "3層とも無い"):
            try:
                run(d6); msgs.append(f"{label}:通った")
            except C.CombineError:
                msgs.append(f"{label}:止まった")
            if label == "欠落":
                p.write_text(good.replace("SYNXC,0.9", "SYNXC,-0.9"), encoding="utf-8")
            elif label == "負の値":
                for l in C.LAYERS:
                    (d6 / C.REGISTERED_PATHS[l]).unlink()
        rec("C6 壊れた層ファイルは 0 にせず止まる（欠落・負の値・3 層とも無い）",
            all(m.endswith("止まった") for m in msgs), " / ".join(msgs))

    n_fail = sum(1 for _, ok, _ in results if not ok)
    print("\n" + "=" * 66)
    print(f"結果: {len(results) - n_fail}/{len(results)} PASS")
    print("=== DONE ===")
    sys.exit(1 if n_fail else 0)


if __name__ == "__main__":
    main()
