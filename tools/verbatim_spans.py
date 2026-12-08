#!/usr/bin/env python
"""
verbatim_spans.py — find (and remove) passages copied verbatim from the article corpus.

Used to prepare the OSF deposit: the reading agent's records (free-text fields of its tables and
its conversation history) may contain sentences copied from the open-access articles it read.
Those are third-party text, so before depositing, every run of at least N consecutive words that
also occurs in an article of the corpus (full text or abstract) is replaced by a marker that
states the source PMID, the length and the SHA-256 of the removed passage.

Matching: words are runs of letters/digits (regex \\w+), compared after Unicode NFKC
normalisation and case folding, so retyped quotation marks, dashes or spacing do not hide a
copy. N = 12 by default (short technical phrases recur across papers; 12 words do not).

CLI (prints counts only, never the passages):
  python tools/verbatim_spans.py scan-csv --fulltext-dir DIR [DIR ...] --corpus-records FILE [...] \
      --csv FILE --columns reason location
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

WORD = re.compile(r"\w+")
csv.field_size_limit(10**9)


def _norm(tok: str) -> str:
    return unicodedata.normalize("NFKC", tok).casefold()


class CorpusIndex:
    def __init__(self, n: int = 12):
        self.n = n
        self.grams: dict[int, int] = {}          # hash of n-gram -> index into self.sources
        self.sources: list[str] = []
        self._seen_texts: set[str] = set()

    def add(self, source: str, text: str) -> None:
        h = hashlib.sha256(text.encode("utf-8")).hexdigest()
        if h in self._seen_texts:
            return
        self._seen_texts.add(h)
        sid = len(self.sources)
        self.sources.append(source)
        toks = [_norm(m.group()) for m in WORD.finditer(text)]
        for i in range(len(toks) - self.n + 1):
            self.grams.setdefault(hash(" ".join(toks[i:i + self.n])), sid)

    def spans(self, s: str) -> list[tuple[int, int, str]]:
        """Character spans [start, end) of s covered by verbatim runs of >= n words, with a source."""
        if not s or len(s) < 40:
            return []
        ms = list(WORD.finditer(s))
        toks = [_norm(m.group()) for m in ms]
        n = self.n
        cover = [None] * len(toks)
        for i in range(len(toks) - n + 1):
            sid = self.grams.get(hash(" ".join(toks[i:i + n])))
            if sid is not None:
                for j in range(i, i + n):
                    if cover[j] is None:
                        cover[j] = sid
        out, i = [], 0
        while i < len(toks):
            if cover[i] is None:
                i += 1
                continue
            j = i
            while j + 1 < len(toks) and cover[j + 1] is not None:
                j += 1
            out.append((ms[i].start(), ms[j].end(), self.sources[cover[i]]))
            i = j + 1
        return out

    def redact(self, s: str) -> tuple[str, int, int]:
        """Return (redacted string, number of spans, characters removed)."""
        sp = self.spans(s)
        if not sp:
            return s, 0, 0
        parts, pos, removed = [], 0, 0
        for a, b, src in sp:
            seg = s[a:b]
            parts.append(s[pos:a])
            parts.append(f"[verbatim passage from {src} removed: {len(seg)} chars, "
                         f"sha256={hashlib.sha256(seg.encode('utf-8')).hexdigest()[:16]}]")
            pos, removed = b, removed + len(seg)
        parts.append(s[pos:])
        return "".join(parts), len(sp), removed


def build_index(fulltext_dirs: list[str], corpus_records: list[str], n: int = 12) -> CorpusIndex:
    idx = CorpusIndex(n)
    for d in fulltext_dirs:
        for p in sorted(Path(d).glob("*.txt")):
            idx.add(f"PMID {p.stem} (full text)", p.read_text(encoding="utf-8", errors="replace"))
    for f in corpus_records:
        for line in Path(f).read_text(encoding="utf-8").splitlines():
            if line.strip():
                r = json.loads(line)
                if r.get("abstract"):
                    idx.add(f"PMID {r.get('pmid')} (abstract)", r["abstract"])
    return idx


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("scan-csv")
    s.add_argument("--fulltext-dir", nargs="+", default=[])
    s.add_argument("--corpus-records", nargs="+", default=[])
    s.add_argument("--csv", nargs="+", required=True)
    s.add_argument("--columns", nargs="+", required=True)
    s.add_argument("--n", type=int, default=12)
    a = ap.parse_args(argv)
    idx = build_index(a.fulltext_dir, a.corpus_records, a.n)
    print(json.dumps({"sources": len(idx.sources), "ngrams": len(idx.grams)}))
    for f in a.csv:
        with open(f, encoding="utf-8-sig", newline="") as fh:
            rows = list(csv.DictReader(fh))
        for col in a.columns:
            if rows and col not in rows[0]:
                continue
            n_rows = n_sp = n_ch = tot = 0
            for r in rows:
                v = r.get(col) or ""
                tot += len(v)
                sp = idx.spans(v)
                if sp:
                    n_rows += 1
                    n_sp += len(sp)
                    n_ch += sum(b - a for a, b, _ in sp)
            print(json.dumps({"csv": f, "column": col, "rows": len(rows), "rows_with_verbatim": n_rows,
                              "spans": n_sp, "verbatim_chars": n_ch, "all_chars": tot}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
