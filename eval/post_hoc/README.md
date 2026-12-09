# Registered cluster-level bootstrap intervals (post hoc recomputation; deviation #51)

## Why this exists

The preregistration (OSF, DOI 10.17605/OSF.IO/KDJ37, §7-3) specified the effect size as a
"cluster-level bootstrap 95% CI of the recall difference (seed 20260901)", descriptive only and not
used for the decision. The frozen evaluation script `eval/recall_at_k.py` instead resampled the 20
held-out targets individually. This discrepancy is recorded as deviation #51 in the deviation and
event log (Multimedia Appendix 2 of the paper).

On December 9, 2026, after the registered study period, the registered cluster-level intervals were
computed with `cluster_bootstrap_registered.py`. **No new evaluation was run**: the script uses only
the per-target hits already deposited with the evaluation outputs. The intervals reported in the
paper are the cluster-level ones; the script's target-level intervals are kept in the appendix.

## Method

- Resampling unit: the 13 clusters of `eval/gold_set.csv`, drawn with replacement; every target of a
  drawn cluster is included (a cluster drawn twice is included twice).
- Seed 20260901 (as registered). Not specified by the registration, therefore the defaults of the frozen
  script were used: 10,000 resamples; `numpy.random.default_rng(seed)` re-created for each comparison;
  percentile interval (`numpy.quantile(diffs, [0.025, 0.975])`).
- Difference = recall of the pipeline − recall of the comparator in each resample.
- Only the resampling unit differs from the frozen script.

## Inputs

- `eval/gold_set.csv` from this repository (release v1.0.0), for the cluster of each target
- The evaluation outputs deposited at Zenodo (DOI 10.5281/zenodo.24962872), in particular
  `eval_records/stage_iii_5_external_sets/per_gene_hits.csv` (per-target hits for all rankings).
  The SHA-256 of each input is recorded in the header of the script.

## Usage

```
python cluster_bootstrap_registered.py --gold <path to eval/gold_set.csv> --deposit <path to the unpacked Zenodo deposit> --out <output folder>
```

## Checks performed (December 9, 2026)

1. With the resampling unit set to single targets, the same code reproduced all 12 deposited
   target-level intervals exactly.
2. All 12 point estimates equal the observed differences.
3. All 12 cluster-level intervals are wider than the target-level ones (1.05–1.46 times).
4. An exact calculation over all 5,200,300 possible cluster draws agreed within 0.015.
5. An independent implementation (Python standard library random number generator, a different seed,
   100,000 resamples) agreed within 0.02 for every interval.

## Files and SHA-256

| File | SHA-256 |
|---|---|
| `cluster_bootstrap_registered.py` | `2396a5fd67b0463e8450714052fde1609820cfbcd3bf2e474189783f9ff6aeb3` |
| `cluster_bootstrap_results.csv` | `8065c72f67a9b3eb320d25eb4aa4564bca10d7b8d0b2eef838f35412eb7c386e` |

Licences: code Apache-2.0 (as the repository); results CC BY 4.0 (as the data deposit).
