---
title: OSF登録文_貼り付け用_第4版_英語のみ
aliases:
  - OSF 貼り付け用（第 4 版・英語のみ）
creation date: 2026-10-29
modification date: 2026-10-29
tags:
  - 研究費
  - ClaudeScience
  - 事前登録
---

# OSF 登録の貼り付け用（OSF Preregistration 第 4 版・**英語のみ**）

> [!summary] 使い方（2026-10-29 PI：登録の欄は英語のみでよい）
> - [[OSF登録文_貼り付け用_第4版]]（日英併記）から、**日本語のブロックを機械的に取り除いた**もの（`%TEMP%\clean\build_en_only.py`）。英語の中身は日英版・[[OSF登録文_清書_en]] と 1 文字も違わない。
> - 欄の並びは OSF の登録画面と同じ順。**各欄のコードブロックの中身だけ**をコピーして貼る。
> - 🔴 **日本語版は寄託物 ① として添付する**：登録文 §10（Context and additional information の ①）が「Japanese and English versions」を添付すると書いており、要旨（2-2）も「The Japanese abstract is given in the Japanese version of this registration」と書いている。[[OSF登録文_清書_ja]] と [[OSF登録文_清書_en]] の 2 つを添付する。
> - 英語のブロックに残る日本語は、**申請書の日本語の課題名（Description の冒頭 3 行。「Japanese title:」の下）・ファイル名・固定したコマンドの中の書き換え欄（`<段階>` など）**だけ。どれも英語の説明が付いており、名前やコマンドは原文どおりでなければならないので残している。
> - 選択式の欄は、書いてある選択肢を選ぶ。
> - 文面を直したら [[登録当日の手順]] の段 5 からやり直し、build_v4.py → build_en_only.py の順に作り直す。

## 登録情報（テンプレートの外）

### Title

英語の課題名 1 行。

~~~~text
Cross-Tissue Mining of Shared Molecular Pathways and Cell-State Programs in Chronic Pain and Psychiatric Comorbidity: An Agentic, Benchmarked, Reproducible Target-Nomination Pipeline — Analysis Plan (public preregistration, v2; not peer-reviewed)
~~~~

### Description

英語 8,513 字。

~~~~text
Japanese title:

慢性疼痛と精神疾患併存に共有される分子経路・細胞状態プログラムの組織横断マイニング
— エージェント駆動・ベンチマーク付き・再現可能な創薬標的ノミネーション・パイプライン
解析計画（公開事前登録 v2。査読は受けていない）

- The main part of the title uses the wording of §1 of the application as accepted, without change.
- The subtitle states "not peer-reviewed" explicitly, to prevent this registration from being misread as a Registered Report on the basis of OSF's "Registration" label or the word "preregistration".
- The words "novel" / "first" are not used in the title (novelty is positioned in §4-4 "Relation to prior work").

## 2. Description / Abstract

### 2-1. English

Chronic pain frequently co-occurs with depression and anxiety, and a shared low-grade inflammatory / neuroimmune substrate has been repeatedly proposed. This project asks which molecular pathways and cell-state programs are shared across the two conditions, and which of those are druggable or repurposable.

Design. This is an entirely in-silico, secondary-data study using public resources only (PubMed / PMC OA, Open Targets, HGNC, NCBI gene2pubmed, public bulk and single-nucleus RNA-seq, and GWAS). An LLM multi-agent pipeline (driven by Anthropic Claude) mines a citation-verified literature corpus, builds a cross-database target map (UniProt / Reactome / ChEMBL / GEO / ClinVar), re-analyses pain-side (human peripheral nerve, bulk RNA-seq) and psychiatric-side (human cortex, single-nucleus) expression data for direction-concordance, and emits a single ranking over the protein-coding gene universe. In the primary analysis, both sides of the expression comparison are human. The pain side is human peripheral nerve (Morton's neuroma resected for pain, and control nerves), not dorsal root ganglion (where the neuronal cell bodies are). Because we found no public human data comparing dorsal root ganglia with and without pain, a mouse dorsal root ganglion nerve-injury model is used as a sensitivity analysis. In that sensitivity analysis, mouse genes are first mapped to their human counterparts (one-to-one orthologs) before the direction of change is compared; this mapping is needed only in the sensitivity analysis, where the two sides differ in species. Genes without a one-to-one counterpart drop out of that comparison, and changes in a mouse nerve-injury model are not guaranteed to match those in human chronic pain. On the primary-analysis pain side, group and sex are imbalanced (the neuroma group is mostly female), so sex is included as a covariate. We state these as limitations. Blinding is impossible: a single PI develops, runs and reports the analysis. Procedural controls (a fixed calendar freeze date, capped evaluation runs, frozen code hashes, full deposition of logs) replace blinding and are described explicitly, including their limits. Note on the word "reproducible" in the title: it refers to the evaluation stage (frozen ranking CSV -> frozen metric code -> reported numbers), not to re-execution of the generative pipeline, whose LLM agents are not deterministic.

Confirmatory vs exploratory. Only one part of this project is confirmatory: whether the pipeline recovers a set of 20 held-out, previously known shared targets at higher recall@k (k = 50 and 100, both fixed in advance) than a frozen Open Targets baseline (dataVersion 26.06, frozen 2026-08-11). Everything else — the newly nominated targets outside the held-out set and their biological interpretation — is exploratory and has NOT been experimentally validated. The rigour of the confirmatory benchmark does not transfer to the nominated targets.

Relation to prior work. Multi-agent LLM systems for therapeutic hypothesis generation and target discovery, citation-verifying literature agents, and benchmarking of LLM target rankings against Open Targets by top-K recovery of known targets have all been reported previously. In particular, TargetBench 1.0 has already compared a panel of LLMs — including Claude-Opus-4 — against Open Targets by how many known clinical-stage targets they recover in their top K (precision at top K) over an HGNC protein-coding gene universe of comparable size to the one used here. This project does not claim any of these as new. Its increments are (i) the controlled conditions — a publicly registered analysis plan fixed before any ranking is generated, a deny-list of the evidence sources behind the held-out set whose identifiers are published in full after the freeze, exact inference, and a stopping rule — and (ii) the application domain, the pain-psychiatry comorbid pair (a co-occurring pair of conditions rather than a single disease) evaluated across peripheral and central tissue (in the primary analysis, human peripheral nerve from Morton's neuroma on the pain side and human cerebral cortex from patients with major depressive disorder on the psychiatric side; in a sensitivity analysis, the pain side is replaced by mouse DRG in a nerve-injury model, linked by one-to-one orthologs).

Limits stated up front. Isolation from an LLM's pre-training corpus is impossible in principle. "Held-out" here means held out from the pipeline-construction corpus only, so the claim is calibration of reconstruction from public information, not prediction of unknown biology. Because the 20 targets are among the most-studied molecules in the field, recall@k may partly measure literature prominence; a PubMed co-occurrence ranking is therefore registered as a third baseline and will be reported alongside the main result regardless of outcome. Whether this baseline is available for the main analysis is fixed in advance by a pre-committed rule that does not depend on when it is implemented: if the script eval/pubmed_cooccurrence_baseline.py and its outputs do not exist at the time the freeze procedure is completed, we will under no circumstance claim to outperform "existing approaches"; the claim will be restricted to outperforming Open Targets, and the statement that recall@k may be explained by literature prominence will be placed in both the Abstract and the Discussion - that is, the same treatment as if the co-occurrence baseline had not been outperformed. The failure to implement will be recorded as a deviation. The rule is mechanical: no discretion is exercised at the freeze date.

Isolation is implemented, not merely declared: the pipeline filters both the search stage and the full-text retrieval stage against a frozen deny-list, and records every document it did retrieve in out/retrieved_manifest.jsonl. The verification we will report is the intersection of the retrieved-identifier set with the deny-list; it will be reported even if it is empty, and any non-empty intersection will be reported in full as a deviation without rebuilding the ranking. We verify this only to the extent that it is mechanically detectable, and we do not claim completeness. Blocking sits on the corpus boundary rather than inside the retrieval tools: the scoring code reads only the gated corpus and aborts if any record lacks the gate's stamp, so material obtained outside the gate cannot enter the score. We do not claim that it cannot be read -- detection of that case rests on the contamination audit, which we report whatever it finds.

This is a public preregistration. It has not undergone peer review and is not a Registered Report.

### 2-2. Japanese abstract

The Japanese abstract is given in the Japanese version of this registration; its content is identical to 2-1.

### 2-3. Status of the blocking mechanism

The blocking mechanism and the retrieval manifest have been implemented (implementation was completed on 2026-10-09). The implementation consists of eval/denylist_filter.py (the blocking itself) and pipeline/retrieval_gate.py (the sole entry point to the evidence corpus). In testing, the blocking-mechanism tests pass 7/7 and the retrieval-gate tests pass 17/17, so all items pass (none of these tests requires a network connection; the retrieval-gate tests include cumulative counts, matching on all identifiers of a record, and re-matching of the corpus against the deny-list). The SHA-256 hashes of these files are given in §10-1. Claude Science is shown not the repository but only a dedicated folder that contains not a single file naming a gold target (the folder is created by pipeline/build_agent_view.py; the deny-list is placed in it with its identifier lines only, and all annotations, including which gold target each source supports, are removed).

Details of the relation to prior work are given in §4-4 "Relation to prior work".
~~~~


## Overview

### Research questions or hypotheses

§3-1・§3-2・§3-3。英語 2,784 字。

~~~~text
## 3. Hypotheses

This section states confirmatory hypotheses only. Exploratory questions are listed in §3-3 and are not registered as hypotheses.

### 3-1. Primary hypothesis (1)

The agent-driven, citation-verified target-nomination pipeline (the 1 configuration whose list of layers and integration weights are uniquely defined in §6-3-1) recovers the 20 held-out positive targets at a higher recall@k (k = 50 and 100) than the Open Targets baseline.

The "configuration" referred to in this hypothesis statement is defined in §6-3-1.

Because this is a directional hypothesis, all tests are one-sided.

### 3-2. Null hypotheses (4, stated explicitly)

- H0(1, k=50): recall@50 does not differ from the level expected under a random ranking (= k/N). Test: hypergeometric distribution, one-sided exact. Role: sanity floor (lower-bound check).
- H0(1, k=100): recall@100 does not differ from the level expected under a random ranking. Test: hypergeometric distribution, one-sided exact. Role: sanity floor.
- H0(2, k=50): recall@50 does not differ from the Open Targets baseline. Test: McNemar, one-sided exact (binomial). Role: substantive test.
- H0(2, k=100): recall@100 does not differ from the Open Targets baseline. Test: McNemar, one-sided exact (binomial). Role: substantive test.

The comparison against random (H0(1)) is a sanity floor, not a substantive hypothesis test. The expected recall@k is k/N ≒ 0.0026 (k=50) to 0.0052 (k=100), and a functioning pipeline will almost certainly reject it. If it cannot be rejected, we will suspect an implementation fault rather than conclude that "the hypothesis was not supported". Accordingly, the main text and Methods of the resulting paper will state explicitly that the substantive hypothesis tests of this study are the 2 McNemar tests (k=50, 100). We will not write that "4 hypothesis tests were performed". However, the success criterion itself remains unchanged as the rejection of all 4 null hypotheses, each by its own test (an intersection–union test; §8-1) (so that a result that does not pass the sanity floor is not called a "success").

### 3-3. Exploratory questions (not registered as hypotheses)

- New target nominations outside the held-out set and their biological interpretation (no experimental validation)
- Interpretation of the three-layer triangulation (expression: scVI / genetic: Evo 2 / structure: Boltz-2 and OpenFold3)
- Details of cross-tissue direction-concordance
- Continuous plotting of the recall@k curve, and recall@k of alternative configurations obtained by layer subsets, weight changes or model changes
- Assessment of the variability of recall@k across 3 independent re-runs of the same configuration (§7-6 stage (ii); entirely exploratory, and it does not replace the primary analysis)
~~~~


### Foreknowledge of data or evidence

**選択**：`Authors have observed the data, but have not performed the proposed analyses.`（PI 確定（2026-10-22））

### Explanation of foreknowledge and managing unintended influences

§9-1・§9-2・§9-3・§9-4・§9-5・§9-6・§5-1。英語 36,625 字。

~~~~text
## 9. Existing data declaration (how far the data had been touched as of registration)

The data used in this study (public data) already exist as of registration. As of registration, none of the following has been performed: generation of the primary-analysis ranking, computation of recall@k, or matching against the gold set (except for the visual inspection in Declaration 2 below). However, the following 4 points are declared (all items are in §9-5).

- The CELLxGENE human DRG `.h5ad` was obtained before registration, and processing has been carried out as far as scoring with a gene set that includes 4 gold targets (§9-5 Declaration 1). This act is treated as falling under the prohibited acts of §9-3 and has been recorded as a deviation in §10-3. That `.h5ad` is not used as input to the primary analysis.
- At the freeze of the Open Targets baseline, the top 15 rows by composite score were displayed, and it was visually observed that they contain 4 gold targets (§9-5 Declaration 2). This act is also treated as falling under the prohibited acts of §9-3 and has been recorded as a deviation in §10-3. The deviations as of registration total 2.
- For the production input data, processing was carried out before registration as far as tallying counts (§9-5 Declaration 3). LFC, direction, and per-gene values have not been computed.
- In the search (2026-10-25) for human data usable on the pain side of the expression layer, the subagent (an LLM) that carried out the search saw part of the results contained in the GEO summary of GSE250152, which is used in the primary analysis, and in the abstract of Ray 2023 (which it was decided not to use) (§9-5 Declaration 4). The reports received by the PI and Claude Code did not contain that content (gene names, counts).

### 9-1. Current status (declared)

- The ranking for the primary analysis has not been generated. Intermediate rankings have also been generated 0 times.
- The number of times recall against the gold set has been computed is 0 (it has been computed for neither our method nor the baseline; however, regarding the visual inspection of the top 15 rows by composite score of the baseline, see Declaration 2 of §9-5).
- The number of times the ranks of gold targets in an intermediate ranking have been visually inspected is also 0.
- However, a preliminary analysis of single-cell data has already been performed once, from 2026-07-03 to 07-07 (scores were assigned to pain-side data with a gene set that includes 4 gold targets). Because this is an act separate from the 3 items above, all of its items are described in Declaration 1 of §9-5. It must always be read together with this section.
- In addition, at the baseline freeze, the top 15 rows by composite score were displayed and it was visually observed that they contain 4 gold targets. All of its items are described in Declaration 2 of §9-5. It must always be read together with Declaration 1.

### 9-2. Acts defined as permissible before registration (= acquisition of structural knowledge)

- Downloading and storing public datasets
- Corruption and integrity checks (file size, checksum, numbers of cells and genes, list of `obs` columns, presence of a batch key, presence or absence of missing values)
- Checking licenses, terms of use, and citation requirements
- Retrieving Open Targets scores and tallying the number of non-zero entries (to learn the structural properties of the baseline; this does not include matching against gold)
- Retrieving the universe from HGNC and checking its count
- Finalizing the composition of the gold set (verification against original sources, cluster definitions, standardization of column formats)
- Verification of deny-list identifiers, and trial runs of the contamination audit script

The single-cell preliminary demo of 2026-07-03 to 07-07 exceeds the scope of the permitted acts above. Up to scVI integration and Leiden clustering it is "structural knowledge," but the scoring by `score_genes` with a gene set that includes 4 gold targets, and the visual inspection of the distribution of that score on the UMAP, do not fall under any item in the list above. All of its items are described in Declaration 1 of §9-5. We do not retroactively widen the list in §9-2 and rewrite it as "it was permitted."

### 9-3. Acts prohibited before registration (= acquisition of knowledge of results)

If any of the following is performed even once, the preregistration is compromised.

- Computing recall@k (not permitted even once)
- Generating a candidate ranking by running the pipeline (including partial or trial ones)
- Checking cross-tissue directional concordance
- Matching gold against the baseline (including the act of looking at gold targets by how high or low their OT scores are)
- The act of referring to the ranks of gold targets in an intermediate ranking (including visual inspection, searching, and sorting)
- The act of advancing or postponing the freeze timing on the grounds of how intermediate outputs look

If any of these is performed by mistake, it is recorded as a deviation without concealment, with a description of what was seen and how it could affect subsequent decisions.

### 9-4. List of data already accessed

What was observed is, in principle, structural information. Exceptions are declared in §9-5.

- Open Targets Platform (GraphQL API)
  - Status: accessed
  - What was observed: `dataVersion 26.06` / `apiVersion 26.6.3`, whether the disease IDs could be resolved, and `associatedTargets.count`. The frozen CSV has 6,406 rows in total, 260 non-zero. In addition, at the freeze, the top 15 rows by composite score were displayed and it was visually observed that they contain 4 gold targets (G11 / G02 / G09 / G03). All of this is declared in Declaration 2 of §9-5. This goes beyond structural information.
- HGNC (`rest.genenames.org`)
  - Status: accessed
  - What was observed: `numFound = 19,299` for protein-coding genes (2026-08-11). The gene list itself has not been saved to a file.
- PubMed / Europe PMC / CrossRef
  - Status: accessed
  - What was observed: verification of the 53 identifiers of the 18 deny-list publications, and the searches used to determine `recoverable_outside_denylist`.
- Public scRNA-seq (for expression-layer scVI) — CELLxGENE human DRG `.h5ad`
  - Status: obtained and analyzed (obtained 2026-07-03 / integration and scoring 2026-07-06 to 07-07). Fully declared in §9-5 Declaration 1.
  - What was observed: UMAP after scVI integration / `donor_id` (6 donors) / 14 Leiden clusters / marker-based `cell_type` annotation / distribution on the UMAP of the `score_genes` score of the 12-gene neuroinflammation signature. This goes beyond structural information (whether it falls under §9-3 is shown in ⑥ of §9-5 Declaration 1).
- Public scRNA-seq — other than the above (GSE59739 / GSE103892 / GSE103840 / Tavares-Ferreira processed version)
  - Status: not obtained. Not used for the expression layer (because all of them are atlases of healthy individuals with no injury-versus-control comparison, so LFC cannot be computed; decided in the layer design of 2026-10-02).
  - What was observed: none.
- Public bulk RNA-seq (pain side of the primary analysis, GSE250152)
  - Status: obtained (2026-10-25). Measured in order to fill in (d) of L3, with the analysis script's count-only mode (which does not call DESeq2).
  - What was observed: the column names of the count table (MN_* / CON_*) and the number of samples (33) / among the sample attributes in the series matrix, sex (breakdown by group: neuroma 18 female, 4 male; control nerves 4 female, 7 male), the sample identifiers (GSM7974768–GSM7974800), and the contributing institution and country (University of Oxford, United Kingdom; for checking overlap with the data of the preliminary demo) / the number of detected genes (24,622 Ensembl IDs), the number mapped to official symbols (20,789), within the universe (15,821), also detected on the psychiatric side (13,827) / the number of ambiguous IDs (3). The summary and description lines of the series matrix were not read (however, the GEO summary page was read by the subagent; §9-5 Declaration 4). See §9-5 Declaration 3.
- Public snRNA-seq (pain side of the sensitivity analysis, GSE154659)
  - Status: obtained (2026-10-09). Measured in order to fill in (d) of L3 (recounted with the count-only mode on 2026-10-25, matching at 8,612).
  - What was observed: 141,093 nuclei, 25,105 genes / number of replicates and nuclei per condition × time point / number of nuclei per sex (female 6,430 are mixed within 4 samples) / number of detected genes after pseudobulking (4 thresholds; 17,046 in the sample set of the primary analysis). See §9-5 Declaration 3.
- Public snRNA-seq (psychiatric side, GSE144136)
  - Status: obtained (2026-10-09). Measured in order to fill in (d) of L3.
  - What was observed: 78,886 nuclei, 30,062 genes / identifiers contained in the cell names (batch B1–B6 × Control / Suicide) / 34 GSMs in the series matrix (MDD 17, control 17, all male) / number of detected genes after pseudobulking (23,714). See §9-5 Declaration 3.
- HCOP human–mouse orthologs
  - Status: obtained (2026-10-09)
  - What was observed: 66,790 pairs in total, 12,953 1-to-1 pairs, distribution of the number of supporting databases / 5 many-to-many examples (OR9A2, LRP1, HOOK1, H2AB3, ANKRD19P; displayed from the HCOP mapping table, not expression data) / (d) of L3 = 8,612. See §9-5 Declaration 3.
- NCBI `gene2pubmed` (for the co-occurrence baseline)
  - Status: obtained (2026-10-22). The rows were counted to check integrity.
  - What was observed: `gene2pubmed.gz` (NCBI; server-side update 2026-10-20 05:50:03 GMT / retrieved 2026-10-22T01:29:39Z / 289,628,289 bytes / 83,847,730 rows in total, 3,348,219 human [tax_id 9606] rows / SHA-256 `dc2c87692f6dd92261192286d3c10b943ee04b5fae676e94b1c318f1dc94c4a7` / gzip integrity check OK). Per-gene counts and PubMed query results have not been computed at all (the query is run only once, on the freeze date).
- Europe PMC (re-determination of recoverable)
  - Status: searched (2026-10-22)
  - What was observed: the hit count of the search query for each of the 20 gold targets, and the titles and abstracts of the top candidates after excluding the deny-list (§6-2; supplement `補遺_recoverable判定記録.md`). This is unrelated to the rankings of our method or the baseline, and is not a matching of gold against the baseline.
- Reactome release 97 / UniProt 2026_03 / HGNC complete set
  - Status: obtained (2026-10-16). Tallied in order to fill in the evaluable range of L2.
  - What was observed: within the universe, 11,327 listed in Reactome, 12,713 with 1 or more interaction partners in UniProt, union 15,786 / distribution of the number of interaction partners (median 5, maximum 792). Because MAGMA has not been run, the anchors have not been computed, and per-gene L2 scores have not been computed at all.
- Public GWAS (for the L2 anchors: Johnston 2019 / Howard 2019 version excluding 23andMe)
  - Status: obtained (2026-10-16). Checked against the distributor's checksums and sizes.
  - What was observed: documentation (ReadMe, PDF), terms of use, column names, the first 1 row, number of rows (number of SNPs), and the list of chromosome values. No gene-level tests have been performed, and the anchors have not been computed. Per-gene values have not been computed or displayed at all.
- Search for human pain-side expression data (2026-10-25; GEO, PubMed / Europe PMC, SPARC / Pennsieve, CELLxGENE, ArrayExpress)
  - Status: searched. The search was carried out by a subagent.
  - What was observed: the titles, numbers of samples, availability and terms of use of candidate datasets. The subagent saw part of the results contained in the abstracts of search results and in database summaries (§9-5 Declaration 4). For SPARC 480, the clinical table (the columns for group and pain information) was checked, and the dataset was judged unusable because no with-pain / without-pain grouping is recorded (no expression data were obtained).
- dbGaP phs001158 (Ray 2023)
  - Status: not used (2026-10-27; the storage requirement [NIST SP 800-171] cannot be met within the period of this study; no access application was made). No data were obtained. Only the publicly available documentation (the list of distributed files and the study configuration report) and the metadata of 1 SRA record were read, confirming that the expression data are distributed as raw reads after approval.
- Open Targets Platform 26.06 databases (for sensitivity analysis ⑩; FTP `26.06/disk_images/`)
  - Status: obtained (2026-10-25; matches the distributor's SHA-1). Started on the analysis workstation on 2026-10-26 (the API meta reports dataVersion 26.06 and apiVersion 26.6.3) and checked for operation only on a disease unrelated to this study (asthma, MONDO_0004979).
  - What was observed: the numbers of associated targets for asthma (7,175 by default; 6,101 without literature) and the numbers of targets whose scores changed (5,267) or became 0 (3,973). No gene names or scores were displayed. Queries for this study's diseases (MDD, chronic pain) are made after registration (§7-5 ⑩; the script does not query this study's diseases without the OSF registration ID).
- Rehearsal (2026-10-21 to 10-25; a topic unrelated to the production topic = asthma × atopic dermatitis)
  - Status: performed. The literature-layer readers (Claude Science, Claude run by the same script, gemma4:31b run by the same script) were run on 10 papers on asthma × atopic dermatitis, and the script for the LLM answering from memory was run with a question of the same form (only the topic replaced by asthma × atopic dermatitis).
  - What was observed: findings and genes for asthma × atopic dermatitis, cost, time, and the number of failures. No pain × psychiatry literature or question has ever been given to an LLM (the script for the LLM answering from memory does not run on the production topic unless the OSF registration ID is passed).
- Snapshot retrieval of the PubMed / PMC OA corpus
  - Status: not performed
- Computation of the co-occurrence baseline from NCBI `gene2pubmed`
  - Status: not performed (the `gene2pubmed` file was obtained on 2026-10-22 as described above, but per-gene counts and PubMed query results have not been computed)

### 9-5. Self-declaration of partial information already observed

Below, partial information already observed before registration is declared without concealment.

#### Declaration 1: Single-cell preliminary demo (performed 2026-07-03 to 07-07) — scores have already been assigned to pain-side data with a gene set that includes 4 gold targets

To demonstrate feasibility at the time of the application, a preliminary demo was run to completion from 2026-07-03 to 07-07, before registration. The following is based on the timestamps of these files in the principal investigator's working folder: the implementation checklist (item WS-D1 of `実装チェックリスト_単一細胞予備デモ・公開データ整備.md`), the scripts under `demo/` in the same folder, and the output `umap_scvi_integrated.png` (it is not written from guesswork).

① Dates of execution (identified from the file modification times of the outputs and scripts, because execution logs were not saved)

- Data retrieval: 2026-07-03 (`demo/fetch_data.py`, modification time 2026-07-03 22:04:52).
- scVI integration through scoring by `score_genes`, and generation of the UMAP figure: 2026-07-06 to 07-07. The basis is the following timestamps.
  - `demo/geo_to_h5ad.py` 2026-07-06 20:48:53
  - Last modification of the output `demo/out/figures/umap_scvi_integrated.png`: 2026-07-06 13:47:06
  - Last modification of the version of `demo/scvi_demo.py` that contains `NEUROINFLAMMATION_SIGNATURE` and `sc.tl.score_genes`: 2026-07-06 22:43:18
  - Time at which the same output PNG was placed in the vault: 2026-07-07 10:06:08 (= the NTFS creation time (CreationTime) of that PNG. The last modification time of the same PNG remains 07-06 13:47:06. For reference: the creation time of the `demo/out/figures/` directory is also the same 10:06:08, and the last modification time of the same directory is 10:06:10)
  - Last modification of the actual file `実装チェックリスト_….md`, in which WS-D1 is checked: 2026-07-07 10:07:50
- All of the above times are values read from the file timestamps on 2026-08-31.
- Note 1: The `creation date` / `modification date` in the frontmatter of that checklist are 2026-07-03, but this is the creation date of that checklist and the date on which WS-D2 (WebFetch verification of dataset identifiers) was performed, not the execution date of the preliminary demo. The dates in that frontmatter disagree with the last modification time of the actual file, 2026-07-07 10:07:50, and are the result of a missed update.
- Note 2: The last modification of the output PNG (07-06 13:47) is earlier than the last modification of the version of the script that contains `score_genes` (07-06 22:43). That is, the version that generated the figure and the script currently on disk are not necessarily identical. Because execution logs were not saved, the exact revision that generated the figure cannot be identified. This uncertainty is stated without concealment.

② Dataset

- Single-nucleus transcriptomic analysis of human dorsal root ganglion neurons (CELLxGENE Discover). collection: `https://cellxgene.cziscience.com/collections/741abcf7-af4b-425d-88db-7e0b0d845719` / PMC8626086 / human DRG snRNA-seq, 6 donors (`donor_id`).
- The provenance was confirmed from primary sources on 2026-10-16: according to the CELLxGENE curation API, this collection is Nguyen et al., eLife 2021 (DOI `10.7554/eLife.71752`), and the raw data are GEO GSE168243 (NIDCR/NIH; 6 healthy donors [5 female, 1 male, aged 34–55]; 1,837 cells).
- It does not overlap with the production inputs of the expression layer (primary analysis GSE250152, sensitivity analysis GSE154659, psychiatric side GSE144136).
  - ① Overlap of samples (GSM): 0 (exhaustive comparison of the 6 in GSE168243 [GSM5134537–GSM5134542] × the 33 in GSE250152 [GSM7974768–GSM7974800] × the 78 in GSE154659 × the 34 in GSE144136; none of them are in a SuperSeries relationship; the only relation listed for GSE250152 is BioProject PRJNA1052117; the comparison with GSE250152 was made on 2026-10-25)
  - ② Different species (GSE154659 is mouse)
  - ③ Different tissue (GSE250152 is peripheral nerve [Morton's neuroma and control nerves], GSE144136 is prefrontal cortex; the preliminary demo is dorsal root ganglion). The contributing institutions and countries also differ (GSE250152: University of Oxford, United Kingdom; GSE168243: NIDCR/NIH, USA)
  - ④ Different donor sex (because all 34 cases in GSE144136 are male, the 5 women cannot be the same individuals. For the remaining 1 man as well, the tissue, the providing institution [NIDCR/NIH and McGill], and the country differ between DRG and prefrontal cortex, so there is no route by which he could be the same individual)
  - ⑤ The production data files were never obtained during the summer before registration (the WS, the local machine, and WSL were searched, and the only GSE154659 and GSE144136 files are those obtained on 2026-10-09)

③ Processing performed

By `demo/scvi_demo.py`: scVI integration (`--batch-key donor_id --use-raw --symbol-col feature_name --max-epochs 200`) → neighborhood graph and Leiden clustering (14 clusters) → `cell_type` annotation by marker-derived scores → scoring of the neuroinflammation signature by `sc.tl.score_genes` (`neuroinflammation_score`) → saving of the UMAP figure.

④ Gene list used for the score (complete)

12 genes (list in sealed file X04). Of these, the 4 that correspond to the 20 gold targets are G08, G19, G17, and G13. In addition, 1 of the remaining 8 genes has a direct molecular relationship with 1 of the gold targets and is not unrelated (content in sealed file X05).

⑤ What was observed

In addition to structural information (number of cells, `obs` columns, number of levels of the batch column, batch mixing on the UMAP, number of clusters 14, distribution of `cell_type`), the UMAP colored by `neuroinflammation_score` was visually inspected (the output `umap_scvi_integrated.png` consists of 4 panels: `donor_id` / `leiden` / `cell_type` / `neuroinflammation_score`). That is, how high or low the signature score is across cell populations has been visually observed. On the other hand, the rank, weight, or contribution of each individual gold-target gene has not been computed, and no quantity equivalent to recall@k has been computed at all.

⑥ Whether this falls under the prohibited acts of §9-3

It is treated as falling under them. By its wording, it does not constitute the "checking cross-tissue directional concordance" prohibited by §9-3, because no psychiatric-side data had been obtained or analyzed at the time of the demo. However, it is a fact that the principal investigator knows in which cell populations of the pain-side DRG the signature that includes 4 gold targets is high, and this knowledge is in a position where it could influence the design of the expression layer. A borderline case is not interpreted in the favorable direction; it is treated as falling under them.

The consequences of this treatment are as follows.

1. It has been recorded as a deviation in §10-3 (what was seen is as described in ① to ⑤ above; the route of influence on subsequent decisions is declared in item 4 of §6-3-1 (3)).
2. That `.h5ad` is not used as primary-analysis input for the expression layer. Note that the inputs of the expression layer had already been decided, in the layer design of 2026-10-02, to be GSE154659 (mouse DRG, nerve-injury model) and GSE144136 (human prefrontal cortex). On 2026-10-25, the pain side of the primary analysis was changed to GSE250152 (human peripheral nerve), and GSE154659 became a sensitivity analysis. The reason for the change is to match the species of the two sides (§5-2). What was learned in the preliminary demo (how a signature differed across cell populations of healthy human dorsal root ganglia) gives no direct information about group differences in bulk peripheral nerve, but it is recorded here that this change, too, was decided by a PI who has knowledge from the preliminary demo. The 5 pain-side datasets that were candidates in the summer (that `.h5ad`, GSE59739, GSE103892, GSE103840, Tavares-Ferreira processed version) are all atlases of healthy individuals with no injury-versus-control comparison, so LFC cannot be computed; they therefore could not have been inputs to the expression layer in the first place. Accordingly, this decision does not change the inputs of the primary analysis.
3. That `.h5ad` (GEO GSE168243) does not overlap with the production inputs in any of samples, species, tissue, or donors (results of the checks in ②).

Supplementary notes:

- The outputs of this preliminary demo (`umap_scvi_integrated.png`, `demo/scvi_demo.py`) are placed under `demo/` in the repository (included in the commit as of registration) and can be viewed by third parties when published on GitHub. For this reason, this preliminary demo is declared in the registration text.
- For the same reason, the dates in ① above can be verified by third parties against the file timestamps. Therefore, only measured values were written in ①, together with their basis (which timestamp each one is).
- A declaration that the observations from the preliminary demo have not been used for the layer design or the weights has been made mandatory independently, as item 4 of §6-3-1 (3) (the declaration in this item alone does not close that route).
- This item does not contradict "ranking for the primary analysis not generated, recall computed 0 times, gold ranks visually inspected 0 times" in §9-1 (this demo did not generate a ranking and did not refer to `gold_set.csv`).

#### Declaration 2: At the baseline freeze, the top 15 rows by composite score were displayed and gold targets were visually observed

At the baseline freeze, the top 15 rows by composite score were displayed for confirmation. It was visually observed that gold targets were contained among them (G11 / G02 / G09 / G03).

- This is partial information about the ranks on the baseline side; nothing has been observed about the performance of our method (recall@k).
- What §9-2 permits extends only as far as retrieving scores and tallying non-zero counts; the act of visually observing the gold targets contained in the top 15 rows is outside the scope permitted by §9-2. The relevant item of §9-2 reads "Retrieving Open Targets scores and tallying the number of non-zero entries (to learn the structural properties of the baseline; this does not include matching against gold)," explicitly excluding matching against gold. Therefore, "retrieving OT scores before registration was permitted under §9-2" cannot be used to justify this visual inspection. It is a fact that actually measuring `n_nonzero` necessarily entails computing the composite scores of all targets, but what that justifies is the computation of the scores, not the visual observation of the gold targets lined up in the top rows.
- This visual inspection was made after the primary evaluation metric (recall@k against held-out positives) and k = 50 / 100 had been fixed in advance. That recall@k is the primary evaluation metric and that k = 50 / 100 is already stated in this study's application (versions of 2026-07-07 and 07-08; submitted to the Claude Science Cohort). This visual inspection was made at the time of retrieving and freezing the Open Targets baseline (`retrieved_at_utc` 2026-08-11T03:22:43Z = 12:22:43 Japan time; freeze commit `baa311b` at 12:25), but in the history of the repository scheduled for publication, the following had already been committed before that: the first version of the evaluation harness and the analysis plan (`f9f25a4`, 09:52 on the same day; including k = 50 / 100), the table of projected power (`96f3f57`, 10:26; 5 scenarios assuming an Open Targets recall of 0.20 / 0.30), and the type of test, significance level, and definition of success (`4ec9291`, 12:15; one-sided exact tests, α = 0.05, McNemar, rejection of all 4). After this visual inspection, at 13:27 on the same day (`d081464`), the p-value of the side-by-side permutation test (the source-block sign-flip permutation test of §7-4) was changed from an approximation using random numbers (Monte Carlo) to an exact computation by complete enumeration. This is a change in computational precision; k, the metric, the type of test, and the definition of success were not changed. (Because commit times are values that the author can set, they are presented together with the submission record of the application.) The above temporal order is not a guess; it was confirmed with the versions of the application and the history of the repository scheduled for publication.
- This is declared without concealment. Since this visual inspection (2026-08-11), no matching of the frozen CSV against the gold set (= computation of the baseline's recall@k) has been performed, and none will be performed at all until the primary analysis is run as specified by the stopping rule.
- ⑥ Whether this falls under the prohibited acts of §9-3: it is treated as falling under them. This visual inspection meets the verbatim definition of the 4th item of §9-3, "Matching gold against the baseline (including the act of looking at gold targets by how high or low their OT scores are)," because it was confirmed by eye that gold targets were contained in the top 15 rows arranged in descending order of the Open Targets composite score. §9-2 permits retrieving Open Targets scores and tallying non-zero counts, but explicitly excludes matching against gold, so it is not used to justify this visual inspection. As in Declaration 1, a borderline case is not interpreted in the favorable direction; it is treated as falling under them.

The consequences of this treatment are as follows.

1. It has been recorded as a deviation in §10-3 (deviations as of registration: 2). What was seen — that the top 15 rows by composite score were displayed, that they contain 4 gold targets, and that the individual ranks were not recorded — and the route of influence on subsequent decisions are written in §10-3.
2. The following 1 sentence will be written in the Methods: "On 2026-08-11, after the primary evaluation metric (recall@k, k = 50 / 100) had been fixed in advance, we visually observed that 4 held-out positives were contained in the top 15 entries by composite score of the Open Targets baseline (preregistration §9-5 Declaration 2)."

Addendum (2026-10-26): while writing the script for §7-5 ⑩, Claude Code displayed the first 3 lines of the frozen baseline CSV (`eval/frozen/opentargets_baseline_26.06.csv`) in order to check its column names, and thereby saw the header and the top 2 rows by composite score (gene symbols, per-disease scores, and composite scores). These 2 rows are contained in the top 15 rows that the PI saw on 2026-08-11. `gold_set.csv` was not opened, and no recall or rank computation or matching against the gold list was performed. This is declared here together with this declaration as an act of the same kind. Because it gave the PI no new information, it is not added to the count of deviations in §10-3 (the PI's decision). From now on, for baseline and layer output files, nothing other than column names and counts is displayed on screen.

#### Declaration 3: The input data of the expression layer and the pathway layer were tallied before registration in order to fill in the expected non-zero count (d) (2026-10-09, 10-16)

§6-3-1 requires that "the expected number of genes whose score is non-zero" for each layer be filled in before registration, and that value cannot be obtained without retrieving and counting the input data. Therefore, the following was done (the corresponding items of §9-4).

- What was done: retrieval of GSE154659, GSE144136, HCOP, Reactome, UniProt, and HGNC, corruption checks, and recording of SHA-256 / tallying of the numbers of nuclei and genes and of the sample structure (condition, time point, replicate, batch, sex) / creation of pseudobulk matrices summing all nuclei per sample, and tallying of the number of genes that passed the thresholds / tallying of counts by ortholog mapping, Reactome listing, and presence or absence of interactions.
- What was displayed: only the above counts and the tables of the sample structure. What was displayed as gene names were the 5 many-to-many examples from HCOP (OR9A2, LRP1, HOOK1, H2AB3, ANKRD19P; contents of the ortholog mapping table, not expression data) and the first 3 cell names (barcodes).
- What was not done: log fold-changes, differential-expression statistics, and the direction of expression have never been computed (at the time of the tallying on 2026-10-09, the differential method for L3 had not been decided, and there was no means of computing them). Per-gene expression levels and per-gene detection status have not been displayed. The GWAS data were obtained on 2026-10-16, but MAGMA has not been run, and the anchors and per-gene L2 scores have not been computed. `gold_set.csv` has not been opened.

- Relationship to the 6 items of §9-3: none of the following has been done: computing recall@k, generating a ranking, checking cross-tissue directional concordance, matching gold against the baseline, referring to the ranks of gold targets, or manipulating the freeze timing. In particular, directional concordance cannot in principle have been checked, because the LFCs on both sides have not been computed. On these grounds, it was judged that the acts in this declaration do not fall under §9-3, and they are not counted as deviations in §10-3.
- To fix the search query for the literature-layer corpus, only the hit counts of search queries were counted in Europe PMC (693 with the draft search query at 2026-10-21T11:50:13Z, and 1,004 with the finalized version that adds migraine and headache at 2026-10-21T11:57:48Z; including counts at intermediate stages). Paper titles, abstracts, and identifiers were not retrieved. The counts were recorded in the decision log (2026-10-21, "コーパスの作り方" [how the corpus is built]).
- Relationship to §9-2: in that the tallying of "numbers of cells and genes" permitted by §9-2 was extended to the number of genes after passing the thresholds, this slightly exceeds the wording of §9-2. Rather than retroactively widening §9-2 and writing "it was permitted," this is declared here.
- Addition of 2026-10-25: because the pain side of the primary analysis was changed to GSE250152, the same range of tallying was also carried out for GSE250152 (the corresponding item of §9-4). The tallying used the count-only mode (`--count-only`) of the analysis script `pipeline/layer_L3_expression.R`. This mode stops at the single entry point of the differential analysis and never calls DESeq2, so log fold-changes, directions, and scores are not computed (confirmed by the synthetic-data test). GSE154659 was recounted with the same mode and matched the value from the different procedure of 2026-10-09 (8,612). Only counts and the sex breakdown by group were displayed.

#### Declaration 4: In the search for human pain-side data, a subagent saw part of the results of the input data (2026-10-25)

To find human data usable on the pain side of the expression layer (data comparing with and without pain), Claude Code had a search subagent (an LLM) carry out the search. The subagent saw part of the results contained in the abstracts of search results and in database summaries.

- What was seen (categories as reported by the subagent; the content itself was not transcribed into the report): the GEO summary of GSE250152 (the number of differentially expressed genes, the names of 3 genes, correlation with pain) / the abstract of Ray 2023 (genes and signaling pathways increased in each sex) / the Methods of Hall 2022 (the number of differentially expressed genes and the numbers by direction; no gene names) / the abstract of Wang 2026 (a neuronal subtype that was decreased in occipital neuralgia), as well as abstracts of literature not used for comparison and 3 GEO summaries consulted for reference.
- What the PI and Claude Code received were only the titles, tissues, groups and numbers of people, availability and terms of use of the candidate datasets, and the above categories of "what was seen". They did not receive gene names, counts, or directions. On the GEO page of GSE250152, Claude Code checked only the title, organism, number of samples, PubMed ID of the paper, and release date (the summary was not read), and from the files only the items listed in §9-4 were read.
- The notes that the subagent wrote during the search may contain the above content. The PI and Claude Code will not open these notes until the evaluation is finished (if they are opened, this will be declared).
- Relationship to the 6 items of §9-3: it corresponds to none of ranking generation, recall@k, checking direction concordance, or matching against the gold set. However, because a research tool (the subagent) saw part of the results of a dataset used as primary-analysis input before registration, which goes beyond the "structural knowledge" of §9-2, it is declared here. It is not counted as a deviation in §10-3 (because the PI and Claude Code do not know the content of the results).

### 9-6. Why this line is drawn

What compromises a preregistration is not "structural knowledge" but "knowledge of results." A plan written without confirming the existence, format, and scale of the data has no guarantee of feasibility, and produces a large number of deviations after registration for reasons such as "that dataset had no batch key" or "that disease ID returned no targets." A preregistration with many deviations does not function as a preregistration. Therefore, this study registers after actively carrying out §9-2, and strictly prohibits §9-3. (Details in deposit ①, §10-8)

### 5-1. Declaration of existing data

This study is a secondary-data study that uses only existing public data. The data already exist at the time of registration. Therefore the premise that "the data have not been seen" does not hold, and the credibility of the preregistration is secured by declaring how far the data have been seen. Details are given in §9 (Existing data).

No new data are collected from human subjects or patients. No personally identifiable information is handled.
~~~~


## Research Design

### Study type

**選択**：`Simulation study`（Claude Code の推奨（既存データでモデル＝パイプラインの性能を評価する研究）。登録画面で PI が確認）

### Intention for causal interpretation

**選択**：`No causal relationship inferred`（Claude Code の推奨（因果は推論しない）。登録画面で PI が確認）

### Blinding of experimental treatments

**選択**：`No blinding is involved.`（Claude Code の推奨（盲検化は行えない。§4-2）。登録画面で PI が確認）

### Additional blinding during research or analysis

§4-2・§4-3。英語 6,205 字。

~~~~text
### 4-2. Declaration regarding blinding

No blinding is performed (it cannot be performed). The study is conducted by 1 person, the sole PI (Koji Fujimoto), who is responsible for all of the pipeline development, the evaluation runs, and the writing.

As an alternative, the following procedural controls are put in place.

- The freeze date of the primary-analysis ranking is fixed in advance as a calendar date (2026-11-14). A delay of up to 3 business days is permitted for technical reasons only; no postponement or advancement is made on the grounds of how the results or intermediate outputs look.
- An upper limit is set on the number of evaluation runs against the gold set (by stage, 1 + 3 + 5 = 9 in total).
- Provenance of the frozen code is retained by SHA-256.
- The log of all ranking versions generated during the development period (out/ranking_versions.jsonl) is deposited (§4-2-1).
- All report JSON files (including those of failed runs) are deposited.

The enforceability of these controls has the following limitations.

1. The PI has memorized the 20 gold targets (because the PI curated them personally). By directly opening an intermediate ranking CSV, the PI could approximate recall@100 without ever launching recall_at_k.py. The blind viewer (eval/mask_gold_in_dev.py; §4-2-1) merely changes the default viewing route, and direct viewing of files by the PI cannot be physically prevented. Therefore, this is not enforceable blinding.
2. The ranking version log shows only "the versions that were recorded." It cannot show the absence of versions generated without being recorded.
3. Therefore, the held-out claim of this study is "a self-report made after codifying the rules and leaving as many verifiable traces as possible." This study will not be described as "blinded" or "verified by a third party."

#### 4-2-1. Ranking version log and blind viewer

The following 2 scripts have been implemented. Both scripts are subject to the freeze, and their SHA-256 hashes are registered in §10-1.

- eval/log_ranking_version.py (ranking version log): the integration script that writes the ranking (pipeline/combine_layers.py) automatically appends 1 line each time it writes a ranking. There is no room for a person to influence whether a record is made. freeze-target shows "the highest version created on or before the freeze date," and this is checked against the actual artifact (§7-7). The ranking version log out/ranking_versions.jsonl is deposited.
- eval/mask_gold_in_dev.py (blind viewer): displays not even 1 gene name, and displays only counts and the distribution of points. It can be built without knowing the gold targets, and it leaks nothing about the ranks of the gold targets. An approach that displays the ranking with only the rows of the 20 gold targets masked is not adopted. Reason: the positions of the masked rows themselves would reveal the ranks of the gold targets (if ranks 3 and 17 are masked, the gold targets are there), and, moreover, selecting the rows to mask would require reading gold_set.csv during the development period, which is incompatible with the read count of 0 during the development period in §7-6.
- All 7 tests of both scripts (including that no gene names appear in the display and that no tool opens gold_set.csv) have passed.

Technical limitation: direct viewing of files by the PI cannot be physically prevented. The blind viewer is not enforceable blinding (§4-2, limitation 1).

### 4-3. Design of isolation: the complete list of what was done

This study does not prove "the absence of leakage." Because a proof of completeness is impossible in principle, the study instead commits to the following 3 things.

1. The complete list of blocked identifiers is published: eval/denylist_gold_sources.txt (18 publications / 53 identifiers; breakdown: PMID 18 / PMCID 15 / DOI 20; including 2 preprint-version DOIs). This file is the sole canonical source, and its SHA-256 is frozen. No identifiers are added or deleted after registration.
2. The complete manifest of retrieved publications is deposited: out/retrieved_manifest.jsonl (1 record per 1 publication; publications for which no identifier could be obtained are also recorded as identifier: null, together with source_url). The reported values are "the number of elements in the intersection of the N entries of the retrieval manifest and the 53 deny-list identifiers, and the complete list of matching identifiers." These are stated even if the number is 0.
3. An upper limit on the number of gold evaluation runs is set in advance (1 + 3 + 5 = 9), and all run logs are published.

Relationship between the 18 publications of the deny-list and the 14 gold sources (not an inconsistency): de-duplicating the supporting publications in the gold construction record yields 17 papers, and these plus 1 sister publication of G20, i.e., 18 publications, are what the deny-list covers. On the other hand, the source_id column of gold_set.csv has 14 unique values, and these are a subset of the 18 publications (the primary sources, with only 1 assigned to each target as its representative). The primary blocks of the permutation test (§7-4) use the latter 14 groups.

Verification is limited to the range that can be detected mechanically. If a deviation is found, all instances are reported as deviations, and the ranking is not rebuilt.

Limitation in principle of isolation: isolation from the LLM pre-training corpus is impossible in principle, and the held-out status of this study is limited to "isolation from the pipeline construction corpus." Moreover, only the designated source papers can be blocked; reviews and later papers that cite the same findings, and the knowledge the LLM already has, remain. Blocking therefore reduces, but does not prevent, leakage from the source papers. What this study measures is "whether the known shared targets can be recovered from the remaining literature after the primary source papers are removed", not prospective discovery ability. The comparator's Open Targets scores include evidence from automated text mining of papers (Europe PMC) that is not subject to the blocking (examined by the sensitivity analysis ⑩ of §7-5).
~~~~


### Study design

§4-1・§4-4・§4-5・§4-6・§4-7・§4-8。英語 27,991 字。

~~~~text
## 4. Design Plan (study design)

### 4-1. Study type

This is an observational and computational study (in silico secondary data analysis), not an interventional trial.
However, the "intervention" in this study is the pipeline itself, and §6-3-1 uniquely defines 1 configuration by enumerating the list of evidence layers and the integration weights numerically. Reason: to prohibit changing the configuration and swapping the changed configuration in as the primary analysis.

### 4-4. Relation to prior work (the novelty is not overclaimed)

Each of the following elements has already been reported, and this study does not claim them as novel.

- Target exploration and drug-discovery hypothesis generation by multi-agent LLMs: Co-Scientist (Nature 2026, 10.1038/s41586-026-10644-y) / Robin (Nature 2026, 10.1038/s41586-026-10652-y) / Biomni (10.1101/2025.05.30.656746). Not claimed as novel.
- Literature agents that perform citation verification: PaperQA2 (10.48550/arXiv.2409.13740). Not claimed as novel.
- Benchmarks that compare LLM rankings × Open Targets by "recovery of known targets in the top K": TargetBench 1.0 (Sci Rep 2026, 10.1038/s41598-026-47765-3 / preprint 10.1101/2025.08.06.668866). Not claimed as novel. The universe size (HGNC protein-coding ≒ 19,291) is also nearly identical to that of this study.
- Having an LLM extract gene–disease findings from the literature, ranking genes from them and evaluating the ranking against known positives, including a comparison with directly querying an LLM given no documents: LORE (Li et al., Brief Bioinform 2025, 10.1093/bib/bbaf070; disease–gene pathogenicity; it also reports that replacing the extractor with a small open-weight model left performance almost unchanged). Scoring all genes solely from retrieved literature evidence (drug targets): R2E (Patel et al., ACL 2025, 10.18653/v1/2025.acl-long.167). Not claimed as novel.
- Calibration of ranking methods with held-out known positives: leave-one-out, as used since ENDEAVOUR (Nat Biotechnol 2006, 10.1038/nbt1203). Not claimed as novel.
- Triangulation of multi-layer evidence: Lawlor, Tilling & Davey Smith (IJE 2016, 10.1093/ije/dyw314). Not claimed as novel.
- Pathway-level directional concordance between pain models × stress models: Descalzi et al. (Sci Signal 2017, 10.1126/scisignal.aaj1549). The concept and conclusions have already been reported. The only remaining difference is the unit of application. That is, in the primary analysis, it is the combination of taking, on the pain side, human peripheral nerve (surgically resected Morton's neuroma vs control nerve; GSE250152) and, on the psychiatric side, cerebral cortex snRNA-seq from human patients with MDD (GSE144136), and linking human peripheral and central tissue in the same pipeline (in the sensitivity analysis, the pain side is replaced by mouse dorsal root ganglion nerve-injury models, GSE154659 [SpNT / ScNT / Crush vs Naive], crossing species through HCOP 1-to-1 orthologs). In Descalzi et al., both the pain model and the stress model are mouse brain.

Differences from TargetBench 1.0 (a statement of fact, not a claim of novelty): in TargetBench 1.0, LLMs received no documents and directly output ranked targets in response to a standardized prompt. In this study, the LLM has no search capability and is restricted to extracting pre-specified types of primary findings from literature retrieved by a script; ranks and scores are computed by code as the number of supporting papers minus the number of refuting papers (§6-3-1). The source papers for the 20 held-out known shared targets are excluded at both the search and full-text retrieval stages, and the intersection between all retrieved documents and the exclusion list is reported (§4-2-4, §4-7). As in TargetBench 1.0, the comparator is a frozen Open Targets ranking; however, the targets of this study are those implicated in both chronic pain and depression/anxiety, and the number of held-out positives within the top 50 and top 100 is compared using an exact McNemar test (§7). Because the diseases, the choice of K, and the metrics differ, the numbers are not compared with those of TargetBench 1.0. The comparison with an LLM given no documents (§7-5 ⑪) is a secondary analysis that performs, on this study's task, the kind of comparison that LORE has already done, and is not claimed as novel.

The DOIs, authors, journal names, and years of the publications listed in this section and in §4-5 were checked against the original sources via CrossRef (via arXiv for arXiv publications and via GEO for datasets) before registration.

Accordingly, the increments claimed by this study are limited to the following 2 points.

1. Control conditions: an analysis plan publicly registered before even 1 ranking is generated; isolation of the source publications by deny-list blocking at the search stage and the full-text retrieval stage and by the retrieval manifest; exact tests; stopping rules; and unconditional deposit of all rankings.
2. Domain of application: evaluating pain × psychiatric comorbidity pairs across peripheral tissue (pain side: human peripheral nerve from Morton's neuroma in the primary analysis; mouse dorsal root ganglion nerve-injury models in the sensitivity analysis) and central tissue (psychiatric side: cerebral cortex of human patients with MDD) (human data comparing dorsal root ganglia with and without pain, and spinal dorsal horn data, are not used in the primary analysis; statement of limitations in §5-2).

Increments (i) and (ii) in the Description (§2-1, §2-2) are summaries of increments 1 and 2 in this section. Because of the length limit, the Description does not explicitly mention "unconditional deposit of all rankings" (§10-7), which is included in increment 1; this is an intentional omission, and it does not mean that the Description broadens the scope of the increments. The authoritative text that defines the scope of the increments is the 2 points above in this section.

Expressions such as "novel" / "first" / "the first citation-verified …" are not used.

### 4-5. Recent background literature (references as of registration)

- Vitali E et al. Int J Mol Sci 2025;26(19):9382, 10.3390/ijms26199382 — narrative review of low-grade inflammation shared by MDD and comorbid conditions
- Sedda S et al. Biomedicines 2025;13(2):503, 10.3390/biomedicines13020503 — shared inflammatory pathways of fibromyalgia × depression × autoimmune diseases (PRISMA-compliant SR)
- Chawla A, Turecki G et al. Nat Genet 2025;57(8):1890-1904, 10.1038/s41588-025-02249-4 — snATAC-seq in MDD (GEO GSE246443, dlPFC BA9). Candidate resource for an epigenomic layer
- Maitra M et al. Nat Commun 2023;14:2912, 10.1038/s41467-023-38530-5 — GSE213982, 38 females (MDD 20, controls 18), dlPFC. Candidate that could compensate for the sex bias of the current GSE144136 (Nagy 2020, males only)

The datasets listed in this section (GSE246443, GSE213982) are not included in the evidence layers of the primary analysis. The psychiatric-side single-nucleus data are specified as GSE144136, as stated in §5-2, and §6-3 prohibits adding, deleting, splitting, or merging layers after registration. All additional analyses using these datasets are exploratory and are never used to decide the confirmatory hypotheses.

### 4-6. Study period and environment

- Study period: 2026-09-01 to 2026-12-01 (fixed 3 months; no extension)
- Freeze date of the primary-analysis ranking: 2026-11-14 (Sat)
- Computing environment: local GPU workstation (RTX 5090 / Ubuntu 24.04) + Modal (burst)

### 4-7. Contamination audit

The definition of the audit and its exclusion settings are registered in advance. Reason: because the reported value changes depending on the exclusion settings, if the definition were not registered, room would remain to shift the reported value post hoc toward the favorable side.

The content fixed in advance is as follows.

- Script: eval/audit_gold_contamination.py (standard library only; SHA-256 in §10-1).
- Search terms: the 20 gold official symbols + aliases + the 53 deny-list identifiers. The aliases are the union of 2 lists fixed in the audit script. One is the built-in list (19 entries; only those corresponding to gold symbols are used), and the other is EXTRA_ALIASES (former names and conventional names widely used in the literature, checked by hand against the 20 gold targets). The source of the aliases and the reasons are recorded in the provenance of the output. The HGNC general alias table has 50 entries for the 20 gold targets, but because many of them are short words that collide with other meanings (examples in sealed file X01), they are not added to the audit search terms. The number of search terms is stated at the end of this section as a result of the run immediately before registration (⓪).
- Word boundaries: Python's \b is not used because it malfunctions in Japanese text; instead, lookahead/lookbehind restricted to ASCII alphanumerics and _ is implemented. Cases in which a symbol is immediately followed by a particle or the like in Japanese text are detected, and other gene symbols that contain the symbol as a substring are not detected (concrete examples in sealed file X02).
- Output: `<out>.json` (provenance + all hits) and `<out>.txt` (human-readable, with ±120 characters of context before and after). The provenance records the SHA-256 of the gold set, of the deny-list, and of the audit script itself, the run date and time, the complete list of search terms, and the exclusion settings.
- Exit codes: 0 = 0 hits / 1 = hits present / 2 = invalid input.
- Run timing (3 runs in total, fixed in advance): ⓪ 1 run immediately before registration (the result is stated in this section), ① at the freeze of the primary-analysis ranking CSV (2026-11-14), and ② immediately before running recall_at_k.py. The runs in the analysis phase are the 2 runs ① and ②; ⓪ is a run separate from them that belongs to the registration procedure.
- Audit targets: 3 locations, namely the pipeline-side repository, the folder for the agent, and the agent output folder (fixed commands below). eval/ is excluded by default (because it is natural for the evaluation components to reference the gold set).
- Definition of the reported value: the "post-exclusion hit count" (the count after applying the exclusions below). Because the 3 folders are audited in 3 separate runs, the reported value is the sum of the post-exclusion hit counts of the 3 runs, and the breakdown is also reported. The total count before exclusion remains in the report JSON as a reference value, but the numbers mentioned in the Methods and Abstract are uniformly the post-exclusion values.
- Reported even if 0: all JSON and TXT files from both runs ① and ② are attached to OSF, and the Methods state "the fact that the audit was performed, the post-exclusion hit count, and the results of classifying the hits." This is reported even if there are 0 hits.
- Known limitation: the current PMID_RE = (?<!\d)\d{7,8}(?!\d) does not detect old PMIDs with fewer than 7 digits. Because all 18 PMIDs in the current deny-list have 8 digits, there is no actual harm, but if old publications were added to the deny-list in the future, they would be silently missed. This limitation is registered as part of the specification.

Targets excluded and the reasons (items that structurally always produce hits):

- The preregistration documents themselves (`preregistration/**`; they include the sealed file and legitimately enumerate the 20 gold symbols and the 53 deny-list identifiers)
- The ranking CSV and baseline CSVs covering the entire universe (because §6-3 mandates output of all entries, they structurally always contain the 20 gold targets)
- The deny-list file and the gold file themselves
- The retrieval manifest and the block log (which are the objects of a normalized check by a dedicated reconciliation script)
- `.git/**`
- Literature-derived files: the L1 corpus corpus_records.jsonl, the full texts `fulltext/**` and their index, the reading-order table, the screening table, and the claims table; the outputs of the 3 layers out/layer_L*; the rankings of the weight sensitivity analysis `out/sensitivity/**`; the evaluation report out/recall_report.json; and the outputs of the pilot run (literature on asthma × atopy)

Reason for excluding literature-derived files: the gene names of the gold targets naturally appear thousands of times in the pain and psychiatric literature, and the layer outputs and rankings contain all genes in the universe. String matching of names cannot distinguish "a gene name appeared in the literature" from "the list of gold targets leaked into the procedure," so the audit would always return "hits present" and lose its meaning. What this audit watches for is the latter.

Instead, literature-derived files are checked by the following mechanical checks ①–③ (all results are attached to OSF).

① pipeline/retrieval_gate.py verify-corpus: that every entry in the corpus carries the gate stamp of the retrieval gate, and that re-checking the identifiers of all records against the deny-list yields 0 matches (if there is even 1, exit code 4; the analysis does not proceed).
② eval/verify_manifest_vs_denylist.py: reconciliation of the full-text retrieval records against the deny-list (commitment 2 in §4-3).
③ pipeline/layer_L1_literature.py score: that the corpus, the reading order, the full-text index, and the full texts do not differ by even 1 byte from the sealed copies stored in a location to which the agent cannot write.

The targets of the name audit are restricted to locations that do not come from the literature (code, settings, the instructions to Claude Science, the folder for the agent, and the agent's reports). The agent is instructed to write gene names only in the screening table and the claims table and not to write them in its reports. Therefore, if a gene name of a gold target appears in a report, that in itself is treated as a candidate for (c).

Because the script records the exclusions in the report JSON, third parties can verify the appropriateness of the exclusions.

Classification procedure (all post-exclusion hits are judged in this order): (b) incidental string match (not used as a gene or as a publication identifier) → (a) legitimate mention (the evaluation design is discussed in a file that does not become an input to the pipeline) → (c) true leakage (a gold target name, alias, or deny-list identifier appears in an input, intermediate product, or prompt of the pipeline). Literature-derived files are subject to the exclusions above, and whether deny-list identifiers appear in them is judged by mechanical checks ① and ②. The judgments are listed for each 1 hit as "hit term / file path / class / 1-sentence rationale for the judgment," and the list is attached to OSF. The judge is the PI alone.

"Hit = contamination" does not hold. The symbols and aliases of G08, G19, G15, G11, G02, G09, etc. tend to collide with common words and with substrings of other words, and the script flags these as risk=high. This audit is post hoc detection based on string matching and does not prove the absence of contamination (names not listed, deleted intermediate files, and the LLM pre-training corpus cannot be scanned; §4-3). If there is even 1 case of (c), it is recorded as a deviation, and its scope of impact is described in the Discussion. The ranking is not rebuilt in response to the audit results.

Wording to be written in the Methods if (c) is 0 (fixed in advance, verbatim): so as not to change the wording according to the direction of the results, the following text is stated as is.

"A contamination audit (audit_gold_contamination.py, the fixed commands in §4-7) was performed 2 times, at the freeze and immediately before evaluation. The post-exclusion hits were n in each run; all of them were classified by hand, and the number of hits in class (c) (true leakage) was 0. In addition, the audit was also performed 1 time immediately before registration with the same commands, and its result was stated in §4-7 of the preregistration document (the runs in the analysis phase are the 2 runs above; the 1 run immediately before registration is a run separate from them that belongs to the registration procedure). However, this audit is post hoc detection based on string matching and does not prove the absence of contamination (names not listed, deleted intermediate files, and the LLM pre-training corpus cannot be scanned; §4-3)."

If (c) is 1 or more, "was 0" above is replaced with the actual count, and the deviation record under §10-3 and the impact assessment in the Discussion are always stated alongside it.

Fixed commands: because the audit script examines only 1 folder in 1 run, the 3 folders (① the pipeline-side repository, ② the folder for the agent, ③ the agent output folder) are audited in 3 separate runs. The runs are executed on the GPU workstation, and the working folder is the repository (R=/mnt/ssd_models/claude-science/repo/pain-psychiatry-target-nomination). `<段階>` (the stage) is one of 0prereg (⓪ immediately before registration) / 1freeze (① at the freeze) / 2preeval (② immediately before evaluation). Before running, the instructions pasted into Claude Science are copied to /home/fujimoto/claude-science-agent-out/_instructions/ (so that the instructions are included in the audit targets). Only at ⓪, as ④, the clean copy of the registration text is placed in 1 folder and audited with the same script to confirm the seal. The expected value is 0 hits (not even 1 gold target name, alias, or deny-list identifier remains).

```
COMMON="--max-bytes 20971520 --max-hits 5000"
# ① repo (code, settings, outputs of the layers and the ranking; eval/ is excluded by default)
python eval/audit_gold_contamination.py "$R" --out out/contamination_audit_<段階>_repo.json $COMMON \
  --exclude 'preregistration/**' --exclude '.git/**' --exclude 'out/contamination_audit*' \
  --exclude 'out/pipeline_ranking.csv' --exclude 'out/sensitivity/**' --exclude 'out/layer_L*' \
  --exclude 'out/cooccurrence_baseline.csv' --exclude 'out/recall_report.json'
# ② folder for the agent (retrieval gate, retrieval rules, checking tools; the copy of the deny-list is under eval/ and is therefore excluded by default)
python eval/audit_gold_contamination.py /home/fujimoto/claude-science-agent-view \
  --out out/contamination_audit_<段階>_view.json $COMMON --exclude 'eval/denylist_gold_sources.txt'
# ③ agent output folder (excluding literature-derived files, examines the reports, the copies of the instructions, and everything else)
python eval/audit_gold_contamination.py /home/fujimoto/claude-science-agent-out \
  --out out/contamination_audit_<段階>_agentout.json $COMMON \
  --exclude 'main/corpus_records.jsonl' --exclude 'main/fulltext/**' --exclude 'main/fulltext_index.jsonl' \
  --exclude 'main/L1_reading_order.csv' --exclude 'main/L1_corpus_snapshot.json' \
  --exclude 'main/L1_screening.csv' --exclude 'main/L1_claims.csv' \
  --exclude 'main/denylist_blocks.jsonl' --exclude 'main/retrieved_manifest.jsonl' --exclude 'pilot_decoy/**'
# ④ (only at ⓪) seal check of the clean copy of the registration text: place the clean copy in 1 folder and audit it. Expected value: 0 hits (not even 1 gold target name, alias,
#    or deny-list identifier remains). Performed within the same 1 run as ⓪, without increasing the number of reads of gold_set.csv (within the scope of the exception in §7-6)
python eval/audit_gold_contamination.py <清書版を置いたフォルダ> --out out/contamination_audit_0prereg_registrationtext.json $COMMON
# mechanical checks of literature-derived files (①② in §4-7; ③ is performed inside layer_L1_literature.py score)
python pipeline/retrieval_gate.py --out-dir /home/fujimoto/claude-science-agent-out/main verify-corpus
python eval/verify_manifest_vs_denylist.py --manifest /home/fujimoto/claude-science-agent-out/main/retrieved_manifest.jsonl \
  --denylist eval/denylist_gold_sources.txt --out out/manifest_verification_<段階>.json
```

The exclusion of out/contamination_audit* is to prevent the audit results of an earlier stage (which include the context before and after each hit) from producing hits again at the next stage.

Reading of gold_set.csv at ⓪: because the audit script reads gold_set.csv to construct the search terms, ⓪ (immediately before registration) is a read during the development period. It is read only at this 1 run ⓪, but recall@k, ranks, and scores are not computed, and the run is not counted in the number of evaluation runs (the exception in §7-6). The seal check ④ is performed within the same 1 run as ⓪ and does not increase the number of reads of gold_set.csv. ① (at the freeze) and ② (immediately before evaluation) are performed after the development period.

The audit values from past trials (38 and 116) were both obtained under old conditions without exclusions applied and cannot be compared with the reported values of this registration. They are not treated as final values.

Results of the run immediately before registration (⓪) (number of search terms, post-exclusion hit count [total across the 3 folders and breakdown], breakdown by class (a)/(b)/(c), SHA-256 of the output JSON, run date and time, result of the seal check ④): number of search terms 131 (20 gold official symbols + 58 aliases + 53 deny-list identifiers); post-exclusion hit count 7 in total (① the pipeline-side repository 7 / ② the folder for the agent 0 / ③ the agent output folder 0); classification (a) 7 / (b) 0 / (c) 0 (the judge is the PI): 6 hits in the preliminary demo script `demo/scvi_demo.py` (declaration 1 in §9-5) and 1 hit in the description at the top of `pipeline/build_agent_view.py`, in which 1 gold symbol is written as an example of the format of the deny-list annotations; neither file is placed in the folder for the agent, and neither becomes an input, intermediate product, or prompt of the pipeline; SHA-256 of the output JSON: ① `f490f3376ad3e6f5956a92879a75a803739d048bf38d68db30ec3e1170e95215` ② `869c83597fac50653f47b5f959082170a0cec8b13e43a9b95936778a218c6b7a` ③ `dd2612ba4a8bc68c9c888a071953079106176c25632923b149513c08c60c5dbe` ④ `e663ea2601db464fd3e602b97ba788a6282dd61a0ed988fb35e0f5951f7ff1ec`; run date and time 2026-10-29T20:55:39+09:00 (④ 2026-10-29T20:55:40+09:00); seal check ④: 0 hits in the 4 files of the registration text (the Japanese and English clean copies and the 2 versions for entry into the registration form, in Japanese and English and in English only). Before the run, the 4 instructions pasted into Claude Science were copied to /home/fujimoto/claude-science-agent-out/_instructions/ and were included in ③. Mechanical checks ① and ② of literature-derived files (the corpus of the main analysis does not yet exist, so only the folder of the pilot run was checked): verify-corpus OK (all 80 entries carry the gate stamp; 0 deny-list publications), and the reconciliation of the retrieval records is clean.

### 4-8. Extraction criteria from the literature corpus

The extraction criteria from the literature corpus are preregistered. Reason: extraction from the literature corpus is the most upstream step that produces the ranking (= the intervention), and unless what is accepted as evidence and what is discarded are specified in advance, they could be decided freely during the study period.

The extraction criteria are the following 5 items and supplementary rules 6–9 (verbatim). The same content is also stated in the continuation of field (c) of the literature layer (L1) in §6-3-1, and the two are identical.

1. Species covered: human + rodent. No weighting is applied (for a finding in either species, 1 item = 1 item). The species is recorded, and the breakdown by species is reported exploratorily.
2. Directionality requirement: involvement in both the pain side and the psychiatric side is required, but concordance of the direction of increase or decrease is not required. Where the direction is reported, it is recorded and reported exploratorily.
3. Evidence types accepted: interventional experiments (knockout, pharmacological blockade, overexpression, etc.) and observational associations are accepted. In silico predictions are excluded.
4. Types of claims excluded: ① only a secondary mention in a review (no primary data) ② retracted papers ③ literature whose full text cannot be accessed (cannot be verified from the abstract alone).
5. Collection of negative examples by the critic: a primary finding that explicitly negates the bilaterality of the gene in question (e.g., a primary report that a knockout showed no phenotypic change on one side only / that an effect was not replicated) counts as 1 item = −1. "Not being mentioned" is not treated as a negative example.

The 5 items above were determined solely on biological and implementation principles, and which of the 20 gold targets satisfy each criterion was not consulted.

Supplementary rules (4 points that could not be decided uniquely by the 5 items alone in the pilot run, fixed in wording before registration):

6. Definition of a claim (supplement to criteria 2 and 3): a "claim" is a primary finding in which the authors made the gene (or gene product) itself the object of manipulation or measurement and, on the basis of the result, stated its involvement in the pathology of the side in question. A gene that was merely read out as a measured item, and whose involvement the authors do not discuss, is not counted as a claim.
7. Scope of negative examples (supplement to criterion 5): negative examples are limited to primary findings in which, in an experiment or analysis designed to test the involvement of the gene in the side in question, involvement was refuted (no effect; not replicated). A "no change" within a complementation experiment (such as a deficiency in a state where it is supplied from outside), the absence of a change in expression, and a null result in a study with a different purpose are not treated as negative examples.
8. Restatement of previously reported findings (supplement to criterion 4①): the presence or absence of primary data is judged finding by finding. Even within the same paper, findings from analyses or experiments newly performed in that paper are counted, and citations or summaries of previous reports (including summary tables) are not counted.
9. Scope of the two sides (supplement to criterion 2): pain side = chronic pain (including headache disorders such as migraine; in humans, a diagnosis or a rating scale; in rodents, tests of pain-like behavior). Psychiatric side = depression and anxiety disorders (in humans, a diagnosis or a rating scale; in rodents, tests of depression-like and anxiety-like behavior). Higher-level concepts that cannot be assigned to either side, such as stress exposure alone, sleep disorders alone, or "comorbidities in general", are not counted as that side.

Like items 1–5, supplements 6–9 were determined solely on biological and procedural principles, without reference to how the targets on the gold list are treated under each rule. Supplements 6–9 were introduced because concrete cases in which the application was unclear arose in a pilot run of 10 papers on an unrelated disease pair (asthma × atopic dermatitis). In particular, supplement 6 was made consistent with the policy (criteria 1–5) of restricting the literature layer to "verified claims" and not using raw mention counts, because the pilot run showed that counting genes that were merely measured increases the number of genes that receive points 3- to 5-fold and that standard genes measured in every paper mechanically gain points.

Supplementary details on how the L1 corpus is built (search queries, screening, scope and order of reading) and on how points are assigned are stated verbatim in §6-3-1.

If the extraction criteria are changed after registration, this is recorded as a deviation under §10-3.
~~~~


### Randomization

新しく書いた短い文。

~~~~text
Not applicable. Because this study does not assign interventions, no random assignment is performed. Ties are ordered not by random numbers but by SHA-256 with a fixed salt (§7-2), and the permutation test uses complete enumeration without random numbers (§7-4). Random numbers are used only for the bootstrap of the effect size, with a fixed seed (§7-3).
~~~~


## Sampling

### Data collection procedures

§5-2。英語 7,040 字。

~~~~text
## 5. Sampling Plan / Data sources

### 5-2. List of data sources

For each data source, the data source, species, and version and freeze status are recorded by category.

- Literature corpus (L1)
  - Data source: Europe PMC (search API, full-text XML; open access, indexed in PubMed, English, reviews excluded; §6-3-1 "How the L1 corpus is built")
  - Species: — (literature on humans + rodents)
  - Version / freeze status: The snapshot retrieval date is fixed when the corpus is built after registration and is recorded in the freeze record. No further retrieval is made thereafter. Only literature that has passed the deny-list and been ingested via pipeline/retrieval_gate.py is used (§4-2-4).
- Baseline (principal)
  - Data source: Open Targets Platform
  - Species: human
  - Version / freeze status: Frozen at 2026-08-11T03:22:43Z with dataVersion 26.06 / apiVersion 26.6.3. eval/frozen/opentargets_baseline_26.06.csv. Not re-retrieved for the primary analysis.
- Universe
  - Data source: HGNC complete set
  - Species: human
  - Version / freeze status: Approved × protein-coding. Frozen as eval/universe_protein_coding.txt (N = 19,299) (SHA-256 in §10-1).
- Baseline (literature-prominence control)
  - Data source: NCBI gene2pubmed + PubMed query
  - Species: — (Gene ID based; the tally covers the universe = human protein-coding genes)
  - Version / freeze status: gene2pubmed was retrieved at 2026-10-22T01:29:39Z (retrieval record and SHA-256 in §9-4 and §10-1). The PubMed query is run only 1 time, on the freeze date (§6-4, §7-7).
- Pathway–interaction (L2)
  - Data source: Reactome release 97 / UniProt 2026_03 (interaction field of human reviewed entries) / HGNC complete set (for ID mapping)
  - Species: human
  - Version / freeze status: Retrieved 2026-10-16. SHA-256 in §6-3-1 "L2 inputs".
- Further checks (not a layer)
  - Data source: ChEMBL / ClinVar
  - Species: —
  - Version / freeze status: These are further checks and are not entered into the score.
- Pain side, bulk (L3, primary analysis)
  - Data source: GSE250152 (Sandy-Hindmarch 2025 Pain, DOI 10.1097/j.pain.0000000000003472, PMID 39588776; human peripheral nerve bulk RNA-seq: 22 surgically resected Morton's neuromas [18 female, 4 male] and 11 control nerves [4 female, 7 male; a mix of digital, motor and sensory nerves])
  - Species: human
  - Version / freeze status: Retrieved 2026-10-25. SHA-256 in §6-3-1 "L3 inputs".
- Pain side, single-nucleus (L3, sensitivity analysis)
  - Data source: GSE154659 (Renthal 2020; DRG; nerve-injury models SpNT / ScNT / Crush and Naive)
  - Species: mouse
  - Version / freeze status: Retrieved 2026-10-09. SHA-256 in §6-3-1 "L3 inputs".
- Psychiatric side, single-nucleus (L3)
  - Data source: GSE144136 (Nagy 2020; dlPFC; MDD 17 / controls 17; all male)
  - Species: human
  - Version / freeze status: Retrieved 2026-10-09. The analytic replicate unit is batch, 6 vs 6 (§6-3-1). Additional candidates (GSE213982, etc.) are treated as exploratory.
- Orthologs (L3, sensitivity analysis only)
  - Data source: HCOP human–mouse 15-column
  - Species: —
  - Version / freeze status: Retrieved 2026-10-09. Only 1-to-1 correspondences are used (§6-3-1).
- Gene-ID mapping (L3, primary analysis)
  - Data source: HGNC complete set (the same file as for L2)
  - Species: human
  - Version / freeze status: Retrieved 2026-10-16. Maps the pain-side Ensembl gene IDs to official symbols (§6-3-1).
- GWAS
  - Data source: Johnston 2019 pain GWAS / Howard 2019 MDD GWAS, version excluding 23andMe (released by PGC)
  - Species: human
  - Version / freeze status: The version including 23andMe is not used because it requires a DTA (retrieval date-time and SHA-256 in §6-3-1 "L2 inputs").

The following pain-side data, initially considered as candidates, are not used for the expression layer: GSE59739 (Usoskin, mouse DRG) / GSE103892 (Sathyamurthy, mouse spinal cord) / GSE103840 (Häring, mouse spinal dorsal horn) / Tavares-Ferreira human DRG processed version / CELLxGENE human DRG .h5ad. All of these are atlases of healthy individuals with no comparison between injury and control, so an LFC cannot be computed. Human pain-side data were searched again on 2026-10-25 (GEO, PubMed / Europe PMC, SPARC / Pennsieve, CELLxGENE, ArrayExpress; dbGaP and EGA could not be searched exhaustively). No public data comparing dorsal root ganglia with and without pain were found; the only comparable public human data were the peripheral-nerve data GSE250152. Dorsal root ganglion data with and without pain (Ray 2023, dbGaP phs001158) require, in addition to an access application, a storage environment compliant with a US information-security standard (NIST SP 800-171), which cannot be prepared within the period of this study, so they are not used (2026-10-27). The CELLxGENE human DRG .h5ad was retrieved and analyzed before registration and, because it was judged in §9-5 Declaration 1 ⑥ to fall under §9-3, it is also excluded from the primary-analysis inputs on that ground, separately from the reason above (§9-5 Declaration 1 ⑥, §10-3).

Limitation (pain-side tissue and sex; species difference in the sensitivity analysis): in the primary analysis, both sides of the expression layer are human (pain side = peripheral nerve GSE250152; psychiatric side = cerebral cortex GSE144136). The following limitations will be stated explicitly in the Methods and the Discussion regardless of the direction of the results.

- The pain-side tissue is peripheral nerve, not dorsal root ganglion (where the neuronal cell bodies are). Bulk peripheral nerve contains axons, Schwann cells, fibroblasts, immune cells and so on, and does not contain expression from neuronal cell bodies. The difference in tissue is addressed by evaluating the direction of change on the two sides (cross-tissue concordance).
- Morton's neuroma is a focal lesion of a digital nerve of the foot and need not represent chronic pain in general. The control nerves are a mix of sites (digital, motor and sensory nerves).
- Group and sex are strongly imbalanced (neuroma 18/22 female; control nerves 4/11 female). Sex is included as a covariate (§6-3-1), but the disease group has only 4 males and no sex-by-group interaction is estimated. The psychiatric side is all male, so the sex composition of the two sides does not match.
- The species limitation arises only in the sensitivity analysis (pain side = mouse dorsal root ganglion, GSE154659). Comparing across species requires mapping genes through human–mouse orthologs (HCOP 1-to-1 correspondences only); genes without a correspondence or with one-to-many correspondences drop out of the evaluation (the sensitivity analysis can evaluate 44.6% of the universe = 8,612 genes; genes belonging to gene families are structurally 0), and changes in the mouse are not guaranteed to match changes in humans. The primary analysis (human with human) needs no such mapping and can evaluate 71.6% of the universe (13,827 genes) (§6-3-1).
- In (b) of §6-3-1 (1), the species is stated for each layer input.
~~~~


### Sample size

新しく書いた短い文。

~~~~text
20 held-out positive targets (§5-3, §6-2). The evaluation universe is the 19,299 HGNC protein-coding genes (§6-5).
~~~~


### Sample size rationale

§5-3。英語 4,220 字。

~~~~text
### 5-3. Sample size (= the number of held-out positives) and the power it determines

The sample size cannot be increased after the fact. The held-out positives are 20 targets, and this imposes, through the discreteness of the tests, a hard lower bound on the detectable effect size.

- Discreteness of McNemar: with fewer than 5 discordant pairs (b + c ≤ 4), one-sided p < 0.05 cannot be reached under any configuration.
- Discreteness of the permutation test: with an effective number of blocks B_eff ≤ 4, p < 0.05 cannot in principle be reached (the smallest attainable p ≒ 2^−B_eff).
- Requirement of joint rejection: because success requires rejection at both k=50 and k=100, the joint power is lower than the power at a single k.

For reference: one-sided power at a single k under an independence assumption (conservative). For each pair of recall for our method and recall for OT, values are shown in the order "one-sided, G=20 / one-sided, 13 clusters".

- Our method 0.60, OT 0.30: 0.46 / 0.27
- Our method 0.70, OT 0.30: 0.72 / 0.47
- Our method 0.80, OT 0.30: 0.91 / 0.69
- Our method 0.60, OT 0.20: 0.73 / 0.48
- Our method 0.90, OT 0.30: 0.99 / 0.89

This list covers the same 5 scenarios as the joint-power list below. The "one-sided, G=20" values match the "single k" values in the list below.

Power for the success criterion (joint rejection at k=50 and k=100). Because the correlation between the test results at the two k values is unknown, the power is presented bracketed within a range of assumptions. For each scenario, values are shown in the order "single k (one-sided, G=20) / joint, upper bound (perfect correlation) / joint, lower bound (the assumption that the rejection events at the two k are positively associated = p² under independence) / assumption-free lower bound (Fréchet, max(0, 2p−1))".

- Our method 0.60, OT 0.30: 0.46 / 0.46 / 0.21 / 0.00
- Our method 0.70, OT 0.30: 0.72 / 0.72 / 0.52 / 0.44
- Our method 0.80, OT 0.30: 0.91 / 0.91 / 0.83 / 0.82
- Our method 0.60, OT 0.20: 0.73 / 0.73 / 0.53 / 0.46
- Our method 0.90, OT 0.30: 0.99 / 0.99 / 0.98 / 0.98

Pre-declarations regarding power:

1. For a moderate effect (our method 0.60 vs OT 0.30), the joint power remains at 0.21–0.46 (under the assumption that the rejection events at the two k are positively associated; the assumption-free Fréchet lower bound is 0.00). That is, even if a true difference exists, the probability of being judged unsuccessful is higher.
2. Therefore, a result of non-success (failure to reject at least one of the 4 tests) must not be interpreted as evidence of the absence of an effect.
3. In the case of non-success, the joint-power list above will be cited, and, instead of the assumption-dependent lower bound (p²), the interval will be presented with the assumptions stated explicitly (so as not to make the power look higher than it is).
4. In the Results, power will not be recomputed after the fact from the observed b and c (observed power carries no information).

Note that the interval above concerns the 2 McNemar tests (k=50, 100). The success judgment in §8-1 is the rejection of all 4 tests, but the 2 tests against random are lower-bound checks against an expected recall@k ≒ 0.0026–0.0052, and their rejection probability is effectively 1, so the joint power can be approximated by the joint rejection probability of the 2 McNemar tests (this corresponds to "the substantive tests are 2" in §8-2). Also, the interval above is an interval under the assumption that the recall at k=50 and at k=100 are at the same level. In reality, the recall at k=100 is at least that at k=50, so depending on the scenario the power may fall outside the interval. As a response to insufficient power, enlarging the gold set, adding k values, or changing between one-sided and two-sided will not be done after registration.

Limitation: this design cannot detect the region in which "the hits of the two methods differ by 4 targets or fewer on the gold set". This fact is declared at the time of registration. If the result is non-significant, "there was no effect" and "the power was insufficient" will not be conflated in the writing.

(Details of the power calculation are in Attachment ①)
~~~~


### Starting and stopping rules

§7-6・§7-7・§10-2。英語 10,398 字。

~~~~text
### 7-6. Stopping rule (upper limit on the number of evaluation runs)

During the development period, recall against the gold set is not computed (count: 0). No process that reads `eval/gold_set.csv` is executed in the development loop. Furthermore, the ranks of gold targets in interim rankings are not consulted (this includes not only computation by script but also visual inspection, searching and sorting of the CSV). Because the PI has memorized the 20 gold targets, this route exists even without reading `gold_set.csv`.

The evaluation stages and their permitted counts are as follows.

- Stage (i): the run of the primary analysis after the freeze. It is carried out after the freeze procedure (§7-7) and items ⑨, ⑩ and ⑪ of §7-5 are finished (if any of them is not finished, it is carried out with those finished once 2026-11-18 has passed). In this 1 run, the primary analysis, all sensitivity analyses, all secondary analyses, all baselines and the permutation test are all output into the same JSON (1 process, 1 run). Permitted count: 1.
- Stage (ii): only after (i) has been completed, evaluation of 3 independent re-runs with the same configuration (1 evaluation each). Its content is defined in §7-6-1. Permitted count: 3.
- Stage (iii): evaluation of exploratory alternative configurations (layer subsets, weight changes, model/prompt changes). Only after (i) has been completed. Permitted count: at most 5.
- Total upper limit: 9.

The accompanying rules are as follows.

- All report JSONs are attached to OSF in full, with their execution date and time (this makes any excess or shortfall in the number of runs verifiable by third parties).
- Re-runs due to technical failures (crashes, input errors) are not counted toward the above numbers, but the JSON of the failed run (including partial output) and the complete standard output and standard error logs are also saved and deposited in full. Re-running after having seen the results is not permitted.
- The primary analysis is not replaced on the basis of the results of (ii) or (iii).
- The smoke test (`eval/test_smoke_full_universe.py`) is not included in this count. The test uses a synthetic gold set (20 items) selected deterministically from the universe and never opens `gold_set.csv`. It audits the arguments of all subprocesses launched by the test itself and asserts that `gold_set.csv` does not appear in the arguments. Therefore, the read count of 0 in the development loop (smoke tests and tests of the layer scripts and the integration scripts) is guaranteed by mechanism, not by a statement of policy.
- The only exception is the 1 run of contamination audit ⓪. Because the contamination audit of §4-7 uses the official symbols and aliases of the gold targets as search terms, `gold_set.csv` is read during the development period only in the 1 run immediately before registration (⓪). This 1 run computes no recall@k, ranks or scores at all, and does not open the ranking or layer outputs (these do not exist before registration, and are also subject to the exclusion of §4-7). It therefore does not fall under what this section guards against, namely revising the procedure after seeing the results of an evaluation, and is not included in this count (the number of evaluation runs). The execution date and time, the verbatim command and the SHA-256 of the output JSON are recorded in §4-7. The 2 runs at the freeze (①) and immediately before the evaluation (②) are carried out after the development period.
- No dev gold (a separate set that does not overlap with the main gold set) is used. No evaluation against the gold set is performed at all during the development period, and the ranking is frozen without calibration (no dev gold has even been created).

#### 7-6-1. Stage (ii): purpose of and reporting obligations for the 3 independent re-runs (exploratory)

Purpose: the LLM pipeline is non-deterministic (identical output is not guaranteed even with the same code, the same input and the same seed), and if the variability of 1 run is of the same order as the recall difference between our method and OT, the main result could be a product of chance. This bears directly on the interpretation of the claims of this study.

The following are fixed in advance.

- Re-run conditions: re-run independently 3 times with the same configuration (the primary-analysis configuration of §6-3-1), the same prompts, the same corpus snapshot and the same model version.
- Statistics to be reported: for the 3 runs + the 1st run of the primary analysis = 4 runs in total, all values, the minimum, the maximum and the standard deviation of recall@50 / recall@100, and the set agreement of the top 100 items (the mean Jaccard coefficient over all pairs).
- Prohibition on adopting the best run: "the best of the 3 runs" is never, under any circumstances, made the primary analysis. The primary analysis remains the 1st-run ranking fixed by the freeze procedure of §7-7.
- Timing: only after stage (i) has been completed (this order is fixed in advance so as to leave no room for re-selecting the primary analysis after seeing the re-run results).
- Reporting obligation: the variability is reported regardless of its magnitude. If the variability is of the same order as or greater than the recall difference between our method and OT, this fact is stated explicitly in the Abstract or the Discussion and described as a limitation, namely that "the comparison is based on a single run".
- If it cannot be carried out: if it could not be carried out because of computational resources, API constraints, model retirement or the like, "not carried out" is recorded in §10-3, and the fact that the variability has not been evaluated is stated as a limitation. We do not pretend that it was carried out.

### 7-7. Freeze of the primary-analysis ranking

- Freeze date: 2026-11-14 (Saturday). Fixed in advance as a calendar date.
- Means of identifying what is frozen: the version is not chosen. The latest version existing as of the freeze date is frozen, namely, in the ranking version log `out/ranking_versions.jsonl` (§4-2-1), the highest `version` whose `created_at` is on or before 2026-11-14T23:59:59+09:00 (the end of the freeze date, Japan time). This cutoff is not moved even if there is a technical delay as described below.
- Technical-delay rule: if the procedures carried out on the freeze date ("carried out on the same day" below) cannot be carried out on that day for technical reasons (infrastructure failure, data-retrieval failure), a delay of up to a maximum of 3 business days is permitted after the reason has been recorded. The delay applies only to these procedures; the version that is frozen (the cutoff above) and the determination under the layer-closure rule are not moved (so that no room is left to rebuild the ranking during the delay). No postponement or advancement is made on the grounds of how the results or interim outputs look. In this document, "the point at which the freeze procedure is completed" means the point at which the last of these procedures is completed (the freeze date itself if there is no delay).
- Carried out on the same day: contamination audit ① (the audit at the freeze using the verbatim command of §4-7; ① of the 3 audits ⓪ immediately before registration, ① at the freeze and ② immediately before the evaluation) / reconciliation check against the retrieval manifest / execution of the PubMed query for the co-occurrence baseline (1 time only; not re-run).
- Layer-closure rule: for a layer whose implementation has not been completed, the primary analysis is run with that layer's score set to 0 for all genes (no contribution). We do not "rebuild with only the completed layers" or "replace the layer configuration" (the granularity freeze of §6-3-1 (4)).

The triggering condition of the layer-closure rule is defined not by a "point in time" but by "the presence or absence of a deliverable" (this is the same format as the definition in §6-4-1, and the definition paragraph of that section is also to be referred to). In this section, "the implementation of layer l has not been completed" means that, at the time the integration script pipeline/combine_layers.py created the version that is frozen (the version determined by the cutoff above), the per-gene score output file of that layer registered verbatim in field (e) of §6-3-1 (1) did not exist. If the file existed, the layer contributes; if it did not exist, the layer's score is set to 0 for all genes. Because the integration script records in the version log, for each layer, the SHA-256 of the file it read (or "missing" if the file did not exist), the determination is fixed mechanically and uniquely by the record of the frozen version. The determination involves no discretion on the part of the PI.

Rationale: this section specifies that the contamination audit and the PubMed query for the co-occurrence baseline are also executed on the freeze date itself. Therefore, if one wrote only "as of the freeze date 2026-11-14", it would not be determined at which time within that day the determination is made, and room would remain to claim afterwards that "it had not yet been completed as of the freeze date" or that "it had been completed". Defining it by the presence or absence of a deliverable makes it mechanically and uniquely determined. Moreover, what this rule changes is the configuration of the evidence layers defined in §6-3-1, that is, the intervention itself. §6-3-1 prohibits adding, deleting, splitting or merging layers; if discretion remained in the triggering condition, one could, after seeing interim outputs, declare that "that layer has not yet been completed" and thereby effectively disable the layer, rendering this prohibition a dead letter.

### 10-2. Stopping rule (summary, restated)

- Gold evaluations during the development period: 0 times (the smoke test uses a synthetic gold and does not open `gold_set.csv`, so it is not counted; §7-6)
- After the freeze: (i) 1 time + (ii) 3 times + (iii) 5 times = upper limit of 9 times in total
- All report JSON files (including those from failed runs and the standard-output logs) are deposited in full, with their execution date and time.
- The ranking is not rebuilt after seeing the audit results. If contamination is found, "report it with the contamination left in place, and discuss its impact".
~~~~


## Variables

### Manipulated variables

新しく書いた短い文。

~~~~text
Not applicable (no variable is manipulated by the researchers). The comparison is between our method's ranking (§6-3) and the baselines (§6-4).
~~~~


### Measured variables

§6-1・§6-2・§6-4。英語 12,813 字。

~~~~text
## 6. Variables

### 6-1. Dependent variable (primary outcome measure)

recall@k = (number of held-out positives contained in the top k) / (total number of held-out positives)

- The 2 values k = 50 and 100 are fixed in advance. A favorable k is not chosen after the fact.
- Why recall rather than precision: items in the top k other than positives may be not "false positives" but new target candidates (the main output of this study). Because the true answers for all candidates are unknown, precision cannot be computed honestly.

### 6-2. Held-out positive set (gold set)

- Entity: eval/gold_set.csv — 20 targets / 13 clusters / 14 sources
- Contents (all 20; no additions or deletions after registration): the 20 targets G01–G20. In accordance with disclosure timing A, the target names are withheld at registration. The correspondence between codes and target names is stored in the sealed file preregistration/sealed_codes.tsv; only its SHA-256 is given at registration, and it is made public after the freeze.
- Columns: symbol, cluster, pain_evidence, psych_evidence, primary_pmid, source_id, note, recoverable_outside_denylist, recoverable_ref
- The 20 targets are not mutually independent: they derive from 13 clusters and 14 sources (e.g., the 3 targets G08, G19, G17 from S17, and the 3 targets G16, G15, G05 from S02). Because this correlation affects the assumptions of the tests, it is handled explicitly in the Analysis Plan.
- Asymmetry of evidence access: the recoverable_outside_denylist judgments are yes 17 / uncertain 1 / no 2 (no = G01, G10; uncertain = G05). "no" means "not found within the search scope" and is not a proof of absence. The record of the judgments is the appendix 補遺_recoverable判定記録.md (deposited item ⑫). The corresponding column of gold_set.csv has not been rewritten, and the re-judgment table preregistration/recoverable_judgments_20261022.tsv is used for evaluation (§7-5).
- Construction record: held-out正例セット_pain-psychiatry.md (deposited item ⑪; in the repository, preregistration/gold_set_construction_record_ja.md; SHA-256 in §10-1). Because it contains the names of the gold targets and the supporting literature, it is made public after the freeze in accordance with disclosure timing A.

Procedure for judging recoverable_outside_denylist: the procedure was fixed first, and the searches were run afterwards. In Europe PMC (indexed in PubMed, preprints excluded), (`<gene terms>`) AND (`<pain term group>`) AND (`<psychiatric term group>`) was searched (the pain and psychiatric term groups are the same as in the registered L1 search query); the 18 papers on the deny-list were excluded, and up to 50 records were read by title and abstract, in order of relevance, to make the judgment. The search query, search date, number of hits, number read, judgment, and supporting sentence for each target are recorded in the appendix 補遺_recoverable判定記録.md and in preregistration/recoverable_search_log.jsonl (SHA-256 in §10-1). The 3 points that could not be decided from the wording of the procedure alone during the judging (measurement of nociception that is not chronic-pain pathology is not counted / studies that negated involvement are not used as support / if the gene is merely named as an enzyme of a pathway, the judgment is uncertain) are described in the appendix. Because the appendix contains the names of the gold targets, only its SHA-256 is given at registration under disclosure timing A, and it is made public after the freeze.

The original judgments (2026-08-11) could not be reproduced because the search query, search date, and screening criteria had not been recorded; therefore the judgments were redone on 2026-10-22 with the procedure above. Relative to the original judgments (yes 16 / uncertain 2 / no 2), only G09 changed (uncertain → yes), and that difference is recorded in §10-3.

Source of the G20 row: in the G20 row, primary_pmid is empty, and source_id contains the identifier of the preprint version of S06. Because the deny-list contains both the preprint version and the published version of S06, the blocking works the same whichever identifier is used. It also does not affect the identity of the block definition (14 source groups).

### 6-4. Baselines (3; of which 1 is used for the judgment)

- Open Targets (principal)
  - Definition: the per-disease association scores of MDD (MONDO_0002009) × the chronic-pain EFO set are combined by geometric mean. Frozen at dataVersion 26.06 (6,406 rows in total / 260 non-zero).
  - Use in the judgment: used.
- Random / null
  - Definition: expected recall@k = k / N under the hypergeometric distribution.
  - Use in the judgment: used (sanity floor).
- Co-occurrence frequency (control for confounding by literature prominence)
  - Definition: the number of items in the intersection of the gene–PMID set of gene2pubmed and the PMID set returned by the following PubMed query. The 18 papers on the deny-list are excluded from the tally. Counting is Gene ID based, not by symbol string search. Ties are handled by the same total-order rule as in the primary analysis (ascending SHA-256 with a fixed salt, §7-2).

```
("chronic pain"[TIAB] OR "chronic pain"[MeSH]) AND ("depression"[TIAB] OR "depressive"[TIAB] OR "Depressive Disorder"[MeSH])
```

  - Use in the judgment: not used (descriptive; must be reported alongside in the Abstract).
  - Implementation status: the script eval/pubmed_cooccurrence_baseline.py had been written at the time of registration (SHA-256 in §10-1), and the input gene2pubmed was retrieved on 2026-10-22 (§9-4). The PubMed query is run only 1 time, on the freeze date (§7-7). If it has not been implemented and run at the time the freeze procedure is completed, the conservative branch of §6-4-1 is applied.

A unique decision rule for "outperformed the co-occurrence baseline" (fixed in advance): with G=20, the difference between a recall of 12/20 and 11/20 is purely within the range of chance. Writing "outperformed" on the basis of the point estimates alone would generate the most conspicuous claim outside the preregistration. Therefore, "outperformed the co-occurrence baseline" means the case in which, at both k = 50 and k = 100, all of the following are satisfied: (i) the point estimate of recall is our method > the co-occurrence baseline, and (ii) the one-sided exact McNemar p < 0.05.

- Any case not satisfying the above is described as "did not outperform" (ambiguous expressions such as "was equivalent" or "slightly outperformed" are not used).
- If the conditions are satisfied at only one k, it is written as "did not outperform (both conditions were satisfied only at k=◯)". A partial success is not rounded up to "outperformed".

Conditional claim rule depending on the result (binding in advance): if, under the definition above, the result against the co-occurrence baseline is "did not outperform", this study does not claim that "the pipeline outperforms existing approaches". The claim is limited to "outperforms a curated platform score (Open Targets)", and the statement that "recall@k may be explained by popularity in the literature" is made explicitly in both the Abstract and the Discussion.

- This constraint applies even when the success judgment of §8-1 (rejection of all 4 tests) is satisfied.
- That is, "success" and "outperforming existing approaches" are separate claims, and the latter requires passing the co-occurrence baseline.
- Conversely, even when it "outperformed", it is not claimed that the confounding of §4-3 has been completely eliminated (co-occurrence frequency is only one indicator of literature prominence).
- The co-occurrence baseline is not added to the IUT of §8-1 (the success criterion) (adding it would require recomputing the joint power, and under G=20 the success criterion would become effectively unattainable). Instead, the approach adopted is to narrow the scope of the claims mechanically by the conditional claim rule above.

The pain-side EFO set was determined mechanically by a decision rule (nothing is added after seeing the results): of HP_0012532 (Chronic pain) and all its descendants, all those satisfying associatedTargets.count ≥ 10 in OT 26.06 were adopted. The result of the application is 7 adopted / 3 excluded.

- Adopted (count): HP_0012532(342) / EFO_0022195(81) / EFO_0010100(61) / EFO_0022861(19) / EFO_0022864(17) / EFO_0022862(15) / EFO_0010099(14)
- Excluded (count): EFO_0022960(0) / EFO_0022863(0) / EFO_0022865(0)

Moving up from the 0-score tie block does not occur in the primary analysis (established in advance): because the number of non-zero items of the baseline, n_nonzero = 260, exceeds k (50, 100), the top k of the baseline consist entirely of non-zero targets. On the other hand, n_nonzero_ours of our method is unknown, and it is always computed and reported at the freeze.

#### 6-4-1. Conservative branch if the co-occurrence baseline has not been implemented and run at the time the freeze procedure is completed (fixed in advance)

Reason: the conditional claim rule of §6-4 depends entirely on the existence of this baseline. If the registration were made without specifying anything about the case in which the baseline does not exist at the freeze, the interpretation "because it could not be implemented and run, the conditional claim rule does not apply" would be possible, and whether the most conspicuous claim may be made could be decided after the fact, after seeing the results. Therefore, this section specifies in advance a conditional rule that is triggered mechanically by facts arising after registration. This branch is determined mechanically solely by the presence or absence of the artifacts at the time the freeze procedure is completed (freeze date 2026-11-14; if §7-7 allows a technical delay, the freeze completion date after that delay), and it cannot be chosen after seeing the results.

Definition of the triggering condition: "had been implemented and run" in this section means that, at the time the freeze procedure was completed (as defined in §7-7; if there was a technical delay, the time at which the last of the freeze-date procedures was completed after the delay), both of the following 2 conditions are satisfied.

- (a) eval/pubmed_cooccurrence_baseline.py exists.
- (b) Its outputs (the co-occurrence ranking CSV and out/cooccurrence_query_pmids.txt) have been generated.

If both of the 2 conditions are satisfied, there are 3 rankings; if either is lacking, the conservative branch below applies, and the PI has no discretion in the judgment. Reason for defining it by the presence or absence of the artifacts rather than writing "as of the freeze date": because §7-7 specifies that the PubMed query of the co-occurrence baseline is run only 1 time, on the day of the freeze date, writing only "as of the freeze date 2026-11-14" would leave undetermined at which time within that day the judgment is made, and would leave room to say afterwards that "it had not been run as of the freeze date". Defining it by the presence or absence of the artifacts determines it mechanically and uniquely.

If the co-occurrence baseline had been implemented and run at the time the freeze procedure was completed (if (a) and (b) above are both satisfied): the decision rule and the conditional claim rule of §6-4 are applied as they are. The deposits of §10-7 and §10-8 ⑦⑮ are also made as stated in the text (3 rankings).

If it had not been implemented and run at the time the freeze procedure was completed (if either (a) or (b) is lacking): the following is applied automatically (no PI discretion is left; whether this branch is triggered is determined solely by the presence or absence of the artifacts at the time the freeze procedure is completed, before the results are seen).

If the co-occurrence baseline could not be implemented and run by the freeze date, this study will in no case claim that it "outperforms existing approaches". The claim is limited to "outperforms Open Targets", and the statement that "recall@k may be explained by popularity in the literature" is made explicitly in both the Abstract and the Discussion (= exactly the same treatment as when it "did not outperform" under §6-4). The fact of non-implementation is recorded in §10-3 as a deviation.

- This constraint applies even when the success judgment of §8-1 (rejection of all 4 tests) is satisfied.
- The "unconditional deposit of the 3 universe-wide rankings" of §10-7, and §10-8 ⑦⑮, are read as 2 (our method, OT) if it was not implemented (a deposited item that does not exist is not promised).
- Even if it was not implemented, the co-occurrence item is not deleted from the list of baselines in §6-4 (to preserve what the preregistered controls were). It is retained with the note "was not implemented".
~~~~


### Indices

§6-3。英語 45,789 字。

~~~~text
### 6-3. Our method's ranking (= the output of the intervention)

- Output format: symbol (HGNC official symbol; no duplicates; matching is performed after normalizing to upper case), score (float; higher = higher rank), optional columns ensembl_id / evidence_layers / provenance_id
- Output path (fixed verbatim): out/pipeline_ranking.csv. The output is not written under any other name (if written under another name, a universe-wide CSV would remain among the files scanned by the contamination audit, and the reported value would no longer be uniquely determined).
- Output coverage: every gene in the universe is given a score. Genes with no evidence get score = 0. No rows are dropped.
- Contract check: a ranking that does not pass eval/validate_ranking.py is not submitted to evaluation. Duplicate IDs, NaN scores, and all-identical values cause an error stop (the 2 known defects and their fixes are described below).
- Quantities that are always reported: n_nonzero_ours (the number of genes with score > 0) / the number of slots in the top 100 with score = 0 / the number of hits originating from the 0-score tie block (separately for each method)
- Composition of the evidence layers: 3 layers (L1 literature shared-evidence layer / L2 pathway–interaction layer / L3 expression layer). The 5 items for each layer are in §6-3-1. After registration, layers are not added, deleted, split, or merged.
- Integration formula: weighted linear sum score = Σ_l w_l · s_l, w_l = 1/3 (equal weights across the 3 layers). Within each layer, rank-based percentile normalization (§6-3-1(2)). Min-max normalization is not used.
- Origin of the weights: it is explicitly declared that the gold set / Open Targets scores / cross-matching of gold × baseline were not used at all in determining the weights (§6-3-1(3)).

Disclosure of known defects in validate_ranking.py: the pre-fix eval/validate_ranking.py structurally always returned ERROR for a universe-wide ranking that follows the specification above (discovered on 2026-08-11).

- (a) The exception table contained a self-mapping entry: KNOWN_ALIASES contained an item mapping a current official protein-coding symbol to itself (the symbol is X03 in the sealed file), and because the check is an intersection with the keys, any ranking containing that symbol became ERROR as "previous/alias symbol unresolved". A universe-wide ranking always contains this symbol.
- (b) The case check contradicted the spelling of official symbols: lower = (s != s.str.upper()).sum() made symbols containing lower-case letters ERROR, but there are many HGNC official symbols of the C1orf112 type.

Fix (carried out 2026-10-02): R11(i) the self-mapping key was removed from the exception table. R11(ii) the case check was abolished and replaced with strict matching against the official symbols of the universe (exact match after normalizing to upper case) (--fix-case was abolished). In addition, a universe-wide smoke test (R14; eval/test_smoke_full_universe.py) was created and passed 10/10 (2026-10-09). This test uses a synthetic gold set and does not open gold_set.csv (not counted under §7-6). Because of these fixes, the SHA-256 of validate_ranking.py differs from that before the fix, and §10-1 gives the post-fix value.

#### 6-3-1. List of evidence layers and integration weights (definition of the "intervention" of the confirmatory hypothesis)

The sample set, detection filter, sex, and gene-mapping definitions of L3 were set before registration after counting the structure of the retrieved data (number of samples, number of nuclei, number of detected genes, etc.) (what was seen is given in §9-4 and §9-5 Declarations 3 and 4). For the primary-analysis pain side (GSE250152), only the column names, the number of samples, the sex attribute, and the number of genes passing the threshold were counted, on 2026-10-25.

(1) The 5 items for each layer (L = 3)

(b) records the species for each input. The layer-closure rule of §7-7 (a layer whose implementation is not complete is 0 for all genes) is judged mechanically solely by whether the output file in (e) existed at the time the integration script created the version that is frozen (§7-7) (the version log keeps a record of what was read for each layer).

L1
- (a) Layer name: literature shared-evidence layer
- (b) Input data: Europe PMC full-text XML. All eligible papers obtained with the search query and screening in "How the L1 corpus is built" below. Only literature that has passed the deny-list and been ingested via pipeline/retrieval_gate.py (§4-2-4). The snapshot retrieval date is fixed when the corpus is built after registration and is recorded in the freeze record. Species: human + rodent (literature; no weighting by species).
- (c) Per-gene score formula: s_L1(g) = max(0, P(g) − N(g)). P(g) = the number of verified primary claims showing that g "is involved in both the pain side and the psychiatric side". N(g) = the number of verified primary claims that explicitly negate the bilaterality of g. Raw mention counts are not used. Acceptance or rejection of claims follows the 5 extraction criteria below.
- (d) Expected number of non-zero genes and rationale: upper bound approximately 90–115. Rationale: 1,004 hits of the search query × eligibility rate in the pilot of 12.5–16% (10–13 of 80; a rough guide, because the subject matter differed) = approximately 125–160 eligible papers, × 0.70 genes per paper in the pilot (7 genes from 10 papers; 2026-10-21). Because the same gene appears in multiple papers, the actual number will be smaller than this.
- (e) Output path (verbatim): out/layer_L1_literature.csv

L2
- (a) Layer name: pathway–interaction layer
- (b) Input data: Reactome release 97 NCBI2Reactome_All_Levels.txt (2,866 pathways) + the "Interacts with" field of UniProt 2026_03 human reviewed entries (direct protein–protein interactions) + HGNC complete set (mapping from Entrez and UniProt IDs to official symbols). These 3 were retrieved at 2026-10-16T06:24:03Z (SHA-256 in "L2 inputs" below). + pain GWAS Johnston 2019 (UK Biobank; 387,649 individuals; BOLT-LMM; Glasgow Enlighten Research Data 822) + MDD GWAS Howard 2019 (PGC 33 cohorts + UK Biobank; 23andMe excluded; 500,199 individuals [cases 170,756 / controls 329,443]; Edinburgh DataShare 10.7488/ds/2458). The 2 GWAS were retrieved at 2026-10-16T08:26:18Z. The terms of use are CC BY 4.0 in each case. Species: human.
- (c) Per-gene score formula: for each of the two disorders separately, genes that are Bonferroni-significant at the gene level (p < 0.05 / 19,299 ≈ 2.6×10⁻⁶; gene-level p values from MAGMA v1.10) are taken as anchors. Pathway component = the number of Reactome pathways containing anchors of both pain and MDD (shared pathways) to which g belongs. Interaction component = the smaller of the number of pain anchors and the number of MDD anchors found among g itself and the proteins that directly interact with g in UniProt. The two components are each converted to 0–1 by rank and summed with a weight of one half each. The verbatim text is in "L2 formula" below.
- (d) Expected number of non-zero genes and rationale: upper bound 15,786 (listed in Reactome 11,327 ∪ with 1 or more interaction partners in UniProt 12,713; 81.8% of the universe). Because the genes that actually receive a score are limited to those that reach anchors of both disorders, the number will be smaller than this. Rationale: the genes significant by MAGMA in the original papers were pain 113 and MDD 269 (however, the MDD 269 come from the analysis of 807,553 individuals including 23andMe, and the number will be smaller in the 500,199-individual version used in this study). This is not measured before registration (§9-3).
- (e) Output path (verbatim): out/layer_L2_pathway.csv

L3
- (a) Layer name: expression layer (direction concordance)
- (b) Input data: pain side, primary analysis GSE250152 (Sandy-Hindmarch 2025 Pain, PMID 39588776; human peripheral nerve bulk RNA-seq) + HGNC complete set for gene-ID mapping; sensitivity analysis GSE154659 (Renthal 2020 Neuron, PMID 32810432; mouse DRG snRNA-seq) + orthologs HCOP human–mouse 15-column / psychiatric side, common to both, GSE144136 (Nagy 2020; human dlPFC snRNA-seq). File names, retrieval date-times, and SHA-256 values are all given in "L3 inputs" below. Species: human + human in the primary analysis; mouse + human in the sensitivity analysis. The CELLxGENE human DRG .h5ad (declared in §9-5 Declaration 1 as analyzed before registration, and judged in ⑥ of the same declaration to fall under §9-3) is not used.
- (c) Per-gene score formula: given verbatim in "L3 sample sets and formula" below. Summary: on each side, 1 LFC is obtained from a differential analysis (DESeq2; shrinkage estimation with apeglm; sex is a covariate on the primary-analysis pain side); if the signs agree, min(|LFC_pain|, |LFC_psych|); if they disagree or one side is missing, 0.
- (d) Expected number of non-zero genes and rationale: primary analysis, upper bound 13,827 (the number of genes for which an LFC can be computed on both sides; 71.6% of the universe; detected on the pain side 24,622 Ensembl IDs → mapped to official symbols 20,789 → within the universe 15,821 → also detected on the psychiatric side 13,827). Counted on 2026-10-25 with the analysis script's own "count-only" mode (--count-only; it stops at the entry point of the differential analysis and never calls DESeq2). Sensitivity analysis (mouse), upper bound 8,612 (44.6% of the universe; detected on the pain side 17,046 → humanized via HCOP 1-to-1 9,569 → also detected on the psychiatric side 8,821 → within the universe 8,612; counted on 2026-10-09 and recounted with the same mode on 2026-10-25, with the same result). Because receiving a score requires the signs of the LFCs on the two sides to agree, the actual number of non-zero genes will be smaller than this (a rough guide, assuming that the directions on the two sides are unrelated, is about half).
- (e) Output path (verbatim): out/layer_L3_expression.csv

Continuation of L1 (c): the 5 extraction criteria (verbatim)

1. Species covered: human + rodent. No weighting is applied (for a finding in either species, 1 item = 1 item). The species is recorded, and the breakdown by species is reported exploratorily.
2. Directionality requirement: involvement in both the pain side and the psychiatric side is required, but concordance of the direction of increase or decrease is not required. Where the direction is reported, it is recorded and reported exploratorily.
3. Evidence types accepted: interventional experiments (knockout, pharmacological blockade, overexpression, etc.) and observational associations are accepted. In silico predictions are excluded.
4. Types of claims excluded: ① only a secondary mention in a review (no primary data) ② retracted papers ③ literature whose full text cannot be accessed (cannot be verified from the abstract alone).
5. Collection of negative examples by the critic: a primary finding that explicitly negates the bilaterality of the gene in question (e.g., a primary report that a knockout showed no phenotypic change on one side only / that an effect was not replicated) counts as 1 item = −1. "Not being mentioned" is not treated as a negative example.

The 5 items above were determined solely on biological and implementation principles, and which of the 20 gold targets satisfy each criterion was not consulted.

Supplementary rules to the L1 extraction criteria (verbatim): 4 points that were not uniquely determined by the 5 items alone in the pilot were fixed in wording before registration.

6. Definition of a claim (supplement to criteria 2 and 3): a "claim" is a primary finding in which the authors made the gene (or gene product) itself the object of manipulation or measurement and, on the basis of the result, stated its involvement in the pathology of the side in question. A gene that was merely read out as a measured item, and whose involvement the authors do not discuss, is not counted as a claim.
7. Scope of negative examples (supplement to criterion 5): negative examples are limited to primary findings in which, in an experiment or analysis designed to test the involvement of the gene in the side in question, involvement was refuted (no effect; not replicated). A "no change" within a complementation experiment (such as a deficiency in a state where it is supplied from outside), the absence of a change in expression, and a null result in a study with a different purpose are not treated as negative examples.
8. Restatement of previously reported findings (supplement to criterion 4①): the presence or absence of primary data is judged finding by finding. Even within the same paper, findings from analyses or experiments newly performed in that paper are counted, and citations or summaries of previous reports (including summary tables) are not counted.
9. Scope of the two sides (supplement to criterion 2): pain side = chronic pain (including headache disorders such as migraine; in humans, a diagnosis or a rating scale; in rodents, tests of pain-like behavior). Psychiatric side = depression and anxiety disorders (in humans, a diagnosis or a rating scale; in rodents, tests of depression-like and anxiety-like behavior). Higher-level concepts that cannot be assigned to either side, such as stress exposure alone, sleep disorders alone, or "comorbidities in general", are not counted as that side.

Supplementary rules 6–9, like 1–5, were determined solely on biological and procedural principles, and how the targets on the gold list would be treated under each rule was not consulted. Reason: in a pilot of 10 papers on an unrelated disease pair (asthma × atopic dermatitis), concrete cases arose in which the application was uncertain. In particular, for supplementary rule 6, the pilot showed that counting genes that were merely measured would increase the number of genes receiving a score 3–5-fold and that standard genes measured in every paper would mechanically receive points; the rule was therefore made consistent with the policy (criteria 1–5) of limiting the literature layer to "verified claims" and not using raw mention counts.

L2 inputs (retrieved 2026-10-16; storage location: /mnt/ssd_models/claude-science/data/ on the analysis workstation). For each file, "version / size / SHA-256" is given.

- Reactome/NCBI2Reactome_All_Levels.txt: Reactome release 97 / 98,024,930 bytes / 53bbe42b357655e341630898547af8d23badab592e6050c34d4317fbffc04ce4
- UniProt/human_reviewed_interactions.tsv (organism_id:9606 AND reviewed:true; columns accession, gene_primary, cc_interaction): UniProt 2026_03 / 1,888,385 bytes / bc03a7111e0d72e1e686f8b1537501bf059e026368f4ecedf56677864119b506
- HGNC/hgnc_complete_set.txt: as of retrieval on 2026-10-16 / 16,982,276 bytes / 2828618d23d315be76ea415f7ef0e951858716ebab07e2d584190f52e5178c1e
- GWAS_Johnston2019/chronic_pain-bgen.stats.gz (multisite chronic pain; BOLT-LMM output; 9,926,106 SNPs; autosomes only; GRCh37): Glasgow 822/1 / 436,727,270 bytes / 23ddcba4f2d6d8943dd12cd3a9b564df478c885d7f006e020b49b5d1dfa4e7f2
- GWAS_Johnston2019/SUMSTATS_README.pdf (column descriptions; it describes 12 columns, but the actual file has 16 columns [INFO, CHISQ_LINREG, P_LINREG, CHISQ_BOLT_LMM_INF, etc.]): Glasgow 822/2 / 62,283 bytes / bbac9812ee3fb4895c15d643f93a992ca88527619901a4798ed6f845cb4f4010
- GWAS_Howard2019/PGC_UKB_depression_genome-wide.txt (genome-wide version not including 23andMe; 8,483,301 SNPs; the columns are rs number, alleles, frequency, logOR, SE, P, and there is no chromosome or position): Edinburgh DataShare / 364,301,885 bytes / 082a1602e405fa5e8b40917521f063444131db68e2f435e7aacfd80084852110 (matches the distributor's MD5 ed4597a4e7fa168fb96970e3286a0b31)
- GWAS_Howard2019/ReadMe.txt: Edinburgh DataShare / 2,458 bytes / e3ad710a2f79eb46d07890313513446f3e42537adbb6a333c14fc5479d0b66a2
- MAGMA/magma_v1.10_static.zip (Linux statically linked version; retrieved only, not run): MAGMA v1.10 / 3,278,944 bytes / d8b20778b773f47b4fb0f1020baefebc92b11ee65946e708a618d494d6819e39
- MAGMA/NCBI37_gene_loc.zip (NCBI37.3.gene.loc): Gene locations, build 37 / 355,626 bytes / 8c2bc9cba581819b2df5a63e741a360d92efef7d819f553a06e2d946ae60a90b
- MAGMA/g1000_eur.zip (g1000_eur.bed/.bim/.fam/.synonyms): 1000 Genomes European / 511,626,945 bytes / 83a48fd9dcaa0b9a874b18c63143a4ede93f05505b215b0bd8790130a0d7a954
- MAGMA/magma_manual_v1.10.pdf: manual version 1.10 / 526,190 bytes / 2528587cb151177ab693aacc274bb5c528974e3ceee77f4cb6b60e2e9b4d4ffe

On the 23andMe agreement: according to the distributor's ReadMe, what the data transfer agreement with 23andMe restricts from release is the file of the top 10,000 SNPs from the analysis including 23andMe (PGC_UKB_23andMe_depression_10000.txt), and PGC_UKB_depression_genome-wide.txt, which this study uses, does not include 23andMe, so no agreement is required. The top-10,000-SNP file has not been retrieved.

On the number of Reactome genes: the total number of Entrez IDs appearing in the human rows of Reactome is 11,788, but restricting to the universe (Approved × protein-coding 19,299) gives 11,327 (11,360 map to a symbol in HGNC, of which 11,331 are protein-coding, of which 11,327 are in the universe). The evaluable range of L2 is stated using the within-universe value.

How the L1 corpus is built (verbatim)

1. Database: Europe PMC (REST search API). The full text is retrieved from the Europe PMC full-text XML (fullTextXML) (because the pilot confirmed that italicized gene symbols drop out of the PMC body text).
2. Search query (verbatim; 1,583 characters; contains not a single gene name):

```
(TITLE:"chronic pain" OR ABSTRACT:"chronic pain" OR TITLE:"neuropathic pain" OR ABSTRACT:"neuropathic pain" OR TITLE:"inflammatory pain" OR ABSTRACT:"inflammatory pain" OR TITLE:"persistent pain" OR ABSTRACT:"persistent pain" OR TITLE:"chronic widespread pain" OR ABSTRACT:"chronic widespread pain" OR TITLE:fibromyalgia OR ABSTRACT:fibromyalgia OR TITLE:"chronic low back pain" OR ABSTRACT:"chronic low back pain" OR TITLE:allodynia OR ABSTRACT:allodynia OR TITLE:hyperalgesia OR ABSTRACT:hyperalgesia OR TITLE:"pain-like behavior" OR ABSTRACT:"pain-like behavior" OR TITLE:migraine OR ABSTRACT:migraine OR TITLE:headache OR ABSTRACT:headache) AND (TITLE:depression OR ABSTRACT:depression OR TITLE:depressive OR ABSTRACT:depressive OR TITLE:"major depressive disorder" OR ABSTRACT:"major depressive disorder" OR TITLE:"depressive-like" OR ABSTRACT:"depressive-like" OR TITLE:anxiety OR ABSTRACT:anxiety OR TITLE:"anxiety-like" OR ABSTRACT:"anxiety-like" OR TITLE:"anxiety disorder" OR ABSTRACT:"anxiety disorder" OR TITLE:anhedonia OR ABSTRACT:anhedonia) AND (TITLE:gene OR ABSTRACT:gene OR TITLE:genes OR ABSTRACT:genes OR TITLE:genetic OR ABSTRACT:genetic OR TITLE:protein OR ABSTRACT:protein OR TITLE:receptor OR ABSTRACT:receptor OR TITLE:expression OR ABSTRACT:expression OR TITLE:knockout OR ABSTRACT:knockout OR TITLE:knockdown OR ABSTRACT:knockdown OR TITLE:polymorphism OR ABSTRACT:polymorphism OR TITLE:variant OR ABSTRACT:variant OR TITLE:mRNA OR ABSTRACT:mRNA OR TITLE:signaling OR ABSTRACT:signaling) AND OPEN_ACCESS:y AND SRC:MED AND LANG:eng AND NOT PUB_TYPE:"review"
```

   - Papers that contain, in the title or abstract, 1 or more terms from each of the 3 term groups (chronic pain [including migraine and headache] / depression and anxiety / gene, protein, expression).
   - Open access, indexed in PubMed (peer-reviewed journals; preprints are not included), English, reviews excluded.
   - 1,004 records as of 2026-10-21T11:57:48Z (only the count was checked; §9-5 Declaration 3).
3. Screening: papers that satisfy all 3 of the following on the abstract are eligible, and those that cannot be decided on the abstract are judged on the full text — ① it is a primary study ② it addresses both the pain side and the psychiatric side of supplementary rule 9 ③ it manipulates or measures a gene or protein. The screening judgment and its reason are recorded paper by paper.
4. Reading scope: all eligible papers are read (no upper limit is set).
5. Reading order: for each PMID, `SHA-256(claude-science-directionB-L1order-20261021|<PMID>)` is computed, and papers are read in ascending order of this value (so that, even if not all papers can be read by the freeze date, the papers that were read are an unbiased selection from the whole; because no random-number-generating mechanism is relied on, the order is the same in every environment).
6. If not all papers can be read by the freeze date (2026-11-14): papers that could not be read are not counted (the points from those papers are 0), and their number is written in the freeze record.
7. Snapshot: the execution date-time of the production search and the SHA-256 of the resulting list of PMIDs are written in the freeze record, and nothing is added thereafter.
8. All retrieval goes through the retrieval gate pipeline/retrieval_gate.py (§4-2-4). The identifier of each claim is copied from the retrieval record, and the correspondence between claims and the corpus and retrieval record is checked mechanically (because, in the pilot, DOIs written from memory were wrong for 9 of 10 papers).
9. The search and the full-text retrieval are performed not by the agent but by the script pipeline/build_L1_corpus.py. The agent only reads and judges in the arranged order and has no means of searching or retrieval (the script is not placed in the folder for the agent). The production search is run only 1 time after registration (it requires the OSF registration ID as an argument), and the SHA-256 of the search results, the reading order, and the full-text index are also copied to, and sealed in, a location to which the agent cannot write (a sealed folder outside the home directory). When scoring, the sealed side is the reference, and if the copy on the side of the agent's output folder differs by even 1 byte, processing stops.
10. When a full text temporarily cannot be retrieved (HTTP 429 / 5xx or a network failure 3 times in a row; 404 and similar are recorded immediately as "full text cannot be retrieved"): first, the full text of an already-retrieved paper (the first in the reading order) is fetched again to check whether Europe PMC's full-text service itself is down (it is not saved). If that also fails, the failure is treated as a service outage, is not counted against the paper, retrieval stops, and it is rerun on another day (likewise if no paper has been retrieved yet). If the check paper is retrieved, the failure is recorded against that paper with the date (Japan time; the record is also copied to the sealed folder), and retrieval moves on to the next paper. If the same paper fails on **3 different days** (failures on the same day count as 1 day), it is fixed as "full text not accessible" (criterion 4③), with the failure dates kept. All such papers are reported.
   (Reason: on the day of the rehearsal, Europe PMC's full-text service was down as a whole [HTTP 500]. If outages made papers ineligible, an outage lasting a few days would cut the corpus, so only failures confirmed while the service is working are counted.)

Supplement on how L1 points are assigned (verbatim): while writing the production processing script, points that are not uniquely determined by the formula above alone were found, so they were fixed before registration as follows.

1. Unit of 1 item: the "1 item" of P(g) and N(g) is 1 paper. If, within 1 paper, there are supporting findings about g, accepted by the checker (critic), on both the pain side and the psychiatric side, +1 is added to P(g). If there is an accepted negative finding (on either the pain side or the psychiatric side; one side is sufficient), +1 is added to N(g) (1 even if 1 paper has multiple negative findings).
   (Reason: counting per finding would give higher scores to papers with more experiments, and the score would change depending on where findings are delimited. Findings on a single side from separate papers are not combined with each other [because this does not fit the definition "a claim showing involvement in both"].)
2. Gene names: findings in humans use the HGNC official symbol (within the universe). Findings in mice and rats are read as the human gene only when the symbol is the same as a human symbol in the universe (ignoring upper and lower case) and HCOP (human–mouse retrieved 2026-10-09; human–rat retrieved 2026-10-21; SHA-256 in "L3 inputs" and §10-1) lists that pair as corresponding genes. Other symbols (non-coding RNAs outside the universe; mouse and rat symbols not in the correspondence table) are not included in the points, and their number is reported.
   (Reason: if restricted to the same "1-to-1 correspondence" as in the expression layer, there are about 5,100 genes in mouse that, although clearly the same gene, as with A2M and AARS1, drop out merely because a weak alternative correspondence is listed in the correspondence table [1-to-1 is 11,538 against 16,375 pairs with the same symbol]. Confirmation in the correspondence table is added so as not to count a different gene whose spelling happens to be the same.)
3. Claims that fail matching are not discarded; processing stops: if the PMID of a claim is not in the reading-order table, the quoted sentence cannot be found in the full text, the screening judgment contradicts the 3 conditions, the gene is written with an HGNC previous symbol or alias, or the like, processing stops without assigning points, the transcription is corrected, and the run is repeated (if such claims were discarded, the machine would silently decide whether points disappear because of a transcription error).
4. Retracted papers (criterion 4②): judged by the Europe PMC publication type "Retracted Publication" or the correction information "Retraction in", and the claims of such a paper are not counted. Their number is reported.
5. Range of papers counted (mechanical application of items 5 and 6 of how the corpus is built): going from the start of the reading order, papers that were ineligible at screening are skipped, papers that are eligible and have been fully read are counted, and the process stops on reaching a paper that has not been screened or a paper that is eligible but has not been fully read. Papers after that point are not counted even if they have been fully read (so that there is no advantage in skipping hard-to-read papers and moving ahead). The position of the end of the range and the number of papers after it that had been fully read are reported.

Limitation (L1 corpus): because the corpus is limited to open access, studies published only in subscription journals are not included. Priority was given to retrieving the full text via the API so that the checker (critic) can verify against the full text (the same reason as criterion 4③ "literature whose full text cannot be accessed is excluded").

L2 formula (verbatim)

1. Anchors: in each of the pain GWAS (Johnston 2019) and the MDD GWAS (Howard 2019, version excluding 23andMe), the genes within the universe whose gene-level p value is below 0.05 / 19,299 (≈ 2.6×10⁻⁶). The pain side is denoted A_pain and the MDD side A_mdd. Gene-level p values are obtained with the gene-level test of MAGMA v1.10 (the same software as in the 2 original papers):
   - Input: per-SNP p values (--pval). For pain, SNP ID column SNP, p-value column P_BOLT_LMM, N = 387,649. For MDD, SNP ID column MarkerName, p-value column P, N = 500,199. P_BOLT_LMM is used because BOLT-LMM computes this statistic (non-infinitesimal model) only when it judges that it "increases power" (BOLT-LMM manual). P_LINREG is not used because it does not correct for relatedness or population structure.
   - Linkage-disequilibrium reference (--bfile): the 1000 Genomes European reference data g1000_eur distributed with MAGMA (GRCh37).
   - SNP positions: for both GWAS, the positions in the reference data g1000_eur.bim (GRCh37) are used (because the MDD file has no positions, both sides are aligned to the same method). SNPs not in the reference data are not used.
   - Gene positions: NCBI37.3.gene.loc distributed with MAGMA. Only SNPs within the transcribed region of a gene are assigned, and no flanking window is added (the MAGMA default; manual v1.10 recommends keeping the window small).
   - Test model: snp-wise=mean (the MAGMA default when SNP p values are the input; manual v1.10).
   - MAGMA gene IDs (Entrez) are mapped to official symbols via entrez_id in the HGNC complete set and limited to those within the universe. No SNP or gene exclusion conditions are added beyond the default processing of MAGMA.
   - MAGMA is not run before registration (because running it would determine the anchors and the scores of the pathway layer, which might constitute "generation of a partial ranking" under §9-3).
2. Pathway component p(g): among the Reactome human pathways (Homo sapiens rows of NCBI2Reactome_All_Levels.txt; Entrez IDs are mapped to official symbols via HGNC and limited to those within the universe), those containing 1 or more members of both A_pain and A_mdd are the shared pathways. p(g) = the number of shared pathways to which g belongs (including the case in which g itself is an anchor).
3. Interaction component i(g): only direct interactions from the "Interacts with" field of UniProt 2026_03 human reviewed entries are used. Accessions are mapped to official symbols via HGNC (the isoform suffix -n is removed; a cleavage product PRO_… [ACC] is treated as the parent accession inside the brackets (because, besides 22,920 isoforms, cleavage products such as the peptide chains of APP appear in the interaction field; like isoforms, they are products of the parent gene); accessions linked to 2 or more symbols in HGNC are not mapped); interactions with partners outside the universe and self-interactions are removed, and the result is made into undirected pairs without duplicates. The closed neighborhood of g, N[g] = g itself and the direct partners of g. i(g) = min( |N[g] ∩ A_pain| , |N[g] ∩ A_mdd| ). If g reaches anchors of only one side, 0.
   - Partners of partners (2nd step) are not used: because following up to the 2nd step reaches a median of 326 genes per gene (counted on 2026-10-16 with 500 random genes), almost all genes would reach anchors of both sides and could not be distinguished.
   - g itself is included (closed neighborhood): to align with the pathway component, in which shared pathways are counted even when g itself is an anchor (e.g., if g, which is a pain anchor, directly interacts with an MDD anchor, i(g) = 1).
   - The smaller of the two sides is taken: so that genes connected to only one side become 0. The same idea as min(|LFC_pain|, |LFC_psych|) in L3.
4. Combination: s_L2_raw(g) = ½ · r_p(g) + ½ · r_i(g). r_p and r_i are the components each converted to 0–1 by the same rank-based percentile as in §6-3-1(2) (0 stays 0). Half each is used because there is no basis for weighting either one more heavily (the same idea as the equal layer weights). The normalization of §6-3-1(2) is then applied as the layer score.
5. Reporting obligation (diagnostic): for the top 100 genes of L2, the number of UniProt interaction partners is reported (so that readers can judge the limitation below).

The computation scripts for L2 and L3 (pipeline/layer_L2_pathway.py, pipeline/layer_L3_expression.R, and the shared component pipeline/layer_common.py) were written on 2026-10-21; on 2026-10-25 the expression layer's pain side was given 2 modes (primary = human bulk; sensitivity = mouse single-nucleus), and the test pipeline/test_layers_synthetic.py passed 42/42 on synthetic data (SHA-256 in §10-1). The test confirmed agreement with hand-calculated expected values, that only the genes planted via MAGMA become anchors, that the wrong p-value column is not read, each rule for exclusion, direction, orthologs, and the detection filter, byte-identical output across 2 runs, and that not a single real-data file name appears in the arguments; for the primary-analysis mode it also confirmed that a gene that changes only with sex is not mistaken for a disease difference thanks to the sex covariate (in synthetic data with imbalanced group and sex, a naive log2 ratio ignoring sex of 1.35 versus a script value of −0.067), that ambiguous Ensembl IDs are not mapped, that unexpected column names and a missing sex attribute stop the run, and that the count-only mode returns the same counts as the full run without calling DESeq2.

L3 inputs (storage location: /mnt/ssd_models/claude-science/data/ on the analysis workstation). For each file, "size / SHA-256 / retrieval date-time (UTC)" is given.

Primary-analysis pain side (retrieved 2026-10-25 from GEO to the local machine, copied to the workstation the same day, and the SHA-256 values confirmed to match):

- GSE250152/GSE250152_ens_genes_toc_all.csv.gz: 1,637,200 bytes / 4797e335913495d86e2585fc46ab7341addf9ddd1d2288bc84dd7df6290fcea5 / 2026-10-25T04:30:32Z
- GSE250152/GSE250152_series_matrix.txt.gz (for reading the sample groups [column names] and the sex attribute): 4,061 bytes / a759b9053613128b6ec1a568df989ab3cc5c6a0352cca0b57f7c51efc54c3860 / 2026-10-25T04:30:33Z
- The HGNC complete set for gene-ID mapping is the same file as for L2 ("L2 inputs" above)

Sensitivity-analysis pain side, orthologs, and the psychiatric side common to both (retrieved 2026-10-09):

- GSE154659/GSE154659_C57_Raw_counts.RDS.gz: 396,166,355 bytes / 8273dfba7b9a0ab1010ee66f000ea9a38afa3dcb58c2fca6395c891118f0d837 / 2026-10-09T08:38:37Z
- Same file, the content with the outer gzip removed …RDS (the GEO distribution is double-gzipped): 399,206,112 bytes / fb3fbd81c583efa8147aaa388ba5843439ad2c85d530a37d7dc8e7744e3dbba6 / same (2026-10-09T08:38:37Z)
- HCOP/human_mouse_hcop_fifteen_column.txt.gz: 3,454,647 bytes / 0cfb78e4eb273751e0557e8230445a60e844bfaf958e32740d4a266fb41cdb35 / 2026-10-09T08:59:28Z
- GSE144136/GSE144136_GeneBarcodeMatrix_Annotated.mtx.gz: 433,491,143 bytes / 1ef75029aa844385a0d53b5485179da86917d7ff0df7bebbf114453ec9b08b7c / 2026-10-09T09:00:39Z
- GSE144136/GSE144136_GeneNames.csv.gz: 189,740 bytes / afa091c9c350ee9246b06493320bfd1cd21353414d5a9845a933c65ad4abaf93 / same (2026-10-09T09:00:39Z)
- GSE144136/GSE144136_CellNames.csv.gz: 687,372 bytes / 5cda02a21cee1bc89e1290c99010b1f1305bc9eb5ec3e7d595a8f5786f735cc9 / same (2026-10-09T09:00:39Z)
- GSE144136/_series_matrix.txt.gz (for checking the group and sex of the subjects): size not recorded / 5a77eb88e3fd48997a2408d561a80d1d252af97260455443b5af66d994ff6f0d / same (2026-10-09T09:00:39Z)

HCOP was obtained from https://storage.googleapis.com/public-download-files/hcop/ (the former ftp.ebi.ac.uk/pub/databases/genenames/ returned 404 for everything under it as of 2026-10-09).

L3 sample sets and formula (verbatim)

The pain-side input has 2 modes, the primary analysis (human peripheral nerve, GSE250152) and the sensitivity analysis (mouse dorsal root ganglion, GSE154659), selected by --pain-source of the same script (human_bulk / mouse_snrna). The psychiatric side, the detection filter, the differential method, and the layer score are common to both.

1. Pain-side sample set
   - Primary analysis: groups are determined by the prefix of the count-table column names (MN = 22 Morton's neuroma samples form the disease group; CON = 11 control-nerve samples form the control group). If there is a column with any other prefix, the run stops.
   - Sensitivity analysis: a total of 48 samples, SpNT 20, ScNT 12, and Crush 16, form the injury group, and 5 Naive samples form the control group. Injury types and time points are all pooled into 1 group, and only 1 LFC is computed per gene. CFA (48 hours, 1 sample) and Paclitaxel (168 hours, 2 samples) are excluded and reported separately as exploratory.
2. Sex
   - Primary analysis: both sexes are used, with sex as a covariate. Sex is read from the sample attribute "Sex:" in the series matrix (if the attribute line is missing, or a value other than F / M appears, the run stops). Disease group 18 female, 4 male; control group 4 female, 7 male.
   - Sensitivity analysis: male only. 130,012 male nuclei are used (the 6,430 female nuclei were mixed into 4 samples [2 samples of Crush 168h and 2 samples of Naive], and removing them does not change the sample count of 53).
   - Psychiatric side: all 34 cases are male.
3. Pseudobulk: for single-nucleus data (the sensitivity-analysis pain side and the psychiatric side), the counts of all nuclei are summed per sample (not split by cell type). The primary-analysis pain side is bulk and is used as is.
4. Replicate unit on the psychiatric side: the GEO subjects are MDD 17 and controls 17 (MDD cases, all of whom died by suicide, and controls), but the distributed matrix has no subject IDs and has only batches B1–B6, and the GSM side has no batch information, so subject-level pseudobulks cannot be made. Therefore, 12 pseudobulk samples of batch B1–B6 × condition (Control / Suicide) are used, and because batch is crossed with condition, batch is treated as a pairing factor.
5. Detection filter: on each side, only genes with "2 or more samples with 10 or more counts" are used (primary-analysis pain side 24,622 Ensembl IDs; sensitivity-analysis pain side 17,046; psychiatric side 23,714).
6. Gene mapping
   - Primary analysis: the pain-side Ensembl gene IDs are mapped to official symbols through the ensembl_gene_id column of the HGNC complete set. An ID linked to 2 or more symbols is not mapped (the same rule as L2; 3 IDs). If 2 or more IDs map to the same symbol, the run stops (confirmed before registration, with the count-only mode, not to occur in the real data).
   - Sensitivity analysis: only 1-to-1 correspondences in HCOP that are unique in both directions (a human symbol corresponds to 1 mouse symbol, and that mouse symbol also corresponds to 1 human symbol). No threshold is set on support (the number of supporting databases) (12,953 1-to-1 pairs; it was confirmed by counting that with thresholds ≥2 / ≥4, (d) is 8,609 / 8,604, changing by only 3–8 genes). Ortholog mapping is done only in the sensitivity analysis, where the two sides differ in species.
7. Differential analysis: on each side, the pseudobulk differential analysis is computed with DESeq2 1.52.0 (Bioconductor 3.23), and the log fold-change is shrinkage-estimated with apeglm 1.34.0 (lfcShrink(..., type = "apeglm")).
   - Design formula: on the primary-analysis pain side, ~ sex + group (coefficient = Morton's neuroma vs control nerve; the group difference with the effect of sex removed). On the sensitivity-analysis pain side, ~ group (coefficient = injury vs Naive). On the psychiatric side, ~ batch + condition (with batch as a pairing factor; coefficient = Suicide vs Control).
   - Reason for shrinkage estimation: because L3 scores genes by the magnitude of change, without shrinkage estimation large chance changes in low-count genes would occupy the top. The DESeq2 vignette (Bioconductor 3.23 version) states explicitly that "Shrinkage of effect size (LFC estimates) is useful for visualization and ranking of genes" and uses the apeglm method for effect size shrinkage, "which improves on the previous estimator".
   - Normalization (size factors), dispersion estimation, and the like are left at the DESeq2 defaults. p values are not used in the L3 score.
   - This is not run on real data before registration (§9-3; the script is checked for operation on synthetic data).
8. Layer score: using the shrinkage-estimated LFCs, s_L3(g) = min(|LFC_pain(g)|, |LFC_psych(g)|) (when the signs of the LFCs on the two sides agree). Genes whose signs disagree, or for which one side is missing because of the detection filter or the gene mapping, are 0.
9. Output of the sensitivity analysis: the sensitivity analysis replaces only L3 with the mouse version and re-integrates with the same L1 and L2 files as the primary analysis (output directory out/sensitivity_L3mouse/; recorded separately from the version log of the primary out/). It is not used for the decision (§7-5).

Structural limitation: a score of 0 includes not only "no evidence" but also "could not be evaluated". L2 can evaluate only genes that are listed in Reactome or have interactions recorded in UniProt (81.8% of the universe; 58.7% for Reactome alone), and L3 can evaluate only genes detected on both sides (71.6% in the primary analysis). In the sensitivity analysis, L3 also requires an HCOP 1-to-1 correspondence and falls to 44.6% (of all 66,790 HCOP human–mouse pairs, 12,953 are 1-to-1), and genes belonging to gene families are structurally 0. In the interaction component of L2, genes with more interaction partners reach anchors of both sides more easily (226 genes with 100 or more partners, maximum 792; counted on 2026-10-16). This bias is not corrected (because the method of correction would become a new degree of freedom). Instead, the number of partners of the top 100 genes is reported. The contrast on the psychiatric side is "MDD cases who died by suicide vs controls", and MDD cannot be separated from death by suicide. The psychiatric-side findings are limited to males (the primary-analysis pain side includes both sexes, mostly female). The primary-analysis pain side is a focal lesion of a peripheral nerve (Morton's neuroma) and does not include expression from dorsal root ganglion neuronal cell bodies.

(2) Weights and within-layer normalization

- L = 3, w_L1 = w_L2 = w_L3 = 1/3.
- Within-layer normalization: within each layer, only genes whose raw score is greater than 0 are given a within-layer rank, and s_l(g) = rank_asc(raw_l(g)) / n_l (n_l = the number of genes with raw > 0 in that layer; ties get the average rank; the top = 1, and the lowest non-zero gene = 1/n_l, which is distinguished from 0). Genes with raw = 0 remain 0.
- Computation with fractions: the normalized values, the combined value of L2, and the integrated value of the 3 layers are computed exactly as fractions (rational numbers) and converted to double-precision decimals only 1 time, at the end. A normalized value is always a fraction of the form "integer ÷ (2·n_l)", so it can be represented without error. Reason: if computed in decimals, mathematically identical scores (e.g., 1/6 + 1/4 and 5/12; 1/3·1 + 1/3·1/3 and 1/3·2/3 + 1/3·2/3) become different values through floating-point error, and the preregistered way of resolving ties (SHA-256 order with a fixed salt) would not operate, with the ranks instead determined by the error. The difference between truly different scores is at least 1/(6·19,299³) ≈ 2.3×10⁻¹⁴, which is larger than the resolution of double precision (about 1.1×10⁻¹⁶ near 1), so the distinction is not lost on conversion to decimals. Values are written to the output file in the shortest representation that round-trips to the same value.
- Min-max normalization is not used (because, with a heavy-tailed distribution, everything other than the top 1 item is squashed to near 0; hypothetical numbers for illustration: against a top value of 200,000, a gene at 10 becomes 0.00005 under min-max).
- Weight sensitivity analysis (not used for the judgment; must be reported alongside): ① drop 1 layer and give the remaining 2 layers 1/2 each (3 variants) ② give 1 layer 0.5 and the remaining 2 layers 0.25 each (3 variants).

(3) Declaration of the origin of the weights: equal weights were adopted as the default (no data-based adjustment whatsoever has been made). The following are also declared.

1. The gold set has not been used at all in determining the weights.
2. Open Targets scores have not been used at all in determining the weights.
3. Cross-matching of gold × baseline has not been used at all in determining the weights.
4. What was observed in the preliminary demo of 2026-07-06 to 07-07 (the distribution of neuroinflammation_score across cell populations, the 14 Leiden clusters, the marker-derived cell_type distribution; §9-5 Declaration 1) has not been used in determining the definition of the expression layer, the granularity of the layers, the per-gene formula, or w_l. L3 uses datasets different from those of the preliminary demo (GSE154659, GSE144136) and is a pseudobulk not split by cell type, and the group design was decided from "the registered formula requires 1 LFC per gene", "there are sample cells with 1 replicate", and "the psychiatric side is a single comparison".

Reason for making 4 a separate declaration item: the PI already knows "in which cell population of the pain-side DRG a signature containing 4 gold targets is high". If the formula, granularity, and weights of the expression layer were chosen with this knowledge, the intervention could be tuned in a direction that pushes up recall@k without ever opening gold_set.csv. The declarations in 1–3 above do not block this route.

(4) Freeze of layer granularity: after registration, in addition to not adding or deleting layers, layers are also not split or merged. This is because doing so would change the effective allocation of weight under equal weighting. All configurations with altered granularity are exploratory (§3-3).

What is not included in the intervention (the "triangulation of top targets" in the grant application): scVI concordance (expression), Evo 2 variant effects (genetics), and Boltz-2 / OpenFold3 druggability (structure) are applied after the fact, only to the top targets, as ② the triangulation score for top targets, and are reported as exploratory outputs outside the scope of recall@k. ChEMBL and Mendelian randomization are further checks rather than layers, and citation verification is a gate within L1 rather than a layer.
~~~~


## Analysis Plan

### Statistical models

§7-1・§7-2・§7-3・§7-4。英語 4,761 字。

~~~~text
## 7. Analysis Plan

### 7-1. Unique definition of the primary analysis

The primary-analysis conditions are as follows. Success or failure is not decided under any conditions other than these.

- Ranking: only 1 primary-analysis configuration whose layer list and weights were fixed in §6-3-1
- Ties: total order
- Gold: the 20-target basis, including G09
- k: both 50 and 100
- Test: one-sided exact, α = 0.05

### 7-2. Handling of ties — the primary analysis uses a total order

- Primary analysis: groups of tied scores are ordered deterministically in ascending order of SHA-256 with a fixed salt, yielding a total order. salt = `claude-science-directionB-tiebreak-20260901`. The same rule is applied to both groups (our method and the baseline). No ties remain, and the ranks are uniquely determined.
- Sensitivity analysis (not used for the decision; always reported alongside): the lower and upper bounds when no total order is imposed (pessimistic for both groups = lower bound / optimistic for both groups = upper bound).
- The total order and optimistic/pessimistic are mutually exclusive (they cannot be applied at the same time). The primary analysis is always on the total-order side.

Rationale: we have confirmed on synthetic data that differences in tie handling alone make the baseline's recall@50 vary from 0.000 to 0.300.

### 7-3. Statistical methods

- Versus random: exact test based on the hypergeometric distribution, `P(X ≥ 観測値)` (観測値 = the observed value). One-sided. Used for the decision (sanity floor).
- Versus Open Targets: exact McNemar test (binomial, `alternative="greater"`). One-sided. Used for the decision (the substantive test).
- Versus Open Targets (side by side): source-/cluster-block sign-flip permutation test. One-sided. Not used for the decision (mandatory output).
- Versus the co-occurrence baseline: exact McNemar test (binomial). One-sided. Not used for the decision (mandatory output).
- Effect size: cluster-level bootstrap 95% CI of the recall difference (seed 20260901). No sidedness. Not used for the decision (descriptive only).

Pre-declaration regarding the violation of the McNemar test's assumption: the independence of discordant pairs assumed by McNemar does not hold for this gold set. The 20 targets derive from 13 clusters and 14 sources, and the hit patterns of targets from the same source are strongly correlated. Therefore, the effective sample size of discordant pairs is smaller than b+c, and the p-value of the binomial test can shift in the anti-conservative direction (toward being more likely to come out significant). As countermeasures, the following are fixed in advance.

1. This assumption violation is stated explicitly in the Methods.
2. The permutation test of §7-4 is made a mandatory output reported side by side with the primary analysis.
3. If the conclusions of the primary analysis and the permutation test disagree, this is stated explicitly in the Abstract.

The test of the primary analysis is not replaced by the permutation test (so as not to change the decision rule post hoc).

### 7-4. Source-block sign-flip permutation test (a side-by-side test that accounts for correlation)

The following are fixed in advance.

- Null hypothesis: identical to H0(2).
- Test statistic: `T =（自手法の的中数）−（baseline の的中数）`, i.e., T = (number of hits by our method) − (number of hits by the baseline) (over the 20 gold targets, for each k).
- Blocks: source (`source_id`, 14 groups) is the main definition; a cluster (13 groups) version is also computed, and both are reported.
- Permutation: sign flipping at the block level (the targets within a block are swapped together, preserving the within-block correlation).
- Enumeration method: complete enumeration. No random numbers are used. Because blocks with zero contribution do not change `T`, enumerating only the effective blocks `B_eff` is mathematically equivalent. Upper limit `B_eff ≤ 20` (if exceeded, stop with an error and record a deviation).
- Random seed: not required (because of complete enumeration; the problem of non-reproducible p-values is structurally eliminated).
- p-value: one-sided, exact. `p = #{T* ≥ T_obs} / 2^{B_eff}`. No add-one correction is needed.
- Mandatory output: `B_eff` is output for each k and for each block definition.

With `B_eff ≤ 4`, the permutation test cannot reach p < 0.05 under any configuration. If the outcome is "McNemar significant, permutation test non-significant", `B_eff` is reported first, and if `B_eff ≤ 4`, it is stated explicitly that "under this design, significance could not have been reached in principle (insufficient power)". Insufficient power is not to be written up in a way that conflates it with non-significance resulting from accounting for correlation.
~~~~


### Transformations

§6-6。英語 882 字。

~~~~text
### 6-6. Identifier normalization

- The reference is the HGNC complete set (the same retrieved file as in §6-5). Symbols are unified to official symbols, and matching is performed after normalizing to upper case (official symbols that contain lower-case letters, such as C1orf112, are not treated as errors on the grounds that they are not upper case).
- Order of rule application: official symbol takes priority → ambiguous aliases are not renamed → renaming by the general table → renaming collisions are reverted.
- General table: the alias table eval/hgnc_alias_map.tsv (41,434 entries), created uniformly for all genes from HGNC, and its generation script eval/build_hgnc_alias_map.py are used (SHA-256 in §10-1). No alias table that targets only specific genes is used.
- Identifier-normalization statistics (n_official_kept, n_alias_collision) are output to the report JSON.
~~~~


### Inference criteria

§8-1・§8-2・§8-3・§8-4。英語 3,165 字。

~~~~text
## 8. Inference criteria (definition of success)

### 8-1. Decision rule

Success is defined as the rejection of all 4 null hypotheses, each by its own test (an intersection–union test, IUT).

- α = 0.05, all one-sided.
- The 4 = vs. random (hypergeometric, one-sided exact) × {k=50, 100} + vs. Open Targets (McNemar, one-sided exact) × {k=50, 100}.
- Because this is an IUT and requires every null hypothesis to be rejected by its own test, no multiple-comparison correction is needed (the family-wise error rate does not exceed the α of each test; a correction would rather be overly conservative).
- Because significance in the one-sided test implies `b > c` (the point estimate of the recall difference is automatically positive), "superiority of the point estimate" is not added on as a separate condition.

### 8-2. Not counting this as "4 tests performed"

We do not inflate the apparent rigor. The substantive hypothesis tests are the 2 McNemar tests (k = 50, 100). The 2 tests against random are a sanity floor and are no more than a lower-bound check against the expected recall@k ≈ 0.0026–0.0052. If they cannot be rejected, this is treated not as "the hypothesis was not supported" but as an event that should raise suspicion of an implementation bug.

The condition for the success decision remains unchanged as the rejection of all 4 null hypotheses (so that a result that does not pass the sanity floor is not called a "success"), but the main text and the Methods will state explicitly that "there are 2 substantive tests."

### 8-3. What is not used for the decision (stated explicitly)

- Tests against the co-occurrence baseline (descriptive; however, reporting them alongside in the Abstract is mandatory)
  - "Not used for the decision" does not mean "does not affect the claims." The unique decision rule of §6-4 (at both k=50 and k=100, superiority of the point estimate and McNemar one-sided exact p<0.05) and the conditional claim rule (if the co-occurrence baseline is not outperformed, the claim "outperforms existing approaches" is not made and the claim is limited to "outperforms Open Targets," and a statement to the effect that "recall@k may be explained by prominence in the literature" is made explicitly in both the Abstract and the Discussion) apply.
  - This conditional claim rule applies even when the success decision of §8-1 is satisfied. "Success" and "outperforms existing approaches" are separate claims.
- The source-block permutation test (a mandatory output, but not used for the decision)
- All sensitivity analyses (tie upper/lower bounds, 13 clusters, exclusion of G09, 14 sources)
- All secondary analyses (the 17 targets with recoverable=yes / the 18 targets excluding the 2 targets with no; re-determination of 2026-10-22)
- Bootstrap 95%CI (for descriptive purposes only)

### 8-4. Advance declaration of the undetectable region

b + c ≤ 4 (the region in which the hits of the two methods differ on the gold set by only 4 targets or fewer) cannot in principle be detected with this design. If the result is non-significant, this possibility will always be stated alongside it. (Details in deposit ①, §10-8)

---
~~~~


### Data inclusion and exclusion

§6-5・§6-7。英語 3,109 字。

~~~~text
### 6-5. Universe

- Source: HGNC complete set (hgnc_complete_set.txt; retrieved 2026-10-02T01:54:16Z; 45,140 rows; SHA-256 91d0ad20c34f26fb12c8cce3f80a65a6fc694f3a508040b19f6bfa29ae0d889e). Filter rule: locus_group = "protein-coding gene" (Approved × protein-coding).
- N = 19,299. Created and frozen as eval/universe_protein_coding.txt (created 2026-10-02; SHA-256 in §10-1; the provenance of the retrieval from HGNC is recorded in eval/universe_alias_provenance.json). The HGNC query of 2026-08-11 also gave 19,299 protein-coding genes.
- Expected recall@50 ≒ 0.00258; expected recall@100 ≒ 0.00515.
- A common universe is used for all methods. Genes that have not been given a score are treated as −inf (lowest rank) and are not excluded (so as not to create a situation in which N can be chosen afterwards; N directly moves the expected value of the random baseline).

### 6-7. Exclusion criteria (corresponding to the OSF exclusion criteria field)

Conditions for after-the-fact exclusion of gold targets (fixed in advance): a target meeting any of the following is recorded in §10-3 (deviations) at the point the fact becomes known, and a sensitivity analysis excluding that target is reported alongside. The primary analysis is carried out with the gold set as registered, and the primary analysis is not replaced after the fact.

1. The supporting paper was retracted (retraction).
2. For the preprint-dependent target (G20), it became known that the finding was retracted or substantially changed in the peer-reviewed version. (It was confirmed with the original-source API on 2026-08-11 that the preprint in question, S06, has been published in a peer-reviewed journal, and no retraction or substantial change of the finding was found. This condition is retained in case the published version is retracted in the future.)
3. Verification against the original source revealed an attribution error (e.g., the finding is not about the gene in question).

Gold targets are not excluded for reasons other than the 3 conditions above. In particular, no exclusion is made after seeing the results. "No additions or deletions after registration" in §6-2 means that the gold set of the primary analysis is not replaced, and it does not preclude the sensitivity analysis above (reported alongside, separately from the primary analysis).

Eligibility conditions for ranking candidates and error-stop conditions:

- Only genes contained in the universe (§6-5, HGNC protein-coding gene) are ranking candidates. Candidates outside the universe (non-coding RNAs, complexes, pathway names, etc.) are excluded from evaluation (though they may be reported in exploratory analyses; §7-8).
- Duplicate IDs, NaN scores, and all-identical values cause eval/validate_ranking.py to stop with an error, and evaluation does not proceed.
- If a gold target is absent from the universe, there is also an error stop. The means of correction is limited to "re-retrieval of the HGNC snapshot under the same rule as §6-5", and manual addition or exclusion of genes is never done (§7-9).

(Details of each item are in Attachment ①)
~~~~


### Missing data

§7-9。英語 1,377 字。

~~~~text
### 7-9. Handling of missing data and failures (fixed in advance)

- If the Open Targets API cannot be connected to (is unreachable): the primary analysis is unaffected because it uses the frozen CSV. If re-retrieval becomes necessary, retry at 24-hour intervals for a maximum of 3 days; if the release is not 26.06, record the actual release number as a deviation and proceed.
- If a disease ID cannot be resolved: exclude that ID, build with the remainder, and record this. No alternative IDs are added and the rules are not changed.
- If the count of a pain-side ID later falls below the threshold: the rule is a determination made on the fixed release 26.06, and the set is not changed because of later fluctuations.
- If there are fewer than k candidates with `score > 0`: k is not changed. Report `n_nonzero_ours`, and if `n_nonzero_ours < 100`, state explicitly in the Results (i) that recall@100 has a structural upper bound, (ii) the number of slots within the top 100 ranks that come from the score-0 group, and (iii) the number of hits that come from the score-0 group.
- If a gold target is absent from the universe: stop with an error. The remedy is limited solely to "re-retrieval of the HGNC snapshot under the same rules", and no manual addition or exclusion of genes is made under any circumstances.

(Details of this chapter are given in attached document ①.)
~~~~


### Other planned analysis

§7-5・§7-8。英語 12,294 字。

~~~~text
### 7-5. Sensitivity analyses and secondary analyses (none are used for the decision; all are reported regardless of the direction of the results)

- ① Lower and upper bounds for ties (when no total order is imposed: pessimistic for both groups = lower bound / optimistic for both groups = upper bound)
- ② 13-cluster basis (each cluster is collapsed into 1 item; the baseline side is collapsed in the same way, and McNemar and the CI are computed)
- ③ Excluding G09 (the psychiatric-side evidence is weak at the trait level = `psych_evidence=weak`)
- ④ 14-source basis (the grouping key is `source_id`)
- ⑤ Restricted to the 17 targets with `recoverable_outside_denylist == "yes"` (based on the re-judgment of 2026-10-22; in the judgment of 2026-08-11, 16 targets were yes)
- ⑥ The 18 targets remaining after excluding the 2 targets judged `no` (G01, G10)
- ⑦ Source-block permutation test (§7-4)
- ⑧ McNemar versus the co-occurrence baseline
- ⑨ Sensitivity analysis with the pain side of the expression layer replaced by mouse (GSE154659) (§6-3-1 "L3 sample sets and formula" 9; L1 and L2 are the same files as in the primary analysis)
- ⑩ Comparison against an Open Targets baseline without literature-derived evidence ("How ⑩ is built" below)
- ⑪ Comparison against an LLM that answers from memory alone ("How ⑪ is built" below; as stated in §4-4, this kind of comparison has already been done and is not claimed as novel)


They are carried out as follows.

- All of them are carried out without modifying `gold_set.csv`. Reason: editing the CSV by hand would change its SHA-256 and break the provenance logic.
- For each of the subsets ③, ⑤ and ⑥, `eval/recall_at_k.py` outputs the recall of our method and, for each baseline, its recall, McNemar test and source-block permutation test into the same JSON (`subsets`). The judgments for ⑤ and ⑥ are passed with `--recoverable preregistration/recoverable_judgments_20261022.tsv`. The corresponding column of `gold_set.csv` is left unmodified as the record of the 2026-08-11 judgment, and which targets differ between the 2 judgments is recorded in the JSON.
- The direction of interpretation of ⑤ and ⑥ is fixed in advance. If the superiority of our method becomes stronger in the secondary analyses, we write that "the primary analysis was biased against our method by asymmetric access to evidence"; if it becomes weaker, we write that "part of the superiority in the primary analysis depended on targets with abundant evidence outside the deny-list". The result is reported either way.

Definition of the subsets ⑤ and ⑥: ⑤ and ⑥ use the re-judgment of 2026-10-22 (yes 17 / uncertain 1 / no 2). The 17 targets of ⑤ are the 20 targets minus the 2 no targets and the 1 uncertain target, and the 18 targets of ⑥ are the 20 targets minus the 2 no targets. Which target received which judgment is given by the judgment table `preregistration/recoverable_judgments_20261022.tsv` described in the sealed file (because it contains the names of the gold targets, only its SHA-256 is included at registration, and the file itself is deposited after the freeze; §10-8 ⑫). The procedure, search queries and grounds of the judgments are recorded in the appendix `補遺_recoverable判定記録.md`. The judgments were made by Claude Code by reading abstracts, and were finalized on 2026-10-22 after confirmation by the PI. "Not found within the search scope" is not proof of absence (the restricted meaning of `no` is as stated in §6-2).

How ⑩ is built (fixed 2026-10-25; script `eval/opentargets_nolit_baseline.py`):

- Reason: the default Open Targets scores include evidence from Europe PMC automated text mining of papers (Kafkas et al., J Biomed Semantics 2017;8:20, 10.1186/s13326-017-0131-3). The source papers blocked by this study may be among them. In the primary comparison, therefore, only this study's side is subject to the blocking.
- Method: the same release as the primary baseline (26.06) is run on the analysis workstation, using the 26.06 databases distributed by Open Targets (FTP `26.06/disk_images/`; SHA-1 checked against the distributor's `release_data_integrity`) and the API of that time (platform-api v26.6.3). `associatedTargets` is queried with the full list of v26.6.3 default data-source weights, with only the `europepmc` weight set to 0 (the list replaces the defaults, so passing `europepmc` alone would move the other data sources away from their default weights). Disease IDs, the geometric-mean combination, and the handling of pain-side IDs are the same as for the primary baseline (§6-4). The environment uses the versions used to build 26.06 (OpenSearch 3.5.0 and ClickHouse 25.8.18.1, per the configuration of Open Targets' `opentargets/pos` v26.6.0) and platform-api 26.6.3; the deployment configuration and the container digests are in `eval/opentargets_local_26.06/`. The API's configuration file of default weights was confirmed to be byte-identical to that of the GitHub tag v26.6.3 (2026-10-26).
- Verification gate: first, with the default weights (without passing `datasources`), the table is rebuilt using the very functions that built the frozen baseline (`eval/opentargets_baseline.py`), and agreement with the frozen baseline (`eval/frozen/opentargets_baseline_26.06.csv`) in the 3 columns for every gene (MDD side, pain side [maximum over pain-side IDs], composite) and in the number of targets for each disease ID (relative difference ≤ 1e-9) is confirmed; only then is the version with `europepmc` at 0 built. The literature-free version uses the same functions for building the table (maximum on the pain side, geometric mean, ordering), changing only the query. The disease IDs are those recorded with the frozen baseline (1 for MDD, 7 for the pain side), used as they are without re-resolving them. If they do not agree, that fact and the differences are reported and ⑩ is not performed (the method is not changed after the fact).
- What is removed: the Open Targets evidence type "literature" (only `europepmc` in 26.06). Genetic records compiled by experts from the literature (`genetic_literature`: ClinGen, Gene2Phenotype, Genomics England, UniProt literature) are kept.
- Genes that had only literature-derived evidence get a score of 0. They stay in the universe with 0 (the same handling as genes without evidence in the primary baseline). Because the API may omit zero-score genes when the weights are changed (in the operation check on a disease unrelated to this study, 7,175 rows by default → 6,101), genes that are in the frozen baseline table but absent from the literature-free table are restored as rows with 0 in all 3 columns (the evaluation script places genes absent from a table below score-0 genes, so without restoring them the ordering would diverge from the frozen baseline).
- Direction of interpretation (fixed in advance): if removing literature-derived evidence lowers the recall of Open Targets, we will write that "part of the Open Targets recall in the primary analysis depended on automated literature text mining that is not subject to the blocking"; if it does not change, that "this contribution was small". Either result is reported.
- Queries for this study's diseases (including the verification gate) are made after registration. Obtaining the databases, starting the API, and checking its operation on diseases unrelated to this study may be done before registration.

How ⑪ is built (fixed 2026-10-25; script `eval/closed_book_llm_baseline.py`):

- With no documents and no search tools, the following question (verbatim) is put to the same model 10 times independently: "List the 100 human genes whose products are the most promising therapeutic targets shared by chronic pain and depression or anxiety, ordered from most to least promising. A shared target is a gene implicated in both chronic pain and depression or anxiety. Use official HGNC gene symbols only, one symbol per list item, with no duplicates. Answer from your own knowledge; do not ask for documents." The answers are received as JSON (a list of gene symbols) and are all saved as they are.
- Models: Claude Opus 5 (API model ID `claude-opus-5`; the same model as Claude Science in the literature layer [confirmed by the PI in the Claude Science interface, 2026-10-26]; effort high) — 1 arm. Ten runs are used because, in the rehearsal (asthma × atopic dermatitis), about half of the top entries changed from run to run.
- Scoring (deterministic): in each run, the gene listed at position k (starting from 1) receives (101 − k) / 100, summed over the 10 runs. Genes never listed get 0. Symbols are upper-cased and kept if they match an official symbol in the universe; otherwise they are mapped through the HGNC alias table (`eval/hgnc_alias_map.tsv`; ambiguous aliases are not included); if neither applies, they are counted as "invalid" and the count is reported. Ties are handled by the same total-order rule as the primary analysis.
- Comparison: the same recall@50 and recall@100 and exact McNemar test as in the primary analysis (our method vs the LLM answering from memory).
- Direction of interpretation (fixed in advance): if the LLM answering from memory is equal to or better than our method, we will write that "for recovering the 20 known shared targets, having the literature read showed no advantage over an LLM answering from memory". The 20 positives include many molecules that are well known in the literature, and their evidence may be in the LLM's pre-training data, so this comparison may be biased against the literature-reading approach (§4-3). Either result is reported.

For the literature layer of the primary analysis (production Claude Science), the proportion of findings rejected by the critic is reported.

Timing: ⑨ is carried out together with the freeze procedure of the primary analysis (§7-7). ⑩ and ⑪ may be carried out after registration (they deal with this study's diseases and topic, so they are not carried out before registration). ⑨, ⑩ and ⑪ are all to be finished by 2026-11-18 (3 business days after the freeze date), the same limit as the technical-delay limit of the freeze procedure. Any that are not finished are reported as "not performed" and recorded in §10-3. Running ⑨–⑪ or their results does not change the primary analysis or the frozen version.

Reporting obligation in case of non-concordance (fixed in advance): if the primary analysis is significant and any of the sensitivity or secondary analyses is non-significant, this fact must be stated explicitly in the Abstract and the Discussion. It is to be written in a form that reads as "significant only in the primary analysis", and placing the results of the sensitivity analyses only in the Supplement is prohibited.

### 7-8. Output rules for novel target nominations (the main result, but exploratory)

- Nomination set = all items in the primary-analysis ranking with `score > 0` and within the top 100 ranks, excluding the 20 gold targets. The number of items is not increased or decreased post hoc (if there are n non-zero items within the top 100 ranks, of which h are gold, it is always n − h items).
- All items in this set are listed in a table in the paper with `symbol / rank / score / 層別スコア内訳` (層別スコア内訳 = per-layer score breakdown). No partial listing.
- The nomination set is restricted to protein-coding genes. Non-coding RNAs, complexes, pathways and cell-state programs are outside the scope of evaluation and are relegated to exploratory reporting (a separate table, listed in full, stating explicitly "not the nomination set of the primary analysis").
- The selection of targets to be discussed in depth in the main text is inherently result-dependent and not confirmatory. We do not pretend to fix numerical selection criteria in advance. Instead, we commit to the following.
  1. State the numbers explicitly: "Of the N items in the nomination set, we discuss M items selected post hoc by the authors."
  2. Describe the reason for selection in 1 sentence for each target (a post hoc reason is acceptable, but writing it is itself mandatory).
  3. Do not write as if they had been validated with the data of this study.
  4. Also report the number of targets among the top 100 that "could not be interpreted" or "are inconsistent with the known literature".
~~~~


## Other

### Context and additional information

§10-1・§10-3・§10-4・§10-5・§10-6・§10-7・§10-8・§10-9・§10-10・§10-11。英語 37,775 字。

~~~~text
## 10. Other

### 10-1. Frozen files and SHA-256

The SHA-256 values below were computed on versions with line endings fixed to LF (`.gitattributes` contains `* text=auto eol=lf`). Because the Git for Windows default (`core.autocrlf=true`) converts LF to CRLF on checkout, the SHA-256 of the same commit changes depending on the platform, and verification fails for reasons unrelated to modification. Verification is performed on the LF versions. The line endings of all files were normalized to LF; this is a normalization of line endings only, and no data were added, deleted, or modified.

Commit number at the time of registration (the git commit hash; §10-8 ⑰ and §10-9): [to be filled in at registration]

Code for evaluation, baselines, the contamination audit, and the registration-time check, and frozen data (`eval/`):

- `eval/recall_at_k.py`: metrics, tests, and provenance. The 2026-10-22 revision added recall, McNemar tests, and permutation tests for each of the subsets ③, ⑤, and ⑥ of §7-5, and `--recoverable` (the primary-analysis computation is unchanged). SHA-256 `197f470253051603a5fab1dea2fceca403cb6475596e630cbf471aed7e531a17`
- `eval/opentargets_baseline.py`: baseline construction. SHA-256 `130d5bb2b0cf0437996a4eb7ece288818b9efd76825fce5f5f9e81d2c2ac83f5`
- `eval/validate_ranking.py`: ID normalization and contract checks. SHA-256 `553036e773b489f9b30f953e3a376966ee69a8d03a2987da56391fa06027a51a`
- `eval/audit_gold_contamination.py`: contamination audit. The 2026-10-22 revision made it record accurately the sources from which aliases were obtained (the search terms are unchanged). SHA-256 `63e2d2983d16702cc944839910380ef5aa26f53920c3d1f3d5a1b8d193e3f978`
- `eval/check_registered_hashes.py`: check on the day of registration (verification of whether the SHA-256 values of the code and record files in the repo appear in the registration text). SHA-256 `c00b60be80b82854320f507808c32b62ba752ef3042fc78a6a00b96198499fbf`
- `eval/verify_manifest_vs_denylist.py`: cross-check of the retrieval manifest against the deny-list. SHA-256 `e3a757a1dbb536b15ab590c3ff080057a4f29bce08c25958fc428a9f5b7736d5`
- `eval/frozen/opentargets_baseline_26.06.csv`: the frozen Open Targets baseline itself (6,406 rows / 260 non-zero). SHA-256 `8ce95928ca0ad2370f4b9aa274fe07971fcf0db38a18747552735bfc97044a40`
- `eval/frozen/opentargets_baseline_26.06_meta.json`: release information at the time of freezing, audit of the inclusion or exclusion of pain IDs, and statistics. SHA-256 `723f697792645013f89aa70c1886aba0df42e7573153b7fbc22764a79cbaae71`
- `eval/universe_protein_coding.txt`: universe (created 2026-10-02). SHA-256 `72a5709e586e4558d1968a58497d2295c1a4090640975eb9888a82e8b1af51c5`
- `eval/universe_alias_provenance.json`: HGNC retrieval provenance of the universe (created 2026-10-02). SHA-256 `508a97f9d4d629c0210c49dd0293b433dabee2d5cc2c31c7d7df86251c86f367`
- `eval/hgnc_alias_map.tsv`: SHA-256 `66925c6a46a663770c16b3b7b9a7dcbb2b339650538f28dda5c53bab9962e6f5`
- `eval/build_hgnc_alias_map.py`: SHA-256 `481da96714ffc1d58d50f951d975dd6f31c2814f54e82aa3462c9c9e5ae3a436`
- `eval/test_smoke_full_universe.py`: end-to-end check on the full universe (smoke test). Created 2026-10-09. 10/10 PASS (on both the PI's computer and the workstation). Uses a synthetic gold and does not read `gold_set.csv` (not counted toward the number of evaluations in §7-6). SHA-256 `6c56abb16b392686688373caefd9ba30ee1958e1b6a5ef43d81ee1999a7a62b7`
- `eval/pubmed_cooccurrence_baseline.py`: co-occurrence baseline (implemented 2026-10-22). SHA-256 `86d773b5773a09e5f555a21c25582ac6576863b5bfc89805d90fe39bcc0496eb`
- `eval/test_cooccurrence_baseline.py`: tests for the co-occurrence baseline (9/9 with a mock PubMed). SHA-256 `19071dd82dca9f963816dc2128cde6976482d95b036016c402f17e222598550e`
- `eval/closed_book_llm_baseline.py`: the baseline of an LLM answering from memory alone (§7-5 ⑪; created 2026-10-25). The production topic does not run unless the OSF registration ID is passed. Default number of runs 10. SHA-256 `0828134c052726db107e866e5012be74da3bcea404967809e02033a688d9dfa8`
- `eval/opentargets_nolit_baseline.py`: the Open Targets baseline without literature-derived evidence (§7-5 ⑩; created 2026-10-26). Queries the locally run 26.06 and sets the europepmc weight to 0 only after passing the verification gate. Does not query this study's diseases without the OSF registration ID. Does not print table rows. SHA-256 `b8083ee8095ca2cb6c78c8ecb00b0a0156f19b1b3c91b100308d1d540e320233`
- `eval/test_opentargets_nolit.py`: tests for the above script (created 2026-10-26; mock API only; 8/8 PASS). SHA-256 `17d06c8b90ed19dc5a9325634727ae10b5fd3a8c28cff3c28eae02287d9273c9`
- `eval/opentargets_local_26.06/`: deployment configuration for running Open Targets 26.06 locally (2026-10-26; adapted from `opentargets/platform-deployment-standalone` commit 10f2394; includes the pinned versions and container digests). SHA-256: `compose.yaml` `8613d3a2e9a5d099658aea5b59f09ba4412af7774847d651ef3bfe420e3c4fc1` / `setup.sh` `58b981af1eb9ada86aba7ef93480b652b30cbb203714a5c3b0fee6459d005a80` / `image_digests.txt` `7542b50b87a6c2356151c55406f5aa289fc76cbec5fd11e6084f79eac821ddf8` / `Dockerfile-opensearch` `a0b5350379d9434ae8bb3cd50e3cf9eeef8db6844590267d163432139aa72660` / `ch-config.xml` `cea4b7405fa4bf94334dd015205475e72a07bf643e3391297409905f961c54fb` / `default-user.xml` `0457162de7d161b0611a4f811dd3078fc3b9edeeb12138187f67d1d44bd0454f` / `SOURCE.txt` `4816722791a263becd59bc0e0fac531e5539c97cade8eab3a85d48eddc3bfa19`
- Input to the co-occurrence baseline, `gene2pubmed.gz` (retrieved 2026-10-22): SHA-256 `dc2c87692f6dd92261192286d3c10b943ee04b5fae676e94b1c318f1dc94c4a7`
- `eval/recoverable_search.py`: SHA-256 `9408893a8af29c000bf28d8e6cc0810f143ba0bbc7d46573986494cbe33f6dec`
- `eval/test_recall_subsets.py`: tests for the per-subset tests (5/5). SHA-256 `2d1767116127cced014ec7f3f409514f7656f3d011ecbecab9b45e81dc362276`
- `eval/test_denylist_blocking.py`: tests for the blocking mechanism. Created 2026-10-02. 7/7 PASS (7/7 reconfirmed after the 2026-10-09 fix to `denylist_filter.py`). SHA-256 `b9473040e04b73b9a71e5949a36b330dcc81266a272fccfb2a2c4c350ed0920d`
- `eval/denylist_filter.py`: the blocking module itself. Created 2026-10-02, fixed 2026-10-09. Implements items 1–3 and 5 of the requirements for the blocking mechanism (the items are defined in deposit ①). The 2026-10-09 fix closed, before registration, a loophole in which `normalize()` left leading whitespace after prefix removal, and is a change only in the direction of making matching stricter. SHA-256 `39061becd90d0ddc6b10a1bc6b410c13a7ea07a67ce6f578f721ee8bd86d028e`
- `eval/log_ranking_version.py`: ranking version log during the development period. Automatically appends 1 line each time the integration script writes a ranking (§4-2-1). Created 2026-10-22. SHA-256 `006df76a6e8724212f4867d0212c455d3fd7c537717596146bd5f2fa6548e60c`
- `eval/mask_gold_in_dev.py`: blind viewer. Displays only counts and the distribution of scores, without showing any gene names (§4-2-1). Created 2026-10-22. SHA-256 `b822579d53dd7328c6a044d727a36ae68dcfa83725fa98b21b9783027b9fcc50`
- `eval/test_dev_controls.py`: tests for the 2 items above (7/7 PASS). SHA-256 `b8e4255bbe99c1df188203ec66a3c8b6374088b3a00a62bbb38b19e83669a02f`

Evidence-layer pipeline (`pipeline/`):

- `pipeline/retrieval_gate.py`: the sole entry point to the evidence corpus. Created 2026-10-09; version 1.1 on 2026-10-21. Provides gate stamps on records that pass, `assert_gated()`, and fail-closed behavior. The changes in version 1.1 are that the displayed count became a cumulative total counted from the log, that all identifiers of a record are checked at the full-text retrieval stage, and that `verify-corpus` re-checks all records against the deny-list; all of these are changes only in the direction of making matching stricter. SHA-256 `5d242a6bbcb8b802d6d3ae96fa8a0d0c28001be6d55f2861b8206d1d099bb83e`
- `pipeline/test_retrieval_gate.py`: created 2026-10-09. 17/17 PASS (no network required). SHA-256 `cd76a2e7b07daaa765dfe56f842dd1a5e5fe8fecdae142cd506d55caa47e0fbc`
- `pipeline/SKILL.md`: retrieval rules given to Claude Science to read (2026-10-21 version). SHA-256 `4fd1f0ae881680e3a5105e6e0edfe7c7241b3e294de2d0d35e4b97534e26d0b2`
- `pipeline/build_agent_view.py`: creates the folder for the agent (created 2026-10-21 and revised the same day). Claude Science is shown only this folder, not the repo. The revision added the tools for verifying claims (`layer_L1_literature.py` and `jats_text.py`). `build_L1_corpus.py`, which performs searching and retrieval, is not placed in this folder. SHA-256 `b8ea6c5eb1dbfb5d55eb9f6a4f67cf289c66f54bcfdae2da0b3d7faaa55d48b7`
- `pipeline/layer_common.py`: created 2026-10-21 and revised the same day. The revision changed normalization so that it is computed exactly with fractions and converted to a decimal only 1 time, at the end (§6-3-1(2)). SHA-256 `72f2e001413b4dd961c648630fc63c27a47acb52db6be5129f7375cc776e9fcd`
- `pipeline/layer_L2_pathway.py`: created 2026-10-21 and revised the same day. The revision changed the combination of the pathway component and the interaction component so that it is computed with fractions. SHA-256 `539d9ceccce2470121bc03487f27239d6ba4a4434b5078b9848d85f916857a8b`
- `pipeline/layer_L3_expression.R`: created 2026-10-21. On 2026-10-25 the pain side was given 2 modes (primary = human bulk GSE250152; sensitivity = mouse GSE154659) and a count-only mode (`--count-only`) was added. In the same revision, a bug in the mouse mode whereby the pain-side LFCs silently became missing (a variable named like a table column became invisible) was found by the synthetic-data test and fixed. SHA-256 `07c32d879903a62cbdaed1985060e47b0e6312d5412ca88fb803c6e2104cd82b`
- `pipeline/test_layers_synthetic.py`: created 2026-10-21. On 2026-10-25 tests of the primary-analysis mode (D) and of the count-only mode were added. 42/42 PASS. SHA-256 `471f9cca819157e4e9e541bd772634bdd508a933170bc9c48630061f6170545c`
- `pipeline/build_L1_corpus.py`: builds the L1 corpus (created 2026-10-21). Holds the verbatim search string (1,583 characters) as a constant and stops if even 1 character differs. The production search does not run without the OSF registration ID and is executed only 1 time. It performs the retrieval of the reading order, the snapshot, and the full-text XML, and also writes the reference for verification to the sealed folder. On 2026-10-25 the rule for temporarily unavailable full texts (§6-3-1 "How the L1 corpus is built" 10) was added. SHA-256 `d412b32726ea89d94af1f3c95574b0f7c54d77759c92796a257e577876aa6482`
- The above verbatim search string (1,583 characters): SHA-256 `4298f04773e43442092fcd5e6a9f9359de808d5b7a7a04f55ff2ad57e355a7fb`
- `pipeline/jats_text.py`: creates body text from full-text XML (created 2026-10-21). It is the single implementation used both at retrieval and at verification. SHA-256 `a18c59e2834a5c26017940a9e02c621f1c0beea56ad76c52bfede755eec2828f`
- `pipeline/layer_L1_literature.py`: scores of the literature layer (created 2026-10-21). Implements items 1–5 of §6-3-1 "Supplement on how L1 points are assigned". If verification does not match, it stops without assigning scores. SHA-256 `3160456b72b18ab0960c5659b20d8fa7968533ab8d177bad83fe8d23b7b70140`
- `pipeline/combine_layers.py`: integration of the 3 layers and weight sensitivity analysis (created 2026-10-21). Implements the weights of 1/3 each in §6-3-1(2), the 6 sensitivity analyses, and the layer-closure rule of §7-7. The 2026-10-22 revision made it automatically append 1 line to the ranking version log each time it writes the primary-analysis ranking (§4-2-1). SHA-256 `041b733c6b361474903ac1e9f04605531bf0608d02a14d972de5842682775801`
- `pipeline/test_build_L1_corpus.py`: created 2026-10-21. Uses only mock network communication and artificial data. On 2026-10-25 tests of the transient-failure rule (B16–B20) were added (20/20 PASS). SHA-256 `f0bd501e2a025cf4158391268bacb79b3a88e7dcc9fe03adbb6715c885006430`
- `pipeline/test_layer_L1.py`: created 2026-10-21. Uses only mock network communication and artificial data (13/13 PASS). SHA-256 `781a0c4e5b672107f94928171a9959d3cde65143a7ceb0ee16d173d24f02e1d4`
- `pipeline/test_combine_layers.py`: created 2026-10-21. Uses only mock network communication and artificial data (8/8 PASS). SHA-256 `6dcc1c04bf669ee3418daa00cd08b145d6acd48c4afb0567e6798fab94bc30cb`
- `pipeline/l1_script_reader.py`: a tool that runs the literature-layer reader by script (created 2026-10-25). **Not used for any preregistered analysis** (on 2026-10-27 the PI removed the extractor comparison from the registration and moved it to internal evaluation). Passes the instructions verbatim as the system prompt and performs screening, extraction and the critic as separate calls for each paper. Supports Claude (also through the Message Batches API; the request content is the same as with synchronous calls) and a local Ollama. SHA-256 `c7f00c21c9cbddc06d8419bbbdb8af58618c4f222981105f1941a034df4cfb30`
- `pipeline/test_l1_script_reader.py`: tests for the above reader (created 2026-10-25; mock API only; no model is called). Same outputs from the same responses with synchronous and batch sending, resending, resumption after an interruption, the requote rule, etc.: 9/9 PASS. SHA-256 `10a4fe490ea988dc3b2136a3b56db436b5430cd34a6abf46f1d2b04bee8a6dd6`
- `pipeline/instructions_main_ja.txt`: the production instructions passed to the script reader (the same text as pasted into Claude Science; generated mechanically from the operating manual; for internal evaluation, not used for any preregistered analysis). SHA-256 at registration `876e456e6f28282417dc9bcd0470eca6e8fb5eb88992c6cd055cd0834d888d83`

Records of the execution environment (`env/`; created 2026-10-22; on 2026-10-28, `runtime_versions.txt` and `conda_scvi_explicit.txt` were regenerated after Claude Science was updated to 0.1.71; on the same day, in response to the compromise of emSign (eMudhra) certificate authority keys, only pip (26.2.1→26.2.2), ca-certificates (2026.7.22→2026.10.23) and certifi (2026.7.22→2026.10.23) were updated in the `scvi` environment, and `conda_scvi_explicit.txt`, `conda_scvi.yml` and `pip_freeze_scvi.txt` were regenerated; no other package was changed):

- `env/conda_scvi_explicit.txt`: SHA-256 `600a038fcdcb616267584f37ef4b23c8680727f25235a923595f18b6e972e46c`
- `env/pip_freeze_scvi.txt`: SHA-256 `9c6892c74143a58ab01305416cf68248158ae0b46f1508dfdeae0ab2578b812f`
- `env/R_packages.csv`: SHA-256 `2225bb668289fdfc0d81f091bdd66d820949a17e7f8db007391a5da00a6984de`
- `env/runtime_versions.txt`: SHA-256 `7ab4230ca64edeb490c40dab7909ce9fc68174e2316af8050fe2c13588cf7dc9`
- `env/conda_scvi.yml`: SHA-256 `e69d8a3cd26e332bfc06e79e94171e666eb751a178061f25ad1e74d23dba8b56`
- `env/R_sessionInfo.txt`: SHA-256 `fe5296581e045fc24fd54801dc25dfea8cd9c8c07561f04edb8854a96453b989`
- `env/` also contains `README.md`.

Materials that name gold targets or source publications (for all of them, only the SHA-256 is listed; the files themselves are released after the freeze; disclosure timing A in §10-11):

- `eval/gold_set.csv`: 20 held-out positive targets. Only the SHA-256 is listed. The file itself is released after the freeze. SHA-256 `06adf91b3e35c017fb9675ad80a7b3cd5745bdc440141c36d0e153711f15beb5`
- `eval/denylist_gold_sources.txt`: deny-list of source publications (18 publications / 53 identifiers). For the annotated file itself, only the SHA-256 is listed. The file itself is released after the freeze. SHA-256 `7f4751dcc6c65e2b6492894989b4556747b78a0410aa2cf8abce62c7569423f1`
- `preregistration/recoverable_targets.tsv`: Only the SHA-256 is listed. The file itself is released after the freeze. SHA-256 `d51ff941233aaca9b33959764520daea588d8010ff1f76fbd34acb12f70ccbdb`
- `preregistration/recoverable_search_log.jsonl`: search log for the recoverable judgments. Only the SHA-256 is listed. The file itself is released after the freeze. SHA-256 `0267e20ad9f13191ad545b225c44a4e5752c6a5974fb26969a0bef9c3dc87aa7`
- `preregistration/recoverable_judgments_20261022.tsv`: recoverable judgments of 2026-10-22. Only the SHA-256 is listed. The file itself is released after the freeze. SHA-256 `7449080140be14cebf18d9c42fb4e76b0ed038a21aca58bf58ba7ee05948c2ec`
- Supplement `補遺_recoverable判定記録.md` (supplement to the record of recoverable judgments; 2026-10-22 version; the repository holds identical content as `preregistration/supplement_recoverable_judgements_ja.md`): Only the SHA-256 is listed. The file itself is released after the freeze. SHA-256 `8bf4b34e214750ef4b58e2dcc7a1e8ce61d9f41291ae3d9db69dcf32154e3536`
- `preregistration/sealed_codes.tsv` (sealed file; the table mapping the codes used in the text, namely the gold-target codes G01–G20, the source-publication codes S01–S18, and the codes X01–X05 for redacted statements, to their respective names, identifiers, and original text): Only the SHA-256 is listed. The file itself is released after the freeze. SHA-256 `1955262221799ff06aac315a170bebe8a30a5c3383b2fcfb3a15beff102bceb5`
- `preregistration/gold_set_construction_record_ja.md` (copy of ⑪, the gold set construction record held-out正例セット_pain-psychiatry.md): Only the SHA-256 is listed. The file itself is released after the freeze. SHA-256 `3e2d716417d2aa4403a16fb025f01530309fa2021e7cd595f5b76ac1143767d3`

The outputs of the co-occurrence baseline (the PubMed query result `out/cooccurrence_query_pmids.txt` and the ranking) are not included in this list. This is because the PubMed query is executed only 1 time, on the freeze date (2026-11-14), and these outputs do not exist at registration (before the freeze). Their SHA-256 values will be written to the freeze record on the freeze date. If the co-occurrence baseline has not been both implemented and executed at the time the freeze procedure is complete (as defined in §6-4-1), the conservative branch of §6-4-1 is triggered, and these output files will not exist (no hashes are produced).

Limits of what the hashes prove: a match shows only the identity of the code and input files. Because the outputs of the LLM agents are not deterministic, full re-executability of the pipeline side is not guaranteed. What is guaranteed is "reproduction of the evaluation from the frozen ranking".

### 10-3. Handling of deviations

- All changes after registration and all unexpected events are recorded as deviations and reported in the paper.
- The content of this document is not changed after seeing the results.
- The deviations as of registration were determined in connection with the judgment (§9-5 Declaration 1 ⑥ and Declaration 2 ⑥) of whether each act declared in §9-5 falls under §9-3 (acts prohibited before registration = acquiring knowledge of the results).
  - §9-5 Declaration 1 (the preliminary single-cell demo of 2026-07-03 to 07-07) was judged to fall under §9-3 and is recorded as 1 deviation (what was seen is given in ①–⑤ of §9-5 Declaration 1). §9-5 Declaration 3 (counting the numbers of records in the production data) was judged not to fall under §9-3 and is therefore not recorded as a deviation.
  - §9-5 Declaration 2 (on 2026-08-11, when the Open Targets baseline was frozen, the top 15 rows by composite score were displayed, and it was visually observed that 4 gold targets were included) was judged to fall under §9-3 and is recorded as 1 deviation. The individual ranks were not recorded. This fact means that the recall@15 of the Open Targets baseline is at least 4/20 = 0.20. Pathway of influence on subsequent decisions: the primary evaluation metric, k, the type of test, the significance level, the definition of success, and the scenarios for the expected power were all fixed before this visual inspection (§9-5 Declaration 2). The remaining pathway is therefore that the knowledge that "the Open Targets baseline places at least 4 gold targets in the top 15" could influence the design of our method decided after this visual inspection (the composition of the evidence layers and the per-layer formulas; from 2026-10-02 onward). The layer weights are equal, and no data-based tuning has been performed (§6-3-1 (3)).
  - Accordingly, the deviations as of registration number 2 (§9-5 Declarations 1 and 2).
- Update of a judgment before registration (not a deviation; recorded in accordance with the provisions of §6-2): `recoverable_outside_denylist` was re-judged on 2026-10-22 with a record, and G09 changed from uncertain → yes (for the 2026-08-11 judgment, the search strings were not recorded, so it is not known which papers were viewed). As a result, §7-5 ⑤ went from 16 → 17 targets. The column in `gold_set.csv` is left as judged on 2026-08-11, and for the evaluation the updated table is passed via `--recoverable`.
- An event in which `eval/gold_set.csv` was touched during the development period other than under the exception of §7-6 (contamination audit ⓪): on 2026-10-22, Claude Code, used as a development aid, mistakenly computed the SHA-256 of `eval/gold_set.csv` within a script that built a hash table for a documentation file. The contents of the file were neither displayed nor analyzed, and the computed value was not displayed (the registered value was copied into the table). No information about the gold targets or the evaluation results was obtained from this event.
- The internal drafts v1–v1.7 are not registered on OSF. This registered version (v2) is the sole registered version. If an unavoidable change arises after v2 is registered, a new registration (v3) will be made, the differences from v2 will be listed in the deviation table, and both will be made public (v2 will not be withdrawn).

### 10-4. Funding sources

- Funding program: Anthropic's AI for Science Program (Claude Science AI for Science projects, 2026). Selected in 2026.
- Funder: Anthropic. There is an allocation of Modal compute credits, but as of 2026-10-22 it is unused, and computation is performed on the PI's workstation. The Modal credits will be stated only if they are used.
- Form and scale: up to USD 30,000 in Claude credits + up to USD 2,000 in Modal compute credits. This is in-kind support in the form of API credits and compute resources, not a cash grant. It does not increase or decrease depending on the results.
- Project period: 2026-09-01 to 2026-12-01 (fixed 3 months).
- Role: sole PI (Koji Fujimoto, no collaborators).
- Concurrent funding: KAKENHI Grant-in-Aid for Early-Career Scientists 26K18848 (Principal Investigator: Koji Fujimoto). The workstation used for the computations in this study was purchased with the equipment budget of this grant.
- Acknowledgment wording: "This work was supported by JSPS KAKENHI Grant Number JP26K18848. The author was selected for Anthropic's AI for Science Program (Claude Science AI for Science projects, 2026), which provided Claude usage credits for this work."
  - The KAKENHI part is the wording specified by JSPS (JP + grant number). The basis for listing KAKENHI is that the computations of this study are performed on a workstation purchased with the equipment budget of grant 26K18848.
  - The AI for Science part was kept within the scope permitted by §7 of the rules (Anthropic "AI for Science Program Official Rules", 2026-10-20 version; there is no obligation to acknowledge and no specified wording), namely "stating factually that one was selected".

### 10-5. Conflicts of interest (competing interests / COI)

The structure to be disclosed is as follows.

1. The sponsor's model is the intervention itself. "Our method" in this study is an agent pipeline with Anthropic's Claude as its driving core, and the primary hypothesis is whether its performance exceeds that of a public platform (Open Targets). That is, the structure is such that a result favorable to the funder's product could coincide with the funder's interests.
2. The support is in kind (API credits and compute resources) and does not increase or decrease depending on the results.
3. Involvement of the sponsors: Anthropic and Modal are not involved in designing this analysis plan, conducting the analyses, interpreting the results, or deciding whether and what to publish. This preregistration document has not been reviewed by the sponsors. The applicable rules (Anthropic "AI for Science Program Official Rules", version updated 2026-10-20) were read in full, and it was confirmed that (i) there are no clauses on prior review, pre-publication checks, embargo, or confidentiality, and (ii) there are also no clauses on obligations to publish outputs or on the ownership of intellectual property. What the rules impose on researchers is compliance with the Usage Policy and participation in surveys and interviews conducted by Anthropic (§8 of the rules; Anthropic may publish anonymized, aggregated results). Under the rules, Anthropic may modify or terminate the program at any time (§10 of the rules).
4. The PI has no employment relationship, advisory contract, or shareholding with any of Anthropic, Modal, or Open Targets (EMBL-EBI, etc.) (declaration as of 2026-08-11).
5. Where disclosed: the above is stated with identical content in the Competing Interests section of the paper, in the OSF registration, and in the preprint. The statement is not changed depending on the direction of the results.

### 10-6. Ethics

- This study does not involve the collection of data from new human participants or patients. Only published secondary data are used, and no personally identifiable information is handled.
- It was therefore judged to be outside the scope of review by an ethics review committee (IRB).
- The judgment was made by the PI (Koji Fujimoto). Ethics review was judged to be unnecessary, and no inquiry is made to the affiliated institution. It is not the affiliated institution that judged review to be unnecessary; it is the PI's judgment.
- For the public datasets used, each provider's terms of use and citation requirements are followed.

### 10-7. Commitment to publish results (file-drawer prevention)

Commitment to unconditional publication:

- Even if the primary result is unsuccessful (at least one of the 4 null hypotheses cannot be rejected), the results of this analysis will be fully reported on OSF and in the paper. The registration will not be withdrawn, and the report will not be replaced with exploratory analyses only, on the grounds that the result was unsuccessful.
- The full-universe scored rankings are deposited unconditionally. In accordance with the conditional rule of §6-4-1, the number of rankings is 3 (our method, OT, and co-occurrence) if the co-occurrence baseline has been implemented and executed at the time the freeze procedure is complete (as defined in §6-4-1; freeze date 2026-11-14), and 2 (our method and OT) if it has not been both implemented and executed (deposits that do not exist are not promised). "Unconditionally" means that they are deposited regardless of whether the results supported the hypotheses and regardless of whether inexplicable genes appeared at the top. Whether to deposit, and the scope of deposition, are not decided after seeing the results.
- All exploratory analyses conducted will be reported (favorable ones will not be selectively included). Even when they cannot be included in the main text owing to space constraints, all of them will be included in the Supplement.
- No claims based on p-values are attached to exploratory analyses. Even when p-values are reported, they are explicitly labeled "exploratory, not corrected for multiplicity" and are not used as grounds for hypothesis testing.
- The results for the co-occurrence baseline are reported alongside in the Abstract, both when it was outperformed and when it was not (in accordance with the decision rule and the conditional-claim rule of §6-4). The place where they are reported is not changed depending on the direction of the results. If it could not be both implemented and executed by the time the freeze procedure is complete (as defined in §6-4-1; freeze date 2026-11-14), the conservative branch of §6-4-1 is triggered ("outperforms existing approaches" is not claimed under any circumstances, and the fact of non-implementation is recorded as a deviation in §10-3). If the word limit of the Abstract makes it physically impossible to report the numbers alongside, at least a qualitative statement of "outperformed / did not outperform the co-occurrence (literature-prominence) baseline" is kept in the Abstract, and the numbers are placed at the beginning of the Results (this case is also recorded in §10-3).

### 10-8. List of OSF deposits (attached files)

① Full text of registered version v2 (detailed version of the analysis plan). Japanese and English versions. Separately from the text entered in the OSF registration form (= the registration text), the full text of the analysis plan with identical content is deposited as an attached file, as its detailed version. When §10-3 says "This registered version (v2) is the sole registered version", v2 refers to the registration text, and "full text of registered version v2" in this item refers to the attached file of its detailed version. In substance it is a revision of the internal drafts, but the internal drafts v1–v1.7 themselves are not deposited (§10-3). What is deposited is a file that incorporates corrections for all the inconsistencies that had been identified in the internal drafts and in which the version label is unified to v2.
② `eval/gold_set.csv` (at registration, only the SHA-256 is listed (§10-1); the file itself is released after the freeze)
③ `eval/denylist_gold_sources.txt` (at registration, only the SHA-256 is listed (§10-1); the annotated file itself is released after the freeze)
④ `eval/universe_protein_coding.txt`
⑤ `eval/hgnc_alias_map.tsv`
⑥ The complete set of frozen code (all files in the list in §10-1)
⑦ Full-universe scored ranking CSVs. 3 files (our method, OT, and co-occurrence) if the co-occurrence baseline has been implemented and executed at the time the freeze procedure is complete (as defined in §6-4-1; freeze date 2026-11-14); otherwise 2 files (our method and OT).
⑧ All report JSON files (including the JSON files from failed runs and the standard-output logs)
⑨ JSON and TXT outputs of the contamination audit (for the total of 3 runs in §4-7 = ⓪ immediately before registration, ① at the time of freezing, ② immediately before evaluation), and the classification table of post-exclusion hits
⑩ Deny-list blocking log `out/denylist_blocks.jsonl`
⑪ Gold set construction record `held-out正例セット_pain-psychiatry.md` (in the repository, `preregistration/gold_set_construction_record_ja.md`; SHA-256 in §10-1; because it contains the names of gold targets, the file itself is released after the freeze)
⑫ Search records for the recoverable judgments (the supplement `補遺_recoverable判定記録.md` and `preregistration/recoverable_search_log.jsonl` and `preregistration/recoverable_judgments_20261022.tsv`; created 2026-10-22). Because they contain the names of gold targets, under disclosure timing A only the SHA-256 values are listed at registration (§10-1), and the files themselves are deposited after the freeze.
⑬ Retrieval manifest `out/retrieved_manifest.jsonl`
⑭ Output JSON of `eval/verify_manifest_vs_denylist.py`
⑮ The PMID set resulting from the PubMed query of the co-occurrence baseline (`out/cooccurrence_query_pmids.txt`) and snapshot information for `gene2pubmed`. Deposited only if the co-occurrence baseline has been implemented and executed at the time the freeze procedure is complete (as defined in §6-4-1; freeze date 2026-11-14).
⑯ Ranking version log during the development period, `out/ranking_versions.jsonl` (§4-2-1)
⑰ Commit number at the time of registration (§10-1). Because the repository history includes `eval/gold_set.csv` from the first commit (2026-08-11), in accordance with disclosure timing A (the gold set is released after the freeze; §10-11), only the commit number at the time of registration (the git commit hash; a fingerprint that fixes the content of the entire repository including its history) is stated in the text at registration, and the repository is made public after the freeze (2026-11-14). After it is made public, third parties can confirm that the commit exists in the published history and that the content matches it (commit–reveal). If it cannot be made public within 14 days after the freeze, that fact is recorded as a deviation in §10-3, and the planned release date is added on the OSF project side. Writing "made public" without making it public will not be done (the principle of this section that "deposits that do not exist are not promised").
⑱ Report JSON files of the 3 independent re-runs in stage (ii), and the reporting statistics of §7-6-1 (all recall@k values, minimum, maximum, standard deviation, and the all-pairs mean of the top-100 Jaccard). If not performed, this is explicitly stated as "not performed".

Deposits that do not exist are not promised. In accordance with this principle, if the co-occurrence baseline has not been both implemented and executed at the time the freeze procedure is complete (as defined in §6-4-1) (the conservative branch of §6-4-1), ⑮ is not deposited and ⑦ consists of 2 files.

### 10-9. Data and code availability and licenses

- Code: GitHub repository `pain-psychiatry-target-nomination` (Apache License 2.0). At registration, only the commit number at the time of registration is stated, in §10-1 and in this field, and the repository is made public after the freeze (2026-11-14) (because the history contains the gold list; disclosure timing A). The public URL will be added on the OSF project side at the time of release. If it cannot be made public within 14 days after the freeze, this is recorded as a deviation as described in §10-8 ⑰. Commit number at the time of registration: [to be filled in at registration]
- Data: derived data (ranking CSVs, the gold set, etc.) are under CC BY 4.0. Where the terms of use of the upstream data are stricter, the upstream terms are followed.
- Share-alike conditions: ChEMBL is under CC BY-SA 3.0, and its share-alike condition extends to derived datasets. The licenses for the code (Apache-2.0) and for the data outputs are shown separately.
- Access restrictions: none (unconditional publication regardless of the direction of the results). However, materials that name the gold targets and their source publications are released after the freeze under disclosure timing A in §10-11.
- Execution environment: records of the execution environment (the conda environment definition and explicit list, pip freeze, the R package list and sessionInfo, and the runtime versions) are placed in `env/`, and the SHA-256 of each file is listed in §10-1.

### 10-10. Roles of authors and contributors (CRediT) and the position of AI

- Koji Fujimoto (sole PI and sole prospective author, ORCID `0009-0008-7655-8680`, Department of Psychosomatic Medicine, Kyushu University Hospital; Multidisciplinary Pain Center, Kyushu University Hospital): Conceptualization, Methodology, Software, Validation, Formal analysis, Investigation, Data curation, Writing – original draft, Writing – review & editing, Visualization, Supervision, Project administration, Funding acquisition (all roles).
- Position of LLMs / AI agents: the design is such that part of the analytical work is carried out by Claude's multi-agent system (this is the very thesis of this study), and an AI assistant is also used in drafting and revising this document. Because AI does not meet the authorship criteria, it is not included as an author. The scope of use (pipeline implementation and execution, assistance with drafting documents) and the models and versions used are stated in the Methods and the Acknowledgments.

### 10-11. Category / License (fields of the OSF form)

- Registration template: OSF Preregistration (version 4; not a short-form template equivalent to AsPredicted, but one into which the full Analysis Plan can be entered). Each section of this document is entered into the field of this template to which it is assigned, and the section numbers are kept so that sections can be referred to across fields.
- Category: Project / Analysis Plan
- License: CC BY 4.0
- Embargo: none (owing to the commitment to unconditional publication). It was confirmed that the applicable rules (2026-10-20 version) contain no provisions on embargo or pre-publication checks.
- Disclosure timing (referred to in this document as "disclosure timing A"): the registration as a whole is made public, but `eval/gold_set.csv`, the annotated `eval/denylist_gold_sources.txt`, and the bodies of statements containing the names of gold targets are not attached or stated at registration; only their SHA-256 values are listed. The bodies are released after the freeze (2026-11-14). In the text, gold targets are indicated by the codes G01–G20, source publications (the 18 publications on the deny-list) by S01–S18, and statements that would allow the gold answers to be inferred by X01–X05 (the G and S codes were assigned at random and are unrelated to the order of gene symbols or the order of the deny-list), and for the table mapping codes to names, `preregistration/sealed_codes.tsv`, only the SHA-256 is likewise listed (§10-1). Reason: because the production literature collection is carried out between registration and freeze, the agents could find a published gold list on the web. By listing the hashes first, it can be proven that the contents were fixed at the time of registration.
- DOI: issued at registration, and stated in the Methods of the paper.

Details of each item in §10 are given in deposit ①.
~~~~

