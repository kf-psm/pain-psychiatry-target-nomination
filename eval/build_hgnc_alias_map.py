#!/usr/bin/env python
"""
build_hgnc_alias_map.py — 母集団（universe）と一般別名表を HGNC 正本から生成する

┌─ 事前登録（pre-registration）対象 ────────────────────────────┐
│ 本スクリプトと、その出力（universe_protein_coding.txt /        │
│ hgnc_alias_map.tsv）は解析開始前に凍結し、SHA-256 を OSF に    │
│ 登録する。以降の変更は逸脱として記録する。                     │
└──────────────────────────────────────────────────────────┘

なぜ母集団と別名表を 1 本のスクリプトで作るか:
  HGNC は毎月更新される。別々のスクリプト・別々のタイミングで取得すると、
  **母集団と別名表が異なるスナップショットに基づく**という不整合が起きうる
  （例：別名表は解決できるのに、その公式シンボルが母集団に存在しない）。
  同一スナップショットから両方を導出することで、この不整合を構造的に排除する。
  事前登録文書 §8 のハッシュ表には両出力を個別に登録する。

解決する既知のバイアス（改修 R11 / 事前登録文書 §9-3）:
  旧実装 `validate_ranking.py` の `KNOWN_ALIASES` は **gold 20 標的の別名のみ**を
  収録していた。その結果、gold 標的の表記ゆれは確実に解決される一方、
  **非 gold 遺伝子（＝競合候補）の表記ゆれは解決されずランキングから脱落**し、
  recall@k を系統的に押し上げる非対称が生じていた。
  本スクリプトは HGNC の alias_symbol / prev_symbol から**全遺伝子について一律の
  別名表**を生成し、この非対称を除去する。

┌─ 衝突処理の規則（事前固定・結果を見てから変えない）─────────────┐
│ R1. 別名がそれ自体 Approved な公式シンボルである場合 → **写像しない**  │
│     （例：IL6R は IL6 の別名候補として現れうるが、IL6R 自身が別遺伝子の│
│      公式シンボルである。書き換えれば別遺伝子への誤統合になる）        │
│ R2. 1 つの別名が 2 つ以上の異なる公式シンボルに対応する場合            │
│     → **曖昧として除外**（どちらに寄せても偽の一致を作りうる）         │
│ R3. 大文字に正規化して照合する（HGNC シンボルは大文字が正）            │
│ R4. 出力は別名の辞書順昇順。実行ごとにバイト同一になる                 │
└──────────────────────────────────────────────────────────┘

使い方:
  python build_hgnc_alias_map.py --hgnc /tmp/hgnc.txt --outdir .
  python build_hgnc_alias_map.py --download --outdir .   # 取得も行う
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import sys
import urllib.request
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

HGNC_URL = ("https://storage.googleapis.com/public-download-files/hgnc/"
            "tsv/tsv/hgnc_complete_set.txt")

# 母集団の定義（事前固定）
STATUS_KEEP = "Approved"
LOCUS_GROUP_KEEP = "protein-coding gene"


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def write_lf(path: Path, text: str) -> str:
    """LF 固定で書き出す。CRLF 変換は事前登録のハッシュ照合を無意味に破壊する。"""
    b = text.encode("utf-8")
    path.write_bytes(b)
    return sha256_bytes(b)


def load_hgnc(path: Path) -> list[dict]:
    with io.open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def build(rows: list[dict]) -> tuple[list[str], list[tuple[str, str]], dict]:
    """母集団リストと別名写像を返す。"""
    # --- 母集団 ---
    universe: set[str] = set()
    for r in rows:
        if r.get("status") == STATUS_KEEP and r.get("locus_group") == LOCUS_GROUP_KEEP:
            sym = (r.get("symbol") or "").strip().upper()
            if sym:
                universe.add(sym)

    # --- Approved シンボル全体（R1 の判定に使う。protein-coding 以外も含む）---
    all_approved: set[str] = {
        (r.get("symbol") or "").strip().upper()
        for r in rows if r.get("status") == STATUS_KEEP and (r.get("symbol") or "").strip()
    }

    # --- 別名 → 公式シンボルの候補集合 ---
    cand: dict[str, set[str]] = defaultdict(set)
    for r in rows:
        if r.get("status") != STATUS_KEEP or r.get("locus_group") != LOCUS_GROUP_KEEP:
            continue
        official = (r.get("symbol") or "").strip().upper()
        if not official:
            continue
        for col in ("alias_symbol", "prev_symbol"):
            raw = (r.get(col) or "").strip()
            if not raw:
                continue
            # HGNC の複数値は "|" 区切り。引用符が付く場合もあるので除去
            for a in raw.strip('"').split("|"):
                a = a.strip().upper()
                if a and a != official:
                    cand[a].add(official)

    stats = {"n_alias_raw": len(cand), "excluded_is_approved_symbol": 0,
             "excluded_ambiguous": 0, "excluded_ambiguous_examples": []}

    mapping: list[tuple[str, str]] = []
    for alias in sorted(cand):                      # R4: 辞書順で決定論的
        targets = cand[alias]
        if alias in all_approved:                   # R1
            stats["excluded_is_approved_symbol"] += 1
            continue
        if len(targets) > 1:                        # R2
            stats["excluded_ambiguous"] += 1
            if len(stats["excluded_ambiguous_examples"]) < 10:
                stats["excluded_ambiguous_examples"].append(
                    {"alias": alias, "targets": sorted(targets)})
            continue
        official = next(iter(targets))
        if official not in universe:                # 母集団外へは写像しない
            continue
        mapping.append((alias, official))

    stats["n_universe"] = len(universe)
    stats["n_alias_mapped"] = len(mapping)
    return sorted(universe), mapping, stats


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--hgnc", type=Path, help="HGNC complete set のローカルパス")
    ap.add_argument("--download", action="store_true", help="HGNC を取得する")
    ap.add_argument("--outdir", type=Path, default=Path("."))
    ap.add_argument("--gold", type=Path, default=Path("gold_set.csv"),
                    help="gold が母集団に含まれるかの検証に使う")
    a = ap.parse_args()

    if a.download:
        a.hgnc = a.hgnc or Path("hgnc_complete_set.txt")
        print(f"downloading {HGNC_URL} ...")
        with urllib.request.urlopen(HGNC_URL, timeout=600) as r:
            a.hgnc.write_bytes(r.read())
    if not a.hgnc or not a.hgnc.exists():
        sys.exit("--hgnc を指定するか --download を付けること")

    src_sha = sha256_file(a.hgnc)
    retrieved = datetime.now(timezone.utc).isoformat(timespec="seconds")
    rows = load_hgnc(a.hgnc)
    universe, mapping, stats = build(rows)

    a.outdir.mkdir(parents=True, exist_ok=True)

    # --- 母集団ファイル（1行1シンボル。コメント行なし＝recall_at_k.py がそのまま読む）---
    uni_path = a.outdir / "universe_protein_coding.txt"
    uni_sha = write_lf(uni_path, "\n".join(universe) + "\n")

    # --- 別名表（TSV。ヘッダ1行＋alias→official）---
    tsv = "alias\tofficial_symbol\n" + "".join(f"{a_}\t{o}\n" for a_, o in mapping)
    map_path = a.outdir / "hgnc_alias_map.tsv"
    map_sha = write_lf(map_path, tsv)

    # --- 来歴（provenance）---
    prov = {
        "source_url": HGNC_URL,
        "source_sha256": src_sha,
        "source_rows": len(rows),
        "retrieved_at_utc": retrieved,
        "universe_definition": {"status": STATUS_KEEP, "locus_group": LOCUS_GROUP_KEEP},
        "collision_rules": {
            "R1": "alias が Approved な公式シンボルなら写像しない",
            "R2": "1 alias が 2 以上の公式シンボルに対応するなら除外",
            "R3": "大文字に正規化して照合",
            "R4": "出力は alias の辞書順昇順（バイト再現性）",
        },
        "stats": stats,
        "outputs": {
            "universe_protein_coding.txt": {"n": len(universe), "sha256": uni_sha},
            "hgnc_alias_map.tsv": {"n": len(mapping), "sha256": map_sha},
        },
        "builder_sha256": sha256_file(Path(__file__)),
    }

    # --- gold が母集団に全件含まれるかの検証（含まれないと recall_at_k.py が停止する）---
    if a.gold.exists():
        import csv as _csv
        with io.open(a.gold, encoding="utf-8", newline="") as f:
            gold = [r["symbol"].strip().upper() for r in _csv.DictReader(f)]
        missing = sorted(set(gold) - set(universe))
        prov["gold_check"] = {"n_gold": len(gold), "n_missing": len(missing),
                              "missing": missing}

    prov_path = a.outdir / "universe_alias_provenance.json"
    prov_sha = write_lf(prov_path, json.dumps(prov, indent=2, ensure_ascii=False) + "\n")

    print(f"universe : {len(universe):>6} genes   {uni_sha}")
    print(f"alias map: {len(mapping):>6} aliases  {map_sha}")
    print(f"  除外: 公式シンボルと衝突 {stats['excluded_is_approved_symbol']} / "
          f"曖昧 {stats['excluded_ambiguous']}")
    if "gold_check" in prov:
        g = prov["gold_check"]
        print(f"gold 検証: {g['n_gold']} 件中 母集団に不在 {g['n_missing']} 件"
              + (f"  → {g['missing']}" if g["missing"] else "  ✓"))
    print(f"provenance: {prov_path.name}  {prov_sha}")
    print("=== DONE ===")


if __name__ == "__main__":
    main()
