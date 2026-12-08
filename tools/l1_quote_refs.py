#!/usr/bin/env python
"""
l1_quote_refs.py — replace the verbatim quotes of the literature layer by references into the
article full text, and restore them.

Why this exists
  The reading agent of the literature layer (L1) recorded, for every claim, a verbatim excerpt
  ("quote") from the open-access full text of the article (pipeline/layer_L1_literature.py;
  L1_claims.csv). The scoring step accepts a claim only if its quote is found in the full text.
  The excerpts are third-party text under article-specific licences, so the deposited tables do
  not contain them. Instead, each quote is replaced by the character positions of its fragments
  in the full text, with the SHA-256 of the original quote. Anyone who re-downloads the same
  full texts from Europe PMC can restore the quotes and re-run the scoring.

Subcommands
  encode  L1_claims.csv + the full texts       -> L1_claims_quote_refs.csv  (no quote text)
  fetch   fulltext_index.jsonl                 -> fulltext/<PMID>.xml and .txt from Europe PMC;
                                                  both are checked against the recorded SHA-256
  decode  L1_claims_quote_refs.csv + full texts -> L1_claims.csv with the quotes restored

Reference format (column quote_ref; JSON)
  {"m": "raw", "f": [[start, end, lead, trail], ...], "sep": ["...", ...]}
      Each fragment is text[start:end] of the rendered full text (pipeline/jats_text.py,
      renderer jats_text/1.0, i.e. the fulltext/<PMID>.txt whose SHA-256 is txt_sha256 in
      fulltext_index.jsonl). lead/trail are the whitespace that surrounded the fragment in the
      quote, and sep are the ellipses between fragments. Restoration is byte-for-byte.
  {"m": "norm", "f": [[start, end], ...]}
      The quote is not a literal substring of the text but matches after the normalisation used
      by the scoring step (norm_text: Unicode NFKC, dashes and quotation marks unified, whitespace
      collapsed, case folded). Offsets are into norm_text(text). The restored quote is the
      normalised form; it passes the same check (quote_in_text) as the original.
  {"m": "none"}
      The quote could not be located in the text (e.g. a claim rejected by the critic for this
      reason, or an article without full text). Restored as a placeholder that contains the
      SHA-256 of the original; the scoring step never accepts such a claim.
  {"m": "empty"}
      The quote was empty.
  quote_sha256 / quote_len: SHA-256 (UTF-8) and length in characters of the original quote.

Free-text columns (location, reason; also the reason column of L1_screening.csv)
  The agent sometimes copied article sentences into these columns too. Every run of >= 12 words
  that also occurs in an article of the corpus (tools/verbatim_spans.py), and every repetition of
  a recorded quote (fragments of >= 20 characters; the table's own quotes and those of the tables
  given with --quote-tables), is replaced by
    ⟦t:start:end⟧          if it is a literal substring of the row's own full text (restored by decode)
    ⟦x:length:sha256-16⟧   otherwise (copied from an abstract or another article; not restorable)

Usage
  python tools/l1_quote_refs.py encode --claims L1_claims.csv L1_screening.csv --fulltext-dir fulltext \
      --index fulltext_index.jsonl --corpus-records corpus_records.jsonl \
      --out L1_claims_quote_refs.csv L1_screening_refs.csv
  python tools/l1_quote_refs.py fetch  --index fulltext_index.jsonl --out-dir fulltext
  python tools/l1_quote_refs.py decode --refs L1_claims_quote_refs.csv --fulltext-dir fulltext \
      --index fulltext_index.jsonl --out L1_claims.csv      (the same for L1_screening_refs.csv)

Only the Python standard library is needed (plus pipeline/ of this repository).
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
import time
import urllib.request
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(REPO / "pipeline"))
from jats_text import RENDERER_VERSION, jats_to_text  # noqa: E402
from layer_L1_literature import norm_text, quote_in_text  # noqa: E402

SEP_RE = re.compile(r"(\.\.\.|…)")
FULLTEXT_URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML"
csv.field_size_limit(10**9)


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def load_index(p: Path) -> dict[str, dict]:
    idx = {}
    for line in p.read_text(encoding="utf-8").splitlines():
        if line.strip():
            r = json.loads(line)
            idx[str(r["pmid"])] = r
    return idx


class Texts:
    """Full texts by PMID, read from <dir>/<PMID>.txt and checked against fulltext_index.jsonl."""

    def __init__(self, fulltext_dir: Path, index: dict[str, dict]):
        self.dir, self.index, self.cache, self.problems = fulltext_dir, index, {}, Counter()

    def get(self, pmid: str) -> str | None:
        if pmid in self.cache:
            return self.cache[pmid]
        text = None
        ent = self.index.get(pmid)
        p = self.dir / f"{pmid}.txt"
        if not ent or ent.get("status") != "ok":
            self.problems["no full text in index"] += 1
        elif not p.exists():
            self.problems["text file missing"] += 1
        else:
            b = p.read_bytes()
            if sha256_bytes(b) != ent["txt_sha256"]:
                self.problems["text SHA-256 mismatch"] += 1
            else:
                text = b.decode("utf-8")
        self.cache[pmid] = text
        return text


def placeholder(h: str) -> str:
    return f"[quote not located in the full text; sha256={h}]"


def encode_quote(quote: str, text: str | None) -> dict:
    if not quote:
        return {"m": "empty"}
    if text is None:
        return {"m": "none"}
    pieces = SEP_RE.split(quote)              # fragment, sep, fragment, sep, ...
    frags, seps = pieces[0::2], pieces[1::2]
    out, pos, ok = [], 0, True
    for fr in frags:
        core = fr.strip()
        lead = fr[: len(fr) - len(fr.lstrip())]
        trail = fr[len(fr.rstrip()):] if core else ""
        if not core:
            out.append([-1, -1, lead, ""])
            continue
        i = text.find(core, pos)
        if i < 0:
            ok = False
            break
        out.append([i, i + len(core), lead, trail])
        pos = i + len(core)
    if ok:
        return {"m": "raw", "f": out, "sep": seps}
    tn = norm_text(text)
    parts = [norm_text(p) for p in re.split(r"\.\.\.|…", quote)]
    parts = [p for p in parts if p]
    spans, pos = [], 0
    for p in parts:
        i = tn.find(p, pos)
        if i < 0:
            return {"m": "none"}
        spans.append([i, i + len(p)])
        pos = i + len(p)
    return {"m": "norm", "f": spans} if spans else {"m": "none"}


def decode_quote(ref: dict, text: str | None, h: str) -> str:
    m = ref["m"]
    if m == "empty":
        return ""
    if m == "none":
        return placeholder(h)
    if text is None:
        raise ValueError("full text needed but not available")
    if m == "raw":
        s = []
        for k, (a, b, lead, trail) in enumerate(ref["f"]):
            s.append(lead + ("" if a < 0 else text[a:b]) + trail)
            if k < len(ref["sep"]):
                s.append(ref["sep"][k])
        return "".join(s)
    if m == "norm":
        tn = norm_text(text)
        return " ... ".join(tn[a:b] for a, b in ref["f"])
    raise ValueError(f"unknown mode {m!r}")


def read_rows(p: Path) -> tuple[list[str], list[dict]]:
    with open(p, encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f)
        return list(r.fieldnames or []), list(r)


def write_rows(p: Path, cols: list[str], rows: list[dict]) -> None:
    with open(p, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


TOKEN_T = re.compile("\u27e6t:(\\d+):(\\d+)\u27e7")
TOKEN_X = re.compile("\u27e6x:\\d+:[0-9a-f]+\u27e7")
FREE_COLS = ("location", "reason")


class QuoteSpans:
    """The table's own recorded quotes (fragments of >= 20 characters): the agent sometimes repeated a
    short quote (fewer than 12 words) in the location or reason column."""

    def __init__(self, rows: list[dict], k: int = 20):
        self.k, self.by = k, {}
        frags = {p.strip() for r in rows for p in re.split(r"\.\.\.|…", r.get("quote") or "") if len(p.strip()) >= k}
        for p in frags:
            self.by.setdefault(p[:k], []).append(p)
        for v in self.by.values():
            v.sort(key=len, reverse=True)

    def spans(self, s: str) -> list[tuple[int, int, str]]:
        out, i = [], 0
        while i <= len(s) - self.k:
            c = self.by.get(s[i:i + self.k])
            hit = next((f for f in c if s.startswith(f, i)), None) if c else None
            if hit:
                out.append((i, i + len(hit), "recorded quote"))
                i += len(hit)
            else:
                i += 1
        return out


def _merge(a: list, b: list) -> list:
    """Union of character spans (start, end, source), overlapping spans merged."""
    out = []
    for s, e, src in sorted(a + b):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e), out[-1][2])
        else:
            out.append((s, e, src))
    return out


def encode_free(v: str, text: str | None, vidx, qspans: "QuoteSpans | None" = None) -> tuple[str, int, int, int]:
    """Replace verbatim runs in a free-text value. Returns (value, restorable, removed, removed_chars)."""
    if not v or (vidx is None and qspans is None):
        return v, 0, 0, 0
    sp = _merge(vidx.spans(v) if vidx is not None else [], qspans.spans(v) if qspans is not None else [])
    if not sp:
        return v, 0, 0, 0
    out, pos, nt, nx, cx = [], 0, 0, 0, 0
    for a, b, _src in sp:
        seg = v[a:b]
        out.append(v[pos:a])
        i = text.find(seg) if text else -1
        if i >= 0:
            out.append(f"\u27e6t:{i}:{i + len(seg)}\u27e7")
            nt += 1
        else:
            out.append(f"\u27e6x:{len(seg)}:{sha256_bytes(seg.encode('utf-8'))[:16]}\u27e7")
            nx += 1
            cx += len(seg)
        pos = b
    out.append(v[pos:])
    return "".join(out), nt, nx, cx


def decode_free(v: str, text: str | None) -> str:
    if not v or text is None or "\u27e6t:" not in v:
        return v
    return TOKEN_T.sub(lambda m: text[int(m.group(1)):int(m.group(2))], v)


def encode_table(src: Path, dst: Path, texts: "Texts", vidx, extra_quote_rows: list | None = None) -> int:
    cols, rows = read_rows(src)
    has_quote = "quote" in cols
    free = [c for c in FREE_COLS if c in cols]
    if has_quote:
        qi = cols.index("quote")
        out_cols = cols[:qi] + ["quote_ref", "quote_sha256", "quote_len"] + cols[qi + 1:]
    else:
        out_cols = list(cols)
    stats, free_stats, out = Counter(), {c: Counter() for c in free}, []
    qrows = (rows if has_quote else []) + (extra_quote_rows or [])
    qspans = QuoteSpans(qrows) if qrows else None
    for r in rows:
        text = texts.get(r["pmid"])
        o = {k: v for k, v in r.items() if k != "quote"}
        if has_quote:
            q = r["quote"] or ""
            h = sha256_bytes(q.encode("utf-8"))
            ref = encode_quote(q, text)
            # self-check: restoring with the same text must give the original (raw), or pass the
            # same check as the original (norm), or be unlocatable in both (none)
            back = decode_quote(ref, text, h)
            if ref["m"] == "raw" and back != q:
                stats["SELF-CHECK FAILED (raw)"] += 1
            if ref["m"] in ("norm", "none") and text is not None:
                if quote_in_text(back, norm_text(text)) != quote_in_text(q, norm_text(text)):
                    stats[f"SELF-CHECK FAILED ({ref['m']})"] += 1
            stats[f"mode={ref['m']} verdict={r.get('verdict', '')}"] += 1
            o.update(quote_ref=json.dumps(ref, ensure_ascii=False, separators=(",", ":")),
                     quote_sha256=h, quote_len=len(q))
        for c in free:
            v = r.get(c) or ""
            new, nt, nx, cx = encode_free(v, text, vidx, qspans)
            if new != v:
                free_stats[c]["fields changed"] += 1
                free_stats[c]["restorable spans"] += nt
                free_stats[c]["removed spans (not restorable)"] += nx
                free_stats[c]["removed chars"] += cx
                if nx == 0 and decode_free(new, text) != v:
                    stats[f"SELF-CHECK FAILED ({c})"] += 1
            o[c] = new
        out.append(o)
    write_rows(dst, out_cols, out)
    print(json.dumps({"table": str(src), "out": str(dst), "rows": len(rows),
                      "quote_modes": dict(sorted(stats.items())),
                      "free_text": {c: dict(v) for c, v in free_stats.items()},
                      "text_problems": dict(texts.problems), "renderer": RENDERER_VERSION}, ensure_ascii=False))
    return 1 if any(k.startswith("SELF-CHECK") for k in stats) else 0


def cmd_encode(a) -> int:
    if len(a.claims) != len(a.out):
        sys.exit("--claims and --out need the same number of files")
    texts = Texts(Path(a.fulltext_dir), load_index(Path(a.index)))
    vidx = None
    if not a.no_free_text:
        sys.path.insert(0, str(HERE))
        from verbatim_spans import build_index
        vidx = build_index([a.fulltext_dir], a.corpus_records, a.n)
    extra = []
    for t in a.quote_tables:
        extra += [{"quote": r.get("quote", "")} for r in read_rows(Path(t))[1]]
    rc = 0
    for src, dst in zip(a.claims, a.out):
        rc |= encode_table(Path(src), Path(dst), texts, vidx, extra)
    return rc


def cmd_decode(a) -> int:
    cols, rows = read_rows(Path(a.refs))
    texts = Texts(Path(a.fulltext_dir), load_index(Path(a.index)))
    has_ref = "quote_ref" in cols
    if has_ref:
        qi = cols.index("quote_ref")
        out_cols = cols[:qi] + ["quote"] + [c for c in cols[qi + 1:] if c not in ("quote_sha256", "quote_len")]
    else:
        out_cols = list(cols)
    stats, out = Counter(), []
    for r in rows:
        o = {k: v for k, v in r.items() if k not in ("quote_ref", "quote_sha256", "quote_len")}
        ref = json.loads(r["quote_ref"]) if has_ref else None
        need = (ref is not None and ref["m"] in ("raw", "norm")) or any("⟦t:" in (v or "") for v in r.values())
        text = texts.get(r["pmid"]) if need else None
        if ref is not None:
            if ref["m"] in ("raw", "norm") and text is None:
                q, tag = placeholder(r["quote_sha256"]), "missing text"
            else:
                q = decode_quote(ref, text, r["quote_sha256"])
                ok = sha256_bytes(q.encode("utf-8")) == r["quote_sha256"]
                tag = {"raw": "exact" if ok else "RAW MISMATCH", "norm": "normalised form",
                       "none": "placeholder", "empty": "exact"}[ref["m"]]
            stats[f"quote: {tag}"] += 1
            o["quote"] = q
        for c in FREE_COLS:
            if o.get(c):
                v = decode_free(o[c], text)
                if "⟦t:" in v:
                    stats[f"{c}: missing text"] += 1
                if TOKEN_X.search(v):
                    stats[f"{c}: fields keeping non-restorable removed passages"] += 1
                o[c] = v
        out.append(o)
    write_rows(Path(a.out), out_cols, out)
    print(json.dumps({"rows": len(rows), "restored": dict(stats), "text_problems": dict(texts.problems)},
                     ensure_ascii=False, indent=1))
    return 1 if stats.get("quote: RAW MISMATCH") or stats.get("quote: missing text") else 0


def cmd_fetch(a) -> int:
    idx = load_index(Path(a.index))
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    stats = Counter()
    for pmid, ent in sorted(idx.items(), key=lambda kv: int(kv[0])):
        if ent.get("status") != "ok":
            continue
        xml_p, txt_p = out / f"{pmid}.xml", out / f"{pmid}.txt"
        if txt_p.exists() and sha256_bytes(txt_p.read_bytes()) == ent["txt_sha256"]:
            stats["already present"] += 1
            continue
        url = FULLTEXT_URL.format(pmcid=ent["pmcid"])
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "l1_quote_refs.py (research reproduction)"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                body = resp.read()
        except Exception as e:                    # noqa: BLE001
            stats[f"download failed ({type(e).__name__})"] += 1
            continue
        xml_p.write_bytes(body)
        text = jats_to_text(body)
        tb = text.encode("utf-8")
        txt_p.write_bytes(tb)
        stats["xml identical" if sha256_bytes(body) == ent["xml_sha256"] else "xml changed"] += 1
        stats["text identical" if sha256_bytes(tb) == ent["txt_sha256"] else "TEXT CHANGED"] += 1
        time.sleep(a.sleep)
    print(json.dumps(dict(stats), ensure_ascii=False, indent=1))
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("encode")
    e.add_argument("--claims", nargs="+", required=True, help="L1_claims.csv and/or L1_screening.csv tables")
    e.add_argument("--fulltext-dir", required=True)
    e.add_argument("--index", required=True)
    e.add_argument("--out", nargs="+", required=True)
    e.add_argument("--corpus-records", nargs="*", default=[],
                   help="corpus_records.jsonl (abstracts), used to detect copies in the free-text columns")
    e.add_argument("--n", type=int, default=12)
    e.add_argument("--no-free-text", action="store_true")
    e.add_argument("--quote-tables", nargs="*", default=[],
                   help="further L1_claims tables whose recorded quotes are also replaced in the free-text columns")
    d = sub.add_parser("decode")
    d.add_argument("--refs", required=True)
    d.add_argument("--fulltext-dir", required=True)
    d.add_argument("--index", required=True)
    d.add_argument("--out", required=True)
    f = sub.add_parser("fetch")
    f.add_argument("--index", required=True)
    f.add_argument("--out-dir", required=True)
    f.add_argument("--sleep", type=float, default=0.5)
    a = ap.parse_args(argv)
    return {"encode": cmd_encode, "decode": cmd_decode, "fetch": cmd_fetch}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
