#!/usr/bin/env python
"""
validate_ranking.py — パイプライン出力（ランキングCSV）の契約チェック

なぜ必要か:
  エージェントが生成する遺伝子名は表記ゆれしうる（P2X7 / TNF-alpha / Tnf 等）。
  gold_set.csv の HGNC 公式シンボルと一致しないと、**実際は当てているのに
  recall が下がる**（性能の過小評価をバグとして埋め込む）。逆に雑に名寄せすると
  重複が生じて順位が壊れる。よって評価に入れる前に入口で止める。

契約（この形式でなければ評価しない）:
  必須列 : symbol (HGNC公式シンボル・大文字), score (float, 高いほど上位)
  任意列 : ensembl_id, evidence_layers, provenance_id
  禁止   : 重複 symbol / NaN score / 空 symbol

使い方:
  python validate_ranking.py out/pipeline_ranking.csv
  python validate_ranking.py out/pipeline_ranking.csv --gold gold_set.csv --fix-case
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import pandas as pd

REQUIRED = ["symbol", "score"]
SYMBOL_RE = re.compile(r"^[A-Z0-9][A-Z0-9\-]*$")     # HGNC シンボルの緩い形

# よくある旧名・別名 → HGNC 公式シンボル。**評価前に必ず解決する**。
# ここは網羅ではない。未知の別名は HGNC REST で解決し、都度追記する。
KNOWN_ALIASES = {
    "P2X7": "P2RX7", "P2X7R": "P2RX7",
    "TNFA": "TNF", "TNF-ALPHA": "TNF", "TNFΑ": "TNF",
    "IL-6": "IL6", "IL6R": "IL6R",           # IL6R は別遺伝子。潰さない
    "IL-1B": "IL1B", "IL1BETA": "IL1B",
    "TRKB": "NTRK2", "TRK-B": "NTRK2",
    "SERT": "SLC6A4", "5HTT": "SLC6A4", "5-HTT": "SLC6A4",
    "FKBP51": "FKBP5",
    "NR2B": "GRIN2B",
    "MOR": "OPRM1", "KOR": "OPRK1",
    "TRAP5": "ACP5",
    "IDO": "IDO1", "TDO": "TDO2",
}


def check(path: Path, gold: Path | None, fix_case: bool) -> int:
    errors: list[str] = []
    warns: list[str] = []

    df = pd.read_csv(path)

    # --- 列 ---
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        print(f"✗ 必須列がない: {missing}（必要: {REQUIRED}）")
        return 1

    # --- symbol ---
    s = df["symbol"].astype(str).str.strip()
    if fix_case:
        s = s.str.upper()
    blank = int((s == "").sum() + s.isin(["NAN", "NONE"]).sum())
    if blank:
        errors.append(f"空/NaN の symbol が {blank} 行")

    lower = int((s != s.str.upper()).sum())
    if lower:
        (errors if not fix_case else warns).append(
            f"大文字でない symbol が {lower} 行（--fix-case で正規化可）")

    bad = s[~s.str.upper().str.match(SYMBOL_RE, na=False)]
    if len(bad):
        warns.append(f"HGNC形式に見えない symbol {len(bad)} 件 例: {bad.head(5).tolist()}")

    alias_hit = sorted(set(s.str.upper()) & set(KNOWN_ALIASES))
    if alias_hit:
        errors.append(
            "旧名/別名が未解決（gold と一致せず recall を過小評価する）: "
            + ", ".join(f"{a}→{KNOWN_ALIASES[a]}" for a in alias_hit[:10]))

    dup = s.str.upper().duplicated()
    if dup.any():
        errors.append(f"重複 symbol が {int(dup.sum())} 件 例: "
                      f"{s[dup].head(5).tolist()}（順位が壊れる）")

    # --- score ---
    sc = pd.to_numeric(df["score"], errors="coerce")
    if sc.isna().any():
        errors.append(f"数値でない score が {int(sc.isna().sum())} 行")
    if len(sc.dropna()) and sc.dropna().nunique() == 1:
        errors.append("score が全て同値。順位が定義できない")
    ties = int(sc.duplicated().sum())
    if ties:
        warns.append(f"同点(tie) {ties} 件 → pessimistic/optimistic 両方の "
                     f"recall が出力される（事前登録 §8-2）")

    # --- gold 被覆 ---
    if gold:
        g = pd.read_csv(gold)["symbol"].astype(str).str.strip().str.upper()
        present = set(s.str.upper())
        absent = sorted(set(g) - present)
        if absent:
            warns.append(
                f"gold {len(absent)}/{len(g)} 件がランキングに不在: {absent[:8]}"
                " → 母集団定義により -inf(最下位) 扱いになる。意図どおりか確認")

    # --- 出力 ---
    print(f"file : {path}")
    print(f"rows : {len(df)}   unique symbols: {s.str.upper().nunique()}")
    for w in warns:
        print(f"⚠ WARN  {w}")
    for e in errors:
        print(f"✗ ERROR {e}")
    if not errors:
        print("\n✓ 契約を満たしています。recall_at_k.py に渡せます。")
    else:
        print(f"\n✗ {len(errors)} 件のエラー。**修正するまで評価しないこと**"
              "（過小評価・順位破壊の原因になる）")
    return 1 if errors else 0


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("ranking", type=Path)
    ap.add_argument("--gold", type=Path, help="gold_set.csv（被覆チェック）")
    ap.add_argument("--fix-case", action="store_true", help="大文字化を許容する")
    a = ap.parse_args()
    sys.exit(check(a.ranking, a.gold, a.fix_case))


if __name__ == "__main__":
    main()
