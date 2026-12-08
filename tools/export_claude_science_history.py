#!/usr/bin/env python
"""
export_claude_science_history.py — export the agent history of the study from the Claude Science
desktop application's database, for deposit.

What is exported
  Only the projects named with --projects (the study's reading runs). For each conversation
  (root frame and its sub-agent frames): frame metadata (agent, model, effort, tokens, cost,
  timestamps, status) and every message, in order.

What is removed before writing (the counts are written to export_summary.json)
  - Tool outputs (content of tool_result blocks and of any *_tool_result block): replaced by
    {"removed": "tool output", "chars": N, "sha256": ...}. Tool outputs contain the full texts
    of the articles the agent read (third-party text).
  - The verbatim copy of a reviewed agent's transcript that the harness gives to a reviewing agent
    ("You are reviewing work an agent did in frame ..."): the header is kept, the copy is removed.
  - Passages copied verbatim from the article corpus (>= 12 consecutive words matching a full
    text or an abstract; tools/verbatim_spans.py), anywhere else in the messages.
  - Every quote recorded in the claim tables (--quote-tables; fragments of >= 20 characters),
    wherever it appears, whatever its length in words.
  - E-mail addresses, private IP addresses, API-key-like strings, signatures of thinking blocks,
    and image data.

Subcommands
  inspect  structure only (block types, keys, string sizes); prints no content
  export   writes <out>/<project_id>/<root_frame_id>.jsonl, projects.json, export_summary.json

The database is opened read-only.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sqlite3
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verbatim_spans import build_index  # noqa: E402

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PRIV_IP = re.compile(r"\b(?:10\.\d{1,3}|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b")
SECRET = re.compile(r"sk-ant-[A-Za-z0-9_-]{20,}|sk-(?:proj-)?[A-Za-z0-9]{32,}|gh[pousr]_[A-Za-z0-9]{30,}"
                    r"|github_pat_[A-Za-z0-9_]{30,}|AKIA[0-9A-Z]{16}|hf_[A-Za-z0-9]{30,}|xox[abpr]-[A-Za-z0-9-]{10,}"
                    r"|-----BEGIN [A-Z ]*PRIVATE KEY-----")
FRAME_META = ["id", "parent_frame_id", "root_frame_id", "agent_name", "status", "model", "effort",
              "input_tokens", "output_tokens", "cache_read_tokens", "cache_write_tokens", "total_cost",
              "created_at", "updated_at", "completed_at", "project_id", "name", "conversation_type",
              "delegate_name", "specialists_used", "is_hidden"]
FRAME_TEXT = ["input_data", "output_data", "context_data", "task_summary", "status_description"]


REVIEWER_PREFIX = "You are reviewing work an agent did in frame"


class QuoteFragments:
    """Exact removal of the agent's recorded quotes (L1_claims.csv, column quote), whatever their length
    in words, so that no quote of the claim tables survives in the history (the tables themselves carry
    only positions; tools/l1_quote_refs.py)."""

    def __init__(self, tables: list[str], min_chars: int = 20):
        self.k = min_chars
        frags = set()
        for t in tables:
            with open(t, encoding="utf-8-sig", newline="") as f:
                for r in csv.DictReader(f):
                    for p in re.split(r"\.\.\.|…", r.get("quote") or ""):
                        p = p.strip()
                        if len(p) >= min_chars:
                            frags.add(p)
        self.by_prefix: dict[str, list[str]] = {}
        for p in frags:
            self.by_prefix.setdefault(p[:min_chars], []).append(p)
        for v in self.by_prefix.values():
            v.sort(key=len, reverse=True)
        self.n_fragments = len(frags)

    def redact(self, s: str) -> tuple[str, int]:
        k, n, i, last, out = self.k, 0, 0, 0, []
        while i <= len(s) - k:
            cands = self.by_prefix.get(s[i:i + k])
            hit = next((f for f in cands if s.startswith(f, i)), None) if cands else None
            if hit:
                out.append(s[last:i])
                out.append(f"[recorded quote removed: {len(hit)} chars]")
                i += len(hit)
                last = i
                n += 1
            else:
                i += 1
        if not n:
            return s, 0
        out.append(s[last:])
        return "".join(out), n


def strip_reviewer_input(m, c: Counter):
    """The harness gives a reviewing agent a verbatim copy of the reviewed agent's transcript (including
    tool outputs). Keep the header (which frame, which window), drop the copy."""
    if not isinstance(m, dict) or m.get("role") != "user":
        return m
    blocks = m.get("content")
    items = blocks if isinstance(blocks, list) else [{"type": "text", "text": blocks}] if isinstance(blocks, str) else []
    for b in items:
        s = b.get("text") if isinstance(b, dict) and b.get("type") == "text" else None
        if isinstance(s, str) and s.startswith(REVIEWER_PREFIX):
            cut = s.find("\n## ")
            head = s[:cut] if 0 < cut <= 600 else s[:200]
            b["text"] = (head + f"\n\n[reviewer input removed: verbatim copy of the reviewed agent's transcript, "
                         f"including tool outputs; {len(s)} chars, sha256={h16(s)[:16]}]")
            c["reviewer inputs removed"] += 1
            c["reviewer input chars removed"] += len(s) - len(head)
    if isinstance(blocks, str) and items:
        m["content"] = items[0]["text"]
    return m


def is_tool_output(d: dict) -> bool:
    t = d.get("type")
    return isinstance(t, str) and (t == "tool_result" or t.endswith("_tool_result")) or d.get("role") == "tool"


def h16(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


class Sanitizer:
    def __init__(self, index, quotes: "QuoteFragments | None" = None):
        self.index = index
        self.quotes = quotes
        self.c = Counter()

    def text(self, s: str) -> str:
        if not s:
            return s
        st = s.lstrip()
        if st[:1] in "{[" and len(st) > 1:
            try:
                v = json.loads(s)
            except ValueError:
                pass
            else:
                self.c["json strings re-parsed"] += 1
                return json.dumps(self.value(v), ensure_ascii=False)
        if self.index is not None:
            s, n, ch = self.index.redact(s)
            self.c["verbatim passages removed"] += n
            self.c["verbatim chars removed"] += ch
        if self.quotes is not None:
            s, n = self.quotes.redact(s)
            self.c["recorded quotes removed"] += n
        s, n = SECRET.subn("[secret-like string removed]", s); self.c["secret-like strings removed"] += n
        s, n = EMAIL.subn("[e-mail removed]", s); self.c["e-mail addresses removed"] += n
        s, n = PRIV_IP.subn("[private IP removed]", s); self.c["private IPs removed"] += n
        return s

    def value(self, v):
        if isinstance(v, str):
            return self.text(v)
        if isinstance(v, list):
            return [self.value(x) for x in v]
        if not isinstance(v, dict):
            return v
        if is_tool_output(v):
            body = json.dumps(v.get("content", v.get("output", "")), ensure_ascii=False)
            self.c["tool outputs removed"] += 1
            self.c["tool output chars removed"] += len(body)
            keep = {k: v[k] for k in ("type", "tool_use_id", "is_error", "role", "name") if k in v}
            keep["content"] = {"removed": "tool output", "chars": len(body), "sha256": h16(body)}
            return keep
        out = {}
        for k, x in v.items():
            if k == "signature" or (v.get("type") == "redacted_thinking" and k == "data"):
                out[k] = "[removed]"; self.c["signatures/redacted thinking removed"] += 1
            elif v.get("type") == "base64" and k == "data":
                out[k] = "[image data removed]"; self.c["images removed"] += 1
            else:
                out[k] = self.value(x)
        return out


def connect(db: str) -> sqlite3.Connection:
    return sqlite3.connect(f"file:{db}?mode=ro", uri=True)


def frames_of(c: sqlite3.Connection, projects: list[str]) -> list[dict]:
    cols = [r[1] for r in c.execute("pragma table_info(frames)")]
    q = f"select * from frames where project_id in ({','.join('?' * len(projects))}) order by created_at"
    return [dict(zip(cols, r)) for r in c.execute(q, projects)]


def walk_types(v, path: str, types: Counter, sizes: Counter):
    if isinstance(v, dict):
        t = v.get("type")
        p = f"{path}{{type={t}}}" if isinstance(t, str) else path + "{}"
        if isinstance(t, str):
            types[t] += 1
        for k, x in v.items():
            walk_types(x, f"{p}.{k}", types, sizes)
    elif isinstance(v, list):
        for x in v:
            walk_types(x, path + "[]", types, sizes)
    elif isinstance(v, str):
        sizes[path] += len(v)


def cmd_inspect(a) -> int:
    c = connect(a.db)
    fr = frames_of(c, a.projects)
    print(json.dumps({"frames": len(fr), "by_project": Counter(f["project_id"] for f in fr),
                      "roots": sum(1 for f in fr if not f["parent_frame_id"])}, ensure_ascii=False))
    types, sizes, keys, n = Counter(), Counter(), Counter(), 0
    ids = [f["id"] for f in fr]
    for i in range(0, len(ids), 500):
        chunk = ids[i:i + 500]
        for (mj,) in c.execute(f"select msg_json from frame_messages where frame_id in ({','.join('?' * len(chunk))})", chunk):
            n += 1
            m = json.loads(mj)
            keys.update(m.keys() if isinstance(m, dict) else ["<non-dict>"])
            walk_types(m, "msg", types, sizes)
    fsz = Counter()
    for f in fr:
        for k in FRAME_TEXT:
            fsz[k] += len(f.get(k) or "")
    print(json.dumps({"messages": n, "top_keys": keys.most_common(), "block_types": types.most_common(),
                      "frame_text_chars": fsz,
                      "largest_string_paths": sizes.most_common(25)}, ensure_ascii=False, indent=1))
    return 0


def cmd_export(a) -> int:
    c = connect(a.db)
    index = None if a.no_verbatim else build_index(a.fulltext_dir, a.corpus_records, a.n)
    quotes = QuoteFragments(a.quote_tables, a.quote_min_chars) if a.quote_tables else None
    san = Sanitizer(index, quotes)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    pcols = [r[1] for r in c.execute("pragma table_info(projects)")]
    projs = []
    for r in c.execute(f"select * from projects where id in ({','.join('?' * len(a.projects))})", a.projects):
        p = dict(zip(pcols, r))
        projs.append({"id": p["id"], "name": p["name"], "created_at": p["created_at"],
                      "description": san.text(p.get("description") or ""),
                      "instructions": san.text(p.get("context") or "")})
    (out / "projects.json").write_text(json.dumps(projs, ensure_ascii=False, indent=1), encoding="utf-8")
    fr = frames_of(c, a.projects)
    by_root: dict[str, list[dict]] = {}
    for f in fr:
        by_root.setdefault(f["root_frame_id"] or f["id"], []).append(f)
    n_msg = 0
    for root, fs in by_root.items():
        pd = out / fs[0]["project_id"]
        pd.mkdir(exist_ok=True)
        with open(pd / f"{root}.jsonl", "w", encoding="utf-8") as g:
            for f in fs:
                meta = {k: f.get(k) for k in FRAME_META}
                for k in FRAME_TEXT:
                    meta[k] = san.text(f.get(k) or "")
                g.write(json.dumps({"kind": "frame", **meta}, ensure_ascii=False) + "\n")
                for idx, mj in c.execute("select idx, msg_json from frame_messages where frame_id=? order by idx", (f["id"],)):
                    n_msg += 1
                    msg = strip_reviewer_input(json.loads(mj), san.c)
                    g.write(json.dumps({"kind": "message", "frame_id": f["id"], "idx": idx,
                                        "msg": san.value(msg)}, ensure_ascii=False) + "\n")
    summary = {"projects": [p["id"] for p in projs], "conversations": len(by_root), "frames": len(fr),
               "messages": n_msg, "removed": dict(san.c),
               "verbatim_index": None if index is None else {"sources": len(index.sources), "n_words": index.n},
               "recorded_quote_fragments": None if quotes is None else {"n": quotes.n_fragments,
                                                                         "min_chars": quotes.k}}
    (out / "export_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=1))
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("inspect", "export"):
        s = sub.add_parser(name)
        s.add_argument("--db", required=True)
        s.add_argument("--projects", nargs="+", required=True)
        if name == "export":
            s.add_argument("--out", required=True)
            s.add_argument("--fulltext-dir", nargs="+", default=[])
            s.add_argument("--corpus-records", nargs="+", default=[])
            s.add_argument("--n", type=int, default=12)
            s.add_argument("--no-verbatim", action="store_true")
            s.add_argument("--quote-tables", nargs="*", default=[],
                           help="L1_claims.csv tables whose recorded quotes are removed wherever they appear")
            s.add_argument("--quote-min-chars", type=int, default=20)
    a = ap.parse_args(argv)
    return {"inspect": cmd_inspect, "export": cmd_export}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
