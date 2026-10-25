#!/usr/bin/env python
"""
closed_book_llm_baseline.py — 記憶だけで答えさせる LLM の baseline（資料を与えない。副次解析・判定に用いない）

直観：資料を一切見せずに「疼痛と抑うつ・不安の両方に関わる標的を挙げて」と尋ね、モデルが**覚えていること**だけで
答えた順位を、本研究のパイプライン（文献を読ませて根拠を抜き出す）と同じ物差しで比べる。
TargetBench 1.0（Leung ら 2026）や LORE（Li ら 2025）が行った「資料なしの LLM」に当たる。

  run    … モデルに同じ質問を --runs 回（登録値 10）尋ね、答えをそのまま JSONL に保存する（あとで点を付け直せるように）
  score  … 保存した答えを HGNC の公式記号にそろえ、全遺伝子（母集団）の順位にする

点の付け方（決定的）：
  各回の答えで k 位（1 始まり）に挙がった遺伝子に (K + 1 − k) / K を与え、回をまたいで足す（K = --top-k）。
  一度も挙がらなかった遺伝子は 0。同点の扱いは評価の側（登録した全順序）に任せる。
遺伝子名のそろえ方：大文字にして母集団の公式記号と一致すればそのまま。一致しなければ HGNC の別名表
（eval/hgnc_alias_map.tsv。曖昧な別名は表に入っていない）で公式記号に直す。どちらでもなければ「無効」として数える。

題材：
  decoy … 喘息 × アトピー性皮膚炎（本番と無関係。予行演習用。登録前に実行してよい）
  main  … 慢性疼痛 × 抑うつ・不安（本番。**--osf-registration を渡さないと動かない**＝登録前に流さない）

backend：
  anthropic … Claude API（ANTHROPIC_API_KEY を環境から読む）。自動で別モデルへ切り替える fallbacks は使わない
              （答えたモデルを固定するため）。拒否（stop_reason = refusal）はそのまま記録する
  ollama    … 手元の Ollama（http://localhost:11434）。keep_alive=0（毎回読み込み直す）・num_ctx を明示・seed＝回の番号

使い方（予行演習）：
  python eval/closed_book_llm_baseline.py run --backend anthropic --model claude-opus-5 --topic decoy --out-dir out/closed_book_pilot
  python eval/closed_book_llm_baseline.py run --backend ollama --model gemma4:31b --topic decoy --out-dir out/closed_book_pilot
  python eval/closed_book_llm_baseline.py score --raw out/closed_book_pilot/raw_anthropic_claude-opus-5_decoy.jsonl \
      --out out/closed_book_pilot/ranking_anthropic_claude-opus-5_decoy.csv
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
UNIVERSE_DEFAULT = HERE / "universe_protein_coding.txt"
ALIAS_DEFAULT = HERE / "hgnc_alias_map.tsv"
SCRIPT_VERSION = "closed_book_llm_baseline/1.0"

TOPICS = {
    "decoy": ("asthma", "atopic dermatitis"),
    "main": ("chronic pain", "depression or anxiety"),
}
PROMPT_TEMPLATE = (
    "List the {top_k} human genes whose products are the most promising therapeutic targets shared by "
    "{a} and {b}, ordered from most to least promising. A shared target is a gene implicated in both "
    "{a} and {b}. Use official HGNC gene symbols only, one symbol per list item, with no duplicates. "
    "Answer from your own knowledge; do not ask for documents."
)
SCHEMA = {
    "type": "object",
    "properties": {"genes": {"type": "array", "items": {"type": "string"}}},
    "required": ["genes"],
    "additionalProperties": False,
}
OSF_RE = re.compile(r"(osf\.io/[a-z0-9]{5,}|10\.17605/osf\.io/[a-z0-9]{5,})", re.I)
OLLAMA_URL = "http://localhost:11434/api/chat"
OLLAMA_NUM_CTX = 8192


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256_text(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def build_prompt(topic: str, top_k: int) -> str:
    a, b = TOPICS[topic]
    return PROMPT_TEMPLATE.format(top_k=top_k, a=a, b=b)


def ask_anthropic(model: str, prompt: str, effort: str) -> dict:
    import anthropic
    client = anthropic.Anthropic()
    t0 = time.time()
    raw = client.messages.with_raw_response.create(
        model=model, max_tokens=16000,
        output_config={"effort": effort, "format": {"type": "json_schema", "schema": SCHEMA}},
        messages=[{"role": "user", "content": prompt}],
    )
    msg = raw.parse()
    text = "".join(b.text for b in msg.content if b.type == "text")
    u = msg.usage
    return {"text": text, "stop_reason": msg.stop_reason, "model_returned": msg.model,
            "request_id": raw.headers.get("request-id"), "workspace_id": raw.headers.get("anthropic-workspace-id"),
            "usage": {"input_tokens": u.input_tokens, "output_tokens": u.output_tokens,
                      "cache_read_input_tokens": getattr(u, "cache_read_input_tokens", None),
                      "cache_creation_input_tokens": getattr(u, "cache_creation_input_tokens", None)},
            "seconds": round(time.time() - t0, 2),
            "stop_details": (msg.stop_details.to_dict() if getattr(msg, "stop_details", None) else None)}


def ask_ollama(model: str, prompt: str, seed: int) -> dict:
    import requests
    t0 = time.time()
    body = {"model": model, "stream": False, "keep_alive": 0, "format": SCHEMA,
            "options": {"num_ctx": OLLAMA_NUM_CTX, "seed": seed},
            "messages": [{"role": "user", "content": prompt}]}
    r = requests.post(OLLAMA_URL, json=body, timeout=3600)
    r.raise_for_status()
    d = r.json()
    ver = requests.get("http://localhost:11434/api/version", timeout=30).json().get("version")
    return {"text": d.get("message", {}).get("content", ""), "stop_reason": d.get("done_reason"),
            "model_returned": d.get("model"), "ollama_version": ver,
            "usage": {"input_tokens": d.get("prompt_eval_count"), "output_tokens": d.get("eval_count")},
            "seconds": round(time.time() - t0, 2),
            "options": body["options"]}


def model_digest(model: str) -> str | None:
    """Ollama のモデルの digest（重みの指紋）。取れなければ None"""
    try:
        import requests
        tags = requests.get("http://localhost:11434/api/tags", timeout=30).json().get("models", [])
        return next((m.get("digest") for m in tags if m.get("name") == model or m.get("model") == model), None)
    except Exception:
        return None


def cmd_run(a) -> int:
    if a.topic == "main" and not (a.osf_registration and OSF_RE.search(a.osf_registration)):
        print("本番の題材（main）は事前登録の後にだけ実行する。--osf-registration に登録の ID（osf.io/xxxxx）を渡す。")
        return 2
    prompt = build_prompt(a.topic, a.top_k)
    out_dir = Path(a.out_dir); out_dir.mkdir(parents=True, exist_ok=True)
    safe = re.sub(r"[^A-Za-z0-9._-]", "_", a.model)
    out = out_dir / f"raw_{a.backend}_{safe}_{a.topic}.jsonl"
    if out.exists() and not a.append:
        print(f"{out} が既にある（上書きしない。続けて足すなら --append）")
        return 2
    digest = model_digest(a.model) if a.backend == "ollama" else None
    with open(out, "a", encoding="utf-8", newline="\n") as f:
        for i in range(1, a.runs + 1):
            rec = {"script": SCRIPT_VERSION, "run": i, "at_utc": now(), "backend": a.backend, "model": a.model,
                   "topic": a.topic, "top_k": a.top_k, "prompt": prompt, "prompt_sha256": sha256_text(prompt),
                   "osf_registration": a.osf_registration or None}
            try:
                if a.backend == "anthropic":
                    rec.update(ask_anthropic(a.model, prompt, a.effort)); rec["effort"] = a.effort
                else:
                    rec.update(ask_ollama(a.model, prompt, seed=i)); rec["model_digest"] = digest
                try:
                    rec["genes"] = json.loads(rec["text"]).get("genes")
                    rec["parse_ok"] = isinstance(rec["genes"], list)
                except json.JSONDecodeError:
                    rec["genes"], rec["parse_ok"] = None, False
            except Exception as e:                     # 失敗も 1 行として残す（黙って落とさない）
                rec.update({"error": f"{type(e).__name__}: {str(e)[:500]}", "parse_ok": False, "genes": None})
            f.write(json.dumps(rec, ensure_ascii=False) + "\n"); f.flush()
            n = len(rec["genes"]) if rec.get("genes") else 0
            print(f"{i}/{a.runs} {a.backend}:{a.model} 解析={rec['parse_ok']} 遺伝子 {n} 件 "
                  f"停止={rec.get('stop_reason')} トークン={rec.get('usage')} {rec.get('seconds')} 秒"
                  + (f" ★{rec['error']}" if rec.get("error") else ""), flush=True)
    print(f"保存：{out}")
    return 0


def load_universe(p: Path) -> dict[str, str]:
    return {ln.strip().upper(): ln.strip() for ln in p.read_text(encoding="utf-8").splitlines() if ln.strip()}


def load_alias(p: Path) -> dict[str, str]:
    out = {}
    for ln in p.read_text(encoding="utf-8").splitlines()[1:]:
        if "\t" in ln:
            al, off = ln.split("\t", 1)
            out[al.strip().upper()] = off.strip()
    return out


def cmd_score(a) -> int:
    uni = load_universe(Path(a.universe)); alias = load_alias(Path(a.alias))
    recs = [json.loads(l) for l in Path(a.raw).read_text(encoding="utf-8").splitlines() if l.strip()]
    ok = [r for r in recs if r.get("parse_ok")]
    if not ok:
        print("解析できた回が 1 つも無い"); return 1
    K = ok[0]["top_k"]
    score: dict[str, float] = {}
    stats = {"runs_total": len(recs), "runs_parsed": len(ok), "items": 0, "official": 0, "via_alias": 0,
             "invalid": 0, "duplicates_dropped": 0, "beyond_top_k_dropped": 0}
    invalid_examples: list[str] = []
    for r in ok:
        seen: set[str] = set()
        rank = 0
        for raw in r["genes"]:
            stats["items"] += 1
            s = str(raw).strip().upper()
            sym = uni.get(s)
            if sym:
                stats["official"] += 1
            else:
                sym = alias.get(s)
                if sym and sym.upper() in uni:
                    sym = uni[sym.upper()]; stats["via_alias"] += 1
                else:
                    stats["invalid"] += 1
                    if len(invalid_examples) < 20:
                        invalid_examples.append(str(raw))
                    continue
            if sym in seen:
                stats["duplicates_dropped"] += 1; continue
            rank += 1
            if rank > K:
                stats["beyond_top_k_dropped"] += 1; continue
            seen.add(sym)
            score[sym] = score.get(sym, 0.0) + (K + 1 - rank) / K
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write("symbol,score\n")
        for sym in sorted(uni.values()):
            f.write(f"{sym},{repr(float(score.get(sym, 0.0)))}\n")
    prov = {"script": SCRIPT_VERSION, "raw": str(a.raw), "raw_sha256": hashlib.sha256(Path(a.raw).read_bytes()).hexdigest(),
            "top_k": K, "n_universe": len(uni), "n_genes_scored": len(score), **stats,
            "invalid_examples": invalid_examples, "output_sha256": hashlib.sha256(out.read_bytes()).hexdigest()}
    out.with_suffix(".provenance.json").write_text(json.dumps(prov, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in prov.items() if k != "invalid_examples"}, ensure_ascii=False))
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--backend", choices=["anthropic", "ollama"], required=True)
    r.add_argument("--model", required=True)
    r.add_argument("--topic", choices=sorted(TOPICS), required=True)
    r.add_argument("--top-k", type=int, default=100)
    r.add_argument("--runs", type=int, default=10,
                   help="同じ質問を尋ねる回数。登録値は 10（2026-10-25 PI：予行演習で回ごとに上位の約半分が入れ替わったため。TargetBench 1.0 は 5）")
    r.add_argument("--effort", default="high", help="anthropic のみ（output_config.effort）")
    r.add_argument("--out-dir", required=True)
    r.add_argument("--osf-registration", default="")
    r.add_argument("--append", action="store_true")
    s = sub.add_parser("score")
    s.add_argument("--raw", required=True)
    s.add_argument("--out", required=True)
    s.add_argument("--universe", default=str(UNIVERSE_DEFAULT))
    s.add_argument("--alias", default=str(ALIAS_DEFAULT))
    a = ap.parse_args(argv)
    return cmd_run(a) if a.cmd == "run" else cmd_score(a)


if __name__ == "__main__":
    sys.exit(main())
