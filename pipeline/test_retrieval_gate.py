#!/usr/bin/env python
"""
test_retrieval_gate.py — 取得ゲートの単体テスト（オフライン・ネットワーク不要）

┌─ なぜ「オフラインで完結する」ことが要件なのか ──────────────────┐
│ 遮断機構は事前登録の阻止要件（#5=A）であり、**凍結して SHA-256 を登録** │
│ する。登録したコードが登録どおりに遮断することを、**第三者が外部 API の  │
│ 可用性に依存せず再現できる**必要がある。ネットワークを使うテストは       │
│ 「落ちた理由が API 側か実装側か」を切り分けられず、証拠にならない。      │
└─────────────────────────────────────────────────────┘

遮断対象の識別子は**実物の `eval/denylist_gold_sources.txt` から読む**。
テスト内にハードコードすると、deny-list を更新したときにテストだけが
古い識別子を見張り続け、**実際の遮断と乖離しても気づけない**。

実行:
  python pipeline/test_retrieval_gate.py
"""
from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "eval"))

import denylist_filter as df
from retrieval_gate import (DEFAULT_DENYLIST, GateError, RetrievalGate,
                            assert_gated, denylist_hits, load_corpus)

PASS, FAIL = "✓ PASS", "✗ FAIL"
results: list[tuple[str, bool, str]] = []


def rec(name: str, ok: bool, detail: str = "") -> None:
    results.append((name, ok, detail))
    print(f"{PASS if ok else FAIL}  {name}" + (f"  — {detail}" if detail else ""))


def pick_identifiers() -> dict[str, str]:
    """実物の deny-list から種別ごとに 1 件ずつ取り出す。"""
    blocked = df.load_denylist(DEFAULT_DENYLIST)
    out: dict[str, str] = {}
    for norm, kind in blocked.items():
        out.setdefault(kind, norm)
    return out


def main() -> None:
    ids = pick_identifiers()
    doi = ids.get("doi")
    pmid = ids.get("pmid")
    pmcid = ids.get("pmcid")
    rec("T0 deny-list から 3 種の識別子を取得できる",
        bool(doi and pmid), f"doi={doi} pmid={pmid} pmcid={pmcid} / 総数={len(df.load_denylist(DEFAULT_DENYLIST))}")

    # ---- T1 deny-list が無ければ即座に止まる（fail closed） ----
    with tempfile.TemporaryDirectory() as td:
        try:
            RetrievalGate(Path(td) / "no_such_file.txt", out_dir=Path(td) / "out")
            ok = False; why = "例外が出ず素通りした"
        except GateError as e:
            ok = "deny-list" in str(e); why = "GateError で停止"
        rec("T1 deny-list が無ければ GateError で停止（fail closed）", ok, why)

    # ---- T2 deny-list が空（コメントのみ）なら止まる ----
    with tempfile.TemporaryDirectory() as td:
        empty = Path(td) / "empty.txt"
        empty.write_bytes(b"# comment only\n#\n")
        try:
            RetrievalGate(empty, out_dir=Path(td) / "out")
            ok = False; why = "空リストで全通しになった（最悪の静かな失敗）"
        except GateError:
            ok = True; why = "GateError で停止"
        rec("T2 deny-list が空なら GateError で停止（全通し防止）", ok, why)

    # ---- T3〜T8 本体 ----
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "out"
        gate = RetrievalGate(DEFAULT_DENYLIST, out_dir=out)

        records = [
            {"doi": doi, "title": "gold 根拠文献（遮断されるべき）"},
            {"pmid": pmid, "title": "gold 根拠文献・PMID 経路（遮断されるべき）"},
            {"title": "URL にだけ識別子がある（遮断されるべき）",
             "url": f"https://www.ncbi.nlm.nih.gov/pmc/articles/{pmcid}/"} if pmcid else
            {"title": "URL にだけ DOI がある（遮断されるべき）",
             "url": f"https://doi.org/{doi}"},
            {"doi": "10.9999/not-in-denylist-1", "title": "無関係な論文A（通過すべき）"},
            {"pmid": "99999991", "title": "無関係な論文B（通過すべき）"},
        ]
        kept = gate.ingest_search(records, caller="test.search", query="airway inflammation atopic dermatitis")

        rec("T3 deny-list の DOI / PMID / URL 埋め込みがすべて遮断される",
            len(kept) == 2, f"入力 5 件 → 通過 {len(kept)} 件（期待 2）")

        titles = {k.get("title") for k in kept}
        rec("T4 通過したのは無関係な 2 件のみ",
            titles == {"無関係な論文A（通過すべき）", "無関係な論文B（通過すべき）"},
            str(sorted(titles)))

        rec("T5 通過レコードにゲート証印 `_gate` が付く",
            all(k["_gate"]["gate"].startswith("retrieval_gate/")
                and k["_gate"]["stage"] == "search"
                and k["_gate"]["caller"] == "test.search" for k in kept))

        # ---- T6 コーパスは通過分と完全一致・LF 終端 ----
        raw = (out / "corpus_records.jsonl").read_bytes()
        corpus = load_corpus(out / "corpus_records.jsonl")
        rec("T6 コーパスは通過分と一致し LF 終端（CRLF 混入なし）",
            len(corpus) == 2 and b"\r\n" not in raw and raw.endswith(b"\n"),
            f"行数={len(corpus)} CRLF={raw.count(chr(13).encode())}")

        # ---- T7 遮断ログが 1 遮断 1 レコードで残る ----
        blocks = [json.loads(ln) for ln in
                  (out / "denylist_blocks.jsonl").read_text(encoding="utf-8").splitlines() if ln.strip()]
        rec("T7 遮断ログが 1 遮断 1 レコードで残る",
            len(blocks) == 3, f"遮断ログ {len(blocks)} 件（期待 3）")

        # ---- T8 全文取得段でも再照合される ----
        blocked_ft = gate.ingest_fulltext(doi, f"https://doi.org/{doi}", caller="test.fetch")
        allowed_ft = gate.ingest_fulltext("10.9999/not-in-denylist-1",
                                          "https://example.org/a.pdf", caller="test.fetch")
        manifest = [json.loads(ln) for ln in
                    (out / "retrieved_manifest.jsonl").read_text(encoding="utf-8").splitlines() if ln.strip()]
        rec("T8 全文取得段：deny-list は False・無関係は True。取得分のみマニフェストに残る",
            blocked_ft is False and allowed_ft is True and len(manifest) == 1,
            f"blocked={blocked_ft} allowed={allowed_ft} manifest={len(manifest)} 件")

        # ---- T9 ゲート未通過レコードは事後検証で弾かれる ----
        rec("T9 `assert_gated` はゲート通過分を受理する", assert_gated(corpus) == 2)
        try:
            assert_gated(corpus + [{"doi": "10.1/ungated", "title": "直書き混入"}])
            ok9 = False; why9 = "未通過レコードを見逃した"
        except GateError:
            ok9 = True; why9 = "GateError で検出"
        rec("T9b `assert_gated` はゲート未通過の混入を検出する", ok9, why9)

        # ---- T10 正規化は委譲（複製していない） ----
        from retrieval_gate import normalize as gate_normalize
        # `DOI: ` 付きの形は 2026-10-09 に塞いだ穴の回帰ガードである。
        # prefix "doi:" を剥がしたあと先頭空白が残り、deny-list のキーと
        # 一致しなくなっていた（候補側は detect_and_normalize を通るため
        # 実害は無かったが、normalize を直接呼ぶ経路の穴だった）。
        variants = [f"https://doi.org/{doi}", f"DOI: {doi}", f"doi:{doi}",
                    doi.upper(), f"https://dx.doi.org/{doi}", doi]
        norms = {gate_normalize(v, "doi") for v in variants}
        rec("T10 正規化は eval/denylist_filter.py へ委譲（実装を複製していない）",
            gate_normalize is df.normalize and norms == {doi},
            f"同一関数オブジェクト／{len(variants)} つの表記ゆれが {sorted(norms)} に正規化")

        # ---- T11 summary が監査に必要な数を全部出す ----
        s = gate.summary()
        need = ("n_denylist_identifiers", "n_corpus_lines", "corpus_path", "gate",
                "n_blocked_cumulative", "n_retrieved_cumulative")
        rec("T11 summary が deny-list 件数・コーパス行数・ゲート版・累計件数を出す",
            all(k in s for k in need) and s["n_denylist_identifiers"] == 53
            and s["n_corpus_lines"] == 2 and s["n_blocked_cumulative"] == 4
            and s["n_retrieved_cumulative"] == 1 and "n_blocked" not in s,
            f"deny-list={s.get('n_denylist_identifiers')} コーパス={s.get('n_corpus_lines')} 行 "
            f"遮断累計={s.get('n_blocked_cumulative')}（期待 4）取得累計={s.get('n_retrieved_cumulative')}（期待 1）")

        # ---- T12 別の実行（新しいプロセス相当）でも累計が引き継がれる ----
        # 試走（2026-10-21）では summary の n_blocked が CLI 実行ごとに 0 から数え直され、
        # エージェントが「遮断 0 件」を累計と取り違えかけた。1.1 はログの行数から数える。
        gate2 = RetrievalGate(DEFAULT_DENYLIST, out_dir=out)
        s2 = gate2.summary()
        rec("T12 新しい実行でも累計（ログの行数）が引き継がれ、この実行分は 0 と区別される",
            s2["n_blocked_cumulative"] == 4 and s2["n_retrieved_cumulative"] == 1
            and s2["n_blocked_this_process"] == 0 and s2["n_recorded_this_process"] == 0,
            f"累計 遮断 {s2['n_blocked_cumulative']}・取得 {s2['n_retrieved_cumulative']} ／ "
            f"この実行 遮断 {s2['n_blocked_this_process']}・取得 {s2['n_recorded_this_process']}")

        # ---- T13 全文取得段：記録が持つ別の識別子でも遮断される（1.1） ----
        # PMCID だけを identifier に渡し、遮断対象の DOI は記録の中にだけある場合
        rec_blocked = {"pmid": "99999992", "pmcid": "PMC0000001", "doi": doi,
                       "title": "記録の DOI だけが遮断リストにある（遮断されるべき）"}
        rec_ok = {"pmid": "99999993", "pmcid": "PMC0000002", "doi": "10.9999/not-in-denylist-2",
                  "title": "無関係（通過すべき）"}
        url_t = "https://www.ebi.ac.uk/europepmc/webservices/rest/{}/fullTextXML"
        b13 = gate2.ingest_fulltext("PMC0000001", url_t.format("PMC0000001"),
                                    caller="test.fetch", record=rec_blocked)
        a13 = gate2.ingest_fulltext("PMC0000002", url_t.format("PMC0000002"),
                                    caller="test.fetch", record=rec_ok)
        s3 = gate2.summary()
        corpus3 = load_corpus(out / "corpus_records.jsonl")
        ft = [r for r in corpus3 if r["_gate"]["stage"] == "fulltext"]
        rec("T13 全文取得段：identifier が無関係でも、記録の DOI が遮断リストにあれば遮断する",
            b13 is False and a13 is True and s3["n_blocked_cumulative"] == 5
            and s3["n_retrieved_cumulative"] == 2 and len(ft) == 1
            and ft[0]["pmid"] == "99999993",
            f"blocked={b13} allowed={a13} 遮断累計={s3['n_blocked_cumulative']}（期待 5） "
            f"取得累計={s3['n_retrieved_cumulative']}（期待 2） 全文段のコーパス {len(ft)} 件")

        # ---- T13b add_to_corpus=False：照合はするがコーパスへは書かない ----
        # 検索段でコーパスに入った記録を後から全文取得するとき（build_L1_corpus.py fetch）に使う
        n_before = len(load_corpus(out / "corpus_records.jsonl"))
        b13b = gate2.ingest_fulltext("PMC0000001", url_t.format("PMC0000001"), caller="test.fetch",
                                     record=rec_blocked, add_to_corpus=False)
        a13b = gate2.ingest_fulltext("PMC0000002", url_t.format("PMC0000002"), caller="test.fetch",
                                     record=rec_ok, add_to_corpus=False)
        s4 = gate2.summary()
        n_after = len(load_corpus(out / "corpus_records.jsonl"))
        rec("T13b add_to_corpus=False でも記録の識別子で遮断し、通過分はコーパスに二重に入らない",
            b13b is False and a13b is True and n_after == n_before
            and s4["n_blocked_cumulative"] == 6 and s4["n_retrieved_cumulative"] == 3,
            f"blocked={b13b} allowed={a13b} コーパス {n_before}→{n_after} 行 "
            f"遮断累計={s4['n_blocked_cumulative']}（期待 6） 取得累計={s4['n_retrieved_cumulative']}（期待 3）")

    # ---- T14 verify-corpus の照合し直し：正常なら 0 件、迂回した混入があれば検出する ----
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "out"
        g = RetrievalGate(DEFAULT_DENYLIST, out_dir=out)
        g.ingest_search([{"pmid": "99999994", "doi": "10.9999/ok"}], caller="test.search")
        clean = denylist_hits(load_corpus(out / "corpus_records.jsonl"), g.flt)
        sneaked = load_corpus(out / "corpus_records.jsonl") + [
            {"pmid": "99999995", "doi": doi, "_gate": {"gate": "retrieval_gate/1.1"}}]   # 証印を偽装した混入
        dirty = denylist_hits(sneaked, g.flt)
        from retrieval_gate import main as gate_main
        import contextlib, io as _io
        with contextlib.redirect_stdout(_io.StringIO()):
            rc = gate_main(["--out-dir", str(out), "verify-corpus"])
        rec("T14 verify-corpus は遮断リストと照合し直す（正常 0 件・証印を偽装した混入を検出）",
            clean == [] and len(dirty) == 1 and dirty[0]["matched_identifier"] == doi and rc == 0,
            f"正常 {len(clean)} 件／偽装 {len(dirty)} 件／CLI の終了コード {rc}")

    n_fail = sum(1 for _, ok, _ in results if not ok)
    print("\n" + "=" * 66)
    print(f"結果: {len(results) - n_fail}/{len(results)} PASS")
    if n_fail:
        print("\n✗ 失敗あり。**遮断は阻止要件（#5=A）であり、この状態で登録してはいけない**")
    else:
        print("\n✓ 全項目 PASS。遮断が検索段・全文取得段の両方で機能し、")
        print("  コーパスへの入口がゲートに一本化されていることを実証した")
    print("=== DONE ===")
    sys.exit(1 if n_fail else 0)


if __name__ == "__main__":
    main()
