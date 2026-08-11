#!/usr/bin/env python
"""
opentargets_baseline.py — recall@k の比較対象（Open Targets baseline）を構築する

申請書の定義:「per-disease association score を**幾何平均**で合成」
  合成スコア = sqrt( score_MDD × score_pain )

なぜ幾何平均か（事前登録済みの設計判断）:
  探しているのは "共有" 標的。算術平均だと「うつで0.9・疼痛で0.01」の遺伝子が
  0.46 と高く出てしまう。幾何平均なら sqrt(0.9*0.01)=0.09 で、**片側が低ければ
  全体も低い**。片方の疾患にしか効かない遺伝子を上位に出さないための選択。

疾患IDの扱い:
  MDD          = MONDO_0002009（単一）
  慢性疼痛     = EFO が複数IDに分散 → **疼痛側は複数IDの max** を取ってから
                 MDD と幾何平均。max の理由 = 「いずれかの慢性疼痛表現型と
                 強く関連すれば疼痛側の証拠あり」とみなすため（事前固定）。

⚠️ 実行前スモークテスト必須:
  Open Targets の GraphQL スキーマはバージョンで変わりうる。初回は --smoke で
  1疾患・数件だけ取得し、`score` と `approvedSymbol` が取れることを確認する。

使い方:
  python opentargets_baseline.py --smoke            # 疎通確認
  python opentargets_baseline.py --out out/opentargets_baseline.csv
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import pandas as pd
import requests

API = "https://api.platform.opentargets.org/api/v4/graphql"

MDD_ID = "MONDO_0002009"
# 慢性疼痛は EFO が分散している。M1-3 で最終確定し、ここを凍結する。
PAIN_IDS = [
    "EFO_0010100",   # multisite chronic pain
    "EFO_0010099",   # chronic widespread pain
    # 追加候補は M1-3 の名寄せ結果で確定させる（結果を見てから足さない）
]

QUERY = """
query AssocTargets($efoId: String!, $index: Int!, $size: Int!) {
  disease(efoId: $efoId) {
    id
    name
    associatedTargets(page: {index: $index, size: $size}) {
      count
      rows { target { id approvedSymbol } score }
    }
  }
}
"""


def fetch_disease(efo_id: str, page_size: int = 500, max_pages: int = 200,
                  pause: float = 0.2) -> pd.DataFrame:
    """1疾患の関連標的スコアを全件ページングで取得。"""
    rows, index = [], 0
    while index < max_pages:
        r = requests.post(
            API,
            json={"query": QUERY,
                  "variables": {"efoId": efo_id, "index": index, "size": page_size}},
            timeout=120,
        )
        r.raise_for_status()
        payload = r.json()
        if "errors" in payload:
            raise RuntimeError(f"{efo_id}: GraphQL error {payload['errors']}")
        disease = payload["data"]["disease"]
        if disease is None:
            raise RuntimeError(f"{efo_id}: 疾患IDが解決できない。ID表記を確認せよ")
        block = disease["associatedTargets"]
        batch = block["rows"]
        if not batch:
            break
        rows += [{"symbol": x["target"]["approvedSymbol"],
                  "ensembl_id": x["target"]["id"],
                  "score": float(x["score"])} for x in batch]
        if len(rows) >= block["count"]:
            break
        index += 1
        time.sleep(pause)                       # API に優しく

    df = pd.DataFrame(rows)
    if df.empty:
        raise RuntimeError(f"{efo_id}: 0件。クエリ形状かIDを確認せよ")
    # 同一シンボルが複数行に出た場合は最大値（保守的に高い方＝baselineを弱らせない）
    return (df.groupby("symbol", as_index=False)["score"].max()
              .assign(symbol=lambda d: d["symbol"].str.upper()))


def build_baseline(mdd_id: str, pain_ids: list[str]) -> pd.DataFrame:
    mdd = fetch_disease(mdd_id).rename(columns={"score": "score_mdd"})
    print(f"  MDD({mdd_id}): {len(mdd)} targets")

    pains = []
    for pid in pain_ids:
        d = fetch_disease(pid).rename(columns={"score": "score_pain"})
        print(f"  PAIN({pid}): {len(d)} targets")
        pains.append(d)
    # 疼痛側は複数EFOの max
    pain = (pd.concat(pains, ignore_index=True)
              .groupby("symbol", as_index=False)["score_pain"].max())

    # 外部結合 → 片側にしか無い標的は 0（＝共有でない）
    m = mdd.merge(pain, on="symbol", how="outer").fillna({"score_mdd": 0.0,
                                                          "score_pain": 0.0})
    m["score"] = (m["score_mdd"] * m["score_pain"]) ** 0.5      # 幾何平均
    return m.sort_values("score", ascending=False).reset_index(drop=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=Path("out/opentargets_baseline.csv"))
    ap.add_argument("--smoke", action="store_true", help="疎通確認のみ（少数件）")
    a = ap.parse_args()

    if a.smoke:
        r = requests.post(API, json={"query": QUERY,
                                     "variables": {"efoId": MDD_ID,
                                                   "index": 0, "size": 5}}, timeout=60)
        r.raise_for_status()
        print(json.dumps(r.json(), indent=2)[:1500])
        return

    print("Fetching Open Targets association scores ...")
    df = build_baseline(MDD_ID, PAIN_IDS)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(a.out, index=False)
    nz = (df["score"] > 0).sum()
    print(f"\n-> {a.out}  (total {len(df)}, 両疾患スコア>0 が {nz})")
    print(df.head(15).to_string(index=False))


if __name__ == "__main__":
    main()
