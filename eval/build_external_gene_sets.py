#!/usr/bin/env python
"""
build_external_gene_sets.py — 人の判断が入らない基準で「疼痛と抑うつ・不安の両方に関わる遺伝子」のセットを 2 つ作る
（OSF 追記 2 の準備・2026-12-01 PI 決定。段階 (iii) の最後の 1 回の評価に使う）

直観：正解 20 は PI が出典を確認して決めたので主観が入る。そこで公的なデータベースの決まった用語と規則だけで、
両側に関わる遺伝子を機械的に選ぶ。基準は vault のノート「残りの評価の検討_2026-12-01」に、データを開く前（12:50）に書き、
用語集の構造だけを見て補った点（8 つ）を理由つきで残してある。このスクリプトはそれをそのまま実装する。

  A1 ヒトの遺伝学（GWAS Catalog の全関連・オントロジーの注釈つき）
     疼痛側＝慢性疼痛（HP:0012532）・頭痛性疾患（MONDO:0021146）の下位（OLS の EFO の親子関係）＋ PAIN_EXTRA
     精神側＝うつ病性障害（MONDO:0002050）・不安症（MONDO:0005618）・うつ症状の測定（EFO_0007006）・不安の測定
            （EFO_0009863）の下位 − PSY_EXCLUDE（DSM-5 で不安症から外れたもの・神経症傾向）
     関連の条件＝p ≤ 5e-8・対応づけられた形質が 1 つだけ・遺伝子の内側の変異（INTERGENIC = 0）
     遺伝子＝MAPPED_GENE（「A - B」の形は使わない）を母集団の公式記号にそろえる（登録済みの別名表）
  A2 マウスの表現型（MGI の遺伝子型と表現型の対応・MP の用語集）
     疼痛側＝MP:0001968 の下位 − MP:0005316 の枝 − MP:0001968 そのもの
     精神側＝MP:0001362・MP:0003360 の下位
     遺伝子＝同じマーカーに疼痛側の注釈と精神側の注釈が両方ある（1 つのマーカーだけの遺伝子型）
     マウス→ヒト＝記号が同じ（大文字小文字は問わない）で、HCOP がその組を載せている（文献層の点と同じ登録済みの規則・同じ部品）

出力（--out-dir）：A1_gwas_shared.csv（symbol）・A2_mgi_shared.csv（symbol, mouse_symbol, mgi_marker）・
  external_sets_provenance.json（入力の SHA-256・規則・件数）。**画面には件数だけを出し、遺伝子名は出さない**。
正解リスト（eval/gold_set.csv）は開かない。
"""
from __future__ import annotations

import argparse
import collections
import csv
import hashlib
import io
import json
import re
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "pipeline"))
from layer_L1_literature import load_hcop_pairs  # noqa: E402  登録済みの文献層と同じ部品

SCRIPT_VERSION = "build_external_gene_sets/1.0"
O = "http://purl.obolibrary.org/obo/"
E = "http://www.ebi.ac.uk/efo/"
PAIN_ROOTS = [O + "HP_0012532", O + "MONDO_0021146"]
PAIN_EXTRA = [O + "MONDO_0005546", O + "MONDO_0011847", O + "MONDO_0100431", O + "HP_0012199", O + "HP_0012228", O + "MONDO_0019369"]
PSY_ROOTS = [O + "MONDO_0002050", O + "MONDO_0005618", E + "EFO_0007006", E + "EFO_0009863"]
PSY_EXCLUDE = [O + "MONDO_0005146", O + "MONDO_0008114", O + "MONDO_0005379"]   # PTSD・強迫症・神経症（neurotic disorder）
PSY_EXCLUDE_LABEL = re.compile(r"stress disorder|obsessive|compulsive|hoarding|trichotill|body dysmorph", re.I)
P_MAX = 5e-8
MP_PAIN_ROOT, MP_TACTILE = "MP:0001968", "MP:0005316"
MP_PSY_ROOTS = ["MP:0001362", "MP:0003360"]
OLS_FILES = {O + "HP_0012532": "HP_0012532", O + "MONDO_0021146": "MONDO_0021146", O + "MONDO_0002050": "MONDO_0002050",
             O + "MONDO_0005618": "MONDO_0005618", E + "EFO_0007006": "EFO_0007006", E + "EFO_0009863": "EFO_0009863"}


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def ols_subtree(ols_dir: Path, root: str, drop_label: re.Pattern | None = None) -> set[str]:
    d = json.loads((ols_dir / f"{OLS_FILES[root]}_descendants.json").read_text(encoding="utf-8"))
    if d["root"]["iri"] != root:
        raise SystemExit(f"OLS の応答の根が違う: {d['root']['iri']} != {root}")
    return {root} | {t["iri"] for t in d["descendants"] if not (drop_label and drop_label.search(t["label"]))}


def trait_sets(ols_dir: Path) -> tuple[set[str], set[str]]:
    pain = set(PAIN_EXTRA)
    for r in PAIN_ROOTS:
        pain |= ols_subtree(ols_dir, r)
    psy = set()
    for r in PSY_ROOTS:
        psy |= ols_subtree(ols_dir, r, PSY_EXCLUDE_LABEL if r.endswith("MONDO_0005618") else None)
    psy -= set(PSY_EXCLUDE)
    if pain & psy:
        raise SystemExit("疼痛側と精神側の形質が重なっている")
    return pain, psy


def load_universe(p: Path) -> dict[str, str]:
    return {ln.strip().upper(): ln.strip() for ln in p.read_text(encoding="utf-8").splitlines() if ln.strip()}


def load_alias(p: Path) -> dict[str, str]:
    out = {}
    for ln in p.read_text(encoding="utf-8").splitlines()[1:]:
        if "\t" in ln:
            a, o = ln.split("\t", 1)
            out[a.strip().upper()] = o.strip()
    return out


def norm_symbol(s: str, uni: dict[str, str], alias: dict[str, str]) -> tuple[str | None, str]:
    s = s.strip().upper()
    if s in uni:
        return uni[s], "official"
    o = alias.get(s)
    if o and o.upper() in uni:
        return uni[o.upper()], "alias"
    return None, "not_in_universe"


def build_a1(gwas_zip: Path, pain: set[str], psy: set[str], uni, alias) -> tuple[set[str], dict]:
    st = collections.Counter()
    side = {"pain": set(), "psy": set()}
    with zipfile.ZipFile(gwas_zip) as z:
        members = z.infolist()
        if len(members) != 1:
            raise SystemExit(f"GWAS の zip の中身が 1 ファイルでない: {[m.filename for m in members]}")
        with z.open(members[0]) as raw:
            for r in csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8", errors="replace"), delimiter="\t"):
                try:
                    p = float(r["P-VALUE"])
                except (ValueError, TypeError):
                    st["p_unparsable"] += 1
                    continue
                if p > P_MAX:
                    continue
                uris = [u.strip() for u in (r["MAPPED_TRAIT_URI"] or "").split(",") if u.strip()]
                hit = "pain" if any(u in pain for u in uris) else "psy" if any(u in psy for u in uris) else None
                if not hit:
                    continue
                st[f"{hit}_associations"] += 1
                if len(uris) != 1:
                    st[f"{hit}_dropped_multi_trait"] += 1
                    continue
                if (r["INTERGENIC"] or "").strip() != "0":
                    st[f"{hit}_dropped_intergenic"] += 1
                    continue
                for g in re.split(r"[,;]", r["MAPPED_GENE"] or ""):
                    if not g.strip() or " - " in g:
                        continue
                    sym, how = norm_symbol(g, uni, alias)
                    st[f"{hit}_gene_{how}"] += 1
                    if sym:
                        side[hit].add(sym)
    a1 = side["pain"] & side["psy"]
    return a1, {**dict(st), "pain_genes": len(side["pain"]), "psy_genes": len(side["psy"]), "A1": len(a1)}


def obo_children(p: Path) -> dict[str, set[str]]:
    kids, cur = collections.defaultdict(set), None
    for line in p.read_text(encoding="utf-8").splitlines():
        if line == "[Term]":
            cur = None
        elif line.startswith("id: "):
            cur = line[4:].strip()
        elif line.startswith("is_a: ") and cur:
            kids[line[6:].split("!")[0].strip()].add(cur)
    return kids


def subtree(kids, root: str) -> set[str]:
    out, st = {root}, [root]
    while st:
        for c in kids.get(st.pop(), ()):
            if c not in out:
                out.add(c)
                st.append(c)
    return out


def mp_sets(mp_obo: Path) -> tuple[set[str], set[str]]:
    kids = obo_children(mp_obo)
    if MP_PAIN_ROOT not in kids or MP_TACTILE not in subtree(kids, MP_PAIN_ROOT):
        raise SystemExit("MP の用語集の形が想定と違う（MP:0001968 / MP:0005316）")
    pain = subtree(kids, MP_PAIN_ROOT) - subtree(kids, MP_TACTILE) - {MP_PAIN_ROOT}
    psy = set().union(*(subtree(kids, r) for r in MP_PSY_ROOTS))
    return pain, psy


def build_a2(genepheno: Path, mp_pain: set[str], mp_psy: set[str], hcop_pairs, uni) -> tuple[list[tuple[str, str, str]], dict]:
    st = collections.Counter()
    marks = {"pain": set(), "psy": set()}
    msym: dict[str, set[str]] = collections.defaultdict(set)
    for line in genepheno.read_text(encoding="utf-8").splitlines():
        c = line.split("\t")
        if len(c) < 8:
            continue
        mp = c[4].strip()
        s = "pain" if mp in mp_pain else "psy" if mp in mp_psy else None
        if not s:
            continue
        st[f"{s}_rows"] += 1
        markers = [m.strip() for m in re.split(r"[|,]", c[6]) if m.strip()]
        if len(markers) != 1:
            st[f"{s}_dropped_multi_marker"] += 1
            continue
        marks[s].add(markers[0])
        for al in c[1].split("|"):                      # アリルの記号「Gene<tm1...>」の前半＝マーカーの記号
            if "<" in al:
                msym[markers[0]].add(al.split("<", 1)[0].strip())
    both = marks["pain"] & marks["psy"]
    out, pairs_up = [], hcop_pairs
    for m in sorted(both):
        syms = msym.get(m, set())
        if len(syms) != 1:
            st["mouse_symbol_ambiguous_or_missing"] += 1
            continue
        ms = next(iter(syms)).upper()
        if ms in uni and (ms, ms) in pairs_up:
            out.append((uni[ms], next(iter(syms)), m))
        else:
            st["no_same_symbol_hcop_human"] += 1
    return out, {**dict(st), "pain_markers": len(marks["pain"]), "psy_markers": len(marks["psy"]),
                 "mouse_markers_both": len(both), "A2_human": len({x[0] for x in out})}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--gwas-zip", type=Path, required=True)
    ap.add_argument("--ols-dir", type=Path, required=True)
    ap.add_argument("--mgi-genepheno", type=Path, required=True)
    ap.add_argument("--mp-obo", type=Path, required=True)
    ap.add_argument("--hcop-mouse", type=Path, required=True)
    ap.add_argument("--universe", type=Path, default=HERE / "universe_protein_coding.txt")
    ap.add_argument("--alias", type=Path, default=HERE / "hgnc_alias_map.tsv")
    ap.add_argument("--out-dir", type=Path, required=True)
    a = ap.parse_args(argv)
    a.out_dir.mkdir(parents=True, exist_ok=True)
    for f in ("A1_gwas_shared.csv", "A2_mgi_shared.csv"):
        if (a.out_dir / f).exists():
            print(f"{a.out_dir / f} が既にある（上書きしない）")
            return 2
    uni, alias = load_universe(a.universe), load_alias(a.alias)
    pain, psy = trait_sets(a.ols_dir)
    a1, st1 = build_a1(a.gwas_zip, pain, psy, uni, alias)
    mp_pain, mp_psy = mp_sets(a.mp_obo)
    a2, st2 = build_a2(a.mgi_genepheno, mp_pain, mp_psy, load_hcop_pairs(a.hcop_mouse, "mouse"), uni)
    with open(a.out_dir / "A1_gwas_shared.csv", "w", encoding="utf-8", newline="\n") as f:
        f.write("symbol\n" + "".join(f"{s}\n" for s in sorted(a1)))
    with open(a.out_dir / "A2_mgi_shared.csv", "w", encoding="utf-8", newline="\n") as f:
        f.write("symbol,mouse_symbol,mgi_marker\n" + "".join(f"{h},{m},{k}\n" for h, m, k in sorted(set(a2))))
    prov = {"script": SCRIPT_VERSION, "code_sha256": sha256(Path(__file__)),
            "inputs_sha256": {k: sha256(p) for k, p in {"gwas_zip": a.gwas_zip, "mgi_genepheno": a.mgi_genepheno, "mp_obo": a.mp_obo,
                                                         "hcop_mouse": a.hcop_mouse, "universe": a.universe, "alias": a.alias}.items()},
            "ols_sha256": {p.name: sha256(p) for p in sorted(a.ols_dir.glob("*.json"))},
            "rules": {"pain_roots": PAIN_ROOTS, "pain_extra": PAIN_EXTRA, "psy_roots": PSY_ROOTS, "psy_exclude": PSY_EXCLUDE,
                      "psy_exclude_label": PSY_EXCLUDE_LABEL.pattern, "p_max": P_MAX, "single_mapped_trait": True,
                      "intragenic_only": True, "mp_pain": f"{MP_PAIN_ROOT} subtree minus {MP_TACTILE} subtree minus root",
                      "mp_psy": MP_PSY_ROOTS, "mouse_to_human": "same symbol (case-insensitive) and listed by HCOP"},
            "n_pain_traits": len(pain), "n_psy_traits": len(psy), "n_mp_pain": len(mp_pain), "n_mp_psy": len(mp_psy),
            "A1": st1, "A2": st2,
            "outputs_sha256": {f: sha256(a.out_dir / f) for f in ("A1_gwas_shared.csv", "A2_mgi_shared.csv")}}
    (a.out_dir / "external_sets_provenance.json").write_text(json.dumps(prov, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({"A1": st1["A1"], "A1_pain_genes": st1["pain_genes"], "A1_psy_genes": st1["psy_genes"],
                      "A2_mouse_markers_both": st2["mouse_markers_both"], "A2_human": st2["A2_human"],
                      "outputs_sha256": {k: v[:16] for k, v in prov["outputs_sha256"].items()}}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
