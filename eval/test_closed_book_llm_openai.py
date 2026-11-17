#!/usr/bin/env python
"""
test_closed_book_llm_openai.py — closed_book_llm_openai.py のテスト（ネットワークにつながず、作り物の返事だけを使う）

  O1 登録済みのスクリプト closed_book_llm_baseline.py は変わっていない（SHA-256 が登録値 0828134c… のまま）
  O2 OpenAI に送る質問は、登録文 §7-5 ⑪ の逐語の質問と 1 文字も違わない（本番の題材・100 個）
  O3 依頼の本文：答えの形式は登録済みの SCHEMA で strict・effort は指定どおり・OpenAI 側に保存しない（store=false）・鍵は本文に入らない
  O4 返事の読み取り：本文（output_text）だけを集め、推論の項目は無視する／途中で止まった（incomplete）・拒否（refusal）を記録する
  O5 run：記録の 1 行に登録済みの ⑪ と同じ項目（質問・質問の SHA-256・回・top_k）が入る／失敗も 1 行として残る／
      本番の題材は登録 ID なしでは動かない／既にある出力を上書きしない
  O6 score：登録済みのスクリプトの点の付け方（k 位に (101−k)/100、回をまたいで足す）がそのまま使われる

実行:  python eval/test_closed_book_llm_openai.py
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import closed_book_llm_baseline as base  # noqa: E402
import closed_book_llm_openai as oa  # noqa: E402

PASS, FAIL = "✓ PASS", "✗ FAIL"
REGISTERED_BASE_SHA = "0828134c052726db"
REGISTERED_PROMPT = (
    "List the 100 human genes whose products are the most promising therapeutic targets shared by chronic pain and "
    "depression or anxiety, ordered from most to least promising. A shared target is a gene implicated in both chronic "
    "pain and depression or anxiety. Use official HGNC gene symbols only, one symbol per list item, with no duplicates. "
    "Answer from your own knowledge; do not ask for documents."
)


def fake_response(genes, status="completed", reason=None, refusal=False, model="gpt-test-2026-01-01"):
    content = [{"type": "refusal", "refusal": "no"}] if refusal else [{"type": "output_text", "text": json.dumps({"genes": genes})}]
    return {"id": "resp_x", "model": model, "status": status,
            "incomplete_details": ({"reason": reason} if reason else None),
            "output": [{"type": "reasoning", "summary": []}, {"type": "message", "content": content}],
            "usage": {"input_tokens": 90, "output_tokens": 500, "output_tokens_details": {"reasoning_tokens": 300}}}


def args(**kw):
    d = dict(model="gpt-test", topic="decoy", top_k=100, runs=2, effort="high", out_dir="", osf_registration="", append=False)
    d.update(kw)
    return argparse.Namespace(**d)


def main() -> None:
    results = []

    def rec(name, ok, detail=""):
        results.append(ok)
        print(f"{PASS if ok else FAIL}  {name}" + (f"  — {detail}" if detail else ""))

    # O1
    sha = hashlib.sha256((HERE / "closed_book_llm_baseline.py").read_bytes()).hexdigest()
    rec("O1 登録済みのスクリプトは変わっていない", sha.startswith(REGISTERED_BASE_SHA), sha[:16])

    # O2
    p = base.build_prompt("main", 100)
    rec("O2 質問は登録文の逐語と一致", p == REGISTERED_PROMPT)

    # O3
    body = oa.build_body("gpt-test", p, "high")
    fmt = body["text"]["format"]
    ok3 = (fmt["type"] == "json_schema" and fmt["strict"] is True and fmt["schema"] == base.SCHEMA
           and body["reasoning"] == {"effort": "high"} and body["store"] is False
           and body["input"] == [{"role": "user", "content": p}] and "key" not in json.dumps(body).lower())
    rec("O3 依頼の本文（形式・effort・保存しない・鍵なし）", ok3)

    # O4
    a = oa.parse_response(fake_response(["A", "B"]))
    b = oa.parse_response(fake_response(["A"], status="incomplete", reason="max_output_tokens"))
    c = oa.parse_response(fake_response([], refusal=True))
    ok4 = (json.loads(a["text"]) == {"genes": ["A", "B"]} and a["stop_reason"] == "completed" and a["model_returned"] == "gpt-test-2026-01-01"
           and a["usage"]["reasoning_tokens"] == 300 and b["stop_reason"] == "incomplete:max_output_tokens"
           and c["stop_reason"] == "refusal" and c["text"] == "")
    rec("O4 返事の読み取り（本文・途中停止・拒否）", ok4)

    with tempfile.TemporaryDirectory() as td:
        # O5
        calls = {"n": 0}

        def ask(model, prompt, effort):
            calls["n"] += 1
            if calls["n"] == 2:
                raise RuntimeError("HTTP 500: boom")
            r = oa.parse_response(fake_response(["GENEA", "GENEB"]))
            r["seconds"] = 0.0
            return r

        rc = oa.cmd_run(args(out_dir=td), ask=ask)
        out = Path(td) / "raw_openai_gpt-test_decoy.jsonl"
        recs = [json.loads(l) for l in out.read_text(encoding="utf-8").splitlines()]
        keys_ok = all(k in recs[0] for k in ("run", "prompt", "prompt_sha256", "top_k", "topic", "model_returned", "effort"))
        ok5 = (rc == 0 and len(recs) == 2 and recs[0]["parse_ok"] is True and recs[1]["parse_ok"] is False
               and "error" in recs[1] and keys_ok and recs[0]["prompt_sha256"] == base.sha256_text(base.build_prompt("decoy", 100)))
        rc_main = oa.cmd_run(args(out_dir=td, topic="main"), ask=ask)
        rc_again = oa.cmd_run(args(out_dir=td), ask=ask)
        rec("O5 run（記録の項目・失敗の行・本番の題材の鍵・上書きしない）", ok5 and rc_main == 2 and rc_again == 2)

        # O6
        uni = Path(td) / "uni.txt"; uni.write_text("GENEA\nGENEB\nGENEC\n", encoding="utf-8")
        ali = Path(td) / "alias.tsv"; ali.write_text("alias\tofficial\n", encoding="utf-8")
        rank = Path(td) / "rank.csv"
        oa.main(["score", "--raw", str(out), "--out", str(rank), "--universe", str(uni), "--alias", str(ali)])
        sc = dict(l.split(",") for l in rank.read_text(encoding="utf-8").splitlines()[1:])
        ok6 = abs(float(sc["GENEA"]) - 1.0) < 1e-12 and abs(float(sc["GENEB"]) - 0.99) < 1e-12 and float(sc["GENEC"]) == 0.0
        rec("O6 score は登録済みの点の付け方（1 回だけ解析できた → 1.00・0.99・0）", ok6)

    n = sum(results)
    print(f"\n{n}/{len(results)} PASS")
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
