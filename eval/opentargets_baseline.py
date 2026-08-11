#!/usr/bin/env python
"""
opentargets_baseline.py — recall@k の比較対象（Open Targets baseline）を構築・凍結する

申請書の定義:「per-disease association score を**幾何平均**で合成」
  合成スコア = sqrt( score_MDD × score_pain )

なぜ幾何平均か（事前登録済みの設計判断）:
  探しているのは "共有" 標的。算術平均だと「うつで0.9・疼痛で0.01」の遺伝子が
  0.46 と高く出てしまう。幾何平均なら sqrt(0.9*0.01)=0.09 で、**片方が低ければ
  全体も低い**。片方の疾患にしか効かない遺伝子を上位に出さないための選択。

┌─ リリース固定に関する実装上の制約（重要）─────────────────────┐
│ Open Targets Platform の GraphQL API は **最新リリースのみ**を提供し、       │
│ dataVersion を指定して過去リリースを取得することはできない。                │
│ したがって「登録時のリリースで比較する」ことを保証する唯一の方法は、        │
│ **v2 登録日に baseline CSV を生成してハッシュ凍結すること**である。         │
│ 本スクリプトは実行時のリリース情報を必ず *_meta.json に記録する。           │
│ 主解析時は、この凍結 CSV を再取得せずそのまま使う。                         │
└──────────────────────────────────────────────────────────┘

疾患IDの扱い（事前登録・§5-2）:
  MDD      = MONDO_0002009（単一）
  慢性疼痛 = **決定規則**: `HP_0012532`（Chronic pain）とその全 descendants のうち、
             固定リリースで associatedTargets.count >= 10 を満たすものを全件採用。
             結果を見てIDを足さないよう、閾値・親ノードを数値/IDで固定する。
             疼痛側は複数IDの **max** を取ってから MDD と幾何平均。

使い方:
  python opentargets_baseline.py --smoke              # 疎通確認・リリース表示
  python opentargets_baseline.py --resolve-pain-ids   # 決定規則を適用してID集合を表示
  python opentargets_baseline.py --out out/opentargets_baseline.csv   # 本番（凍結用）
"""
from __future__ import annotations

import argparse
import json
import time
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests

API = "https://api.platform.opentargets.org/api/v4/graphql"

MDD_ID = "MONDO_0002009"

# 疼痛側の決定規則（事前登録・§5-2）
PAIN_ROOT = "HP_0012532"       # Chronic pain
PAIN_MIN_COUNT = 10            # associatedTargets.count の下限（事前固定）

Q_META = "{ meta { name apiVersion { x y z } dataVersion { year month iteration } } }"

Q_DESC = """query($id:String!){ disease(efoId:$id){ id name descendants } }"""

Q_COUNT = """query($id:String!){
  disease(efoId:$id){ id name associatedTargets(page:{index:0,size:1}){ count } }
}"""

Q_ASSOC = """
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


def gql(query: str, variables: dict | None = None, timeout: int = 180) -> dict:
    r = requests.post(API, json={"query": query, "variables": variables or {}},
                      timeout=timeout)
    r.raise_for_status()
    payload = r.json()
    if "errors" in payload:
        raise RuntimeError(f"GraphQL error: {payload['errors']}")
    return payload["data"]


def get_release() -> dict:
    """実行時のリリース情報。凍結の証跡として必ず記録する。"""
    m = gql(Q_META)["meta"]
    av, dv = m["apiVersion"], m["dataVersion"]
    return {
        "api_name": m.get("name"),
        "api_version": f"{av['x']}.{av['y']}.{av['z']}",
        "data_version": f"{dv['year']}.{dv['month']}"
                        + (f".{dv['iteration']}" if dv.get("iteration") else ""),
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }


def resolve_pain_ids() -> tuple[list[str], list[dict]]:
    """決定規則を適用して疼痛側ID集合を機械的に決める（判断の余地を残さない）。"""
    d = gql(Q_DESC, {"id": PAIN_ROOT})["disease"]
    candidates = [PAIN_ROOT] + list(d.get("descendants") or [])
    audit, adopted = [], []
    for cid in candidates:
        dd = gql(Q_COUNT, {"id": cid})["disease"]
        if dd is None:
            audit.append({"id": cid, "name": None, "count": None, "adopted": False})
            continue
        c = dd["associatedTargets"]["count"]
        ok = c >= PAIN_MIN_COUNT
        audit.append({"id": cid, "name": dd["name"], "count": c, "adopted": ok})
        if ok:
            adopted.append(cid)
    audit.sort(key=lambda r: -(r["count"] or -1))
    return adopted, audit


def fetch_disease(efo_id: str, page_size: int = 500, max_pages: int = 500,
                  pause: float = 0.15) -> pd.DataFrame:
    """1疾患の関連標的スコアを全件ページングで取得。"""
    rows, index = [], 0
    while index < max_pages:
        data = gql(Q_ASSOC, {"efoId": efo_id, "index": index, "size": page_size})
        disease = data["disease"]
        if disease is None:
            raise RuntimeError(f"{efo_id}: 疾患IDが解決できない")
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
        time.sleep(pause)
    df = pd.DataFrame(rows)
    if df.empty:
        raise RuntimeError(f"{efo_id}: 0件")
    df["symbol"] = df["symbol"].str.upper()
    # 同一シンボルが複数行に出た場合は最大値（baselineを弱らせない保守的な扱い）
    return df.groupby("symbol", as_index=False).agg(score=("score", "max"),
                                                    ensembl_id=("ensembl_id", "first"))


def build_baseline(pain_ids: list[str]) -> tuple[pd.DataFrame, dict]:
    mdd = fetch_disease(MDD_ID).rename(columns={"score": "score_mdd"})
    print(f"  MDD({MDD_ID}): {len(mdd)} targets")
    per_disease = {MDD_ID: len(mdd)}

    pains = []
    for pid in pain_ids:
        d = fetch_disease(pid).rename(columns={"score": "score_pain"})
        per_disease[pid] = len(d)
        print(f"  PAIN({pid}): {len(d)} targets")
        pains.append(d[["symbol", "score_pain"]])

    pain = (pd.concat(pains, ignore_index=True)
              .groupby("symbol", as_index=False)["score_pain"].max())   # 疼痛側は max

    m = (mdd.merge(pain, on="symbol", how="outer")
            .fillna({"score_mdd": 0.0, "score_pain": 0.0}))
    m["score"] = (m["score_mdd"] * m["score_pain"]) ** 0.5              # 幾何平均
    m = m.sort_values(["score", "symbol"], ascending=[False, True]).reset_index(drop=True)
    stats = {
        "n_total": int(len(m)),
        "n_nonzero": int((m["score"] > 0).sum()),
        "n_pain_side": int(len(pain)),
        "n_mdd_side": int(len(mdd)),
        "per_disease_target_counts": per_disease,
    }
    return m, stats


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=Path("out/opentargets_baseline.csv"))
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--resolve-pain-ids", action="store_true")
    a = ap.parse_args()

    rel = get_release()
    print(f"Open Targets release: dataVersion={rel['data_version']} "
          f"apiVersion={rel['api_version']}  ({rel['retrieved_at_utc']})")

    if a.smoke:
        d = gql(Q_ASSOC, {"efoId": MDD_ID, "index": 0, "size": 3})
        print(json.dumps(d, indent=2)[:1200])
        return

    pain_ids, audit = resolve_pain_ids()
    print(f"\n疼痛側ID決定規則: {PAIN_ROOT} + descendants, count >= {PAIN_MIN_COUNT}")
    for r in audit:
        print(f"  {r['id']:14} {str(r['name'])[:42]:42} count={r['count']:>5} "
              f"{'採用' if r['adopted'] else '除外'}")
    print(f"  → 採用 {len(pain_ids)} 件: {pain_ids}")

    if a.resolve_pain_ids:
        return

    print("\nFetching association scores ...")
    df, stats = build_baseline(pain_ids)

    a.out.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(a.out, index=False)

    meta_path = a.out.with_name(a.out.stem + "_meta.json")
    meta = {
        "release": rel,
        "mdd_id": MDD_ID,
        "pain_rule": {"root": PAIN_ROOT, "min_count": PAIN_MIN_COUNT},
        "pain_ids_adopted": pain_ids,
        "pain_id_audit": audit,
        "stats": stats,
        "csv_file": a.out.name,
    }
    meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False))

    print(f"\n-> {a.out}   ({stats['n_total']} rows, 合成スコア非ゼロ {stats['n_nonzero']})")
    print(f"-> {meta_path}")
    print(df.head(15).to_string(index=False))


if __name__ == "__main__":
    main()
