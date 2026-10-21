#!/usr/bin/env python
"""
layer_L2_pathway.py — 経路・相互作用層（L2）。事前登録 OSF §6-3-1「L2 の算式」の逐語実装

直観：「痛みの遺伝研究で目立った遺伝子」と「うつの遺伝研究で目立った遺伝子」の
**両方の近くにいる遺伝子**に点を付ける。近さは 2 通りで測る——同じ反応経路に入っているか
（Reactome）、タンパク質どうしが直接くっつくか（UniProt）。

2 段に分かれる（段ごとに単独で実行・検証できるようにするため）：

  magma  GWAS 2 本から遺伝子ごとの p 値を MAGMA v1.10 で計算する
  score  遺伝子ごとの p 値・Reactome・UniProt・HGNC から L2 の点数を計算する
  all    magma → score を続けて行う

使い方（実データでの実行は事前登録の後。登録前は test_layers_synthetic.py の合成データだけで動かす）:
  python pipeline/layer_L2_pathway.py all \\
      --gwas-pain   data/GWAS_Johnston2019/chronic_pain-bgen.stats.gz \\
      --gwas-mdd    data/GWAS_Howard2019/PGC_UKB_depression_genome-wide.txt \\
      --magma       data/MAGMA/magma --bfile data/MAGMA/g1000_eur \\
      --gene-loc    data/MAGMA/NCBI37.3.gene.loc --workdir out/L2_magma \\
      --reactome    data/Reactome/NCBI2Reactome_All_Levels.txt \\
      --uniprot     data/UniProt/human_reviewed_interactions.tsv \\
      --hgnc        data/HGNC/hgnc_complete_set.txt \\
      --out         out/layer_L2_pathway.csv

出力:
  --out                       母集団の全遺伝子 1 行ずつ（symbol, raw_score, 内訳列）
  <out>_top100_partners.csv   報告義務（§6-3-1 L2 の 5）：上位 100 遺伝子の相互作用の相手数
  <out>_provenance.json       入力の SHA-256・定数・件数
"""
from __future__ import annotations

import argparse
import gzip
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fractions import Fraction  # noqa: E402
from layer_common import (UNIVERSE_DEFAULT, load_hgnc, load_universe, rank_percentile_exact,  # noqa: E402
                          sha256, to_float, write_json, write_layer)

# ---- 事前登録で固定した値（OSF §6-3-1 L2 の 1）。変えるときは登録文の改訂＝逸脱 ----
MAGMA_VERSION = "v1.10"
ALPHA, BONFERRONI_N = 0.05, 19_299
ANCHOR_P = ALPHA / BONFERRONI_N                     # ≈ 2.59e-6
GWAS = {
    "pain": {"snp": "SNP", "p": "P_BOLT_LMM", "n": 387_649},
    "mdd":  {"snp": "MarkerName", "p": "P", "n": 500_199},
}
GENE_MODEL = "snp-wise=mean"                         # SNP の p 値入力時の MAGMA の既定（明示して固定）

_ACC = re.compile(r"^[A-Z0-9]{6,10}$")
_ISO = re.compile(r"^([A-Z0-9]{6,10})-\d+$")
_PRO = re.compile(r"^PRO_\d+\s*\[([A-Z0-9]{6,10})\]$")


# ============================================================== MAGMA 段

def _run(cmd: list[str], log: list) -> None:
    log.append(" ".join(cmd))
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"MAGMA が失敗しました（exit {r.returncode}）:\n{' '.join(cmd)}\n{r.stdout[-1500:]}\n{r.stderr[-1500:]}")


def magma_stage(a) -> dict:
    wd = Path(a.workdir); wd.mkdir(parents=True, exist_ok=True)
    ver = subprocess.run([a.magma, "--version"], capture_output=True, text=True).stdout
    if MAGMA_VERSION not in ver:
        raise SystemExit(f"MAGMA の版が登録と違います（登録 {MAGMA_VERSION} / 実際 {ver.strip()!r}）")
    cmds: list[str] = []
    # 1) 遺伝子への SNP の割り当て：位置は参照データ .bim のもの、窓は付けない（MAGMA の既定）
    _run([a.magma, "--annotate", "--snp-loc", f"{a.bfile}.bim", "--gene-loc", a.gene_loc,
          "--out", str(wd / "annot")], cmds)
    out = {}
    for side, path in (("pain", a.gwas_pain), ("mdd", a.gwas_mdd)):
        spec = GWAS[side]
        src = Path(path)
        if src.suffix == ".gz":                     # MAGMA は gzip を読まないので、中身を変えずに展開だけする
            plain = wd / f"{side}_snp_pvalues.txt"
            with gzip.open(src, "rb") as fi, open(plain, "wb") as fo:
                shutil.copyfileobj(fi, fo)
        else:
            plain = src
        # 2) 遺伝子単位の検定。SNP・遺伝子の除外条件は加えない（MAGMA の既定の処理のみ）
        _run([a.magma, "--bfile", a.bfile,
              "--pval", str(plain), f"use={spec['snp']},{spec['p']}", f"N={spec['n']}",
              "--gene-annot", str(wd / "annot.genes.annot"),
              "--gene-model", GENE_MODEL,
              "--out", str(wd / side)], cmds)
        out[side] = str(wd / f"{side}.genes.out")
        if plain != src:
            plain.unlink()                          # 展開した一時ファイルは残さない（元の gz が正本）
    return {"magma_version": ver.strip(), "commands": cmds, "genes_out": out,
            "inputs": {"gwas_pain": sha256(a.gwas_pain), "gwas_mdd": sha256(a.gwas_mdd),
                       "bfile_bim": sha256(f"{a.bfile}.bim"), "bfile_bed": sha256(f"{a.bfile}.bed"),
                       "gene_loc": sha256(a.gene_loc)}}


# ============================================================== 点数の段

def read_gene_p(path: str, ent2sym: dict, uni: set) -> pd.Series:
    """MAGMA の .genes.out から 記号→p 値（母集団内のみ）。"""
    g = pd.read_csv(path, sep=r"\s+", dtype={"GENE": str})
    g["symbol"] = g["GENE"].map(ent2sym)
    g = g[g["symbol"].isin(uni)]
    return g.set_index("symbol")["P"].astype(float)


def parse_partner(token: str) -> str | None:
    """相互作用欄の 1 項目 → accession。アイソフォーム `-n` と切断産物 `PRO_… [ACC]` は親の accession にする。"""
    t = token.strip()
    if _ACC.match(t):
        return t
    m = _ISO.match(t) or _PRO.match(t)
    return m.group(1) if m else None


def score_stage(a) -> dict:
    uni_list = load_universe(a.universe)
    uni = set(uni_list)
    ent2sym, acc2sym, hgnc_diag = load_hgnc(a.hgnc)

    p_pain = read_gene_p(a.genes_pain, ent2sym, uni)
    p_mdd = read_gene_p(a.genes_mdd, ent2sym, uni)
    A_pain = set(p_pain.index[p_pain < ANCHOR_P])
    A_mdd = set(p_mdd.index[p_mdd < ANCHOR_P])

    # ---- 経路成分 p(g) ----
    r = pd.read_csv(a.reactome, sep="\t", header=None, dtype=str, usecols=[0, 1, 5])
    r = r[r[5] == "Homo sapiens"]
    r["symbol"] = r[0].map(ent2sym)
    r = r[r["symbol"].isin(uni)][["symbol", 1]].drop_duplicates()
    members = r.groupby(1)["symbol"].apply(set)
    shared = [pw for pw, m in members.items() if (m & A_pain) and (m & A_mdd)]
    p_g = r[r[1].isin(shared)].groupby("symbol").size()

    # ---- 相互作用成分 i(g) ----
    u = pd.read_csv(a.uniprot, sep="\t", dtype=str).fillna("")
    edges: set[tuple[str, str]] = set()
    n_tok = n_tok_unparsed = 0
    for entry, inter in zip(u["Entry"], u["Interacts with"]):
        s1 = acc2sym.get(entry.strip())
        if s1 not in uni or not inter:
            continue
        for tok in inter.split(";"):
            if not tok.strip():
                continue
            n_tok += 1
            acc = parse_partner(tok)
            if acc is None:
                n_tok_unparsed += 1
                continue
            s2 = acc2sym.get(acc)
            if s2 in uni and s2 != s1:
                edges.add(tuple(sorted((s1, s2))))
    nbr: dict[str, set[str]] = {}
    for x, y in edges:
        nbr.setdefault(x, set()).add(y)
        nbr.setdefault(y, set()).add(x)
    i_g = {}
    for g in uni_list:
        closed = nbr.get(g, set()) | {g}          # 閉近傍：自分自身を含める
        i_g[g] = min(len(closed & A_pain), len(closed & A_mdd))

    df = pd.DataFrame({"symbol": uni_list})
    df["shared_pathways"] = df["symbol"].map(p_g).fillna(0).astype(int)
    df["interaction_min"] = df["symbol"].map(i_g).astype(int)
    df["n_partners"] = df["symbol"].map(lambda g: len(nbr.get(g, ()))).astype(int)
    df["anchor_pain"] = df["symbol"].isin(A_pain).astype(int)
    df["anchor_mdd"] = df["symbol"].isin(A_mdd).astype(int)
    rp = rank_percentile_exact(df["shared_pathways"])
    ri = rank_percentile_exact(df["interaction_min"])
    half = Fraction(1, 2)
    # 分数のまま足し、最後に 1 度だけ小数に直す（数学的な同点を誤差で崩さない。layer_common の注記）
    df["r_p"] = to_float(rp)
    df["r_i"] = to_float(ri)
    df["raw_score"] = to_float(pd.Series([half * a + half * b for a, b in zip(rp, ri)], index=df.index))

    out = Path(a.out)
    write_layer(df[["symbol", "raw_score", "shared_pathways", "interaction_min", "n_partners",
                    "anchor_pain", "anchor_mdd", "r_p", "r_i"]], uni_list, out)

    # 報告義務：上位 100 遺伝子の相手数（点が同じなら記号順）
    top = df[df["raw_score"] > 0].sort_values(["raw_score", "symbol"], ascending=[False, True]).head(100)
    top_path = out.with_name(out.stem + "_top100_partners.csv")
    top[["symbol", "raw_score", "n_partners"]].to_csv(top_path, index=False, lineterminator="\n",
                                                       float_format="%.10g")
    return {
        "anchor_threshold": ANCHOR_P,
        "n_anchor_pain": len(A_pain), "n_anchor_mdd": len(A_mdd),
        "n_anchor_both": len(A_pain & A_mdd),
        "n_reactome_pathways": int(members.size), "n_shared_pathways": len(shared),
        "n_interaction_edges": len(edges), "n_partner_tokens": n_tok,
        "n_partner_tokens_unparsed": n_tok_unparsed,
        "n_genes_shared_pathways_gt0": int((df["shared_pathways"] > 0).sum()),
        "n_genes_interaction_gt0": int((df["interaction_min"] > 0).sum()),
        "n_genes_raw_gt0": int((df["raw_score"] > 0).sum()),
        "n_universe": len(uni_list), "hgnc": hgnc_diag,
        "inputs": {k: sha256(getattr(a, k)) for k in
                   ("genes_pain", "genes_mdd", "reactome", "uniprot", "hgnc", "universe")},
        "outputs": {"layer": str(out), "top100": str(top_path)},
    }


# ============================================================== CLI

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def add_magma(p):
        p.add_argument("--gwas-pain", required=True)
        p.add_argument("--gwas-mdd", required=True)
        p.add_argument("--magma", required=True)
        p.add_argument("--bfile", required=True, help="参照データの接頭辞（.bed/.bim/.fam）")
        p.add_argument("--gene-loc", required=True)
        p.add_argument("--workdir", required=True)

    def add_score(p, need_genes=True):
        if need_genes:
            p.add_argument("--genes-pain", required=True)
            p.add_argument("--genes-mdd", required=True)
        p.add_argument("--reactome", required=True)
        p.add_argument("--uniprot", required=True)
        p.add_argument("--hgnc", required=True)
        p.add_argument("--universe", default=str(UNIVERSE_DEFAULT))
        p.add_argument("--out", required=True)

    add_magma(sub.add_parser("magma"))
    add_score(sub.add_parser("score"))
    p_all = sub.add_parser("all")
    add_magma(p_all)
    add_score(p_all, need_genes=False)
    a = ap.parse_args(argv)

    prov = {"script": "layer_L2_pathway.py", "run_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "command": a.cmd}
    if a.cmd in ("magma", "all"):
        prov["magma"] = magma_stage(a)
    if a.cmd == "all":
        a.genes_pain, a.genes_mdd = prov["magma"]["genes_out"]["pain"], prov["magma"]["genes_out"]["mdd"]
    if a.cmd in ("score", "all"):
        prov["score"] = score_stage(a)
        write_json(prov, Path(a.out).with_name(Path(a.out).stem + "_provenance.json"))
    else:
        write_json(prov, Path(a.workdir) / "magma_provenance.json")
    print("=== L2 DONE ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
