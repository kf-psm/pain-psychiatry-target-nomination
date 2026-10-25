#!/usr/bin/env python
"""
test_l1_script_reader.py — 抜き出し係のスクリプト（l1_script_reader.py）を、偽の API で検証する
（モデルを呼ばない・料金がかからない）

┌─ なぜ要るか ─────────────────────────────────────────────┐
│ 同じスクリプトで動かす Claude の腕は、料金を半額にするため Batch API で送る。     │
│ Batch は「送り方」だけの違いでなければならない。そこで、同じ応答を返す偽の API │
│ に対して同期と Batch の両方を動かし、出力がバイト単位で同じになるかを確かめる。 │
└───────────────────────────────────────────────────────┘

  E1 同期と Batch で、同じ応答から同じ L1_screening.csv・L1_claims.csv ができる（バイト同一）
  E2 Batch で送る依頼の中身（params）が、同期で送る中身と同じ
  E3 失敗した呼び出し（API の失敗・形式の崩れ）だけを次の試行で送り直し、最後には成功する
  E4 Batch が途中で止まっても、再実行で前回の batch を使い直す（新しく作らない＝二重に払わない）
  E5 スクリプトの規則：accept なのに引用が本文に無い → 引き直しを頼む → 見つかれば採る／無ければ reject
  E6 最後まで失敗した抜き出しは「所見 0 件」で先へ進み、失敗の記録に残る（同期・Batch とも）
  E7 本番と同じ照合（layer_L1_literature の check）が通る

実行（WS で。予行演習用のおとりコーパス＝喘息×アトピーを写して使う。本番のコーパスは使わない）:
  python pipeline/test_l1_script_reader.py --corpus ~/work/claude-science/pilot_l1_decoy/corpus
"""
from __future__ import annotations

import argparse
import contextlib
import io
import json
import re
import shutil
import sys
import tempfile
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import l1_script_reader as R  # noqa: E402

results: list[tuple[str, bool, str]] = []


def rec(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(f"{'✓ PASS' if ok else '✗ FAIL'}  {name}" + (f"  — {detail}" if detail else ""), flush=True)


class Crash(RuntimeError):
    """Batch の途中で落ちたことにする"""


# ---------------------------------------------------------------- 偽の応答（呼び出しの中身だけで決まる）

def text_in(user: str) -> str:
    m = re.search(r"<<<\n(.*)\n>>>", user, re.S)
    return m.group(1) if m else ""


def piece(text: str, at: int, n: int = 60) -> str:
    """本文の途中から n 文字を逐語で切り出す。「...」「…」（引用の区切り）を含まず、空白の多くない所を探す"""
    for i in range(min(at, max(0, len(text) - n)), max(0, len(text) - n) + 1):
        t = text[i:i + n]
        if "..." not in t and "…" not in t and len(t.split()) >= 5 and len(t.strip()) == n:
            return t
    raise AssertionError("引用に使える断片が本文に無い")


# 論文ごとの役割（main で、読む順番の位置から決める）
CFG: dict[str, set] = {"ineligible": set(), "undecided": set(), "requote_ok": set()}


def fake_answer(params: dict) -> dict:
    user = params["messages"][0]["content"]
    schema = params["output_config"]["format"]["schema"]
    pmid = re.search(r"PMID[: ]\s*(\d+)", user).group(1)
    if schema == R.SCREEN_SCHEMA:
        if user.startswith(R.T_SCREEN_ABS[:12]):
            gm = "no" if pmid in CFG["ineligible"] else "yes"
            return {"primary": "yes", "both_sides": "yes", "gene_measured": gm,
                    "decided": pmid not in CFG["undecided"], "reason": "偽の抄録判定"}
        return {"primary": "yes", "both_sides": "yes", "gene_measured": "yes", "decided": True, "reason": "偽の本文判定"}
    text = text_in(user)
    base = {"species": "human", "side": "pain", "kind": "support", "evidence_type": "observational",
            "direction": "up", "location": "Results"}
    if schema == R.EXTRACT_SCHEMA:
        return {"claims": [{**base, "gene": "IL33", "quote": piece(text, 1000)},
                           {**base, "gene": "TSLP", "side": "psych",
                            "quote": "this sentence is not in the paper and must trigger a requote request"}]}
    if schema == R.CRITIC_SCHEMA:
        head = user.split("\n\n本文:\n<<<")[0]          # 本文中の「[1] 」（文献表など）を数えない
        n = len(re.findall(r"^\[\d+\] ", head, re.M))
        return {"verdicts": [{"index": i, "verdict": "accept", "reason": "偽の確認役"} for i in range(n)]}
    if schema == R.REQUOTE_SCHEMA:                        # requote_ok の論文だけ引き直せる
        return {"quote": piece(text, 2000) if pmid in CFG["requote_ok"] else ""}
    raise AssertionError("想定外の schema")


def message(params: dict, text: str | None = None) -> dict:
    return {"id": "msg_fake", "type": "message", "role": "assistant", "model": params["model"],
            "content": [{"type": "text", "text": text if text is not None else json.dumps(fake_answer(params), ensure_ascii=False)}],
            "stop_reason": "end_turn", "stop_sequence": None,
            "usage": {"input_tokens": len(params["messages"][0]["content"]) // 4, "output_tokens": 50}}


def step_of(params: dict) -> str:
    s = params["output_config"]["format"]["schema"]
    u = params["messages"][0]["content"]
    if s == R.SCREEN_SCHEMA:
        return "screen_abstract" if u.startswith(R.T_SCREEN_ABS[:12]) else "screen_fulltext"
    return "extract" if s == R.EXTRACT_SCHEMA else "critic" if s == R.CRITIC_SCHEMA else "requote"


class Obj:
    def __init__(self, d):
        self._d = d

    def model_dump(self, mode="json"):
        return self._d


class FakeClient:
    """messages.with_raw_response.create（同期）と messages.batches.*（Batch）の偽物。
    fail：(step, pmid) → 失敗のさせ方（"api"＝API の失敗／"json"＝形式の崩れ）。最初の 1 回だけ失敗させる。
    always_fail：(step, pmid) → 何度でも失敗させる。
    server：batch の保管場所と「何回目の呼び出しか」の数（クライアントを作り直しても残る＝本物の API と同じ）"""

    def __init__(self, server: dict, fail=None, always_fail=None, crash_at_create: int | None = None):
        self.fail, self.always = dict(fail or {}), set(always_fail or ())
        self.batches = server.setdefault("batches", {})
        self.seen = server.setdefault("seen", {})
        self.crash_at_create = crash_at_create
        self.sent: list[dict] = []
        self.n_create = 0
        ns = types.SimpleNamespace
        self.messages = ns(with_raw_response=ns(create=self._sync),
                           batches=ns(create=self._bcreate, retrieve=self._bretrieve, results=self._bresults))

    def _decide(self, params: dict) -> str | None:
        user = params["messages"][0]["content"]
        key = (step_of(params), re.search(r"PMID[: ]\s*(\d+)", user).group(1))
        self.seen[key] = self.seen.get(key, 0) + 1
        if key in self.always:
            return "api"
        if key in self.fail and self.seen[key] == 1:
            return self.fail[key]
        return None

    def _sync(self, **params):
        self.sent.append(params)
        how = self._decide(params)
        if how == "api":
            raise RuntimeError("偽の API の失敗（overloaded）")
        msg = message(params, "{これは JSON ではない" if how == "json" else None)
        return types.SimpleNamespace(headers={"request-id": "req_fake"}, parse=lambda: Obj(msg))

    def _bcreate(self, requests):
        self.n_create += 1
        if self.crash_at_create is not None and self.n_create >= self.crash_at_create:
            raise Crash("偽：batch を送る途中で落ちた")
        bid = f"msgbatch_fake{len(self.batches) + 1:03d}"
        out = []
        for r in requests:
            self.sent.append(r["params"])
            how = self._decide(r["params"])
            if how == "api":
                res = {"type": "errored", "error": {"type": "error", "error": {"type": "overloaded_error", "message": "偽"}}}
            else:
                res = {"type": "succeeded", "message": message(r["params"], "{これは JSON ではない" if how == "json" else None)}
            out.append({"custom_id": r["custom_id"], "result": res})
        self.batches[bid] = out
        return types.SimpleNamespace(id=bid)

    def _bretrieve(self, bid):
        return types.SimpleNamespace(processing_status="ended", request_counts=types.SimpleNamespace(
            processing=0, succeeded=len(self.batches[bid]), errored=0))

    def _bresults(self, bid):
        return [Obj(e) for e in self.batches[bid]]


CLIENT: FakeClient | None = None


def fake_init(self, model, effort):
    self.client, self.model, self.effort = CLIENT, model, effort


def run_reader(in_dir: Path, instr: Path, batch: bool, client: FakeClient) -> tuple[int | None, str, Exception | None]:
    global CLIENT
    CLIENT = client
    buf = io.StringIO()
    args = ["--in-dir", str(in_dir), "--instructions", str(instr), "--backend", "anthropic", "--model", "fake-model",
            "--retries", "2", "--poll-seconds", "0"] + (["--batch"] if batch else [])
    err = None
    code = None
    with contextlib.redirect_stdout(buf):
        try:
            code = R.main(args)
        except Exception as e:  # Crash など
            err = e
    return code, buf.getvalue(), err


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--corpus", required=True, help="おとりコーパス（pilot_l1_decoy/corpus）")
    a = ap.parse_args()
    corpus = Path(a.corpus).expanduser()
    R.AnthropicBackend.__init__ = fake_init
    R.time.sleep = lambda s: None                      # 再試行の待ちを飛ばす（判定には関係しない）

    with tempfile.TemporaryDirectory(prefix="l1reader_test_") as tds:
        td = Path(tds)
        instr = td / "instructions.txt"
        instr.write_text("偽の Project Instructions（検証用）\n", encoding="utf-8")
        dirs = {k: td / k for k in ("sync", "batch", "resume")}
        for d in dirs.values():
            shutil.copytree(corpus, d)
        order = R.read_csv(corpus / "L1_reading_order.csv")
        idx = {json.loads(l)["pmid"]: json.loads(l) for l in (corpus / "fulltext_index.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()}
        P = [r["pmid"] for r in order if idx.get(r["pmid"], {}).get("status") == "ok"]
        assert len(P) >= 7, "本文のある論文が 7 報以上要る"
        # 役割（読む順番の位置で決める）：P[1] 抄録で不適格／P[2]・P[3] 抄録で決まらず本文で選別／
        # P[4] 抜き出しが 1 回だけ API の失敗／P[5] 確認役が 1 回だけ形式の崩れ／P[6] 抜き出しが最後まで失敗／
        # 引き直しで見つかるのは P[0]・P[2]・P[4]（他は見つからない＝reject）
        CFG["ineligible"] = {P[1]}; CFG["undecided"] = {P[2], P[3]}; CFG["requote_ok"] = {P[0], P[2], P[4]}
        f_api, f_json, f_dead = P[4], P[5], P[6]
        reach = [p for p in P if p != P[1]]
        fail = {("extract", f_api): "api", ("critic", f_json): "json"}
        always = {("extract", f_dead)}

        cs = FakeClient({}, fail, always)
        code_s, out_s, err_s = run_reader(dirs["sync"], instr, False, cs)
        rec("E0 同期が完走する", err_s is None and code_s == 0, (repr(err_s) if err_s else out_s.strip().splitlines()[-2][:150]))
        cb = FakeClient({}, fail, always)
        code_b, out_b, err_b = run_reader(dirs["batch"], instr, True, cb)
        rec("E0 Batch が完走する", err_b is None and code_b == 0, (repr(err_b) if err_b else out_b.strip().splitlines()[-2][:150]))
        if err_s or err_b:
            print(out_s[-1500:], out_b[-1500:])
        same = all((dirs["sync"] / f).read_bytes() == (dirs["batch"] / f).read_bytes()
                   for f in ("L1_screening.csv", "L1_claims.csv"))
        scr = R.read_csv(dirs["batch"] / "L1_screening.csv")
        clm = R.read_csv(dirs["batch"] / "L1_claims.csv")
        rec("E1 同期と Batch で L1_screening.csv・L1_claims.csv がバイト同一（不適格・本文での選別・失敗を含む）",
            same and any(r["eligible"] == "no" for r in scr) and any(r["stage"] == "fulltext" for r in scr),
            f"選別 {len(scr)} 行（適格 {sum(r['eligible'] == 'yes' for r in scr)}・本文で判定 "
            f"{sum(r['stage'] == 'fulltext' for r in scr)}）／所見 {len(clm)} 行")
        canon = lambda ps: sorted(json.dumps(p, sort_keys=True, ensure_ascii=False) for p in ps)
        rec("E2 Batch で送った依頼の中身が、同期で送った中身と同じ（再試行を含めて 1 件ずつ）",
            canon(cs.sent) == canon(cb.sent), f"同期 {len(cs.sent)} 件／Batch {len(cb.sent)} 件")
        logs = [json.loads(l) for l in (dirs["batch"] / "script_reader_log.jsonl").read_text(encoding="utf-8").splitlines()]
        def attempts(lg, step, pmid):
            return [(r["attempt"], r["ok"]) for r in lg if r["step"] == step and r["pmid"] == pmid]
        ok3 = (attempts(logs, "extract", f_api) == [(1, False), (2, True)]
               and attempts(logs, "critic", f_json) == [(1, False), (2, True)]
               and all(r["transport"] == "batch" for r in logs))
        steps_by_batch = [json.loads(l) for l in (dirs["batch"] / "script_reader_batch" / "batches.jsonl").read_text(encoding="utf-8").splitlines()]
        retry_sizes = [b["n_requests"] for b in steps_by_batch if b["attempt"] > 1]
        rec("E3 失敗した呼び出しだけを次の試行で送り直す（API の失敗・形式の崩れとも 2 回目で成功）",
            ok3 and all(n <= 2 for n in retry_sizes),
            f"extract {attempts(logs, 'extract', f_api)}／critic {attempts(logs, 'critic', f_json)}／送り直しの batch の大きさ {retry_sizes}")
        # E4 途中で止まったら
        n_clean = cb.n_create
        server: dict = {}                              # 偽のサーバー（2 回の実行で共有する）
        c1 = FakeClient(server, fail, always, crash_at_create=3)
        _, _, e1 = run_reader(dirs["resume"], instr, True, c1)
        c2 = FakeClient(server, fail, always)
        code_r, out_r, e2 = run_reader(dirs["resume"], instr, True, c2)
        reused = out_r.count("前回送った batch")
        same_r = all((dirs["sync"] / f).read_bytes() == (dirs["resume"] / f).read_bytes()
                     for f in ("L1_screening.csv", "L1_claims.csv"))
        rec("E4 途中で止まっても、再実行で前回の batch を使い直し（新しく作るのは残りだけ）、出力は同じ",
            isinstance(e1, Crash) and e2 is None and code_r == 0 and same_r
            and (c1.n_create - 1) + c2.n_create == n_clean and reused == c1.n_create - 1,
            f"1 回目：{c1.n_create - 1} 個送って停止／2 回目：使い直し {reused} 個・新しく {c2.n_create} 個"
            f"（止まらなければ計 {n_clean} 個）")
        # E5 引き直し
        ev = [r for r in clm if r["gene"] == "TSLP"]
        good = [r for r in ev if r["pmid"] in CFG["requote_ok"]]
        bad = [r for r in ev if r["pmid"] not in CFG["requote_ok"]]
        ok5 = (len(good) == 3 and all(r["verdict"] == "accept" and "引き直した" in r["reason"] for r in good)
               and bad and all(r["verdict"] == "reject" and "スクリプトの規則" in r["reason"] for r in bad)
               and all(r["verdict"] == "accept" for r in clm if r["gene"] == "IL33")
               and len(ev) == len(reach) - 1)
        rec("E5 引用が本文に無い accept → 引き直しで見つかれば採る／見つからなければ reject（本文にある引用はそのまま accept）",
            ok5, f"引き直して採った {len(good)} 件／reject {len(bad)} 件（抜き出しまで進んだ論文 {len(reach)} 報、うち 1 報は抜き出し失敗）")
        # E6 最後まで失敗した抜き出し
        fails = {k: [json.loads(l) for l in (dirs[k] / "script_reader_failures.jsonl").read_text(encoding="utf-8").splitlines()]
                 for k in ("sync", "batch")}
        row_dead = next(r for r in scr if r["pmid"] == f_dead)
        rec("E6 最後まで失敗した抜き出し → 所見 0 件で先へ進み、失敗の記録に残る（同期・Batch とも）",
            all([(x["pmid"], x["step"]) for x in fails[k]] == [(f_dead, "extract")] for k in fails)
            and row_dead["claims_done"] == "yes" and "最後まで失敗" in row_dead["reason"]
            and not any(r["pmid"] == f_dead for r in clm),
            f"PMID {f_dead}：記録 同期 {len(fails['sync'])}・Batch {len(fails['batch'])}")
        chk = R.l1_check(dirs["batch"])
        rec("E7 本番と同じ照合（check）が通る", not chk.get("errors"), str(chk.get("errors", [])[:3]))

    n_fail = sum(1 for _, ok, _ in results if not ok)
    print("\n" + "=" * 66)
    print(f"結果: {len(results) - n_fail}/{len(results)} PASS")
    print("モデルは一度も呼んでいない（偽の API）。本番のコーパスも使っていない")
    print("=== DONE ===")
    sys.exit(1 if n_fail else 0)


if __name__ == "__main__":
    main()
