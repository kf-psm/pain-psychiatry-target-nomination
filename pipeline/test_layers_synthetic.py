#!/usr/bin/env python
"""
test_layers_synthetic.py — L2・L3 スクリプトを**合成データだけで**検証する

┌─ なぜ合成データなのか ─────────────────────────────────────┐
│ 事前登録 OSF §6-3-1：L2・L3 は**登録前に実データで実行しない**（実行すると │
│ 遺伝子ごとの点数＝部分的なランキングが決まり、§9-3 に当たるおそれがある）。 │
│ そこで、**答えを手で計算できる合成データ**を作り、スクリプトの出力が       │
│ 登録文の算式どおりになるかを照合する。                                     │
└───────────────────────────────────────────────────────┘

  A. L2 点数の段   10 遺伝子の合成世界。期待値は手計算（下の EXPECT_L2）
  B. L2 MAGMA 段   本物の参照データ（g1000_eur・GWAS ではない）に、22 番染色体だけの
                   合成 GWAS を流す。仕込んだ遺伝子だけがアンカーになるか
  C. L3            合成の単一核データ。除外・方向・オーソログ・検出フィルタの各規則（感度分析＝マウス）
  D. L3（主解析）  合成の bulk（ヒトの末梢神経に見立てる）。群と性別・性別の共変量・Ensembl→記号・止まる条件
  Z. 引数監査      起動した全サブプロセスの引数に実データのファイル名が 1 つも無いこと

実行（WS で）:
  source ~/miniforge3/etc/profile.d/conda.sh && conda activate scvi
  python pipeline/test_layers_synthetic.py
"""
from __future__ import annotations

import argparse
import gzip
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
PY = sys.executable
results: list[tuple[str, bool, str]] = []
COMMANDS: list[list[str]] = []
DATA = Path.home() / "work/claude-science/data"
REAL_DATA_MARKERS = ["GSE154659", "GSE144136", "GSE250152", "GWAS_Johnston", "GWAS_Howard", "chronic_pain-bgen",
                     "PGC_UKB", "gold_set", "human_mouse_hcop", "NCBI2Reactome", "human_reviewed_interactions",
                     "hgnc_complete_set", "universe_protein_coding"]


def rec(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(f"{'✓ PASS' if ok else '✗ FAIL'}  {name}" + (f"  — {detail}" if detail else ""), flush=True)


def run(cmd):
    COMMANDS.append([str(c) for c in cmd])
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True)
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def close(a, b, tol=1e-8):
    return abs(float(a) - float(b)) <= tol


# ============================================================ A. L2 点数の段（手計算と照合）

EXPECT_L2 = {  # symbol: (shared_pathways, interaction_min, n_partners, raw_score)
    "S1": (2, 1, 2, 5/12 + 1/4), "S2": (1, 1, 2, 1/6 + 1/4), "S3": (2, 0, 1, 5/12),
    "S4": (1, 0, 0, 1/6), "S5": (0, 1, 2, 1/4), "S6": (2, 2, 3, 5/12 + 1/2),
    "S7": (1, 1, 2, 1/6 + 1/4), "S8": (0, 0, 1, 0.0), "S9": (0, 0, 1, 0.0), "S10": (0, 0, 0, 0.0),
}


def test_L2_score(td: Path):
    syms = [f"S{i}" for i in range(1, 11)]
    (td / "universe.txt").write_text("\n".join(syms) + "\n")
    hg = [(s, str(1000 + i), f"P1000{i}" if i < 10 else "P10010") for i, s in enumerate(syms, 1)]
    hg = [(s, e, u + ("|P99999" if s in ("S4", "S9") else "")) for s, e, u in hg]   # P99999 は曖昧（2 遺伝子）
    hg.append(("OUT1", "1099", "P10099"))                                            # 母集団外
    pd.DataFrame(hg, columns=["symbol", "entrez_id", "uniprot_ids"]).to_csv(td / "hgnc.tsv", sep="\t", index=False)

    def genes_out(path, pmap):
        rows = ["GENE CHR START STOP NSNPS NPARAM N ZSTAT P"]
        for e in list(range(1001, 1011)) + [9999, 1099]:
            rows.append(f"{e} 1 1 2 10 5 1000 0 {pmap.get(e, 0.9):g}")
        Path(path).write_text("\n".join(rows) + "\n")
    # 疼痛アンカー = S1, S2（S4 の 3e-6 は閾値 2.59e-6 をわずかに上回る＝アンカーでない）。9999・1099 は除外されるべき
    genes_out(td / "pain.genes.out", {1001: 1e-10, 1002: 1e-10, 1003: 0.5, 1004: 3e-6, 9999: 1e-20, 1099: 1e-20})
    genes_out(td / "mdd.genes.out", {1003: 1e-12, 1005: 1e-8, 1001: 1e-7, 1099: 1e-20})

    rx = []
    def pw(pid, ents, sp="Homo sapiens", ev="TAS"):
        rx.extend(f"{e}\t{pid}\turl\tname\t{ev}\t{sp}" for e in ents)
    pw("R1", [1001, 1004, 1006]); pw("R2", [1002, 1003, 1007]); pw("R2", [1007], ev="IEA")   # 重複行
    pw("R3", [1002, 1008]); pw("R4", [1005, 1009]); pw("R5", [1001, 1003, 1006])
    pw("R2", [1010], sp="Mus musculus")                        # マウスの行は無視されるべき
    pw("R6", [1099, 1008])                                      # OUT1 を数えると R6 が共有になってしまう
    (td / "reactome.txt").write_text("\n".join(rx) + "\n")

    up = [("P10006", "S6", "P10002; P10003; P10001; P99999"), ("P10002", "S2", "P10006; P10005"),
          ("P10009", "S9", "P10005"), ("P10008", "S8", "P10007-2"),
          ("P10007", "S7", "PRO_0000000001 [P10001]"), ("P10010", "S10", "P10010; P10099; Q00000"),
          ("P10099", "OUT1", "P10003"), ("P10004", "S4", "Itself"), ("P10001", "S1", ""),
          ("P10003", "S3", ""), ("P10005", "S5", "")]
    pd.DataFrame(up, columns=["Entry", "Gene Names (primary)", "Interacts with"]).to_csv(
        td / "uniprot.tsv", sep="\t", index=False)

    out = td / "layer_L2_pathway.csv"
    code, log = run([PY, HERE / "layer_L2_pathway.py", "score", "--genes-pain", td / "pain.genes.out",
                     "--genes-mdd", td / "mdd.genes.out", "--reactome", td / "reactome.txt",
                     "--uniprot", td / "uniprot.tsv", "--hgnc", td / "hgnc.tsv",
                     "--universe", td / "universe.txt", "--out", out])
    rec("A0 L2 点数の段が完走する", code == 0, "" if code == 0 else log[-500:])
    if code != 0:
        return
    df = pd.read_csv(out).set_index("symbol")
    bad = [s for s, (p, i, n, r) in EXPECT_L2.items()
           if not (df.loc[s, "shared_pathways"] == p and df.loc[s, "interaction_min"] == i
                   and df.loc[s, "n_partners"] == n and close(df.loc[s, "raw_score"], r))]
    rec("A1 全 10 遺伝子で 経路成分・相互作用成分・相手数・点数 が手計算と一致", not bad,
        f"不一致 {bad}" if bad else "S6=0.9167 / S1=0.6667 / S2,S3,S7=0.4167 / S5=0.25 / S4=0.1667 / 他 0")
    pv = json.loads((td / "layer_L2_pathway_provenance.json").read_text(encoding="utf-8"))["score"]
    rec("A2 アンカー：しきい値ぎりぎり（3e-6）・母集団外・HGNC に無い遺伝子を正しく除外",
        (pv["n_anchor_pain"], pv["n_anchor_mdd"], pv["n_anchor_both"]) == (2, 3, 1),
        f"疼痛 {pv['n_anchor_pain']} / MDD {pv['n_anchor_mdd']} / 両方 {pv['n_anchor_both']}（期待 2/3/1）")
    rec("A3 共有パスウェイ：マウスの行・重複行・母集団外の遺伝子を数えない",
        pv["n_shared_pathways"] == 3, f"{pv['n_shared_pathways']}（期待 3：R1・R2・R5）")
    rec("A4 相互作用：アイソフォーム・切断産物は親へ、曖昧・母集団外・自分自身・不明は除外",
        pv["n_interaction_edges"] == 7 and pv["n_partner_tokens_unparsed"] == 1,
        f"辺 {pv['n_interaction_edges']}（期待 7）／解読不能 {pv['n_partner_tokens_unparsed']}（期待 1：Itself）")
    top = pd.read_csv(td / "layer_L2_pathway_top100_partners.csv")
    rec("A5 報告義務の上位表：点数の降順・同点は記号順",
        list(top["symbol"]) == ["S6", "S1", "S2", "S3", "S7", "S5", "S4"], str(list(top["symbol"])))
    rec("A6 出力は母集団の全遺伝子を記号順に 1 行ずつ（LF）",
        list(df.index) == sorted(EXPECT_L2) and b"\r" not in out.read_bytes(), f"{len(df)} 行")


# ============================================================ B. L2 MAGMA 段（合成 GWAS × 本物の参照データ）

def test_L2_magma(td: Path, magma: Path, bfile: Path, gene_loc: Path):
    if not (magma.exists() and Path(f"{bfile}.bed").exists() and gene_loc.exists()):
        rec("B0 MAGMA 段：本体・参照データ・遺伝子位置がそろっている", False, f"{magma} / {bfile} / {gene_loc}")
        return
    rng = np.random.default_rng(22)
    import io
    txt = subprocess.run(["awk", "$1==22", f"{bfile}.bim"], capture_output=True, text=True).stdout
    bim = pd.read_csv(io.StringIO(txt), sep=r"\s+", header=None, names=["chr", "snp", "cm", "bp", "a1", "a2"])
    loc = pd.read_csv(gene_loc, sep=r"\s+", header=None, names=["entrez", "chr", "start", "stop", "strand", "sym"],
                      dtype={"entrez": str, "chr": str})
    loc22 = loc[loc["chr"] == "22"].copy()
    bp = np.sort(bim["bp"].to_numpy())
    loc22["nsnp"] = np.searchsorted(bp, loc22["stop"], side="right") - np.searchsorted(bp, loc22["start"], side="left")
    # どの遺伝子とも領域が重ならない遺伝子だけを仕込みに使う（重なると隣の遺伝子までアンカーになり判定できない）
    st, sp = loc22["start"].to_numpy(), loc22["stop"].to_numpy()
    loc22["isolated"] = [((st <= b) & (sp >= a)).sum() == 1 for a, b in zip(st, sp)]
    cand = loc22[loc22["isolated"] & (loc22["nsnp"] >= 40) & (loc22["nsnp"] <= 400)].sort_values("entrez")
    plant_pain, plant_mdd, decoy = list(cand["entrez"][:2]), list(cand["entrez"][2:4]), cand["entrez"].iloc[4]
    loc22[["entrez", "chr", "start", "stop", "strand", "sym"]].to_csv(td / "chr22.gene.loc", sep="\t",
                                                                      header=False, index=False)

    def in_genes(ents):
        m = np.zeros(len(bim), bool)
        for _, g in loc22[loc22["entrez"].isin(ents)].iterrows():
            m |= (bim["bp"] >= g["start"]).to_numpy() & (bim["bp"] <= g["stop"]).to_numpy()
        return m

    p_bolt = rng.uniform(1e-3, 1, len(bim)); p_bolt[in_genes(plant_pain)] = 1e-30
    p_lin = rng.uniform(1e-3, 1, len(bim)); p_lin[in_genes([decoy])] = 1e-40      # 誤った列を読めば decoy が出る
    pain = pd.DataFrame({"SNP": bim["snp"], "CHR": 22, "BP": bim["bp"], "GENPOS": 0, "ALLELE1": bim["a1"],
                         "ALLELE0": bim["a2"], "A1FREQ": 0.3, "INFO": 1, "CHISQ_LINREG": 1, "P_LINREG": p_lin,
                         "BETA": 0, "SE": 1, "CHISQ_BOLT_LMM_INF": 1, "P_BOLT_LMM_INF": p_lin,
                         "CHISQ_BOLT_LMM": 1, "P_BOLT_LMM": p_bolt})
    with gzip.open(td / "synthetic_pain_gwas.txt.gz", "wt") as f:
        pain.to_csv(f, sep="\t", index=False)
    p_mdd = rng.uniform(1e-3, 1, len(bim)); p_mdd[in_genes(plant_mdd)] = 1e-30
    pd.DataFrame({"MarkerName": bim["snp"], "A1": bim["a1"].str.lower(), "A2": bim["a2"].str.lower(),
                  "Freq": 0.3, "LogOR": 0, "StdErrLogOR": 0.01, "P": p_mdd}).to_csv(
        td / "synthetic_mdd_gwas.txt", sep=" ", index=False)

    wd = td / "magma"
    code, log = run([PY, HERE / "layer_L2_pathway.py", "magma", "--gwas-pain", td / "synthetic_pain_gwas.txt.gz",
                     "--gwas-mdd", td / "synthetic_mdd_gwas.txt", "--magma", magma, "--bfile", bfile,
                     "--gene-loc", td / "chr22.gene.loc", "--workdir", wd])
    rec("B0 MAGMA 段が完走する（v1.10・注釈→遺伝子単位検定×2）", code == 0, "" if code == 0 else log[-600:])
    if code != 0:
        return
    thr = 0.05 / 19_299
    gp = pd.read_csv(wd / "pain.genes.out", sep=r"\s+", dtype={"GENE": str})
    gm = pd.read_csv(wd / "mdd.genes.out", sep=r"\s+", dtype={"GENE": str})
    a_pain, a_mdd = set(gp.loc[gp["P"] < thr, "GENE"]), set(gm.loc[gm["P"] < thr, "GENE"])
    rec("B1 疼痛：仕込んだ 2 遺伝子だけがアンカーになる", a_pain == set(plant_pain),
        f"アンカー {sorted(a_pain)} / 仕込み {plant_pain} / 解析遺伝子 {len(gp)}")
    rec("B2 疼痛：誤った p 値列（P_LINREG）に仕込んだ遺伝子はアンカーにならない＝P_BOLT_LMM を読んでいる",
        decoy not in a_pain, f"decoy {decoy} の P = {gp.loc[gp['GENE'] == decoy, 'P'].min():.3g}")
    rec("B3 MDD：仕込んだ 2 遺伝子だけがアンカーになる（位置を持たないファイルでも参照データの位置で割り当て）",
        a_mdd == set(plant_mdd), f"アンカー {sorted(a_mdd)} / 仕込み {plant_mdd}")
    pv = json.loads((wd / "magma_provenance.json").read_text(encoding="utf-8"))["magma"]
    rec("B4 記録：MAGMA の版・実行コマンド・入力の SHA-256 が残る",
        "v1.10" in pv["magma_version"] and len(pv["commands"]) == 3
        and all("--gene-model snp-wise=mean" in c for c in pv["commands"][1:])
        and not (wd / "pain_snp_pvalues.txt").exists(),
        f"{pv['magma_version']} / コマンド {len(pv['commands'])} 本 / 展開した一時ファイルは削除済み")


# ============================================================ C. L3（合成の単一核データ）

def make_L3(td: Path):
    rng = np.random.default_rng(3)
    bg = [f"Gm{i:03d}" for i in range(1, 151)]
    planted = ["Mup", "Mdn", "Mdisc", "Mlow", "Mfam1", "Mfam2", "Mfem", "Mcfa", "Mpac"]
    mgenes = bg + planted
    base = dict(zip(bg, rng.gamma(2.0, 1.5, len(bg))))
    base.update({"Mup": 3, "Mdn": 3, "Mdisc": 3, "Mlow": 0.004, "Mfam1": 3, "Mfam2": 3,
                 "Mfem": 0, "Mcfa": 0, "Mpac": 0})
    samples = [("Naive", "0", f"rep{r}") for r in range(1, 6)] + \
              [("SpNT", "6", "rep1"), ("SpNT", "24", "rep1"), ("SpNT", "24", "rep2"), ("SpNT", "72", "rep1"),
               ("ScNT", "12", "rep1"), ("ScNT", "12", "rep2"), ("Crush", "168", "rep1"), ("Crush", "168", "rep2"),
               ("CFA", "48", "rep1"), ("Paclitaxel", "168", "rep1"), ("Paclitaxel", "168", "rep2")]
    rows, cols, vals, names = [], [], [], []
    k = 0
    for cond, tm, rp in samples:
        inj = cond in ("SpNT", "ScNT", "Crush")
        sfac = dict(zip(mgenes, rng.lognormal(0, 0.1, len(mgenes))))
        sexes = ["male"] * 25 + (["female"] * 10 if (cond, rp) in (("Naive", "rep1"), ("Crush", "rep1")) else [])
        for sx in sexes:
            for gi, g in enumerate(mgenes):
                lam = base[g] * sfac[g]
                if g in ("Mup", "Mdisc") and inj: lam *= 4
                if g == "Mdn" and inj: lam *= 0.25
                if g == "Mfem" and sx == "female": lam = 5
                if g == "Mcfa" and cond == "CFA": lam = 5
                if g == "Mpac" and cond == "Paclitaxel": lam = 5
                v = rng.poisson(lam)
                if v:
                    rows.append(gi + 1); cols.append(k + 1); vals.append(v)
            names.append(f"{sx}_C57_{cond}_{tm}_{rp}_Ct_bc{k:05d}"); k += 1
    pd.DataFrame({"i": rows, "j": cols, "x": vals}).to_csv(td / "pain_trip.tsv", sep="\t", index=False)
    (td / "pain_genes.txt").write_text("\n".join(mgenes) + "\n")
    (td / "pain_cells.txt").write_text("\n".join(names) + "\n")
    code, log = run(["Rscript", "-e",
                     "suppressPackageStartupMessages(library(Matrix)); "
                     f"t <- read.delim('{td}/pain_trip.tsv'); g <- readLines('{td}/pain_genes.txt'); "
                     f"c <- readLines('{td}/pain_cells.txt'); "
                     "m <- sparseMatrix(i=t$i, j=t$j, x=as.numeric(t$x), dims=c(length(g), length(c)), dimnames=list(g, c)); "
                     f"saveRDS(m, '{td}/synthetic_pain.RDS')"])
    if code != 0:
        raise SystemExit("合成の疼痛 RDS を作れませんでした:\n" + log[-500:])

    hbg = [f"HG{i:03d}" for i in range(1, 151)]
    hplanted = ["UPG", "DNG", "DISC", "LOWG", "FAMG", "FEMG", "CFAG", "PACG", "HONLY"]
    hgenes = hbg + hplanted
    hbase = dict(zip(hgenes, rng.gamma(2.0, 1.5, len(hgenes))))
    hbase.update({"UPG": 3, "DNG": 3, "DISC": 3, "LOWG": 3, "FAMG": 3, "FEMG": 3, "CFAG": 3, "PACG": 3, "HONLY": 3})
    batch_fac = {(g, b): rng.lognormal(0, 0.2) for g in hgenes for b in range(1, 7)}
    rows, cols, vals, cells = [], [], [], []
    k = 0
    for b in range(1, 7):
        for cond in ("Control", "Suicide"):
            sfac = dict(zip(hgenes, rng.lognormal(0, 0.1, len(hgenes))))
            for c in range(30):
                for gi, g in enumerate(hgenes):
                    lam = hbase[g] * batch_fac[(g, b)] * sfac[g]
                    if g == "UPG" and cond == "Suicide": lam *= 4
                    if g in ("DNG", "DISC") and cond == "Suicide": lam *= 0.25
                    v = rng.poisson(lam)
                    if v:
                        rows.append(gi + 1); cols.append(k + 1); vals.append(v)
                cells.append(f"Ex_{c % 3}_L{c % 2}.{c % 5}_{cond}_B{b}_BC{k:06d}"); k += 1
    with gzip.open(td / "synthetic_psych.mtx.gz", "wt") as f:
        f.write("%%MatrixMarket matrix coordinate integer general\n")
        f.write(f"{len(hgenes)} {len(cells)} {len(vals)}\n")
        for i, j, v in zip(rows, cols, vals):
            f.write(f"{i} {j} {v}\n")
    with gzip.open(td / "synthetic_psych_genes.csv.gz", "wt") as f:
        f.write(",x\n" + "".join(f"{i},{g}\n" for i, g in enumerate(hgenes, 1)))
    with gzip.open(td / "synthetic_psych_cells.csv.gz", "wt") as f:
        f.write(",x\n" + "".join(f"{i},{c}\n" for i, c in enumerate(cells, 1)))

    hcols = ["human_entrez_gene", "human_ensembl_gene", "hgnc_id", "human_name", "human_symbol", "human_chr",
             "human_assert_ids", "mouse_entrez_gene", "mouse_ensembl_gene", "mgi_id", "mouse_name", "mouse_symbol",
             "mouse_chr", "mouse_assert_ids", "support"]
    pairs = list(zip(hbg, bg)) + [("UPG", "Mup"), ("UPG", "Mup"), ("DNG", "Mdn"), ("DISC", "Mdisc"),
                                  ("LOWG", "Mlow"), ("FAMG", "Mfam1"), ("FAMG", "Mfam2"), ("FEMG", "Mfem"),
                                  ("CFAG", "Mcfa"), ("PACG", "Mpac"), ("-", "Mzz"), ("ZZZ", "-")]
    hc = pd.DataFrame([["x"] * 4 + [h] + ["x"] * 6 + [m] + ["x"] * 3 for h, m in pairs], columns=hcols)
    with gzip.open(td / "synthetic_hcop.txt.gz", "wt") as f:
        hc.to_csv(f, sep="\t", index=False)
    uni = [g for g in hbg if g != "HG150"] + hplanted + ["NOTINDATA"]
    (td / "universe.txt").write_text("\n".join(uni) + "\n")
    return uni


def test_L3(td: Path):
    uni = make_L3(td)
    outs = []
    for k in (1, 2):
        out = td / f"run{k}" / "layer_L3_expression.csv"
        code, log = run(["Rscript", HERE / "layer_L3_expression.R", "--pain-source", "mouse_snrna",
                         "--pain-rds", td / "synthetic_pain.RDS", "--psych-mtx", td / "synthetic_psych.mtx.gz",
                         "--psych-genes", td / "synthetic_psych_genes.csv.gz",
                         "--psych-cells", td / "synthetic_psych_cells.csv.gz", "--hcop", td / "synthetic_hcop.txt.gz",
                         "--universe", td / "universe.txt", "--out", out])
        if code != 0:
            rec(f"C0 L3 が完走する（{k} 回目）", False, log[-800:])
            return
        outs.append(out)
    rec("C0 L3 が完走する（2 回）", True)
    df = pd.read_csv(outs[0], keep_default_na=True).set_index("symbol")
    pv = json.loads(outs[0].with_name("layer_L3_expression_provenance.json").read_text(encoding="utf-8"))

    rec("C1 疼痛側の試料集合：Naive 5 対 損傷 8、CFA・Paclitaxel を除外、雌の核 20 個を除外",
        (pv["pain"]["n_samples_control"], pv["pain"]["n_samples_injury"]) == (5, 8)
        and pv["pain"]["excluded_conditions"] == ["CFA", "Paclitaxel"] and pv["pain"]["n_nuclei_excluded_by_sex"] == 20,
        f"対照 {pv['pain']['n_samples_control']} / 損傷 {pv['pain']['n_samples_injury']} / "
        f"除外条件 {pv['pain']['excluded_conditions']} / 雌 {pv['pain']['n_nuclei_excluded_by_sex']}")
    rec("C2 精神側：バッチ 6 × 条件 2 の 12 試料", (pv["psych"]["n_samples"], pv["psych"]["n_batches"]) == (12, 6),
        f"{pv['psych']['n_samples']} 試料 / {pv['psych']['n_batches']} バッチ")
    u, d = df.loc["UPG"], df.loc["DNG"]
    rec("C3 両側で同じ向き（増加・減少とも）→ 点が付き、点＝縮小 LFC の小さい方の絶対値",
        u.lfc_pain > 0 and u.lfc_psych > 0 and close(u.raw_score, min(abs(u.lfc_pain), abs(u.lfc_psych)), 1e-8)
        and d.lfc_pain < 0 and d.lfc_psych < 0 and close(d.raw_score, min(abs(d.lfc_pain), abs(d.lfc_psych)), 1e-8),
        f"UPG {u.lfc_pain:.2f}/{u.lfc_psych:.2f}→{u.raw_score:.2f}　DNG {d.lfc_pain:.2f}/{d.lfc_psych:.2f}→{d.raw_score:.2f}")
    rec("C4 縮小推定後の大きさがもっともらしい（真の変化は log2(4)=2）",
        all(0.8 < abs(x) < 2.6 for x in (u.lfc_pain, u.lfc_psych, d.lfc_pain, d.lfc_psych)))
    dc = df.loc["DISC"]
    rec("C5 向きが逆 → 0（疼痛で増加・精神で減少）", dc.lfc_pain > 0 and dc.lfc_psych < 0 and dc.raw_score == 0,
        f"{dc.lfc_pain:.2f} / {dc.lfc_psych:.2f} → {dc.raw_score}")
    rec("C6 オーソログが多対 1（FAMG ← Mfam1・Mfam2）→ 対応なし・0",
        pd.isna(df.loc["FAMG", "pain_gene_id"]) and pd.isna(df.loc["FAMG", "lfc_pain"]) and df.loc["FAMG", "raw_score"] == 0)
    rec("C7 検出フィルタ：カウントの少ない遺伝子（LOWG ← Mlow）は疼痛側で欠測・0",
        pd.isna(df.loc["LOWG", "lfc_pain"]) and df.loc["LOWG", "raw_score"] == 0)
    rec("C8 除外の効き目：雌・CFA・Paclitaxel にだけ現れる遺伝子は検出されない（雌・Paclitaxel は 2 試料に仕込んだので含めていれば検出される。CFA は 1 試料なので C1 の試料数で確認）",
        all(pd.isna(df.loc[g, "lfc_pain"]) for g in ("FEMG", "CFAG", "PACG")))
    rec("C9 母集団の外（HG150）は出力に無く、データに無い遺伝子（NOTINDATA）・オーソログ無し（HONLY）は 0",
        "HG150" not in df.index and df.loc["NOTINDATA", "raw_score"] == 0 and df.loc["HONLY", "raw_score"] == 0
        and list(df.index) == sorted(uni), f"{len(df)} 行（母集団 {len(uni)}）")
    both = df.dropna(subset=["lfc_pain", "lfc_psych"])
    same = np.sign(both.lfc_pain) == np.sign(both.lfc_psych)
    expect = np.where(same, np.minimum(both.lfc_pain.abs(), both.lfc_psych.abs()), 0.0)
    rec("C10 全遺伝子で、点数を LFC の列から独立に計算し直すと一致する（照合する遺伝子が 100 未満なら FAIL）",
        len(both) >= 100 and np.allclose(both.raw_score.to_numpy(), expect, atol=1e-8), f"{len(both)} 遺伝子で照合")
    bgm = df.loc[[f"HG{i:03d}" for i in range(1, 150)]]
    rec("C11 変化を仕込んでいない背景遺伝子の点はごく小さい（縮小推定が効いている）",
        (bgm.raw_score > 0.5).mean() < 0.02, f"点 > 0.5 の背景遺伝子 {(bgm.raw_score > 0.5).sum()} / {len(bgm)}")
    rec("C12 決定論性：同じ入力から 2 回実行して出力がバイト同一", outs[0].read_bytes() == outs[1].read_bytes())
    count_only_check("C13", ["Rscript", HERE / "layer_L3_expression.R", "--pain-source", "mouse_snrna",
                             "--pain-rds", td / "synthetic_pain.RDS", "--psych-mtx", td / "synthetic_psych.mtx.gz",
                             "--psych-genes", td / "synthetic_psych_genes.csv.gz",
                             "--psych-cells", td / "synthetic_psych_cells.csv.gz", "--hcop", td / "synthetic_hcop.txt.gz",
                             "--universe", td / "universe.txt"], td / "count", pv)


def count_only_check(tag: str, cmd: list, wd: Path, pv_full: dict) -> None:
    """--count-only：件数だけを数え、DESeq2 を呼ばない。件数は本番（全部の実行）の「両側で LFC がある遺伝子数」と一致する"""
    out = wd / "count_only.json"
    code, log = run(cmd + ["--count-only", "--out", out])
    if code != 0:
        rec(f"{tag} --count-only が完走する", False, log[-600:]); return
    j = json.loads(out.read_text(encoding="utf-8"))
    r = j["count_only_result"]
    rec(f"{tag} --count-only：両側で検出される遺伝子数が、本番の「両側で LFC がある遺伝子数」と一致し、"
        "層の CSV を書かず、差分の記録（score）も無い",
        r["n_both_detected_in_universe"] == pv_full["score"]["n_both_lfc"] and j["count_only"] is True
        and "score" not in j and not list(wd.glob("*.csv")) and "DESeq2 は呼んでいない" in r["note"],
        f"件数だけ {r['n_both_detected_in_universe']} ／本番 {pv_full['score']['n_both_lfc']}"
        f"（疼痛側 {r['n_pain_detected_in_universe']}・精神側 {r['n_psych_detected_in_universe']}）")
    code, log = run(cmd + ["--count-only", "--out", wd / "x.csv"])
    rec(f"{tag}b --count-only で --out が .json でなければ止まる", code != 0 and ".json" in log)


# ============================================================ D. L3 主解析（合成の bulk：ヒトの末梢神経に見立てる）

HB_SEX = {"CON": ["F", "M", "M", "M", "M", "M"], "MN": ["F", "F", "F", "F", "F", "F", "F", "M"]}


def make_L3_human(td: Path) -> None:
    """GSE250152 と同じ形の合成データ：カウント表（1 列目＝Ensembl ID・見出しは空、列名 CON_*／MN_*）と series matrix。
    群と性別をわざと偏らせる（対照 女 1・男 5／病態 女 7・男 1）。SEXG は性別だけで変わる遺伝子（女で 8 倍）で、
    性別を共変量に入れなければ「病態で増える」ように見える。"""
    rng = np.random.default_rng(11)
    hb = [f"HG{i:03d}" for i in range(1, 151)]
    planted = ["UPG", "DNG", "DISC", "LOWG", "SEXG", "AMBG"]
    syms = hb + planted
    ens = {g: f"ENSG{90000000000 + i:011d}" for i, g in enumerate(syms)}
    base = dict(zip(syms, rng.gamma(2.0, 30.0, len(syms))))
    base.update({"UPG": 200, "DNG": 200, "DISC": 200, "LOWG": 0.3, "SEXG": 200, "AMBG": 200})
    samples = [(grp, i, sx) for grp in ("CON", "MN") for i, sx in enumerate(HB_SEX[grp], 1)]
    cols, mat = [], []
    for grp, i, sx in samples:
        sfac = rng.lognormal(0, 0.15, len(syms))
        col = []
        for gi, g in enumerate(syms):
            mu = base[g] * sfac[gi]
            if grp == "MN" and g in ("UPG", "DISC"):
                mu *= 4
            if grp == "MN" and g == "DNG":
                mu *= 0.25
            if g == "SEXG" and sx == "F":
                mu *= 8
            col.append(int(rng.negative_binomial(10, 10 / (10 + mu))))
        cols.append(f"{grp}_{i}"); mat.append(col)

    def counts(path, names):
        with gzip.open(path, "wt", encoding="utf-8") as f:
            f.write("," + ",".join(names) + "\n")
            for gi, g in enumerate(syms):
                f.write(ens[g] + "," + ",".join(str(m[gi]) for m in mat) + "\n")
    counts(td / "synthetic_pain_bulk.csv.gz", cols)
    counts(td / "synthetic_pain_bulk_badprefix.csv.gz", cols[:-1] + ["XX_1"])   # 想定外の接頭辞（止まるはず）

    sex_of = {f"{grp}_{i}": sx for grp, i, sx in samples}
    q = lambda xs: "\t".join(f'"{x}"' for x in xs)
    def series(path, with_sex):
        lines = ['!Series_title\t"synthetic"', '!Series_summary\t"this line must not be read"',
                 f"!Sample_title\t{q(cols)}", f"!Sample_characteristics_ch1\t{q(['tissue: nerve'] * len(cols))}"]
        if with_sex:
            lines.append(f"!Sample_characteristics_ch1\t{q(['Sex: ' + sex_of[c] for c in cols])}")
        lines += ["!series_matrix_table_begin", "!series_matrix_table_end"]
        with gzip.open(path, "wt", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
    series(td / "synthetic_series_matrix.txt.gz", True)
    series(td / "synthetic_series_matrix_nosex.txt.gz", False)

    # HGNC：AMBG の ID は 2 つの記号（AMBG・AMBG2）に結びつく＝曖昧なので対応づけない。HG149 の ID は HGNC に無い
    rows = [("symbol", "ensembl_gene_id", "locus_group")]
    rows += [(g, ens[g], "protein-coding gene") for g in syms if g not in ("HG149", "AMBG")]
    rows += [("AMBG", ens["AMBG"], "protein-coding gene"), ("AMBG2", ens["AMBG"], "protein-coding gene")]
    (td / "synthetic_hgnc.txt").write_text("\n".join("\t".join(r) for r in rows) + "\n", encoding="utf-8")


def test_L3_human(td: Path):
    uni = make_L3(td) + ["SEXG", "AMBG"]      # 精神側の合成データは C と同じものを使う
    (td / "universe.txt").write_text("\n".join(uni) + "\n")
    make_L3_human(td)
    common = ["--psych-mtx", td / "synthetic_psych.mtx.gz", "--psych-genes", td / "synthetic_psych_genes.csv.gz",
              "--psych-cells", td / "synthetic_psych_cells.csv.gz", "--hgnc", td / "synthetic_hgnc.txt",
              "--universe", td / "universe.txt"]
    def l3(counts, series, out):
        return run(["Rscript", HERE / "layer_L3_expression.R", "--pain-source", "human_bulk",
                    "--pain-counts", counts, "--pain-series", series, *common, "--out", out])
    outs = []
    for k in (1, 2):
        out = td / f"hrun{k}" / "layer_L3_expression.csv"
        code, log = l3(td / "synthetic_pain_bulk.csv.gz", td / "synthetic_series_matrix.txt.gz", out)
        if code != 0:
            rec(f"D0 L3（human_bulk）が完走する（{k} 回目）", False, log[-800:])
            return
        outs.append(out)
    rec("D0 L3（human_bulk）が完走する（2 回）", True)
    df = pd.read_csv(outs[0], keep_default_na=True).set_index("symbol")
    pv = json.loads(outs[0].with_name("layer_L3_expression_provenance.json").read_text(encoding="utf-8"))
    p = pv["pain"]
    rec("D1 疼痛側の試料：対照 6（女 1・男 5）／病態 8（女 7・男 1）",
        pv["pain_source"] == "human_bulk" and (p["n_samples_control"], p["n_samples_case"]) == (6, 8)
        and p["sex_control"] == {"F": 1, "M": 5} and p["sex_case"] == {"F": 7, "M": 1},
        f"対照 {p['n_samples_control']} {p['sex_control']} / 病態 {p['n_samples_case']} {p['sex_case']}")
    u, d = df.loc["UPG"], df.loc["DNG"]
    rec("D2 両側で同じ向き → 点が付き、点＝縮小 LFC の小さい方の絶対値",
        u.lfc_pain > 0 and u.lfc_psych > 0 and close(u.raw_score, min(abs(u.lfc_pain), abs(u.lfc_psych)), 1e-8)
        and d.lfc_pain < 0 and d.lfc_psych < 0 and close(d.raw_score, min(abs(d.lfc_pain), abs(d.lfc_psych)), 1e-8),
        f"UPG {u.lfc_pain:.2f}/{u.lfc_psych:.2f}→{u.raw_score:.2f}　DNG {d.lfc_pain:.2f}/{d.lfc_psych:.2f}→{d.raw_score:.2f}")
    # 性別を無視した素朴な比（試料ごとに総数で割った値の、群平均の比）。これが大きいことで、D3 が意味のある検査になる
    raw = pd.read_csv(td / "synthetic_pain_bulk.csv.gz", index_col=0)
    pos = raw[(raw > 0).all(axis=1)]
    lg = np.log(pos)
    sf = np.exp((lg.sub(lg.mean(axis=1), axis=0)).median())      # DESeq2 と同じ「中央値比」の正規化係数
    nrm = raw / sf
    ens_sexg = raw.index[150 + 4]
    crude = float(np.log2(nrm.loc[ens_sexg, [c for c in nrm if c.startswith("MN")]].mean()
                          / nrm.loc[ens_sexg, [c for c in nrm if c.startswith("CON")]].mean()))
    sg = df.loc["SEXG"]
    rec("D3 性別だけで変わる遺伝子（SEXG）は、性別を共変量に入れたので「病態の差」にならない",
        crude > 1.0 and pd.notna(sg.lfc_pain) and abs(sg.lfc_pain) < 0.5,
        f"性別を無視した素朴な log2 比 {crude:.2f} → 共変量を入れた縮小 LFC {sg.lfc_pain:.3f}")
    rec("D4 曖昧な Ensembl ID（AMBG：2 つの記号に結びつく）は対応づけない",
        pd.isna(df.loc["AMBG", "lfc_pain"]) and pd.isna(df.loc["AMBG", "pain_gene_id"])
        and df.loc["AMBG", "raw_score"] == 0 and pv["id_mapping"]["n_ensembl_ambiguous_dropped"] == 1,
        f"曖昧で落とした ID {pv['id_mapping']['n_ensembl_ambiguous_dropped']} 個")
    h149 = df.loc["HG149"]
    rec("D5 HGNC に無い ID（HG149）は疼痛側だけ欠測・0（精神側の LFC は残る）",
        pd.isna(h149.lfc_pain) and pd.notna(h149.lfc_psych) and h149.raw_score == 0)
    dc = df.loc["DISC"]
    rec("D6 向きが逆（DISC：疼痛で増加・精神で減少）→ 0、検出フィルタ（LOWG）→ 疼痛側で欠測・0",
        dc.lfc_pain > 0 and dc.lfc_psych < 0 and dc.raw_score == 0
        and pd.isna(df.loc["LOWG", "lfc_pain"]) and df.loc["LOWG", "raw_score"] == 0,
        f"DISC {dc.lfc_pain:.2f}/{dc.lfc_psych:.2f}→{dc.raw_score}")
    rec("D7 pain_gene_id に Ensembl ID が入る・母集団の全遺伝子が 1 行ずつ出る",
        str(df.loc["UPG", "pain_gene_id"]).startswith("ENSG") and list(df.index) == sorted(uni),
        f"{len(df)} 行（母集団 {len(uni)}）")
    bh = df.dropna(subset=["lfc_pain", "lfc_psych"])
    ex_h = np.where(np.sign(bh.lfc_pain) == np.sign(bh.lfc_psych), np.minimum(bh.lfc_pain.abs(), bh.lfc_psych.abs()), 0.0)
    rec("D8 全遺伝子で、点数を LFC の列から独立に計算し直すと一致する（照合する遺伝子が 100 未満なら FAIL）",
        len(bh) >= 100 and np.allclose(bh.raw_score.to_numpy(), ex_h, atol=1e-8), f"{len(bh)} 遺伝子で照合")
    rec("D8b 決定論性：同じ入力から 2 回実行して出力がバイト同一", outs[0].read_bytes() == outs[1].read_bytes())
    count_only_check("D11", ["Rscript", HERE / "layer_L3_expression.R", "--pain-source", "human_bulk",
                             "--pain-counts", td / "synthetic_pain_bulk.csv.gz",
                             "--pain-series", td / "synthetic_series_matrix.txt.gz", *common], td / "count", pv)
    # 止まる条件（エラーの文言は日本語なので、ロケールに左右されない ASCII の部分で確かめる）
    code, log = l3(td / "synthetic_pain_bulk_badprefix.csv.gz", td / "synthetic_series_matrix.txt.gz",
                   td / "hbad1" / "x.csv")
    rec("D9 列名の接頭辞が想定外（XX_1）なら止まる", code != 0 and "XX" in log and not (td / "hbad1" / "x.csv").exists(),
        log.strip().splitlines()[-1][:120] if log.strip() else "")
    code, log = l3(td / "synthetic_pain_bulk.csv.gz", td / "synthetic_series_matrix_nosex.txt.gz",
                   td / "hbad2" / "x.csv")
    rec("D10 series matrix に「Sex:」の行が無ければ止まる", code != 0 and "Sex:" in log
        and not (td / "hbad2" / "x.csv").exists(), log.strip().splitlines()[-1][:120] if log.strip() else "")


# ============================================================ main

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--magma", default=str(DATA / "MAGMA/magma"))
    ap.add_argument("--bfile", default=str(DATA / "MAGMA/g1000_eur"))
    ap.add_argument("--gene-loc", default=str(DATA / "MAGMA/NCBI37.3.gene.loc"))
    ap.add_argument("--skip-magma", action="store_true", help="B を飛ばす（飛ばした事実は FAIL として数える）")
    a = ap.parse_args()
    with tempfile.TemporaryDirectory(prefix="layers_synth_") as tds:
        td = Path(tds)
        for sub in ("A", "B", "C", "D"):
            (td / sub).mkdir()
        test_L2_score(td / "A")
        if a.skip_magma:
            rec("B MAGMA 段", False, "--skip-magma で飛ばした")
        else:
            test_L2_magma(td / "B", Path(a.magma), Path(a.bfile), Path(a.gene_loc))
        test_L3(td / "C")
        test_L3_human(td / "D")
    off = [(i, p) for i, c in enumerate(COMMANDS) for p in c if any(m in p for m in REAL_DATA_MARKERS)]
    rec("Z 引数監査：起動した全サブプロセスの引数に実データのファイル名が 1 つも無い",
        not off, f"起動 {len(COMMANDS)} 本" if not off else f"★違反 {off[:3]}")
    n_fail = sum(1 for _, ok, _ in results if not ok)
    print("\n" + "=" * 66)
    print(f"結果: {len(results) - n_fail}/{len(results)} PASS")
    print("実データ（GWAS・単一核・Reactome・UniProt・HGNC・HCOP・母集団・正解リスト）は一切使っていない")
    print("=== DONE ===")
    sys.exit(1 if n_fail else 0)


if __name__ == "__main__":
    main()
