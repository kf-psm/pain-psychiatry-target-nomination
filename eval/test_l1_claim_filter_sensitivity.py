#!/usr/bin/env python
"""
test_l1_claim_filter_sensitivity.py — l1_claim_filter_sensitivity.py のテスト（作り物の主張の表だけを使う）

  F1 #19：両側の支持がすべて観察・同じ引用文の集合 → その（論文, 遺伝子）の支持をすべて数えない
  F2 #19：引用文が違う／介入を含む／集合が違う（片側に別の文が足されている）／片側だけ → 変えない
  F3 #19：遺伝子は大文字・小文字を区別しない（マウス Bdnf とヒト BDNF）。引用文の前後の空白は無視
  F4 #20：同じ論文・同じ遺伝子・同じ側に支持 accept がある反証だけを数えない
  F5 #20：側が違う／支持が reject／別の論文 → 変えない
  F6 make：主張の表以外は元へのリンク、元の表は 1 バイトも変わらない、行の数と並びは同じ、
           変えた行は verdict と理由の印だけが違う
  F7 make：元のフォルダの中や、空でないフォルダには書かない
  F8 表示に遺伝子名・引用文が出ない

実行:  python eval/test_l1_claim_filter_sensitivity.py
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
SCRIPT = HERE / "l1_claim_filter_sensitivity.py"
PASS, FAIL = "✓ PASS", "✗ FAIL"
sys.path.insert(0, str(HERE))
import l1_claim_filter_sensitivity as F  # noqa: E402

COLS = ["pmid", "gene", "species", "side", "kind", "evidence_type", "direction", "quote", "location", "verdict", "reason"]


def row(pmid, gene, side, kind="support", et="observational", quote="q", verdict="accept", species="human"):
    return {"pmid": pmid, "gene": gene, "species": species, "side": side, "kind": kind, "evidence_type": et,
            "direction": "up", "quote": quote, "location": "Results", "verdict": verdict, "reason": "r"}


ROWS = [
    # F1：一致（行 0・1）
    row("1", "GENEA", "pain", quote="same sentence"), row("1", "GENEA", "psych", quote="same sentence"),
    # F2：引用文が違う（行 2・3）
    row("1", "GENEB", "pain", quote="s1"), row("1", "GENEB", "psych", quote="s2"),
    # F2：介入を含む（行 4・5）
    row("2", "GENEC", "pain", et="intervention", quote="s3"), row("2", "GENEC", "psych", quote="s3"),
    # F2：片側に別の文が足されている（行 6・7・8）
    row("2", "GENED", "pain", quote="s4"), row("2", "GENED", "pain", quote="s5"), row("2", "GENED", "psych", quote="s4"),
    # F2：片側だけ（行 9）
    row("2", "GENEE", "pain", quote="s6"),
    # F3：大文字・小文字と空白（行 10・11）
    row("3", "Bdnfx", "pain", quote="s7 ", species="mouse"), row("3", "BDNFX", "psych", quote=" s7"),
    # F4：#20 に当たる（行 12・13）
    row("4", "GENEF", "pain", et="intervention", quote="s8"), row("4", "GENEF", "pain", kind="negative", et="intervention", quote="s9"),
    # F5：側が違う（行 14・15）
    row("4", "GENEG", "psych", et="intervention", quote="s10"), row("4", "GENEG", "pain", kind="negative", et="intervention", quote="s11"),
    # F5：支持が reject（行 16・17）
    row("5", "GENEH", "pain", verdict="reject", quote="s12"), row("5", "GENEH", "pain", kind="negative", quote="s13"),
    # F5：別の論文（行 18・19）
    row("6", "GENEI", "pain", quote="s14"), row("7", "GENEI", "pain", kind="negative", quote="s15"),
]


def write(td: Path) -> Path:
    d = td / "main"
    (d / "fulltext").mkdir(parents=True)
    (d / "fulltext" / "1.txt").write_text("x", encoding="utf-8")
    (d / "L1_screening.csv").write_text("order,pmid\n1,1\n", encoding="utf-8")
    with open(d / "L1_claims.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\r\n")
        w.writeheader()
        w.writerows(ROWS)
    return d


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> None:
    results = []

    def rec(name, ok, detail=""):
        results.append((name, ok, detail))
        print(f"{PASS if ok else FAIL}  {name}" + (f"  ({detail})" if detail else ""))

    h19, c19 = F.select_same_sentence_both_sides(ROWS)
    rec("F1 #19 同じ文の観察だけで両側 → その組の支持を数えない", {0, 1} <= h19, str(sorted(h19)))
    rec("F2 #19 文が違う・介入を含む・集合が違う・片側だけは変えない", not (h19 & {2, 3, 4, 5, 6, 7, 8, 9}), str(c19))
    rec("F3 #19 大文字・小文字と前後の空白を区別しない", {10, 11} <= h19 and h19 == {0, 1, 10, 11})
    h20, c20 = F.select_negative_with_same_side_support(ROWS)
    rec("F4 #20 同じ論文・同じ遺伝子・同じ側の支持がある反証だけ", h20 == {13}, str(sorted(h20)))
    rec("F5 #20 側が違う・支持が reject・別の論文は変えない", not (h20 & {15, 17, 19}) and c20["n_paper_gene_with_accepted_negative"] == 4, str(c20))

    with tempfile.TemporaryDirectory() as t:
        td = Path(t)
        src = write(td)
        before = sha(src / "L1_claims.csv")
        out = td / "variant19"
        p = subprocess.run([sys.executable, str(SCRIPT), "make", "--variant", "same_sentence_both_sides",
                            "--in-dir", str(src), "--out-dir", str(out)], capture_output=True, text=True, encoding="utf-8")
        _, orig = F.read_claims(src / "L1_claims.csv")
        _, new = F.read_claims(out / "L1_claims.csv")
        links_ok = (out / "fulltext").is_symlink() and (out / "L1_screening.csv").is_symlink() and not (out / "L1_claims.csv").is_symlink()
        changed = [i for i, (a, b) in enumerate(zip(orig, new)) if a != b]
        only_marks = all(new[i]["verdict"] == "reject" and new[i]["reason"].startswith("[追加解析 #19") for i in changed)
        man = json.loads((out / "_filter_manifest.json").read_text(encoding="utf-8"))
        rec("F6 make：リンク・元の表は不変・行の数と並び・変えた行は印だけ",
            p.returncode == 0 and links_ok and sha(src / "L1_claims.csv") == before and len(new) == len(orig)
            and changed == [0, 1, 10, 11] and only_marks and man["n_rows_changed"] == 4 and man["input_claims_sha256"] == before,
            f"rc={p.returncode} changed={changed}")
        p2 = subprocess.run([sys.executable, str(SCRIPT), "make", "--variant", "same_sentence_both_sides",
                             "--in-dir", str(src), "--out-dir", str(out)], capture_output=True, text=True, encoding="utf-8")
        p3 = subprocess.run([sys.executable, str(SCRIPT), "make", "--variant", "negative_with_same_side_support",
                             "--in-dir", str(src), "--out-dir", str(src / "inside")], capture_output=True, text=True, encoding="utf-8")
        rec("F7 make：空でないフォルダ・元のフォルダの中には書かない",
            p2.returncode != 0 and p3.returncode != 0 and not (src / "inside").exists() and sha(src / "L1_claims.csv") == before)
        p4 = subprocess.run([sys.executable, str(SCRIPT), "count", "--in-dir", str(src)], capture_output=True, text=True, encoding="utf-8")
        shown = p.stdout + p4.stdout
        rec("F8 表示に遺伝子名・引用文が出ない",
            p4.returncode == 0 and not any(s in shown for s in ("GENEA", "BDNFX", "Bdnfx", "same sentence", "s7")), "")

    n_fail = sum(1 for _, ok, _ in results if not ok)
    print("\n" + "=" * 66)
    print(f"結果: {len(results) - n_fail}/{len(results)} PASS")
    print("=== DONE ===")
    sys.exit(1 if n_fail else 0)


if __name__ == "__main__":
    main()
