#!/usr/bin/env python
"""
test_build_L1_corpus.py — コーパス作成スクリプトのテスト（**模擬の通信のみ。ネットワークに出ない**）

┌─ なぜ模擬の通信だけで試すのか ─────────────────────────────────┐
│ 本番の検索式で実際に検索すると、疼痛×精神の論文の一覧（PMID）が手に入る。     │
│ これは登録前に禁じた「コーパスの構築」に当たる（§9-3。登録前に許したのは      │
│ 件数を数えることだけ＝§9-5 申告 3）。そこで Europe PMC の応答を作り物で       │
│ 置き換え、**手順の正しさ**だけを確かめる。作り物の論文は架空の PMID を持つ。   │
└──────────────────────────────────────────────────────┘

確かめること:
  B1  検索式の定数が登録したもの（1,583 文字・SHA-256）から変わっていなければ通り、1 文字でも変えれば止まる
  B2  count は件数を返し、何も書かない
  B3  --osf-registration が無い・形式違いなら search は止まり、何も書かない
  B4  search：遮断リストに当たる論文はコーパスに入らず、重複・PMID なしは落ち、件数の勘定が合う。
      API に送った検索式が登録した文字列と完全に同じ
  B5  読む順番が SHA-256(salt|PMID) の昇順（独立に計算し直して照合）
  B6  PMID 一覧の SHA-256 を独立に計算し直して一致
  B7  2 回目の search は止まる（以後追加しない）
  B8  fetch：全文テキストに斜体の遺伝子記号・表の中身が残り、参考文献は入らない。
      PMCID なし・取得できない論文はその旨が記録される
  B9  fetch をもう一度実行しても、取得済みの論文を取り直さない（続きから）
  B10 スナップショット作成後にコーパスを書き換えると fetch が止まる
  B11 撤回論文の印が読む順番に残る
  B12 検索の途中でページ取得に失敗したら、何も書かずに止まる
  B13 実体宣言を含む XML は読まない
  B14 封印フォルダが出力フォルダの中・ホームの下にあれば止まる
  B15 出力フォルダ側の全文の索引を書き換えると、次の fetch が止まる（封印した写しと照合）
  B16 特定の 1 報だけ本文が取れない（配信は動いている）→ その論文だけ一時的な失敗を記録して先へ進む
  B17 同じ日に何度失敗しても 1 日と数え、日を変えて 3 回失敗したら「本文にアクセスできない」（基準 4③）で確定
  B18 一時的に失敗した論文も、次の日に取れれば通常どおり取得する
  B19 配信全体の障害（確認用の論文も取れない／取得済みの論文がまだ無い）なら、失敗に数えずに止める
  B20 出力フォルダ側の一時的な失敗の記録を書き換えると、次の fetch が止まる（封印した写しと照合）

実行:  python pipeline/test_build_L1_corpus.py
"""
from __future__ import annotations

import csv
import hashlib
import json
import sys
import tempfile
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "eval"))

import build_L1_corpus as B  # noqa: E402
import denylist_filter as df  # noqa: E402
from retrieval_gate import DEFAULT_DENYLIST, load_corpus  # noqa: E402

PASS, FAIL = "✓ PASS", "✗ FAIL"
results: list[tuple[str, bool, str]] = []


def rec(name: str, ok: bool, detail: str = "") -> None:
    results.append((name, ok, detail))
    print(f"{PASS if ok else FAIL}  {name}" + (f"  — {detail}" if detail else ""))


B.time.sleep = lambda s: None            # 待ち時間を飛ばす（テストを速くする）
B.REQUIRE_SEAL_OUTSIDE_HOME = False      # 一時フォルダはホームの下にあるため（B14 で本来の挙動を確かめる）

ids = {}
for norm, kind in df.load_denylist(DEFAULT_DENYLIST).items():
    ids.setdefault(kind, norm)
DENY_DOI, DENY_PMID = ids["doi"], ids["pmid"]


def art(pmid, pmcid="", doi="", title="", retracted=False):
    r = {"id": pmid, "source": "MED", "pmid": pmid, "title": title or f"Decoy article {pmid}",
         "abstractText": f"Abstract of decoy {pmid}.", "pubYear": "2020",
         "journalInfo": {"journal": {"title": "Journal of Decoys"}},
         "pubTypeList": {"pubType": ["Journal Article"] + (["Retracted Publication"] if retracted else [])},
         "isOpenAccess": "Y", "inEPMC": "Y" if pmcid else "N"}
    if pmcid:
        r["pmcid"] = pmcid
    if doi:
        r["doi"] = doi
    return r


PAGE1 = [art("90000001", "PMC9000001", "10.9999/decoy.1"),
         art("90000002", "PMC9000002", DENY_DOI),                # 遮断リストの DOI → 入らない
         art("90000003", "", "10.9999/decoy.3"),                 # PMCID なし
         art("90000004", "PMC9000004", "10.9999/decoy.4", retracted=True),
         art(DENY_PMID, "PMC9000005", "10.9999/decoy.5")]        # 遮断リストの PMID → 入らない
PAGE2 = [art("90000001", "PMC9000001", "10.9999/decoy.1"),        # 重複
         art("90000006", "PMC9000006", "10.9999/decoy.6"),       # 取得できない（404）
         {"id": "PPR999", "source": "PPR", "title": "no pmid"},  # PMID なし
         art("90000007", "PMC9000007", "10.9999/decoy.7"),
         art("90000008", "PMC9000008", "10.9999/decoy.8")]
HIT = len(PAGE1) + len(PAGE2)

XML = b"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE article PUBLIC "-//NLM//DTD JATS (Z39.96) Journal Archiving and Interchange DTD v1.2 20190208//EN" "JATS-archivearticle1.dtd">
<article xmlns:xlink="http://www.w3.org/1999/xlink"><front><article-meta>
<title-group><article-title>Decoy title for <italic>Tslp</italic></article-title></title-group>
<abstract><p>We studied <italic>Il33</italic> in mice.</p></abstract></article-meta></front>
<body><sec><title>Results</title><p>Deletion of <italic>Tslp</italic> reduced airway eosinophils (<xref ref-type="bibr" rid="r1">1</xref>).</p>
<sec><title>Skin</title><p>Skin lesions were milder in <italic>Tslp</italic><sup>-/-</sup> mice.</p></sec></sec>
<table-wrap><label>Table 1</label><caption><p>Genes measured</p></caption><table><tr><th>Gene</th><th>Fold</th></tr><tr><td><italic>Ccl26</italic></td><td>2.1</td></tr></table></table-wrap>
</body><back><ack><p>We thank the funders.</p></ack><ref-list><ref id="r1"><mixed-citation>Reference about REFGENE1.</mixed-citation></ref></ref-list></back></article>"""

calls: list[str] = []
sent_queries: list[str] = []
FAIL_PAGE2 = {"on": False}
TRANSIENT = {"pmcids": set(), "all": False}      # 本文の取得を HTTP 500 にする論文（B16〜B20）


def fake_get(url: str):
    calls.append(url)
    u = urllib.parse.urlparse(url)
    if u.path.endswith("/search"):
        q = urllib.parse.parse_qs(u.query)
        sent_queries.append(q["query"][0])
        cur = q["cursorMark"][0]
        if q["pageSize"][0] == "1":
            return 200, json.dumps({"hitCount": HIT, "resultList": {"result": PAGE1[:1]}}).encode()
        if cur == "*":
            return 200, json.dumps({"hitCount": HIT, "nextCursorMark": "c1",
                                    "resultList": {"result": PAGE1}}).encode()
        if cur == "c1":
            if FAIL_PAGE2["on"]:
                return 503, b"unavailable"
            return 200, json.dumps({"hitCount": HIT, "nextCursorMark": "c2",
                                    "resultList": {"result": PAGE2}}).encode()
        return 200, json.dumps({"hitCount": HIT, "nextCursorMark": "c2",
                                "resultList": {"result": []}}).encode()
    if u.path.endswith("/fullTextXML"):
        if TRANSIENT["all"] or any(pc in u.path for pc in TRANSIENT["pmcids"]):
            return 500, b"Internal Server Error"
        if "PMC9000006" in u.path:
            return 404, b""
        return 200, XML
    raise AssertionError(f"想定外の通信先: {url}")


B.HTTP_GET = fake_get
OSF = "https://osf.io/abcde"


def main() -> None:
    # ---- B1 ----
    ok1 = True
    try:
        B.check_query_constant()
    except B.CorpusError:
        ok1 = False
    orig = B.QUERY
    B.QUERY = orig.replace("migraine", "migrain", 1)
    try:
        B.check_query_constant(); ok1b = False
    except B.CorpusError:
        ok1b = True
    B.QUERY = orig
    rec("B1 検索式の定数は登録どおりなら通り、1 文字変えると止まる", ok1 and ok1b,
        f"{len(B.QUERY)} 文字・sha256={B.QUERY_SHA256[:12]}…")

    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "main"
        seal = Path(td) / "seal"

        # ---- B2 ----
        res = B.cmd_count()
        rec("B2 count は件数を返し、何も書かない",
            res["hit_count"] == HIT and not out.exists(), f"hit={res['hit_count']}")

        # ---- B3 ----
        out.mkdir()
        msgs = []
        for bad in ("", "not-a-registration", "osf.io/ab"):
            try:
                B.cmd_search(out, bad, DEFAULT_DENYLIST, seal); msgs.append("通った")
            except B.CorpusError:
                msgs.append("止まった")
        rec("B3 登録の指定が無い・形式違いなら search は止まり、何も書かない",
            msgs == ["止まった"] * 3 and not any(out.iterdir()), str(msgs))

        # ---- B4 ----
        sent_queries.clear()
        snap = B.cmd_search(out, OSF, DEFAULT_DENYLIST, seal)
        corpus = load_corpus(out / "corpus_records.jsonl")
        got = sorted(r["pmid"] for r in corpus)
        expect = ["90000001", "90000003", "90000004", "90000006", "90000007", "90000008"]
        blocks = [json.loads(x) for x in (out / "denylist_blocks.jsonl").read_text(encoding="utf-8").splitlines()]
        ok4 = (got == expect and snap["n_blocked_at_search"] == 2 and len(blocks) == 2
               and snap["n_duplicate_pmid"] == 1 and snap["n_without_pmid"] == 1
               and snap["n_results_received"] == HIT and snap["count_matches_hitcount"]
               and snap["n_admitted"] == 6 and all(q == B.QUERY for q in sent_queries)
               and len(sent_queries) == 3)
        rec("B4 遮断・重複・PMID なしが正しく落ち、件数の勘定が合い、API には登録した検索式がそのまま送られる",
            ok4, f"通過 {got} / 遮断 {snap['n_blocked_at_search']} / 重複 {snap['n_duplicate_pmid']} / "
                 f"PMID なし {snap['n_without_pmid']} / 送った検索式 {len(sent_queries)} 回すべて一致={all(q == B.QUERY for q in sent_queries)}")

        # ---- B5 ----
        order = list(csv.DictReader(open(out / "L1_reading_order.csv", encoding="utf-8", newline="")))
        indep = sorted(expect, key=lambda p: hashlib.sha256(
            f"claude-science-directionB-L1order-20261021|{p}".encode()).hexdigest())
        rec("B5 読む順番が SHA-256(salt|PMID) の昇順（独立に計算し直して一致）",
            [r["pmid"] for r in order] == indep and [int(r["order"]) for r in order] == list(range(1, 7)),
            " → ".join(r["pmid"][-2:] for r in order))

        # ---- B6 ----
        h = hashlib.sha256(("\n".join(indep) + "\n").encode()).hexdigest()
        rec("B6 PMID 一覧の SHA-256 を独立に計算し直して一致", snap["pmid_list_sha256"] == h, h[:16] + "…")

        # ---- B7 ----
        try:
            B.cmd_search(out, OSF, DEFAULT_DENYLIST, seal); ok7 = False
        except B.CorpusError:
            ok7 = True
        rec("B7 2 回目の search は止まる（以後追加しない）", ok7)

        # ---- B8 ----
        calls.clear()
        r8 = B.cmd_fetch(out, DEFAULT_DENYLIST, seal)
        idx = B.read_index(out)
        st = {p: idx[p]["status"] for p in idx}
        txt = (out / "fulltext" / "90000001.txt").read_text(encoding="utf-8")
        manifest = (out / "retrieved_manifest.jsonl").read_text(encoding="utf-8").splitlines()
        ok8 = (st == {"90000001": "ok", "90000003": "no_pmcid", "90000004": "ok",
                      "90000006": "unavailable", "90000007": "ok", "90000008": "ok"}
               and "Deletion of Tslp reduced airway eosinophils" in txt
               and "Tslp-/- mice" in txt)
        ok8 = ok8 and "Ccl26 | 2.1" in txt and "REFGENE1" not in txt and "funders" not in txt \
            and "## Results" in txt and "### Skin" in txt and len(manifest) == 5 \
            and idx["90000001"]["xml_sha256"] == hashlib.sha256(XML).hexdigest()
        rec("B8 全文に斜体の遺伝子記号・表の中身が残り、参考文献・謝辞は入らない。取得できない論文は記録される",
            ok8, f"状態 {st} / 取得記録 {len(manifest)} 件")

        # ---- B9 ----
        calls.clear()
        r9 = B.cmd_fetch(out, DEFAULT_DENYLIST, seal)
        rec("B9 もう一度 fetch しても取得済みは取り直さない（通信 0 回）",
            len(calls) == 0 and r9["n_remaining"] == 0, f"通信 {len(calls)} 回・残り {r9['n_remaining']}")

        # ---- B11 ----
        retr = {r["pmid"]: r["retracted"] for r in order}
        rec("B11 撤回論文の印が読む順番に残る",
            retr["90000004"] == "Y" and sum(v == "Y" for v in retr.values()) == 1
            and snap["n_admitted_retracted"] == 1)

        # ---- B15 ----
        ip = out / "fulltext_index.jsonl"
        good_idx = ip.read_bytes()
        ip.write_bytes(good_idx.replace(b'"status": "unavailable"', b'"status": "ok"'))
        try:
            B.cmd_fetch(out, DEFAULT_DENYLIST, seal); ok15 = False
        except B.CorpusError as e:
            ok15 = "封印した写しと一致しません" in str(e)
        ip.write_bytes(good_idx)
        rec("B15 出力フォルダ側の全文の索引を書き換えると、次の fetch が止まる（封印した写しと照合）", ok15)

        # ---- B10 ----
        p = out / "corpus_records.jsonl"
        p.write_bytes(p.read_bytes() + b'{"pmid": "1", "_gate": {"gate": "retrieval_gate/1.1"}}\n')
        try:
            B.cmd_fetch(out, DEFAULT_DENYLIST, seal); ok10 = False
        except B.CorpusError:
            ok10 = True
        rec("B10 スナップショット作成後にコーパスを書き換えると fetch が止まる", ok10)

    # ---- B16〜B20 一時的な失敗 ----
    def fresh(td):
        out, seal = Path(td) / "main", Path(td) / "seal"
        out.mkdir()
        B.cmd_search(out, OSF, DEFAULT_DENYLIST, seal)
        order = list(csv.DictReader(open(out / "L1_reading_order.csv", encoding="utf-8", newline="")))
        cands = [r for r in order if r["pmcid"] and r["pmid"] != "90000006"]
        pos = {r["pmid"]: i + 1 for i, r in enumerate(order)}
        return out, seal, order, cands, pos

    day = {"d": "2026-11-01"}
    B.TODAY = lambda: day["d"]
    with tempfile.TemporaryDirectory() as td:
        out, seal, order, cands, pos = fresh(td)
        X, Y = cands[1], cands[2]                       # cands[0] は先に取れて、確認用の論文になる
        TRANSIENT["pmcids"] = {X["pmcid"], Y["pmcid"]}
        r1 = B.cmd_fetch(out, DEFAULT_DENYLIST, seal)
        idx = B.read_index(out)
        att = [json.loads(x) for x in (out / B.ATTEMPTS_FILE).read_text(encoding="utf-8").splitlines()]
        rec("B16 特定の 1 報だけ本文が取れない（配信は動いている）→ その論文だけ一時的な失敗を記録して先へ進む",
            X["pmid"] not in idx and Y["pmid"] not in idx and len(idx) == len(order) - 2
            and r1["this_run"]["transient_fail"] == 2 and set(r1["pending_transient"]) == {X["pmid"], Y["pmid"]}
            and all(a["probe"].startswith(f"確認用に {cands[0]['pmcid']}") for a in att),
            f"保留 {r1['pending_transient']}／確認 {att[0]['probe']}")
        B.cmd_fetch(out, DEFAULT_DENYLIST, seal)       # 同じ日にもう一度
        same_day = B.read_fail_days(out)[X["pmid"]]
        day["d"] = "2026-11-02"
        TRANSIENT["pmcids"] = {X["pmcid"]}               # Y は 2 日目に取れる
        r3 = B.cmd_fetch(out, DEFAULT_DENYLIST, seal)
        idx = B.read_index(out)
        rec("B18 一時的に失敗した論文も、次の日に取れれば通常どおり取得する",
            idx.get(Y["pmid"], {}).get("status") == "ok" and "fail_days" not in idx[Y["pmid"]]
            and r3["this_run"]["ok"] == 1, f"Y：{idx.get(Y['pmid'], {}).get('status')}")
        day["d"] = "2026-11-03"
        r4 = B.cmd_fetch(out, DEFAULT_DENYLIST, seal)
        idx = B.read_index(out)
        x = idx.get(X["pmid"], {})
        n_att_x = sum(1 for ln in (out / B.ATTEMPTS_FILE).read_text(encoding="utf-8").splitlines()
                      if json.loads(ln)["pmid"] == X["pmid"])
        rec("B17 同じ日に何度失敗しても 1 日と数え、日を変えて 3 回失敗したら「本文にアクセスできない」（基準 4③）で確定",
            same_day == {"2026-11-01"} and r3["pending_transient"] == {X["pmid"]: ["2026-11-01", "2026-11-02"]}
            and x.get("status") == "unavailable" and x.get("fail_days") == ["2026-11-01", "2026-11-02", "2026-11-03"]
            and "基準 4③" in x.get("reason", "") and n_att_x == 4 and r4["n_remaining"] == 0
            and r4["unavailable_after_retries"] == {X["pmid"]: x.get("fail_days")},
            f"失敗の記録 {n_att_x} 回・数えた日 {x.get('fail_days')}")
        ap_ = out / B.ATTEMPTS_FILE
        ap_.write_bytes(ap_.read_bytes().replace(b"2026-11-01", b"2026-10-01", 1))
        try:
            B.cmd_fetch(out, DEFAULT_DENYLIST, seal); ok20 = False
        except B.CorpusError as e:
            ok20 = "封印した写しと一致しません" in str(e)
        rec("B20 出力フォルダ側の一時的な失敗の記録を書き換えると、次の fetch が止まる（封印した写しと照合）", ok20)
    msgs = []
    with tempfile.TemporaryDirectory() as td:            # 取得済みの論文がまだ無いうちに障害
        out, seal, order, cands, pos = fresh(td)
        TRANSIENT["all"] = True
        try:
            B.cmd_fetch(out, DEFAULT_DENYLIST, seal); msgs.append("通った")
        except B.CorpusError as e:
            msgs.append("止まった" if "障害" in str(e) and not (out / B.ATTEMPTS_FILE).exists() else f"別の理由：{e}")
        TRANSIENT["all"] = False
    with tempfile.TemporaryDirectory() as td:            # 取得済みの論文があるが、確認用の論文も取れない
        out, seal, order, cands, pos = fresh(td)
        B.cmd_fetch(out, DEFAULT_DENYLIST, seal, limit=pos[cands[0]["pmid"]])
        TRANSIENT["all"] = True
        try:
            B.cmd_fetch(out, DEFAULT_DENYLIST, seal); msgs.append("通った")
        except B.CorpusError as e:
            msgs.append("止まった" if "障害" in str(e) and "取り直したが" in str(e)
                        and not (out / B.ATTEMPTS_FILE).exists() else f"別の理由：{e}")
        TRANSIENT["all"] = False
    TRANSIENT["pmcids"] = set()
    rec("B19 配信全体の障害（取得済みの論文がまだ無い／確認用の論文も取れない）なら、失敗に数えずに止める",
        msgs == ["止まった", "止まった"], str(msgs))

    # ---- B12 ----
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "main"
        out.mkdir()
        FAIL_PAGE2["on"] = True
        try:
            B.cmd_search(out, OSF, DEFAULT_DENYLIST, Path(td) / "seal"); ok12 = False
        except B.CorpusError:
            ok12 = True
        FAIL_PAGE2["on"] = False
        rec("B12 途中のページ取得に失敗したら何も書かずに止まる",
            ok12 and not any(out.iterdir()), f"書かれたファイル {[x.name for x in out.iterdir()]}")

    # ---- B14 ----
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "main"
        out.mkdir()
        msgs = []
        for label, sd, strict in (("出力フォルダの中", out / "seal", False), ("ホームの下", Path(td) / "seal", True)):
            B.REQUIRE_SEAL_OUTSIDE_HOME = strict
            try:
                B.cmd_search(out, OSF, DEFAULT_DENYLIST, sd); msgs.append(f"{label}:通った")
            except B.CorpusError:
                msgs.append(f"{label}:止まった")
        B.REQUIRE_SEAL_OUTSIDE_HOME = False
        home_ok = Path.home().resolve() in Path(td).resolve().parents
        rec("B14 封印フォルダが出力フォルダの中・ホームの下にあれば止まる",
            msgs[0].endswith("止まった") and (msgs[1].endswith("止まった") or not home_ok),
            " / ".join(msgs) + ("" if home_ok else "（一時フォルダがホームの外なので 2 つ目は判定外）"))

    # ---- B13 ----
    evil = b'<?xml version="1.0"?><!DOCTYPE a [<!ENTITY x "xxxxxxxx">]><article><body><p>&x;</p></body></article>'
    try:
        B.jats_to_text(evil); ok13 = False
    except Exception:
        ok13 = True
    rec("B13 実体宣言を含む XML は読まない", ok13,
        "defusedxml を使用" if __import__("jats_text")._safe_fromstring else "標準パーサ＋実体宣言の拒否")

    n_fail = sum(1 for _, ok, _ in results if not ok)
    print("\n" + "=" * 66)
    print(f"結果: {len(results) - n_fail}/{len(results)} PASS")
    print("=== DONE ===")
    sys.exit(1 if n_fail else 0)


if __name__ == "__main__":
    main()
