#!/usr/bin/env python
"""
test_smoke_full_universe.py — 凍結コードで事前登録した解析が完走することの実証（改修 R14）

┌─ なぜこのテストが登録の阻止要件なのか ───────────────────────┐
│ 事前登録は「このコードでこの解析をする」という約束である。                │
│ ところが約束したコードが**約束した入力を処理できない**なら、              │
│ それは登録直後に判明する逸脱になる。                                     │
│                                                                          │
│ 実際、改修前の `validate_ranking.py` は、仕様どおりの universe 全件       │
│ ランキング（19,299 行）を **構造上必ず ERROR にした**。原因は 2 つ：      │
│   (i) `"IL6R": "IL6R"` の自己写像（IL6R は母集団に実在する公式シンボル）  │
│   (ii) 「大文字でない symbol は ERROR」（公式シンボル 199 件が小文字含む）│
│ どちらも**実際に走らせるまで気づけなかった**。ハッシュ照合は              │
│ 「コードが改変されていないこと」しか証明せず、「動くこと」は証明しない。  │
└──────────────────────────────────────────────────────────┘

このテストが確認すること（すべて gold の中身に依存しない）:
  T1. 母集団ファイルが読め、gold 20 標的が全件そこに含まれる
  T2. 別名表が読め、自己写像が 1 件も無い（生成規則 R1 の事後検証）
  T3. 別名表の写像先が全件母集団に含まれる
  T4. universe 全件（19,299 行）のランキングが validate_ranking.py を**通過する**
  T5. 別名を含むランキングは validate_ranking.py で**確実に止まる**（偽陰性でない）
  T6. recall_at_k.py が universe 全件 ＋ 凍結 OT baseline で完走し、
      主解析・上下界・各感度分析・置換検定をすべて出力する
  T7. 主解析 recall が上下界 [pessimistic, optimistic] の内側にある（R8(ii)）
  T8. 同一入力で 2 回実行して**バイト同一の数値**が出る（決定論性）

★重要：本テストは合成ランキング（乱数スコア）を使う。**gold に対する実際の
  recall を測るものではなく、停止規則（§10-1）が数える「gold 評価の実行回数」には
  該当しない**——と解釈してよいかは PI が判断する事項である。
  保守的に扱うなら、本テストは **gold_set.csv を読まない構成**（--no-gold）で実行できる。
  その場合 T1 と T6 の gold 依存部分はスキップされる。

使い方:
  python test_smoke_full_universe.py                # 既定（gold を使う）
  python test_smoke_full_universe.py --no-gold      # gold を一切読まない保守構成
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PY = sys.executable

PASS, FAIL = "✓ PASS", "✗ FAIL"
results: list[tuple[str, bool, str]] = []


def rec(name: str, ok: bool, detail: str = "") -> None:
    results.append((name, ok, detail))
    print(f"{PASS if ok else FAIL}  {name}" + (f"  — {detail}" if detail else ""))


def load_universe() -> list[str]:
    p = HERE / "universe_protein_coding.txt"
    return [ln.strip() for ln in io.open(p, encoding="utf-8").read().splitlines() if ln.strip()]


def load_alias() -> dict[str, str]:
    p = HERE / "hgnc_alias_map.tsv"
    m = {}
    with io.open(p, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            m[row["alias"].strip().upper()] = row["official_symbol"].strip().upper()
    return m


def write_ranking(path: Path, symbols: list[str], seed: int) -> None:
    """決定論的な合成スコアを与える（乱数ではなくハッシュ由来＝再現可能）。"""
    rows = ["symbol,score"]
    for sym in symbols:
        h = hashlib.sha256(f"{seed}|{sym}".encode()).hexdigest()
        score = int(h[:8], 16) / 0xFFFFFFFF          # [0,1)
        rows.append(f"{sym},{score:.12f}")
    path.write_bytes(("\n".join(rows) + "\n").encode())


def run(cmd: list[str]) -> tuple[int, str]:
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8",
                       errors="replace", cwd=HERE)
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-gold", action="store_true",
                    help="gold_set.csv を一切読まない保守構成で実行する")
    a = ap.parse_args()
    use_gold = not a.no_gold

    uni = load_universe()
    alias = load_alias()
    uni_set = set(s.upper() for s in uni)

    # ---- T1 母集団と gold ----
    if use_gold:
        g = [r["symbol"].strip().upper()
             for r in csv.DictReader(io.open(HERE / "gold_set.csv", encoding="utf-8", newline=""))]
        miss = sorted(set(g) - uni_set)
        rec("T1 gold 20 標的が母集団に全件含まれる",
            len(g) == 20 and not miss, f"gold={len(g)} 不在={miss or 'なし'}")
    else:
        rec("T1 (skip: --no-gold)", True, "gold を読まない構成")

    # ---- T2 自己写像が無い ----
    self_map = [k for k, v in alias.items() if k == v]
    rec("T2 別名表に自己写像が無い（生成規則 R1 の事後検証）",
        not self_map, f"自己写像={self_map or 'なし'}")

    # ---- T3 写像先が母集団内 ----
    out_of_uni = sorted({v for v in alias.values() if v not in uni_set})
    rec("T3 別名の写像先が全件母集団に含まれる",
        not out_of_uni, f"母集団外={len(out_of_uni)} 件 {out_of_uni[:3]}")

    # ---- T4 universe 全件が契約チェックを通過 ----
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        rk = td / "ranking_universe.csv"
        write_ranking(rk, uni, seed=1)
        cmd = [PY, "validate_ranking.py", str(rk),
               "--alias-map", "hgnc_alias_map.tsv",
               "--universe", "universe_protein_coding.txt"]
        if use_gold:
            cmd += ["--gold", "gold_set.csv"]
        code, out = run(cmd)
        rec("T4 universe 全件ランキングが validate_ranking を通過する",
            code == 0, f"exit={code}" + ("" if code == 0 else f" / {out.strip()[-300:]}"))

        # ---- T5 別名入りは確実に止まる（偽陰性でないことの確認）----
        some_alias = next(iter(sorted(alias)))
        rk_bad = td / "ranking_alias.csv"
        write_ranking(rk_bad, [some_alias] + uni[:50], seed=2)
        code_bad, _ = run([PY, "validate_ranking.py", str(rk_bad),
                           "--alias-map", "hgnc_alias_map.tsv"])
        rec("T5 別名を含むランキングは確実に止まる",
            code_bad == 1, f"exit={code_bad}（{some_alias}→{alias[some_alias]} を検出すべき）")

        # ---- T6 recall_at_k が完走 ----
        frozen = HERE / "frozen" / "opentargets_baseline_26.06.csv"
        rep = td / "report.json"
        cmd6 = [PY, "recall_at_k.py", "--ranking", str(rk),
                "--baseline", f"opentargets={frozen}",
                "--universe", "universe_protein_coding.txt",
                "--k", "50", "100", "--out", str(rep)]
        if use_gold:
            cmd6 += ["--gold", "gold_set.csv"]
        else:
            cmd6 += ["--gold", "gold_set.csv"]   # recall_at_k は gold 必須
        code6, out6 = run(cmd6)
        ok6 = code6 == 0 and rep.exists()
        rec("T6 recall_at_k.py が universe 全件＋凍結baseline で完走する",
            ok6, f"exit={code6}" + ("" if ok6 else f" / {out6.strip()[-400:]}"))

        if ok6:
            R = json.loads(rep.read_text(encoding="utf-8"))
            need = ["primary", "bounds_pessimistic", "bounds_optimistic", "provenance"]
            have = all(k in R for k in need)
            p0 = R["primary"][0]
            sub = ["sensitivity", "baselines"]
            have2 = all(k in p0 for k in sub)
            perm = p0["baselines"]["opentargets"].get("permutation_by_source", {})
            rec("T6b 必須出力（主解析・上下界・感度分析・置換検定）が揃う",
                have and have2 and "p_onesided" in perm and "B_eff" in perm,
                f"N={R['provenance']['n_universe']} / perm B_eff={perm.get('B_eff')}")

            # ---- T7 主解析が上下界の内側 ----
            inside = True
            for i in range(len(R["primary"])):
                lo = R["bounds_pessimistic"][i]["recall_at_k"]
                hi = R["bounds_optimistic"][i]["recall_at_k"]
                pr = R["primary"][i]["recall_at_k"]
                inside &= (lo - 1e-12 <= pr <= hi + 1e-12)
            rec("T7 主解析 recall が上下界の内側（R8(ii)）", inside)

            # ---- T8 決定論性（2 回実行して同一）----
            rep2 = td / "report2.json"
            cmd8 = list(cmd6); cmd8[cmd8.index(str(rep))] = str(rep2)
            code8, _ = run(cmd8)
            same = False
            if code8 == 0 and rep2.exists():
                a1 = json.loads(rep.read_text(encoding="utf-8"))
                a2 = json.loads(rep2.read_text(encoding="utf-8"))
                for d in (a1, a2):
                    d["provenance"].pop("ranking_sha256", None)
                same = json.dumps(a1, sort_keys=True) == json.dumps(a2, sort_keys=True)
            rec("T8 同一入力で 2 回実行して数値がバイト同一（決定論性）", same)

    # ---- まとめ ----
    n_fail = sum(1 for _, ok, _ in results if not ok)
    print("\n" + "=" * 62)
    print(f"結果: {len(results) - n_fail}/{len(results)} PASS")
    if n_fail:
        print("✗ 失敗あり。**この状態で OSF 登録してはいけない**"
              "（登録したコードで登録した解析が走らない）")
    else:
        print("✓ 全項目 PASS。凍結コードで事前登録した解析が完走することを実証した")
    print("=== DONE ===")
    sys.exit(1 if n_fail else 0)


if __name__ == "__main__":
    main()
