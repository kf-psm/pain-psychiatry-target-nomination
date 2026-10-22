#!/usr/bin/env python
"""
recoverable_search.py — `recoverable_outside_denylist` 判定の検索を、逐語の記録つきで再実行する
（内部ドラフト §4-6-2・OSF 下書き §0 #18。2026-10-22 作成）

┌─ 何のためか ────────────────────────────────────────────────┐
│ 副次解析（§4-6-1）は、正解標的のうち「遮断リストの 18 報以外にも、疼痛と精神の    │
│ 両方への関与を論じる査読文献があるもの」に絞って recall を出す。2026-08-11 の判定は │
│ 検索式・検索日を記録しておらず第三者が再現できないため、決めた手順で検索をやり直し、│
│ 検索式・検索日・件数・読んだ候補の一覧を残す。判定（読んで決める部分）は補遺ノートに │
│ 記録する。このスクリプトは**検索と候補の一覧づくりだけ**を行う。                    │
└──────────────────────────────────────────────────────────┘

入力：標的ごとの遺伝子の語（タブ区切り。列 symbol, gene_terms）。gene_terms は検索式の遺伝子の部分を逐語で書く。
検索式（逐語の型）：
  (<gene_terms>) AND (<PAIN>) AND (<PSYCH>) AND SRC:MED AND NOT SRC:PPR
  PAIN・PSYCH は文献層（L1）の登録した検索式の語群と同じ（題名か抄録）。
出力（--out-dir）：
  recoverable_search_log.jsonl   標的ごとに 1 行（検索式・実行時刻・件数・遮断リストで除いた件数・候補 PMID の順番）
  recoverable_candidates/<symbol>.md  候補（遮断リストの論文を除いた上位 --top 件）の題名・誌名・年・抄録（判定のために読む）

遮断リストの照合は eval/denylist_filter.py（唯一の実装）で行う。gold_set.csv は開かない。

使い方:
  python eval/recoverable_search.py --targets preregistration/recoverable_targets.tsv --out-dir out/recoverable --top 50
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from denylist_filter import DenylistFilter  # noqa: E402

SCRIPT_VERSION = "recoverable_search/1.0"
SEARCH_URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
# 文献層（L1）の登録した検索式（OSF §6-3-1「L1 のコーパスの作り方」2）の疼痛・精神の語群と同じ
PAIN = ('TITLE:"chronic pain" OR ABSTRACT:"chronic pain" OR TITLE:"neuropathic pain" OR ABSTRACT:"neuropathic pain" '
        'OR TITLE:"inflammatory pain" OR ABSTRACT:"inflammatory pain" OR TITLE:"persistent pain" OR ABSTRACT:"persistent pain" '
        'OR TITLE:"chronic widespread pain" OR ABSTRACT:"chronic widespread pain" OR TITLE:fibromyalgia OR ABSTRACT:fibromyalgia '
        'OR TITLE:"chronic low back pain" OR ABSTRACT:"chronic low back pain" OR TITLE:allodynia OR ABSTRACT:allodynia '
        'OR TITLE:hyperalgesia OR ABSTRACT:hyperalgesia OR TITLE:"pain-like behavior" OR ABSTRACT:"pain-like behavior" '
        'OR TITLE:migraine OR ABSTRACT:migraine OR TITLE:headache OR ABSTRACT:headache')
PSYCH = ('TITLE:depression OR ABSTRACT:depression OR TITLE:depressive OR ABSTRACT:depressive '
         'OR TITLE:"major depressive disorder" OR ABSTRACT:"major depressive disorder" OR TITLE:"depressive-like" '
         'OR ABSTRACT:"depressive-like" OR TITLE:anxiety OR ABSTRACT:anxiety OR TITLE:"anxiety-like" OR ABSTRACT:"anxiety-like" '
         'OR TITLE:"anxiety disorder" OR ABSTRACT:"anxiety disorder" OR TITLE:anhedonia OR ABSTRACT:anhedonia')
SLEEP = 0.3


def _http_get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "claude-science-directionB/1.0 (recoverable search)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


HTTP_GET: Callable[[str], bytes] = _http_get


def build_query(gene_terms: str) -> str:
    return f"({gene_terms}) AND ({PAIN}) AND ({PSYCH}) AND SRC:MED AND NOT SRC:PPR"


def search(query: str, page_size: int) -> tuple[int, list[dict]]:
    url = SEARCH_URL + "?" + urllib.parse.urlencode({
        "query": query, "format": "json", "resultType": "core", "pageSize": str(page_size), "cursorMark": "*"})
    d = json.loads(HTTP_GET(url).decode("utf-8"))
    return int(d["hitCount"]), (d.get("resultList") or {}).get("result") or []


def run(targets: Path, out_dir: Path, top: int, denylist: Path) -> list[dict]:
    flt = DenylistFilter(denylist, out_dir=out_dir / "_gate")
    rows = list(csv.DictReader(open(targets, encoding="utf-8", newline=""), delimiter="\t"))
    (out_dir / "recoverable_candidates").mkdir(parents=True, exist_ok=True)
    logs = []
    for r in rows:
        sym, terms = r["symbol"].strip(), r["gene_terms"].strip()
        q = build_query(terms)
        t = datetime.now(timezone.utc).isoformat(timespec="seconds")
        n, res = search(q, min(1000, top + 60))
        time.sleep(SLEEP)
        kept, dropped = [], []
        for x in res:
            ids = {"pmid": x.get("pmid"), "doi": x.get("doi"), "pmcid": x.get("pmcid")}
            if flt._match(flt._candidates(ids)):
                dropped.append(x.get("pmid") or x.get("doi"))
                continue
            kept.append(x)
        kept = kept[:top]
        log = {"symbol": sym, "gene_terms": terms, "query": q, "query_sha256": hashlib.sha256(q.encode()).hexdigest(),
               "database": "Europe PMC REST search (SRC:MED, preprints excluded)", "searched_at_utc": t,
               "hit_count": n, "n_denylist_dropped_in_window": len(dropped), "denylist_dropped": dropped,
               "candidates_pmid_in_order": [x.get("pmid") for x in kept], "script": SCRIPT_VERSION}
        logs.append(log)
        md = [f"# {sym}：候補（遮断リストの論文を除いた上位 {len(kept)} 件・関連度順）",
              f"- 検索式：`{q}`", f"- 検索日時（UTC）：{t}／ヒット {n} 件／窓の中で遮断リストにより除外 {len(dropped)} 件", ""]
        for i, x in enumerate(kept, 1):
            md.append(f"## {i}. PMID {x.get('pmid')}（{x.get('pubYear')}・{(x.get('journalInfo') or {}).get('journal', {}).get('isoabbreviation') or ''}）")
            md.append(f"**{x.get('title', '')}**  ")
            pt = ((x.get("pubTypeList") or {}).get("pubType") or [])
            md.append(f"種別：{', '.join(pt) if isinstance(pt, list) else pt}")
            md.append("")
            md.append((x.get("abstractText") or "（抄録なし）").replace("<", "&lt;"))
            md.append("")
        (out_dir / "recoverable_candidates" / f"{sym}.md").write_bytes(("\n".join(md) + "\n").encode("utf-8"))
    with open(out_dir / "recoverable_search_log.jsonl", "ab") as f:
        for lg in logs:
            f.write((json.dumps(lg, ensure_ascii=False) + "\n").encode("utf-8"))
    return logs


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--targets", type=Path, required=True)
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--top", type=int, default=50)
    ap.add_argument("--denylist", type=Path, default=HERE / "denylist_gold_sources.txt")
    a = ap.parse_args(argv)
    logs = run(a.targets, a.out_dir, a.top, a.denylist)
    for lg in logs:
        print(f"{lg['symbol']:8s} hits={lg['hit_count']:6d} dropped={lg['n_denylist_dropped_in_window']} "
              f"candidates={len(lg['candidates_pmid_in_order'])}")
    print("=== DONE ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
