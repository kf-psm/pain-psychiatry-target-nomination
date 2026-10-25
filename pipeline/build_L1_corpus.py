#!/usr/bin/env python
"""
build_L1_corpus.py — 文献層（L1）のコーパスを作る（事前登録 OSF §6-3-1「L1 のコーパスの作り方」）

┌─ なぜエージェントに検索させず、このスクリプトで作るのか ──────────────┐
│ 登録した手順は「逐語の検索式 1 本 → 適格な論文を全件 → 決めた順番で読む」  │
│ である。エージェントに検索・取得をさせると、**どの論文を取りに行くか**に   │
│ 判断の余地が残り、登録した検索式どおりのコーパスだったことを示せない。     │
│ そこで検索と全文の取得は**決まった手順のスクリプト**が行い、エージェントは │
│ 並べた順に**読んで判定するだけ**にする（取得の自由をエージェントに渡さない）。│
└──────────────────────────────────────────────────────┘

サブコマンド:
  count   検索式のヒット件数だけを表示する（何も書き込まない）。
          **登録前に許される唯一の操作**（§9-5 申告 3：件数のみ）。
  search  本番の検索。全件を取得 → 検問所（retrieval_gate）を通す → 読む順番を決める
          → スナップショットを書く。**`--osf-registration` が無いと動かない**（登録前の誤実行を防ぐ鍵）。
          スナップショットが既にあれば**中止する**（登録手順 7：以後追加しない）。
  fetch   読む順番どおりに Europe PMC の全文 XML を取得し、本文テキストを作る。検問所を通す。
          途中で止まっても、もう一度実行すれば続きから取得する。

本文が一時的に取れないとき（2026-10-25 PI 確定。予行演習で Europe PMC の本文の配信が全体的に止まったため）:
  一時的な失敗＝HTTP 429・5xx・通信の失敗が RETRIES 回続いたもの（404 などは従来どおり、その場で「取得できない」）。
  ① まず**配信全体の障害か、その論文だけの問題か**を確かめる：取得済みの論文（読む順番で最初の 1 報）の本文を
     もう一度取りに行く（保存はしない）。これも取れなければ配信の障害とみなし、**その論文の失敗には数えずに止める**
     （日を変えて再実行する）。取得済みの論文がまだ無いときも、見分けられないので止める。
  ② 確認用の論文が取れた（＝配信は動いている）なら、その論文の失敗として fulltext_attempts.jsonl に日付（日本時間）
     つきで記録し、次の論文へ進む。その論文は次の実行で取り直す。
  ③ **日を変えて 3 回**（同じ日に何度失敗しても 1 日と数える）失敗したら、「本文にアクセスできない」（基準 4③）として
     fulltext_index.jsonl に確定し、失敗した日付を残す。該当した論文はすべて報告する。

出力（--out-dir の中。本番は /home/fujimoto/claude-science-agent-out/main）:
  corpus_records.jsonl     検問所を通過した検索結果（検問所が書く。1 論文 1 行）
  denylist_blocks.jsonl    遮断の記録（検問所が書く）
  retrieved_manifest.jsonl 全文取得の記録（検問所が書く）
  L1_reading_order.csv     読む順番（order, pmid, pmcid, doi, order_key, fulltext_available, retracted）
  L1_corpus_snapshot.json  検索の実行日時・件数・PMID 一覧の SHA-256・各ファイルの SHA-256
  fulltext/<PMID>.xml      全文 XML（取得したまま）
  fulltext/<PMID>.txt      本文テキスト（XML から作る。斜体の遺伝子記号も残る）
  fulltext_index.jsonl     全文取得の結果（1 論文 1 行。XML・テキストの SHA-256 付き）
  fulltext_attempts.jsonl  一時的な失敗の記録（1 回 1 行。日付・エラー・配信の確認の結果）。確定した結果は書かない

封印（--seal-dir。2026-10-21、自動のセキュリティ点検の指摘で追加）:
  出力フォルダはエージェントが書き込める。そこに置いたスナップショットと全文の索引だけを照合の基準に
  すると、エージェントが本文と指紋を両方そろえて書き換えれば照合をすり抜けられる。そこで
  **スナップショットと全文の索引（と一時的な失敗の記録）の写しを、エージェントが書き込めない封印フォルダにも書く**
  （ホームの外。Claude Science のフォルダ選択はホームの下しか許可できない＝構造上エージェントに渡せない。
  本番は /mnt/ssd_models/claude-science/L1_seal）。点数を付けるとき（layer_L1_literature.py score）は
  封印側を基準にし、出力フォルダ側の写しが 1 バイトでも違えば止める。

読む順番（登録手順 5）:
  PMID ごとに SHA-256("claude-science-directionB-L1order-20261021|<PMID>") を計算し、その昇順。

PMID 一覧の SHA-256（登録手順 7）:
  検問所を通過した PMID を**読む順番に**並べ、LF 区切り・末尾 LF の UTF-8 にしたものの SHA-256
  （`pmid_list_sha256`）。検問所を通す前の受信分の一覧も、数値の昇順で同様に記録する
  （`pmid_list_received_sha256`。遮断リストの PMID そのものは書かない）。

使い方（WS 上・登録後）:
  python pipeline/build_L1_corpus.py count
  python pipeline/build_L1_corpus.py search --out-dir /home/fujimoto/claude-science-agent-out/main \\
      --seal-dir /mnt/ssd_models/claude-science/L1_seal --osf-registration <OSF の登録 DOI または URL>
  python pipeline/build_L1_corpus.py fetch  --out-dir /home/fujimoto/claude-science-agent-out/main \\
      --seal-dir /mnt/ssd_models/claude-science/L1_seal
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Callable

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from retrieval_gate import (DEFAULT_DENYLIST, GATE_VERSION, GateError,  # noqa: E402
                            RetrievalGate, assert_gated, load_corpus)
from jats_text import RENDERER_VERSION, jats_to_text  # noqa: E402  本文の作り方は 1 か所だけ

SCRIPT_VERSION = "build_L1_corpus/1.1"

# ---------------------------------------------------------------- 登録した定数
# 検索式（逐語・1,583 文字。OSF §6-3-1 から機械的に抜き出したもの。手で書き換えない）
QUERY = (
    '(TITLE:"chronic pain" OR ABSTRACT:"chronic pain" OR TITLE:"neuropathic pain" OR '
    'ABSTRACT:"neuropathic pain" OR TITLE:"inflammatory pain" OR ABSTRACT:"inflammatory pain" '
    'OR TITLE:"persistent pain" OR ABSTRACT:"persistent pain" OR TITLE:"chronic widespread '
    'pain" OR ABSTRACT:"chronic widespread pain" OR TITLE:fibromyalgia OR ABSTRACT:fibromyalgia'
    ' OR TITLE:"chronic low back pain" OR ABSTRACT:"chronic low back pain" OR TITLE:allodynia '
    'OR ABSTRACT:allodynia OR TITLE:hyperalgesia OR ABSTRACT:hyperalgesia OR TITLE:"pain-like '
    'behavior" OR ABSTRACT:"pain-like behavior" OR TITLE:migraine OR ABSTRACT:migraine OR '
    'TITLE:headache OR ABSTRACT:headache) AND (TITLE:depression OR ABSTRACT:depression OR '
    'TITLE:depressive OR ABSTRACT:depressive OR TITLE:"major depressive disorder" OR '
    'ABSTRACT:"major depressive disorder" OR TITLE:"depressive-like" OR '
    'ABSTRACT:"depressive-like" OR TITLE:anxiety OR ABSTRACT:anxiety OR TITLE:"anxiety-like" OR'
    ' ABSTRACT:"anxiety-like" OR TITLE:"anxiety disorder" OR ABSTRACT:"anxiety disorder" OR '
    'TITLE:anhedonia OR ABSTRACT:anhedonia) AND (TITLE:gene OR ABSTRACT:gene OR TITLE:genes OR '
    'ABSTRACT:genes OR TITLE:genetic OR ABSTRACT:genetic OR TITLE:protein OR ABSTRACT:protein '
    'OR TITLE:receptor OR ABSTRACT:receptor OR TITLE:expression OR ABSTRACT:expression OR '
    'TITLE:knockout OR ABSTRACT:knockout OR TITLE:knockdown OR ABSTRACT:knockdown OR '
    'TITLE:polymorphism OR ABSTRACT:polymorphism OR TITLE:variant OR ABSTRACT:variant OR '
    'TITLE:mRNA OR ABSTRACT:mRNA OR TITLE:signaling OR ABSTRACT:signaling) AND OPEN_ACCESS:y '
    'AND SRC:MED AND LANG:eng AND NOT PUB_TYPE:"review"'
)
QUERY_LENGTH = 1583
QUERY_SHA256 = "4298f04773e43442092fcd5e6a9f9359de808d5b7a7a04f55ff2ad57e355a7fb"
ORDER_SALT = "claude-science-directionB-L1order-20261021"

SEARCH_URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
FULLTEXT_URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML"
PAGE_SIZE = 1000          # Europe PMC の上限
CALLER = "build_L1_corpus"
SLEEP_BETWEEN = 0.2       # 取得の間隔（秒）。配布元に負荷をかけない
RETRIES = 3
FAIL_DAYS_TO_GIVE_UP = 3  # 特定の 1 報の本文が、日を変えて 3 回取れなければ「本文にアクセスできない」（2026-10-25 PI）
JST = timezone(timedelta(hours=9))

OSF_RE = re.compile(r"(osf\.io/[a-z0-9]{5,}|10\.17605/osf\.io/[a-z0-9]{5,})", re.I)


class CorpusError(RuntimeError):
    """手順どおりに作れない状態（中止して報告する）。"""


REQUIRE_SEAL_OUTSIDE_HOME = True     # テストだけが False にする（一時フォルダがホームの下にあるため）
ATTEMPTS_FILE = "fulltext_attempts.jsonl"
SEALED_FILES = ("L1_corpus_snapshot.json", "fulltext_index.jsonl", ATTEMPTS_FILE)


def check_seal_dir(seal_dir: Path, out_dir: Path) -> Path:
    """封印フォルダが出力フォルダの外、かつホームの外にあることを確かめる。"""
    s, o = seal_dir.resolve(), out_dir.resolve()
    if s == o or o in s.parents or s in o.parents:
        raise CorpusError(f"封印フォルダ {s} は出力フォルダ {o} と別の場所にする（入れ子も不可）")
    if REQUIRE_SEAL_OUTSIDE_HOME and Path.home().resolve() in s.parents:
        raise CorpusError(f"封印フォルダ {s} はホームの外に置く（Claude Science が許可できない場所。"
                          "本番は /mnt/ssd_models/claude-science/L1_seal）")
    s.mkdir(parents=True, exist_ok=True)
    return s


def verify_sealed_copies(out_dir: Path, seal_dir: Path) -> None:
    """出力フォルダ側の写しが封印側と 1 バイトも違わないことを確かめる（無いものは両方に無いこと）。"""
    for name in SEALED_FILES:
        a, b = out_dir / name, seal_dir / name
        if a.exists() != b.exists() or (a.exists() and a.read_bytes() != b.read_bytes()):
            raise CorpusError(f"{name} が封印した写しと一致しません（出力フォルダ側が書き換えられた疑い）。"
                              "**原因を特定するまで進めない。**")


# ---------------------------------------------------------------- 通信（テストで差し替える）

def _http_get(url: str, timeout: int = 60) -> tuple[int, bytes]:
    req = urllib.request.Request(url, headers={
        "User-Agent": "claude-science-directionB/1.0 (research; build_L1_corpus.py)"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read() if hasattr(e, "read") else b""


HTTP_GET: Callable[[str], tuple[int, bytes]] = _http_get


def _get_with_retry(url: str) -> tuple[int, bytes]:
    last: Exception | None = None
    for i in range(RETRIES):
        try:
            status, body = HTTP_GET(url)
            if status in (429, 500, 502, 503, 504):
                raise CorpusError(f"HTTP {status}")
            return status, body
        except (urllib.error.URLError, TimeoutError, CorpusError, ConnectionError) as e:
            last = e
            time.sleep(2 ** i)
    raise CorpusError(f"{RETRIES} 回試しても取得できませんでした: {url}\n  最後のエラー: {last}")


# ---------------------------------------------------------------- 小道具

def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _today_jst() -> str:
    return datetime.now(JST).date().isoformat()


TODAY: Callable[[], str] = _today_jst     # 一時的な失敗を数える「日」（日本時間の日付）。テストで差し替える


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_file(p: Path) -> str:
    return sha256_bytes(Path(p).read_bytes())


def order_key(pmid: str) -> str:
    """登録手順 5 の並べ方のキー。"""
    return sha256_bytes(f"{ORDER_SALT}|{pmid}".encode("utf-8"))


def pmid_list_sha256(pmids: list[str]) -> str:
    return sha256_bytes(("\n".join(pmids) + "\n").encode("utf-8"))


def check_query_constant() -> None:
    """検索式の定数が登録したものから 1 文字も変わっていないことを確かめる。"""
    if len(QUERY) != QUERY_LENGTH or sha256_bytes(QUERY.encode("utf-8")) != QUERY_SHA256:
        raise CorpusError("検索式の定数が登録したものと一致しません（文字数または SHA-256）。"
                          "**書き換えられた検索式では実行しない。**")


def search_url(cursor: str, page_size: int = PAGE_SIZE) -> str:
    return SEARCH_URL + "?" + urllib.parse.urlencode({
        "query": QUERY, "format": "json", "resultType": "core",
        "pageSize": str(page_size), "cursorMark": cursor})


def _is_retracted(r: dict) -> bool:
    """Europe PMC の出版種別 "Retracted Publication"、または訂正情報の "Retraction in"。"""
    types = (r.get("pubTypeList") or {}).get("pubType") or []
    if isinstance(types, str):
        types = [types]
    if any(str(t).strip().lower() == "retracted publication" for t in types):
        return True
    cc = (r.get("commentCorrectionList") or {}).get("commentCorrection") or []
    if isinstance(cc, dict):
        cc = [cc]
    return any(str(c.get("type", "")).strip().lower() == "retraction in" for c in cc)


def slim_record(r: dict) -> dict:
    """検索結果 1 件から、選別と照合に使う項目だけを取り出す。"""
    types = (r.get("pubTypeList") or {}).get("pubType") or []
    if isinstance(types, str):
        types = [types]
    ft_ids = (r.get("fullTextIdList") or {}).get("fullTextId") or []
    if isinstance(ft_ids, str):
        ft_ids = [ft_ids]
    return {
        "pmid": str(r.get("pmid") or "").strip(),
        "pmcid": str(r.get("pmcid") or "").strip(),
        "doi": str(r.get("doi") or "").strip(),
        "title": r.get("title") or "",
        "abstract": r.get("abstractText") or "",
        "journal": ((r.get("journalInfo") or {}).get("journal") or {}).get("title") or "",
        "pub_year": str(r.get("pubYear") or ""),
        "first_publication_date": r.get("firstPublicationDate") or "",
        "pub_types": [str(t) for t in types],
        "is_open_access": r.get("isOpenAccess") or "",
        "in_epmc": r.get("inEPMC") or "",
        "full_text_ids": [str(x) for x in ft_ids],
        "retracted": _is_retracted(r),
        "source": "europepmc",
    }


# ---------------------------------------------------------------- count

def cmd_count() -> dict:
    check_query_constant()
    status, body = _get_with_retry(search_url("*", page_size=1))
    if status != 200:
        raise CorpusError(f"検索 API が HTTP {status} を返しました")
    hit = int(json.loads(body.decode("utf-8"))["hitCount"])
    return {"executed_at_utc": now(), "hit_count": hit, "query_sha256": QUERY_SHA256,
            "note": "count only; nothing was written"}


# ---------------------------------------------------------------- search

def fetch_all_pages() -> tuple[int, list[dict], int]:
    """全ページを取得する。戻り値 = (hitCount, 結果の一覧, ページ数)。途中で失敗したら例外。"""
    cursor, results, hit, pages = "*", [], None, 0
    while True:
        status, body = _get_with_retry(search_url(cursor))
        if status != 200:
            raise CorpusError(f"検索 API が HTTP {status} を返しました（{pages + 1} ページ目）")
        d = json.loads(body.decode("utf-8"))
        pages += 1
        if hit is None:
            hit = int(d["hitCount"])
        page = (d.get("resultList") or {}).get("result") or []
        results.extend(page)
        nxt = d.get("nextCursorMark")
        if not page or not nxt or nxt == cursor:
            break
        cursor = nxt
        time.sleep(SLEEP_BETWEEN)
    return int(hit or 0), results, pages


def cmd_search(out_dir: Path, osf_registration: str, denylist: Path, seal_dir: Path) -> dict:
    check_query_constant()
    seal_dir = check_seal_dir(seal_dir, out_dir)
    if any((seal_dir / n).exists() for n in SEALED_FILES):
        raise CorpusError(f"封印フォルダ {seal_dir} に既に封印があります（本番の検索は 1 回だけ）")
    if not OSF_RE.search(osf_registration or ""):
        raise CorpusError("--osf-registration に OSF の登録（osf.io/xxxxx または 10.17605/OSF.IO/XXXXX）を"
                          "指定してください。**登録前に本番の検索を実行しないための鍵**です。")
    snap_path = out_dir / "L1_corpus_snapshot.json"
    if snap_path.exists():
        raise CorpusError(f"スナップショットが既にあります: {snap_path}\n"
                          "登録手順 7：本番の検索は 1 回だけ行い、以後追加しない。")
    if (out_dir / "corpus_records.jsonl").exists():
        raise CorpusError(f"{out_dir / 'corpus_records.jsonl'} が既にあります。"
                          "別の出力が混ざらないよう、空のフォルダで実行してください。")

    started = now()
    hit, raw, pages = fetch_all_pages()       # ← ここまでは何も書かない（途中で失敗しても半端なコーパスを残さない）

    received, seen, n_dup, n_nopmid = [], set(), 0, 0
    for r in raw:
        s = slim_record(r)
        if not s["pmid"]:
            n_nopmid += 1
            continue
        if s["pmid"] in seen:
            n_dup += 1
            continue
        seen.add(s["pmid"])
        received.append(s)
    if len(received) + n_dup + n_nopmid != len(raw):
        raise CorpusError("件数の勘定が合いません（内部エラー）")

    gate = RetrievalGate(denylist, out_dir=out_dir)
    blocks_before = gate.summary()["n_blocked_cumulative"]
    kept = gate.ingest_search(received, caller=f"{CALLER}.search", query=QUERY)
    n_blocked = gate.summary()["n_blocked_cumulative"] - blocks_before

    kept.sort(key=lambda r: order_key(r["pmid"]))
    order_path = out_dir / "L1_reading_order.csv"
    buf = io.StringIO(newline="")
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["order", "pmid", "pmcid", "doi", "order_key", "fulltext_available", "retracted"])
    for i, r in enumerate(kept, 1):
        w.writerow([i, r["pmid"], r["pmcid"], r["doi"], order_key(r["pmid"]),
                    "Y" if r["pmcid"] else "N", "Y" if r["retracted"] else "N"])
    order_path.write_bytes(buf.getvalue().encode("utf-8"))

    pmids_ordered = [r["pmid"] for r in kept]
    pmids_received = sorted((r["pmid"] for r in received), key=int)
    snap = {
        "script": SCRIPT_VERSION,
        "script_sha256": sha256_file(Path(__file__)),
        "gate": GATE_VERSION,
        "gate_sha256": sha256_file(HERE / "retrieval_gate.py"),
        "denylist_sha256": sha256_file(denylist),
        "osf_registration": osf_registration,
        "executed_at_utc": started,
        "finished_at_utc": now(),
        "api": SEARCH_URL, "result_type": "core", "page_size": PAGE_SIZE, "pages": pages,
        "query": QUERY, "query_length": len(QUERY), "query_sha256": QUERY_SHA256,
        "hit_count_reported": hit,
        "n_results_received": len(raw),
        "n_without_pmid": n_nopmid,
        "n_duplicate_pmid": n_dup,
        "n_unique_pmid_received": len(received),
        "n_blocked_at_search": n_blocked,
        "n_admitted": len(kept),
        "n_admitted_without_pmcid": sum(1 for r in kept if not r["pmcid"]),
        "n_admitted_retracted": sum(1 for r in kept if r["retracted"]),
        "order_salt": ORDER_SALT,
        "pmid_list_sha256": pmid_list_sha256(pmids_ordered),
        "pmid_list_received_sha256": pmid_list_sha256(pmids_received),
        "files": {
            "corpus_records.jsonl": sha256_file(out_dir / "corpus_records.jsonl"),
            "L1_reading_order.csv": sha256_file(order_path),
        },
        "count_matches_hitcount": len(raw) == hit,
    }
    snap_bytes = (json.dumps(snap, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    (seal_dir / "L1_corpus_snapshot.json").write_bytes(snap_bytes)      # 封印側を先に書く
    snap_path.write_bytes(snap_bytes)
    return snap


# ---------------------------------------------------------------- fetch

def load_snapshot(out_dir: Path) -> dict:
    p = out_dir / "L1_corpus_snapshot.json"
    if not p.exists():
        raise CorpusError(f"スナップショットがありません: {p}（先に search を実行する）")
    snap = json.loads(p.read_text(encoding="utf-8"))
    for name, h in snap["files"].items():
        if sha256_file(out_dir / name) != h:
            raise CorpusError(f"{name} がスナップショット作成後に変更されています（SHA-256 不一致）。"
                              "**原因を特定するまで進めない。**")
    return snap


def read_order(out_dir: Path) -> list[dict]:
    with open(out_dir / "L1_reading_order.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def read_index(out_dir: Path) -> dict[str, dict]:
    p = out_dir / "fulltext_index.jsonl"
    idx: dict[str, dict] = {}
    if p.exists():
        for ln in p.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                r = json.loads(ln)
                idx[r["pmid"]] = r               # 後の行が優先（再試行の結果で上書き）
    return idx


def _append_index(out_dir: Path, rec: dict, seal_dir: Path) -> None:
    line = (json.dumps(rec, ensure_ascii=False) + "\n").encode("utf-8")
    for d in (seal_dir, out_dir):                      # 封印側と出力フォルダ側に同じ行を書く
        with open(d / "fulltext_index.jsonl", "ab") as f:
            f.write(line)


def _append_attempt(out_dir: Path, rec: dict, seal_dir: Path) -> None:
    line = (json.dumps(rec, ensure_ascii=False) + "\n").encode("utf-8")
    for d in (seal_dir, out_dir):
        with open(d / ATTEMPTS_FILE, "ab") as f:
            f.write(line)


def read_fail_days(out_dir: Path) -> dict[str, set[str]]:
    """論文ごとに、一時的な失敗を記録した日（日本時間）の集合"""
    p = out_dir / ATTEMPTS_FILE
    days: dict[str, set[str]] = {}
    if p.exists():
        for ln in p.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                r = json.loads(ln)
                if r.get("status") == "transient_fail":
                    days.setdefault(r["pmid"], set()).add(r["fail_day"])
    return days


def probe_service(out_dir: Path, exclude: str) -> tuple[bool, str]:
    """配信が動いているかを、取得済みの論文（読む順番で最初の 1 報）の本文を取り直して確かめる（保存しない）"""
    ref = next((r for r in read_index(out_dir).values()
                if r.get("status") == "ok" and r.get("pmcid") and r["pmid"] != exclude), None)
    if ref is None:
        return False, "取得済みの論文がまだ無いので、配信が動いているかを確かめられない"
    try:
        status, body = _get_with_retry(FULLTEXT_URL.format(pmcid=ref["pmcid"]))
    except CorpusError as e:
        return False, f"確認用に {ref['pmcid']} を取り直したが取れない（{str(e).splitlines()[0]}）"
    if status == 200 and body.lstrip().startswith(b"<"):
        return True, f"確認用に {ref['pmcid']} を取り直して取れた（HTTP 200）"
    return False, f"確認用に {ref['pmcid']} を取り直したが HTTP {status}"


def cmd_fetch(out_dir: Path, denylist: Path, seal_dir: Path, limit: int | None = None) -> dict:
    seal_dir = check_seal_dir(seal_dir, out_dir)
    verify_sealed_copies(out_dir, seal_dir)              # 前回の実行のあとで書き換えられていないか
    load_snapshot(out_dir)
    corpus = load_corpus(out_dir / "corpus_records.jsonl")
    assert_gated(corpus)
    by_pmid = {r["pmid"]: r for r in corpus if r.get("_gate", {}).get("stage") == "search"}
    order = read_order(out_dir)
    idx = read_index(out_dir)
    gate = RetrievalGate(denylist, out_dir=out_dir)
    (out_dir / "fulltext").mkdir(exist_ok=True)

    def _append_index_s(od: Path, rec: dict) -> None:
        _append_index(od, rec, seal_dir)

    fail_days = read_fail_days(out_dir)
    done = {"ok": 0, "no_pmcid": 0, "unavailable": 0, "blocked": 0, "skipped_existing": 0,
            "transient_fail": 0, "unavailable_after_retries": 0}
    n_tried = 0
    for row in order:
        pmid = row["pmid"]
        if pmid in idx and idx[pmid]["status"] in ("ok", "no_pmcid", "unavailable", "blocked"):
            done["skipped_existing"] += 1
            continue
        if limit is not None and n_tried >= limit:
            break
        n_tried += 1
        rec = by_pmid.get(pmid)
        if rec is None:
            raise CorpusError(f"読む順番にある PMID {pmid} がコーパスにありません（内部の不整合）")
        base = {"pmid": pmid, "pmcid": rec.get("pmcid", ""), "order": int(row["order"]),
                "fetched_at": now()}
        if not rec.get("pmcid"):
            _append_index_s(out_dir, {**base, "status": "no_pmcid"})
            done["no_pmcid"] += 1
            continue
        url = FULLTEXT_URL.format(pmcid=rec["pmcid"])
        if not gate.ingest_fulltext(rec["pmcid"], url, caller=f"{CALLER}.fetch",
                                    record=rec, add_to_corpus=False):
            _append_index_s(out_dir, {**base, "status": "blocked", "url": url})
            done["blocked"] += 1
            continue
        try:
            status, body = _get_with_retry(url)
        except CorpusError as e:
            # 一時的な失敗。配信全体の障害か、この論文だけの問題かを確かめる（冒頭の説明 ①〜③）
            up, probe = probe_service(out_dir, exclude=pmid)
            if not up:
                raise CorpusError(f"PMID {pmid} の本文が取れず、{probe}。Europe PMC の本文の配信の障害とみなし、"
                                  f"この論文の失敗には数えずに止める。日を変えて再実行する。\n  {e}") from e
            day = TODAY()
            days = fail_days.setdefault(pmid, set())
            days.add(day)
            _append_attempt(out_dir, {**base, "status": "transient_fail", "url": url, "fail_day": day,
                                      "error": str(e)[:300], "probe": probe}, seal_dir)
            if len(days) >= FAIL_DAYS_TO_GIVE_UP:
                _append_index_s(out_dir, {**base, "status": "unavailable", "url": url, "fail_days": sorted(days),
                                          "reason": f"日を変えて {FAIL_DAYS_TO_GIVE_UP} 回、本文を取得できなかった（基準 4③）"})
                done["unavailable_after_retries"] += 1
            else:
                done["transient_fail"] += 1
            time.sleep(SLEEP_BETWEEN)
            continue
        if status != 200 or not body.lstrip().startswith(b"<"):
            _append_index_s(out_dir, {**base, "status": "unavailable", "url": url, "http_status": status})
            done["unavailable"] += 1
            time.sleep(SLEEP_BETWEEN)
            continue
        try:
            text = jats_to_text(body)
        except Exception as e:                   # 壊れた XML・実体宣言つき XML は本文にしない（基準 4③ と同じ扱い）
            _append_index_s(out_dir, {**base, "status": "unavailable", "url": url, "http_status": status,
                                    "parse_error": f"{type(e).__name__}: {e}"})
            done["unavailable"] += 1
            time.sleep(SLEEP_BETWEEN)
            continue
        xml_p = out_dir / "fulltext" / f"{pmid}.xml"
        txt_p = out_dir / "fulltext" / f"{pmid}.txt"
        xml_p.write_bytes(body)
        txt_p.write_bytes(text.encode("utf-8"))
        _append_index_s(out_dir, {**base, "status": "ok", "url": url, "http_status": status,
                                "xml_sha256": sha256_bytes(body), "xml_bytes": len(body),
                                "txt_sha256": sha256_bytes(text.encode("utf-8")),
                                "n_chars": len(text), "renderer": RENDERER_VERSION})
        done["ok"] += 1
        time.sleep(SLEEP_BETWEEN)

    idx = read_index(out_dir)
    remaining = sum(1 for r in order if r["pmid"] not in idx)
    pending = sorted(r["pmid"] for r in order if r["pmid"] not in idx and r["pmid"] in fail_days)
    given_up = sorted(p for p, r in idx.items() if r.get("fail_days"))
    return {"this_run": done, "n_in_order": len(order), "n_indexed": len(idx),
            "n_remaining": remaining,
            "pending_transient": {p: sorted(fail_days[p]) for p in pending},
            "unavailable_after_retries": {p: idx[p]["fail_days"] for p in given_up},
            "gate": gate.summary()}


# ---------------------------------------------------------------- CLI

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--denylist", default=str(DEFAULT_DENYLIST))
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("count", help="ヒット件数だけを表示（何も書かない）")
    s = sub.add_parser("search", help="本番の検索（登録後のみ）")
    s.add_argument("--out-dir", required=True)
    s.add_argument("--osf-registration", required=True)
    s.add_argument("--seal-dir", required=True, help="封印フォルダ（ホームの外。エージェントが書き込めない場所）")
    f = sub.add_parser("fetch", help="全文 XML の取得（途中から再開できる）")
    f.add_argument("--out-dir", required=True)
    f.add_argument("--limit", type=int, default=None, help="この実行で取得する最大件数")
    f.add_argument("--seal-dir", required=True, help="search と同じ封印フォルダ")
    a = ap.parse_args(argv)
    try:
        if a.cmd == "count":
            res = cmd_count()
        elif a.cmd == "search":
            out = Path(a.out_dir)
            out.mkdir(parents=True, exist_ok=True)
            res = cmd_search(out, a.osf_registration, Path(a.denylist), Path(a.seal_dir))
        else:
            res = cmd_fetch(Path(a.out_dir), Path(a.denylist), Path(a.seal_dir), a.limit)
    except (CorpusError, GateError) as e:
        print(f"✗ 中止：{e}", file=sys.stderr)
        print("=== ABORTED ===")
        return 2
    print(json.dumps(res, ensure_ascii=False, indent=2))
    print("=== DONE ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
