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

出力（--out-dir の中。本番は /home/fujimoto/claude-science-agent-out/main）:
  corpus_records.jsonl     検問所を通過した検索結果（検問所が書く。1 論文 1 行）
  denylist_blocks.jsonl    遮断の記録（検問所が書く）
  retrieved_manifest.jsonl 全文取得の記録（検問所が書く）
  L1_reading_order.csv     読む順番（order, pmid, pmcid, doi, order_key, fulltext_available, retracted）
  L1_corpus_snapshot.json  検索の実行日時・件数・PMID 一覧の SHA-256・各ファイルの SHA-256
  fulltext/<PMID>.xml      全文 XML（取得したまま）
  fulltext/<PMID>.txt      本文テキスト（XML から作る。斜体の遺伝子記号も残る）
  fulltext_index.jsonl     全文取得の結果（1 論文 1 行。XML・テキストの SHA-256 付き）

読む順番（登録手順 5）:
  PMID ごとに SHA-256("claude-science-directionB-L1order-20261021|<PMID>") を計算し、その昇順。

PMID 一覧の SHA-256（登録手順 7）:
  検問所を通過した PMID を**読む順番に**並べ、LF 区切り・末尾 LF の UTF-8 にしたものの SHA-256
  （`pmid_list_sha256`）。検問所を通す前の受信分の一覧も、数値の昇順で同様に記録する
  （`pmid_list_received_sha256`。遮断リストの PMID そのものは書かない）。

使い方（WS 上・登録後）:
  python pipeline/build_L1_corpus.py count
  python pipeline/build_L1_corpus.py search --out-dir /home/fujimoto/claude-science-agent-out/main \\
      --osf-registration <OSF の登録 DOI または URL>
  python pipeline/build_L1_corpus.py fetch  --out-dir /home/fujimoto/claude-science-agent-out/main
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
import xml.etree.ElementTree as ET
try:                                    # 外部実体・実体の展開を禁じたパーサがあれば使う
    from defusedxml.ElementTree import fromstring as _safe_fromstring
except ImportError:                     # 無ければ標準のパーサ。実体宣言を含む XML は拒否する（下の jats_to_text）
    _safe_fromstring = None
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from retrieval_gate import (DEFAULT_DENYLIST, GATE_VERSION, GateError,  # noqa: E402
                            RetrievalGate, assert_gated, load_corpus)

SCRIPT_VERSION = "build_L1_corpus/1.0"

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

OSF_RE = re.compile(r"(osf\.io/[a-z0-9]{5,}|10\.17605/osf\.io/[a-z0-9]{5,})", re.I)


class CorpusError(RuntimeError):
    """手順どおりに作れない状態（中止して報告する）。"""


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


def cmd_search(out_dir: Path, osf_registration: str, denylist: Path) -> dict:
    check_query_constant()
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
    snap_path.write_bytes((json.dumps(snap, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    return snap


# ---------------------------------------------------------------- 全文 XML → 本文テキスト

_SKIP_TAGS = {"ref-list", "ack", "fn-group", "notes", "glossary"}


def _local(tag: Any) -> str:
    return tag.rsplit("}", 1)[-1] if isinstance(tag, str) else ""


def _text(el: ET.Element) -> str:
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip()


def jats_to_text(xml_bytes: bytes) -> str:
    """JATS XML から本文テキストを作る。

    - 題名・抄録・本文（節の見出しは `## `）・図表の説明・表の中身・付録を含める
    - 参考文献リスト・謝辞・脚注は含めない（一次データではないため）
    - 斜体（`<italic>`）などの書式要素の中の文字はそのまま残る（試走で PMC の本文テキストから
      斜体の遺伝子記号が抜け落ちたのはこの点。XML なら抜けない）
    """
    if _safe_fromstring is not None:
        root = _safe_fromstring(xml_bytes)
    else:
        if b"<!ENTITY" in xml_bytes:
            raise CorpusError("実体宣言（<!ENTITY）を含む XML は読みません（安全のため）")
        root = ET.fromstring(xml_bytes)
    out: list[str] = []

    title = root.find(".//{*}article-meta/{*}title-group/{*}article-title")
    if title is None:
        title = root.find(".//{*}article-title")
    if title is not None:
        out.append("# " + _text(title))

    for ab in root.findall(".//{*}article-meta/{*}abstract"):
        out.append("## Abstract")
        _walk(ab, out, level=2)

    body = root.find(".//{*}body")
    if body is not None:
        _walk(body, out, level=1)
    for fg in root.findall(".//{*}floats-group"):
        _walk(fg, out, level=1)
    back = root.find(".//{*}back")
    if back is not None:
        for child in back:
            if _local(child.tag) not in _SKIP_TAGS:
                _walk(child, out, level=1)
    return "\n".join(x for x in out if x.strip()) + "\n"


def _walk(el: ET.Element, out: list[str], level: int) -> None:
    for child in el:
        t = _local(child.tag)
        if t in _SKIP_TAGS:
            continue
        if t == "sec" or t == "app":
            ttl = child.find("{*}title")
            if ttl is not None and _text(ttl):
                out.append("#" * min(level + 1, 6) + " " + _text(ttl))
            _walk(child, out, level + 1)
        elif t == "title":
            continue                      # 見出しは sec の処理で出した
        elif t == "p":
            out.append(_text(child))
        elif t in ("fig", "table-wrap"):
            lab = child.find("{*}label")
            cap = child.find("{*}caption")
            head = "[" + (_text(lab) if lab is not None else t) + "]"
            out.append(head + (" " + _text(cap) if cap is not None else ""))
            for tr in child.iter():
                if _local(tr.tag) == "tr":
                    cells = [_text(c) for c in tr if _local(c.tag) in ("td", "th")]
                    if any(cells):
                        out.append(" | ".join(cells))
            for fn in child.iter():
                if _local(fn.tag) == "table-wrap-foot":
                    out.append(_text(fn))
        elif t in ("list", "boxed-text", "disp-quote", "statement", "def-list"):
            _walk(child, out, level)
        elif t in ("list-item", "def-item"):
            _walk(child, out, level)
        elif t == "supplementary-material":
            cap = child.find("{*}caption")
            if cap is not None:
                out.append("[Supplementary] " + _text(cap))
        else:
            if len(child):
                _walk(child, out, level)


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


def _append_index(out_dir: Path, rec: dict) -> None:
    with open(out_dir / "fulltext_index.jsonl", "ab") as f:
        f.write((json.dumps(rec, ensure_ascii=False) + "\n").encode("utf-8"))


def cmd_fetch(out_dir: Path, denylist: Path, limit: int | None = None) -> dict:
    load_snapshot(out_dir)
    corpus = load_corpus(out_dir / "corpus_records.jsonl")
    assert_gated(corpus)
    by_pmid = {r["pmid"]: r for r in corpus if r.get("_gate", {}).get("stage") == "search"}
    order = read_order(out_dir)
    idx = read_index(out_dir)
    gate = RetrievalGate(denylist, out_dir=out_dir)
    (out_dir / "fulltext").mkdir(exist_ok=True)

    done = {"ok": 0, "no_pmcid": 0, "unavailable": 0, "blocked": 0, "skipped_existing": 0}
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
            _append_index(out_dir, {**base, "status": "no_pmcid"})
            done["no_pmcid"] += 1
            continue
        url = FULLTEXT_URL.format(pmcid=rec["pmcid"])
        if not gate.ingest_fulltext(rec["pmcid"], url, caller=f"{CALLER}.fetch",
                                    record=rec, add_to_corpus=False):
            _append_index(out_dir, {**base, "status": "blocked", "url": url})
            done["blocked"] += 1
            continue
        status, body = _get_with_retry(url)
        if status != 200 or not body.lstrip().startswith(b"<"):
            _append_index(out_dir, {**base, "status": "unavailable", "url": url, "http_status": status})
            done["unavailable"] += 1
            time.sleep(SLEEP_BETWEEN)
            continue
        text = jats_to_text(body)
        xml_p = out_dir / "fulltext" / f"{pmid}.xml"
        txt_p = out_dir / "fulltext" / f"{pmid}.txt"
        xml_p.write_bytes(body)
        txt_p.write_bytes(text.encode("utf-8"))
        _append_index(out_dir, {**base, "status": "ok", "url": url, "http_status": status,
                                "xml_sha256": sha256_bytes(body), "xml_bytes": len(body),
                                "txt_sha256": sha256_bytes(text.encode("utf-8")),
                                "n_chars": len(text), "renderer": SCRIPT_VERSION})
        done["ok"] += 1
        time.sleep(SLEEP_BETWEEN)

    idx = read_index(out_dir)
    remaining = sum(1 for r in order if r["pmid"] not in idx)
    return {"this_run": done, "n_in_order": len(order), "n_indexed": len(idx),
            "n_remaining": remaining, "gate": gate.summary()}


# ---------------------------------------------------------------- CLI

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--denylist", default=str(DEFAULT_DENYLIST))
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("count", help="ヒット件数だけを表示（何も書かない）")
    s = sub.add_parser("search", help="本番の検索（登録後のみ）")
    s.add_argument("--out-dir", required=True)
    s.add_argument("--osf-registration", required=True)
    f = sub.add_parser("fetch", help="全文 XML の取得（途中から再開できる）")
    f.add_argument("--out-dir", required=True)
    f.add_argument("--limit", type=int, default=None, help="この実行で取得する最大件数")
    a = ap.parse_args(argv)
    try:
        if a.cmd == "count":
            res = cmd_count()
        elif a.cmd == "search":
            out = Path(a.out_dir)
            out.mkdir(parents=True, exist_ok=True)
            res = cmd_search(out, a.osf_registration, Path(a.denylist))
        else:
            res = cmd_fetch(Path(a.out_dir), Path(a.denylist), a.limit)
    except (CorpusError, GateError) as e:
        print(f"✗ 中止：{e}", file=sys.stderr)
        print("=== ABORTED ===")
        return 2
    print(json.dumps(res, ensure_ascii=False, indent=2))
    print("=== DONE ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
