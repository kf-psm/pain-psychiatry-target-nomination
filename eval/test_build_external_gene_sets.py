#!/usr/bin/env python
"""
test_build_external_gene_sets.py — build_external_gene_sets.py のテスト（作り物の小さな入力だけを使う・ネットワーク不要）

  X1 A1：p ≤ 5e-8・形質が 1 つだけ・遺伝子の内側、の 3 条件を満たす関連だけを使い、疼痛側と精神側の両方に入った遺伝子を返す
  X2 A1：PTSD（不安症の下位でも除く）・神経症・複数形質の解析・遺伝子の間の変異・p が大きい関連は使わない／別名は公式記号にそろえる
  X3 A1：疼痛側の追加（線維筋痛症など）と、OLS の下位の用語が効く
  X4 A2：疼痛側は MP:0001968 の下位から触覚の枝と根を除いたもの／精神側は不安関連反応・うつ関連行動の下位
  X5 A2：マウス→ヒトは「同じ記号で HCOP に載っている」ものだけ（記号が違うもの・HCOP に無いものは落ちる）
  X6 出力：既にある出力を上書きしない／画面に遺伝子名を出さない（件数だけ）

実行:  python eval/test_build_external_gene_sets.py
"""
from __future__ import annotations

import contextlib
import gzip
import io
import json
import sys
import tempfile
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_external_gene_sets as b  # noqa: E402

PASS, FAIL = "✓ PASS", "✗ FAIL"
O, E = b.O, b.E
COLS = ["P-VALUE", "MAPPED_TRAIT_URI", "INTERGENIC", "MAPPED_GENE", "DISEASE/TRAIT"]


def gw(p, uris, inter, genes):
    return {"P-VALUE": p, "MAPPED_TRAIT_URI": ", ".join(uris), "INTERGENIC": inter, "MAPPED_GENE": genes, "DISEASE/TRAIT": "x"}


ROWS = [
    gw("1e-9", [O + "HP_0012532"], "0", "GENEA"),             # 疼痛（根）
    gw("1e-9", [O + "MONDO_0002050"], "0", "GENEA"),          # 精神（根）→ GENEA は両方
    gw("2e-8", [O + "CHILDPAIN"], "0", "GENEB"),              # 疼痛（OLS の下位）
    gw("1e-10", [E + "EFO_0007006"], "0", "genebalias"),     # 精神（別名→GENEB）→ GENEB は両方
    gw("1e-9", [O + "MONDO_0005546"], "0", "GENEC"),          # 疼痛（線維筋痛症＝追加）
    gw("1e-9", [O + "MONDO_0005146"], "0", "GENEC"),          # PTSD は除く → GENEC は両方にならない
    gw("1e-9", [O + "MONDO_0021146"], "0", "GENED"),          # 疼痛（頭痛性疾患）
    gw("1e-9", [O + "MONDO_0005379"], "0", "GENED"),          # 神経症は除く
    gw("1e-9", [O + "HP_0012532"], "0", "GENEE"),             # 疼痛
    gw("1e-9", [O + "MONDO_0002050", O + "OTHER"], "0", "GENEE"),   # 複数形質 → 使わない
    gw("1e-9", [O + "HP_0012532"], "1", "GENEF - GENEG"),     # 遺伝子の間 → 使わない
    gw("1e-9", [O + "MONDO_0002050"], "0", "GENEF"),
    gw("1e-7", [O + "HP_0012532"], "0", "GENEH"),             # p が大きい → 使わない
    gw("1e-9", [O + "MONDO_0002050"], "0", "GENEH"),
    gw("1e-9", [O + "ANXCHILD"], "0", "GENEI, GENEJ"),        # 精神（不安症の下位）・重なる 2 遺伝子
    gw("1e-9", [O + "MONDO_0021146"], "0", "GENEJ"),          # → GENEJ は両方
    gw("1e-9", [O + "OCDCHILD"], "0", "GENEK"),               # 不安症の下位だが強迫（名前で除く）
    gw("1e-9", [O + "HP_0012532"], "0", "GENEK"),
]
OLS = {"HP_0012532": (O + "HP_0012532", [(O + "CHILDPAIN", "chronic thing pain")]),
       "MONDO_0021146": (O + "MONDO_0021146", []), "MONDO_0002050": (O + "MONDO_0002050", []),
       "MONDO_0005618": (O + "MONDO_0005618", [(O + "ANXCHILD", "generalized anxiety disorder"), (O + "OCDCHILD", "obsessive-compulsive disorder")]),
       "EFO_0007006": (E + "EFO_0007006", []), "EFO_0009863": (E + "EFO_0009863", [])}
MP = """format-version: 1.2

[Term]
id: MP:0001968
name: abnormal touch/nociception

[Term]
id: MP:0005407
name: hyperalgesia
is_a: MP:0001968 ! x

[Term]
id: MP:0005316
name: abnormal response to tactile stimuli
is_a: MP:0001968 ! x

[Term]
id: MP:0002738
name: hyperresponsive to tactile stimuli
is_a: MP:0005316 ! x

[Term]
id: MP:0001362
name: abnormal anxiety-related response

[Term]
id: MP:0001363
name: increased anxiety-related response
is_a: MP:0001362 ! x

[Term]
id: MP:0003360
name: abnormal depression-related behavior
"""


def gp(allele, mp, marker):
    return "\t".join(["comp", allele, "MGI:A", "bg", mp, "1", marker, "MGI:G"])


GENEPHENO = "\n".join([
    gp("Mgena<tm1>", "MP:0005407", "MGI:1"), gp("Mgena<tm1>", "MP:0001363", "MGI:1"),      # 両方 → ヒト GENEA（HCOP あり）
    gp("Mgenb<tm1>", "MP:0002738", "MGI:2"), gp("Mgenb<tm1>", "MP:0003360", "MGI:2"),      # 疼痛側が触覚の枝 → 落ちる
    gp("Mgenc<tm1>", "MP:0001968", "MGI:3"), gp("Mgenc<tm1>", "MP:0003360", "MGI:3"),      # 疼痛側が根そのもの → 落ちる
    gp("Genez<tm1>", "MP:0005407", "MGI:4"), gp("Genez<tm1>", "MP:0003360", "MGI:4"),      # 両方だが HCOP に無い → 落ちる
    gp("Gened<tm1>", "MP:0005407", "MGI:5"), gp("Gened<tm2>", "MP:0001362", "MGI:5"),      # 別の遺伝子型どうしでよい → GENED
]) + "\n"
HCOP = "human_symbol\tmouse_symbol\nGENEA\tMGENA\nGENED\tGENED\nGENEA\tGenea\n"


def make(td: Path):
    with zipfile.ZipFile(td / "g.zip", "w") as z:
        buf = io.StringIO()
        buf.write("\t".join(COLS) + "\n")
        for r in ROWS:
            buf.write("\t".join(r[c] for c in COLS) + "\n")
        z.writestr("assoc.tsv", buf.getvalue())
    od = td / "ols"; od.mkdir()
    for k, (root, ds) in OLS.items():
        (od / f"{k}_descendants.json").write_text(json.dumps({"root": {"iri": root, "label": k},
                                                              "descendants": [{"iri": i, "label": l} for i, l in ds]}), encoding="utf-8")
    (td / "mp.obo").write_text(MP, encoding="utf-8")
    (td / "gp.rpt").write_text(GENEPHENO, encoding="utf-8")
    with gzip.open(td / "hcop.txt.gz", "wt", encoding="utf-8") as f:
        f.write(HCOP)
    (td / "uni.txt").write_text("\n".join(["GENEA", "GENEB", "GENEC", "GENED", "GENEE", "GENEF", "GENEH", "GENEI", "GENEJ", "GENEK", "MGENA", "GENEZ"]) + "\n", encoding="utf-8")
    (td / "alias.tsv").write_text("alias\tofficial_symbol\nGENEBALIAS\tGENEB\n", encoding="utf-8")


def main() -> None:
    res = []

    def rec(name, ok, detail=""):
        res.append(ok)
        print(f"{PASS if ok else FAIL}  {name}" + (f"  — {detail}" if detail else ""))

    with tempfile.TemporaryDirectory() as t:
        td = Path(t); make(td)
        uni, alias = b.load_universe(td / "uni.txt"), b.load_alias(td / "alias.tsv")
        pain, psy = b.trait_sets(td / "ols")
        a1, st1 = b.build_a1(td / "g.zip", pain, psy, uni, alias)
        rec("X1 A1 は 3 条件を満たす関連の両側の積", a1 == {"GENEA", "GENEB", "GENEJ"}, str(sorted(a1)))
        rec("X2 除外（PTSD・神経症・複数形質・遺伝子の間・p）と別名", st1.get("psy_dropped_multi_trait") == 1 and st1.get("pain_dropped_intergenic") == 1
            and "GENEC" not in a1 and "GENED" not in a1 and "GENEK" not in a1 and "GENEE" not in a1 and "GENEH" not in a1 and st1.get("psy_gene_alias") == 1)
        rec("X3 線維筋痛症などの追加と OLS の下位", O + "MONDO_0005546" in pain and O + "CHILDPAIN" in pain and O + "ANXCHILD" in psy and O + "OCDCHILD" not in psy)
        mp_pain, mp_psy = b.mp_sets(td / "mp.obo")
        rec("X4 MP の疼痛側・精神側", mp_pain == {"MP:0005407"} and mp_psy == {"MP:0001362", "MP:0001363", "MP:0003360"}, f"{sorted(mp_pain)} {sorted(mp_psy)}")
        a2, st2 = b.build_a2(td / "gp.rpt", mp_pain, mp_psy, b.load_hcop_pairs(td / "hcop.txt.gz", "mouse"), uni)
        hum = sorted({x[0] for x in a2})
        rec("X5 A2 のマウス→ヒト（同じ記号＋HCOP）", hum == ["GENED"] and st2["mouse_markers_both"] == 3 and st2["no_same_symbol_hcop_human"] == 2,
            f"{hum} {st2}")
        out = td / "out"
        args = ["--gwas-zip", str(td / "g.zip"), "--ols-dir", str(td / "ols"), "--mgi-genepheno", str(td / "gp.rpt"), "--mp-obo", str(td / "mp.obo"),
                "--hcop-mouse", str(td / "hcop.txt.gz"), "--universe", str(td / "uni.txt"), "--alias", str(td / "alias.tsv"), "--out-dir", str(out)]
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc1 = b.main(args)
            rc2 = b.main(args)
        shown = buf.getvalue()
        rec("X6 上書きしない・画面に遺伝子名を出さない", rc1 == 0 and rc2 == 2 and not any(g in shown for g in ("GENEA", "GENEB", "GENEJ", "GENED"))
            and (out / "A1_gwas_shared.csv").read_text().splitlines()[1:] == ["GENEA", "GENEB", "GENEJ"])
    print(f"\n{sum(res)}/{len(res)} PASS")
    sys.exit(0 if all(res) else 1)


if __name__ == "__main__":
    main()
