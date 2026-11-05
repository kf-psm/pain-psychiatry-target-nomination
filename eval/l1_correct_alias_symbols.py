#!/usr/bin/env python
"""
l1_correct_alias_symbols.py — 文献層（L1）の主張の表で、ヒトの所見の遺伝子が HGNC の旧名・別名で
書かれている行を、別名表どおりに公式記号へ機械的に置き換えた写しを作る

┌─ なぜ要るか（事前登録 §6-3-1「L1 の点の付け方の補足」3）──────────────────┐
│ 「照合で合わない主張は捨てずに止める。PMID が読む順番の表に無い・引用文が本文に   │
│   無い・選別の判定が 3 条件と矛盾する・遺伝子が HGNC の旧名・別名で書かれている   │
│   などのときは、点を付けずに止め、書き写しを直して、もう一度実行する」            │
│ 2026-11-05 の本番の実行（pipeline/layer_L1_literature.py score）がこれで止まった。  │
│ 直すのは「書き写し」の誤り（記号の表記）だけで、所見の採否・側・種類は変えない。   │
└──────────────────────────────────────────────────────────┘

規則（layer_L1_literature.py の map_gene と同じ判定で、止まった行だけを選ぶ）:
  species が human で、gene を大文字にしたものが母集団（eval/universe_protein_coding.txt）に無く、
  別名表（eval/hgnc_alias_map.tsv。あいまいな別名は入っていない）に載っている行
  → gene を別名表の公式記号に置き換え、理由（reason）の末尾に置き換えた旨を書き足す。
  ほかの列・ほかの行は 1 文字も変えない。行の数・並びも変えない。

  Claude Science が書いた元の表（--in-dir）は読むだけで、何も書かない。
  直した写しは --out-dir に置き、主張の表以外のファイルは元へのシンボリックリンクにする
  （コーパス・読む順番・本文は封印との照合で 1 バイトも違わないことが確かめられる）。

使い方（WS）:
  python eval/l1_correct_alias_symbols.py make \\
      --in-dir /home/fujimoto/claude-science-agent-out/main \\
      --out-dir /mnt/ssd_models/claude-science/L1_score_input
  → python pipeline/layer_L1_literature.py score --in-dir /mnt/ssd_models/claude-science/L1_score_input ...

表示するのは行番号（layer_L1_literature.py と同じ数え方：見出しの次の行が 2）と件数だけで、
遺伝子名・引用文は表示しない。gold_set.csv を開かない。標準ライブラリだけで動く。
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPT_VERSION = "l1_correct_alias_symbols 1.0 (2026-11-05)"
CLAIMS = "L1_claims.csv"
NOTE = "［{date} Claude Code：記号 {old} は HGNC の旧名・別名のため、別名表（eval/hgnc_alias_map.tsv）の公式記号に機械的に置き換えた（事前登録 §6-3-1 L1 の補足 3：書き写しを直して再実行）］"


def _sha(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def load_universe_upper(p: Path) -> dict[str, str]:
    syms = [ln.strip() for ln in p.read_text(encoding="utf-8").splitlines() if ln.strip()]
    return {s.upper(): s for s in syms}


def load_alias_upper(p: Path) -> dict[str, str]:
    with open(p, encoding="utf-8", newline="") as f:
        return {r["alias"].upper(): r["official_symbol"] for r in csv.DictReader(f, delimiter="\t")}


def select(rows: list[dict], uni_upper: dict[str, str], alias: dict[str, str]) -> list[int]:
    """置き換える行の添字（rows の 0 始まり）。layer_L1_literature.map_gene の alias_error と同じ条件。"""
    out = []
    for i, r in enumerate(rows):
        g = r["gene"].strip().upper()
        if r["species"].strip() == "human" and g not in uni_upper and g in alias:
            out.append(i)
    return out


def make(in_dir: Path, out_dir: Path, universe: Path, alias_map: Path) -> dict:
    in_dir, out_dir = in_dir.resolve(), out_dir.resolve()
    if out_dir == in_dir or in_dir in out_dir.parents:
        raise SystemExit("✗ --out-dir は --in-dir の外に置く（元のフォルダに書かない）")
    if out_dir.exists() and any(out_dir.iterdir()):
        raise SystemExit(f"✗ {out_dir} は空でない（上書きしない）")
    with open(in_dir / CLAIMS, encoding="utf-8", newline="") as f:
        rd = csv.DictReader(f)
        fields = list(rd.fieldnames or [])
        rows = list(rd)
    uni_upper, alias = load_universe_upper(universe), load_alias_upper(alias_map)
    hit = select(rows, uni_upper, alias)
    date = datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d")
    new_rows, info = [], []
    for i, r in enumerate(rows):
        r = dict(r)
        if i in hit:
            old = r["gene"]
            off = alias[old.strip().upper()]
            r["gene"] = off
            r["reason"] = r["reason"] + NOTE.format(date=date, old=old.strip())
            info.append({"row": i + 2, "verdict": r["verdict"], "kind": r["kind"], "side": r["side"],
                         "official_in_universe": off.upper() in uni_upper})
        new_rows.append(r)
    out_dir.mkdir(parents=True, exist_ok=True)
    for p in sorted(in_dir.iterdir()):
        if p.name != CLAIMS:
            os.symlink(p, out_dir / p.name, target_is_directory=p.is_dir())
    with open(out_dir / CLAIMS, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(new_rows)
    # 自分で確かめる：行の数・並び、置き換えた行は gene と reason だけが違う、置き換え後に別名の行が残らない
    with open(out_dir / CLAIMS, encoding="utf-8", newline="") as f:
        back = list(csv.DictReader(f))
    assert len(back) == len(rows)
    for i, (a, b) in enumerate(zip(rows, back)):
        if i in hit:
            assert {k: a[k] for k in fields if k not in ("gene", "reason")} == {k: b[k] for k in fields if k not in ("gene", "reason")}
            assert b["reason"].startswith(a["reason"])
        else:
            assert a == b, f"row {i + 2} changed"
    assert select(back, uni_upper, alias) == [], "置き換えた後も別名の行が残っている"
    man = {
        "script": SCRIPT_VERSION, "script_sha256": _sha(Path(__file__)),
        "made_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "rule": "species=human and upper(gene) not in the universe and listed in the HGNC alias map "
                "-> gene replaced by the official symbol of the alias map (registration 6-3-1, supplement on L1 points, item 3)",
        "in_dir": str(in_dir), "out_dir": str(out_dir),
        "input_claims_sha256": _sha(in_dir / CLAIMS), "output_claims_sha256": _sha(out_dir / CLAIMS),
        "universe_sha256": _sha(universe), "alias_map_sha256": _sha(alias_map),
        "n_claim_rows": len(rows), "n_rows_corrected": len(hit), "rows": info,
        "by_verdict_kind": dict(Counter(f"{x['verdict']}/{x['kind']}" for x in info)),
    }
    (out_dir / "_correction_manifest.json").write_text(json.dumps(man, ensure_ascii=False, indent=2) + "\n",
                                                       encoding="utf-8", newline="\n")
    return man


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("make")
    m.add_argument("--in-dir", required=True)
    m.add_argument("--out-dir", required=True)
    m.add_argument("--universe", default=str(REPO / "eval" / "universe_protein_coding.txt"))
    m.add_argument("--alias-map", default=str(REPO / "eval" / "hgnc_alias_map.tsv"))
    a = ap.parse_args(argv)
    man = make(Path(a.in_dir), Path(a.out_dir), Path(a.universe), Path(a.alias_map))
    print(json.dumps({k: man[k] for k in man if k != "rule"}, ensure_ascii=False, indent=2))
    print("=== DONE ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
