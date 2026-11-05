#!/usr/bin/env python
"""
test_l1_correct_alias_symbols.py — l1_correct_alias_symbols.py のテスト（作り物の表だけを使う）

  A1 ヒトの所見で母集団に無く別名表にある記号だけを公式記号に置き換える（大文字・小文字は問わない）
  A2 公式記号・マウスの所見・別名表に無い記号は変えない
  A3 置き換えた行は gene と reason（末尾に書き足し）だけが違い、ほかの行は 1 文字も変わらない
  A4 元の表は 1 バイトも変わらず、主張の表以外は元へのリンク。空でないフォルダには書かない
  A5 表示に遺伝子名が出ない

実行:  python eval/test_l1_correct_alias_symbols.py
"""
from __future__ import annotations

import csv
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "l1_correct_alias_symbols.py"
PASS, FAIL = "✓ PASS", "✗ FAIL"
COLS = ["pmid", "gene", "species", "side", "kind", "evidence_type", "direction", "quote", "location", "verdict", "reason"]


def row(gene, species="human", verdict="accept"):
    return {"pmid": "1", "gene": gene, "species": species, "side": "pain", "kind": "support",
            "evidence_type": "observational", "direction": "up", "quote": "q", "location": "R", "verdict": verdict, "reason": "r"}


ROWS = [row("OLDSYMA"), row("GENEB"), row("oldsyma", species="mouse"), row("UNKNOWNX"), row("oldsymc", verdict="reject")]


def main() -> None:
    results = []

    def rec(name, ok, detail=""):
        results.append((name, ok, detail))
        print(f"{PASS if ok else FAIL}  {name}" + (f"  ({detail})" if detail else ""))

    with tempfile.TemporaryDirectory() as t:
        td = Path(t)
        (td / "universe.txt").write_text("GENEA\nGENEB\nGENEC\n", encoding="utf-8")
        (td / "alias.tsv").write_text("alias\tofficial_symbol\nOLDSYMA\tGENEA\nOLDSYMC\tGENEC\n", encoding="utf-8")
        src = td / "main"
        (src / "fulltext").mkdir(parents=True)
        (src / "L1_screening.csv").write_text("order,pmid\n1,1\n", encoding="utf-8")
        with open(src / "L1_claims.csv", "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\r\n")
            w.writeheader()
            w.writerows(ROWS)
        before = hashlib.sha256((src / "L1_claims.csv").read_bytes()).hexdigest()
        out = td / "fixed"
        cmd = [sys.executable, str(SCRIPT), "make", "--in-dir", str(src), "--out-dir", str(out),
               "--universe", str(td / "universe.txt"), "--alias-map", str(td / "alias.tsv")]
        p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
        with open(out / "L1_claims.csv", encoding="utf-8", newline="") as f:
            new = list(csv.DictReader(f))
        man = json.loads((out / "_correction_manifest.json").read_text(encoding="utf-8"))
        rec("A1 ヒトの別名だけを公式記号に（大文字・小文字は問わない）",
            p.returncode == 0 and new[0]["gene"] == "GENEA" and new[4]["gene"] == "GENEC" and man["n_rows_corrected"] == 2
            and [x["row"] for x in man["rows"]] == [2, 6], f"rc={p.returncode} rows={[x['row'] for x in man.get('rows', [])]}")
        rec("A2 公式記号・マウス・別名表に無い記号は変えない",
            new[1]["gene"] == "GENEB" and new[2]["gene"] == "oldsyma" and new[3]["gene"] == "UNKNOWNX")
        same_other = all({k: ROWS[i][k] for k in COLS if k not in ("gene", "reason")} == {k: new[i][k] for k in COLS if k not in ("gene", "reason")}
                         for i in range(5))
        rec("A3 置き換えた行は gene と reason の書き足しだけ・ほかの行は不変",
            same_other and new[0]["reason"].startswith("r［") and all(new[i] == ROWS[i] for i in (1, 2, 3)))
        p2 = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
        rec("A4 元の表は不変・ほかはリンク・空でないフォルダには書かない",
            hashlib.sha256((src / "L1_claims.csv").read_bytes()).hexdigest() == before and man["input_claims_sha256"] == before
            and (out / "fulltext").is_symlink() and (out / "L1_screening.csv").is_symlink() and p2.returncode != 0)
        rec("A5 表示に遺伝子名が出ない", not any(s in p.stdout for s in ("OLDSYM", "oldsym", "GENEA", "GENEC")))

    n_fail = sum(1 for _, ok, _ in results if not ok)
    print("\n" + "=" * 66)
    print(f"結果: {len(results) - n_fail}/{len(results)} PASS")
    print("=== DONE ===")
    sys.exit(1 if n_fail else 0)


if __name__ == "__main__":
    main()
