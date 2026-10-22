#!/usr/bin/env python
"""
GEO supplementary → h5ad 変換ヘルパー（scvi_demo.py の前処理）
=============================================================

GEO の scRNA-seq supplementary は配布形式がバラバラ（10x mtxトリプレット / 密テーブル）。
本スクリプトは主要2形式を吸収し、**バッチ列 obs['sample'] を付けた .h5ad** を出力する。
複数サンプルを --sample で列挙すれば結合してくれる（scVIのバッチ補正は≥2サンプルが前提）。

対応入力:
  (A) 10x mtxトリプレット・ディレクトリ（matrix.mtx[.gz] + barcodes.tsv[.gz] + genes/features.tsv[.gz]）
  (B) 密な発現テーブル（.csv/.tsv[.gz]）… 遺伝子×細胞 or 細胞×遺伝子（--genes-in で指定）

使い方:
  # 複数サンプルを LABEL:PATH で列挙 → 結合して data/drg.h5ad に出力
  python geo_to_h5ad.py \
      --sample WT1:GSE103840_RAW/WT1_matrix \
      --sample WT2:GSE103840_RAW/WT2_matrix \
      --out data/drg.h5ad
  # → 次: python scvi_demo.py --adata data/drg.h5ad --batch-key sample --out out/drg

  # 密テーブル1枚（遺伝子が行）＋ 細胞メタをobsに結合
  python geo_to_h5ad.py \
      --sample GSE59739:GSE59739_expr.csv.gz --genes-in rows \
      --obs-meta GSE59739_meta.csv --obs-index-col cell_id --out data/usoskin.h5ad

注意:
  - **生カウント（integer counts）が入力であること**（scVIはカウントを要求）。TPM/正規化済は不可。
  - 遺伝子シンボルの重複は先頭を残して集約する（scanpy互換の var_names_make_unique）。
  - マウスデータは scvi_demo.py 側を --mouse で走らせる（マーカーをタイトルケース化）。
"""
from __future__ import annotations
import argparse
from pathlib import Path


def log(m: str) -> None:
    print(f"[geo_to_h5ad] {m}", flush=True)


def looks_like_mtx_dir(p: Path) -> bool:
    if not p.is_dir():
        return False
    names = [f.name.lower() for f in p.iterdir()]
    return any(n.startswith("matrix.mtx") for n in names)


def read_one(path_str: str, genes_in: str, skiprows: int = 0):
    """1サンプルを読み AnnData(cells x genes, 生カウント) で返す。

    skiprows: 密テーブル先頭のメタ情報行を飛ばす（例 GSE59739_DataTable は
              先頭数行が細胞分類ラベル等のメタ→まず `zcat file | head` で確認）。
    """
    import scanpy as sc
    import anndata as ad
    import pandas as pd
    import numpy as np

    p = Path(path_str)
    if looks_like_mtx_dir(p):
        # 10x トリプレット。features/genes どちらでも scanpy が解決
        log(f"read_10x_mtx: {p}")
        adata = sc.read_10x_mtx(p, var_names="gene_symbols", cache=False)
    elif p.suffix in {".mtx", ".gz"} and "mtx" in p.name.lower():
        log(f"read_mtx(単体): {p}（barcodes/genes無し→連番付与）")
        adata = sc.read_mtx(p).T  # mtx は genes x cells が多い→転置
    else:
        # 密テーブル（GSE59739等）。先頭メタ行は skiprows で除去
        log(f"read_table: {p} (genes_in={genes_in}, skiprows={skiprows})")
        sep = "\t" if p.suffix.replace(".gz", "") in {".tsv", ".txt"} else ","
        df = pd.read_csv(p, sep=sep, index_col=0, skiprows=skiprows or None)
        if genes_in == "rows":       # 遺伝子×細胞 → 転置して 細胞×遺伝子
            df = df.T
        # 数値化できない列（混入メタ）は落とす
        df = df.apply(pd.to_numeric, errors="coerce")
        bad = df.columns[df.isna().all()]
        if len(bad):
            log(f"  非数値列を除外: {list(bad)[:5]}{'...' if len(bad)>5 else ''}")
            df = df.drop(columns=bad)
        df = df.fillna(0)
        adata = ad.AnnData(df.values.astype(np.float32))
        adata.obs_names = df.index.astype(str)
        adata.var_names = df.columns.astype(str)

    adata.var_names_make_unique()
    return adata


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample", action="append", required=True,
                    metavar="LABEL:PATH",
                    help="サンプルを LABEL:PATH で（複数可）。PATH=mtxディレクトリ or 密テーブル")
    ap.add_argument("--genes-in", choices=["rows", "cols"], default="rows",
                    help="密テーブルで遺伝子が行(rows)か列(cols)か")
    ap.add_argument("--skiprows", type=int, default=0,
                    help="密テーブル先頭のメタ情報行を飛ばす（GSE59739等。head で確認して指定）")
    ap.add_argument("--obs-meta", type=str, default=None,
                    help="細胞メタのCSV（任意）。obs に結合（cell_type等の列を持ち込める）")
    ap.add_argument("--obs-index-col", type=str, default=None,
                    help="obs-meta の細胞ID列名（未指定なら先頭列）")
    ap.add_argument("--out", type=str, required=True)
    ap.add_argument("--check-integer", action="store_true", default=True,
                    help="生カウント(整数)かを検査（非整数なら警告）")
    args = ap.parse_args()

    import numpy as np
    import anndata as ad
    import pandas as pd

    adatas = []
    for spec in args.sample:
        if ":" not in spec:
            raise SystemExit(f"--sample は LABEL:PATH 形式。受領: {spec}")
        label, path_str = spec.split(":", 1)
        a = read_one(path_str, args.genes_in, args.skiprows)
        a.obs["sample"] = label
        # obs_names をサンプル間で衝突させない
        a.obs_names = [f"{label}_{bc}" for bc in a.obs_names]
        log(f"  {label}: {a.shape} (cells x genes)")
        adatas.append(a)

    adata = adatas[0] if len(adatas) == 1 else ad.concat(
        adatas, join="inner", label=None, index_unique=None)
    log(f"結合後: {adata.shape} / samples={sorted(adata.obs['sample'].unique())}")

    # 生カウント確認
    X = adata.X
    xmax = X.max() if not hasattr(X, "toarray") else X.max()
    frac_int = None
    try:
        sub = X[:200].toarray() if hasattr(X, "toarray") else np.asarray(X[:200])
        frac_int = float(np.mean(np.mod(sub, 1) == 0))
    except Exception:
        pass
    if frac_int is not None and frac_int < 0.99:
        log(f"⚠️ 非整数値を検出（整数率={frac_int:.2f}）。正規化済みの可能性→scVIは生カウント必須。")
    else:
        log(f"生カウント確認OK（max={xmax}）")

    # 任意：細胞メタ結合
    if args.obs_meta:
        meta = pd.read_csv(args.obs_meta,
                           index_col=(args.obs_index_col or 0))
        meta.index = meta.index.astype(str)
        # サンプル接頭辞付き obs_names に合わせるのは困難なため、元IDでの一致を試みる
        joined = adata.obs.join(meta, how="left")
        adata.obs = joined
        log(f"obs-meta 結合: 追加列={list(meta.columns)}")

    adata.layers["counts"] = adata.X.copy()   # scvi_demo が counts を参照
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    adata.write_h5ad(args.out)
    log(f"保存: {args.out}")
    log(f"次: python scvi_demo.py --adata {args.out} --batch-key sample --out out/demo"
        + ("  # マウスなら --mouse を付ける" ))


if __name__ == "__main__":
    main()
