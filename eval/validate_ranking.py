#!/usr/bin/env python
"""
validate_ranking.py — パイプライン出力（ランキングCSV）の契約チェック

なぜ必要か:
  エージェントが生成する遺伝子名は表記ゆれしうる（P2X7 / TNF-alpha / Tnf 等）。
  gold_set.csv の公式シンボルと一致しないと、**実際は当てているのに recall が下がる**
  （性能の過小評価をバグとして埋め込む）。逆に雑に名寄せすると重複が生じて順位が壊れる。
  よって評価に入れる前に入口で止める。

┌─ ★v1.8 改修（R11 ＋ 2 件の停止バグ修正）────────────────────────┐
│ 旧実装には、事前登録した仕様どおりの universe 全件ランキングを            │
│ **構造上必ず ERROR にする** 欠陥が 2 つあった。いずれも実測で確認済み。    │
│                                                                          │
│ (i) 【非対称バイアス ＋ 自己写像】旧 `KNOWN_ALIASES` は **gold 20 標的の   │
│     別名のみ**を収録していた。gold の表記ゆれは確実に解決される一方、     │
│     **非 gold 遺伝子（＝競合候補）の表記ゆれは解決されず脱落**し、        │
│     recall@k を系統的に押し上げていた。さらに `"IL6R": "IL6R"` という     │
│     自己写像があり、**IL6R は母集団に実在する公式シンボル**なので、       │
│     universe 全件ランキングは必ず「別名が未解決」ERROR になった。         │
│     → **HGNC から生成した全遺伝子一律の別名表**（hgnc_alias_map.tsv）に   │
│       置換。生成規則 R1 により自己写像は構造的に発生しない。              │
│                                                                          │
│ (ii)【大文字検査】旧実装は「大文字でない symbol」を ERROR にしていたが、  │
│     **HGNC 公式シンボル 19,299 件のうち 199 件は小文字を含む**            │
│     （`C1orf21` 等）。universe 全件ランキングは必ず ERROR になった。      │
│     さらに `--fix-case` で大文字化すると公式シンボルが壊れる              │
│     （`C1orf43` → `C1ORF43`）。                                          │
│     → **大文字正規化を事前登録した規則**（R3）として全系統に一律適用し、  │
│       「大文字でないこと」をエラーにしない。`--fix-case` は廃止。         │
└──────────────────────────────────────────────────────────┘

契約（この形式でなければ評価しない）:
  必須列 : symbol, score (float, 高いほど上位)
  任意列 : ensembl_id, evidence_layers, provenance_id
  禁止   : 重複 symbol（大文字正規化後）/ NaN score / 空 symbol /
           hgnc_alias_map.tsv で別名と判定される symbol

使い方:
  python validate_ranking.py out/pipeline_ranking.csv --gold gold_set.csv
  python validate_ranking.py out/pipeline_ranking.csv --gold gold_set.csv \
      --alias-map hgnc_alias_map.tsv --universe universe_protein_coding.txt
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import re
import sys
from pathlib import Path

import pandas as pd

REQUIRED = ["symbol", "score"]
SYMBOL_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9\-]*$")   # 小文字を含む公式シンボルを許容


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def load_alias_map(path: Path) -> dict[str, str]:
    """HGNC 由来の一律別名表を読む（別名→公式シンボル。ともに大文字正規化済み）。

    生成は build_hgnc_alias_map.py。**手で編集しない**（評価直前の追記で recall を
    上げられないよう、表ごと凍結して SHA-256 を事前登録する）。
    """
    if not path.exists():
        sys.exit(f"✗ 別名表が無い: {path}\n"
                 f"  → python build_hgnc_alias_map.py --download --outdir . で生成する")
    m: dict[str, str] = {}
    with io.open(path, encoding="utf-8", newline="") as f:
        rd = csv.DictReader(f, delimiter="\t")
        if rd.fieldnames != ["alias", "official_symbol"]:
            sys.exit(f"✗ 別名表の列が不正: {rd.fieldnames}")
        for row in rd:
            a = row["alias"].strip().upper()
            o = row["official_symbol"].strip().upper()
            if a and o and a != o:          # 自己写像は採らない（R1 の二重の保険）
                m[a] = o
    return m


def check(ranking: Path, gold: Path | None, alias_map_path: Path,
          universe_path: Path | None) -> int:
    errors: list[str] = []
    warns: list[str] = []

    alias = load_alias_map(alias_map_path)
    df = pd.read_csv(ranking)

    # --- 列 ---
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        print(f"✗ 必須列がない: {missing}（必要: {REQUIRED}）")
        return 1

    # --- symbol（R3: 大文字正規化を一律適用。大文字でないことはエラーにしない）---
    raw = df["symbol"].astype(str).str.strip()
    s = raw.str.upper()

    blank = int((s == "").sum() + s.isin(["NAN", "NONE"]).sum())
    if blank:
        errors.append(f"空/NaN の symbol が {blank} 行")

    bad = raw[~raw.str.match(SYMBOL_RE, na=False)]
    if len(bad):
        warns.append(f"HGNC形式に見えない symbol {len(bad)} 件 例: {bad.head(5).tolist()}")

    # --- 別名の未解決（全遺伝子に一律。gold だけを優遇しない）---
    hit = sorted(set(s) & set(alias))
    if hit:
        shown = ", ".join(f"{a}→{alias[a]}" for a in hit[:10])
        errors.append(
            f"旧名/別名が未解決 {len(hit)} 件（公式シンボルに直してから評価する）: {shown}"
            + (" …" if len(hit) > 10 else ""))

    dup = s.duplicated()
    if dup.any():
        errors.append(f"重複 symbol が {int(dup.sum())} 件 例: "
                      f"{s[dup].head(5).tolist()}（順位が壊れる）")

    # --- score ---
    sc = pd.to_numeric(df["score"], errors="coerce")
    if sc.isna().any():
        errors.append(f"数値でない score が {int(sc.isna().sum())} 行")
    if len(sc.dropna()) and sc.dropna().nunique() == 1:
        errors.append("score が全て同値。順位が定義できない")
    nonzero = int((sc.fillna(0) > 0).sum())
    ties = int(sc.duplicated().sum())
    if ties:
        warns.append(f"同点(tie) {ties} 件 → 主解析は全順序（固定salt付きSHA-256昇順）で"
                     f"決定論的に解消され、上下界は感度分析として併記される")

    # --- 母集団との整合 ---
    if universe_path and universe_path.exists():
        uni = {ln.strip().upper() for ln in
               io.open(universe_path, encoding="utf-8").read().splitlines() if ln.strip()}
        extra = sorted(set(s) - uni)
        lack = sorted(uni - set(s))
        if extra:
            errors.append(f"母集団に無い symbol が {len(extra)} 件 例: {extra[:5]}"
                          f"（母集団定義かランキング生成側の不整合）")
        if lack:
            warns.append(f"母集団にあるがランキングに無い symbol {len(lack)} 件 "
                         f"→ -inf（最下位）扱いになる。意図どおりか確認")

    # --- gold 被覆 ---
    if gold and gold.exists():
        g = pd.read_csv(gold)["symbol"].astype(str).str.strip().str.upper()
        absent = sorted(set(g) - set(s))
        if absent:
            warns.append(f"gold {len(absent)}/{len(g)} 件がランキングに不在: {absent[:8]}"
                         f" → -inf 扱い。意図どおりか確認")

    # --- 出力 ---
    print(f"file      : {ranking}")
    print(f"rows      : {len(df)}   unique symbols: {s.nunique()}   score>0: {nonzero}")
    print(f"alias map : {alias_map_path.name}  ({len(alias)} 件)  "
          f"sha256={sha256_file(alias_map_path)[:16]}…")
    for w in warns:
        print(f"⚠ WARN  {w}")
    for e in errors:
        print(f"✗ ERROR {e}")
    if errors:
        print(f"\n✗ {len(errors)} 件のエラー。**修正するまで評価しないこと**"
              "（過小評価・順位破壊の原因になる）")
    else:
        print("\n✓ 契約を満たしています。recall_at_k.py に渡せます。")
    return 1 if errors else 0


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ranking", type=Path)
    ap.add_argument("--gold", type=Path, help="gold_set.csv（被覆チェック）")
    ap.add_argument("--alias-map", type=Path, default=Path("hgnc_alias_map.tsv"))
    ap.add_argument("--universe", type=Path, help="universe_protein_coding.txt")
    a = ap.parse_args()
    sys.exit(check(a.ranking, a.gold, a.alias_map, a.universe))


if __name__ == "__main__":
    main()
