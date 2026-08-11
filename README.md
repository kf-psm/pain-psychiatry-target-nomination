# Shared Molecular Targets in Chronic Pain and Psychiatric Comorbidity

An agentic, benchmarked, reproducible **target-nomination pipeline** for molecular
pathways and cell-state programs shared between chronic pain and psychiatric
comorbidity (depression/anxiety).

> **Status: in progress.** This repository is being developed during the
> [Anthropic Claude Science Cohort](https://www.anthropic.com/news/claude-science-ai-workbench)
> (AI for Science), 1 Sep – 1 Dec 2026. The evaluation harness is complete and
> **frozen**; the nomination pipeline itself is under active development.

## What this is

Chronic pain and depression co-occur far beyond chance, but their *shared*
molecular substrate is scattered across databases and rarely integrated with
verifiable provenance. This project mines public data to nominate shared,
druggable targets — and, unusually for a discovery pipeline, commits to a
**quantitative, falsifiable success metric fixed in advance**.

**Primary metric:** `recall@k` (k = 50, 100) against a held-out set of 20
established shared targets, benchmarked against

1. a **random/null baseline** (exact hypergeometric), and
2. an **Open Targets baseline** (per-disease association scores combined by
   geometric mean).

Success requires beating **both**.

## Repository contents

```
eval/                        Evaluation harness (frozen; pre-registered)
├── gold_set.csv             Held-out positive set: 20 targets / 13 clusters
├── recall_at_k.py           Metric, exact tests, provenance hashing
├── opentargets_baseline.py  Baseline construction from Open Targets GraphQL API
├── validate_ranking.py      Contract check for pipeline output
└── README.md                Output-format contract and usage
preregistration/             Frozen analysis plan (registered before analysis)
```

## Why the harness is frozen

Several design choices materially move the reported numbers. For example,
**tie-handling convention alone shifted the baseline's recall@50 between 0.000
and 0.300** in synthetic tests. Choosing such conventions *after* seeing results
would be p-hacking. They are therefore fixed in advance and published here:

| Fixed in advance | Why it matters |
|---|---|
| Candidate universe (unscored genes rank last, not dropped) | Otherwise methods have different denominators |
| Tie handling (`pessimistic` default; both reported) | Prevents favourable re-ordering |
| HGNC symbol normalisation | Unresolved aliases silently *under*-estimate recall |
| k = 50, 100 | Prevents post-hoc selection of a favourable k |
| Integration-layer weights | Never tuned on the held-out set |
| Cluster sensitivity analysis | Three kynurenine enzymes derive from one source |
| Random seed (`20260901`) | Bootstrap reproducibility |

The held-out set is **isolated** from pipeline construction: neither the 20
targets nor their 14 source publications enter the evidence corpus.

## Quick start

```bash
pip install -r requirements.txt

# 0) verify API connectivity (GraphQL schema can change between versions)
python eval/opentargets_baseline.py --smoke

# 1) build the Open Targets baseline
python eval/opentargets_baseline.py --out out/opentargets_baseline.csv

# 2) check your pipeline output against the contract (stops on error)
python eval/validate_ranking.py out/pipeline_ranking.csv --gold eval/gold_set.csv

# 3) evaluate
python eval/recall_at_k.py \
    --ranking  out/pipeline_ranking.csv \
    --baseline out/opentargets_baseline.csv \
    --gold     eval/gold_set.csv \
    --universe out/universe_protein_coding.txt \
    --k 50 100 --out out/recall_report.json
```

See [`eval/README.md`](eval/README.md) for the output-format contract.

## Reproducibility

Every run records the SHA-256 of the gold set, the evaluation code, and the input
rankings in the report JSON. Matching these against the pre-registered hashes
demonstrates that nothing was altered after results were seen.

## Data sources

All analyses use **public data only**; no individual-level or restricted-access
data are included in this repository. Source databases (Open Targets, ChEMBL,
UniProt, Reactome, GEO, ClinVar) retain their own licences — see [`NOTICE`](NOTICE).

## Licence

Apache License 2.0 — see [`LICENSE`](LICENSE).

## Citation

See [`CITATION.cff`](CITATION.cff).

## Funding

Supported by the Anthropic **Claude Science Cohort** (AI for Science), with
compute credits from **Modal**.
