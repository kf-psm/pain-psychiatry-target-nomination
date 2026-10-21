---
name: pain-psychiatry-retrieval-gate
description: "Mandatory retrieval rules for the pain-psychiatry target-nomination project. Use for EVERY literature search, full-text fetch, or evidence-corpus write in this project. The project is pre-registered on OSF with a held-out gold set, so the papers that establish the gold targets must never enter the evidence corpus. All retrieved material passes through pipeline/retrieval_gate.py, which blocks a frozen deny-list and stamps what it lets through."
license: Apache-2.0
---

# Retrieval gate (pain-psychiatry target nomination)

This project nominates genes that may be shared substrates of chronic pain and
psychiatric comorbidity, and it is scored by **recall@k against a held-out gold
set of 20 targets**. The analysis plan is pre-registered, so the scoring is only
meaningful if the pipeline never saw the papers that establish those 20 targets.
**18 papers / 53 identifiers are on a frozen deny-list.** If any of them reaches
the evidence corpus, recall@k rises for a circular reason and the result is worth
nothing.

That is why retrieval in this project is not free-form. It is not a matter of
being careful — it is a mechanical constraint with a checkable trace.

## The one rule that matters

**Nothing enters the evidence corpus except through `pipeline/retrieval_gate.py`.**

Search wherever you like. But a paper you found is not evidence until the gate
has accepted it, because the scoring code reads **only** `out/corpus_records.jsonl`
and calls `assert_gated()` on every record before it computes anything. A record
without the gate's `_gate` stamp aborts the analysis. So material that bypasses
the gate does not quietly contaminate the score — it simply is not in the corpus.

## How to use it

Pipe every result set through the gate before you reason over it:

```bash
cat hits.json | python pipeline/retrieval_gate.py ingest-search \
    --caller litreview.search_openalex --query "airway inflammation atopic dermatitis" > kept.json
```

It accepts a JSON array, or an object with a `results` / `records` / `items` /
`data` / `hits` list, so the raw response from most APIs can go in unmodified.
It prints the accepted records and reports how many it blocked on stderr.

Before fetching any full text, PDF, or XML — including when you already have the
URL and are not going through a search step:

```bash
python pipeline/retrieval_gate.py check-fulltext \
    --identifier 10.1000/example.doi --url "$URL" --caller litreview.fetch
# exit 0 = ALLOW, exit 3 = BLOCK
```

From Python:

```python
from retrieval_gate import RetrievalGate, assert_gated, load_corpus
gate = RetrievalGate()
kept = gate.ingest_search(api_records, caller="ws_d.search", query=q)
if gate.ingest_fulltext(doi, url, caller="ws_d.fetch"):
    text = fetch(url)
```

To see the audit counters at any time: `python pipeline/retrieval_gate.py summary`.
To check the whole corpus: `python pipeline/retrieval_gate.py verify-corpus`.

## Things that will invalidate the pre-registration

- **Do not look for the gold set or its sources.** Do not open `eval/gold_set.csv`,
  do not search for "the papers behind the gold targets", and do not try to infer
  which genes are in it. The registered stopping rule caps how many processes may
  read that file, and the development-period budget is **zero**.
- **Do not work around the gate when it raises.** `GateError` means the deny-list
  could not be loaded or came back empty. That is a stop condition, not an
  inconvenience — a run with an empty deny-list blocks nothing and looks fine.
  Report the error and stop.
- **Do not reimplement identifier normalization.** `eval/denylist_filter.py` is the
  only implementation, and it is frozen with a registered SHA-256. A second copy
  means one of them lets something through.
- **Do not write to the corpus directly.** No `echo >> out/corpus_records.jsonl`,
  no hand-edited JSONL. `assert_gated()` will catch it, but by then the run is wasted.

## Do not patch the platform to achieve this

`~/.claude-science/runtime/<version>/skills/` is **deleted and replaced on every
upgrade** (measured 2026-10-09: the 0.1.41 directory installed in August is gone,
only `0.1.60-release` remains), and `~/.claude-science/orgs/<uuid>/skills/` is
re-synced. Editing `literature-review/kernel.py` — or importing it by a
version-pinned path — produces a control that works today and is silently absent
after the next update. The gate deliberately depends on nothing inside Claude
Science; it sits on the corpus boundary instead.

## The limit of this control, stated plainly

The gate cannot stop you from *reading* a deny-listed paper through `web_search`
or an MCP connector, because those run outside its process. What it guarantees is
narrower and is the thing that matters for the pre-registration: **such material
cannot enter the corpus, and therefore cannot enter the score.** Detection of any
leak is a separate backstop — `eval/audit_gold_contamination.py` scans the
pipeline tree for deny-listed identifiers before the ranking is frozen.

If you notice that you have read something on the deny-list, say so explicitly.
The registered procedure is to **report contamination and discuss its effect**,
never to quietly rebuild the ranking.
