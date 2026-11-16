#!/usr/bin/env python
"""
pubmed_cooccurrence_baseline.py — 共起頻度 baseline（知名度交絡の対照。内部ドラフト §5-3・OSF 下書き §6-4）

┌─ 何をするか（日常語で） ──────────────────────────────────────┐
│ 「疼痛とうつの両方を扱う論文に、名前がよく出てくる遺伝子ほど上位」という、    │
│ 正解リストを一切見ない素朴な順位付けを作る。自手法の当たりが「有名な遺伝子を  │
│ 上に並べただけ」で説明できるかを確かめる比較対照（判定には用いない・記述的）。│
└──────────────────────────────────────────────────────────┘

  score(g) = |{ PMID ∈ Q \\ D : (g の Gene ID, PMID) が gene2pubmed にある }|
    Q = PubMed クエリ（逐語・下の QUERY）の結果の PMID 集合（凍結日に 1 回だけ取得）
    D = 遮断リストの PMID（gold の根拠文献 18 報。集計から除く）
  遺伝子は**記号の文字列ではなく Gene ID** で照合する（MOR・SERT のような曖昧な記号を避ける）。
  Gene ID → 公式記号は HGNC complete set の entrez_id で対応づけ、母集団（19,299）に限る。
  同点の並べ方は主解析と同じ（recall_at_k.py の固定 salt の SHA-256 順）。このスクリプトは順位を付けない。

サブコマンド:
  gene2pubmed-info  取得した gene2pubmed の SHA-256・行数・ヒトの行数を記録する（登録前に行う。§9-2 の構造の確認）
  query             PubMed クエリを実行し、PMID 集合を out/cooccurrence_query_pmids.txt に書く。
                    **凍結日（2026-11-14、日本時間）より前は動かない。出力が既にあれば動かない（再実行しない）。**
                    技術的な失敗で再実行するときは --retry-reason を付け、何回目の取得かを記録に残す。
  score             共起頻度ランキング out/cooccurrence_baseline.csv（母集団の全遺伝子・列 symbol, score, n_pmids）を書く

PubMed の 1 万件の上限への対処:
  E-utilities の ESearch は 1 つの検索で最初の 1 万件までしか PMID を返さない。そこで同じ検索式に
  出版日の範囲（[PDAT]）を AND で付けて年ごとに分け、1 年が 1 万件以上なら月ごとに分ける。
  **区切りから集めた PMID の（重複を除いた）数が、区切らない検索式の件数（Count）と一致しなければ止める**（黙って欠けさせない）。
  各区切りは区切らない検索式に日付の条件を AND で足したものなので、その PMID はすべて区切らない検索の結果に含まれる。
  したがって重複を除いた数が一致すれば、集めた集合は区切らない検索の結果と同じになる。
  ⚠️ 2026-11-16 修正（PI 決定・逸脱の記録 #28）：PubMed の出版日（[PDAT]）は電子版の日付と印刷版の日付の**どちらでも**一致する
  ので、年（月）をまたぐ論文は 2 つの区切りに入る。旧版は「区切りは互いに重ならない」と仮定して「区切りの件数の合計 ＝ 全体の件数」
  も求めていたため、2026-11-14 の本番で 4 回とも止まった（合計 12,439・重複を除いた PMID 10,922・全体 10,922）。
  重なりの件数（合計 − 重複を除いた数）は取得の記録に残す。

⚠️ gold_set.csv は開かない（遮断リストは開く）。
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Callable

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from denylist_filter import load_denylist  # noqa: E402  正規化は唯一の実装を使う

SCRIPT_VERSION = "pubmed_cooccurrence_baseline/1.0"
QUERY = ('("chronic pain"[TIAB] OR "chronic pain"[MeSH]) AND ("depression"[TIAB] OR "depressive"[TIAB] '
         'OR "Depressive Disorder"[MeSH])')
QUERY_SHA256_PREFIX = "837c1af66d9acebd"          # 登録文から機械的に抜き出した 124 文字の SHA-256（先頭 16 桁）
FREEZE_DATE_JST = date(2026, 11, 14)
JST = timezone(timedelta(hours=9))
ESEARCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
MAX_RET = 9999                                  # ESearch が返せる上限（10,000 未満に保つ）
SLEEP = 0.4                                     # NCBI の上限（API キーなしで毎秒 3 件）を守る
HUMAN_TAX = "9606"
OUT_DEFAULT = REPO_ROOT / "out"


class BaselineError(RuntimeError):
    pass


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def now_utc() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def check_query() -> None:
    if len(QUERY) != 124 or hashlib.sha256(QUERY.encode()).hexdigest()[:16] != QUERY_SHA256_PREFIX:
        raise BaselineError("検索式の定数が登録したものと一致しません。書き換えられた検索式では実行しない")


# ---------------------------------------------------------------- 通信（テストで差し替える）

def _http_get(url: str, timeout: int = 60) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "claude-science-directionB/1.0 (cooccurrence baseline)"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


HTTP_GET: Callable[[str], bytes] = _http_get
TODAY_JST: Callable[[], date] = lambda: datetime.now(JST).date()


def esearch(term: str, retmax: int) -> tuple[int, list[str]]:
    params = {"db": "pubmed", "term": term, "retmode": "json", "retmax": str(retmax), "tool": "claude-science-directionB"}
    url = ESEARCH + "?" + urllib.parse.urlencode(params)
    last = None
    for i in range(4):
        try:
            d = json.loads(HTTP_GET(url).decode("utf-8"))["esearchresult"]
            if "ERROR" in d:
                raise BaselineError(f"ESearch のエラー: {d['ERROR']}")
            return int(d["count"]), [str(x) for x in d.get("idlist", [])]
        except (urllib.error.URLError, TimeoutError, KeyError, ValueError, ConnectionError) as e:
            last = e
            time.sleep(2 ** i)
    raise BaselineError(f"ESearch に 4 回失敗しました: {last}")


def _slice(y0: str, y1: str) -> str:
    return f'({QUERY}) AND ("{y0}"[PDAT] : "{y1}"[PDAT])'


def fetch_all_pmids(first_year: int = 1900, last_year: int | None = None) -> dict:
    """年（必要なら月）ごとに区切って全 PMID を集める。重複を除いた数が全体の件数と一致しなければ止める（#28）。"""
    check_query()
    last_year = last_year or TODAY_JST().year + 1
    total, _ = esearch(QUERY, 0)
    time.sleep(SLEEP)
    pmids: set[str] = set()
    slices = []
    ranges = [("1000/01/01", f"{first_year - 1}/12/31")] + \
             [(f"{y}/01/01", f"{y}/12/31") for y in range(first_year, last_year + 1)] + \
             [(f"{last_year + 1}/01/01", "3000/12/31")]
    for y0, y1 in ranges:
        n, ids = esearch(_slice(y0, y1), MAX_RET)
        time.sleep(SLEEP)
        if n > MAX_RET:                           # 月ごとに分ける
            y = int(y0[:4])
            sub_total = 0
            month_ids: set[str] = set()
            for m in range(1, 13):
                end = (date(y, 12, 31) if m == 12 else date(y, m + 1, 1) - timedelta(days=1))
                a, b = f"{y}/{m:02d}/01", end.strftime("%Y/%m/%d")
                mn, mids = esearch(_slice(a, b), MAX_RET)
                time.sleep(SLEEP)
                if mn > MAX_RET:
                    raise BaselineError(f"{a}〜{b} の件数 {mn} が 1 万件の上限を超えています（日ごとの分割が必要）")
                if len(mids) != mn:
                    raise BaselineError(f"{a}〜{b}：件数 {mn} に対し PMID {len(mids)} 件しか返らなかった")
                pmids.update(mids)
                month_ids.update(mids)
                sub_total += mn
                slices.append({"from": a, "to": b, "count": mn})
            if len(month_ids) != n:              # 月をまたぐ論文は 2 つの月に入りうるので、重複を除いた数で比べる（#28）
                raise BaselineError(f"{y} 年：月ごとの PMID（重複を除いて {len(month_ids)}・合計 {sub_total}）が年の件数 {n} と一致しない")
            continue
        if len(ids) != n:
            raise BaselineError(f"{y0}〜{y1}：件数 {n} に対し PMID {len(ids)} 件しか返らなかった")
        pmids.update(ids)
        if n:
            slices.append({"from": y0, "to": y1, "count": n})
    s = sum(x["count"] for x in slices)
    if len(pmids) != total:                       # 区切りの合計 s は重なりの分だけ total より大きくなりうる（#28）
        raise BaselineError(f"重複を除いた PMID {len(pmids)} が、区切らない検索の件数 {total} と一致しない（区切りの合計 {s}）")
    return {"count_total": total, "pmids": sorted(pmids, key=int), "slices": slices,
            "slice_count_sum": s, "n_extra_memberships": s - len(pmids)}


# ---------------------------------------------------------------- サブコマンド

def cmd_query(out_dir: Path, retry_reason: str | None) -> dict:
    today = TODAY_JST()
    if today < FREEZE_DATE_JST:
        raise BaselineError(f"PubMed クエリは凍結日（{FREEZE_DATE_JST}、日本時間）より前には実行しない（今日 {today}）")
    out = out_dir / "cooccurrence_query_pmids.txt"
    log = out_dir / "cooccurrence_query_attempts.jsonl"
    attempts = [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines() if x.strip()] if log.exists() else []
    if out.exists():
        raise BaselineError(f"{out} が既にあります。**クエリは再実行しない**（内部 §5-3）")
    if attempts and not retry_reason:
        raise BaselineError("以前の取得の記録があります。技術的な失敗による再実行なら --retry-reason に理由を書く")
    started = now_utc()
    rec = {"attempt": len(attempts) + 1, "started_at_utc": started, "retry_reason": retry_reason, "query": QUERY}
    try:
        res = fetch_all_pmids()
    except BaselineError as e:
        rec.update({"status": "failed", "error": str(e), "finished_at_utc": now_utc()})
        out_dir.mkdir(parents=True, exist_ok=True)
        with open(log, "ab") as f:
            f.write((json.dumps(rec, ensure_ascii=False) + "\n").encode("utf-8"))
        raise
    out_dir.mkdir(parents=True, exist_ok=True)
    out.write_bytes(("\n".join(res["pmids"]) + "\n").encode("utf-8"))
    rec.update({"status": "ok", "finished_at_utc": now_utc(), "count_total": res["count_total"],
                "n_slices": len(res["slices"]), "slices": res["slices"], "pmids_sha256": sha256(out),
                "slice_count_sum": res["slice_count_sum"], "n_extra_memberships": res["n_extra_memberships"],
                "script_sha256": sha256(Path(__file__))})
    with open(log, "ab") as f:
        f.write((json.dumps(rec, ensure_ascii=False) + "\n").encode("utf-8"))
    return {k: rec[k] for k in ("attempt", "count_total", "n_slices", "pmids_sha256", "started_at_utc")}


def _open_text(p: Path):
    return io.TextIOWrapper(gzip.open(p), encoding="utf-8") if str(p).endswith(".gz") else open(p, encoding="utf-8")


def cmd_gene2pubmed_info(path: Path) -> dict:
    n = n_h = 0
    header = None
    with _open_text(path) as f:
        header = f.readline().rstrip("\n")
        for ln in f:
            n += 1
            if ln.split("\t", 1)[0] == HUMAN_TAX:
                n_h += 1
    return {"file": str(path), "sha256": sha256(path), "bytes": path.stat().st_size, "header": header,
            "n_rows": n, "n_rows_human_9606": n_h, "recorded_at_utc": now_utc()}


def load_entrez_to_symbol(hgnc: Path, universe: set[str]) -> dict[str, str]:
    import csv
    m: dict[str, set[str]] = {}
    with open(hgnc, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            e, s = (r.get("entrez_id") or "").strip(), (r.get("symbol") or "").strip()
            if e and s in universe:
                m.setdefault(e, set()).add(s)
    return {e: next(iter(v)) for e, v in m.items() if len(v) == 1}


def cmd_score(gene2pubmed: Path, pmids_path: Path, hgnc: Path, universe_path: Path,
              denylist: Path, out: Path) -> dict:
    universe = [ln.strip() for ln in universe_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    uni = set(universe)
    q = {ln.strip() for ln in pmids_path.read_text(encoding="utf-8").splitlines() if ln.strip()}
    deny_pmids = {norm for norm, kind in load_denylist(denylist).items() if kind == "pmid"}
    excluded = q & deny_pmids
    q_eff = q - deny_pmids
    e2s = load_entrez_to_symbol(hgnc, uni)
    hits: dict[str, set[str]] = {}
    n_human_rows = n_unmapped = 0
    with _open_text(gene2pubmed) as f:
        f.readline()
        for ln in f:
            tax, gid, pmid = ln.rstrip("\n").split("\t")[:3]
            if tax != HUMAN_TAX or pmid not in q_eff:
                continue
            n_human_rows += 1
            sym = e2s.get(gid)
            if sym is None:
                n_unmapped += 1
                continue
            hits.setdefault(sym, set()).add(pmid)
    lines = ["symbol,score,n_pmids"]
    for s in sorted(universe):
        n = len(hits.get(s, ()))
        lines.append(f"{s},{n},{n}")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    prov = {
        "script": SCRIPT_VERSION, "script_sha256": sha256(Path(__file__)), "run_at_utc": now_utc(),
        "query": QUERY,
        "inputs": {"gene2pubmed": str(gene2pubmed), "gene2pubmed_sha256": sha256(gene2pubmed),
                   "query_pmids": str(pmids_path), "query_pmids_sha256": sha256(pmids_path),
                   "hgnc": str(hgnc), "hgnc_sha256": sha256(hgnc),
                   "universe_sha256": sha256(universe_path), "denylist_sha256": sha256(denylist)},
        "n_query_pmids": len(q), "n_denylist_pmids": len(deny_pmids),
        "n_query_pmids_excluded_by_denylist": len(excluded), "n_query_pmids_used": len(q_eff),
        "n_gene2pubmed_human_rows_in_query": n_human_rows, "n_rows_gene_not_in_universe_or_ambiguous": n_unmapped,
        "n_genes_nonzero": sum(1 for v in hits.values() if v),
        "output": str(out), "output_sha256": sha256(out),
    }
    out.with_name(out.stem + "_provenance.json").write_bytes(
        (json.dumps(prov, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    return prov


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("gene2pubmed-info")
    g.add_argument("gene2pubmed", type=Path)
    q = sub.add_parser("query")
    q.add_argument("--out-dir", type=Path, default=OUT_DEFAULT)
    q.add_argument("--retry-reason", default=None)
    s = sub.add_parser("score")
    s.add_argument("--gene2pubmed", type=Path, required=True)
    s.add_argument("--pmids", type=Path, default=OUT_DEFAULT / "cooccurrence_query_pmids.txt")
    s.add_argument("--hgnc", type=Path, required=True)
    s.add_argument("--universe", type=Path, default=HERE / "universe_protein_coding.txt")
    s.add_argument("--denylist", type=Path, default=HERE / "denylist_gold_sources.txt")
    s.add_argument("--out", type=Path, default=OUT_DEFAULT / "cooccurrence_baseline.csv")
    a = ap.parse_args(argv)
    try:
        if a.cmd == "gene2pubmed-info":
            res = cmd_gene2pubmed_info(a.gene2pubmed)
        elif a.cmd == "query":
            res = cmd_query(a.out_dir, a.retry_reason)
        else:
            res = cmd_score(a.gene2pubmed, a.pmids, a.hgnc, a.universe, a.denylist, a.out)
    except BaselineError as e:
        print(f"✗ 中止：{e}", file=sys.stderr)
        print("=== ABORTED ===")
        return 2
    print(json.dumps(res, ensure_ascii=False, indent=2))
    print("=== DONE ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
