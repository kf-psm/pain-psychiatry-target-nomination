#!/usr/bin/env python
"""
closed_book_llm_openai.py — 記憶だけで答えさせる LLM の比較（§7-5 ⑪）を、Anthropic 以外のモデル（OpenAI）で行う追加の腕

直観：登録済みの ⑪（Claude Opus 5 に資料なしで同じ質問を 10 回）と**まったく同じ質問・同じ回数・同じ点の付け方**で、
別の会社のモデルにも尋ねる。「資金提供元のモデルだけが正解を知っていた」のではないかという疑いに答えるため
（2026-11-17 PI 決定・vault `_前提.md` 確定リスト #59。評価の結果を見た後に足した探索的な解析で、成功の判定には使わない）。

登録済みのスクリプト `eval/closed_book_llm_baseline.py`（SHA-256 0828134c…）は**変更しない**。
質問文（build_prompt）・答えの形式（SCHEMA）・記録の形・点の付け方（cmd_score）はそこから読み込んで使い、
ここでは OpenAI への問い合わせ（Responses API）だけを足す。Gemma 4 31B は登録済みのスクリプトの ollama の経路で動かす。

  run    … 同じ質問を --runs 回（登録値 10）尋ね、答えをそのまま JSONL に保存する
  score  … 登録済みのスクリプトの score をそのまま呼ぶ（HGNC の公式記号にそろえ、全遺伝子の順位にする）

API の鍵：環境変数 OPENAI_API_KEY、無ければ ~/.config/openai/api_key（権限 600 のファイル）から読む。鍵は記録に書かない。
SDK は使わず requests で REST を直接呼ぶ（解析環境に新しいパッケージを入れないため）。

使い方（予行演習＝本番と無関係な題材。登録前に流してよい）：
  python eval/closed_book_llm_openai.py run --model <モデルID> --topic decoy --out-dir out/closed_book_openai_pilot --runs 2
  python eval/closed_book_llm_openai.py score --raw out/closed_book_openai_pilot/raw_openai_<モデルID>_decoy.jsonl \\
      --out out/closed_book_openai_pilot/ranking_openai_<モデルID>_decoy.csv
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import closed_book_llm_baseline as base  # noqa: E402  登録済み（変更しない）

SCRIPT_VERSION = "closed_book_llm_openai/1.0"
OPENAI_URL = "https://api.openai.com/v1/responses"
KEY_FILE = Path.home() / ".config" / "openai" / "api_key"
MAX_OUTPUT_TOKENS = 64000


def api_key() -> str:
    k = os.environ.get("OPENAI_API_KEY", "").strip()
    if not k and KEY_FILE.exists():
        k = KEY_FILE.read_text(encoding="utf-8").strip()
    if not k:
        raise SystemExit(f"OpenAI の API の鍵が無い（環境変数 OPENAI_API_KEY か {KEY_FILE}）")
    return k


def build_body(model: str, prompt: str, effort: str) -> dict:
    """Responses API への依頼の本文。答えの形式は登録済みの SCHEMA に固定する（strict）"""
    return {
        "model": model,
        "input": [{"role": "user", "content": prompt}],
        "reasoning": {"effort": effort},
        "text": {"format": {"type": "json_schema", "name": "gene_list", "schema": base.SCHEMA, "strict": True}},
        "max_output_tokens": MAX_OUTPUT_TOKENS,
        "store": False,                       # OpenAI 側に会話を保存しない
    }


def parse_response(d: dict) -> dict:
    """Responses API の返事から、本文・止まった理由・答えたモデル・トークン数を取り出す"""
    texts, refusals = [], []
    for item in d.get("output") or []:
        if item.get("type") != "message":
            continue
        for c in item.get("content") or []:
            if c.get("type") == "output_text":
                texts.append(c.get("text", ""))
            elif c.get("type") == "refusal":
                refusals.append(c.get("refusal", ""))
    status = d.get("status")
    inc = (d.get("incomplete_details") or {}).get("reason")
    u = d.get("usage") or {}
    return {
        "text": "".join(texts),
        "stop_reason": "refusal" if refusals and not texts else (f"incomplete:{inc}" if status == "incomplete" else status),
        "refusal": "".join(refusals) or None,
        "model_returned": d.get("model"),
        "response_id": d.get("id"),
        "usage": {"input_tokens": u.get("input_tokens"), "output_tokens": u.get("output_tokens"),
                  "reasoning_tokens": (u.get("output_tokens_details") or {}).get("reasoning_tokens")},
    }


def ask_openai(model: str, prompt: str, effort: str, post=None) -> dict:
    if post is None:
        import requests
        post = requests.post
    t0 = time.time()
    r = post(OPENAI_URL, headers={"Authorization": f"Bearer {api_key()}", "Content-Type": "application/json"},
             json=build_body(model, prompt, effort), timeout=3600)
    if getattr(r, "status_code", 200) >= 400:
        raise RuntimeError(f"HTTP {r.status_code}: {r.text[:500]}")
    d = r.json()
    out = parse_response(d)
    out["request_id"] = (getattr(r, "headers", {}) or {}).get("x-request-id")
    out["seconds"] = round(time.time() - t0, 2)
    return out


def cmd_run(a, ask=ask_openai) -> int:
    if a.topic == "main" and not (a.osf_registration and base.OSF_RE.search(a.osf_registration)):
        print("本番の題材（main）は追記登録の後にだけ実行する。--osf-registration に登録の ID（osf.io/xxxxx）を渡す。")
        return 2
    prompt = base.build_prompt(a.topic, a.top_k)
    out_dir = Path(a.out_dir); out_dir.mkdir(parents=True, exist_ok=True)
    safe = re.sub(r"[^A-Za-z0-9._-]", "_", a.model)
    out = out_dir / f"raw_openai_{safe}_{a.topic}.jsonl"
    if out.exists() and not a.append:
        print(f"{out} が既にある（上書きしない。続けて足すなら --append）")
        return 2
    with open(out, "a", encoding="utf-8", newline="\n") as f:
        for i in range(1, a.runs + 1):
            rec = {"script": SCRIPT_VERSION, "base_script": base.SCRIPT_VERSION, "run": i, "at_utc": base.now(),
                   "backend": "openai", "model": a.model, "topic": a.topic, "top_k": a.top_k, "prompt": prompt,
                   "prompt_sha256": base.sha256_text(prompt), "osf_registration": a.osf_registration or None,
                   "effort": a.effort}
            try:
                rec.update(ask(a.model, prompt, a.effort))
                try:
                    rec["genes"] = json.loads(rec["text"]).get("genes")
                    rec["parse_ok"] = isinstance(rec["genes"], list)
                except (json.JSONDecodeError, AttributeError):
                    rec["genes"], rec["parse_ok"] = None, False
            except Exception as e:                     # 失敗も 1 行として残す（黙って落とさない）
                rec.update({"error": f"{type(e).__name__}: {str(e)[:500]}", "parse_ok": False, "genes": None})
            f.write(json.dumps(rec, ensure_ascii=False) + "\n"); f.flush()
            n = len(rec["genes"]) if rec.get("genes") else 0
            print(f"{i}/{a.runs} openai:{a.model} 解析={rec['parse_ok']} 遺伝子 {n} 件 停止={rec.get('stop_reason')} "
                  f"答えたモデル={rec.get('model_returned')} トークン={rec.get('usage')} {rec.get('seconds')} 秒"
                  + (f" ★{rec['error']}" if rec.get("error") else ""), flush=True)
    print(f"保存：{out}")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--model", required=True, help="OpenAI のモデル ID（日付つきの版の ID を推奨）")
    r.add_argument("--topic", choices=sorted(base.TOPICS), required=True)
    r.add_argument("--top-k", type=int, default=100)
    r.add_argument("--runs", type=int, default=10, help="登録済みの ⑪ と同じ 10")
    r.add_argument("--effort", default="high", help="reasoning.effort（⑪ の Claude の effort high に合わせる）")
    r.add_argument("--out-dir", required=True)
    r.add_argument("--osf-registration", default="")
    r.add_argument("--append", action="store_true")
    s = sub.add_parser("score")
    s.add_argument("--raw", required=True)
    s.add_argument("--out", required=True)
    s.add_argument("--universe", default=str(base.UNIVERSE_DEFAULT))
    s.add_argument("--alias", default=str(base.ALIAS_DEFAULT))
    a = ap.parse_args(argv)
    return cmd_run(a) if a.cmd == "run" else base.cmd_score(a)


if __name__ == "__main__":
    sys.exit(main())
