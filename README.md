# Shared Molecular Targets in Chronic Pain and Psychiatric Comorbidity

An agentic, benchmarked, reproducible **target-nomination pipeline** for molecular
pathways and cell-state programs shared between chronic pain and psychiatric
comorbidity (depression/anxiety), together with the code and sealed materials of
its **pre-registered evaluation**.

> **Status (December 2026): evaluation complete; manuscript in preparation.**
> The analysis plan was registered on OSF before any ranking was generated:
> [doi:10.17605/OSF.IO/KDJ37](https://doi.org/10.17605/OSF.IO/KDJ37)
> (registered 2026-10-29; registration updates approved 2026-11-28 and 2026-12-02).
> All pre-registered evaluation runs have been performed. The outputs of those runs
> are deposited on Zenodo (see [Deposited results](#deposited-results)).
> The registration (§10-8 ⑰) committed to publishing this repository within 14 days
> after the freeze of 2026-11-14; it was published later, in December 2026. This
> delay is recorded as a deviation and reported in the manuscript.

## What this is

Chronic pain and depression co-occur far beyond chance, but their *shared*
molecular substrate is scattered across databases and rarely integrated with
verifiable provenance. This project mines public data to nominate shared,
druggable targets — and, unusually for a discovery pipeline, commits to a
**quantitative, falsifiable success metric fixed in advance**.

**Primary metric:** `recall@k` (k = 50, 100) against a held-out set of 20
established shared targets (13 clusters), benchmarked against

1. a **random/null baseline** (exact hypergeometric), and
2. an **Open Targets baseline** (per-disease association scores combined by
   geometric mean; Open Targets Platform release 26.06, frozen in
   `eval/frozen/`).

The registered success criterion requires beating **both** baselines at **both**
k = 50 and k = 100 (all four null hypotheses rejected; intersection–union test).
Further comparators — a PubMed co-occurrence baseline, an Open Targets baseline
without literature evidence, closed-book language-model baselines, and external
gene sets — are specified in the registration and its two updates.

## Repository contents

```
pipeline/                     Nomination pipeline: evidence layers and their combination
├── layer_L1_literature.py    Literature layer (L1), with the retrieval gate
├── layer_L2_pathway.py       Pathway/interaction layer (L2; MAGMA, Reactome, UniProt)
├── layer_L3_expression.R     Expression layer (L3; DESeq2 + apeglm)
└── combine_layers.py         Combination of the layers into one ranking
eval/                         Evaluation harness (frozen; pre-registered)
├── gold_set.csv              Held-out positive set: 20 targets / 13 clusters (sealed until this release)
├── recall_at_k.py            Metric, exact tests, provenance hashing
├── validate_ranking.py       Contract check for pipeline output
├── frozen/                   Open Targets 26.06 baseline used in all registered runs
├── opentargets_local_26.06/  Local deployment of Open Targets Platform 26.06
└── README.md                 Output-format contract and usage (Japanese)
env/                          Recorded runtime environment (conda, pip, R, MAGMA, OS)
preregistration/              Registered texts, OSF API snapshots, sealed records
tools/                        Deposit tools: restoring the agent's quotes (l1_quote_refs.py),
                              removing verbatim article text, exporting the agent history
demo/                         Single-cell (scVI) feasibility demo
pilot/                        Decoy-corpus pilot of the blocking mechanism
```

Most comments and internal records are in Japanese; the registered texts are in
English (`preregistration/osf_registration_clean_en.md`) and Japanese.

## Why the harness is frozen

Several design choices materially move the reported numbers. For example,
**tie-handling convention alone shifted the baseline's recall@50 between 0.000
and 0.300** in synthetic tests. Choosing such conventions *after* seeing results
would be p-hacking. They were therefore fixed in advance:

| Fixed in advance | Why it matters |
|---|---|
| Candidate universe (unscored genes rank last, not dropped) | Otherwise methods have different denominators |
| Tie handling (`pessimistic` default; both reported) | Prevents favourable re-ordering |
| HGNC symbol normalisation | Unresolved aliases silently *under*-estimate recall |
| k = 50, 100 | Prevents post-hoc selection of a favourable k |
| Integration-layer weights | Never tuned on the held-out set |
| Cluster-level sensitivity analysis | Some held-out targets derive from the same source publication |
| Random seed (`20260901`) | Bootstrap reproducibility |

**Isolation of the held-out set.** The source publications of the held-out set
(18 publications, 53 identifiers) are blocked at both the search and the
full-text retrieval stages, and every retrieved document is logged in a manifest
that is checked against this deny-list. This isolates the held-out set from the
pipeline's evidence corpus only. It does not — and in principle cannot —
isolate it from the pre-training data of the language model; the registration
discusses this limitation (§4-3).

## Sealed files (commit–reveal)

At registration, eight files that name the held-out targets or their source
publications were committed to this repository but kept private; only their
SHA-256 values were published in the registration (§10-1). They are released
here unchanged. To check them, compare the values below **with the registration
itself** (do not rely on this README alone):

| File | SHA-256 (registration §10-1) |
|---|---|
| `eval/gold_set.csv` | `06adf91b3e35c017fb9675ad80a7b3cd5745bdc440141c36d0e153711f15beb5` |
| `eval/denylist_gold_sources.txt` | `7f4751dcc6c65e2b6492894989b4556747b78a0410aa2cf8abce62c7569423f1` |
| `preregistration/sealed_codes.tsv` | `1955262221799ff06aac315a170bebe8a30a5c3383b2fcfb3a15beff102bceb5` |
| `preregistration/gold_set_construction_record_ja.md` | `3e2d716417d2aa4403a16fb025f01530309fa2021e7cd595f5b76ac1143767d3` |
| `preregistration/recoverable_targets.tsv` | `d51ff941233aaca9b33959764520daea588d8010ff1f76fbd34acb12f70ccbdb` |
| `preregistration/recoverable_search_log.jsonl` | `0267e20ad9f13191ad545b225c44a4e5752c6a5974fb26969a0bef9c3dc87aa7` |
| `preregistration/recoverable_judgments_20261022.tsv` | `7449080140be14cebf18d9c42fb4e76b0ed038a21aca58bf58ba7ee05948c2ec` |
| `preregistration/supplement_recoverable_judgements_ja.md` | `8bf4b34e214750ef4b58e2dcc7a1e8ce61d9f41291ae3d9db69dcf32154e3536` |

```bash
sha256sum -c preregistration/sealed_files.sha256
# or, on any platform:
python -c "import hashlib,sys;[print(hashlib.sha256(open(f,'rb').read()).hexdigest(),f) for f in sys.argv[1:]]" eval/gold_set.csv
```

The repository stores all files with LF line endings (`.gitattributes`), so the
values are the same on every platform.

## Commit identifiers and the registered commit

The registration records the commit `732de60526c02c231550c7150143ead96f76e27c`.
Before publication, the author e-mail address in ten commits made before the
registration (2026-08-11 to 2026-10-02) was replaced by a GitHub no-reply
address, for privacy. Because a git commit identifier is computed from all
earlier commits, **every commit identifier changed; file contents did not**.

- The registered commit is `1240341cab226ef6abf9a7cf65178db80d1d8548` in this
  history. Its tree (the snapshot of all files) is unchanged:
  `37b61d49d6319eea78d3bde4a40f7aca23af3f47`.
- [`preregistration/commit_map_prepublication.tsv`](preregistration/commit_map_prepublication.tsv)
  lists, for all 85 commits, the original identifier, the published identifier,
  and their common tree.
- Check: `git rev-parse 1240341cab226ef6abf9a7cf65178db80d1d8548^{tree}`
  prints `37b61d49d6319eea78d3bde4a40f7aca23af3f47`.
- The original, unaltered history is retained by the author and is provided to
  journal editors and reviewers on request; it is not public because it contains
  a personal e-mail address.

This change is a deviation from the registration (§10-8 ⑰) and is reported in
the manuscript.

## Deposited results

The outputs promised in the registration (§10-8) that are not part of this
repository — full rankings of all methods, evaluation reports (including failed
runs and console logs), contamination audits, blocking logs, retrieval
manifests, the PubMed co-occurrence query set, ranking-version logs, the three
re-runs, the exploratory analyses, and the reading agent's tables and
conversation history — are deposited, with SHA-256 checksums, at:

**Zenodo: [doi:10.5281/zenodo.24962872](https://doi.org/10.5281/zenodo.24962872)** (linked to the
registration as a resource)

The registration promised these as OSF deposits. OSF is phasing out its project
workspaces (no new components since 2026-11-16; projects become read-only on
2027-02-19) and recommends depositing outputs in an external repository that
issues a DOI and linking that DOI to the registration. This change of location
is recorded as a deviation and reported in the manuscript.

Third-party raw data (GWAS summary statistics, GWAS Catalog, MGI, MAGMA
reference and intermediate files) are not redistributed; the scripts that
obtain them, their versions and their checksums are provided instead.

Third-party text is not redistributed either: the full texts and abstracts of
the articles read by the agent, the verbatim quotes in the agent's claim
tables, and the tool outputs in its conversation history. Each quote is
replaced by its character positions in the full text and its SHA-256;
`tools/l1_quote_refs.py` re-downloads the same full texts from Europe PMC
(checked against the recorded SHA-256) and restores the quotes, so the
literature-layer scoring can be re-run.

## Reproducing the evaluation

```bash
pip install -r requirements.txt

# a ranking from the Zenodo deposit, or your own pipeline output
python eval/validate_ranking.py pipeline_ranking.csv \
    --gold eval/gold_set.csv --alias-map eval/hgnc_alias_map.tsv \
    --universe eval/universe_protein_coding.txt

python eval/recall_at_k.py \
    --ranking     pipeline_ranking.csv \
    --baseline    opentargets=eval/frozen/opentargets_baseline_26.06.csv \
    --gold        eval/gold_set.csv \
    --universe    eval/universe_protein_coding.txt \
    --recoverable preregistration/recoverable_judgments_20261022.tsv \
    --k 50 100 --out recall_report.json
```

Every run records the SHA-256 of the gold set, the evaluation code and the input
rankings in the report JSON, so a report can be matched against the registered
hashes. See [`eval/README.md`](eval/README.md) for the output-format contract.

**The reading step of the literature layer.** In the registered runs, the
literature layer (L1) was read by an agent in the Claude Science desktop
application (version recorded in `env/runtime_versions.txt`). That application
was discontinued in December 2026 and can no longer be installed, so this step
cannot be re-run in the same environment. The agent's output tables are
deposited on Zenodo; every later step (scoring, combination, evaluation) is a
deterministic script in this repository.

The single-cell demo (`demo/`) and the expression layer use the conda
environment recorded in `env/`. The closed-book language-model baselines
additionally require the `anthropic` Python package and API keys.

## Data sources

All analyses use **public data only**; no individual-level or restricted-access
data are included. Derived tables in this repository and the third-party
resources the scripts use are listed, with their terms, in [`NOTICE`](NOTICE).

## Licence

- **Code:** Apache License 2.0 — see [`LICENSE`](LICENSE).
- **Data outputs** (rankings, the held-out set, evaluation reports and other
  derived data, in this repository and in the Zenodo deposit): CC BY 4.0. Where
  the terms of the upstream data are stricter, those terms apply (for example,
  ChEMBL evidence within Open Targets is CC BY-SA 3.0). See registration §10-9.

## Citation

See [`CITATION.cff`](CITATION.cff) and cite the registration
(doi:10.17605/OSF.IO/KDJ37).

## Acknowledgements

This work was supported by JSPS KAKENHI Grant Number JP26K18848. The author was
selected for Anthropic's AI for Science Program (Claude Science AI for Science
projects, 2026), which provided Claude usage credits for this work.
