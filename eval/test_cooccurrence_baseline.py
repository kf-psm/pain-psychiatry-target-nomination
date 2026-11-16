#!/usr/bin/env python
"""
test_cooccurrence_baseline.py — 共起頻度 baseline のテスト（**模擬の PubMed・作り物のデータだけ。ネットワークに出ない**）

  Q1 検索式の定数は登録どおりなら通り、1 文字変えると止まる
  Q2 凍結日（日本時間 2026-11-14）より前はクエリを実行しない
  Q3 1 万件の上限：年ごとに区切り、1 万件を超える年は月ごとに区切って、全件が漏れなく集まる
     （1900 年より前・未来の日付の論文も含む）。API には登録した検索式がそのまま入る
  Q4 区切りから集めた PMID（重複を除く）が全体の件数と合わなければ止め、失敗を記録し、PMID のファイルを書かない
  Q6 同じ論文が 2 つの区切りに入っても（電子版と印刷版で年・月をまたぐ。2026-11-14 の本番で判明・逸脱の記録 #28）、
     重複を除いた PMID が全体と一致すれば止めずに全件を集め、重なりの件数を返す
  Q5 再実行しない：出力があれば止まる。失敗の後は理由を書かないと再実行できず、何回目かが記録される
  S1 点数：ヒト以外の行・母集団外・曖昧な Gene ID を数えず、遮断リストの PMID を除く。手計算と一致
  S2 出力は母集団の全遺伝子を 1 行ずつ持ち、validate_ranking.py の契約を満たす
  S3 gene2pubmed の行数・ヒトの行数・SHA-256 を記録できる
  Z  どの処理も gold_set.csv を開かない

実行:  python eval/test_cooccurrence_baseline.py
"""
from __future__ import annotations

import builtins
import contextlib
import gzip
import io
import json
import re
import sys
import tempfile
import urllib.parse
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import denylist_filter as df  # noqa: E402
import pubmed_cooccurrence_baseline as P  # noqa: E402
import validate_ranking as V  # noqa: E402

PASS, FAIL = "✓ PASS", "✗ FAIL"
results: list[tuple[str, bool, str]] = []


def rec(name, ok, detail=""):
    results.append((name, ok, detail))
    print(f"{PASS if ok else FAIL}  {name}" + (f"  — {detail}" if detail else ""))


P.time.sleep = lambda s: None
opened: list[str] = []
_real_open = builtins.open


def spy_open(file, *a, **k):
    opened.append(str(file))
    return _real_open(file, *a, **k)


# ---------------------------------------------------------------- 模擬の PubMed
# 作り物の論文：PMID → 出版日。2005 年だけ 10,500 件（1 万件の上限を超える）
DOCS: dict[str, date] = {}
pid = 30000000
for y, n in ((1890, 3), (1999, 40), (2005, 10500), (2020, 700), (2026, 55), (2031, 2)):
    for i in range(n):
        DOCS[str(pid)] = date(y, (i % 12) + 1, (i % 27) + 1)
        pid += 1
EXTRA_UNDATED = {"n": 0}          # Q4 用：日付の範囲に入らない論文を全体の件数にだけ足す
ALT_DATES: dict[str, date] = {}   # Q6 用：2 つめの出版日（電子版）。PubMed の [PDAT] はどちらの日付でも一致する
seen_terms: list[str] = []
RNG = re.compile(r'\("(\d{4})/(\d{2})/(\d{2})"\[PDAT\] : "(\d{4})/(\d{2})/(\d{2})"\[PDAT\]\)$')


def fake_get(url: str) -> bytes:
    q = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
    term, retmax = q["term"][0], int(q["retmax"][0])
    seen_terms.append(term)
    m = RNG.search(term)
    if m:
        a = date(int(m[1]), int(m[2]), int(m[3]))
        b = date(int(m[4]), int(m[5]), int(m[6]))
        ids = sorted((p for p, d in DOCS.items() if a <= d <= b or (p in ALT_DATES and a <= ALT_DATES[p] <= b)), key=int)
        cnt = len(ids)
    else:
        ids = sorted(DOCS, key=int)
        cnt = len(ids) + EXTRA_UNDATED["n"]
    return json.dumps({"esearchresult": {"count": str(cnt), "idlist": ids[:retmax]}}).encode()


P.HTTP_GET = fake_get


def main():
    builtins.open = spy_open
    try:
        # ---- Q1 ----
        ok = True
        try:
            P.check_query()
        except P.BaselineError:
            ok = False
        orig = P.QUERY
        P.QUERY = orig.replace("depressive", "depresive")
        try:
            P.check_query(); ok_b = False
        except P.BaselineError:
            ok_b = True
        P.QUERY = orig
        rec("Q1 検索式は登録どおりなら通り、1 文字変えると止まる", ok and ok_b, f"{len(P.QUERY)} 文字")

        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "out"
            # ---- Q2 ----
            P.TODAY_JST = lambda: date(2026, 11, 13)
            try:
                P.cmd_query(out, None); ok2 = False
            except P.BaselineError:
                ok2 = True
            rec("Q2 凍結日より前はクエリを実行しない", ok2 and not out.exists())

            # ---- Q4（先に失敗させる） ----
            P.TODAY_JST = lambda: date(2026, 11, 14)
            EXTRA_UNDATED["n"] = 3
            try:
                P.cmd_query(out, None); ok4 = False
            except P.BaselineError as e:
                ok4 = "一致しない" in str(e)
            log = out / "cooccurrence_query_attempts.jsonl"
            att = [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()]
            rec("Q4 区切りから集めた PMID が全体と合わなければ止め、失敗を記録し、PMID のファイルを書かない",
                ok4 and att[-1]["status"] == "failed" and not (out / "cooccurrence_query_pmids.txt").exists(),
                f"記録 {len(att)} 件・状態 {att[-1]['status']}")
            EXTRA_UNDATED["n"] = 0

            # ---- Q5（理由なしの再実行は止まる） ----
            try:
                P.cmd_query(out, None); ok5a = False
            except P.BaselineError:
                ok5a = True

            # ---- Q3 ----
            seen_terms.clear()
            r = P.cmd_query(out, "テスト：模擬の失敗のあとの再取得")
            got = (out / "cooccurrence_query_pmids.txt").read_text(encoding="utf-8").split()
            month_split = sum(1 for t in seen_terms if '"2005/' in t and '"2005/01/01"[PDAT] : "2005/12/31"' not in t)
            rec("Q3 年・月ごとに区切って全件が漏れなく集まる（1 万件超の年は月で分割・1900 年前と未来も含む）。検索式はそのまま",
                sorted(got, key=int) == sorted(DOCS, key=int) and r["count_total"] == len(DOCS)
                and month_split == 12 and all(t.startswith(f"({P.QUERY})") or t == P.QUERY for t in seen_terms),
                f"{len(got)} 件／2005 年は月 {month_split} 区切り／区切り {r['n_slices']}")

            try:
                P.cmd_query(out, "もう一度"); ok5b = False
            except P.BaselineError:
                ok5b = True
            att = [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()]
            rec("Q5 再実行しない（出力があれば止まる）。失敗の後は理由が要り、何回目かが記録される",
                ok5a and ok5b and [a["attempt"] for a in att] == [1, 2] and att[1]["retry_reason"].startswith("テスト"),
                f"記録 {[ (a['attempt'], a['status']) for a in att]}")

            # ---- Q6（同じ論文が 2 つの区切りに入る） ----
            by_year = {}
            for p_, d_ in DOCS.items():
                by_year.setdefault(d_.year, []).append(p_)
            for p_ in by_year[2020][:40]:                 # 印刷 2020 年・電子版 2019 年 12 月 → 年の区切り 2 つに入る
                ALT_DATES[p_] = date(2019, 12, 15)
            for p_ in by_year[2005][:30]:                 # 1 万件超で月に分ける年の中で、月をまたぐ
                d_ = DOCS[p_]
                ALT_DATES[p_] = date(2005, d_.month % 12 + 1, d_.day)
            try:
                r6 = P.fetch_all_pmids(); ok6 = True
            except P.BaselineError as e:
                r6, ok6 = {"error": str(e)}, False
            ALT_DATES.clear()
            rec("Q6 同じ論文が 2 つの区切りに入っても、重複を除いて全体と一致すれば止めず全件を集め、重なりの件数を返す",
                ok6 and sorted(r6["pmids"], key=int) == sorted(DOCS, key=int) and r6["count_total"] == len(DOCS)
                and r6["slice_count_sum"] == len(DOCS) + 70 and r6["n_extra_memberships"] == 70,
                f"重なり {r6.get('n_extra_memberships')}・合計 {r6.get('slice_count_sum')}・全体 {r6.get('count_total')}" if ok6 else r6["error"])

            # ---- S1・S2・S3 ----
            deny_pmid = next(n for n, k in df.load_denylist(HERE / "denylist_gold_sources.txt").items() if k == "pmid")
            pm = sorted(DOCS, key=int)
            qfile = Path(td) / "q.txt"
            qfile.write_text("\n".join([pm[0], pm[1], pm[2], pm[3], deny_pmid]) + "\n", encoding="utf-8")
            g2p = Path(td) / "gene2pubmed.gz"
            rows = ["#tax_id\tGeneID\tPubMed_ID",
                    f"9606\t101\t{pm[0]}", f"9606\t101\t{pm[1]}", f"9606\t101\t{pm[9]}",   # SYNA：Q に 2 件（pm[9] は Q 外）
                    f"9606\t102\t{pm[1]}", f"9606\t102\t{deny_pmid}",                     # SYNB：1 件（遮断リストの PMID は除く）
                    f"10090\t103\t{pm[2]}",                                               # マウスの行 → 数えない
                    f"9606\t104\t{pm[3]}",                                                # 母集団外の遺伝子
                    f"9606\t105\t{pm[2]}",                                                # 曖昧な Gene ID（2 記号）
                    f"9606\t106\t{pm[0]}", f"9606\t106\t{pm[0]}"]                         # SYNC：重複行は 1 件
            with gzip.open(g2p, "wt", encoding="utf-8") as f:
                f.write("\n".join(rows) + "\n")
            hg = Path(td) / "hgnc.tsv"
            hg.write_text("symbol\tentrez_id\nSYNA\t101\nSYNB\t102\nSYNC\t106\nOUTSIDE\t104\nAMB1\t105\nAMB2\t105\nSYND\t\n",
                          encoding="utf-8")
            uni = Path(td) / "universe.txt"
            uni.write_text("SYNA\nSYNB\nSYNC\nSYND\nAMB1\nAMB2\n", encoding="utf-8")
            outcsv = Path(td) / "out" / "cooccurrence_baseline.csv"
            prov = P.cmd_score(g2p, qfile, hg, uni, HERE / "denylist_gold_sources.txt", outcsv)
            got = dict(ln.split(",")[:2] for ln in outcsv.read_text(encoding="utf-8").splitlines()[1:])
            want = {"AMB1": "0", "AMB2": "0", "SYNA": "2", "SYNB": "1", "SYNC": "1", "SYND": "0"}
            rec("S1 点数が手計算と一致（ヒト以外・母集団外・曖昧な Gene ID・遮断リストの PMID・重複行を正しく扱う）",
                got == want and prov["n_query_pmids_excluded_by_denylist"] == 1 and prov["n_query_pmids_used"] == 4,
                f"{got}")
            am = Path(td) / "alias.tsv"
            am.write_text("alias\tofficial_symbol\nSYNOLD\tSYNA\n", encoding="utf-8")
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = V.check(outcsv, None, am, uni)
            rec("S2 出力は母集団の全遺伝子を 1 行ずつ持ち、validate_ranking.py の契約を満たす",
                rc == 0 and list(got) == sorted(want), buf.getvalue().strip().splitlines()[-1])
            info = P.cmd_gene2pubmed_info(g2p)
            rec("S3 gene2pubmed の行数・ヒトの行数・SHA-256 を記録できる",
                info["n_rows"] == 10 and info["n_rows_human_9606"] == 9 and len(info["sha256"]) == 64,
                f"行 {info['n_rows']}・ヒト {info['n_rows_human_9606']}")
    finally:
        builtins.open = _real_open
    gold = [f for f in opened if f.replace("\\", "/").endswith("gold_set.csv")]
    rec("Z どの処理も gold_set.csv を開かない", not gold, f"開いたファイル {len(opened)} 件中 0 件" if not gold else str(gold))

    n_fail = sum(1 for _, ok, _ in results if not ok)
    print("\n" + "=" * 66)
    print(f"結果: {len(results) - n_fail}/{len(results)} PASS")
    print("=== DONE ===")
    sys.exit(1 if n_fail else 0)


if __name__ == "__main__":
    main()
