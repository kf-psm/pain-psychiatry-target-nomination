#!/usr/bin/env python
"""
pilot/build_decoy_corpus.py — 予行演習用の文献コーパス（喘息 × アトピー性皮膚炎・本番と無関係）を、
本番と同じ部品（pipeline/build_L1_corpus.py の search・fetch、検問所、jats_text）で作る。

目的：文献層の「抜き出し係」をスクリプトで動かす腕（同じスクリプトの Claude／ローカル LLM）を、
本番のコーパスに触れずに試走し、費用・時間・出力の形式（layer_L1_literature.py check を通るか）を実測する。

本番との違いは 3 点だけ（ほかは本番のコードそのもの。本番のスクリプトは書き換えない）：
  1 検索式：本番の検索式の代わりに、2026-10-21 に Claude Science が試走で読んだ 10 報の PMID を指定する
  2 登録の鍵：本番の search は OSF の登録 ID が無いと動かない。ここでは「PILOT-DECOY」という
    登録ではないことが明らかな値を通す（スナップショットにそのまま記録される）
  3 出力先と封印フォルダ：本番（…/agent-out/main・…/L1_seal）とは別の場所

使い方（WS で）：
  python pilot/build_decoy_corpus.py --out-dir ~/work/claude-science/pilot_l1_decoy/corpus \
      --seal-dir /mnt/ssd_models/claude-science/L1_seal_pilot_decoy
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "pipeline"))
import build_L1_corpus as B  # noqa: E402

# 2026-10-21 に Claude Science が試走で読んだ 10 報（agent-out/pilot_decoy/pilot_claims.csv の pmid 列）
DECOY_PMIDS = ["21646394", "22354320", "28224996", "33911474", "35369618",
               "36013110", "40443683", "41074677", "42135900", "42780662"]
DECOY_TAG = "PILOT-DECOY-NOT-A-REGISTRATION"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--seal-dir", required=True)
    ap.add_argument("--denylist", default=str(REPO / "eval" / "denylist_gold_sources.txt"))
    ap.add_argument("--fulltext-source", choices=["europepmc", "ncbi"], default="europepmc",
                    help="予行演習だけの代替。Europe PMC の本文の配信が止まっているとき ncbi（NCBI の PMC の efetch。同じ JATS）を使う。"
                         "取得元の URL は fulltext_index.jsonl に残る。本番は登録どおり Europe PMC")
    ap.add_argument("--fetch-only", action="store_true", help="search は済んでいる。本文の取得の続きだけを行う")
    a = ap.parse_args(argv)
    out_dir, seal_dir = Path(a.out_dir).expanduser(), Path(a.seal_dir).expanduser()
    if out_dir.resolve() == Path("/home/fujimoto/claude-science-agent-out/main") or \
            seal_dir.resolve() == Path("/mnt/ssd_models/claude-science/L1_seal"):
        print("本番の出力先・封印フォルダは使わない"); return 2
    out_dir.mkdir(parents=True, exist_ok=True); seal_dir.mkdir(parents=True, exist_ok=True)

    # --- 本番のモジュールの定数だけを、この実行の中で差し替える（ファイルは書き換えない）
    q = "(" + " OR ".join(f"EXT_ID:{p}" for p in DECOY_PMIDS) + ") AND SRC:MED"
    B.QUERY = q
    B.QUERY_LENGTH = len(q)
    B.QUERY_SHA256 = hashlib.sha256(q.encode("utf-8")).hexdigest()
    B.check_query_constant = lambda: None
    B.OSF_RE = re.compile(re.escape(DECOY_TAG))

    if a.fulltext_source == "ncbi":
        B.FULLTEXT_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmcid}&retmode=xml"
    if not a.fetch_only:
        snap = B.cmd_search(out_dir, DECOY_TAG, Path(a.denylist), seal_dir)
        print(json.dumps({k: snap[k] for k in ("hit_count_reported", "n_admitted", "n_admitted_without_pmcid",
                                                "n_blocked_at_search", "pmid_list_sha256")}, ensure_ascii=False))
    res = B.cmd_fetch(out_dir, Path(a.denylist), seal_dir)
    print(json.dumps(res["this_run"], ensure_ascii=False), "残り", res["n_remaining"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
