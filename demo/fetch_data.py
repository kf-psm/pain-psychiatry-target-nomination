#!/usr/bin/env python
"""
公開 single-cell データ取得ヘルパー（CELLxGENE Census 経由）
===========================================================

CELLxGENE Census は多数の公開 scRNA-seq を **正規化済み AnnData(.h5ad) で直接** 取れるため、
GEO の生データ整形より圧倒的に速い。tissue/disease で絞って h5ad を書き出す。
（対象データが Census に無い場合は GEO accession から個別取得＝実装チェックリスト参照）

使い方:
  # 組織で絞る（例：後根神経節）。obs のカラム名は Census スキーマに従う。
  python fetch_data.py --tissue "dorsal root ganglion" --out data/drg.h5ad

  # 疾患で絞る（例：うつ病の脳。tissue_general=brain と併用推奨）
  python fetch_data.py --disease "major depressive disorder" \
      --tissue-general brain --out data/mdd_brain.h5ad

注意:
  - scVI は生カウントを要求。Census の raw counts を layers['counts'] 相当で取得する
    （下では X= raw を指定）。正規化は scvi_demo.py 側で扱う。
  - 返る obs には 'donor_id'/'dataset_id' 等があり、これを scvi_demo の --batch-key に使える。
"""
from __future__ import annotations
import argparse


def get_args():
    p = argparse.ArgumentParser()
    p.add_argument("--tissue", type=str, default=None, help="tissue（cell_type ontology label）")
    p.add_argument("--tissue-general", type=str, default=None, help="tissue_general（例 brain）")
    p.add_argument("--disease", type=str, default=None, help="disease（例 'major depressive disorder'）")
    p.add_argument("--organism", type=str, default="Homo sapiens",
                   help="'Homo sapiens' or 'Mus musculus'")
    p.add_argument("--census-version", type=str, default="stable")
    p.add_argument("--out", type=str, required=True)
    p.add_argument("--max-cells", type=int, default=0,
                   help=">0 で先頭N細胞にサブサンプル（予備デモの高速化）")
    return p.parse_args()


def main():
    args = get_args()
    import cellxgene_census

    filts = [f"is_primary_data == True"]
    if args.tissue:
        filts.append(f"tissue == '{args.tissue}'")
    if args.tissue_general:
        filts.append(f"tissue_general == '{args.tissue_general}'")
    if args.disease:
        filts.append(f"disease == '{args.disease}'")
    value_filter = " and ".join(filts)
    print(f"[fetch] census={args.census_version} organism={args.organism}")
    print(f"[fetch] value_filter: {value_filter}")

    with cellxgene_census.open_soma(census_version=args.census_version) as census:
        adata = cellxgene_census.get_anndata(
            census,
            organism=args.organism,
            obs_value_filter=value_filter,
            # X_name='raw' で生カウントを取得（scVI用）
            X_name="raw",
        )
    print(f"[fetch] 取得: {adata.shape} (cells x genes)")
    print(f"[fetch] obs 候補バッチ列: "
          f"{[c for c in ['donor_id','dataset_id','assay','suspension_type'] if c in adata.obs]}")

    if args.max_cells and adata.n_obs > args.max_cells:
        import numpy as np
        idx = np.random.RandomState(42).choice(adata.n_obs, args.max_cells, replace=False)
        adata = adata[idx].copy()
        print(f"[fetch] サブサンプル -> {adata.shape}")

    adata.layers["counts"] = adata.X.copy()   # scvi_demo が counts を探すため明示
    adata.write_h5ad(args.out)
    print(f"[fetch] 保存: {args.out}")
    print("[fetch] 次: python scvi_demo.py --adata "
          f"{args.out} --batch-key donor_id --out out/demo")


if __name__ == "__main__":
    main()
