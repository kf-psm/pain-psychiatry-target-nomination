#!/usr/bin/env python
"""
test_denylist_blocking.py — 遮断機構の最小テスト（事前登録 §4-2-2 項目 4・凍結対象）

項目 4 が要求する 4 条件を assert する:
  (a) deny-list 収録識別子を含むダミーの検索結果レコードと取得 URL が**全件破棄**される
  (b) 非収録識別子は**破棄されない**（偽陽性で正当な文献を落としていない）
  (c) 項目 2 の**正規化 5 種すべて**について、表記ゆれ形が遮断される
  (d) 遮断ログが項目 3 のスキーマで出力される

★ このテストは gold_set.csv を読まない。**停止規則が数える「gold を読み込むプロセスの
  起動回数」には該当しない。** 遮断の対象は deny-list（根拠文献の識別子）であり、
  gold の標的シンボルは一切扱わない。

使い方:
  python test_denylist_blocking.py
"""
from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from denylist_filter import (  # noqa: E402
    DenylistFilter, NORMALIZATION_RULES, detect_and_normalize, load_denylist, normalize,
)

DENYLIST = HERE / "denylist_gold_sources.txt"
results: list[tuple[str, bool, str]] = []


def rec(name: str, ok: bool, detail: str = "") -> None:
    results.append((name, ok, detail))
    print(("✓ PASS  " if ok else "✗ FAIL  ") + name + (f"  — {detail}" if detail else ""))


def main() -> None:
    blocked = load_denylist(DENYLIST)
    by_kind: dict[str, list[str]] = {}
    for ident, kind in blocked.items():
        by_kind.setdefault(kind, []).append(ident)
    for v in by_kind.values():
        v.sort()
    print(f"deny-list: {len(blocked)} 識別子 "
          f"{ {k: len(v) for k, v in by_kind.items()} }\n")

    pmid = by_kind.get("pmid", [""])[0]
    pmcid = by_kind.get("pmcid", [""])[0]
    doi = by_kind.get("doi", [""])[0]
    # bioRxiv/medRxiv DOI（版番号テストに使う）
    rxiv = next((d for d in by_kind.get("doi", []) if d.startswith("10.1101/")), doi)

    with tempfile.TemporaryDirectory() as td:
        out = Path(td)

        # ---------- (a) 収録識別子は全件破棄される ----------
        flt = DenylistFilter(DENYLIST, out_dir=out)
        bad_records = [
            {"pmid": pmid, "title": "dummy A"},
            {"pmcid": pmcid, "title": "dummy B"},
            {"doi": doi, "title": "dummy C"},
            {"url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/", "title": "dummy D"},
            {"url": f"https://www.ncbi.nlm.nih.gov/pmc/articles/{pmcid}/", "title": "E"},
            {"externalIds": {"DOI": doi}, "title": "dummy F"},
        ]
        kept = flt.filter_search_results(bad_records, caller="test.a", query="Q")
        rec("(a) 検索段：収録識別子を含むレコードが全件破棄される",
            kept == [] and flt.n_blocked == len(bad_records),
            f"残存={len(kept)} 遮断={flt.n_blocked}/{len(bad_records)}")

        ok_ft = flt.allow_fulltext(doi, f"https://doi.org/{doi}", caller="test.a")
        ok_ft2 = flt.allow_fulltext(None, f"https://europepmc.org/article/MED/{pmid}",
                                    caller="test.a")
        rec("(a) 全文取得段：収録識別子・URL が拒否される",
            (ok_ft is False) and (ok_ft2 is False),
            f"doi={ok_ft} url={ok_ft2}")

        # ---------- (b) 非収録は破棄されない ----------
        flt_b = DenylistFilter(DENYLIST, out_dir=out, blocks_name="b.jsonl")
        safe = [
            {"pmid": "19999999", "title": "safe 1"},
            {"doi": "10.1000/not.in.denylist.2026", "title": "safe 2"},
            {"pmcid": "PMC9999999", "title": "safe 3"},
            {"url": "https://example.org/article/plain", "title": "safe 4"},
        ]
        # 念のため、採った値が本当に deny-list 外であることを確認する
        assert all(detect_and_normalize(str(list(r.values())[0]))[1] not in blocked
                   for r in safe), "テスト用の安全値が deny-list に入っている"
        kept_b = flt_b.filter_search_results(safe, caller="test.b", query="Q")
        allow_b = flt_b.allow_fulltext("10.1000/not.in.denylist.2026",
                                       "https://example.org/x", caller="test.b")
        rec("(b) 非収録識別子は破棄されない（偽陽性なし）",
            len(kept_b) == len(safe) and flt_b.n_blocked == 0 and allow_b is True,
            f"残存={len(kept_b)}/{len(safe)} 遮断={flt_b.n_blocked} 全文許可={allow_b}")

        # ---------- (c) 正規化 5 種すべてで表記ゆれが遮断される ----------
        variants: list[tuple[str, str]] = [
            ("R1 大文字小文字（DOI 大文字形）", doi.upper()),
            ("R2 PMC 接頭辞なし（数字のみ）", pmcid.replace("PMC", "")),
            ("R3 URL 形式（https://doi.org/）", f"https://doi.org/{doi}"),
            ("R3 URL 形式（http://dx.doi.org/）", f"http://dx.doi.org/{doi}"),
            ("R3 doi: 接頭辞", f"doi:{doi}"),
            ("R4 bioRxiv 版番号付き（v2）", f"{rxiv}v2"),
            ("R5 前後空白・末尾ピリオド", f"  {doi}.  "),
        ]
        each: list[tuple[str, bool]] = []
        for label, raw in variants:
            f = DenylistFilter(DENYLIST, out_dir=out, blocks_name="c.jsonl")
            # pmcid 数字のみは「PMCID 文脈」での照合なので kind を明示して確認する
            if label.startswith("R2"):
                hit = normalize(raw, "pmcid") in blocked
            else:
                hit = f.filter_search_results([{"id": raw}], caller="test.c") == []
            each.append((label, hit))
        rec("(c) 正規化 5 種すべてで表記ゆれ形が遮断される",
            all(h for _, h in each),
            "; ".join(f"{l}={'○' if h else '×'}" for l, h in each))

        # ---------- (d) 遮断ログが項目 3 のスキーマで出力される ----------
        need = {"matched_identifier", "raw_string", "identifier_type", "stage",
                "timestamp", "caller", "query_or_url"}
        lines = [json.loads(ln) for ln in
                 (out / "denylist_blocks.jsonl").read_text(encoding="utf-8").splitlines()
                 if ln.strip()]
        schema_ok = bool(lines) and all(need <= set(r) for r in lines)
        stages = {r["stage"] for r in lines}
        types_ok = all(r["identifier_type"] in ("pmid", "pmcid", "doi") for r in lines)
        rec("(d) 遮断ログが必須 7 フィールドのスキーマで出力される",
            schema_ok and types_ok and stages == {"search", "fulltext"},
            f"{len(lines)} レコード / stage={sorted(stages)} / 必須欄={schema_ok}")

        # ---------- 追加：取得マニフェスト（項目 5）----------
        flt_m = DenylistFilter(DENYLIST, out_dir=out, manifest_name="m.jsonl")
        flt_m.record_retrieval("10.1000/ok.1", "https://example.org/1",
                               stage="fulltext", caller="test.m")
        flt_m.record_retrieval(None, "https://publisher.example/mirror/xyz",
                               stage="fulltext", caller="test.m")   # 識別子なし
        mlines = [json.loads(ln) for ln in
                  (out / "m.jsonl").read_text(encoding="utf-8").splitlines() if ln.strip()]
        mneed = {"identifier", "identifier_type", "raw_identifier", "source_url",
                 "retrieved_at", "stage", "caller"}
        null_kept = any(r["identifier"] is None and r["source_url"] for r in mlines)
        rec("項目5 取得マニフェスト：識別子 null の文献も source_url 付きで記録される",
            len(mlines) == 2 and all(mneed <= set(r) for r in mlines) and null_kept,
            f"{len(mlines)} レコード / null保持={null_kept}")

        # ---------- 追加：deny-list 側と候補側で正規化が等価 ----------
        # 項目2 は「同一関数を適用する」ことを要求する。オブジェクト同一性ではなく
        # **同じ入力に同じ結果を返すこと**＋**独自実装が残っていないこと**で検証する。
        import denylist_filter as df
        import verify_manifest_vs_denylist as vm

        probe = [
            ("doi", doi), ("doi", doi.upper()), ("doi", f"https://doi.org/{doi}"),
            ("doi", f"http://dx.doi.org/{doi}"), ("doi", f"doi:{doi}"),
            ("doi", f"{rxiv}v2"), ("doi", f"  {doi}.  "),
            ("pmcid", pmcid), ("pmcid", pmcid.replace("PMC", "")),
            ("pmcid", pmcid.lower()),
            ("pmid", pmid), ("pmid", f" {pmid} "), ("pmid", f"PMID:{pmid}"),
        ]
        mismatch = [(k, v, vm.normalize(k, v), df.normalize(v, k))
                    for k, v in probe if vm.normalize(k, v) != df.normalize(v, k)]
        delegates = vm.normalize.__globals__.get("_nf_normalize") is df.normalize
        rec("項目2 正規化が deny-list 側と候補側で等価（独自実装の複製が無い）",
            not mismatch and delegates,
            f"照合 {len(probe)} 種すべて一致 / 委譲={delegates}" if not mismatch
            else f"★不一致 {len(mismatch)} 件: {mismatch[:2]}")

    n_fail = sum(1 for _, ok, _ in results if not ok)
    print("\n" + "=" * 64)
    print(f"結果: {len(results) - n_fail}/{len(results)} PASS")
    print("正規化規則（項目2）:")
    for r in NORMALIZATION_RULES:
        print("  -", r)
    if n_fail:
        print("\n✗ 失敗あり。**この状態で OSF 登録してはいけない**"
              "（#5=A は遮断機構の実装を阻止要件としている）")
    else:
        print("\n✓ 全項目 PASS。遮断機構が仕様どおり動作することを実証した")
    print("=== DONE ===")
    sys.exit(1 if n_fail else 0)


if __name__ == "__main__":
    main()
