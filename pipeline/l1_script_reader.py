#!/usr/bin/env python
"""
l1_script_reader.py — 文献層（L1）の「読み手」と「確認役」をスクリプトで動かす（副次解析：抜き出し係の比較）

なぜ要るか（2026-10-25 PI 確定）：
  本番の文献層は Claude Science のエージェントが読む。抜き出し係の比較では、同じ文献・同じ指示文・同じ採点のまま
  ①本番（Claude Science 上の Claude） ②このスクリプトで動かす Claude ③このスクリプトで動かす手元の LLM
  の 3 本を比べる。①と②の差で「動かす環境の違い」、②と③の差で「モデルの違い」を切り分ける。
  目的は、外部に送れない文書を扱う場面へ同じ方式を移せるかの実行可能性の確認（プライバシー保護の効果は評価しない）。

本番との対応：
  - 指示文：Claude Science に貼った Project Instructions を --instructions のファイルから一字一句そのまま system に渡す
  - 作業：運用手順書 §6-3 の手順 a〜d を、1 報ごとに 3 回の呼び出しに分けたもの
      a 選別（抄録 → 決まらなければ本文）  b 抜き出し（読み手）  c 確認役（critic）の判定
  - 出力：本番と同じ列の L1_screening.csv・L1_claims.csv（--in-dir の中）。点数は layer_L1_literature.py の
    check・score をそのまま使う（このスクリプトは点を付けない）
  - 読む順番：L1_reading_order.csv の先頭から。順番を飛ばさない。途中で止まったら、次に実行したとき続きから

スクリプトだけの規則（本番のエージェントは照合が通るまで自分で書き直すが、スクリプトでは機械的に決める）：
  - 確認役が accept した所見の引用が本文に見つからなければ（本番と同じ照合 quote_in_text）、1 回だけ引用し直しを頼む。
    それでも見つからなければ verdict を reject にし、reason に「スクリプトの規則」と書く（行は捨てない）
  - 選別の 3 条件と eligible の関係、本文が取れない論文は不適格、は本番の check と同じ規則で機械的に決める
  - 呼び出しの失敗（API の失敗・拒否・形式の崩れ・ローカル LLM の繰り返しによる打ち切り）は --retries 回まで繰り返す
    （ollama は回ごとに seed を 1 つずつ変える）。最後まで失敗したとき：選別なら止める。抜き出しなら所見 0 件、
    確認役ならすべて reject として先へ進み、失敗した論文と段階を script_reader_failures.jsonl に残して報告する
    （失敗した論文の数そのものが、実行可能性の指標になる。本番のエージェントの「飛ばさない」規則とは違う）

backend：
  anthropic … Claude API（ANTHROPIC_API_KEY を環境から読む）。モデルを固定するため fallbacks は使わない
              --batch で Message Batches API（料金は半額）。依頼の中身は同期と同じ関数（params）が作り、
              1 報ごとの手順も同期と同じ paper_flow を通る。違うのは送り方だけ
              （同期：1 回ずつ送る／Batch：全論文の「次の呼び出し」を波ごとに 1 つの batch にまとめる）
  ollama    … 手元の Ollama。num_ctx を明示（本文を切り捨てない）・keep_alive=0（毎回読み込み直す＝再現性のため）・seed 固定

Batch の注意：
  - 送った batch の ID と結果は <in-dir>/script_reader_batch/ に、受け取った時点で書く。途中で止まったら、
    **同じ引数のまま**再実行する（同じ依頼なら前回の batch を使い直す＝二重に払わない）。--max-papers を変えると別の依頼になる
  - L1_screening.csv・L1_claims.csv は全論文が終わってから、読む順番どおりに書く
  - 同期と Batch が同じ応答から同じ出力を作ることは test_l1_script_reader.py（偽の API）で確かめてある

本番の指示文：pipeline/instructions_main_ja.txt（運用手順書 §2-1 の「現在の段階」の段落を §6-2 の文面で
  機械的に置き換えたもの＝本番の Claude Science に貼る文面と同じ）。「<登録 ID>」は登録当日に埋める（埋まっていなければ止まる）

使い方（予行演習）：
  python pipeline/l1_script_reader.py --in-dir <arm のフォルダ> --instructions pilot/instructions_decoy.txt \
      --backend anthropic --model claude-opus-5 --max-papers 10 [--batch]
⚠️ このスクリプトは gold_set.csv を開かない。
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from layer_L1_literature import (CLAIM_COLS, ENUMS, SCREEN_COLS, FRAGMENT_MIN,  # noqa: E402
                                 check as l1_check, norm_text, quote_in_text)

SCRIPT_VERSION = "l1_script_reader/1.1"
OLLAMA_URL = "http://localhost:11434/api/chat"
YN = {"type": "string", "enum": ["yes", "no"]}

SCREEN_SCHEMA = {
    "type": "object",
    "properties": {"primary": YN, "both_sides": YN, "gene_measured": YN,
                   "decided": {"type": "boolean"}, "reason": {"type": "string"}},
    "required": ["primary", "both_sides", "gene_measured", "decided", "reason"],
    "additionalProperties": False,
}
CLAIM_ITEM = {
    "type": "object",
    "properties": {
        "gene": {"type": "string"},
        "species": {"type": "string", "enum": sorted(ENUMS["species"])},
        "side": {"type": "string", "enum": sorted(ENUMS["side"])},
        "kind": {"type": "string", "enum": sorted(ENUMS["kind"])},
        "evidence_type": {"type": "string", "enum": sorted(ENUMS["evidence_type"])},
        "direction": {"type": "string"},
        "quote": {"type": "string"},
        "location": {"type": "string"},
    },
    "required": ["gene", "species", "side", "kind", "evidence_type", "direction", "quote", "location"],
    "additionalProperties": False,
}
EXTRACT_SCHEMA = {"type": "object", "properties": {"claims": {"type": "array", "items": CLAIM_ITEM}},
                  "required": ["claims"], "additionalProperties": False}
CRITIC_SCHEMA = {
    "type": "object",
    "properties": {"verdicts": {"type": "array", "items": {
        "type": "object",
        "properties": {"index": {"type": "integer"}, "verdict": {"type": "string", "enum": ["accept", "reject"]},
                       "reason": {"type": "string"}},
        "required": ["index", "verdict", "reason"], "additionalProperties": False}}},
    "required": ["verdicts"], "additionalProperties": False,
}
REQUOTE_SCHEMA = {"type": "object", "properties": {"quote": {"type": "string"}},
                  "required": ["quote"], "additionalProperties": False}

# ---- 作業の依頼文（運用手順書 §6-3 の手順 a〜d を 1 報ずつに分けたもの） ----
T_SCREEN_ABS = (
    "次の論文を選別してください。題名と抄録で 3 条件を判定します——①一次研究である（primary） "
    "②抽出基準の補足 9 の疼痛側と精神側の両方を扱う（both_sides） ③遺伝子またはタンパク質を操作または測定している（gene_measured）。"
    "それぞれ yes か no で答え、判定の理由を reason に書いてください。抄録だけでは決まらない条件があれば decided を false にしてください"
    "（本文で判定し直します）。\n\nPMID: {pmid}\n題名: {title}\n抄録: {abstract}"
)
T_SCREEN_FULL = (
    "次の論文を本文で選別してください（抄録だけでは決まりませんでした）。3 条件——①一次研究である（primary） "
    "②抽出基準の補足 9 の疼痛側と精神側の両方を扱う（both_sides） ③遺伝子またはタンパク質を操作または測定している（gene_measured）——を"
    "yes か no で答え、理由を reason に書いてください。decided は true にしてください。\n\nPMID: {pmid}\n題名: {title}\n\n本文:\n<<<\n{text}\n>>>"
)
T_EXTRACT = (
    "あなたは抜き出し役です。次の論文（PMID {pmid}）の本文を読み、抽出基準 1〜9 に従って、遺伝子ごとの所見を抜き出してください。"
    "1 所見を 1 項目にします。\n"
    "- gene：ヒトの所見は HGNC の公式記号。マウス・ラットの所見は、論文に書かれたその動物の公式記号のまま（人の記号に自分で直さない）\n"
    "- species は human / mouse / rat、side は pain / psych、kind は support（関与を示す）/ negative（基準 5・7 の反証）、"
    "evidence_type は intervention / observational\n"
    "- direction：増減の向き（報告が無ければ空文字）\n"
    "- quote：本文からの逐語の引用。途中を省くときは \"...\" で区切り、各断片を {fragment_min} 文字以上にする\n"
    "- location：本文中の位置（節の見出しなど）\n"
    "基準に合う所見が無ければ空の一覧を返してください。\n\n本文:\n<<<\n{text}\n>>>"
)
T_CRITIC = (
    "あなたは抜き出しとは別の確認役（critic）です。次の所見の一覧を、論文（PMID {pmid}）の本文と照らして、"
    "抽出基準 1〜9 に合うかを 1 件ずつ判定してください（accept か reject と、その理由）。"
    "引用（quote）が本文に逐語で無い所見は reject にしてください。index は一覧の番号です。すべての所見に 1 つずつ判定を返してください。\n\n"
    "所見:\n{claims}\n\n本文:\n<<<\n{text}\n>>>"
)
T_REQUOTE = (
    "次の所見の引用は、論文（PMID {pmid}）の本文に逐語で見つかりませんでした。本文から逐語で引用し直してください"
    "（途中を省くときは \"...\" で区切り、各断片を {fragment_min} 文字以上にする）。本文に該当する文が無ければ空文字を返してください。\n\n"
    "所見: {claim}\n元の引用: {quote}\n\n本文:\n<<<\n{text}\n>>>"
)


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class CallError(RuntimeError):
    pass


class AnthropicBackend:
    def __init__(self, model: str, effort: str):
        import anthropic
        self.anthropic = anthropic
        self.client = anthropic.Anthropic()
        self.model, self.effort = model, effort

    def params(self, system: str, user: str, schema: dict) -> dict:
        """1 回の呼び出しの中身。同期でも Batch でもこの関数だけが作る（＝両者で依頼の中身が同じ）"""
        return {"model": self.model, "max_tokens": 16000, "system": system,
                "output_config": {"effort": self.effort, "format": {"type": "json_schema", "schema": schema}},
                "messages": [{"role": "user", "content": user}]}

    @staticmethod
    def parse(msg: dict) -> dict:
        """返ってきた message（dict）を判定して JSON を取り出す。同期と Batch で同じ規則"""
        if msg.get("stop_reason") != "end_turn":
            raise CallError(f"stop_reason={msg.get('stop_reason')}")
        return json.loads("".join(b.get("text", "") for b in msg.get("content", []) if b.get("type") == "text"))

    @staticmethod
    def usage_meta(msg: dict) -> dict:
        u = msg.get("usage") or {}
        return {"model_returned": msg.get("model"), "stop_reason": msg.get("stop_reason"),
                "input_tokens": u.get("input_tokens"), "output_tokens": u.get("output_tokens"),
                "cache_read_input_tokens": u.get("cache_read_input_tokens"),
                "cache_creation_input_tokens": u.get("cache_creation_input_tokens")}

    def call(self, system: str, user: str, schema: dict, attempt: int = 1) -> tuple[dict, dict]:
        t0 = time.time()
        raw = self.client.messages.with_raw_response.create(**self.params(system, user, schema))
        msg = raw.parse().model_dump(mode="json")
        meta = {**self.usage_meta(msg), "request_id": raw.headers.get("request-id"), "transport": "sync",
                "seconds": round(time.time() - t0, 2)}
        return self.parse(msg), meta

    def batch(self, system: str, items: list[tuple[str, str, dict]], attempt: int, work: Path,
              poll_seconds: int) -> dict[str, tuple[dict | None, dict, str | None]]:
        """Message Batches API で items（custom_id, user, schema）をまとめて送る。
        返り値：custom_id → (取り出した JSON または None, 記録用の meta, 失敗の理由または None)

        途中で止まっても二重に払わない：依頼の中身（と試行回数）の SHA-256 を鍵に batch ID を
        work/batches.jsonl に、結果を work/results/<batch_id>.jsonl に、受け取った時点で書く。
        同じ鍵で再実行すると、同じ batch を待ち直す（または保存した結果を読む）。"""
        import hashlib
        reqs = [{"custom_id": cid, "params": self.params(system, user, schema)} for cid, user, schema in items]
        key = hashlib.sha256(json.dumps({"attempt": attempt, "requests": reqs}, sort_keys=True,
                                        ensure_ascii=False).encode("utf-8")).hexdigest()
        work.mkdir(parents=True, exist_ok=True)
        (work / "results").mkdir(exist_ok=True)
        state_p = work / "batches.jsonl"
        known = {}
        if state_p.exists():
            for l in state_p.read_text(encoding="utf-8").splitlines():
                if l.strip():
                    r = json.loads(l); known[r["key"]] = r
        if key in known:
            batch_id = known[key]["batch_id"]
            print(f"  （前回送った batch {batch_id} を使う：{len(reqs)} 件）", flush=True)
        else:
            b = self.client.messages.batches.create(requests=reqs)
            batch_id = b.id
            with open(state_p, "a", encoding="utf-8", newline="\n") as f:
                f.write(json.dumps({"key": key, "batch_id": batch_id, "attempt": attempt, "n_requests": len(reqs),
                                    "steps": sorted({cid.split("-")[0] for cid, _, _ in items}),
                                    "created_at_utc": now()}, ensure_ascii=False) + "\n")
            print(f"  batch {batch_id} を送った：{len(reqs)} 件（試行 {attempt}）", flush=True)
        res_p = work / "results" / f"{batch_id}.jsonl"
        if not res_p.exists():
            t0 = time.time()
            while True:
                b = self.client.messages.batches.retrieve(batch_id)
                if b.processing_status == "ended":
                    break
                c = b.request_counts
                print(f"  … 処理中 {c.processing}・成功 {c.succeeded}・失敗 {c.errored}（{(time.time() - t0) / 60:.0f} 分）",
                      flush=True)
                time.sleep(poll_seconds)
            lines = [json.dumps(e.model_dump(mode="json"), ensure_ascii=False)
                     for e in self.client.messages.batches.results(batch_id)]
            tmp = res_p.with_suffix(".part")
            tmp.write_text("\n".join(lines) + "\n", encoding="utf-8")
            tmp.replace(res_p)
            print(f"  batch {batch_id} 終了（待ち {(time.time() - t0) / 60:.1f} 分）", flush=True)
        out = {}
        for l in res_p.read_text(encoding="utf-8").splitlines():
            if not l.strip():
                continue
            e = json.loads(l)
            r = e.get("result") or {}
            meta = {"transport": "batch", "batch_id": batch_id, "custom_id": e["custom_id"], "result_type": r.get("type")}
            if r.get("type") != "succeeded":
                out[e["custom_id"]] = (None, meta, f"batch の結果 {r.get('type')}：{json.dumps(r.get('error'), ensure_ascii=False)[:300]}")
                continue
            msg = r["message"]
            meta.update(self.usage_meta(msg))
            try:
                out[e["custom_id"]] = (self.parse(msg), meta, None)
            except Exception as ex:  # 形式の崩れ・stop_reason
                out[e["custom_id"]] = (None, meta, f"{type(ex).__name__}: {str(ex)[:300]}")
        for cid, _, _ in items:          # 結果に現れなかった依頼も失敗として扱う
            out.setdefault(cid, (None, {"transport": "batch", "batch_id": batch_id, "custom_id": cid},
                                 "batch の結果に現れなかった"))
        return out


class OllamaBackend:
    def __init__(self, model: str, num_ctx: int, seed: int):
        import requests
        self.requests = requests
        self.model, self.num_ctx, self.seed = model, num_ctx, seed
        self.version = requests.get("http://localhost:11434/api/version", timeout=30).json().get("version")
        tags = requests.get("http://localhost:11434/api/tags", timeout=30).json().get("models", [])
        self.digest = next((m.get("digest") for m in tags if m.get("name") == model or m.get("model") == model), None)

    def call(self, system: str, user: str, schema: dict, attempt: int = 1) -> tuple[dict, dict]:
        t0 = time.time()
        seed = self.seed + attempt - 1        # 再試行ごとに種を 1 つずつ変える（同じ種では同じ出力＝同じ失敗になる）
        body = {"model": self.model, "stream": False, "keep_alive": 0, "format": schema,
                "options": {"num_ctx": self.num_ctx, "seed": seed},
                "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
        r = self.requests.post(OLLAMA_URL, json=body, timeout=7200)
        if r.status_code != 200:
            raise CallError(f"Ollama HTTP {r.status_code}（seed {seed}）：{r.text[:300]}")
        d = r.json()
        meta = {"model_returned": d.get("model"), "stop_reason": d.get("done_reason"), "ollama_version": self.version,
                "model_digest": self.digest, "input_tokens": d.get("prompt_eval_count"), "output_tokens": d.get("eval_count"),
                "num_ctx": self.num_ctx, "seed": seed, "seconds": round(time.time() - t0, 2)}
        if d.get("done_reason") not in ("stop", None):
            raise CallError(f"done_reason={d.get('done_reason')}")
        if d.get("prompt_eval_count") and d["prompt_eval_count"] >= self.num_ctx:
            raise CallError(f"入力が num_ctx（{self.num_ctx}）に達した＝本文が切り捨てられたおそれ")
        return json.loads(d.get("message", {}).get("content", "")), meta


def write_csv(path: Path, cols: list[str], rows: list[dict]) -> None:
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=cols, lineterminator="\n", extrasaction="ignore")
    w.writeheader()
    for r in rows:
        w.writerow({c: r.get(c, "") for c in cols})
    path.write_bytes(buf.getvalue().encode("utf-8"))


def read_csv(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def paper_flow(pmid: str, rec: dict, text: str | None):
    """1 報ぶんの手順 a〜c。呼び出しは yield で外へ出す（同期でも Batch でも、この同じ手順を通る）。
      yield するもの：[(step, user, schema), ...]（同時に送ってよい呼び出しの並び）
      受け取るもの　：同じ長さの並び。各要素は取り出した JSON（dict）か、最後まで失敗した CallError
      返すもの　　　：(選別の行, 所見の行の並び, 失敗の記録の並び)
    選別が最後まで失敗したら CallError を投げる（＝実行を止める。選別を飛ばすと読む順番が崩れるため）"""
    failed: list[dict] = []
    title = rec.get("title", "")
    # a 選別
    [s] = yield [("screen_abstract", T_SCREEN_ABS.format(pmid=pmid, title=title, abstract=rec.get("abstract", "")),
                  SCREEN_SCHEMA)]
    if isinstance(s, CallError):
        raise s
    stage = "abstract"
    if not s.get("decided") and text is not None:
        [s] = yield [("screen_fulltext", T_SCREEN_FULL.format(pmid=pmid, title=title, text=text), SCREEN_SCHEMA)]
        if isinstance(s, CallError):
            raise s
        stage = "fulltext"
    all_yes = all(s[k] == "yes" for k in ("primary", "both_sides", "gene_measured"))
    reason = (s.get("reason") or "").strip() or "（モデルが理由を返さなかった）"
    if all_yes and text is None:
        eligible, reason = "no", (reason + "／本文にアクセスできない（基準 4③）").strip("／")
    else:
        eligible = "yes" if all_yes else "no"
    srow = {"pmid": pmid, "primary": s["primary"], "both_sides": s["both_sides"], "gene_measured": s["gene_measured"],
            "eligible": eligible, "stage": stage, "reason": reason, "claims_done": "yes" if eligible == "yes" else ""}
    if eligible != "yes":
        return srow, [], failed
    # b 抜き出し
    [ex] = yield [("extract", T_EXTRACT.format(pmid=pmid, text=text, fragment_min=FRAGMENT_MIN), EXTRACT_SCHEMA)]
    if isinstance(ex, CallError):        # スクリプトの規則：所見 0 件として先へ進み、失敗した論文を記録・報告する
        found = []
        failed.append({"pmid": pmid, "step": "extract", "error": str(ex)[:300]})
        srow["reason"] += "／抜き出しの呼び出しが最後まで失敗（スクリプトの規則：所見 0 件として先へ進む）"
    else:
        found = ex.get("claims", [])
    if not found:
        return srow, [], failed
    # c 確認役
    listing = "\n".join(f"[{i}] " + json.dumps(c, ensure_ascii=False) for i, c in enumerate(found))
    [cr] = yield [("critic", T_CRITIC.format(pmid=pmid, claims=listing, text=text), CRITIC_SCHEMA)]
    if isinstance(cr, CallError):        # スクリプトの規則：確認役が判定を返せなければ、すべて reject として記録する
        verdicts = {}
        failed.append({"pmid": pmid, "step": "critic", "error": str(cr)[:300]})
    else:
        verdicts = {v["index"]: v for v in cr.get("verdicts", []) if isinstance(v.get("index"), int)}
    tnorm = norm_text(text)
    rows = []
    for i, c in enumerate(found):
        v = verdicts.get(i, {"verdict": "reject", "reason": "確認役の判定が返らなかった（スクリプトの規則で reject）"})
        rows.append({"pmid": pmid, "gene": c.get("gene", "").strip(), "species": c["species"], "side": c["side"],
                     "kind": c["kind"], "evidence_type": c["evidence_type"], "direction": c.get("direction", ""),
                     "quote": c.get("quote", ""), "location": c.get("location", ""), "verdict": v["verdict"],
                     "reason": (v.get("reason") or "").strip() or "（モデルが理由を返さなかった）"})
    # 引用し直し（accept なのに引用が本文に見つからない所見だけ。所見どうしは独立なので同時に送ってよい）
    need = [i for i, r in enumerate(rows) if r["verdict"] == "accept" and not quote_in_text(r["quote"], tnorm)]
    if need:
        res = yield [("requote", T_REQUOTE.format(pmid=pmid, claim=json.dumps(found[i], ensure_ascii=False),
                                                  quote=rows[i]["quote"], text=text, fragment_min=FRAGMENT_MIN),
                      REQUOTE_SCHEMA) for i in need]
        for i, rq in zip(need, res):
            if isinstance(rq, CallError):
                q2 = ""
                failed.append({"pmid": pmid, "step": "requote", "error": str(rq)[:300]})
            else:
                q2 = (rq.get("quote") or "").strip()
            if q2 and quote_in_text(q2, tnorm):
                rows[i]["quote"], rows[i]["reason"] = q2, rows[i]["reason"] + "／引用をスクリプトの規則で引き直した"
            else:
                rows[i]["verdict"] = "reject"
                rows[i]["reason"] += "／スクリプトの規則：引用を本文で照合できなかったため reject"
    return srow, rows, failed


def drive(gen, fulfil):
    """手順（generator）を最後まで進める。fulfil：呼び出しの並び → 結果の並び"""
    try:
        reqs = next(gen)
        while True:
            reqs = gen.send(fulfil(reqs))
    except StopIteration as st:
        return st.value


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--in-dir", required=True, help="コーパス一式（読む順番・corpus_records・fulltext・索引）を写したフォルダ")
    ap.add_argument("--instructions", required=True, help="Claude Science に貼った Project Instructions（逐語）")
    ap.add_argument("--backend", choices=["anthropic", "ollama"], required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--effort", default="high", help="anthropic のみ")
    ap.add_argument("--batch", action="store_true",
                    help="anthropic のみ。Message Batches API で送る（料金は半額。依頼の中身は同期と同じ）")
    ap.add_argument("--poll-seconds", type=int, default=60, help="--batch のとき、終わったかを確かめる間隔")
    ap.add_argument("--num-ctx", type=int, default=131072, help="ollama のみ。本文を切り捨てない長さ")
    ap.add_argument("--seed", type=int, default=1, help="ollama のみ")
    ap.add_argument("--max-papers", type=int, default=None,
                    help="この実行で選別する論文の上限（--batch で途中から再開するときは、前回と同じ値を渡す）")
    ap.add_argument("--retries", type=int, default=2, help="形式の崩れ・一時的な失敗のときに同じ呼び出しを繰り返す回数")
    a = ap.parse_args(argv)
    if a.batch and a.backend != "anthropic":
        ap.error("--batch は --backend anthropic のときだけ使える")

    in_dir = Path(a.in_dir).expanduser()
    system = Path(a.instructions).read_text(encoding="utf-8")
    if "<登録 ID>" in system:
        ap.error(f"{a.instructions} の「<登録 ID>」が埋まっていない（登録当日に OSF の登録 ID を入れ、Claude Science に貼った文面と同じにする）")
    be = AnthropicBackend(a.model, a.effort) if a.backend == "anthropic" else OllamaBackend(a.model, a.num_ctx, a.seed)
    log_p = in_dir / "script_reader_log.jsonl"
    order = read_csv(in_dir / "L1_reading_order.csv")
    corpus = {json.loads(l)["pmid"]: json.loads(l) for l in (in_dir / "corpus_records.jsonl").read_text(encoding="utf-8").splitlines()
              if l.strip() and json.loads(l).get("_gate", {}).get("stage") == "search"}
    idx = {}
    for l in (in_dir / "fulltext_index.jsonl").read_text(encoding="utf-8").splitlines():
        if l.strip():
            r = json.loads(l); idx[r["pmid"]] = r
    screen = read_csv(in_dir / "L1_screening.csv")
    claims = read_csv(in_dir / "L1_claims.csv")
    done = {r["pmid"] for r in screen if r.get("eligible") == "no" or r.get("claims_done") == "yes"}
    if any(r.get("eligible") == "yes" and r.get("claims_done") != "yes" for r in screen):
        print("適格だが未読了の論文が残っている（前回の途中で止まった）。その行を消してから再実行する。"); return 2
    todo = [row for row in order if row["pmid"] not in done]
    if a.max_papers is not None:
        todo = todo[:a.max_papers]

    def text_of(pmid: str) -> str | None:
        return (in_dir / "fulltext" / f"{pmid}.txt").read_text(encoding="utf-8") \
            if idx.get(pmid, {}).get("status") == "ok" else None

    def log(rec: dict) -> None:
        with open(log_p, "a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps({"at_utc": now(), "script": SCRIPT_VERSION, "backend": a.backend, "model": a.model, **rec},
                               ensure_ascii=False) + "\n")

    failed: list[dict] = []

    def finish(row: dict, srow: dict, rows: list[dict], f: list[dict], secs: float | None) -> None:
        """1 報ぶんの結果を書く（選別の行と所見を、読み終えた時点でまとめて）"""
        screen.append({"order": row["order"], **srow}); claims.extend(rows); failed.extend(f)
        write_csv(in_dir / "L1_claims.csv", CLAIM_COLS, claims)
        write_csv(in_dir / "L1_screening.csv", SCREEN_COLS, screen)
        t = f" {secs:.0f} 秒" if secs is not None else ""
        if srow["eligible"] != "yes":
            print(f"{row['order']} PMID {row['pmid']}：不適格（{srow['stage']}）{t}", flush=True)
        else:
            n_acc = sum(1 for r in rows if r["verdict"] == "accept")
            print(f"{row['order']} PMID {row['pmid']}：適格 所見 {len(rows)}（accept {n_acc}）{t}", flush=True)

    try:
        if not a.batch:
            def call_sync(step: str, pmid: str, user: str, schema: dict):
                last = None
                for attempt in range(1, a.retries + 2):
                    try:
                        data, meta = be.call(system, user, schema, attempt)
                        log({"pmid": pmid, "step": step, "attempt": attempt, "ok": True, **meta})
                        return data
                    except Exception as e:  # 失敗も記録する
                        last = f"{type(e).__name__}: {str(e)[:300]}"
                        log({"pmid": pmid, "step": step, "attempt": attempt, "ok": False, "error": last})
                        time.sleep(2 ** attempt)
                return CallError(f"{step}（PMID {pmid}）が {a.retries + 1} 回とも失敗：{last}")

            for row in todo:
                pmid, t0 = row["pmid"], time.time()
                res = drive(paper_flow(pmid, corpus.get(pmid, {}), text_of(pmid)),
                            lambda reqs, p=pmid: [call_sync(st, p, u, sc) for st, u, sc in reqs])
                finish(row, *res, time.time() - t0)
        else:
            run_batch(a, be, system, todo, corpus, text_of, log, finish, in_dir / "script_reader_batch")
    finally:
        if failed:
            with open(in_dir / "script_reader_failures.jsonl", "a", encoding="utf-8", newline="\n") as f:
                for x in failed:
                    f.write(json.dumps({"at_utc": now(), **x}, ensure_ascii=False) + "\n")
    print(f"呼び出しが最後まで失敗した段階：{len(failed)} 件（論文 {len({x['pmid'] for x in failed})} 報）"
          + (f" PMID {sorted({x['pmid'] for x in failed})}" if failed else ""))
    res = l1_check(in_dir)
    print(json.dumps({"check": "OK" if not res.get("errors") else "NG",
                      "errors": res.get("errors", [])[:10]}, ensure_ascii=False, default=str)[:2000])
    print("=== DONE ===")
    return 0 if not res.get("errors") else 1


def run_batch(a, be: AnthropicBackend, system: str, todo: list[dict], corpus: dict, text_of, log, finish,
              work: Path) -> None:
    """全論文の手順を「波」に分けて進める。各波で、どの論文も次に要る呼び出しを 1 つの batch にまとめて送る
    （第 1 波＝全論文の抄録選別、第 2 波＝本文選別と抜き出し、…）。論文ごとの手順は同期と同じ paper_flow。
    書き出しは全論文が終わってから、読む順番どおりに行う（途中で止まったら、同じ引数で再実行すれば
    保存した batch の結果から同じ所まで戻り、続きを送る）。"""
    active, results = {}, {}
    for row in todo:
        g = paper_flow(row["pmid"], corpus.get(row["pmid"], {}), text_of(row["pmid"]))
        active[row["pmid"]] = (g, next(g))
    wave = 0
    while active:
        wave += 1
        items = {f"{st}-{pmid}-{k}": (pmid, st, u, sc)
                 for pmid, (g, reqs) in active.items() for k, (st, u, sc) in enumerate(reqs)}
        steps = {}
        for pmid, st, _, _ in items.values():
            steps[st] = steps.get(st, 0) + 1
        print(f"第 {wave} 波：{len(items)} 件 {steps}（論文 {len(active)} 報）", flush=True)
        got, last, pending = {}, {}, list(items)
        for attempt in range(1, a.retries + 2):
            if not pending:
                break
            res = be.batch(system, [(cid, items[cid][2], items[cid][3]) for cid in pending], attempt, work,
                           a.poll_seconds)
            nxt = []
            for cid in pending:
                data, meta, err = res[cid]
                pmid, st = items[cid][0], items[cid][1]
                if err is None:
                    log({"pmid": pmid, "step": st, "attempt": attempt, "ok": True, **meta}); got[cid] = data
                else:
                    log({"pmid": pmid, "step": st, "attempt": attempt, "ok": False, "error": err, **meta})
                    last[cid] = err; nxt.append(cid)
            pending = nxt
        for cid in pending:
            got[cid] = CallError(f"{items[cid][1]}（PMID {items[cid][0]}）が {a.retries + 1} 回とも失敗：{last[cid]}")
        for pmid in list(active):
            g, reqs = active[pmid]
            try:
                active[pmid] = (g, g.send([got[f"{st}-{pmid}-{k}"] for k, (st, _, _) in enumerate(reqs)]))
            except StopIteration as stp:
                results[pmid] = stp.value; del active[pmid]
            except CallError as e:
                results[pmid] = e; del active[pmid]
    for row in todo:                     # 読む順番どおりに書く。選別が最後まで失敗した論文で止める（同期と同じ）
        r = results[row["pmid"]]
        if isinstance(r, CallError):
            raise r
        finish(row, *r, None)


if __name__ == "__main__":
    sys.exit(main())
