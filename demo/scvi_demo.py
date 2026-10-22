#!/usr/bin/env python
"""
scVI single-cell integration demo — RTX 5090 (Blackwell / sm_120)
================================================================

目的（Claude Science Cohort 申請 Q3 の "予備成果物" を事実化するため）:
  公開 scRNA-seq/snRNA-seq（例：後根神経節 DRG / 脊髄後角 / うつ病 前頭前野）に対し、
  Scanpy + scVI で **バッチ補正済み埋め込み（latent）＋細胞型アノテーション** を生成し、
  「臨床医だが単一細胞統合を自分で回せる」ことの具体的証拠（UMAP図・h5ad）を残す。

パイプライン:
  load(h5ad) -> QC -> HVG(batch-aware) -> scVI(バッチ補正) -> latent
             -> neighbors/UMAP -> Leiden -> マーカーによる細胞型注釈
             -> 神経炎症シグネチャのスコアリング（本研究の"共有経路"を先取り）
             -> 図・latent付きh5ad を保存

使い方:
  # 本番（DRG等の公開データを渡す。--batch-key はサンプル/ドナー列名）
  python scvi_demo.py --adata data/drg.h5ad --batch-key sample_id --out out/drg

  # スモーク（データ未取得でもパイプラインの疎通を確認：scvi-tools 同梱データを使用）
  python scvi_demo.py --smoke --out out/smoke

注意:
  - GPU は torch(cu128, sm_120対応, stable>=2.9) が前提。'no kernel image' が出たら
    実装チェックリスト WS-A（cu128 stable で入れ直し）を参照。GPU不可時は --cpu で退避可。
  - 生カウント（integer counts）を layers['counts'] か .X に必要（scVIはカウントを前提）。
"""
from __future__ import annotations
import argparse
import os
from pathlib import Path


def log(msg: str) -> None:
    print(f"[scvi_demo] {msg}", flush=True)


# --- 神経炎症/ミクログリア活性化シグネチャ（本研究の"共有経路"の代表例） -----------------
# ※ ヒト遺伝子シンボル。マウスデータではタイトルケース（Tnf, Il6 ...）に読み替える。
NEUROINFLAMMATION_SIGNATURE = [
    "TNF", "IL6", "IL1B", "TLR4", "NFKB1", "P2RX7",
    "CCL2", "TSPO", "AIF1", "CX3CR1", "C1QA", "C1QB",
]

# --- 細胞型マーカー（DRG/脊髄/脳で汎用的に効く代表マーカー。データに応じて調整） ---------
CELLTYPE_MARKERS = {
    "Neuron":          ["RBFOX3", "SNAP25", "SYT1", "MAP2"],
    "Sensory_neuron":  ["PRPH", "SCN10A", "TRPV1", "CALCA"],   # DRG侵害受容ニューロン
    "Microglia":       ["P2RY12", "CX3CR1", "AIF1", "C1QA"],
    "Astrocyte":       ["GFAP", "AQP4", "SLC1A2"],
    "Oligodendrocyte": ["MOBP", "PLP1", "MBP"],
    "OPC":             ["PDGFRA", "CSPG4"],
    "Endothelial":     ["CLDN5", "PECAM1"],
    "Schwann":         ["MPZ", "PMP22"],                        # 末梢（DRG）
}


def get_args():
    p = argparse.ArgumentParser(description="scVI integration demo (Blackwell)")
    p.add_argument("--adata", type=str, default=None,
                   help="入力 .h5ad（生カウントを含むこと）。未指定かつ--smokeでscvi同梱データ")
    p.add_argument("--batch-key", type=str, default=None,
                   help="バッチ補正の対象列（例 sample_id / donor / batch）")
    p.add_argument("--counts-layer", type=str, default=None,
                   help="生カウントの layer 名（未指定なら .X を生カウントとみなす）")
    p.add_argument("--out", type=str, default="out/demo", help="出力ディレクトリ")
    p.add_argument("--n-hvg", type=int, default=2000, help="高変動遺伝子数")
    p.add_argument("--hvg-min-cells", type=int, default=10,
                   help="HVG前の遺伝子フィルタ（seurat_v3 loess特異点対策。超スパースなら↑）")
    p.add_argument("--n-latent", type=int, default=30, help="scVI latent 次元")
    p.add_argument("--max-epochs", type=int, default=200,
                   help="scVI 学習エポック（予備デモは100-200で十分）")
    p.add_argument("--min-genes", type=int, default=200, help="QC: 最小遺伝子数/細胞")
    p.add_argument("--max-pct-mt", type=float, default=15.0, help="QC: 最大MT%")
    p.add_argument("--mouse", action="store_true",
                   help="マウスデータ（マーカー/シグネチャをタイトルケースに変換）")
    p.add_argument("--use-raw", action="store_true",
                   help="CELLxGENE h5ad 等で adata.raw に生カウントがある場合に使用（.Xが正規化値のとき）")
    p.add_argument("--symbol-col", type=str, default=None,
                   help="var の遺伝子シンボル列。CELLxGENEは 'feature_name'。未指定でも自動検出")
    p.add_argument("--cpu", action="store_true", help="GPUを使わず退避実行")
    p.add_argument("--smoke", action="store_true",
                   help="scvi-tools 同梱データでパイプライン疎通のみ確認")
    return p.parse_args()


def to_mouse(genes: list[str]) -> list[str]:
    return [g.capitalize() for g in genes]


def main():
    args = get_args()
    # 重い依存は関数内 import（--help を軽く保つ）
    import scanpy as sc
    import scvi
    import numpy as np

    outdir = Path(args.out)
    (outdir / "figures").mkdir(parents=True, exist_ok=True)
    sc.settings.figdir = str(outdir / "figures")
    sc.settings.verbosity = 1

    accelerator = "cpu" if args.cpu else "auto"
    log(f"scanpy={sc.__version__} scvi-tools={scvi.__version__} accelerator={accelerator}")

    # ---- 1. データ読み込み --------------------------------------------------------
    if args.smoke or args.adata is None:
        log("SMOKE: scvi-tools 同梱 heart_cell_atlas をロード（パイプライン疎通確認）")
        adata = scvi.data.heart_cell_atlas_subsampled()
        batch_key = "cell_source"          # 同梱データのバッチ列
        counts_layer = None                # .X が生カウント
        markers = CELLTYPE_MARKERS
        signature = NEUROINFLAMMATION_SIGNATURE
    else:
        log(f"load: {args.adata}")
        adata = sc.read_h5ad(args.adata)
        batch_key = args.batch_key
        counts_layer = args.counts_layer
        markers = ({k: to_mouse(v) for k, v in CELLTYPE_MARKERS.items()}
                   if args.mouse else CELLTYPE_MARKERS)
        signature = to_mouse(NEUROINFLAMMATION_SIGNATURE) if args.mouse else NEUROINFLAMMATION_SIGNATURE
        if batch_key is None:
            log("WARN: --batch-key 未指定。単一バッチ扱いで統合効果は限定的。")
            adata.obs["_batch"] = "all"
            batch_key = "_batch"

    log(f"shape (cells x genes) = {adata.shape}, batch_key={batch_key}")

    # 生カウントを layers['counts'] に確保（scVIはカウントを要求）
    if args.use_raw and getattr(adata, "raw", None) is not None:
        log("use-raw: adata.raw から生カウントを取得（CELLxGENE想定：.X=正規化, .raw=生）")
        raw = adata.raw.to_adata()
        common = [g for g in adata.var_names if g in set(raw.var_names)]
        adata = adata[:, common].copy()
        adata.layers["counts"] = raw[:, common].X.copy()
    elif counts_layer and counts_layer in adata.layers:
        adata.layers["counts"] = adata.layers[counts_layer].copy()
    elif "counts" not in adata.layers:
        adata.layers["counts"] = adata.X.copy()

    # 遺伝子シンボルへ置換（CELLxGENEは var.index=Ensembl ID, symbol='feature_name'）
    # → マーカー/シグネチャ（シンボル）でスコアできるようにする
    sym = args.symbol_col or ("feature_name" if "feature_name" in adata.var.columns else None)
    if sym and sym in adata.var.columns:
        adata.var_names = adata.var[sym].astype(str).values
        adata.var_names_make_unique()
        log(f"var_names を '{sym}'（遺伝子シンボル）に置換")

    # ---- 2. QC -------------------------------------------------------------------
    mt_prefix = "mt-" if args.mouse else "MT-"
    adata.var["mt"] = adata.var_names.str.startswith(mt_prefix)
    sc.pp.calculate_qc_metrics(adata, qc_vars=["mt"], inplace=True, percent_top=None)
    n0 = adata.n_obs
    sc.pp.filter_cells(adata, min_genes=args.min_genes)
    adata = adata[adata.obs["pct_counts_mt"] < args.max_pct_mt].copy()
    sc.pp.filter_genes(adata, min_cells=3)
    log(f"QC: {n0} -> {adata.n_obs} cells (min_genes={args.min_genes}, mt<{args.max_pct_mt}%)")

    # ---- 3. HVG（robust）→ scVIはHVG＋生カウントで学習 --------------------------------
    # seurat_v3 は生カウントの loess でHVGを選ぶが、超スパース遺伝子や per-batch の loess で
    # 特異点（"There are other near singularities…"）になりやすい。対策：
    #   ① スパース遺伝子を追加除去、② batch_key を外して pooled で選択（per-batch loess回避）、
    #   ③ n_top を遺伝子数でクランプ、④ 失敗時は lognorm+seurat flavor にフォールバック。
    sc.pp.filter_genes(adata, min_cells=args.hvg_min_cells)
    n_top = min(args.n_hvg, max(1, adata.n_vars - 1))
    try:
        # subset=False：全遺伝子を保持しマスクだけ付与（後段のマーカーscoreで遺伝子が消えないように）
        sc.pp.highly_variable_genes(
            adata, n_top_genes=n_top, flavor="seurat_v3", layer="counts",
        )
        log(f"HVG(seurat_v3, pooled): {int(adata.var['highly_variable'].sum())}/{adata.n_vars} genes")
    except Exception as e:
        log(f"seurat_v3 HVG 失敗（{type(e).__name__}: {e}）→ lognorm+seurat にフォールバック")
        tmp = adata.copy()
        tmp.X = tmp.layers["counts"].copy()
        sc.pp.normalize_total(tmp, target_sum=1e4)
        sc.pp.log1p(tmp)
        sc.pp.highly_variable_genes(tmp, n_top_genes=n_top, flavor="seurat")
        adata.var["highly_variable"] = tmp.var["highly_variable"].values
        log(f"HVG(seurat/lognorm, fallback): {int(adata.var['highly_variable'].sum())}/{adata.n_vars} genes")

    # ---- 4. scVI（バッチ補正）：HVGサブセットで学習し latent を全遺伝子adataへ付与 --------
    adata_hvg = adata[:, adata.var["highly_variable"].values].copy()
    scvi.model.SCVI.setup_anndata(adata_hvg, layer="counts", batch_key=batch_key)
    model = scvi.model.SCVI(adata_hvg, n_latent=args.n_latent)
    log(f"scVI 学習開始 (HVG={adata_hvg.n_vars}, n_latent={args.n_latent}, max_epochs={args.max_epochs}) ...")
    model.train(max_epochs=args.max_epochs, accelerator=accelerator)
    adata.obsm["X_scVI"] = model.get_latent_representation()   # 細胞順は同一なので全遺伝子adataへ付与
    model.save(str(outdir / "scvi_model"), overwrite=True)
    log("scVI 学習完了。latent を X_scVI に格納（全遺伝子adataを保持）。")

    # ---- 5. 近傍・UMAP・Leiden（latent 上で）--------------------------------------
    sc.pp.neighbors(adata, use_rep="X_scVI")
    sc.tl.umap(adata)
    sc.tl.leiden(adata, resolution=1.0, key_added="leiden",
                 flavor="igraph", n_iterations=2, directed=False)  # 将来既定に追従・warning解消
    log(f"Leiden クラスタ数 = {adata.obs['leiden'].nunique()}")

    # ---- 6. スコア用に adata.X を log-normalized に統一（counts から・全遺伝子）----------
    # CELLxGENEは .X=正規化 / .raw=生(Ensembl) で、score_genes が既定で raw を見るとシンボルの
    # マーカーが全無視され "No valid genes" になる。counts から lognorm を作り直し、raw を外し、
    # use_raw=False で確実にシンボルのマーカー/シグネチャをスコアする。
    adata.X = adata.layers["counts"].copy()
    sc.pp.normalize_total(adata, target_sum=1e4)
    sc.pp.log1p(adata)
    if adata.raw is not None:
        adata.raw = None

    # ---- 6b. マーカーによる細胞型注釈（各クラスタをスコア最大の型に割当）----------------
    present = {ct: [g for g in gs if g in adata.var_names] for ct, gs in markers.items()}
    for ct, gs in present.items():
        if gs:
            sc.tl.score_genes(adata, gs, score_name=f"score_{ct}", use_raw=False)
    score_cols = [f"score_{ct}" for ct, gs in present.items() if gs]
    if score_cols:
        import pandas as pd
        cl_mean = adata.obs.groupby("leiden")[score_cols].mean()
        cl_label = cl_mean.idxmax(axis=1).str.replace("score_", "", regex=False)
        adata.obs["cell_type"] = adata.obs["leiden"].map(cl_label).astype("category")
        log("cell_type 注釈:\n" + adata.obs["cell_type"].value_counts().to_string())
    else:
        log("WARN: マーカーが1つも見つからず cell_type 注釈をスキップ")

    # ---- 7. 神経炎症シグネチャのスコア（本研究の"共有経路"を先取り）------------------
    sig = [g for g in signature if g in adata.var_names]
    if sig:
        sc.tl.score_genes(adata, sig, score_name="neuroinflammation_score", use_raw=False)
        log(f"neuroinflammation_score 付与（{len(sig)}/{len(signature)} 遺伝子検出）")
    else:
        log("WARN: 神経炎症シグネチャ遺伝子が見つからず score をスキップ")

    # ---- 8. 図の保存（バッチ補正の効果が一目で分かるように）------------------------
    color = [c for c in [batch_key, "leiden",
                         "cell_type" if "cell_type" in adata.obs else None,
                         "neuroinflammation_score" if sig else None] if c]
    sc.pl.umap(adata, color=color, ncols=2, save="_scvi_integrated.png", show=False)
    log(f"UMAP 保存: {sc.settings.figdir}/umap_scvi_integrated.png")

    # ---- 9. 成果物の保存 ----------------------------------------------------------
    out_h5ad = outdir / "adata_scvi.h5ad"
    adata.write_h5ad(out_h5ad)
    log(f"完了。成果物:\n"
        f"  - {out_h5ad}\n"
        f"  - {outdir}/figures/umap_scvi_integrated.png\n"
        f"  - {outdir}/scvi_model/\n"
        f"→ この UMAP（バッチ前後の混ざり）＋ cell_type が Q3 の '予備成果物' の実体。")


if __name__ == "__main__":
    main()
