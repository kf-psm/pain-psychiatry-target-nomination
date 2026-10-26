---
title: OSF登録文_貼り付け用_第4版
aliases:
  - OSF 貼り付け用（第 4 版）
creation date: 2026-10-22
modification date: 2026-10-22
tags:
  - 研究費
  - ClaudeScience
  - 事前登録
---

# OSF 登録の貼り付け用（OSF Preregistration 第 4 版・日英併記）

> [!summary] 使い方
> - 欄の並びは OSF の登録画面と同じ順。**各欄のコードブロックの中身だけ**をコピーして貼る（右上のコピーボタン）。
> - **文字の欄は「英語 → 空行 → 日本語」の順に 1 つの欄へ続けて貼る**（題名を除く）。登録画面で長すぎて貼れない欄があれば、その欄は英語だけにして、日本語は寄託物 ①（[[OSF登録文_清書_ja]]）で示す。
> - 選択式の欄は、書いてある選択肢を選ぶ。「PI が確認」とある 3 つは Claude Code の推奨。
> - 中身は [[OSF登録文_清書_ja]]・[[OSF登録文_清書_en]]（節の順の全文）と同じ。節を欄に割り当てただけ（どの節も 1 つの欄にだけ入る）。新しく書いたのは Randomization・Sample size・Manipulated variables の短い 3 欄だけ。
> - 文面を直したら [[登録当日の手順]] の段 5 からやり直す。

## 登録情報（テンプレートの外）

### Title

英語の課題名 1 行。

~~~~text
Cross-Tissue Mining of Shared Molecular Pathways and Cell-State Programs in Chronic Pain and Psychiatric Comorbidity: An Agentic, Benchmarked, Reproducible Target-Nomination Pipeline — Analysis Plan (public preregistration, v2; not peer-reviewed)
~~~~

### Description

英語 8,513 字 ／ 日本語 10,495 字。

英語：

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

日本語：

~~~~text
日本語の課題名：

慢性疼痛と精神疾患併存に共有される分子経路・細胞状態プログラムの組織横断マイニング
— エージェント駆動・ベンチマーク付き・再現可能な創薬標的ノミネーション・パイプライン
解析計画（公開事前登録 v2。査読は受けていない）

- 課題名の本体部分は、採択時の申請書 §1 の表記をそのまま用いる。
- 副題に "not peer-reviewed" を明記し、OSF の "Registration" 表示や "preregistration" の語から、本登録が Registered Report であると誤読されることを防ぐ。
- 課題名には "novel" / "first" の語を用いない（新規性の位置づけは §4-4「先行研究との関係」で行う）。

## 2. Description / 要旨

### 2-1. English

Chronic pain frequently co-occurs with depression and anxiety, and a shared low-grade inflammatory / neuroimmune substrate has been repeatedly proposed. This project asks which molecular pathways and cell-state programs are shared across the two conditions, and which of those are druggable or repurposable.

Design. This is an entirely in-silico, secondary-data study using public resources only (PubMed / PMC OA, Open Targets, HGNC, NCBI gene2pubmed, public bulk and single-nucleus RNA-seq, and GWAS). An LLM multi-agent pipeline (driven by Anthropic Claude) mines a citation-verified literature corpus, builds a cross-database target map (UniProt / Reactome / ChEMBL / GEO / ClinVar), re-analyses pain-side (human peripheral nerve, bulk RNA-seq) and psychiatric-side (human cortex, single-nucleus) expression data for direction-concordance, and emits a single ranking over the protein-coding gene universe. In the primary analysis, both sides of the expression comparison are human. The pain side is human peripheral nerve (Morton's neuroma resected for pain, and control nerves), not dorsal root ganglion (where the neuronal cell bodies are). Because we found no public human data comparing dorsal root ganglia with and without pain, a mouse dorsal root ganglion nerve-injury model is used as a sensitivity analysis. In that sensitivity analysis, mouse genes are first mapped to their human counterparts (one-to-one orthologs) before the direction of change is compared; this mapping is needed only in the sensitivity analysis, where the two sides differ in species. Genes without a one-to-one counterpart drop out of that comparison, and changes in a mouse nerve-injury model are not guaranteed to match those in human chronic pain. On the primary-analysis pain side, group and sex are imbalanced (the neuroma group is mostly female), so sex is included as a covariate. We state these as limitations. Blinding is impossible: a single PI develops, runs and reports the analysis. Procedural controls (a fixed calendar freeze date, capped evaluation runs, frozen code hashes, full deposition of logs) replace blinding and are described explicitly, including their limits. Note on the word "reproducible" in the title: it refers to the evaluation stage (frozen ranking CSV -> frozen metric code -> reported numbers), not to re-execution of the generative pipeline, whose LLM agents are not deterministic.

Confirmatory vs exploratory. Only one part of this project is confirmatory: whether the pipeline recovers a set of 20 held-out, previously known shared targets at higher recall@k (k = 50 and 100, both fixed in advance) than a frozen Open Targets baseline (dataVersion 26.06, frozen 2026-08-11). Everything else — the newly nominated targets outside the held-out set and their biological interpretation — is exploratory and has NOT been experimentally validated. The rigour of the confirmatory benchmark does not transfer to the nominated targets.

Relation to prior work. Multi-agent LLM systems for therapeutic hypothesis generation and target discovery, citation-verifying literature agents, and benchmarking of LLM target rankings against Open Targets by top-K recovery of known targets have all been reported previously. In particular, TargetBench 1.0 has already compared a panel of LLMs — including Claude-Opus-4 — against Open Targets by how many known clinical-stage targets they recover in their top K (precision at top K) over an HGNC protein-coding gene universe of comparable size to the one used here. This project does not claim any of these as new. Its increments are (i) the controlled conditions — a publicly registered analysis plan fixed before any ranking is generated, a deny-list of the evidence sources behind the held-out set whose identifiers are published in full after the freeze, exact inference, and a stopping rule — and (ii) the application domain, the pain-psychiatry comorbid pair (a co-occurring pair of conditions rather than a single disease) evaluated across peripheral and central tissue (in the primary analysis, human peripheral nerve from Morton's neuroma on the pain side and human cerebral cortex from patients with major depressive disorder on the psychiatric side; in a sensitivity analysis, the pain side is replaced by mouse DRG in a nerve-injury model, linked by one-to-one orthologs).

Limits stated up front. Isolation from an LLM's pre-training corpus is impossible in principle. "Held-out" here means held out from the pipeline-construction corpus only, so the claim is calibration of reconstruction from public information, not prediction of unknown biology. Because the 20 targets are among the most-studied molecules in the field, recall@k may partly measure literature prominence; a PubMed co-occurrence ranking is therefore registered as a third baseline and will be reported alongside the main result regardless of outcome. Whether this baseline is available for the main analysis is fixed in advance by a pre-committed rule that does not depend on when it is implemented: if the script eval/pubmed_cooccurrence_baseline.py and its outputs do not exist at the time the freeze procedure is completed, we will under no circumstance claim to outperform "existing approaches"; the claim will be restricted to outperforming Open Targets, and the statement that recall@k may be explained by literature prominence will be placed in both the Abstract and the Discussion - that is, the same treatment as if the co-occurrence baseline had not been outperformed. The failure to implement will be recorded as a deviation. The rule is mechanical: no discretion is exercised at the freeze date.

Isolation is implemented, not merely declared: the pipeline filters both the search stage and the full-text retrieval stage against a frozen deny-list, and records every document it did retrieve in out/retrieved_manifest.jsonl. The verification we will report is the intersection of the retrieved-identifier set with the deny-list; it will be reported even if it is empty, and any non-empty intersection will be reported in full as a deviation without rebuilding the ranking. We verify this only to the extent that it is mechanically detectable, and we do not claim completeness. Blocking sits on the corpus boundary rather than inside the retrieval tools: the scoring code reads only the gated corpus and aborts if any record lacks the gate's stamp, so material obtained outside the gate cannot enter the score. We do not claim that it cannot be read -- detection of that case rests on the contamination audit, which we report whatever it finds.

This is a public preregistration. It has not undergone peer review and is not a Registered Report.

### 2-2. 日本語

慢性疼痛と抑うつ・不安は併存することが多く、その背景に低グレードの炎症・神経免疫の共有基盤があると繰り返し提案されてきた。本研究は「両者に共有される分子経路・細胞状態プログラムは何か」「そのうち創薬可能／リポジショニング可能な標的はどれか」を問う。

設計：完全に in silico の二次データ研究であり、公開データのみを用いる（PubMed / PMC OA、Open Targets、HGNC、NCBI gene2pubmed、公開 RNA-seq〔bulk・単一核〕、公開 GWAS）。LLM マルチエージェント（Anthropic Claude を駆動核とする）が引用検証付きの文献コーパスをマイニングし、cross-database の標的マップ（UniProt / Reactome / ChEMBL / GEO / ClinVar）を構築し、疼痛側（ヒト末梢神経の bulk RNA-seq）と精神側（ヒト大脳皮質の単一核データ）の発現データを同一パイプラインで再解析して方向一致を検証し、protein-coding gene の母集団に対するランキングを 1 本だけ出力する。発現の比較は、主解析では両側ともヒトである。疼痛側はヒトの末梢神経（痛みのために切除されたモートン神経腫と対照神経）であり、後根神経節（神経細胞の細胞体がある所）のデータではない。後根神経節で痛みあり／なしを比べたヒトの公開データは見つからなかったため、マウス後根神経節の神経損傷モデルを感度分析として用いる。感度分析では、両側の変化の向きを比べるときに、マウスの遺伝子をヒトの対応する遺伝子（1 対 1 のオルソログ）に読み替えてから比べる。この読み替えは両側の種が異なる感度分析でだけ必要になる処理であり、1 対 1 の対応がない遺伝子は比較から外れる。また、マウスの神経損傷モデルでの変化がヒトの慢性疼痛での変化と同じである保証はない。主解析の疼痛側は群と性別が偏る（神経腫は女性が多い）ため、性別を共変量に入れて差を求める。これらを本研究の限界とする。単独 PI が開発・実行・執筆をすべて担うため盲検化は行えない。凍結日の暦日固定・評価実行回数の上限・コードのハッシュ凍結・ログの全件寄託という手続き的統制でこれを代替し、その限界も含めて明示する。なお課題名の「再現可能（reproducible）」は評価段階（凍結ランキング CSV →凍結済み指標コード→報告数値）を指すのであって、LLM エージェントが非決定的である生成パイプラインの再実行を指すものではない。

確認的部分と探索的部分：確認的なのは 1 点のみである——すなわち、本パイプラインが held-out とした既知の共有標的 20 件を、凍結済み Open Targets baseline（dataVersion 26.06、2026-08-11 凍結）より高い recall@k（k = 50 および 100。いずれも事前固定）で回収できるか。それ以外——held-out 外の新規標的ノミネーションとその生物学的解釈——はすべて探索的であり、実験的検証はされていない。確認的ベンチマークの厳密さは、ノミネートされた標的の確からしさには転移しない。

先行研究との関係：創薬仮説生成・標的探索のためのマルチエージェント LLM、引用検証を行う文献エージェント、および LLM の標的ランキングを Open Targets に対し「上位 K 件での既知標的の回収」で評価するベンチマークは、いずれも既に報告されている。とりわけ TargetBench 1.0 は、Claude-Opus-4 を含む複数の LLM と Open Targets を、本研究とほぼ同規模の HGNC protein-coding 遺伝子の母集団上で「上位 K 件に既知の臨床段階標的をどれだけ回収できるか（precision at top K）」により比較済みである。本研究はこれらを新規とは主張しない。本研究の増分は (i) 統制条件——ランキングを 1 本も生成する前に公開登録された解析計画、held-out の根拠文献の deny-list（識別子は凍結後に全件公開する）、厳密検定、停止規則——と、(ii) 適用領域——単一疾患ではなく併存する 2 疾患という問いを、末梢組織と中枢組織をまたいで評価する疼痛×精神の併存ペア（主解析の疼痛側はヒト末梢神経のモートン神経腫、精神側はヒト大うつ病患者の大脳皮質。感度分析では疼痛側をマウス後根神経節の神経損傷モデルに替え、1 対 1 オルソログで結ぶ）——の 2 点に限られる。

限界を先に述べる：LLM の事前学習コーパスからの隔離は原理的に不可能である。本研究の "held-out" はパイプライン構築コーパスからの隔離に限定され、主張は「公開情報からの再構成能力の較正」であって「未知の生物学の予測」ではない。また 20 標的は当該分野で最も研究された分子を多く含むため、recall@k は文献上の知名度を部分的に測っている可能性がある。そのため PubMed 共起頻度ランキングを第 3 の baseline として事前登録し、結果の向きにかかわらず主結果と併せて報告する。ただしこの baseline を主解析で用いられるか否かは、実装の時期に依存しない事前拘束の条件規則によって決まる——凍結手続きが完了した時点で eval/pubmed_cooccurrence_baseline.py とその出力が存在しない場合、本研究は「既存アプローチを上回る」とはいかなる場合も主張せず、主張を「Open Targets を上回る」に限定し、「recall@k は文献上の知名度で説明されうる」旨を Abstract と Discussion の双方に明記する（＝「上回らなかった」場合と同じ扱いとする）。実装できなかった事実は逸脱として記録する。この判定は成果物の有無で機械的に決まり、凍結日に裁量を働かせる余地はない。

隔離は宣言ではなく実装で担保する。パイプラインは検索段と全文取得段の双方で凍結済み deny-list による遮断を行い、実際に取得した文献を out/retrieved_manifest.jsonl に全件記録する。報告する検証値は「取得した識別子集合と deny-list の積集合」であり、0 件でも記載する。積集合が空でなかった場合は全件を逸脱として報告し、ランキングを作り直さない。この検証は機械的に検出可能な範囲に限られ、網羅性は主張しない。遮断は取得ツールの内部ではなく証拠コーパスの境界に置く。スコアリングはゲートを通ったコーパスのみを読み、ゲートの証印が無いレコードが 1 件でもあれば停止する。したがってゲート外で取得した文献はスコアに入りえない。ただし読むこと自体を防げるとは主張せず、その場合の検知は汚染監査に委ね、結果は内容にかかわらず報告する。

本文書は公開事前登録である。査読を受けておらず、Registered Report ではない。

### 2-3. 遮断機構の状態

遮断機構と取得マニフェストは実装済みである（2026-10-09 に実装を完了した）。実装は eval/denylist_filter.py（遮断本体）と pipeline/retrieval_gate.py（証拠コーパスへの唯一の入口）である。テストは、遮断機構のテストが 7/7、取得ゲートのテストが 17/17 で、全項目を通過している（いずれもネットワーク接続を要しない。取得ゲートのテストは、累計件数、記録の全識別子での照合、コーパスの遮断リストとの再照合を含む）。これらのファイルの SHA-256 は §10-1 に記載する。Claude Science には、リポジトリではなく、正解標的を名指しするファイルを 1 つも含まない専用フォルダ（pipeline/build_agent_view.py が作成する。遮断リストは識別子の行だけを置く）だけを見せる。

先行研究との関係の詳細は §4-4「先行研究との関係」に記す。
~~~~

## Overview

### Research questions or hypotheses

§3-1・§3-2・§3-3。英語 2,784 字 ／ 日本語 1,273 字。

英語：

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

日本語：

~~~~text
## 3. Hypotheses

本節には確認的仮説のみを記載する。探索的な問いは §3-3 に列挙し、仮説として登録しない。

### 3-1. 主要仮説（1 本）

エージェント駆動・引用検証付きの標的ノミネーション・パイプライン（§6-3-1 で層一覧と統合 weight を一意に定義した構成 1 本）は、held-out 正例 20 標的を、Open Targets baseline より高い recall@k（k = 50 および 100）で回収する。

この仮説文が指す「構成」は §6-3-1 で定義される。

方向性仮説であるため、すべての検定を片側とする。

### 3-2. 帰無仮説（4 本を明示）

- H0(1, k=50)：recall@50 はランダム順位から期待される水準（= k/N）と差がない。検定：超幾何分布・片側 exact。位置づけ：sanity floor（下限確認）。
- H0(1, k=100)：recall@100 はランダム順位から期待される水準と差がない。検定：超幾何分布・片側 exact。位置づけ：sanity floor。
- H0(2, k=50)：recall@50 は Open Targets baseline と差がない。検定：McNemar・片側 exact（二項）。位置づけ：実質的な検定。
- H0(2, k=100)：recall@100 は Open Targets baseline と差がない。検定：McNemar・片側 exact（二項）。位置づけ：実質的な検定。

対ランダム（H0(1)）は sanity floor であり、実質的な仮説検定ではない。期待 recall@k は k/N ≒ 0.0026（k=50）〜 0.0052（k=100）であり、機能しているパイプラインならほぼ確実に棄却される。棄却できない場合は「仮説が支持されなかった」ではなく実装の不具合を疑う。したがって本研究の実質的な仮説検定は McNemar の 2 本（k=50, 100）であると本文・Methods に明記する。「4 本の仮説検定を行った」とは書かない。ただし成功判定の条件式そのものは 4 本の同時棄却のまま変更しない（sanity floor を通らない結果を「成功」と呼ばないため）。

### 3-3. 探索的な問い（仮説として登録しない）

- held-out 外の新規標的ノミネーションとその生物学的解釈（実験的検証なし）
- 三層三角測量（発現 scVI ／ 遺伝 Evo 2 ／ 構造 Boltz-2・OpenFold3）の解釈
- cross-tissue の方向一致の詳細
- recall@k 曲線の連続図示、層サブセット・weight 変更・モデル変更による別構成の recall@k
- 同一構成での独立再実行 3 回による recall@k のばらつき評価（§7-6 段階 (ii)。完全に探索的であり、主解析を差し替えない）
~~~~

### Foreknowledge of data or evidence

**選択**：`Authors have observed the data, but have not performed the proposed analyses.`（PI 確定（2026-10-22））

### Explanation of foreknowledge and managing unintended influences

§9-1・§9-2・§9-3・§9-4・§9-5・§9-6・§5-1。英語 36,335 字 ／ 日本語 16,474 字。

英語：

~~~~text
## 9. Existing data declaration (how far the data had been touched as of registration)

The data used in this study (public data) already exist as of registration. As of registration, none of the following has been performed: generation of the primary-analysis ranking, computation of recall@k, or matching against the gold set (except for the visual inspection in Declaration 2 below). However, the following 4 points are declared (all items are in §9-5).

- The CELLxGENE human DRG `.h5ad` was obtained before registration, and processing has been carried out as far as scoring with a gene set that includes 4 gold targets (§9-5 Declaration 1). This act is treated as falling under the prohibited acts of §9-3 and has been recorded as a deviation in §10-3. That `.h5ad` is not used as input to the primary analysis.
- At the freeze of the Open Targets baseline, the top 15 rows by composite score were displayed, and it was visually observed that they contain 4 gold targets (§9-5 Declaration 2). This act is also treated as falling under the prohibited acts of §9-3 and has been recorded as a deviation in §10-3. The deviations as of registration total 2.
- For the production input data, processing was carried out before registration as far as tallying counts (§9-5 Declaration 3). LFC, direction, and per-gene values have not been computed.
- In the search (2026-10-25) for human data usable on the pain side of the expression layer, the subagent (an LLM) that carried out the search saw part of the results contained in the GEO summary of GSE250152, which is used in the primary analysis, and in the abstract of Ray 2023, which is used in the conditional secondary analysis (§9-5 Declaration 4). The reports received by the PI and Claude Code did not contain that content (gene names, counts).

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
- dbGaP phs001158 (Ray 2023; for the conditional secondary analysis ⑬)
  - Status: access application in progress. No data obtained.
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

日本語：

~~~~text
## 9. Existing data の申告（登録時点でどこまでデータに触れたか）

本研究が用いるデータ（公開データ）は登録時点で既に存在する。登録時点で、主解析ランキングの生成、recall@k の算出、gold set との突き合わせ（下記の申告 2 の目視を除く）は、いずれも未実施である。ただし、次の 4 点を申告する（全項目は §9-5）。

- CELLxGENE ヒト DRG `.h5ad` は登録前に取得され、gold 標的 4 件を含む遺伝子セットでスコアリングまで実行されている（§9-5 申告 1）。この行為は §9-3 の禁止事項に該当するものとして扱い、§10-3 に逸脱として記録した。当該 `.h5ad` は主解析入力に用いない。
- Open Targets baseline の凍結時に、合成スコア上位 15 行を表示し、gold 標的 4 件が含まれることを目視した（§9-5 申告 2）。この行為も §9-3 の禁止事項に該当するものとして扱い、§10-3 に逸脱として記録した。登録時点の逸脱は計 2 件である。
- 本番の入力データは、登録前に件数の集計まで行っている（§9-5 申告 3）。LFC・方向・遺伝子ごとの値は未算出である。
- 発現層の疼痛側に使えるヒトのデータを探す調査（2026-10-25）で、調査を担当したサブエージェント（LLM）が、主解析に用いる GSE250152 の GEO 要約と、条件つきの副次解析に用いる Ray 2023 の抄録に含まれる結果の一部を目にした（§9-5 申告 4）。PI と Claude Code が受け取った報告には、その内容（遺伝子名・件数）は含まれていない。

### 9-1. 現時点の状態（申告）

- 主解析用ランキングは未生成。中間ランキングの生成も 0 回。
- gold set に対する recall の算出回数は 0 回（自手法・baseline のいずれについても算出していない。ただし baseline の合成スコア上位 15 行の目視については §9-5 の申告 2 を参照）。
- 中間ランキング中の gold 標的の順位を目視した回数も 0 回。
- ただし、単一細胞データに対する予備解析は 2026-07-03〜07-07 に 1 回実施済である（gold 標的 4 件を含む遺伝子セットで疼痛側データにスコアを付与した）。上記 3 項目とは別の行為であるため、§9-5 の申告 1 に全項目を記載する。必ず併せて読むこと。
- また、baseline 凍結時に合成スコア上位 15 行を表示し、gold 標的 4 件が含まれることを目視している。§9-5 の申告 2 に全項目を記載する。申告 1 とあわせて必ず読むこと。

### 9-2. 登録前に実施してよいと定めた行為（＝構造の知識の獲得）

- 公開データセットのダウンロードと保管
- 破損・完全性チェック（ファイルサイズ、チェックサム、細胞数・遺伝子数、`obs` 列一覧、batch key の存在、欠損の有無）
- ライセンス・利用条件・引用要件の確認
- Open Targets のスコア取得と非ゼロ件数の集計（baseline の構造的性質を知るため。gold との突き合わせは含まない）
- HGNC からの universe 取得と件数確認
- gold set の構成確定（原典照合・クラスタ定義・列の形式統一）
- deny-list の識別子照合と、汚染監査スクリプトの試行

2026-07-03〜07-07 の単一細胞予備デモは、上記の許容行為の範囲を超えている。scVI 統合・Leiden クラスタリングまでは「構造の知識」だが、gold 標的 4 件を含む遺伝子セットでの `score_genes` によるスコアリングと、そのスコアの UMAP 上の分布の目視は、上記リストのいずれにも該当しない。§9-5 の申告 1 に全項目を記載した。§9-2 のリストを事後に広げて「許容されていた」と書き換えることはしない。

### 9-3. 登録前に禁止した行為（＝結果の知識の獲得）

以下は 1 回でも実施したら事前登録が毀損される。

- recall@k の計算（1 回でも不可）
- パイプラインを走らせた候補ランキングの生成（部分的・試行的なものを含む）
- cross-tissue の方向一致の確認
- gold と baseline の突き合わせ（OT スコアの高低で gold 標的を眺める行為を含む）
- 中間ランキング中の gold 標的の順位を参照する行為（目視・検索・ソートを含む）
- 凍結タイミングを、中間出力の見え方を理由に前倒し・延期する行為

誤って実施した場合は、隠さず逸脱として記録し、何を見たか・それが以後の判断にどう影響しうるかを記述する。

### 9-4. アクセス済みデータの一覧

観察した内容は原則として構造情報である。例外は §9-5 に申告する。

- Open Targets Platform（GraphQL API）
  - 状況：アクセス済
  - 観察した内容：`dataVersion 26.06` / `apiVersion 26.6.3`、疾患 ID の解決可否と `associatedTargets.count`。凍結 CSV は全 6,406 行・非ゼロ 260。加えて、凍結時に合成スコア上位 15 行を表示し、gold 標的 4 件（G11 / G02 / G09 / G03）が含まれることを目視した。§9-5 の申告 2 に全件申告する。構造情報にとどまらない。
- HGNC（`rest.genenames.org`）
  - 状況：アクセス済
  - 観察した内容：protein-coding gene の `numFound = 19,299`（2026-08-11）。遺伝子リスト本体は未ファイル化。
- PubMed / Europe PMC / CrossRef
  - 状況：アクセス済
  - 観察した内容：deny-list 18 文献 53 識別子の照合、`recoverable_outside_denylist` の判定に用いた検索。
- 公開 scRNA-seq（発現層 scVI 用）— CELLxGENE ヒト DRG `.h5ad`
  - 状況：取得済・解析済（取得 2026-07-03／統合・スコアリング 2026-07-06〜07-07）。§9-5 申告 1 に全件申告する。
  - 観察した内容：scVI 統合後の UMAP／`donor_id`（6 ドナー）／Leiden 14 クラスタ／マーカーによる `cell_type` 注釈／神経炎症シグネチャ 12 遺伝子の `score_genes` スコアの UMAP 上の分布。構造情報にとどまらない（§9-3 への該当性は §9-5 申告 1 の ⑥ に示す）。
- 公開 scRNA-seq — 上記以外（GSE59739 / GSE103892 / GSE103840 / Tavares-Ferreira 処理済版）
  - 状況：未取得。発現層には用いない（いずれも健常個体のアトラスで、損傷と対照の比較が無く、LFC を算出できないため。2026-10-02 の層設計で決定）。
  - 観察した内容：なし。
- 公開 bulk RNA-seq（疼痛側の主解析・GSE250152）
  - 状況：取得済（2026-10-25）。L3 の (d) を記入するために、解析スクリプトの件数だけを数える型（DESeq2 を呼ばない）で実測した。
  - 観察した内容：カウント表の列名（MN_*／CON_*）と試料数（33）／series matrix の試料の属性のうち性別（群ごとの内訳：神経腫 女 18・男 4、対照神経 女 4・男 7）・試料の識別子（GSM7974768〜GSM7974800）・提供機関と国（University of Oxford・英国。予備デモのデータとの重なりの確認のため）／検出遺伝子数（24,622 Ensembl ID）・公式記号に対応した数（20,789）・母集団内（15,821）・精神側でも検出（13,827）／曖昧な ID の数（3）。series matrix の要約・説明の行は読んでいない（ただし GEO の要約ページはサブエージェントが読んだ。§9-5 申告 4）。§9-5 申告 3 を参照。
- 公開 snRNA-seq（疼痛側の感度分析・GSE154659）
  - 状況：取得済（2026-10-09）。L3 の (d) を記入するために実測した（2026-10-25 に件数だけを数える型で数え直し、8,612 で一致）。
  - 観察した内容：核数 141,093・遺伝子数 25,105／条件×時点ごとの反復数・核数／性別ごとの核数（female 6,430 は 4 試料に混在）／擬似バルク後の検出遺伝子数（しきい値 4 通り。主解析の試料集合では 17,046）。§9-5 申告 3 を参照。
- 公開 snRNA-seq（精神側・GSE144136）
  - 状況：取得済（2026-10-09）。L3 の (d) を記入するために実測した。
  - 観察した内容：核数 78,886・遺伝子数 30,062／細胞名に含まれる識別子（バッチ B1〜B6 × Control / Suicide）／series matrix の GSM 34 件（MDD 17・対照 17・全例男性）／擬似バルク後の検出遺伝子数（23,714）。§9-5 申告 3 を参照。
- HCOP ヒト–マウス オーソログ
  - 状況：取得済（2026-10-09）
  - 観察した内容：全ペア 66,790・1 対 1 ペア 12,953・支持データベース数の分布／多対多の例 5 件（OR9A2・LRP1・HOOK1・H2AB3・ANKRD19P。HCOP の対応表から表示したもので、発現データではない）／L3 の (d) ＝ 8,612。§9-5 申告 3 を参照。
- NCBI `gene2pubmed`（共起頻度 baseline 用）
  - 状況：取得済（2026-10-22）。完全性の検査のため行数を数えた。
  - 観察した内容：`gene2pubmed.gz`（NCBI。サーバー側の更新 2026-10-20 05:50:03 GMT／取得 2026-10-22T01:29:39Z／289,628,289 bytes／全 83,847,730 行・ヒト〔tax_id 9606〕3,348,219 行／SHA-256 `dc2c87692f6dd92261192286d3c10b943ee04b5fae676e94b1c318f1dc94c4a7`／gzip の完全性検査 OK）。遺伝子ごとの件数・PubMed クエリの結果は一切計算していない（クエリは凍結日に 1 回だけ実行する）。
- Europe PMC（recoverable の再判定）
  - 状況：検索済（2026-10-22）
  - 観察した内容：正解 20 標的それぞれの検索式のヒット件数と、遮断リストを除いた上位の候補の題名・抄録（§6-2・補遺 `補遺_recoverable判定記録.md`）。自手法・baseline のランキングとは無関係で、gold と baseline の突き合わせではない。
- Reactome 第 97 版／UniProt 2026_03／HGNC complete set
  - 状況：取得済（2026-10-16）。L2 の評価可能範囲を記入するために集計した。
  - 観察した内容：母集団内で Reactome に収載 11,327・UniProt で相互作用の相手が 1 つ以上 12,713・和集合 15,786／相互作用の相手数の分布（中央値 5・最大 792）。MAGMA を実行していないためアンカーは未算出であり、遺伝子ごとの L2 スコアは一切計算していない。
- 公開 GWAS（L2 のアンカー用：Johnston 2019 / Howard 2019 23andMe 除外版）
  - 状況：取得済（2026-10-16）。配布元のチェックサム・サイズと照合した。
  - 観察した内容：説明書（ReadMe・PDF）・利用条件・列の名前・先頭 1 行・行数（SNP 数）・染色体の値の一覧。遺伝子単位の検定は行っておらず、アンカーは未算出。遺伝子ごとの値は一切計算・表示していない。
- ヒトの疼痛側の発現データの調査（2026-10-25。GEO・PubMed／Europe PMC・SPARC／Pennsieve・CELLxGENE・ArrayExpress）
  - 状況：検索済。調査はサブエージェントが行った。
  - 観察した内容：候補データセットの題名・試料数・公開の状態・利用条件。サブエージェントは検索結果の抄録・データベースの要約に含まれていた結果の一部を目にした（§9-5 申告 4）。SPARC 480 は臨床票（群・痛みの情報の列）を確かめ、痛みあり／なしの群が記録されていないため使えないと判断した（発現データは取得していない）。
- dbGaP phs001158（Ray 2023。条件つきの副次解析 ⑬ 用）
  - 状況：利用申請中。データは未取得。
- Open Targets Platform 26.06 のデータベース（感度分析 ⑩ 用。FTP の `26.06/disk_images/`）
  - 状況：取得済（2026-10-25。配布元の SHA-1 と一致）。2026-10-26 に解析用ワークステーションで立ち上げ（API の meta は dataVersion 26.06・apiVersion 26.6.3）、本研究と無関係の疾患（喘息 MONDO_0004979）だけで動作確認した。
  - 観察した内容：喘息の関連標的の件数（既定 7,175・文献を除くと 6,101）と、点が変わった件数（5,267）・0 になった件数（3,973）。遺伝子名・点数は表示していない。本研究の疾患（MDD・慢性疼痛）への問い合わせは登録後に行う（§7-5 ⑩。スクリプトは OSF の登録 ID が無いと本研究の疾患に問い合わせない）。
- 予行演習（2026-10-21〜10-25。本番と無関係の題材＝喘息×アトピー性皮膚炎）
  - 状況：実施済。文献層の読み手（Claude Science・同じスクリプトの Claude・同じスクリプトの gemma4:31b）を喘息×アトピー性皮膚炎の論文 10 報で、記憶だけで答える LLM のスクリプトを同じ形の質問（題材だけを喘息×アトピー性皮膚炎にしたもの）で動かした。
  - 観察した内容：喘息×アトピー性皮膚炎の所見と遺伝子・費用・時間・失敗の件数。疼痛×精神の文献・質問は一度も LLM に渡していない（記憶で答える LLM のスクリプトは、OSF の登録 ID を渡さないと本番の題材では動かない）。
- PubMed / PMC OA コーパスのスナップショット取得
  - 状況：未実施
- NCBI `gene2pubmed` による共起頻度 baseline の算出
  - 状況：未実施（`gene2pubmed` ファイルの取得は上記のとおり 2026-10-22 に行ったが、遺伝子ごとの件数・PubMed クエリの結果は計算していない）

### 9-5. 既に観察してしまった部分情報の自主申告

以下に、登録前に既に観察した部分情報を隠さず申告する。

#### 申告 1：単一細胞予備デモ（2026-07-03〜07-07 実施）— gold 標的 4 件を含む遺伝子セットで疼痛側データにスコアを付与済である

採択申請時の実行可能性を示すため、登録前の 2026-07-03〜07-07 に予備デモを完走している。以下は、研究代表者の作業フォルダにある次のファイルのタイムスタンプに基づく（推測で書いていない）：実装チェックリスト（`実装チェックリスト_単一細胞予備デモ・公開データ整備.md` の項目 WS-D1）、同じフォルダの `demo/` 配下のスクリプト、成果物 `umap_scvi_integrated.png`。

① 実施日（実行ログを保存していないため、成果物とスクリプトのファイル更新時刻から同定した）

- データ取得：2026-07-03（`demo/fetch_data.py`、更新時刻 2026-07-03 22:04:52）。
- scVI 統合〜`score_genes` によるスコアリングと UMAP 図の生成：2026-07-06〜07-07。根拠は次のタイムスタンプである。
  - `demo/geo_to_h5ad.py` 2026-07-06 20:48:53
  - 成果物 `demo/out/figures/umap_scvi_integrated.png` の最終更新 2026-07-06 13:47:06
  - `NEUROINFLAMMATION_SIGNATURE` と `sc.tl.score_genes` を含む版の `demo/scvi_demo.py` の最終更新 2026-07-06 22:43:18
  - 同成果物 PNG が vault 上に置かれた時刻 2026-07-07 10:06:08（＝当該 PNG の NTFS 作成時刻（CreationTime）。同 PNG の最終更新時刻は 07-06 13:47:06 のままである。参考：`demo/out/figures/`ディレクトリの作成時刻も同一の 10:06:08、同ディレクトリの最終更新時刻は 10:06:10）
  - WS-D1 のチェックが入った `実装チェックリスト_….md` の実ファイル最終更新 2026-07-07 10:07:50
- 以上の時刻は、すべて 2026-08-31 にファイルのタイムスタンプを読み取った値である。
- 注記 1：当該チェックリストの frontmatter の `creation date` / `modification date` は 2026-07-03 であるが、これは当該チェックリストの作成日、および WS-D2（データセット識別子の WebFetch 照合）の実施日であって、予備デモの実行日ではない。当該 frontmatter の日付は実ファイルの最終更新時刻 2026-07-07 10:07:50 と食い違っており、更新漏れである。
- 注記 2：成果物 PNG の最終更新（07-06 13:47）は、`score_genes` を含む版のスクリプトの最終更新（07-06 22:43）より前である。すなわち図を生成した版と、現在ディスク上にあるスクリプトは同一とは限らない。実行ログを保存していないため、図を生成した正確なリビジョンは特定できない。この不確実性を隠さず記載する。

② データセット

- Single-nucleus transcriptomic analysis of human dorsal root ganglion neurons（CELLxGENE Discover）。collection: `https://cellxgene.cziscience.com/collections/741abcf7-af4b-425d-88db-7e0b0d845719` ／ PMC8626086 ／ ヒト DRG snRNA-seq・6 ドナー（`donor_id`）。
- 出所は 2026-10-16 に一次情報で確認した：CELLxGENE curation API によれば、本コレクションは Nguyen ら eLife 2021（DOI `10.7554/eLife.71752`）、生データは GEO GSE168243（NIDCR/NIH・健常ドナー 6 人〔女性 5・男性 1、34〜55 歳〕・1,837 細胞）である。
- 本番の発現層の入力（主解析 GSE250152・感度分析 GSE154659・精神側 GSE144136）とは重ならない。
  - ① 試料（GSM）の重なりは 0 件（GSE168243 の 6 件〔GSM5134537〜GSM5134542〕× GSE250152 の 33 件〔GSM7974768〜GSM7974800〕× GSE154659 の 78 件 × GSE144136 の 34 件で総当たり。いずれも SuperSeries 関係なし。GSE250152 の関係の記載は BioProject PRJNA1052117 のみ。GSE250152 との照合は 2026-10-25）
  - ② 種が違う（GSE154659 はマウス）
  - ③ 組織が違う（GSE250152 は末梢神経〔モートン神経腫と対照神経〕、GSE144136 は前頭前野。予備デモは後根神経節）。提供機関・国も違う（GSE250152 は University of Oxford・英国、GSE168243 は NIDCR/NIH・米国）
  - ④ ドナーの性が違う（GSE144136 は 34 例全例男性のため、女性 5 人は同一人物ではありえない。残る男性 1 人も DRG と前頭前野で組織・提供機関〔NIDCR/NIH と McGill〕・国が異なり、同一人物である経路は無い）
  - ⑤ 本番データのファイルは登録前の夏に一度も取得していない（WS・端末・WSL を探索し、GSE154659・GSE144136 のファイルは 2026-10-09 取得のもののみ）

③ 実行した処理

`demo/scvi_demo.py` により：scVI 統合（`--batch-key donor_id --use-raw --symbol-col feature_name --max-epochs 200`）→ 近傍グラフ・Leiden クラスタリング（14 クラスタ）→ マーカー由来スコアによる `cell_type` 注釈 → `sc.tl.score_genes` による神経炎症シグネチャのスコアリング（`neuroinflammation_score`）→ UMAP 図の保存。

④ スコアに用いた遺伝子リスト（全件）

12 遺伝子（一覧は封印ファイル X04）。このうち gold 20 標的に該当するのは G08・G19・G17・G13 の 4 件である。加えて、残る 8 遺伝子のうち 1 件は正解標的の 1 つと直接の分子的関係をもち、無関係ではない（内容は封印ファイル X05）。

⑤ 観察した内容

構造情報（細胞数・`obs` 列・バッチ列の水準数・UMAP 上のバッチ混ざり・クラスタ数 14・`cell_type` の分布）に加えて、`neuroinflammation_score` を色付けした UMAP を目視した（成果物 `umap_scvi_integrated.png` は `donor_id` / `leiden` / `cell_type` / `neuroinflammation_score` の 4 面で構成される）。すなわちシグネチャスコアの細胞集団間の高低は目視している。一方、gold 標的の個別遺伝子ごとの順位・重み・寄与は算出しておらず、recall@k に相当する量は一切算出していない。

⑥ §9-3 の禁止事項に該当するか

該当するものとして扱う。§9-3 が禁ずる「cross-tissue の方向一致の確認」には、本デモの時点では精神側データを一度も取得・解析していないため文言上は当たらない。しかし gold 標的 4 件を含むシグネチャが疼痛側 DRG のどの細胞集団で高いかを研究代表者が知っていることは事実であり、この知識は発現層の設計に影響しうる位置にある。境界事例を有利な側に解釈せず、該当として扱う。

この扱いの帰結は次のとおりである。

1. §10-3 に逸脱として記録した（何を見たかは上の①〜⑤のとおり。以後の判断への影響の経路は §6-3-1 (3) の第 4 項で申告する）。
2. 当該 `.h5ad` は発現層の主解析入力に用いない。なお発現層の入力は 2026-10-02 の層設計で既に GSE154659（マウス DRG・神経損傷モデル）と GSE144136（ヒト前頭前野）に決まっていた。2026-10-25 に主解析の疼痛側を GSE250152（ヒト末梢神経）に替え、GSE154659 を感度分析にした。替えた理由は、両側の種をそろえるためである（§5-2）。予備デモで知った内容（健常なヒト後根神経節の細胞集団ごとのシグネチャの高低）は、末梢神経の bulk の群間の差について直接の情報を与えないが、この変更も予備デモの知識を持つ PI が決めたものであることをここに記す。夏に候補とした疼痛側 5 件（当該 `.h5ad`・GSE59739・GSE103892・GSE103840・Tavares-Ferreira 処理済版）はいずれも健常個体のアトラスで損傷と対照の比較が無く、LFC を算出できないため、もともと発現層の入力になりえない。したがって本判断によって主解析の入力は変わらない。
3. 当該 `.h5ad`（GEO GSE168243）は本番の入力と試料・種・組織・ドナーのいずれも重ならない（② の確認結果）。

補足：

- この予備デモの成果物（`umap_scvi_integrated.png`・`demo/scvi_demo.py`）はリポジトリの `demo/` に置いており（登録時点のコミットに含まれる）、GitHub 公開時に第三者が閲覧できる。このため本予備デモを登録文で申告する。
- 同じ理由で、上記①の日付は第三者がファイルのタイムスタンプと突き合わせて検証できる。したがって①には実測値のみを書き、根拠（何のタイムスタンプか）を併記した。
- 予備デモの観察内容を層設計・weight に用いていないことの申告は、§6-3-1 (3) の第 4 項として独立に義務づけた（本項の申告だけでは、その経路は塞がれない）。
- 本項は §9-1 の「主解析用ランキングは未生成・recall 算出 0 回・gold 順位の目視 0 回」と矛盾しない（本デモはランキングを生成しておらず、`gold_set.csv` も参照していない）。

#### 申告 2：baseline 凍結時に合成スコア上位 15 行を表示し、gold 標的を目視した

baseline 凍結時に、確認のため合成スコア上位 15 行を表示した。その中に gold 標的が含まれていること（G11 / G02 / G09 / G03）を目視した。

- これは baseline 側の順位に関する部分的情報であり、自手法の性能（recall@k）については何も観察していない。
- §9-2 が許容するのはスコア取得と非ゼロ件数の集計までであり、上位 15 行に含まれる gold 標的を目視した行為は §9-2 の許容範囲外である。§9-2 の当該項目は「Open Targets のスコア取得と非ゼロ件数の集計（baseline の構造的性質を知るため。gold との突き合わせは含まない）」と、gold 突合を明示的に除外している。したがって「登録前の OT スコア取得は §9-2 で許容されていた」を本目視の弁明に用いることはできない。`n_nonzero` の実測が全標的の合成スコア計算を必然的に伴うことは事実であるが、それが正当化するのはスコアの計算であって、上位行に並んだ gold 標的の目視ではない。
- 本目視は、主要評価指標（held-out 正例に対する recall@k）と k = 50 / 100 を事前に固定した後に行った。recall@k を主要評価指標とし k = 50 / 100 とすることは、本研究の採択申請書（2026-07-07・07-08 の版。Claude Science Cohort へ提出）に既に記載している。本目視は Open Targets baseline の取得・凍結（`retrieved_at_utc` 2026-08-11T03:22:43Z＝日本時間 12:22:43、凍結のコミット `baa311b` 12:25）の際に行ったが、公開予定のリポジトリの履歴では、それより前に、評価ハーネスと解析計画の初版（`f9f25a4`・同日 09:52。k = 50 / 100 を含む）、検出力の見込みの表（`96f3f57`・10:26。Open Targets の recall を 0.20 / 0.30 と仮定する 5 シナリオ）、検定の種類・有意水準・成功の定義（`4ec9291`・12:15。片側の正確検定・α = 0.05・McNemar・4 本すべての棄却）が既にコミットされている。本目視の後の同日 13:27（`d081464`）に、並置の置換検定の p 値を乱数による近似（モンテカルロ）から全数列挙による厳密計算に改めた。これは計算精度の変更であり、k・指標・検定の種類・成功の定義は変えていない。（コミットの時刻は作成者が設定できる値であるため、申請書の提出記録と合わせて示す。）以上の前後関係は推測ではなく、申請書の版と公開予定のリポジトリの履歴で確認した。
- 隠さず申告する。この目視（2026-08-11）以後、凍結 CSV と gold set を突き合わせる行為（＝ baseline の recall@k の算出）は行っておらず、停止規則が定める主解析実行まで一切行わない。
- ⑥ §9-3 の禁止事項に該当するか：該当するものとして扱う。本目視は、§9-3 の 4 番目「gold と baseline の突き合わせ（OT スコアの高低で gold 標的を眺める行為を含む）」の逐語の定義に当たる。Open Targets の合成スコアの高い順に並んだ上位 15 行に、gold 標的が含まれることを目で確かめたからである。§9-2 は Open Targets のスコア取得と非ゼロ件数の集計を許すが、gold との突き合わせを明示的に除いているため、本目視の弁明には用いない。申告 1 と同じく、境界の事例を有利な側に解釈せず、該当として扱う。

この扱いの帰結は次のとおりである。

1. §10-3 に逸脱として記録した（登録時点の逸脱は 2 件）。何を見たか——合成スコア上位 15 行を表示したこと、そこに gold 標的 4 件が含まれること、個々の順位は記録していないこと——と、以後の判断への影響の経路は §10-3 に書いた。
2. Methods に次の 1 文を書く：「主要評価指標（recall@k、k = 50 / 100）を事前に固定した後の 2026-08-11 に、Open Targets baseline の合成スコア上位 15 件に held-out 正例 4 件が含まれることを目視した（事前登録 §9-5 申告 2）。」

追記（2026-10-26）：Claude Code が、§7-5 ⑩ のスクリプトを書く際に、凍結 baseline の CSV（`eval/frozen/opentargets_baseline_26.06.csv`）の列の名前を確かめる目的で先頭の 3 行を表示し、見出しと合成スコアの上位 2 行（遺伝子の記号・疾患ごとの点数・合成点）を見た。この 2 行は、PI が 2026-08-11 に見た上位 15 行に含まれる。`gold_set.csv` は開いておらず、recall・順位の計算や正解リストとの突き合わせはしていない。本申告と同じ種類の行為としてここに併せて申告する。PI に新しい情報を与えていないため、§10-3 の逸脱の件数には加えない（PI の判断）。以後、baseline と層の出力のファイルは、列の名前と件数以外を画面に表示しない。

#### 申告 3：発現層・経路層の入力データを、非ゼロ見込み (d) を記入するために登録前に集計した（2026-10-09・10-16）

§6-3-1 は各層の「スコアが非ゼロになる遺伝子数の見込み」を登録前に記入することを求めており、その値は入力データを取得して数えなければ得られない。そのため次を行った（§9-4 の該当項目）。

- 行ったこと：GSE154659・GSE144136・HCOP・Reactome・UniProt・HGNC の取得、破損チェック、SHA-256 記録／核数・遺伝子数・試料構造（条件・時点・反復・バッチ・性別）の集計／試料ごとに全核を合算した擬似バルク行列の作成と、しきい値を通過した遺伝子の件数の集計／オーソログ対応・Reactome 収載・相互作用の有無による件数の集計。
- 表示したもの：上記の件数と試料構造の表のみ。遺伝子名として表示したのは、HCOP の多対多の例 5 件（OR9A2・LRP1・HOOK1・H2AB3・ANKRD19P。オーソログ対応表の内容であり発現データではない）と、細胞名の先頭 3 件（バーコード）。
- 行っていないこと：log fold-change・差分発現の統計量・発現の向きは一度も計算していない（2026-10-09 の集計時点では L3 の差分手法が決まっておらず、計算する手段が無かった）。遺伝子ごとの発現量・検出の有無を表示していない。GWAS は 2026-10-16 に取得したが MAGMA は実行しておらず、アンカー・遺伝子ごとの L2 スコアは未算出。`gold_set.csv` は開いていない。

- §9-3 の 6 項目との関係：recall@k の計算・ランキングの生成・cross-tissue の方向一致の確認・gold と baseline の突き合わせ・gold 標的の順位の参照・凍結時期の操作のいずれも行っていない。とくに方向一致は、両側の LFC を計算していないため原理的に確認できていない。以上から、本申告の行為は §9-3 に該当しないと判断し、§10-3 の逸脱には数えない。
- 文献層のコーパスの検索式を定めるため、Europe PMC で検索式のヒット件数だけを数えた（2026-10-21T11:50:13Z に案の検索式で 693 件、片頭痛・頭痛を足した確定版で 2026-10-21T11:57:48Z に 1,004 件。途中段階の件数を含む）。論文名・抄録・識別子は取得していない。件数は決定ログ（2026-10-21「コーパスの作り方」）に記録した。
- §9-2 との関係：§9-2 が許容する「細胞数・遺伝子数」の集計を、しきい値通過後の遺伝子数にまで広げた点で、§9-2 の文言をわずかに超える。§9-2 を事後に広げて「許容されていた」とは書かず、ここに申告する。
- 2026-10-25 の追加：主解析の疼痛側を GSE250152 に替えたため、同じ範囲の集計を GSE250152 についても行った（§9-4 の該当項目）。集計には解析スクリプト `pipeline/layer_L3_expression.R` の件数だけを数える型（`--count-only`）を用いた。この型は差分を計算する唯一の入口で止まり、DESeq2 を一度も呼ばないので、log fold-change・向き・点数は計算されない（合成データの検査で確かめた）。同じ型で GSE154659 を数え直し、2026-10-09 の別の手順の値（8,612）と一致した。表示したのは件数と、群ごとの性別の内訳だけである。

#### 申告 4：ヒトの疼痛側データの調査で、サブエージェントが入力データの結果の一部を目にした（2026-10-25）

発現層の疼痛側に使えるヒトのデータ（痛みあり／なしを比べたもの）を探すため、Claude Code が調査用のサブエージェント（LLM）に検索させた。サブエージェントは、検索結果の抄録やデータベースの要約に含まれていた結果の一部を目にした。

- 目にしたもの（サブエージェントの報告による分類。内容そのものは報告に転記されていない）：GSE250152 の GEO 要約（差のあった遺伝子の件数・3 遺伝子の名前・痛みとの相関）／Ray 2023 の抄録（性別ごとに上昇した遺伝子とシグナル経路）／Hall 2022 の Methods（差のあった遺伝子の件数・向き別の件数。遺伝子名なし）／Wang 2026 の抄録（後頭神経痛で減っていた神経細胞の亜型）、および比較に使わない文献の抄録と、参考の GEO 要約 3 件。
- PI と Claude Code が受け取ったのは、候補データセットの題名・組織・群と人数・公開の状態・利用条件と、上記の「何を目にしたか」の分類だけである。遺伝子名・件数・向きは受け取っていない。Claude Code が GSE250152 の GEO のページで確かめたのは、題名・生物種・試料数・論文の PubMed ID・公開日だけであり（要約は読んでいない）、ファイルからは §9-4 に記した項目だけを読んだ。
- サブエージェントが調査の過程で書いたメモには、上記の内容が含まれている可能性がある。PI と Claude Code は、このメモを評価が終わるまで開かない（開いた場合は申告する）。
- §9-3 の 6 項目との関係：ランキングの生成・recall@k・方向一致の確認・gold との突き合わせのいずれにも当たらない。ただし、主解析の入力にしたデータセットの結果の一部を、研究の道具（サブエージェント）が登録前に目にしたことは、§9-2 の「構造の知識」の範囲を超えるので、ここに申告する。§10-3 の逸脱には数えない（PI と Claude Code が結果の内容を知らないため）。

### 9-6. なぜこの線引きを置くか

事前登録を毀損するのは「構造の知識」ではなく「結果の知識」である。データの実在・形式・規模を確認せずに書いた計画は実行可能性が担保されず、「そのデータには batch key が無かった」「その疾患 ID は標的を返さなかった」という理由で登録後に大量の逸脱を生む。逸脱が多い事前登録は事前登録として機能しない。したがって本研究は §9-2 を積極的に実施したうえで登録し、§9-3 を厳格に禁じる。（詳細は添付文書①）

### 5-1. 既存データの申告

本研究は既存の公開データのみを用いる二次データ研究である。登録時点でデータは既に存在する。したがって「データを見ていない」という前提は成り立たず、どこまで見たかを申告することで事前登録の信頼性を担保する。詳細は §9（Existing data）に記載する。

新規のヒト被験者・患者からのデータ取得は一切行わない。個人識別情報を扱わない。
~~~~

## Research Design

### Study type

**選択**：`Simulation study`（Claude Code の推奨（既存データでモデル＝パイプラインの性能を評価する研究）。登録画面で PI が確認）

### Intention for causal interpretation

**選択**：`No causal relationship inferred`（Claude Code の推奨（因果は推論しない）。登録画面で PI が確認）

### Blinding of experimental treatments

**選択**：`No blinding is involved.`（Claude Code の推奨（盲検化は行えない。§4-2）。登録画面で PI が確認）

### Additional blinding during research or analysis

§4-2・§4-3。英語 6,205 字 ／ 日本語 2,555 字。

英語：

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

日本語：

~~~~text
### 4-2. 盲検化（Blinding）の申告

盲検化は行わない（行えない）。実施者は単独 PI（藤本晃嗣）1 名であり、パイプライン開発・評価実行・執筆をすべて担当する。

代替として、次の手続き的統制を置く。

- 主解析ランキングの凍結日を暦日で事前固定する（2026-11-14）。技術的理由に限り最大 3 営業日の遅延を許容し、結果や中間出力の見え方を理由とする延期・前倒しは行わない。
- gold に対する評価実行回数の上限を定める（段階ごとに 1 + 3 + 5 = 合計 9 回）。
- 凍結コードの SHA-256 による provenance を残す。
- 開発期間中に生成した全ランキング版のログ（out/ranking_versions.jsonl）を寄託する（§4-2-1）。
- 全レポート JSON（失敗実行分を含む）を寄託する。

統制の強制力には次の限界がある。

1. PI は gold 20 標的を記憶している（自らキュレーションしたため）。中間ランキング CSV を直接開けば、recall_at_k.py を一度も起動せずに recall@100 を概算できる。盲検の表示器（eval/mask_gold_in_dev.py。§4-2-1）は既定の閲覧経路を変えるにすぎず、PI によるファイルの直接の閲覧は物理的に防止できない。したがってこれは強制力のある盲検化ではない。
2. 版ログは「記録した版」しか示さない。記録せずに生成した版の不在は示せない。
3. したがって本研究の held-out の主張は「規則を明文化し、検証可能な痕跡を最大限残したうえでの自己申告」である。本研究について「盲検化された」「第三者に検証された」とは書かない。

#### 4-2-1. 版ログと盲検の表示器

次の 2 つのスクリプトを実装した。両スクリプトを凍結対象とし、SHA-256 を §10-1 に登録する。

- eval/log_ranking_version.py（版ログ）：ランキングを書く統合スクリプト（pipeline/combine_layers.py）が、ランキングを書くたびに自動で 1 行を追記する。記録の有無を人が左右する余地はない。freeze-target で「凍結日以前に作られた最大の版」を示し、現物と照合する（§7-7）。版ログ out/ranking_versions.jsonl は寄託する。
- eval/mask_gold_in_dev.py（盲検の表示器）：遺伝子名を 1 つも表示せず、件数と点の分布だけを表示する。正解を知らずに作れ、正解の順位について何も漏らさない。gold 20 標的の行だけを伏せて表示する方式は採らない。理由：伏せた行の位置そのものが正解の順位を教えてしまう（3 位と 17 位が伏せてあれば、そこに正解がいる）うえ、伏せる行を選ぶには開発期間中に gold_set.csv を読む必要があり、§7-6 の開発期間中の読み込み回数 0 と両立しないため。
- 両スクリプトのテスト 7 件（表示に遺伝子名が出ないこと、どの道具も gold_set.csv を開かないことを含む）はすべて合格している。

技術的な限界：PI によるファイルの直接の閲覧は物理的に防げない。盲検の表示器は強制力のある盲検化ではない（§4-2 の限界 1）。

### 4-3. 隔離（isolation）の設計：したことの全リスト

本研究は「混入がないこと」を証明しない。完全性の証明は原理的に不可能であるため、代わりに次の 3 つを約束する。

1. 遮断した識別子の全リストを公開する：eval/denylist_gold_sources.txt（18 文献 / 53 識別子。内訳 PMID 18 / PMCID 15 / DOI 20。プレプリント版 DOI 2 件を含む）。このファイルが唯一の正典であり、SHA-256 を凍結する。登録後に識別子を追加・削除しない。
2. 取得した文献の全マニフェストを寄託する：out/retrieved_manifest.jsonl（1 文献 1 レコード。識別子が取れなかった文献も identifier: null として source_url 付きで記録する）。報告値は「取得マニフェスト N 件と deny-list 53 識別子の積集合の件数と、一致した識別子の全リスト」である。0 件でも記載する。
3. gold 評価の実行回数の上限を事前に定め（1 + 3 + 5 = 9 回）、実行ログを全件公開する。

deny-list の 18 文献と gold の出典 14 件の関係（不整合ではない）：gold 構築記録の支持文献を重複排除すると 17 報であり、これに G20 の姉妹文献 1 報を加えた 18 文献が deny-list の対象である。一方 gold_set.csv の source_id 列のユニーク値は 14 件であり、これは 18 文献の部分集合（各標的に 1 件だけ代表として割り当てた主出典）である。置換検定の主ブロック（§7-4）は後者の 14 グループを用いる。

検証は機械的に検出可能な範囲に限定される。逸脱が判明した場合は全件を逸脱として報告し、ランキングを作り直さない。

隔離の原理的限界：LLM の事前学習コーパスからの隔離は原理的に不可能であり、本研究の held-out は「パイプライン構築コーパスからの隔離」に限定される。また、遮断できるのは指定した根拠論文だけであり、同じ所見を引用した総説・後続論文と、LLM がもともと持つ知識は残る。したがって遮断は根拠論文からの漏れを減らすが、防ぐものではない。本研究が測るのは「一次の根拠論文を除いても、残りの文献から既知の共有標的を回収できるか」であり、前向きの発見力ではない。比較対象の Open Targets の点数には、遮断を受けない論文の自動抽出（Europe PMC）由来の証拠が入っている（§7-5 ⑩ の感度分析で確かめる）。
~~~~

### Study design

§4-1・§4-4・§4-5・§4-6・§4-7・§4-8。英語 26,837 字 ／ 日本語 12,102 字。

英語：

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
- Comparisons of extraction performance between commercial cloud LLMs and locally run open-weight LLMs: clinical documents (Dorfner et al., Radiology 2024, 10.1148/radiol.241139 / Grothey et al., Commun Med 2025, 10.1038/s43856-025-00808-8 / Yoshihara et al., JMIR Form Res 2026, 10.2196/84974) and information extraction from the biomedical literature (Chen et al., Nat Commun 2025, 10.1038/s41467-025-56989-2). Not claimed as novel.
- Calibration of ranking methods with held-out known positives: leave-one-out, as used since ENDEAVOUR (Nat Biotechnol 2006, 10.1038/nbt1203). Not claimed as novel.
- Triangulation of multi-layer evidence: Lawlor, Tilling & Davey Smith (IJE 2016, 10.1093/ije/dyw314). Not claimed as novel.
- Pathway-level directional concordance between pain models × stress models: Descalzi et al. (Sci Signal 2017, 10.1126/scisignal.aaj1549). The concept and conclusions have already been reported. The only remaining difference is the unit of application. That is, in the primary analysis, it is the combination of taking, on the pain side, human peripheral nerve (surgically resected Morton's neuroma vs control nerve; GSE250152) and, on the psychiatric side, cerebral cortex snRNA-seq from human patients with MDD (GSE144136), and linking human peripheral and central tissue in the same pipeline (in the sensitivity analysis, the pain side is replaced by mouse dorsal root ganglion nerve-injury models, GSE154659 [SpNT / ScNT / Crush vs Naive], crossing species through HCOP 1-to-1 orthologs). In Descalzi et al., both the pain model and the stress model are mouse brain.

Differences from TargetBench 1.0 (a statement of fact, not a claim of novelty): in TargetBench 1.0, LLMs received no documents and directly output ranked targets in response to a standardized prompt. In this study, the LLM has no search capability and is restricted to extracting pre-specified types of primary findings from literature retrieved by a script; ranks and scores are computed by code as the number of supporting papers minus the number of refuting papers (§6-3-1). The source papers for the 20 held-out known shared targets are excluded at both the search and full-text retrieval stages, and the intersection between all retrieved documents and the exclusion list is reported (§4-2-4, §4-7). As in TargetBench 1.0, the comparator is a frozen Open Targets ranking; however, the targets of this study are those implicated in both chronic pain and depression/anxiety, and the number of held-out positives within the top 50 and top 100 is compared using an exact McNemar test (§7). Because the diseases, the choice of K, and the metrics differ, the numbers are not compared with those of TargetBench 1.0. The comparison with an LLM given no documents (§7-5 ⑪) and the comparison with a replaced extractor (§7-5 ⑫) are secondary analyses that perform, on this study's task, the kinds of comparison that LORE has already done, and are not claimed as novel.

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
- Freeze date of the primary-analysis ranking: 2026-11-14 (Fri)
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

Results of the run immediately before registration (⓪) (number of search terms, post-exclusion hit count [total across the 3 folders and breakdown], breakdown by class (a)/(b)/(c), SHA-256 of the output JSON, run date and time, result of the seal check ④): [to be filled in at the run immediately before registration]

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

日本語：

~~~~text
## 4. Design Plan（研究デザイン）

### 4-1. 研究の種類（Study type）

観察研究・計算研究（in silico の二次データ解析）であり、介入試験ではない。
ただし本研究における「介入」はパイプラインそのものであり、§6-3-1 で、証拠層の一覧と統合 weight を数値で列挙して構成 1 本を一意に定義する。理由：構成を変えて主解析に差し替えることを禁じるため。

### 4-4. 先行研究との関係（新規性を過大に主張しない）

次の要素はいずれも既に報告されており、本研究はこれらを新規と主張しない。

- マルチエージェント LLM による標的探索・創薬仮説生成：Co-Scientist（Nature 2026, 10.1038/s41586-026-10644-y）／Robin（Nature 2026, 10.1038/s41586-026-10652-y）／Biomni（10.1101/2025.05.30.656746）。新規と主張しない。
- 引用検証を行う文献エージェント：PaperQA2（10.48550/arXiv.2409.13740）。新規と主張しない。
- LLM ランキング × Open Targets を「上位 K 件での既知標的の回収」で比較するベンチマーク：TargetBench 1.0（Sci Rep 2026, 10.1038/s41598-026-47765-3／preprint 10.1101/2025.08.06.668866）。新規と主張しない。母集団規模（HGNC protein-coding ≒ 19,291）も本研究とほぼ同一である。
- LLM に文献から遺伝子–疾患の所見を抜き出させて遺伝子を順位づけ、既知の正例で評価する方式と、資料を与えない LLM への直接の質問との比較：LORE（Li ら, Brief Bioinform 2025, 10.1093/bib/bbaf070。遺伝子–疾患の病原性。抜き出し係を小さいオープンウェイトのモデルに替えても成績がほぼ同じだったことも報告）。文献から取得した根拠だけで全遺伝子を採点する方式（創薬標的）：R2E（Patel ら, ACL 2025, 10.18653/v1/2025.acl-long.167）。新規と主張しない。
- 商用のクラウド LLM と手元で動かすオープンウェイト LLM の抽出性能の比較：臨床文書（Dorfner ら, Radiology 2024, 10.1148/radiol.241139／Grothey ら, Commun Med 2025, 10.1038/s43856-025-00808-8／Yoshihara ら, JMIR Form Res 2026, 10.2196/84974）と生物医学文献の情報抽出（Chen ら, Nat Commun 2025, 10.1038/s41467-025-56989-2）。新規と主張しない。
- held-out 既知正例による順位法の較正：ENDEAVOUR（Nat Biotechnol 2006, 10.1038/nbt1203）以来の leave-one-out。新規と主張しない。
- 多層証拠の triangulation：Lawlor, Tilling & Davey Smith（IJE 2016, 10.1093/ije/dyw314）。新規と主張しない。
- 疼痛モデル×ストレスモデル間の経路レベルの方向一致：Descalzi et al.（Sci Signal 2017, 10.1126/scisignal.aaj1549）。概念・結論は既出である。残る差分は適用単位のみである。すなわち、主解析では疼痛側をヒトの末梢神経（モートン神経腫の手術検体 vs 対照神経。GSE250152）、精神側をヒト MDD 患者の大脳皮質 snRNA-seq（GSE144136）とし、ヒトの末梢組織と中枢組織を同一パイプラインで結ぶ組合せである（感度分析では疼痛側をマウス後根神経節の神経損傷モデル GSE154659〔SpNT / ScNT / Crush vs Naive〕に替え、HCOP 1 対 1 オルソログで種をまたぐ）。Descalzi らは疼痛モデルとストレスモデルの双方がマウスの脳である。

TargetBench 1.0 との違い（事実の記述であり、新規性の主張ではない）：TargetBench 1.0 では LLM は資料を与えられず、定型の質問に対して標的の順位を直接出力した。本研究の LLM は検索手段を持たず、スクリプトが取得した文献から型を限定した一次所見を抜き出す役割に限られ、順位と点数はコードが支持論文数から反証論文数を引いて計算する（§6-3-1）。評価に用いる既知の共有標的 20 件の根拠論文は検索段と全文取得段の両方で遮断し、取得したすべての文献と遮断リストとの積集合を報告する（§4-2-4・§4-7）。比較対象は TargetBench 1.0 と同じく凍結した Open Targets の順位であるが、本研究の対象は慢性疼痛と抑うつ・不安の両方に関与する標的であり、上位 50 件・100 件に含まれる正例の数を McNemar の正確検定で比べる（§7）。疾患・K の決め方・指標が違うため、TargetBench 1.0 の数値とは比べない。資料を与えない LLM との比較（§7-5 ⑪）と、抜き出し係を替えた比較（§7-5 ⑫）は、LORE が既に行った種類の比較を本研究の課題で行う副次解析であり、新規と主張しない。

本節と §4-5 に挙げた文献の DOI・著者・誌名・年は、登録前に CrossRef（arXiv の文献は arXiv、データセットは GEO）で原典と照合した。

したがって本研究が主張する増分は次の 2 点に限られる。

1. 統制条件：ランキングを 1 本も生成する前に公開登録された解析計画、検索段・全文取得段での deny-list 遮断と取得マニフェストによる根拠文献の隔離、厳密（exact）検定、停止規則、全ランキングの無条件寄託。
2. 適用領域：疼痛×精神の併存ペアを、末梢組織（疼痛側：主解析はヒト末梢神経のモートン神経腫、感度分析はマウス後根神経節の神経損傷モデル）と中枢組織（精神側：ヒト MDD 患者の大脳皮質）にまたがって評価すること（後根神経節で痛みあり／なしを比べたヒトのデータと脊髄後角データは主解析に用いない。§5-2 の限界の記述）。

Description（§2-1・§2-2）の増分 (i)・(ii) は、本節の増分 1・2 の要約である。字数の制約から、増分 1 に含まれる「全ランキングの無条件寄託」（§10-7）を Description では明示していないが、これは意図した省略であり、Description で増分の範囲を広げたものではない。増分の範囲を定める正文は本節の上記 2 点である。

"novel" / "first" / "the first citation-verified …" といった表現は用いない。

### 4-5. 背景の最新文献（登録時点の参照）

- Vitali E et al. Int J Mol Sci 2025;26(19):9382, 10.3390/ijms26199382 — MDD と併存疾患に共有される低グレード炎症のナラティブレビュー
- Sedda S et al. Biomedicines 2025;13(2):503, 10.3390/biomedicines13020503 — 線維筋痛症×うつ病×自己免疫疾患の共有炎症経路（PRISMA 準拠 SR）
- Chawla A, Turecki G et al. Nat Genet 2025;57(8):1890-1904, 10.1038/s41588-025-02249-4 — MDD の snATAC-seq（GEO GSE246443、dlPFC BA9）。エピゲノム層の候補リソース
- Maitra M et al. Nat Commun 2023;14:2912, 10.1038/s41467-023-38530-5 — GSE213982、女性 38 名（MDD 20・対照 18）dlPFC。現行の GSE144136（Nagy 2020, 男性のみ）の性別偏りを補いうる候補

本節に挙げたデータセット（GSE246443・GSE213982）は、主解析の証拠層には含めない。精神側の単一核データは §5-2 のとおり GSE144136 と定めており、§6-3 は登録後の層の追加・削除・分割・統合を禁じている。これらを用いた追加解析はすべて探索的であり、確認的仮説の判定には一切用いない。

### 4-6. 実施期間・環境

- 実施期間：2026-09-01 〜 2026-12-01（固定 3 か月・延長不可）
- 主解析ランキングの凍結日：2026-11-14（金）
- 計算環境：ローカル GPU ワークステーション（RTX 5090 / Ubuntu 24.04）＋ Modal（バースト）

### 4-7. 汚染監査（contamination audit）

監査の定義と除外設定を事前に登録する。理由：報告値は除外設定によって変わるため、定義を登録しなければ報告値を事後に有利な側へ動かせる余地が残る。

事前に固定する内容は次のとおりである。

- スクリプト：eval/audit_gold_contamination.py（標準ライブラリのみ。SHA-256 は §10-1）。
- 検索語：gold 公式シンボル 20 ＋ 別名 ＋ deny-list 識別子 53。別名は監査スクリプトに固定した 2 つの一覧の和である。1 つは内蔵の一覧（19 件。gold の記号に対応するものだけを使う）、もう 1 つは EXTRA_ALIASES（文献で広く使われる旧名・慣用名。gold 20 標的に対して手で確認したもの）である。出力の provenance に別名の取得元と理由を記録する。HGNC の一般別名表は gold 20 標的に対して 50 件あるが、他の意味と衝突する短い語（例は封印ファイル X01）が多いため、監査の検索語には加えない。検索語の語数は、登録直前の実行（⓪）の結果として本節の末尾に記載する。
- 語境界：Python の \b は日本語文中で誤動作するため使用せず、ASCII 英数字と _ に限定した先読み／後読みで実装する。日本語の文中で記号の直後に助詞などが続く場合は検出し、記号を部分文字列として含む別の遺伝子記号は検出しない（具体例は封印ファイル X02）。
- 出力：`<out>.json`（provenance＋全ヒット）と `<out>.txt`（人間可読・前後 ±120 文字の文脈付き）。provenance に gold・deny-list・監査スクリプト自身の SHA-256、実行日時、検索語全リスト、除外設定を記録する。
- 終了コード：0 = ヒット 0 件／1 = ヒットあり／2 = 入力不備。
- 実行タイミング（計 3 回・事前固定）：⓪ 登録直前に 1 回（結果を本節に記載する）、① 主解析ランキング CSV の凍結時（2026-11-14）、② recall_at_k.py 実行の直前。解析フェーズでの実行は ①② の 2 回であり、⓪ はそれとは別の登録手続き上の実行である。
- 監査対象：パイプライン側リポジトリ、エージェント用フォルダ、エージェントの出力フォルダの 3 つ（下記の固定コマンド）。eval/ は既定で除外する（評価系が gold を参照するのは当然のため）。
- 報告値の定義：「除外後ヒット件数」（下記の除外を適用した後の件数）。3 つのフォルダを 3 回に分けて監査するため、報告値は 3 回の除外後ヒット件数の合計とし、内訳も報告する。除外前の総件数は参考値としてレポート JSON に残るが、Methods・Abstract で言及する数値は除外後の値に統一する。
- 0 件でも報告する：①②の両回の JSON・TXT を全件 OSF に添付し、Methods に「監査を実施した事実・除外後ヒット件数・ヒットの分類結果」を記載する。ヒット 0 件でも報告する。
- 既知の限界：現行の PMID_RE = (?<!\d)\d{7,8}(?!\d) は 7 桁未満の古い PMID を検出しない。現行 deny-list の PMID 18 件はすべて 8 桁であるため実害はないが、将来 deny-list に古い文献を追加した場合は静かに取りこぼす。この限界を仕様として登録する。

除外する対象と理由（構造上必ずヒットするもの）：

- 事前登録文書そのもの（`preregistration/**`。封印ファイルを含み、gold 20 シンボルと deny-list 53 識別子を正当に列挙する）
- universe 全件のランキング CSV・baseline CSV（§6-3 が全件出力を義務づけるため、gold 20 標的を構造上必ず含む）
- deny-list ファイルと gold ファイル自体
- 取得マニフェストと遮断ログ（専用の突合スクリプトで正規化つき照合を行う対象）
- `.git/**`
- 文献由来のファイル：L1 のコーパス corpus_records.jsonl・全文 `fulltext/**` とその索引・読む順番の表・選別表・主張表、3 層の出力 out/layer_L*、weight 感度分析のランキング `out/sensitivity/**`、評価レポート out/recall_report.json、試走の出力（喘息×アトピーの文献）

文献由来のファイルを除外する理由：疼痛と精神の文献には正解の遺伝子名が当然、数千回現れ、層の出力とランキングは母集団の全遺伝子を含む。名前の文字列一致では「文献に遺伝子名が出た」ことと「正解のリストが手順に漏れた」ことを区別できず、監査は必ず「ヒットあり」になって意味を失う。本監査が見張るのは後者である。

代わりに、文献由来のファイルは次の機械的検査①〜③で確かめる（結果はすべて OSF に添付する）。

① pipeline/retrieval_gate.py verify-corpus：コーパスの全件が検問所の証印を持ち、全レコードの識別子を遮断リストと照合し直して 0 件であること（1 件でもあれば終了コード 4。解析を進めない）。
② eval/verify_manifest_vs_denylist.py：全文取得の記録と遮断リストの突合（§4-3 の約束 2）。
③ pipeline/layer_L1_literature.py score：コーパス・読む順番・全文の索引・本文が、エージェントの書き込めない場所に封印した写しと 1 バイトも違わないこと。

名前の監査の対象は、文献から来ない場所（コード・設定・Claude Science への指示文・エージェント用フォルダ・エージェントの報告文）に絞る。エージェントには、遺伝子名を選別表と主張表の中にだけ書き、報告文には書かないよう指示する。したがって、報告文に正解の遺伝子名が現れたら、それ自体を (c) の候補として扱う。

除外内容はスクリプトがレポート JSON に記録するため、第三者が除外の妥当性を検証できる。

分類手順（除外後ヒットの全件について、この順に判定する）：(b) 偶発的な文字列一致（遺伝子・文献識別子として用いられていない）→ (a) 正当な言及（パイプラインの入力にならないファイルで評価設計を論じている）→ (c) 真の混入（gold 標的名・別名・deny-list 識別子が、パイプラインの入力・中間生成物・プロンプトに現れている）。文献由来のファイルは上の除外の対象であり、そこに遮断リストの識別子が現れるかは機械的検査①②で判定する。判定は 1 件ごとに「ヒット語／ファイルパス／分類／判定根拠 1 文」を一覧にして OSF に添付する。判定者は PI 単独である。

「ヒット＝汚染」ではない。G08・G19・G15・G11・G02・G09 等の記号・別名は一般語・他語の部分文字列と衝突しやすく、スクリプトはこれらを risk=high として印付けする。本監査は文字列一致に基づく事後検知であり、汚染が無いことを証明するものではない（記載外の呼称・削除済み中間ファイル・LLM 事前学習コーパスは走査できない。§4-3）。(c) が 1 件でもあれば逸脱として記録し、影響範囲を Discussion に記述する。監査結果を見てランキングを作り直すことはしない。

(c) が 0 件だった場合に Methods へ書く文言（事前固定・逐語）：結果の向きで表現を変えないため、次の文をそのまま記載する。

「汚染監査（audit_gold_contamination.py、§4-7 の固定コマンド）を凍結時と評価直前の 2 回実施した。除外後ヒットは各 n 件であり、全件を人手で分類した結果、分類 (c)（真の混入）は 0 件であった。なお、登録直前にも同一のコマンドで 1 回実施しており、その結果は事前登録文書 §4-7 に記載した（解析フェーズでの実行は上記 2 回であり、登録直前の 1 回はそれとは別の登録手続き上の実行である）。ただし本監査は文字列一致に基づく事後検知であり、汚染が無いことを証明するものではない（記載外の呼称・削除済み中間ファイル・LLM 事前学習コーパスは走査できない。§4-3）。」

(c) が 1 件以上だった場合は、上記の「0 件であった」を実件数に置き換えたうえで、§10-3 の逸脱記録と Discussion での影響評価を必ず併記する。

固定コマンド：監査スクリプトは 1 回に 1 つのフォルダしか見ないため、3 つのフォルダ（①パイプライン側リポジトリ、②エージェント用フォルダ、③エージェントの出力フォルダ）を 3 回に分けて監査する。実行場所は GPU ワークステーション、作業フォルダはリポジトリ（R=/mnt/ssd_models/claude-science/repo/pain-psychiatry-target-nomination）である。`<段階>` は 0prereg（⓪ 登録直前）／1freeze（① 凍結時）／2preeval（② 評価直前）のいずれかである。実行の前に、Claude Science に貼った指示文を /home/fujimoto/claude-science-agent-out/_instructions/ に写す（指示文を監査対象に含めるため）。⓪のときに限り、④として清書した登録文を 1 つのフォルダに置いて同じスクリプトで監査し、封印を確認する。期待値はヒット 0（正解標的の名前・別名・遮断リストの識別子が 1 つも残っていないこと）である。

```
COMMON="--max-bytes 20971520 --max-hits 5000"
# ① repo（コード・設定・層とランキングの出力。eval/ は既定で除外）
python eval/audit_gold_contamination.py "$R" --out out/contamination_audit_<段階>_repo.json $COMMON \
  --exclude 'preregistration/**' --exclude '.git/**' --exclude 'out/contamination_audit*' \
  --exclude 'out/pipeline_ranking.csv' --exclude 'out/sensitivity/**' --exclude 'out/layer_L*' \
  --exclude 'out/cooccurrence_baseline.csv' --exclude 'out/recall_report.json'
# ② エージェント用フォルダ（検問所・取得規約・照合の道具。遮断リストの写しは eval/ の下なので既定で除外）
python eval/audit_gold_contamination.py /home/fujimoto/claude-science-agent-view \
  --out out/contamination_audit_<段階>_view.json $COMMON --exclude 'eval/denylist_gold_sources.txt'
# ③ エージェントの出力フォルダ（文献由来のファイルを除き、報告文・指示文の写し・その他を見る）
python eval/audit_gold_contamination.py /home/fujimoto/claude-science-agent-out \
  --out out/contamination_audit_<段階>_agentout.json $COMMON \
  --exclude 'main/corpus_records.jsonl' --exclude 'main/fulltext/**' --exclude 'main/fulltext_index.jsonl' \
  --exclude 'main/L1_reading_order.csv' --exclude 'main/L1_corpus_snapshot.json' \
  --exclude 'main/L1_screening.csv' --exclude 'main/L1_claims.csv' \
  --exclude 'main/denylist_blocks.jsonl' --exclude 'main/retrieved_manifest.jsonl' --exclude 'pilot_decoy/**'
# ④（⓪のときだけ）清書した登録文の封印の確認：清書版を 1 つのフォルダに置いて監査する。期待値はヒット 0（正解標的の名前・別名・
#    遮断リストの識別子が 1 つも残っていない）。⓪ と同じ 1 回の中で行い、gold_set.csv を読む回数を増やさない（§7-6 の例外の範囲）
python eval/audit_gold_contamination.py <清書版を置いたフォルダ> --out out/contamination_audit_0prereg_registrationtext.json $COMMON
# 文献由来のファイルの機械的検査（§4-7 の①②。③は layer_L1_literature.py score の中で行われる）
python pipeline/retrieval_gate.py --out-dir /home/fujimoto/claude-science-agent-out/main verify-corpus
python eval/verify_manifest_vs_denylist.py --manifest /home/fujimoto/claude-science-agent-out/main/retrieved_manifest.jsonl \
  --denylist eval/denylist_gold_sources.txt --out out/manifest_verification_<段階>.json
```

out/contamination_audit* の除外は、前の段階の監査結果（ヒットの前後の文脈を含む）が次の段階で再びヒットしないようにするためである。

⓪における gold_set.csv の読み込み：監査スクリプトは検索語を作るために gold_set.csv を読み込むため、⓪（登録直前）は開発期間中の読み込みになる。⓪の 1 回だけは読み込むが、recall@k・順位・スコアは計算せず、評価の実行回数には含めない（§7-6 の例外）。④の封印確認は⓪と同じ 1 回の中で行い、gold_set.csv を読む回数を増やさない。①（凍結時）と②（評価直前）は開発期間の後に行う。

過去に試行した監査の値（38 件・116 件）は、いずれも除外を適用していない旧条件での値であり、本登録の報告値とは比較できない。確定値として扱わない。

登録直前の実行（⓪）の結果（検索語の語数、除外後ヒット件数〔3 つのフォルダの合計と内訳〕、分類 (a)/(b)/(c) の内訳、出力 JSON の SHA-256、実行日時、④の封印確認の結果）：〔登録直前の実行で記入〕

### 4-8. 文献コーパスからの抽出基準（extraction criteria）

文献コーパスからの抽出基準を事前登録する。理由：文献コーパスからの抽出は、ランキング＝介入を生む最上流の工程であり、何を証拠として採択し何を捨てるかを事前に規定しなければ、実施期間中に自由に決められてしまうため。

抽出基準は次の 5 項目と補足規定 6〜9 である（逐語）。同じ内容を §6-3-1 の文献層（L1）の (c) 欄の続きにも記載しており、両者は同一である。

1. 対象種：ヒト＋げっ歯類。重み付けは行わない（どちらの種の所見も 1 件 = 1 件）。種は記録し、種別の内訳を探索的に報告する。
2. 方向性の要件：疼痛側・精神側の両方への関与を要求するが、増減の向きの一致は要求しない。向きが報告されている場合は記録し、探索的に報告する。
3. 採択するエビデンス型：介入実験（ノックアウト・薬理学的遮断・過剰発現等）と観察的関連を採択する。in silico 予測は除外する。
4. 除外する主張の型：①総説での二次的言及のみ（一次データを持たない） ②撤回論文 ③本文にアクセスできない文献（抄録のみでは検証できない）。
5. critic による負例収集：当該遺伝子の両側性を明示的に否定する一次所見（例：ノックアウトで片側のみ表現型変化なし／効果が再現しなかったとの一次報告）を 1 件 = −1 とする。「言及がない」ことは負例にしない。

上記 5 項目は生物学・実装上の原理のみで決定しており、gold 20 標的のどれが各基準を満たすかは参照していない。

補足規定（試走で 5 項目だけでは一意に決まらなかった 4 点を、登録前に文言で固定したもの）：

6. 主張の定義（基準 2・3 の補足）：「主張」とは、著者がその遺伝子（または遺伝子産物）自体を操作または測定の対象とし、その結果に基づいて当該側の病態への関与を述べた一次所見をいう。測定項目として読み出しただけで、著者が関与を論じていない遺伝子は、主張に数えない。
7. 負例の範囲（基準 5 の補足）：負例は、その遺伝子の当該側への関与を確かめるよう計画された実験・解析で、関与が否定された（効果なし・再現されず）一次所見に限る。補完実験の中での「変化なし」（外から与えた状態での欠損など）、発現が変化しなかったこと、別の目的の研究での帰無結果は、負例にしない。
8. 既報の再掲（基準 4① の補足）：一次データの有無は所見ごとに判定する。同じ論文の中でも、その論文で新たに行った解析・実験の所見は数え、既報の引用・要約（要約表を含む）は数えない。
9. 両側の範囲（基準 2 の補足）：疼痛側＝慢性疼痛（片頭痛などの頭痛性疾患を含む。ヒトは診断または尺度、げっ歯類は疼痛様行動の検査）。精神側＝うつ病・不安症（ヒトは診断または尺度、げっ歯類はうつ様・不安様行動の検査）。ストレス曝露だけ・睡眠障害だけ・「併存症全般」など、どちらの側にも特定できない上位概念は、その側として数えない。

補足 6〜9 も 1〜5 と同じく生物学・手続きの原則のみで決定し、正解リストの標的が各規定でどう扱われるかは参照していない。補足 6〜9 は、無関係な疾患ペア（喘息×アトピー性皮膚炎）での 10 報の試走で、当てはめに迷う具体例が出たために置いた。とくに補足 6 は、測定しただけの遺伝子を数えると点が付く遺伝子が 3〜5 倍に増え、どの論文でも測る定番の遺伝子が機械的に点を得ることが試走で分かったため、文献層を「検証済みの主張」に限り生の言及数を使わないとした方針（基準 1〜5）と整合させたものである。

L1 のコーパスの作り方（検索式・選別・読む範囲と順番）と点の付け方の補足は、§6-3-1 に逐語で記載する。

登録後に抽出基準を変更した場合は、§10-3 の逸脱として記録する。
~~~~

### Randomization

新しく書いた短い文。

英語：

~~~~text
Not applicable. Because this study does not assign interventions, no random assignment is performed. Ties are ordered not by random numbers but by SHA-256 with a fixed salt (§7-2), and the permutation test uses complete enumeration without random numbers (§7-4). Random numbers are used only for the bootstrap of the effect size, with a fixed seed (§7-3).
~~~~

日本語：

~~~~text
該当しない。介入を割り付ける研究ではないため、無作為割付は行わない。同点の並べ替えは乱数ではなく固定 salt 付きの SHA-256 で決め（§7-2）、置換検定は全数列挙で乱数を使わない（§7-4）。乱数を使うのは効果量のブートストラップだけで、種は固定した（§7-3）。
~~~~

## Sampling

### Data collection procedures

§5-2。英語 6,926 字 ／ 日本語 3,469 字。

英語：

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

The following pain-side data, initially considered as candidates, are not used for the expression layer: GSE59739 (Usoskin, mouse DRG) / GSE103892 (Sathyamurthy, mouse spinal cord) / GSE103840 (Häring, mouse spinal dorsal horn) / Tavares-Ferreira human DRG processed version / CELLxGENE human DRG .h5ad. All of these are atlases of healthy individuals with no comparison between injury and control, so an LFC cannot be computed. Human pain-side data were searched again on 2026-10-25 (GEO, PubMed / Europe PMC, SPARC / Pennsieve, CELLxGENE, ArrayExpress; dbGaP and EGA could not be searched exhaustively). No public data comparing dorsal root ganglia with and without pain were found; the only comparable public human data were the peripheral-nerve data GSE250152. Dorsal root ganglion data with and without pain (Ray 2023, dbGaP phs001158) require an access application, so they are used only in a secondary analysis that is conditional on approval (§7-5). The CELLxGENE human DRG .h5ad was retrieved and analyzed before registration and, because it was judged in §9-5 Declaration 1 ⑥ to fall under §9-3, it is also excluded from the primary-analysis inputs on that ground, separately from the reason above (§9-5 Declaration 1 ⑥, §10-3).

Limitation (pain-side tissue and sex; species difference in the sensitivity analysis): in the primary analysis, both sides of the expression layer are human (pain side = peripheral nerve GSE250152; psychiatric side = cerebral cortex GSE144136). The following limitations will be stated explicitly in the Methods and the Discussion regardless of the direction of the results.

- The pain-side tissue is peripheral nerve, not dorsal root ganglion (where the neuronal cell bodies are). Bulk peripheral nerve contains axons, Schwann cells, fibroblasts, immune cells and so on, and does not contain expression from neuronal cell bodies. The difference in tissue is addressed by evaluating the direction of change on the two sides (cross-tissue concordance).
- Morton's neuroma is a focal lesion of a digital nerve of the foot and need not represent chronic pain in general. The control nerves are a mix of sites (digital, motor and sensory nerves).
- Group and sex are strongly imbalanced (neuroma 18/22 female; control nerves 4/11 female). Sex is included as a covariate (§6-3-1), but the disease group has only 4 males and no sex-by-group interaction is estimated. The psychiatric side is all male, so the sex composition of the two sides does not match.
- The species limitation arises only in the sensitivity analysis (pain side = mouse dorsal root ganglion, GSE154659). Comparing across species requires mapping genes through human–mouse orthologs (HCOP 1-to-1 correspondences only); genes without a correspondence or with one-to-many correspondences drop out of the evaluation (the sensitivity analysis can evaluate 44.6% of the universe = 8,612 genes; genes belonging to gene families are structurally 0), and changes in the mouse are not guaranteed to match changes in humans. The primary analysis (human with human) needs no such mapping and can evaluate 71.6% of the universe (13,827 genes) (§6-3-1).
- In (b) of §6-3-1 (1), the species is stated for each layer input.
~~~~

日本語：

~~~~text
## 5. Sampling Plan / データ源

### 5-2. データ源の一覧

各データ源について、データ源・種・版と凍結状態を区分ごとに記す。

- 文献コーパス（L1）
  - データ源：Europe PMC（検索 API・全文 XML。オープンアクセス・PubMed 収載・英語・総説除外。§6-3-1「L1 のコーパスの作り方」）
  - 種：—（ヒト＋げっ歯類の文献）
  - 版・凍結状態：スナップショット取得日は登録後のコーパス構築時に確定し、凍結記録に記載する。以後追加取得しない。deny-list を通過し pipeline/retrieval_gate.py 経由で取り込んだ文献のみを用いる（§4-2-4）。
- baseline（本命）
  - データ源：Open Targets Platform
  - 種：ヒト
  - 版・凍結状態：dataVersion 26.06 / apiVersion 26.6.3 で 2026-08-11T03:22:43Z に凍結済。eval/frozen/opentargets_baseline_26.06.csv。主解析では再取得しない。
- 母集団
  - データ源：HGNC complete set
  - 種：ヒト
  - 版・凍結状態：Approved × protein-coding。eval/universe_protein_coding.txt（N = 19,299）として凍結済（SHA-256 は §10-1）。
- baseline（知名度対照）
  - データ源：NCBI gene2pubmed ＋ PubMed クエリ
  - 種：—（Gene ID ベース。集計対象は母集団＝ヒト protein-coding gene）
  - 版・凍結状態：gene2pubmed は 2026-10-22T01:29:39Z に取得済（取得記録と SHA-256 は §9-4・§10-1）。PubMed クエリは凍結日に 1 回だけ実行する（§6-4・§7-7）。
- 経路・相互作用（L2）
  - データ源：Reactome 第 97 版／UniProt 2026_03（ヒト reviewed の相互作用欄）／HGNC complete set（ID 対応づけ用）
  - 種：ヒト
  - 版・凍結状態：2026-10-16 取得。SHA-256 は §6-3-1「L2 の入力」。
- 追加確認（層ではない）
  - データ源：ChEMBL／ClinVar
  - 種：—
  - 版・凍結状態：further checks であり、スコアに入れない。
- 疼痛側 bulk（L3・主解析）
  - データ源：GSE250152（Sandy-Hindmarch 2025 Pain, DOI 10.1097/j.pain.0000000000003472, PMID 39588776。ヒト末梢神経の bulk RNA-seq：モートン神経腫の手術検体 22 例〔女 18・男 4〕と対照神経 11 例〔女 4・男 7。足趾・運動・感覚神経が混在〕）
  - 種：ヒト
  - 版・凍結状態：2026-10-25 取得。SHA-256 は §6-3-1「L3 の入力」。
- 疼痛側 単一核（L3・感度分析）
  - データ源：GSE154659（Renthal 2020, DRG・神経損傷モデル SpNT / ScNT / Crush と Naive）
  - 種：マウス
  - 版・凍結状態：2026-10-09 取得。SHA-256 は §6-3-1「L3 の入力」。
- 精神側 単一核（L3）
  - データ源：GSE144136（Nagy 2020, dlPFC・MDD 17 / 対照 17・全例男性）
  - 種：ヒト
  - 版・凍結状態：2026-10-09 取得。解析上の反復単位はバッチ 6 対 6（§6-3-1）。追加候補（GSE213982 等）は探索的に扱う。
- オーソログ（L3・感度分析のみ）
  - データ源：HCOP ヒト–マウス 15 列
  - 種：—
  - 版・凍結状態：2026-10-09 取得。1 対 1 対応のみを用いる（§6-3-1）。
- 遺伝子 ID の対応づけ（L3・主解析）
  - データ源：HGNC complete set（L2 と同じファイル）
  - 種：ヒト
  - 版・凍結状態：2026-10-16 取得。疼痛側の Ensembl 遺伝子 ID を公式記号に対応づける（§6-3-1）。
- GWAS
  - データ源：Johnston 2019 疼痛 GWAS／Howard 2019 MDD GWAS 23andMe 除外版（PGC 公開）
  - 種：ヒト
  - 版・凍結状態：23andMe 込版は DTA 必須のため用いない（取得日時と SHA-256 は §6-3-1「L2 の入力」）。

当初候補とした次の疼痛側データは発現層に用いない：GSE59739（Usoskin, マウス DRG）／GSE103892（Sathyamurthy, マウス脊髄）／GSE103840（Häring, マウス脊髄後角）／Tavares-Ferreira ヒト DRG 処理済版／CELLxGENE ヒト DRG .h5ad。いずれも健常個体のアトラスで損傷と対照の比較が無く、LFC を算出できないためである。ヒトの疼痛側データは 2026-10-25 に改めて調べた（GEO・PubMed／Europe PMC・SPARC／Pennsieve・CELLxGENE・ArrayExpress。dbGaP と EGA は網羅的には検索できていない）。後根神経節で痛みあり／なしを比べた公開データは見つからず、比べられるヒトの公開データは末梢神経の GSE250152 だけだった。後根神経節で痛みあり／なしを比べたデータ（Ray 2023, dbGaP phs001158）は利用申請が要るため、承認された場合に限る副次解析とする（§7-5）。CELLxGENE ヒト DRG .h5ad は登録前に取得・解析済であり、§9-5 申告 1 ⑥ で §9-3 に該当すると判断したため、この理由とは別にも主解析入力から除外している（§9-5 申告 1 ⑥・§10-3）。

限界（疼痛側の組織・性別、感度分析での種の違い）：主解析の発現層は両側ともヒトである（疼痛側＝末梢神経 GSE250152、精神側＝大脳皮質 GSE144136）。以下の限界は、結果の向きにかかわらず Methods と Discussion に明記する。

- 疼痛側の組織は末梢神経であり、後根神経節（神経細胞の細胞体がある所）ではない。末梢神経の bulk には軸索・シュワン細胞・線維芽細胞・免疫細胞などが混ざり、神経細胞の細胞体での発現は含まれない。組織が異なることには、両側の変化の向きの一致で評価すること（cross-tissue）で対処する。
- モートン神経腫は足の趾神経の局所の病変であり、慢性疼痛一般を代表するとは限らない。対照神経は部位（足趾・運動・感覚神経）が混在する。
- 群と性別が大きく偏る（神経腫 女 18／22、対照神経 女 4／11）。性別を共変量に入れる（§6-3-1）が、病態群の男性は 4 例と少なく、性別と群の交互作用は推定しない。精神側は全例男性であり、両側の性別の構成は一致しない。
- 種の違いの限界は、感度分析（疼痛側＝マウス後根神経節 GSE154659）でだけ生じる。種をまたぐ比較では、ヒト–マウスのオーソログ（HCOP の 1 対 1 対応のみ）で遺伝子を対応づける必要があり、対応が付かない遺伝子・一対多の対応の遺伝子は評価から落ち（感度分析で評価できるのは母集団の 44.6%＝8,612 遺伝子。遺伝子ファミリーに属する遺伝子は構造的に 0）、マウスでの変化がヒトでの変化と同じとは限らない。主解析（ヒト同士）ではこの対応づけは要らず、評価できるのは母集団の 71.6%（13,827 遺伝子）である（§6-3-1）。
- §6-3-1 (1) の (b) には、層の入力ごとに種を記載した。
~~~~

### Sample size

新しく書いた短い文。

英語：

~~~~text
20 held-out positive targets (§5-3, §6-2). The evaluation universe is the 19,299 HGNC protein-coding genes (§6-5).
~~~~

日本語：

~~~~text
held-out 正例 20 標的（§5-3・§6-2）。評価の母集団は HGNC の protein-coding 19,299 遺伝子（§6-5）。
~~~~

### Sample size rationale

§5-3。英語 4,220 字 ／ 日本語 1,801 字。

英語：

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

日本語：

~~~~text
### 5-3. 標本サイズ（＝ held-out 正例の件数）と、それが決める検出力

サンプルサイズは事後に増やせない。held-out 正例は 20 標的であり、これは検定の離散性から検出可能な効果量に硬い下限を与える。

- McNemar の離散性：discordant pair が 5 組未満（b + c ≤ 4）の場合、いかなる配置でも片側 p < 0.05 に到達しない。
- 置換検定の離散性：有効ブロック数 B_eff ≤ 4 では原理的に p < 0.05 に到達しない（達成可能な最小 p ≒ 2^−B_eff）。
- 同時棄却の要求：成功は k=50 と k=100 の両方での棄却を要求するため、同時検出力は単一 k の検出力より低い。

参考：単一 k・独立仮定（保守的）での片側検出力。自手法 recall と OT recall の組ごとに「片側・G=20／片側・13 クラスタ」の順に示す。

- 自手法 0.60、OT 0.30：0.46／0.27
- 自手法 0.70、OT 0.30：0.72／0.47
- 自手法 0.80、OT 0.30：0.91／0.69
- 自手法 0.60、OT 0.20：0.73／0.48
- 自手法 0.90、OT 0.30：0.99／0.89

この一覧は下の同時検出力の一覧と同じ 5 シナリオを扱う。「片側・G=20」の値は下の一覧の「単一 k」の値と一致する。

成功基準（k=50 かつ k=100 の同時棄却）に対する検出力。両 k の検定結果の相関は未知であるため、仮定の範囲で挟んで提示する。各シナリオについて「単一 k（片側・G=20）／同時・上限（完全相関）／同時・下限（両 k の棄却事象が正に関連するという仮定＝独立時 p²）／無仮定の下界（Fréchet, max(0, 2p−1)）」の順に示す。

- 自手法 0.60、OT 0.30：0.46／0.46／0.21／0.00
- 自手法 0.70、OT 0.30：0.72／0.72／0.52／0.44
- 自手法 0.80、OT 0.30：0.91／0.91／0.83／0.82
- 自手法 0.60、OT 0.20：0.73／0.73／0.53／0.46
- 自手法 0.90、OT 0.30：0.99／0.99／0.98／0.98

検出力に関する事前宣言：

1. 中程度の効果（自手法 0.60 対 OT 0.30）では、同時検出力は 0.21〜0.46（両 k の棄却事象が正に関連するという仮定のもと。無仮定の Fréchet 下界は 0.00）にとどまる。すなわち真に差があっても不成功と判定される確率のほうが高い。
2. したがって不成功（4 本のいずれかを棄却できない）という結果は、効果の不在の証拠として解釈してはならない。
3. 不成功時には上の同時検出力の一覧を引用し、仮定つき下限（p²）ではなく、仮定を明示したうえで区間を提示する（検出力を実際より高く見せない）。
4. Results では実測の b・c から事後に検出力を計算し直さない（観測検出力は情報を持たない）。

なお上の区間は McNemar 2 本（k=50, 100）を対象としたものである。§8-1 の成功判定は 4 本の同時棄却であるが、対ランダムの 2 本は期待 recall@k ≒ 0.0026〜0.0052 に対する下限確認であり棄却確率は事実上 1 であるため、同時検出力は McNemar 2 本の同時棄却確率で近似できる（§8-2 の「実質的な検定は 2 本」と対応する）。また上の区間は k=50 と k=100 の recall が同水準という仮定のもとでの区間である。実際には k=100 の recall は k=50 以上であるため、シナリオによっては区間の外に出うる。検出力不足への対処として、gold の拡大・k の追加・片側／両側の変更を登録後に行うことはしない。

限界：この設計は「両手法の的中が gold 上で 4 標的以下しか違わない領域」を検出できない。この事実を登録時点で宣言する。非有意だった場合に「効果が無かった」と「検出力が足りなかった」を混同して書かない。

（検出力の計算の詳細は添付文書①）
~~~~

### Starting and stopping rules

§7-6・§7-7・§10-2。英語 10,385 字 ／ 日本語 3,875 字。

英語：

~~~~text
### 7-6. Stopping rule (upper limit on the number of evaluation runs)

During the development period, recall against the gold set is not computed (count: 0). No process that reads `eval/gold_set.csv` is executed in the development loop. Furthermore, the ranks of gold targets in interim rankings are not consulted (this includes not only computation by script but also visual inspection, searching and sorting of the CSV). Because the PI has memorized the 20 gold targets, this route exists even without reading `gold_set.csv`.

The evaluation stages and their permitted counts are as follows.

- Stage (i): the run of the primary analysis after the freeze. It is carried out after the secondary-analysis deadline (2026-11-28 23:59:59 Japan time; §7-5), and in this 1 run, the primary analysis, all sensitivity analyses, all secondary analyses, all baselines and the permutation test are all output into the same JSON (1 process, 1 run). Permitted count: 1. Secondary analyses not finished by the deadline are output for the range finished.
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

- Freeze date: 2026-11-14 (Friday). Fixed in advance as a calendar date.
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

日本語：

~~~~text
### 7-6. 停止規則（評価の実行回数の上限）

開発期間中に gold に対する recall を算出しない（回数 0）。`eval/gold_set.csv` を読み込む処理を開発ループで実行しない。さらに、中間ランキング中の gold 標的の順位を参照しない（スクリプトによる算出だけでなく、CSV の目視・検索・ソートを含む）。PI は gold 20 標的を記憶しているため、この経路は `gold_set.csv` を読み込まなくても成立する。

評価の段階と許容回数は次のとおりである。

- 段階 (i)：凍結後の主解析実行。副次解析の締め切り（2026-11-28 23:59:59 日本時間。§7-5）の後に行い、この 1 回で、主解析・全感度分析・全副次解析・全 baseline・置換検定を同一 JSON にすべて出力する（1 プロセス 1 実行）。許容回数は 1 回。締め切りまでに終わらなかった副次解析は、終わった範囲で出力する。
- 段階 (ii)：(i) の完了後に限り、同一構成での独立再実行 3 本に対する評価（各 1 回）。内容は §7-6-1 に定義する。許容回数は 3 回。
- 段階 (iii)：探索的別構成（層サブセット・weight 変更・モデル／プロンプト変更）に対する評価。(i) 完了後に限る。許容回数は上限 5 回。
- 合計上限：9 回。

付随する規則は次のとおりである。

- すべてのレポート JSON を実行日時付きで OSF に全件添付する（回数の超過・不足が第三者に検証可能になる）。
- 技術的失敗（クラッシュ・入力誤り）による再実行は上記回数に含めないが、失敗実行の JSON（部分出力を含む）と標準出力・標準エラーの全ログも保存し全件寄託する。結果を見たうえでの再実行は認めない。
- (ii)(iii) の結果で主解析を差し替えない。
- スモークテスト（`eval/test_smoke_full_universe.py`）は本計数に含まれない。同テストは母集団から決定論的に選んだ合成 gold（20 件）を用い、`gold_set.csv` を一度も開かない。テスト自身が起動した全サブプロセスの引数を監査し、`gold_set.csv` が引数に現れないことを assert する。したがって開発ループ（スモークテスト・層スクリプト・統合スクリプトの試験）での読み込み回数 0 は、方針表明ではなく機構で保証されている。
- 例外は汚染監査⓪の 1 回だけである。§4-7 の汚染監査は正解標的の公式記号・別名を検索語にするため、登録直前の 1 回（⓪）に限り、開発期間中に `gold_set.csv` を読み込む。この 1 回は recall@k・順位・スコアを一切計算せず、ランキングや層の出力を開かない（登録前にはそれらが存在せず、§4-7 の除外の対象でもある）。したがって本節が防ぐもの、すなわち評価の結果を見て手順を直すことには当たらず、本計数（評価の実行回数）に含めない。実行日時・逐語のコマンド・出力 JSON の SHA-256 を §4-7 に記載する。凍結時（①）と評価直前（②）の 2 回は開発期間の後に行う。
- dev gold（本番 gold と交差しない別セット）は用いない。開発期間中の対 gold 評価を一切行わず、較正なしでランキングを凍結する（dev gold は作成もしていない）。

#### 7-6-1. 段階 (ii)：独立再実行 3 本の目的・報告義務（探索的）

目的：LLM パイプラインは非決定的であり（同一コード・同一入力・同一 seed でも同一出力が保証されない）、1 回の実行のばらつきが自手法と OT の recall 差と同程度であれば、主結果は運の産物でありうる。これは本研究の主張の解釈に直結する。

事前に固定する内容は次のとおりである。

- 再実行の条件：同一構成（§6-3-1 の主解析構成）・同一プロンプト・同一コーパススナップショット・同一モデルバージョンで、独立に 3 回再実行する。
- 報告する統計：3 回＋主解析の 1 回目＝計 4 本の recall@50 / recall@100 の全値・最小・最大・標準偏差、および上位 100 件の集合一致度（Jaccard 係数の全ペア平均）。
- 最良回の採用の禁止：「3 回のうち最も良い回」を主解析にすることは、いかなる場合も行わない。主解析は §7-7 の凍結手続きで確定した 1 回目のランキングのままである。
- 実施タイミング：段階 (i) の完了後に限る（再実行結果を見て主解析を選び直す余地を作らないため、この順序を事前に固定する）。
- 報告義務：ばらつきの大小にかかわらず報告する。ばらつきが自手法と OT の recall 差と同程度以上であった場合は、その事実を Abstract または Discussion に明記し、「単一実行に基づく比較である」という限界として記述する。
- 実施できない場合：計算資源・API 制約・モデル退役等で実施できなかった場合は、「未実施」と §10-3 に記録し、ばらつきが未評価であることを限界として記載する。実施できたふりをしない。

### 7-7. 主解析ランキングの凍結

- 凍結日：2026-11-14（金）。暦日で事前固定する。
- 凍結対象の同定手段：版を選ばない。凍結日時点で存在する最新版、すなわち版ログ `out/ranking_versions.jsonl`（§4-2-1）で `created_at` が 2026-11-14T23:59:59+09:00（凍結日の終わり。日本時間）以前の最大 `version` を凍結する。この締め切りは、下記の技術的遅延があっても動かさない。
- 技術的遅延の規則：凍結日に実施する手続き（下記「同日に実施するもの」）を技術的理由（インフラ障害・データ取得失敗）で当日に実施できない場合は、理由を記録したうえで最大 3 営業日まで遅延を認める。遅延を認めるのはこれらの手続きだけであり、凍結する版（上記の締め切り）と層クローズ規則の判定は動かさない（遅延の間にランキングを作り直す余地を残さないため）。結果・中間出力の見え方を理由とする延期・前倒しは行わない。本文書でいう「凍結手続きが完了した時点」とは、これらの手続きのうち最後のものが完了した時点をいう（遅延がなければ凍結日当日）。
- 同日に実施するもの：汚染監査①（§4-7 の逐語コマンドによる凍結時の監査。⓪登録直前・①凍結時・②評価直前の 3 回のうちの①）／取得マニフェスト突合検証／共起頻度 baseline の PubMed クエリ実行（1 回のみ・再実行しない）。
- 層クローズ規則：実装が完了していない層は、当該層のスコアを全遺伝子で 0（寄与なし）として主解析を実行する。「完成した層だけで組み直す」「層構成を差し替える」ことはしない（§6-3-1 (4) の粒度凍結）。

層クローズ規則の発動条件は「時点」ではなく「成果物の有無」で定義する（§6-4-1 の定義と同一の様式であり、同節の定義段落も併せて参照する）。本節でいう「層 l の実装が完了していない」とは、凍結する版（上記の締め切りで決まる版）を統合スクリプト pipeline/combine_layers.py が作った時点で、§6-3-1 (1) の (e) 欄に逐語登録した当該層の per-gene スコア出力ファイルが存在しなかったことをいう。ファイルが存在すれば当該層は寄与し、存在しなければ当該層のスコアを全遺伝子で 0 とする。統合スクリプトは層ごとに読み込んだファイルの SHA-256（存在しなければ missing）を版ログに記録するので、判定は凍結した版の記録から機械的に一意に決まる。判定に PI の裁量はない。

理由：本節は凍結日当日にも汚染監査・共起頻度 baseline の PubMed クエリを実行すると定めている。したがって「凍結日 2026-11-14 の時点」とだけ書くと、同日内のどの時刻で判定するかが定まらず、「凍結日時点ではまだ完了していなかった」「完了していた」と後から言える余地が残る。成果物の有無で定義すれば機械的に一意に決まる。また、本規則が動かすのは §6-3-1 が定義する証拠層の構成、すなわち介入そのものである。§6-3-1 は層の追加・削除・分割・統合を禁じており、発動条件に裁量が残れば、中間出力を見たうえで「その層はまだ完了していない」と宣言して層を実質的に無効化でき、この禁止が空文化する。

### 10-2. 停止規則（要約・再掲）

- 開発期間中の gold 評価：0 回（スモークテストは合成 gold を用い `gold_set.csv` を開かないため計数対象外。§7-6）
- 凍結後：(i) 1 回 ＋ (ii) 3 回 ＋ (iii) 5 回 = 合計上限 9 回
- 全レポート JSON（失敗実行分・標準出力ログを含む）を実行日時付きで全件寄託する。
- 監査結果を見てランキングを作り直さない。混入が判明したら「混入したまま報告し、影響を論じる」。
~~~~

## Variables

### Manipulated variables

新しく書いた短い文。

英語：

~~~~text
Not applicable (no variable is manipulated by the researchers). The comparison is between our method's ranking (§6-3) and the baselines (§6-4).
~~~~

日本語：

~~~~text
該当しない（研究者が操作する変数はない）。比較するのは自手法のランキング（§6-3）と baseline（§6-4）である。
~~~~

### Measured variables

§6-1・§6-2・§6-4。英語 12,813 字 ／ 日本語 5,752 字。

英語：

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

日本語：

~~~~text
## 6. Variables

### 6-1. 従属変数（主要評価指標）

recall@k = （上位 k 件に含まれる held-out 正例の数）/（held-out 正例の総数）

- k = 50 および 100 の 2 点を事前固定する。事後に有利な k を選ばない。
- なぜ precision ではなく recall か：上位 k 件のうち正例以外は「偽陽性」ではなく新規標的候補（本研究の主成果）でありうる。全候補の真の正解は未知であるため precision は誠実に計算できない。

### 6-2. held-out 正例セット（gold set）

- 実体：eval/gold_set.csv — 20 標的 / 13 クラスタ / 出典 14 件
- 内容（全 20 件。登録後の追加・削除を行わない）：G01〜G20 の 20 標的。公開時期 A に従い、標的名は登録時に伏せる。符号と標的名の対応は封印ファイル preregistration/sealed_codes.tsv に収め、登録時は SHA-256 だけを載せ、凍結後に公開する。
- 列：symbol, cluster, pain_evidence, psych_evidence, primary_pmid, source_id, note, recoverable_outside_denylist, recoverable_ref
- 20 標的は互いに独立ではない：13 クラスタ・14 出典に由来する（例：S17 から G08・G19・G17 の 3 標的、S02 から G16・G15・G05 の 3 標的）。この相関は検定の仮定に影響するため、Analysis Plan で明示的に扱う。
- 証拠アクセスの非対称：recoverable_outside_denylist の判定は yes 17 / uncertain 1 / no 2（no = G01, G10。uncertain = G05）。no は「探索範囲内で見つからなかった」であって不在の証明ではない。判定の記録は補遺 補遺_recoverable判定記録.md（寄託物 ⑫）。gold_set.csv の当該列は書き換えておらず、評価には再判定の表 preregistration/recoverable_judgments_20261022.tsv を用いる（§7-5）。
- 構築記録：held-out正例セット_pain-psychiatry.md（寄託物 ⑪。リポジトリでは preregistration/gold_set_construction_record_ja.md、SHA-256 は §10-1）。正解標的の名前と根拠文献を含むため、公開時期 A に従い凍結後に公開する。

recoverable_outside_denylist の判定手順：手順を先に固定してから検索した。Europe PMC（PubMed 収載・プレプリント除外）で (`<遺伝子の語>`) AND (`<疼痛の語群>`) AND (`<精神の語群>`) を検索し（疼痛・精神の語群は L1 の登録した検索式と同じ）、遮断リストの 18 報を除き、関連度の順に最大 50 件の題名・抄録を読んで判定した。標的ごとの検索式・検索日・件数・読んだ件数・判定・根拠の文は、補遺 補遺_recoverable判定記録.md と preregistration/recoverable_search_log.jsonl に記録した（SHA-256 は §10-1）。判定の途中で手順の文面だけでは決まらなかった 3 点（慢性疼痛の病態でない痛覚の測定は数えない／関与を否定した研究は根拠にしない／経路の酵素として名前が挙がるだけなら uncertain）は補遺に記載した。補遺は正解標的の名前を含むため、公開時期 A により登録時は SHA-256 だけを載せ、凍結後に公開する。

当初（2026-08-11）の判定は検索式・検索日・スクリーニング基準が記録されておらず再現できなかったため、上の手順で 2026-10-22 に再判定した。当初の判定（yes 16 / uncertain 2 / no 2）から変わったのは G09（uncertain → yes）だけであり、その差分は §10-3 に記録した。

G20 の行の出典：G20 の行は primary_pmid が空で、source_id に S06 のプレプリント版の識別子が入っている。遮断リストには S06 のプレプリント版と出版版の両方が入っているため、遮断の働きはどちらの識別子でも同じである。ブロック定義（出典 14 グループ）の同一性にも影響しない。

### 6-4. baseline（3 本。うち判定に用いるのは 1 本）

- Open Targets（本命）
  - 定義：MDD（MONDO_0002009）× 慢性疼痛 EFO 集合の per-disease association score を幾何平均で合成する。dataVersion 26.06 で凍結済（全 6,406 行 / 非ゼロ 260）。
  - 判定への使用：用いる。
- ランダム／帰無
  - 定義：超幾何分布による期待 recall@k = k / N。
  - 判定への使用：用いる（sanity floor）。
- 共起頻度（知名度交絡の対照）
  - 定義：gene2pubmed の遺伝子–PMID 集合と、次の PubMed クエリの結果 PMID 集合との積集合件数。deny-list の 18 報は集計から除外する。シンボル文字列検索ではなく Gene ID ベースで数える。tie 処理は主解析と同じ全順序規則（§7-2 の固定 salt 付き SHA-256 昇順）に従う。

```
("chronic pain"[TIAB] OR "chronic pain"[MeSH]) AND ("depression"[TIAB] OR "depressive"[TIAB] OR "Depressive Disorder"[MeSH])
```

  - 判定への使用：用いない（記述的・Abstract 併記義務あり）。
  - 実装状態：スクリプト eval/pubmed_cooccurrence_baseline.py は登録時点で作成済み（SHA-256 は §10-1）、入力の gene2pubmed は 2026-10-22 に取得済み（§9-4）。PubMed クエリは凍結日に 1 回だけ実行する（§7-7）。凍結手続き完了時点で実装・実行されていなかった場合は §6-4-1 の保守分岐を適用する。

「共起頻度 baseline を上回った」の一意な判定規則（事前固定）：G=20 では recall 12/20 と 11/20 の差は純粋な偶然の範囲である。点推定の大小だけで「上回った」と書けば、事前登録の外側で最も目立つ主張が生成される。そこで、「共起頻度 baseline を上回った」＝ k = 50 と k = 100 の両方において、(i) recall の点推定が 自手法 > 共起頻度 baseline であり、かつ (ii) McNemar 片側 exact の p < 0.05 である、をすべて満たす場合をいう。

- 上記を満たさない場合はすべて「上回らなかった」と記述する（「同等であった」「わずかに上回った」等の曖昧な表現を用いない）。
- 片方の k のみで満たした場合は「上回らなかった（k=◯ でのみ両条件を満たした）」と書く。部分的成功を「上回った」と丸めない。

結果に応じた条件付き主張規則（事前拘束）：共起頻度 baseline を上記定義で「上回らなかった」場合、本研究は「パイプラインが既存アプローチを上回る」とは主張しない。主張は「キュレーション済みプラットフォームスコア（Open Targets）を上回る」に限定し、「recall@k は文献上の知名度で説明されうる」旨を Abstract と Discussion の双方に明記する。

- この制約は、§8-1 の成功判定（4 本の同時棄却）が満たされた場合でも適用する。
- すなわち「成功」と「既存アプローチを上回る」は別の主張であり、後者には共起頻度 baseline の通過を要する。
- 逆に「上回った」場合も、§4-3 の交絡が完全に排除されたとは主張しない（共起頻度は知名度の一指標にすぎない）。
- 共起頻度 baseline を §8-1 の IUT（成功基準）には加えない（加えると同時検出力の再計算が必要になり、G=20 の下では成功基準が事実上到達不能になるため）。代わりに上記の条件付き主張規則で、主張の範囲を機械的に縮小する方式を採る。

疼痛側 EFO 集合は決定規則で機械的に定めた（結果を見て足さない）：HP_0012532（Chronic pain）とその全 descendants のうち、OT 26.06 で associatedTargets.count ≥ 10 を満たすものを全件採用した。適用結果は 7 件採用 / 3 件除外である。

- 採用（count）：HP_0012532(342)／EFO_0022195(81)／EFO_0010100(61)／EFO_0022861(19)／EFO_0022864(17)／EFO_0022862(15)／EFO_0010099(14)
- 除外（count）：EFO_0022960(0)／EFO_0022863(0)／EFO_0022865(0)

0 点同点塊からの繰り上がりは主解析では発生しない（事前に確定）：baseline の非ゼロ件数 n_nonzero = 260 は k（50, 100）を上回るため、baseline 側の上位 k 件はすべて非ゼロ標的で構成される。一方、自手法側の n_nonzero_ours は未知であり、凍結時に必ず算出・報告する。

#### 6-4-1. 共起頻度 baseline が凍結手続き完了時点で実装・実行されていなかった場合の保守分岐（事前固定）

理由：§6-4 の条件付き主張規則は、この baseline の存在に全面的に依存している。baseline が凍結時に存在しない場合について何も定めずに登録すると、「実装・実行できなかったので条件付き主張規則は適用されない」という解釈が可能になり、結果を見てから最も目立つ主張の可否を事後に決められる。そこで本節は、登録後の事実によって機械的に発動する条件規則を事前に定める。この分岐は凍結手続き完了時点（凍結日 2026-11-14。§7-7 が技術的遅延を認めた場合は、その遅延後の凍結完了日）の成果物の有無のみで機械的に決まり、結果を見て選ぶことはできない。

発動条件の定義：本節でいう「実装・実行されていた」とは、凍結手続きが完了した時点（§7-7 の定義。技術的遅延があった場合は、遅延後に凍結日の手続きの最後のものが完了した時点）において、次の 2 条件がともに満たされていることをいう。

- (a) eval/pubmed_cooccurrence_baseline.py が存在する。
- (b) その出力（共起頻度ランキング CSV と out/cooccurrence_query_pmids.txt）が生成されている。

2 条件をともに満たせばランキング 3 本、いずれかを欠けば下記の保守分岐であり、判定に PI の裁量はない。「凍結日時点」と書かずに成果物の有無で定義する理由：§7-7 は共起頻度 baseline の PubMed クエリを凍結日当日に 1 回のみ実行すると定めているため、「凍結日 2026-11-14 の時点」とだけ書くと同日内のどの時刻で判定するかが定まらず、「凍結日時点では未実行だった」と後から言える余地が残る。成果物の有無で定義すれば機械的に一意に決まる。

凍結手続き完了時点で共起頻度 baseline が実装・実行されていた場合（上記 (a)(b) をともに満たす場合）：§6-4 の判定規則と条件付き主張規則をそのまま適用する。§10-7・§10-8 ⑦⑮ の寄託も本文どおり（ランキング 3 本）行う。

凍結手続き完了時点で実装・実行されていなかった場合（(a)(b) のいずれかを欠く場合）：以下を自動的に適用する（PI の裁量を残さない。この分岐の発動の有無は、結果を見る前の凍結手続き完了時点の成果物の有無だけで決まっている）。

共起頻度 baseline を凍結日までに実装・実行できなかった場合、本研究はいかなる場合も「既存アプローチを上回る」とは主張しない。主張は「Open Targets を上回る」に限定し、「recall@k は文献上の知名度で説明されうる」旨を Abstract と Discussion の双方に明記する（＝ §6-4 で「上回らなかった」場合とまったく同じ扱いとする）。未実装の事実は §10-3 に逸脱として記録する。

- この制約は、§8-1 の成功判定（4 本の同時棄却）が満たされた場合でも適用する。
- §10-7 の「universe 全件ランキング 3 本の無条件寄託」と §10-8 ⑦⑮ は、未実装であった場合は 2 本（自手法・OT）に読み替える（存在しない寄託物を約束しない）。
- 未実装であった場合でも、§6-4 の baseline の一覧から共起頻度の項を削除しない（事前登録した対照が何であったかを残すため）。「未実装であった」と注記して残す。
~~~~

### Indices

§6-3。英語 45,789 字 ／ 日本語 22,352 字。

英語：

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

日本語：

~~~~text
### 6-3. 自手法のランキング（＝介入の出力）

- 出力形式：symbol（HGNC 公式シンボル・重複禁止。照合は大文字に正規化して行う）, score（float・高いほど上位）, 任意列 ensembl_id / evidence_layers / provenance_id
- 出力パス（逐語固定）：out/pipeline_ranking.csv。この名前以外で書き出さない（別名で書くと universe 全件 CSV が汚染監査の走査対象に残り、報告値が一意に定まらなくなるため）。
- 出力範囲：母集団（universe）の全遺伝子にスコアを与える。証拠が無い遺伝子は score = 0。行を落とさない。
- 契約チェック：eval/validate_ranking.py を通過しないランキングは評価に投入しない。重複 ID・NaN score・全件同値はエラー停止する（既知欠陥 2 件とその改修は下記）。
- 必ず報告する量：n_nonzero_ours（score > 0 の遺伝子数）／上位 100 位のうち score = 0 の枠数／0 点同点塊由来のヒット件数（手法ごとに分離）
- 証拠層の構成：3 層（L1 文献共有証拠層／L2 経路・相互作用層／L3 発現層）。各層の 5 項目は §6-3-1。登録後は層の追加・削除・分割・統合を行わない。
- 統合式：重み付き線形和 score = Σ_l w_l · s_l、w_l = 1/3（3 層等重み）。層内は順位ベースのパーセンタイル正規化（§6-3-1(2)）。min-max 正規化は採らない。
- weight の由来：gold set／Open Targets スコア／gold×baseline の突き合わせを weight 決定に一切用いていないことを明示的に申告する（§6-3-1(3)）。

validate_ranking.py の既知欠陥の開示：改修前の eval/validate_ranking.py は、上記の仕様どおりの universe 全件ランキングを構造上必ず ERROR にしていた（2026-08-11 に判明）。

- (a) 例外表に自己写像エントリがあった：KNOWN_ALIASES に、ある現行の公式 protein-coding シンボルを自分自身へ写す項目（記号は封印ファイル X03）が含まれ、判定がキーとの積集合であるため、そのシンボルを含むランキングは「旧名/別名が未解決」として ERROR になる。universe 全件ランキングにはこのシンボルが必ず含まれる。
- (b) 大小文字検査が公式シンボルの綴りと矛盾していた：lower = (s != s.str.upper()).sum() により小文字を含むシンボルを ERROR とするが、HGNC の公式シンボルには C1orf112 型が多数ある。

改修（2026-10-02 実施）：R11(i) 例外表から自己写像キーを除去した。R11(ii) 大小文字検査を廃止し、universe の公式シンボルとの厳密照合（大文字に正規化したうえでの完全一致）に置換した（--fix-case は廃止）。加えて universe 全件スモークテスト（R14。eval/test_smoke_full_universe.py）を作成し、10/10 で通過した（2026-10-09）。同テストは合成 gold を用い gold_set.csv を開かない（§7-6 の計数対象外）。これらの改修により validate_ranking.py の SHA-256 は改修前と異なり、§10-1 には改修後の値を記載している。

#### 6-3-1. 証拠層の一覧と統合 weight（確認的仮説の「介入」の定義）

L3 の試料集合・検出フィルタ・性別・遺伝子の対応づけの定義は、登録前に取得データの構造（試料数・核数・検出遺伝子数など）を数えたうえで定めた（何を見たかは §9-4・§9-5 申告 3・申告 4）。主解析の疼痛側（GSE250152）は 2026-10-25 に、列名・試料数・性別の属性と、しきい値を通過した遺伝子の件数だけを数えた。

(1) 各層の 5 項目（L = 3）

(b) には入力ごとに種を記す。(e) の出力ファイルが、凍結する版（§7-7）を統合スクリプトが作った時点で存在したか否かだけで、§7-7 の層クローズ規則（実装が完了していない層は全遺伝子 0）を機械的に判定する（層ごとの読み込みの記録は版ログに残る）。

L1
- (a) 層名：文献共有証拠層
- (b) 入力データ：Europe PMC の全文 XML。下の「L1 のコーパスの作り方」の検索式・選別で得た適格論文の全件。deny-list を通過し、pipeline/retrieval_gate.py 経由で取り込んだ文献のみ（§4-2-4）。スナップショット取得日は登録後のコーパス構築時に確定し、凍結記録に記載する。種：ヒト＋げっ歯類（文献。種による重み付けなし）。
- (c) per-gene スコアの算式：s_L1(g) = max(0, P(g) − N(g))。P(g) ＝ g が「疼痛側と精神側の両方に関与する」ことを示す検証済み一次主張の件数。N(g) ＝ g の両側性を明示的に否定する検証済み一次主張の件数。生の言及数は使わない。主張の採否は下の抽出基準 5 項目に従う。
- (d) 非ゼロ見込みと根拠：上限およそ 90〜115。根拠：検索式のヒット 1,004 件 × 試走の適格率 12.5〜16%（80 件中 10〜13 件。題材が違うので目安）＝適格 およそ 125〜160 報、× 試走の 1 報あたり 0.70 遺伝子（10 報で 7 遺伝子・2026-10-21）。同じ遺伝子が複数の論文に出るので、実際はこれより小さい。
- (e) 出力パス（逐語）：out/layer_L1_literature.csv

L2
- (a) 層名：経路・相互作用層
- (b) 入力データ：Reactome 第 97 版 NCBI2Reactome_All_Levels.txt（2,866 パスウェイ）＋ UniProt 2026_03 ヒト reviewed エントリの「Interacts with」欄（タンパク質間の直接相互作用）＋ HGNC complete set（Entrez・UniProt ID から公式記号への対応づけ）。以上 3 件は 2026-10-16T06:24:03Z 取得（SHA-256 は下の「L2 の入力」）。＋疼痛 GWAS Johnston 2019（UK Biobank・387,649 人・BOLT-LMM。Glasgow Enlighten Research Data 822）＋ MDD GWAS Howard 2019（PGC 33 コホート＋UK Biobank・23andMe 除外・500,199 人〔症例 170,756／対照 329,443〕。Edinburgh DataShare 10.7488/ds/2458）。GWAS 2 本は 2026-10-16T08:26:18Z 取得。利用条件はいずれも CC BY 4.0。種：ヒト。
- (c) per-gene スコアの算式：両疾患それぞれで遺伝子レベル Bonferroni 有意（p < 0.05 / 19,299 ≈ 2.6×10⁻⁶。遺伝子単位の p 値は MAGMA v1.10）な遺伝子をアンカーとする。経路成分＝疼痛・MDD 両方のアンカーを含む Reactome パスウェイ（共有パスウェイ）に g が所属する数。相互作用成分＝g 自身と、UniProt で g と直接相互作用するタンパク質の中にいる、疼痛アンカー数と MDD アンカー数の少ない方。両成分を順位で 0〜1 にして半分ずつ足す。逐語は下の「L2 の算式」。
- (d) 非ゼロ見込みと根拠：上限 15,786（Reactome に収載 11,327 ∪ UniProt で相互作用の相手が 1 つ以上 12,713。母集団の 81.8%）。実際に点が付くのは両疾患のアンカーに届く遺伝子に限られるため、これより小さい。根拠：元論文の MAGMA で有意だった遺伝子は疼痛 113・MDD 269（ただし MDD の 269 は 23andMe を含む 807,553 人の解析であり、本研究の 500,199 人の版ではこれより少なくなる）。登録前には実測しない（§9-3）。
- (e) 出力パス（逐語）：out/layer_L2_pathway.csv

L3
- (a) 層名：発現層（方向一致）
- (b) 入力データ：疼痛側は主解析 GSE250152（Sandy-Hindmarch 2025 Pain, PMID 39588776。ヒト末梢神経 bulk RNA-seq）＋遺伝子 ID の対応づけに HGNC complete set、感度分析 GSE154659（Renthal 2020 Neuron, PMID 32810432。マウス DRG snRNA-seq）＋オーソログ HCOP ヒト–マウス 15 列／精神側は両者共通で GSE144136（Nagy 2020。ヒト dlPFC snRNA-seq）。ファイル名・取得日時・SHA-256 は下の「L3 の入力」に全件記載。種：主解析はヒト＋ヒト、感度分析はマウス＋ヒト。CELLxGENE ヒト DRG .h5ad（§9-5 申告 1 で登録前に解析済と申告し、同 ⑥ で §9-3 該当と判断したもの）は用いない。
- (c) per-gene スコアの算式：下の「L3 の試料集合と算式」に逐語で記載。要約：両側で差分（DESeq2・apeglm で縮小推定。主解析の疼痛側は性別を共変量に入れる）から LFC を 1 つずつ出し、符号が一致すれば min(|LFC_pain|, |LFC_psych|)、不一致または片側欠測は 0。
- (d) 非ゼロ見込みと根拠：主解析の上限 13,827（両側で LFC を算出できる遺伝子数。母集団の 71.6%。疼痛側で検出 24,622 Ensembl ID → 公式記号に対応 20,789 → 母集団内 15,821 → 精神側でも検出 13,827）。2026-10-25 に、解析スクリプト自体の「件数だけを数える型」（--count-only。差分を計算する入口で止まるので DESeq2 を一度も呼ばない）で数えた。感度分析（マウス）の上限は 8,612（母集団の 44.6%。疼痛側検出 17,046 → HCOP 1 対 1 でヒト化 9,569 → 精神側でも検出 8,821 → 母集団内 8,612。2026-10-09 に計数し、2026-10-25 に同じ型で数え直して一致した）。点が付くには両側の LFC の符号が一致する必要があるため、実際の非ゼロはこれより小さい（両側の向きが無関係だと仮定した場合の目安は約半数）。
- (e) 出力パス（逐語）：out/layer_L3_expression.csv

L1 の (c) の続き：抽出基準 5 項目（逐語）

1. 対象種：ヒト＋げっ歯類。重み付けは行わない（どちらの種の所見も 1 件 = 1 件）。種は記録し、種別の内訳を探索的に報告する。
2. 方向性の要件：疼痛側・精神側の両方への関与を要求するが、増減の向きの一致は要求しない。向きが報告されている場合は記録し、探索的に報告する。
3. 採択するエビデンス型：介入実験（ノックアウト・薬理学的遮断・過剰発現等）と観察的関連を採択する。in silico 予測は除外する。
4. 除外する主張の型：①総説での二次的言及のみ（一次データを持たない） ②撤回論文 ③本文にアクセスできない文献（抄録のみでは検証できない）。
5. critic による負例収集：当該遺伝子の両側性を明示的に否定する一次所見（例：ノックアウトで片側のみ表現型変化なし／効果が再現しなかったとの一次報告）を 1 件 = −1 とする。「言及がない」ことは負例にしない。

上記 5 項目は生物学・実装上の原理のみで決定しており、gold 20 標的のどれが各基準を満たすかは参照していない。

L1 の抽出基準の補足規定（逐語）：試走で 5 項目だけでは一意に決まらなかった 4 点を、登録前に文言で固定した。

6. 主張の定義（基準 2・3 の補足）：「主張」とは、著者がその遺伝子（または遺伝子産物）自体を操作または測定の対象とし、その結果に基づいて当該側の病態への関与を述べた一次所見をいう。測定項目として読み出しただけで、著者が関与を論じていない遺伝子は、主張に数えない。
7. 負例の範囲（基準 5 の補足）：負例は、その遺伝子の当該側への関与を確かめるよう計画された実験・解析で、関与が否定された（効果なし・再現されず）一次所見に限る。補完実験の中での「変化なし」（外から与えた状態での欠損など）、発現が変化しなかったこと、別の目的の研究での帰無結果は、負例にしない。
8. 既報の再掲（基準 4① の補足）：一次データの有無は所見ごとに判定する。同じ論文の中でも、その論文で新たに行った解析・実験の所見は数え、既報の引用・要約（要約表を含む）は数えない。
9. 両側の範囲（基準 2 の補足）：疼痛側＝慢性疼痛（片頭痛などの頭痛性疾患を含む。ヒトは診断または尺度、げっ歯類は疼痛様行動の検査）。精神側＝うつ病・不安症（ヒトは診断または尺度、げっ歯類はうつ様・不安様行動の検査）。ストレス曝露だけ・睡眠障害だけ・「併存症全般」など、どちらの側にも特定できない上位概念は、その側として数えない。

補足 6〜9 も 1〜5 と同じく生物学・手続きの原則のみで決定し、正解リストの標的が各規定でどう扱われるかは参照していない。理由：無関係な疾患ペア（喘息×アトピー性皮膚炎）での 10 報の試走で、当てはめに迷った具体例が出たため。とくに補足 6 は、測定しただけの遺伝子を数えると点が付く遺伝子が 3〜5 倍に増え、どの論文でも測る定番の遺伝子が機械的に点を得ることが試走で分かったため、文献層を「検証済みの主張」に限り生の言及数を使わないとした方針（基準 1〜5）と整合させた。

L2 の入力（2026-10-16 取得。保存先：解析用ワークステーションの /mnt/ssd_models/claude-science/data/）。各ファイルについて「版／サイズ／SHA-256」を記す。

- Reactome/NCBI2Reactome_All_Levels.txt：Reactome 第 97 版／98,024,930 bytes／53bbe42b357655e341630898547af8d23badab592e6050c34d4317fbffc04ce4
- UniProt/human_reviewed_interactions.tsv（organism_id:9606 AND reviewed:true、列 accession・gene_primary・cc_interaction）：UniProt 2026_03／1,888,385 bytes／bc03a7111e0d72e1e686f8b1537501bf059e026368f4ecedf56677864119b506
- HGNC/hgnc_complete_set.txt：2026-10-16 取得時点／16,982,276 bytes／2828618d23d315be76ea415f7ef0e951858716ebab07e2d584190f52e5178c1e
- GWAS_Johnston2019/chronic_pain-bgen.stats.gz（多部位慢性疼痛・BOLT-LMM 出力。9,926,106 SNP・常染色体のみ・GRCh37）：Glasgow 822/1／436,727,270 bytes／23ddcba4f2d6d8943dd12cd3a9b564df478c885d7f006e020b49b5d1dfa4e7f2
- GWAS_Johnston2019/SUMSTATS_README.pdf（列の説明。記載は 12 列だが実ファイルは 16 列〔INFO・CHISQ_LINREG・P_LINREG・CHISQ_BOLT_LMM_INF 等〕）：Glasgow 822/2／62,283 bytes／bbac9812ee3fb4895c15d643f93a992ca88527619901a4798ed6f845cb4f4010
- GWAS_Howard2019/PGC_UKB_depression_genome-wide.txt（23andMe を含まない全ゲノム版。8,483,301 SNP。列は rs 番号・アレル・頻度・logOR・SE・P で、染色体と位置を持たない）：Edinburgh DataShare／364,301,885 bytes／082a1602e405fa5e8b40917521f063444131db68e2f435e7aacfd80084852110（配布元 MD5 ed4597a4e7fa168fb96970e3286a0b31 と一致）
- GWAS_Howard2019/ReadMe.txt：Edinburgh DataShare／2,458 bytes／e3ad710a2f79eb46d07890313513446f3e42537adbb6a333c14fc5479d0b66a2
- MAGMA/magma_v1.10_static.zip（Linux 静的リンク版。取得のみで未実行）：MAGMA v1.10／3,278,944 bytes／d8b20778b773f47b4fb0f1020baefebc92b11ee65946e708a618d494d6819e39
- MAGMA/NCBI37_gene_loc.zip（NCBI37.3.gene.loc）：Gene locations, build 37／355,626 bytes／8c2bc9cba581819b2df5a63e741a360d92efef7d819f553a06e2d946ae60a90b
- MAGMA/g1000_eur.zip（g1000_eur.bed/.bim/.fam/.synonyms）：1000 Genomes European／511,626,945 bytes／83a48fd9dcaa0b9a874b18c63143a4ede93f05505b215b0bd8790130a0d7a954
- MAGMA/magma_manual_v1.10.pdf：manual version 1.10／526,190 bytes／2528587cb151177ab693aacc274bb5c528974e3ceee77f4cb6b60e2e9b4d4ffe

23andMe の契約について：配布元の ReadMe によれば、23andMe とのデータ移転契約が公開を制限しているのは 23andMe を含む解析の上位 1 万 SNP のファイル（PGC_UKB_23andMe_depression_10000.txt）であり、本研究が用いる PGC_UKB_depression_genome-wide.txt は 23andMe を含まないため契約は要らない。上位 1 万 SNP のファイルは取得していない。

Reactome の遺伝子数について：Reactome のヒト行に現れる Entrez ID の総数は 11,788 であるが、母集団（Approved × protein-coding 19,299）に絞ると 11,327 になる（HGNC で記号に対応がつくもの 11,360、うち protein-coding 11,331、うち母集団に含まれるもの 11,327）。L2 の評価可能範囲は母集団内の値で記す。

L1 のコーパスの作り方（逐語）

1. データベース：Europe PMC（REST の検索 API）。本文は Europe PMC の全文 XML（fullTextXML）から取得する（PMC の本文テキストでは斜体の遺伝子記号が抜け落ちることを試走で確認したため）。
2. 検索式（逐語・1,583 文字。遺伝子名は 1 つも含めない）：

```
(TITLE:"chronic pain" OR ABSTRACT:"chronic pain" OR TITLE:"neuropathic pain" OR ABSTRACT:"neuropathic pain" OR TITLE:"inflammatory pain" OR ABSTRACT:"inflammatory pain" OR TITLE:"persistent pain" OR ABSTRACT:"persistent pain" OR TITLE:"chronic widespread pain" OR ABSTRACT:"chronic widespread pain" OR TITLE:fibromyalgia OR ABSTRACT:fibromyalgia OR TITLE:"chronic low back pain" OR ABSTRACT:"chronic low back pain" OR TITLE:allodynia OR ABSTRACT:allodynia OR TITLE:hyperalgesia OR ABSTRACT:hyperalgesia OR TITLE:"pain-like behavior" OR ABSTRACT:"pain-like behavior" OR TITLE:migraine OR ABSTRACT:migraine OR TITLE:headache OR ABSTRACT:headache) AND (TITLE:depression OR ABSTRACT:depression OR TITLE:depressive OR ABSTRACT:depressive OR TITLE:"major depressive disorder" OR ABSTRACT:"major depressive disorder" OR TITLE:"depressive-like" OR ABSTRACT:"depressive-like" OR TITLE:anxiety OR ABSTRACT:anxiety OR TITLE:"anxiety-like" OR ABSTRACT:"anxiety-like" OR TITLE:"anxiety disorder" OR ABSTRACT:"anxiety disorder" OR TITLE:anhedonia OR ABSTRACT:anhedonia) AND (TITLE:gene OR ABSTRACT:gene OR TITLE:genes OR ABSTRACT:genes OR TITLE:genetic OR ABSTRACT:genetic OR TITLE:protein OR ABSTRACT:protein OR TITLE:receptor OR ABSTRACT:receptor OR TITLE:expression OR ABSTRACT:expression OR TITLE:knockout OR ABSTRACT:knockout OR TITLE:knockdown OR ABSTRACT:knockdown OR TITLE:polymorphism OR ABSTRACT:polymorphism OR TITLE:variant OR ABSTRACT:variant OR TITLE:mRNA OR ABSTRACT:mRNA OR TITLE:signaling OR ABSTRACT:signaling) AND OPEN_ACCESS:y AND SRC:MED AND LANG:eng AND NOT PUB_TYPE:"review"
```

   - 3 つの語群（慢性疼痛〔片頭痛・頭痛を含む〕／うつ・不安／遺伝子・タンパク質・発現）それぞれから 1 語以上を題名か抄録に含む論文。
   - オープンアクセス・PubMed 収載（査読誌。プレプリントは含めない）・英語・総説を除く。
   - 2026-10-21T11:57:48Z の時点で 1,004 件（件数のみ確認。§9-5 申告 3）。
3. 選別：抄録で次の 3 つをすべて満たすものを適格とし、抄録で決まらないものは本文で判定する——①一次研究である ②補足 9 の疼痛側と精神側の両方を扱う ③遺伝子またはタンパク質を操作または測定している。選別の判定と理由は 1 件ずつ記録する。
4. 読む範囲：適格な論文を全件読む（上限を設けない）。
5. 読む順番：PMID ごとに `SHA-256(claude-science-directionB-L1order-20261021|<PMID>)` を計算し、その昇順に読む（凍結日までに読み切れなかった場合でも、読めた論文が全体から偏りなく選ばれたものになるようにするため。乱数を発生させる仕組みに頼らないので、どの環境でも同じ順番になる）。
6. 凍結日（2026-11-14）までに読み切れなかった場合：読めなかった論文は数えず（その論文からの点は 0）、件数を凍結記録に書く。
7. スナップショット：本番の検索の実行日時と、得られた PMID の一覧の SHA-256 を凍結記録に書き、以後追加しない。
8. 取得はすべて検問所 pipeline/retrieval_gate.py を通す（§4-2-4）。主張の識別子は取得記録から写し、主張とコーパス・取得記録の対応を機械的に照合する（試走で、記憶から書いた DOI が 10 報中 9 報誤っていたため）。
9. 検索と全文の取得はエージェントではなくスクリプト pipeline/build_L1_corpus.py が行う。エージェントは並べた順に読んで判定するだけで、検索・取得の手段を持たない（エージェント用フォルダに置かない）。本番の検索は登録後に 1 回だけ実行し（OSF の登録 ID を引数に要する）、検索結果・読む順番・全文の索引の SHA-256 を、エージェントが書き込めない場所（ホームの外の封印フォルダ）にも写して封印する。点数を付けるときは封印側を基準にし、エージェントの出力フォルダ側の写しが 1 バイトでも違えば止める。
10. 本文が一時的に取れないとき（HTTP 429・5xx・通信の失敗が 3 回続いたもの。404 などはその場で「本文を取得できない」とする）：まず、取得済みの論文（読む順番で最初の 1 報）の本文をもう一度取りに行き、Europe PMC の本文の配信そのものが止まっていないかを確かめる（保存はしない）。これも取れなければ配信の障害とみなし、その論文の失敗には数えずに取得を止め、日を変えて再実行する（取得済みの論文がまだ無いときも同じ）。確認用の論文が取れたときは、その論文の失敗として日付（日本時間）つきで記録し（封印フォルダにも写す）、次の論文へ進む。同じ論文が**日を変えて 3 回**失敗したら（同じ日に何度失敗しても 1 日と数える）、「本文にアクセスできない」（基準 4③）として確定し、失敗した日付を残す。該当した論文はすべて報告する。
   （理由：予行演習の日に Europe PMC の本文の配信が全体的に止まった〔HTTP 500〕。配信の障害で論文を不適格にすると、障害が数日続いただけでコーパスが削られるため、配信が動いていることを確かめたうえでの失敗だけを数える）

L1 の点の付け方の補足（逐語）：本番の処理スクリプトを書く途中で、上の算式だけでは一意に決まらない点が見つかったため、登録前に次のとおり固定した。

1. 1 件の単位：P(g)・N(g) の「1 件」は論文 1 報とする。1 報の中で g について疼痛側と精神側の両方に、確認役（critic）が採択した支持の所見があれば P(g) に +1。採択した反証の所見があれば N(g) に +1（疼痛側・精神側のどちらか一方の所見でよい。1 報に反証の所見が複数あっても 1）。
   （理由：所見ごとに数えると、実験の多い論文ほど点が高くなり、所見をどこで区切るかで点が変わる。別々の論文の片側どうしを組み合わせることはしない〔「両方に関与することを示す主張」という定義と合わないため〕）
2. 遺伝子名：ヒトの所見は HGNC の公式記号（母集団内）。マウス・ラットの所見は、記号が（大文字小文字を除いて）母集団のヒトの記号と同じで、かつ HCOP（ヒト–マウス 2026-10-09 取得・ヒト–ラット 2026-10-21 取得。SHA-256 は「L3 の入力」と §10-1）がその組を対応遺伝子として載せているものだけをヒトの遺伝子に読み替える。それ以外の記号（母集団外の非コード RNA、対応表に無いネズミの記号）は点に入れず件数を報告する。
   （理由：発現層と同じ「1 対 1 の対応」に限ると、A2M・AARS1 のように明らかに同じ遺伝子でも、対応表に弱い別の対応が載っているだけで外れるものがマウスで約 5,100 ある〔記号が同じ組 16,375 に対し 1 対 1 は 11,538〕。対応表での確認を付けるのは、綴りが偶然同じ別の遺伝子を数えないため）
3. 照合が合わない主張は捨てずに止める：主張の PMID が読む順番の表に無い、引用文が本文に見つからない、選別の判定が 3 条件と矛盾する、HGNC の旧名・別名で書かれている、などは点を付けずに止め、書き写しを直してから再実行する（捨てると、書き写しの誤りで点が消えるかどうかを機械が黙って決めることになる）。
4. 撤回論文（基準 4②）：Europe PMC の出版種別 "Retracted Publication" または訂正情報 "Retraction in" で判定し、その論文の主張は数えない。件数を報告する。
5. 数える論文の範囲（コーパスの作り方 5・6 の機械的な当てはめ）：読む順番の先頭から見ていき、選別で不適格の論文は飛ばし、適格で読み終えた論文は数え、未選別の論文か、適格なのに読み終えていない論文に当たったところで止める。そこより後ろは読み終えていても数えない（読みにくい論文を飛ばして先へ進むことに得が無いようにするため）。範囲の終わりの位置と、その後ろで読み終えていた論文の数を報告する。

限界（L1 のコーパス）：オープンアクセスに限るので、購読誌だけに載った研究は入らない。全文を API で取得し、確認役（critic）が本文で照合できることを優先した（基準 4③「本文にアクセスできない文献は除外」と同じ理由）。

L2 の算式（逐語）

1. アンカー：疼痛 GWAS（Johnston 2019）と MDD GWAS（Howard 2019・23andMe 除外版）のそれぞれで、遺伝子レベルの p 値が 0.05 / 19,299（≈ 2.6×10⁻⁶）未満の母集団内の遺伝子。疼痛側を A_pain、MDD 側を A_mdd とする。遺伝子単位の p 値は MAGMA v1.10 の遺伝子単位検定で求める（元論文 2 本と同じソフト）：
   - 入力：SNP ごとの p 値（--pval）。疼痛は SNP ID 列 SNP・p 値列 P_BOLT_LMM・N = 387,649。MDD は SNP ID 列 MarkerName・p 値列 P・N = 500,199。P_BOLT_LMM を用いるのは、BOLT-LMM がこの統計量（非無限小モデル）を「検出力が上がる」と判断した場合にのみ計算するためである（BOLT-LMM マニュアル）。P_LINREG は血縁・集団構造を補正しないので用いない。
   - 連鎖不平衡の参照（--bfile）：MAGMA 配布の 1000 Genomes European 参照データ g1000_eur（GRCh37）。
   - SNP の位置：両 GWAS とも参照データ g1000_eur.bim の位置（GRCh37）を用いる（MDD のファイルは位置を持たないため、両側を同じ方法にそろえる）。参照データに無い SNP は用いない。
   - 遺伝子の位置：MAGMA 配布の NCBI37.3.gene.loc。遺伝子の転写領域内の SNP だけを割り当て、周辺の窓は付けない（MAGMA の既定。マニュアル v1.10 は窓を小さく保つことを勧めている）。
   - 検定モデル：snp-wise=mean（SNP の p 値を入力にした場合の MAGMA の既定。マニュアル v1.10）。
   - MAGMA の遺伝子 ID（Entrez）は HGNC complete set の entrez_id で公式記号に対応づけ、母集団内のものに限る。MAGMA の既定の処理以外に SNP・遺伝子の除外条件を加えない。
   - 登録前には MAGMA を実行しない（実行するとアンカーと経路層の点数が決まり、§9-3 の「部分的なランキングの生成」に当たるおそれがあるため）。
2. 経路成分 p(g)：Reactome のヒトのパスウェイ（NCBI2Reactome_All_Levels.txt の Homo sapiens 行。Entrez ID は HGNC で公式記号に対応づけ、母集団内のものに限る）のうち、A_pain と A_mdd の両方を 1 つ以上含むものを共有パスウェイとする。p(g) ＝ g が所属する共有パスウェイの数（g 自身がアンカーである場合も含む）。
3. 相互作用成分 i(g)：UniProt 2026_03 のヒト reviewed エントリの「Interacts with」欄から直接の相互作用だけを用いる。accession は HGNC で公式記号に対応づけ（アイソフォームの接尾辞 -n は除く。切断産物 PRO_… [ACC] は括弧内の親の accession として扱う〔相互作用欄に 22,920 件のアイソフォームのほか、APP のペプチド鎖などの切断産物が現れるため。アイソフォームと同じく親遺伝子の産物である〕。HGNC で 2 つ以上の記号に結びつく accession は対応づけない）、母集団外の相手と自分自身との相互作用は除き、向きを持たない重複なしの組にする。g の閉近傍 N[g] ＝ g 自身と g の直接の相手。i(g) = min( |N[g] ∩ A_pain| , |N[g] ∩ A_mdd| )。片側のアンカーにしか届かなければ 0。
   - 相手の相手（2 段目）は用いない：2 段目まで辿ると 1 遺伝子あたり中央値 326 遺伝子に届き（2026-10-16 に無作為 500 遺伝子で計数）、ほぼすべての遺伝子が両側のアンカーに届いて区別できなくなるため。
   - 自分自身を含める（閉近傍）：経路成分では g 自身がアンカーでも共有パスウェイに数えるので、それと揃えるため（例：疼痛アンカーである g が MDD アンカーと直接相互作用していれば i(g) = 1）。
   - 両側の少ない方を取る：片側だけにつながる遺伝子を 0 にするため。L3 の min(|LFC_pain|, |LFC_psych|) と同じ考え方。
4. 合成：s_L2_raw(g) = ½ · r_p(g) + ½ · r_i(g)。r_p・r_i は各成分を §6-3-1(2) と同じ順位ベースのパーセンタイルで 0〜1 にしたもの（0 は 0 のまま）。半分ずつにするのは、どちらを重く見る根拠もないため（層の等重みと同じ考え方）。そのうえで層スコアとして §6-3-1(2) の正規化を適用する。
5. 報告義務（診断）：L2 の上位 100 遺伝子について、UniProt の相互作用の相手数を報告する（下の限界を読者が判断できるようにするため）。

L2・L3 の算出スクリプト（pipeline/layer_L2_pathway.py、pipeline/layer_L3_expression.R、共通部品 pipeline/layer_common.py）は 2026-10-21 に作成し、2026-10-25 に発現層の疼痛側を 2 通り（主解析＝ヒト bulk、感度分析＝マウス単一核）にしたうえで、テスト pipeline/test_layers_synthetic.py により合成データで 42/42 を通過した（SHA-256 は §10-1）。手計算した期待値との一致、MAGMA で仕込んだ遺伝子だけがアンカーになること、誤った p 値列を読まないこと、除外・方向・オーソログ・検出フィルタの各規則、2 回の実行でバイト同一の出力、実データのファイル名が引数に 1 つも現れないことに加え、主解析の型について、性別だけで変わる遺伝子を性別の共変量によって病態の差と取り違えないこと（群と性別を偏らせた合成データで、性別を無視した素朴な log2 比 1.35 に対し、スクリプトの値は −0.067）、曖昧な Ensembl ID を対応づけないこと、想定外の列名・性別の属性の欠けで止まること、件数だけを数える型が DESeq2 を呼ばずに本番と同じ件数を返すことを確認した。

L3 の入力（保存先：解析用ワークステーションの /mnt/ssd_models/claude-science/data/）。各ファイルについて「サイズ／SHA-256／取得日時（UTC）」を記す。

主解析の疼痛側（2026-10-25 取得。GEO から端末に取得し、同日ワークステーションに複製して SHA-256 の一致を確認）：

- GSE250152/GSE250152_ens_genes_toc_all.csv.gz：1,637,200 bytes／4797e335913495d86e2585fc46ab7341addf9ddd1d2288bc84dd7df6290fcea5／2026-10-25T04:30:32Z
- GSE250152/GSE250152_series_matrix.txt.gz（試料の群〔列名〕と性別の属性の読み取り用）：4,061 bytes／a759b9053613128b6ec1a568df989ab3cc5c6a0352cca0b57f7c51efc54c3860／2026-10-25T04:30:33Z
- 遺伝子 ID の対応づけの HGNC complete set は L2 と同じファイル（上の「L2 の入力」）

感度分析の疼痛側・オーソログと、両者共通の精神側（2026-10-09 取得）：

- GSE154659/GSE154659_C57_Raw_counts.RDS.gz：396,166,355 bytes／8273dfba7b9a0ab1010ee66f000ea9a38afa3dcb58c2fca6395c891118f0d837／2026-10-09T08:38:37Z
- 同・外側 gzip を剥がした実体 …RDS（GEO の配布物は二重 gzip）：399,206,112 bytes／fb3fbd81c583efa8147aaa388ba5843439ad2c85d530a37d7dc8e7744e3dbba6／同（2026-10-09T08:38:37Z）
- HCOP/human_mouse_hcop_fifteen_column.txt.gz：3,454,647 bytes／0cfb78e4eb273751e0557e8230445a60e844bfaf958e32740d4a266fb41cdb35／2026-10-09T08:59:28Z
- GSE144136/GSE144136_GeneBarcodeMatrix_Annotated.mtx.gz：433,491,143 bytes／1ef75029aa844385a0d53b5485179da86917d7ff0df7bebbf114453ec9b08b7c／2026-10-09T09:00:39Z
- GSE144136/GSE144136_GeneNames.csv.gz：189,740 bytes／afa091c9c350ee9246b06493320bfd1cd21353414d5a9845a933c65ad4abaf93／同（2026-10-09T09:00:39Z）
- GSE144136/GSE144136_CellNames.csv.gz：687,372 bytes／5cda02a21cee1bc89e1290c99010b1f1305bc9eb5ec3e7d595a8f5786f735cc9／同（2026-10-09T09:00:39Z）
- GSE144136/_series_matrix.txt.gz（被験者の群・性別の確認用）：サイズの記載なし／5a77eb88e3fd48997a2408d561a80d1d252af97260455443b5af66d994ff6f0d／同（2026-10-09T09:00:39Z）

HCOP の取得元は https://storage.googleapis.com/public-download-files/hcop/ である（旧 ftp.ebi.ac.uk/pub/databases/genenames/ は 2026-10-09 時点で配下ごと 404）。

L3 の試料集合と算式（逐語）

疼痛側の入力は主解析（ヒト末梢神経 GSE250152）と感度分析（マウス後根神経節 GSE154659）の 2 通りで、同じスクリプトの --pain-source で選ぶ（human_bulk／mouse_snrna）。精神側・検出フィルタ・差分の手法・層スコアは両者で共通である。

1. 疼痛側の試料集合
   - 主解析：カウント表の列名の接頭辞で群を決める（MN＝モートン神経腫 22 試料を病態群、CON＝対照神経 11 試料を対照群）。それ以外の接頭辞の列があれば止める。
   - 感度分析：SpNT 20・ScNT 12・Crush 16 の計 48 試料を損傷群、Naive 5 試料を対照群とする。損傷型も時点もまとめて 1 群とし、遺伝子ごとに LFC を 1 つだけ算出する。CFA（48 時間・1 試料）と Paclitaxel（168 時間・2 試料）は除外し、探索的に別途報告する。
2. 性別
   - 主解析：両性を用い、性別を共変量に入れる。性別は series matrix の試料の属性「Sex:」から読む（属性の行が無い、または F・M 以外の値があれば止める）。病態群 女 18・男 4、対照群 女 4・男 7。
   - 感度分析：male のみ。male 核 130,012 を用いる（female 核 6,430 は 4 試料〔Crush 168h の 2 試料・Naive の 2 試料〕に混在していたもので、除いても試料数 53 は変わらない）。
   - 精神側：34 例全例が男性。
3. 擬似バルク：単一核のデータ（感度分析の疼痛側と精神側）は、試料ごとに全核のカウントを合算する（細胞型には分けない）。主解析の疼痛側は bulk なのでそのまま用いる。
4. 精神側の反復単位：GEO の被験者は MDD 17・対照 17（全例自殺による死亡の MDD 例と対照）だが、配布行列は被験者 ID を持たずバッチ B1〜B6 のみを持ち、GSM 側にはバッチ情報が無いため、被験者単位の擬似バルクは作れない。したがってバッチ B1〜B6 × 条件（Control / Suicide）の 12 擬似バルク試料を用い、バッチは条件と交差しているのでバッチを対応因子とする。
5. 検出フィルタ：各側で「10 カウント以上の試料が 2 つ以上」の遺伝子のみを用いる（主解析の疼痛側 24,622 Ensembl ID・感度分析の疼痛側 17,046・精神側 23,714）。
6. 遺伝子の対応づけ
   - 主解析：疼痛側の Ensembl 遺伝子 ID を、HGNC complete set の ensembl_gene_id 欄で公式記号に対応づける。1 つの ID が 2 つ以上の記号に結びつく場合は対応づけない（L2 と同じ規則。3 ID が該当）。2 つ以上の ID が同じ記号に結びついた場合は止める（実データでは起きないことを登録前に件数だけを数える型で確認した）。
   - 感度分析：HCOP で双方向に一意な 1 対 1 対応のみ（あるヒト記号に対応するマウス記号が 1 つ、かつそのマウス記号に対応するヒト記号も 1 つ）。support（支持データベース数）のしきい値は設けない（1 対 1 ペア 12,953。しきい値 ≥2 / ≥4 でも (d) は 8,609 / 8,604 で 3〜8 遺伝子しか変わらないことを数えて確認した）。オーソログの対応づけは、両側の種が異なる感度分析でだけ行う。
7. 差分：各側で DESeq2 1.52.0（Bioconductor 3.23）により擬似バルク差分を計算し、apeglm 1.34.0 で log fold-change を縮小推定する（lfcShrink(..., type = "apeglm")）。
   - 式：主解析の疼痛側は ~ sex + group（係数＝モートン神経腫 vs 対照神経。性別の効果を除いた群の差）。感度分析の疼痛側は ~ group（係数＝損傷 vs Naive）。精神側は ~ batch + condition（バッチを対応因子とし、係数＝Suicide vs Control）。
   - 縮小推定をする理由：L3 は変化の大きさで遺伝子に点を付けるため、縮小推定をしないとカウントの少ない遺伝子の偶然の大きな変化が上位を占める。DESeq2 の解説書（Bioconductor 3.23 版）は「LFC の縮小推定は遺伝子の可視化と順位付けに有用である」と明記し、apeglm を「従来の推定法を改良したもの」として用いている。
   - 正規化（サイズ因子）・分散の推定などは DESeq2 の既定値のまま。p 値は L3 のスコアに用いない。
   - 登録前には実データで実行しない（§9-3。スクリプトは合成データで動作確認する）。
8. 層スコア：縮小推定した LFC を用い、s_L3(g) = min(|LFC_pain(g)|, |LFC_psych(g)|)（両側の LFC の符号が一致する場合）。符号が不一致、または検出フィルタ・遺伝子の対応づけで片側が欠けた遺伝子は 0。
9. 感度分析の出力：感度分析は L3 だけをマウス版に差し替え、L1・L2 は主解析と同じファイルを用いて統合し直す（出力先 out/sensitivity_L3mouse/。主解析の out/ の版ログとは別に記録される）。判定には用いない（§7-5）。

構造的な限界：0 点は「証拠が無い」だけでなく「評価できなかった」を含む。L2 は Reactome に収載されているか UniProt に相互作用が記録されている遺伝子（母集団の 81.8%。Reactome だけなら 58.7%）しか評価できず、L3 は両側で検出された遺伝子（主解析 71.6%）しか評価できない。感度分析の L3 は HCOP の 1 対 1 対応も要るので 44.6% に下がり（HCOP ヒト–マウス全 66,790 ペアのうち 1 対 1 は 12,953）、遺伝子ファミリーに属する遺伝子は構造的に 0 になる。L2 の相互作用成分は、相互作用の相手が多い遺伝子ほど両側のアンカーに届きやすい（相手 100 以上の遺伝子が 226 個、最大 792。2026-10-16 に計数）。この偏りは補正しない（補正の仕方が新たな自由度になるため）。代わりに上位 100 遺伝子の相手数を報告する。精神側の対比は「自殺により死亡した MDD 例 vs 対照」であり、MDD と自殺死を分離できない。精神側の所見は男性に限られる（主解析の疼痛側は両性で、女性が多い）。主解析の疼痛側は末梢神経の局所の病変（モートン神経腫）であり、後根神経節の神経細胞の細胞体の発現を含まない。

(2) weight と層内正規化

- L = 3、w_L1 = w_L2 = w_L3 = 1/3。
- 層内正規化：各層で raw スコアが 0 より大きい遺伝子だけに層内順位を付け、s_l(g) = rank_asc(raw_l(g)) / n_l とする（n_l ＝ 当該層で raw > 0 の遺伝子数。同点は平均順位。最上位 = 1、最下位の非ゼロ遺伝子 = 1/n_l となり 0 と区別される）。raw = 0 の遺伝子は 0 のまま。
- 分数での計算：正規化後の値・L2 の合成値・3 層の統合値は、分数（有理数）のまま正確に計算し、最後に 1 度だけ倍精度の小数に直す。正規化後の値は必ず「整数 ÷ (2·n_l)」の分数になるので誤差なく表せる。理由：小数で計算すると、数学的に同じ点（例：1/6 + 1/4 と 5/12、1/3·1 + 1/3·1/3 と 1/3·2/3 + 1/3·2/3）が浮動小数点の誤差で別の値になり、事前登録した同点の決め方（固定 salt の SHA-256 順）が働かずに誤差で順位が決まるため。真に異なる点どうしの差は最小でも 1/(6·19,299³) ≈ 2.3×10⁻¹⁴ で、倍精度の分解能（1 付近で約 1.1×10⁻¹⁶）より大きいので、小数に直しても区別は失われない。出力ファイルには往復で同じ値に戻る最短の表記で書く。
- min-max 正規化は採らない（裾の重い分布では最上位 1 件以外が 0 付近に潰れるため。説明用の仮の数値：最上位 200,000 に対し 10 の遺伝子は min-max で 0.00005 になる）。
- weight 感度分析（判定には用いない・必須併記）：①1 層を落とし残り 2 層を 1/2 ずつ（3 通り） ②1 層を 0.5・残り 2 層を 0.25 ずつ（3 通り）。

(3) weight の由来の申告：等重みを既定として採用した（データに基づく調整を一切行っていない）。あわせて以下を申告する。

1. gold set を weight の決定に一切用いていない。
2. Open Targets スコアを weight の決定に一切用いていない。
3. gold × baseline の突き合わせを weight の決定に一切用いていない。
4. 2026-07-06〜07-07 の予備デモで観察した内容（neuroinflammation_score の細胞集団間の分布、Leiden 14 クラスタ、マーカー由来の cell_type 分布。§9-5 申告 1）を、発現層の定義・層の粒度・per-gene 算式・w_l の決定に用いていない。L3 は予備デモと別のデータセット（GSE154659・GSE144136）を用い、細胞型に分けない擬似バルクであり、群設計は「登録した算式が遺伝子あたり LFC 1 つを要求すること」「反復 1 の試料セルがあること」「精神側が単一比較であること」から決めた。

4 を独立の申告項目とする理由：PI は既に「gold 標的 4 件を含むシグネチャが疼痛側 DRG のどの細胞集団で高いか」を知っている。この知識で発現層の算式・粒度・weight を選べば、gold_set.csv を一度も開かなくても recall@k を押し上げる方向に介入を調整できる。上記 1〜3 の申告はこの経路を塞がない。

(4) 層の粒度の凍結：登録後は層の追加・削除に加えて、層の分割・統合も行わない。等重みの実質的な重み配分が変わるためである。粒度を変えた構成はすべて探索的である（§3-3）。

介入に含まれないもの（申請書の「上位標的の三角測量」）：scVI concordance（発現）・Evo 2 のバリアント効果（遺伝）・Boltz-2 / OpenFold3 の druggability（構造）は、② 上位標的の三角測量スコアとして上位標的にのみ事後に適用し、recall@k の対象外の探索的成果として報告する。ChEMBL と Mendelian randomization は層ではなく further checks、引用検証は層ではなく L1 内のゲートである。
~~~~

## Analysis Plan

### Statistical models

§7-1・§7-2・§7-3・§7-4。英語 4,761 字 ／ 日本語 1,993 字。

英語：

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

日本語：

~~~~text
## 7. Analysis Plan

### 7-1. 主解析（primary analysis）の一意な定義

主解析条件は次のとおりである。これ以外の条件で成功／不成功を判定しない。

- ランキング：§6-3-1 で層一覧と weight を確定した主解析構成 1 本のみ
- tie：全順序
- gold：20 標的基準・G09 を含む
- k：50 かつ 100
- 検定：片側 exact・α = 0.05

### 7-2. 同順位（tie）の処理 — 主解析は全順序

- 主解析：同点スコア群を固定 salt 付き SHA-256 の昇順で決定論的に並べ、全順序にする。salt = `claude-science-directionB-tiebreak-20260901`。両群（自手法・baseline）に同一規則を適用する。同点は残らず、順位は一意に定まる。
- 感度分析（判定に用いない・必ず併記）：全順序を課さない場合の上下界（両群 pessimistic ＝下界／両群 optimistic ＝上界）。
- 全順序と optimistic/pessimistic は排他である（同時には適用できない）。主解析は常に全順序側である。

理由：同順位処理の違いだけで baseline の recall@50 が 0.000 から 0.300 まで変動することを、合成データで確認済みである。

### 7-3. 統計手法

- 対ランダム：超幾何分布による厳密検定 `P(X ≥ 観測値)`。片側。判定に用いる（sanity floor）。
- 対 Open Targets：McNemar 厳密検定（二項・`alternative="greater"`）。片側。判定に用いる（実質的な検定）。
- 対 Open Targets（並置）：出典／クラスタ・ブロック符号反転置換検定。片側。判定に用いない（必須出力）。
- 対 共起頻度 baseline：McNemar 厳密検定（二項）。片側。判定に用いない（必須出力）。
- 効果量：recall 差のクラスタ単位ブートストラップ 95%CI（seed 20260901）。側性なし。判定に用いない（記述のみ）。

McNemar 検定の仮定違反についての事前宣言：McNemar が仮定する discordant pair の独立性は、本 gold では成り立たない。20 標的は 13 クラスタ・14 出典に由来し、同一出典の標的は的中パターンが強く相関する。したがって discordant pair の実効サンプルサイズは b+c より小さく、二項検定の p 値は anti-conservative（有意に出やすい）側へ振れうる。対処として次を事前に固定する。

1. この仮定違反を Methods に明記する。
2. §7-4 の置換検定を、主解析と並置する必須出力とする。
3. 主解析と置換検定の結論が食い違った場合は Abstract に明記する。

主解析の検定を置換検定に差し替えることはしない（判定規則を事後に変えないため）。

### 7-4. 出典ブロック符号反転置換検定（相関を考慮した並置検定）

事前に固定する内容は次のとおりである。

- 帰無仮説：H0(2) と同一。
- 検定統計量：`T =（自手法の的中数）−（baseline の的中数）`（gold 20 標的上、k ごと）。
- ブロック：出典（`source_id`、14 グループ）を主とし、クラスタ（13 グループ）版も算出して両方報告する。
- 置換：ブロック単位の符号反転（ブロック内の標的をまとめて入れ替え、ブロック内相関を保存する）。
- 列挙方法：全数列挙。乱数を使わない。寄与ゼロのブロックは `T` を変えないため、有効ブロック `B_eff` のみを列挙すれば数学的に等価である。上限 `B_eff ≤ 20`（超えたらエラー停止・逸脱記録）。
- 乱数 seed：不要（全数列挙のため。p 値の非再現性という問題が構造的に消滅する）。
- p 値：片側・厳密。`p = #{T* ≥ T_obs} / 2^{B_eff}`。add-one 補正は不要。
- 必須出力：`B_eff` を k ごと・ブロック定義ごとに出力する。

`B_eff ≤ 4` では、いかなる配置でも置換検定は p < 0.05 に到達しない。「McNemar は有意・置換検定は非有意」となった場合は、まず `B_eff` を報告し、`B_eff ≤ 4` なら「本デザインでは原理的に有意になりえなかった（検出力不足）」と明記する。検出力不足と、相関を考慮した結果としての非有意とを混同して書かない。
~~~~

### Transformations

§6-6。英語 882 字 ／ 日本語 392 字。

英語：

~~~~text
### 6-6. Identifier normalization

- The reference is the HGNC complete set (the same retrieved file as in §6-5). Symbols are unified to official symbols, and matching is performed after normalizing to upper case (official symbols that contain lower-case letters, such as C1orf112, are not treated as errors on the grounds that they are not upper case).
- Order of rule application: official symbol takes priority → ambiguous aliases are not renamed → renaming by the general table → renaming collisions are reverted.
- General table: the alias table eval/hgnc_alias_map.tsv (41,434 entries), created uniformly for all genes from HGNC, and its generation script eval/build_hgnc_alias_map.py are used (SHA-256 in §10-1). No alias table that targets only specific genes is used.
- Identifier-normalization statistics (n_official_kept, n_alias_collision) are output to the report JSON.
~~~~

日本語：

~~~~text
### 6-6. ID 正規化（名寄せ）

- 参照元は HGNC complete set（§6-5 と同じ取得物）。公式シンボルに統一し、照合は大文字に正規化して行う（C1orf112 のように小文字を含む公式記号も、大文字でないことを理由に誤りとしない）。
- 適用規則の順序：公式シンボル優先 → 曖昧別名は改名しない → 一般表による改名 → 改名衝突は取り消し。
- 一般表：HGNC から全遺伝子一律に作成した別名表 eval/hgnc_alias_map.tsv（41,434 件）と生成スクリプト eval/build_hgnc_alias_map.py を用いる（SHA-256 は §10-1）。特定の遺伝子だけを対象にした別名表は用いない。
- 名寄せ統計（n_official_kept・n_alias_collision）をレポート JSON に出力する。
~~~~

### Inference criteria

§8-1・§8-2・§8-3・§8-4。英語 3,165 字 ／ 日本語 1,299 字。

英語：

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

日本語：

~~~~text
## 8. Inference criteria（成功の定義）

### 8-1. 判定規則

成功は、4 本の帰無仮説の同時棄却（交差和集合検定 IUT）と定義する。

- α = 0.05、すべて片側。
- 4 本＝ 対ランダム（超幾何・片側 exact）× {k=50, 100} ＋ 対 Open Targets（McNemar・片側 exact）× {k=50, 100}。
- IUT であり全帰無仮説の同時棄却を要求するため、多重比較補正は不要である（family-wise error rate は各検定の α を超えない。むしろ補正は過度に保守的になる）。
- 片側検定で有意なら `b > c`（recall 差の点推定は自動的に正）となるため、「点推定の優越」を別条件として重ねない。

### 8-2. 「4 本検定した」と数えない

厳密さの水増しをしない。実質的な仮説検定は McNemar の 2 本（k = 50, 100）である。対ランダムの 2 本は sanity floor であり、期待 recall@k ≒ 0.0026〜0.0052 に対する下限確認にすぎない。棄却できない場合は「仮説が支持されなかった」ではなく、実装の不具合を疑うべき事象として扱う。

成功判定の条件式は 4 本の同時棄却のまま変更しない（sanity floor を通らない結果を「成功」と呼ばないため）が、本文・Methods では「実質的な検定は 2 本」と明記する。

### 8-3. 判定に用いないもの（明示）

- 共起頻度 baseline に対する検定（記述的。ただし Abstract 併記義務あり）
  - 「判定に用いない」は「主張に影響しない」という意味ではない。§6-4 の一意な判定規則（k=50 と k=100 の両方で、点推定の優越かつ McNemar 片側 exact p<0.05）と条件付き主張規則（上回らなかった場合は「既存アプローチを上回る」と主張せず「Open Targets を上回る」に限定し、「recall@k は文献上の知名度で説明されうる」旨を Abstract と Discussion の双方に明記する）が適用される。
  - この条件付き主張規則は、§8-1 の成功判定を満たした場合でも適用する。「成功」と「既存アプローチを上回る」は別の主張である。
- 出典ブロック置換検定（必須出力だが判定には用いない）
- 全感度分析（tie 上下界・13 クラスタ・G09 除外・出典 14 件）
- 全副次解析（recoverable=yes の 17 標的／no の 2 標的を除く 18 標的。2026-10-22 の再判定）
- ブートストラップ 95%CI（記述目的のみ）

### 8-4. 検出不能領域の事前宣言

b + c ≤ 4（両手法の的中が gold 上で 4 標的以下しか違わない領域）は、本デザインでは原理的に検出できない。非有意だった場合、この可能性を必ず併記する。（詳細は添付文書①）

---
~~~~

### Data inclusion and exclusion

§6-5・§6-7。英語 3,109 字 ／ 日本語 1,454 字。

英語：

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

日本語：

~~~~text
### 6-5. 母集団（universe）

- 出所：HGNC complete set（hgnc_complete_set.txt。取得 2026-10-02T01:54:16Z・45,140 行・SHA-256 91d0ad20c34f26fb12c8cce3f80a65a6fc694f3a508040b19f6bfa29ae0d889e）。フィルタ規則：locus_group = "protein-coding gene"（Approved × protein-coding）。
- N = 19,299。eval/universe_protein_coding.txt として作成・凍結した（2026-10-02 作成。SHA-256 は §10-1。HGNC からの取得来歴は eval/universe_alias_provenance.json に記録した）。2026-08-11 の HGNC 照会でも protein-coding gene は 19,299 件であった。
- 期待 recall@50 ≒ 0.00258、期待 recall@100 ≒ 0.00515。
- 全手法で共通の母集団を用いる。スコアを付けていない遺伝子は −inf（最下位）として扱い、除外しない（N を後から選べる状態を作らないため。N はランダム baseline の期待値を直接動かす）。

### 6-7. 除外基準（OSF の exclusion criteria 欄に対応する）

gold 標的の事後除外条件（事前固定）：以下に該当した標的は、その事実が判明した時点で §10-3（逸脱）に記録し、当該標的を除外した感度分析を併記する。主解析は登録時 gold のまま実施し、事後に主解析を差し替えない。

1. 根拠論文が撤回（retraction）された。
2. プレプリント依拠標的（G20）について、査読版で当該所見が撤回・大幅変更されたことが判明した。（当該プレプリント S06 は査読誌に出版済であることを 2026-08-11 に原典 API で確認しており、所見の撤回・大幅変更は認めていない。本条件は今後、出版版が撤回された場合に備えて置く。）
3. 原典照合で帰属の誤り（当該遺伝子の所見ではない等）が判明した。

上記 3 条件以外の理由で gold 標的を除外しない。とくに結果を見たうえでの除外は行わない。§6-2 の「登録後の追加・削除を行わない」は主解析の gold を差し替えないという意味であり、上記の感度分析（主解析とは別に併記する）を妨げない。

ランキング候補の適格条件・エラー停止条件：

- universe（§6-5、HGNC protein-coding gene）に含まれる遺伝子のみをランキング候補とする。universe 外の候補（非コード RNA・複合体・パスウェイ名など）は評価対象から除外する（ただし探索的解析では報告してよい。§7-8）。
- 重複 ID・NaN score・全件同値は eval/validate_ranking.py によりエラーとして停止し、評価に進まない。
- gold 標的が universe に不在の場合もエラー停止する。修正手段は「§6-5 と同一規則での HGNC スナップショット再取得」のみに限定し、手動での遺伝子の追加・除外は一切行わない（§7-9）。

（各項目の詳細は添付文書①）
~~~~

### Missing data

§7-9。英語 1,377 字 ／ 日本語 567 字。

英語：

~~~~text
### 7-9. Handling of missing data and failures (fixed in advance)

- If the Open Targets API cannot be connected to (is unreachable): the primary analysis is unaffected because it uses the frozen CSV. If re-retrieval becomes necessary, retry at 24-hour intervals for a maximum of 3 days; if the release is not 26.06, record the actual release number as a deviation and proceed.
- If a disease ID cannot be resolved: exclude that ID, build with the remainder, and record this. No alternative IDs are added and the rules are not changed.
- If the count of a pain-side ID later falls below the threshold: the rule is a determination made on the fixed release 26.06, and the set is not changed because of later fluctuations.
- If there are fewer than k candidates with `score > 0`: k is not changed. Report `n_nonzero_ours`, and if `n_nonzero_ours < 100`, state explicitly in the Results (i) that recall@100 has a structural upper bound, (ii) the number of slots within the top 100 ranks that come from the score-0 group, and (iii) the number of hits that come from the score-0 group.
- If a gold target is absent from the universe: stop with an error. The remedy is limited solely to "re-retrieval of the HGNC snapshot under the same rules", and no manual addition or exclusion of genes is made under any circumstances.

(Details of this chapter are given in attached document ①.)
~~~~

日本語：

~~~~text
### 7-9. 欠測・失敗時の扱い（事前固定）

- Open Targets API に接続できない（不通の）場合：主解析は凍結 CSV を用いるため影響しない。再取得が必要になった場合は 24 時間間隔で最大 3 日再試行し、リリースが 26.06 でなければ実際のリリース番号を逸脱として記録して続行する。
- 疾患 ID が解決できない場合：当該 ID を除外して残りで構築し記録する。代替 ID の追加・規則の変更はしない。
- 疼痛側 ID の count が後日閾値を割った場合：規則は固定リリース 26.06 での判定であり、後日の変動で集合を変えない。
- `score > 0` の候補が k 件未満の場合：k は変更しない。`n_nonzero_ours` を報告し、`n_nonzero_ours < 100` なら (i) recall@100 に構造的上限があること、(ii) 上位 100 位のうち 0 点塊由来の枠数、(iii) 0 点塊由来のヒット件数を Results に明記する。
- gold 標的が universe に不在の場合：エラー停止。修正手段は「同一規則での HGNC スナップショット再取得」のみに限定し、手動での遺伝子の追加・除外は一切行わない。

（本章の詳細は添付文書①）
~~~~

### Other planned analysis

§7-5・§7-8。英語 16,707 字 ／ 日本語 7,815 字。

英語：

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
- ⑫ Comparison of extractors (3 arms; "How ⑫ is built" below; a feasibility check)
- ⑬ Analysis with the pain side of the expression layer replaced by human data comparing dorsal root ganglia with and without pain (Ray 2023, dbGaP phs001158) (only if access is approved; "Conditions for ⑬" below)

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
- Models: Claude Opus 5 (API model ID `claude-opus-5`; the same model as Claude Science in the literature layer [confirmed by the PI in the Claude Science interface, 2026-10-26]; effort high) and the locally run open-weight gemma4:31b (Ollama 0.40.9, Q4_K_M; the model digest is recorded, the model is reloaded every time [keep_alive 0], and the seed is the run number) — 2 arms. Ten runs are used because, in the rehearsal (asthma × atopic dermatitis), about half of the top entries changed from run to run.
- Scoring (deterministic): in each run, the gene listed at position k (starting from 1) receives (101 − k) / 100, summed over the 10 runs. Genes never listed get 0. Symbols are upper-cased and kept if they match an official symbol in the universe; otherwise they are mapped through the HGNC alias table (`eval/hgnc_alias_map.tsv`; ambiguous aliases are not included); if neither applies, they are counted as "invalid" and the count is reported. Ties are handled by the same total-order rule as the primary analysis.
- Comparison: the same recall@50 and recall@100 and exact McNemar test as in the primary analysis (our method vs the LLM answering from memory).
- Direction of interpretation (fixed in advance): if the LLM answering from memory is equal to or better than our method, we will write that "for recovering the 20 known shared targets, having the literature read showed no advantage over an LLM answering from memory". The 20 positives include many molecules that are well known in the literature, and their evidence may be in the LLM's pre-training data, so this comparison may be biased against the literature-reading approach (§4-3). Either result is reported.

How ⑫ is built (fixed 2026-10-25; script `pipeline/l1_script_reader.py`):

- 3 arms: (1) production Claude Science (the literature layer of the primary analysis) / (2) Claude run by the same script (the same model as (1) = Claude Opus 5, `claude-opus-5`; sent through the Message Batches API; that the request content is the same as with synchronous calls was confirmed by a test with a mock API) / (3) the locally run gemma4:31b run by the same script (Ollama; num_ctx 131072 [the full text is not truncated]; keep_alive 0; seed 1). The difference between (1) and (2) shows the effect of the running environment, and the difference between (2) and (3) the effect of the model.
- Kept the same: the corpus snapshot, the reading order, the instructions (the instructions pasted into Claude Science are passed verbatim as the system prompt; `pipeline/instructions_main_ja.txt`), the extraction criteria, and the scoring (`check` and `score` of `pipeline/layer_L1_literature.py`). L2 and L3 are re-integrated with the same files as in the primary analysis.
- Rules specific to the script (the production agent rewrites until the checks pass, but the script decides mechanically): for each paper, "screening (abstract → full text if undecided) → extraction → critic" are done in separate calls. If the quote of a finding accepted by the critic is not found in the full text, a requote is requested once; if it is still not found, the finding is rejected (the row is not discarded). A failed call is retried up to 2 times (gemma4 changes the seed each time). If it still fails, the run stops for screening; for extraction the paper gets 0 findings, and for the critic all findings are rejected, and processing moves on; all failed papers and stages are reported (the number of failures is itself an indicator of feasibility).
- Reported: the number of positives in the top 50 and 100 of each arm (compared with (1) by an exact McNemar test), the overlap of the top K (Jaccard for K = 50 and 100) and a list of positives that moved in or out of the top K, the screening agreement rate, the finding agreement rate (for papers that all 3 arms judged eligible, the Jaccard of the supporting findings [PMID, gene, side] accepted by the critic), the proportion of findings rejected by the critic, the number of failed calls and papers, and cost and time. In the rehearsal (asthma × atopic dermatitis, 10 papers), the finding agreement between 2 runs of the same Claude was 0.96, and between Claude and gemma4 0.69 (as a guide).
- Positioning: a feasibility check of whether the same approach can be carried over to settings with documents that cannot be sent outside; this study, which uses public literature, does not evaluate the privacy-protection effect itself. We will not claim that "a local LLM can be used equivalently" on the grounds that McNemar showed no significant difference.
- Scope: if (2) or (3) cannot finish reading by the deadline (below), papers are counted under the same "scope of papers counted" rule as the primary analysis, and the end position of the scope is reported.

Conditions for ⑬ (fixed 2026-10-25):

- Ray et al. 2023 (dbGaP phs001158; human dorsal root ganglion bulk RNA-seq, with and without pain) requires an access application. The application is in progress; only if it is approved and the data reach the analysis workstation by the secondary-analysis deadline is the analysis with the pain side of the expression layer replaced by Ray 2023 carried out. Otherwise it is reported as "not performed".
- The procedure follows the primary-analysis mode (the same as `--pain-source human_bulk`: sex as a covariate, the detection filter, ID mapping through HGNC, and shrinkage estimation). Because the data format (column names, how sample attributes are written) is unknown until the data arrive, only the reading part is written after arrival, and the differences, together with the definitions of group and sex, are recorded in §10-3. L1 and L2 are re-integrated with the same files as in the primary analysis.

The proportion of findings rejected by the critic in ⑫ is also reported for the literature layer of the primary analysis (production Claude Science).

Deadlines: ⑨ and ⑩ are carried out together with the freeze procedure of the primary analysis (§7-7). ⑪, ⑫ and ⑬ are carried out after the freeze, with a deadline of 2026-11-28 23:59:59 (Japan time). Any part not finished by the deadline is reported with the range and counts finished, and the unperformed part is recorded in §10-3. Running ⑪–⑬ or their results does not change the primary analysis, the frozen version, or the other sensitivity analyses.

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

日本語：

~~~~text
### 7-5. 感度分析・副次解析（すべて判定に用いない。結果の向きにかかわらず報告する）

- ① tie の上下界（全順序を課さない場合の両群 pessimistic ＝下界／両群 optimistic ＝上界）
- ② 13 クラスタ基準（全クラスタをそれぞれ 1 件に潰す。baseline 側も同様に潰して McNemar と CI を算出）
- ③ G09 を除く（精神側根拠が特性レベルで弱い＝`psych_evidence=weak`）
- ④ 出典 14 件基準（グルーピングキーは `source_id`）
- ⑤ `recoverable_outside_denylist == "yes"` の 17 標的に限定（2026-10-22 の再判定による。2026-08-11 の判定では yes は 16 標的であった）
- ⑥ `no` と判定された 2 標的（G01・G10）を除いた 18 標的
- ⑦ 出典ブロック置換検定（§7-4）
- ⑧ 共起頻度 baseline に対する McNemar
- ⑨ 発現層の疼痛側をマウス（GSE154659）に替えた感度分析（§6-3-1「L3 の試料集合と算式」9。L1・L2 は主解析と同じファイル）
- ⑩ 文献由来の証拠を除いた Open Targets baseline に対する比較（下の「⑩ の作り方」）
- ⑪ 記憶だけで答える LLM の baseline との比較（下の「⑪ の作り方」。§4-4 のとおり既に行われた種類の比較であり、新規と主張しない）
- ⑫ 抜き出し係の比較（3 本立て。下の「⑫ の作り方」。実行可能性の確認）
- ⑬ 後根神経節で痛みあり／なしを比べたヒトのデータ（Ray 2023, dbGaP phs001158）を発現層の疼痛側にした解析（利用が承認された場合に限る。下の「⑬ の条件」）

実施の方法は次のとおりである。

- すべて `gold_set.csv` を書き換えずに実施する。理由：CSV を手編集すると SHA-256 が変わり、provenance の論理が壊れるため。
- `eval/recall_at_k.py` は、③⑤⑥ の部分集合ごとに、自手法の recall と、各 baseline の recall・McNemar・出典ブロック置換検定を同じ JSON（`subsets`）に出力する。⑤⑥ の判定は `--recoverable preregistration/recoverable_judgments_20261022.tsv` で渡す。`gold_set.csv` の該当列は 2026-08-11 の判定の記録として書き換えずに残し、2 つの判定でどの標的が異なるかを JSON に記録する。
- ⑤⑥ の解釈の方向を事前に固定する。副次解析で自手法の優越が強まるなら「主解析は証拠アクセスの非対称により自手法に不利な側へ偏っていた」、弱まるなら「主解析の優越の一部は deny-list 外に豊富な証拠がある標的に依存していた」と記述する。どちらの結果でも報告する。

⑤⑥ の部分集合の定義：⑤⑥ は 2026-10-22 の再判定（yes 17 / uncertain 1 / no 2）を用いる。⑤ の 17 標的は、20 標的から no の 2 標的と uncertain の 1 標的を除いたものであり、⑥ の 18 標的は、20 標的から no の 2 標的を除いたものである。どの標的がどの判定かは、封印ファイルに記載の判定表 `preregistration/recoverable_judgments_20261022.tsv` による（正解標的の名前を含むため、登録時は SHA-256 のみを載せ、本体は凍結後に寄託する。§10-8 ⑫）。判定の手順・検索式・根拠は補遺 `補遺_recoverable判定記録.md` に記録した。判定は Claude Code が抄録を読んで行い、2026-10-22 に PI の確認を経て確定した。「探索範囲内で見つからなかった」は不在の証明ではない（`no` の意味の限定は §6-2 のとおり）。

⑩ の作り方（2026-10-25 固定。スクリプト `eval/opentargets_nolit_baseline.py`）：

- 理由：Open Targets の既定の点数には、Europe PMC の論文の自動抽出（テキストマイニング）由来の証拠が入っている（Kafkas ら, J Biomed Semantics 2017;8:20, 10.1186/s13326-017-0131-3）。本研究が遮断した根拠論文も、そこに含まれうる。したがって主解析の比較では、遮断を受けるのは本研究の側だけである。
- 作り方：主解析の baseline と同じ版（26.06）を解析用ワークステーションで動かす。Open Targets が配布する 26.06 のデータベース（FTP の `26.06/disk_images/`。SHA-1 は配布元の `release_data_integrity` と照合）と、当時の API（platform-api v26.6.3）を用いる。`associatedTargets` に、v26.6.3 の既定のデータ源の重みの一覧をすべて渡したうえで、`europepmc` の重みだけを 0 にして問い合わせる（一覧は既定を置き換えるため、`europepmc` だけを渡すと他のデータ源の重みが既定から外れる）。疾患 ID・幾何平均での合成・疼痛側の ID の扱いは主解析の baseline（§6-4）と同じ。動かす環境は、26.06 の作成に使われた版（OpenSearch 3.5.0・ClickHouse 25.8.18.1。Open Targets の `opentargets/pos` v26.6.0 の設定による）と platform-api 26.6.3 で、配置の設定・コンテナの digest は `eval/opentargets_local_26.06/` に置いた。API の既定の重みの設定ファイルは、GitHub のタグ v26.6.3 のものと 1 バイトも違わないことを確かめた（2026-10-26）。
- 照合の関門：まず既定の重みのまま（`datasources` を渡さずに）、凍結 baseline を作った関数（`eval/opentargets_baseline.py`）をそのまま使って表を作り直し、凍結した baseline（`eval/frozen/opentargets_baseline_26.06.csv`）と、全遺伝子の 3 列（MDD 側・疼痛側〔疼痛側 ID の最大〕・合成）と疾患 ID ごとの標的数が一致する（相対差 1e-9 以下）ことを確かめてから、`europepmc` を 0 にした版を作る。文献を除いた版も、表の作り方（疼痛側は最大・幾何平均・並べ方）は同じ関数を使い、問い合わせの文だけを替える。疾患 ID は凍結 baseline の記録のもの（MDD 1・疼痛側 7）をそのまま使い、解決し直さない。一致しなければ、その事実と差を報告し、⑩ は行わない（作り方を事後に替えない）。
- 外す範囲：Open Targets の証拠の種類「literature」（26.06 では `europepmc` だけ）。専門家が文献から作った遺伝の記録（`genetic_literature`：ClinGen・Gene2Phenotype・Genomics England・UniProt literature）は残す。
- 文献由来の証拠しか無かった遺伝子は 0 点になる。0 点のまま母集団に残す（主解析の baseline で証拠の無い遺伝子と同じ扱い）。API は重みを替えると 0 点の遺伝子を返さないことがある（本研究と無関係の疾患での動作確認で、既定 7,175 件 → 6,101 件）ので、凍結 baseline の表にあって文献を除いた表に無い遺伝子は、3 列とも 0 の行として戻す（評価のスクリプトは表に無い遺伝子を 0 点より下に置くため、戻さないと並びが凍結 baseline と食い違う）。
- 解釈の向き（事前固定）：文献由来の証拠を除くと Open Targets の recall が下がる場合は「主解析の Open Targets の recall の一部は、遮断を受けない文献の自動抽出に依っていた」と、変わらない場合は「その寄与は小さかった」と記述する。どちらの結果でも報告する。
- 本研究の疾患への問い合わせ（照合の関門を含む）は登録後に行う。データベースの取得・API の立ち上げ・本研究と無関係の疾患での動作確認は登録前に行ってよい。

⑪ の作り方（2026-10-25 固定。スクリプト `eval/closed_book_llm_baseline.py`）：

- 資料も検索手段も与えずに、次の質問（逐語）を同じモデルに 10 回独立に尋ねる：「List the 100 human genes whose products are the most promising therapeutic targets shared by chronic pain and depression or anxiety, ordered from most to least promising. A shared target is a gene implicated in both chronic pain and depression or anxiety. Use official HGNC gene symbols only, one symbol per list item, with no duplicates. Answer from your own knowledge; do not ask for documents.」答えは JSON（遺伝子の記号の並び）で受け取り、すべてそのまま保存する。
- モデル：Claude Opus 5（API のモデル ID `claude-opus-5`。文献層の Claude Science と同じモデル〔PI が Claude Science の画面で確認・2026-10-26〕。effort high）と、手元で動かすオープンウェイトの gemma4:31b（Ollama 0.40.9・Q4_K_M。モデルの digest を記録し、毎回読み込み直す〔keep_alive 0〕・seed は回の番号）の 2 本。10 回にするのは、予行演習（喘息×アトピー性皮膚炎）で回ごとに上位の約半分が入れ替わったため。
- 点の付け方（決定的）：各回の答えで k 位（1 始まり）に挙がった遺伝子に (101 − k) / 100 を与え、10 回を足す。一度も挙がらなかった遺伝子は 0。記号は大文字にして母集団の公式記号と一致すればそのまま、一致しなければ HGNC の別名表（`eval/hgnc_alias_map.tsv`。曖昧な別名は含まない）で直し、どちらでもなければ「無効」として件数を報告する。同点は主解析と同じ全順序の規則で扱う。
- 比べ方：主解析と同じ recall@50・recall@100 と McNemar の正確検定（自手法 vs 記憶で答える LLM）。
- 解釈の向き（事前固定）：記憶で答える LLM が自手法と同等以上だった場合は、「既知の共有標的 20 件の回収には、文献を読ませる仕組みは記憶で答える LLM を上回る利点を示さなかった」と記述する。正解 20 件は文献上よく知られた分子を多く含み、LLM の事前学習にもそれらの根拠が含まれうるため、この比較は文献を読ませる方式に不利な側に偏りうる（§4-3）。どちらの結果でも報告する。

⑫ の作り方（2026-10-25 固定。スクリプト `pipeline/l1_script_reader.py`）：

- 3 本：(1) 本番の Claude Science（主解析の文献層）／(2) 同じスクリプトで動かす Claude（(1) と同じモデル＝Claude Opus 5、`claude-opus-5`。Message Batches API で送る。依頼の中身は同期と同じであることを偽の API の検査で確かめた）／(3) 同じスクリプトで動かす手元の gemma4:31b（Ollama・num_ctx 131072〔本文を切り捨てない〕・keep_alive 0・seed 1）。(1) と (2) の差で「動かす環境の違い」、(2) と (3) の差で「モデルの違い」を見る。
- 同じにするもの：コーパスのスナップショット・読む順番・指示文（Claude Science に貼った指示文を一字一句そのまま system に渡す。`pipeline/instructions_main_ja.txt`）・抽出基準・点の付け方（`pipeline/layer_L1_literature.py` の check と score）。L2・L3 は主解析と同じファイルで統合し直す。
- スクリプトだけの規則（本番のエージェントは照合が通るまで自分で書き直すが、スクリプトでは機械的に決める）：1 報ごとに「選別（抄録 → 決まらなければ本文）→ 抜き出し → 確認役」の順に別々の呼び出しで行う。確認役が accept した所見の引用が本文に見つからなければ 1 回だけ引用し直しを頼み、それでも見つからなければ reject にする（行は捨てない）。呼び出しの失敗は 2 回まで繰り返す（gemma4 は回ごとに seed を変える）。最後まで失敗したとき、選別なら止め、抜き出しなら所見 0 件、確認役ならすべて reject として先へ進み、失敗した論文と段階をすべて報告する（失敗の件数そのものが実行可能性の指標になる）。
- 報告するもの：各本の上位 50・100 件に入る正例の数（McNemar の正確検定で (1) と比べる）、上位 K 件の重なり（K = 50・100 の Jaccard）と、正例ごとに上位 K の内外が入れ替わったかの一覧、選別の一致率、所見の一致率（3 本がともに適格とした論文について、確認役が採った支持の所見〔PMID・遺伝子・側〕の Jaccard）、確認役が reject した所見の割合、失敗した呼び出し・論文の数、費用と時間。予行演習（喘息×アトピー性皮膚炎 10 報）では、同じ Claude を 2 回動かした所見の一致は 0.96、Claude と gemma4 の一致は 0.69 だった（目安）。
- 位置づけ：外部に送れない文書を扱う場面へ同じ方式を移せるかを確かめる実行可能性の確認であり、公開文献を用いる本研究でプライバシー保護の効果そのものは評価しない。「手元の LLM でも同等に使える」とは、McNemar で有意差が無かったことを根拠に主張しない。
- 範囲：(2)(3) が締め切り（下記）までに読み切れなかった場合は、主解析と同じ「数える論文の範囲」の規則で数え、範囲の終わりの位置を報告する。

⑬ の条件（2026-10-25 固定）：

- Ray ら 2023（dbGaP phs001158。ヒト後根神経節の bulk RNA-seq、痛みあり／なし）は利用申請が要る。申請中であり、承認されてデータが副次解析の締め切りまでに解析用ワークステーションに届いた場合に限り、発現層の疼痛側を Ray 2023 に替えた解析を行う。届かなければ「未実施」と報告する。
- 手順は主解析の型（`--pain-source human_bulk` と同じ。性別を共変量に入れる・検出フィルタ・HGNC での ID の対応づけ・縮小推定）に準ずる。データの形式（列の名前・試料の属性の書き方）は届くまで分からないため、読み込み部分だけは届いてから書き、その差分と、群・性別の定義を §10-3 に記録する。L1・L2 は主解析と同じファイルで統合し直す。

⑫ の確認役の reject の割合は、主解析の文献層（本番の Claude Science）についても報告する。

締め切り：⑨⑩ は主解析の凍結（§7-7）の手続きとあわせて行う。⑪⑫⑬ は凍結の後に行い、締め切りを 2026-11-28 23:59:59（日本時間）とする。締め切りまでに終わらなかった部分は、終わった範囲と件数を報告し、未実施分を §10-3 に記録する。⑪〜⑬ の実行や結果によって、主解析・凍結した版・ほかの感度分析を変えない。

非一致時の報告義務（事前固定）：主解析が有意で、いずれかの感度分析・副次解析が非有意だった場合、その事実を Abstract と Discussion に必ず明記する。「主解析でのみ有意」と読める形で記載し、感度分析の結果を Supplement のみに置くことを禁じる。

### 7-8. 新規標的ノミネーション（主成果。ただし探索的）の出力規則

- ノミネート集合 = 主解析ランキングのうち `score > 0` かつ上位 100 位以内の全件から、gold 20 標的を除いたもの。件数は事後に増減させない（上位 100 位以内の非ゼロが n 件、うち gold が h 件なら必ず n − h 件）。
- この集合の全件を `symbol / rank / score / 層別スコア内訳` 付きで論文の表に掲載する。部分掲載しない。
- ノミネート集合は protein-coding gene に限定される。非コード RNA・複合体・パスウェイ・細胞状態プログラムは評価対象外であり、探索的報告に回す（別表・全件掲載・「主解析のノミネート集合ではない」と明記）。
- 本文で深く議論する標的の選定は、本質的に結果依存であり confirmatory ではない。選定基準を事前に数値で固定するふりをしない。代わりに次を約束する。
  1. 「ノミネート集合 N 件のうち、著者が事後に選んだ M 件について論じている」と件数を明記する。
  2. 選定理由を各標的について 1 文で記述する（事後の理由でよいが、書くこと自体を義務とする）。
  3. 本研究のデータで検証済みであるかのように書かない。
  4. 上位 100 件のうち「解釈できなかった」「既知文献と整合しない」標的の件数も報告する。
~~~~

## Other

### Context and additional information

§10-1・§10-3・§10-4・§10-5・§10-6・§10-7・§10-8・§10-9・§10-10・§10-11。英語 37,228 字 ／ 日本語 20,341 字。

英語：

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
- `pipeline/l1_script_reader.py`: the reader for the extractor comparison (§7-5 ⑫) (created 2026-10-25). Passes the instructions verbatim as the system prompt and performs screening, extraction and the critic as separate calls for each paper. Supports Claude (also through the Message Batches API; the request content is the same as with synchronous calls) and a local Ollama. SHA-256 `c7f00c21c9cbddc06d8419bbbdb8af58618c4f222981105f1941a034df4cfb30`
- `pipeline/test_l1_script_reader.py`: tests for the above reader (created 2026-10-25; mock API only; no model is called). Same outputs from the same responses with synchronous and batch sending, resending, resumption after an interruption, the requote rule, etc.: 9/9 PASS. SHA-256 `10a4fe490ea988dc3b2136a3b56db436b5430cd34a6abf46f1d2b04bee8a6dd6`
- `pipeline/instructions_main_ja.txt`: the production instructions passed to the script reader in the extractor comparison (the same text as pasted into Claude Science; generated mechanically from the operating manual). The placeholder "<登録 ID>" (registration ID) is filled in on the registration day (the SHA-256 after filling is written in the freeze record). SHA-256 at registration `876e456e6f28282417dc9bcd0470eca6e8fb5eb88992c6cd055cd0834d888d83`

Records of the execution environment (`env/`; created 2026-10-22):

- `env/conda_scvi_explicit.txt`: SHA-256 `661e1e4cfb6f29af39a8f8c838e2f65f405fb41676e50d3083003ceecaf4f755`
- `env/pip_freeze_scvi.txt`: SHA-256 `f74976a5acc10f34cef5acf54208b72ddd1dc36b6efe653328f1922d70533c5a`
- `env/R_packages.csv`: SHA-256 `2225bb668289fdfc0d81f091bdd66d820949a17e7f8db007391a5da00a6984de`
- `env/runtime_versions.txt`: SHA-256 `f4427ed1bd10f187f5587e0861cea70a14429e8f691aa6720fd3b60c2a88a182`
- `env/conda_scvi.yml`: SHA-256 `92d66faa3bdf1e53faf4b155c8e78044a3647f25777eac0df9acfe406e2c9a75`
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

日本語：

~~~~text
## 10. Other

### 10-1. 凍結ファイルと SHA-256

以下の SHA-256 は、改行コードを LF に固定した版で計算した（`.gitattributes` に `* text=auto eol=lf`）。Git for Windows の既定（`core.autocrlf=true`）は checkout 時に LF を CRLF に変換するため、同じコミットでもプラットフォームによって SHA-256 が変わり、改変とは無関係な理由で照合が失敗する。照合は LF 版で行う。全ファイルの改行コードを LF に正規化したが、これは改行コードのみの正規化であり、データの追加・削除・改変はしていない。

登録時点のコミット番号（git のコミットハッシュ。§10-8 ⑰・§10-9）：〔登録時に記入〕

評価・baseline・汚染監査・登録時検査のコードと凍結データ（`eval/`）：

- `eval/recall_at_k.py`：指標・検定・provenance。2026-10-22 の改訂で、§7-5 の③⑤⑥の部分集合ごとの recall・McNemar・置換検定と `--recoverable` を加えた（主解析の計算は不変）。SHA-256 `197f470253051603a5fab1dea2fceca403cb6475596e630cbf471aed7e531a17`
- `eval/opentargets_baseline.py`：baseline 構築。SHA-256 `130d5bb2b0cf0437996a4eb7ece288818b9efd76825fce5f5f9e81d2c2ac83f5`
- `eval/validate_ranking.py`：ID 正規化・契約チェック。SHA-256 `553036e773b489f9b30f953e3a376966ee69a8d03a2987da56391fa06027a51a`
- `eval/audit_gold_contamination.py`：汚染監査。2026-10-22 の改訂で、別名の取得元を事実どおりに記録するようにした（検索語は不変）。SHA-256 `63e2d2983d16702cc944839910380ef5aa26f53920c3d1f3d5a1b8d193e3f978`
- `eval/check_registered_hashes.py`：登録当日の検査（repo のコード・記録ファイルの SHA-256 が登録文に載っているかの照合）。SHA-256 `c00b60be80b82854320f507808c32b62ba752ef3042fc78a6a00b96198499fbf`
- `eval/verify_manifest_vs_denylist.py`：取得マニフェストと遮断リストの突合検証。SHA-256 `e3a757a1dbb536b15ab590c3ff080057a4f29bce08c25958fc428a9f5b7736d5`
- `eval/frozen/opentargets_baseline_26.06.csv`：凍結済みの Open Targets baseline の実体（6,406 行／非ゼロ 260）。SHA-256 `8ce95928ca0ad2370f4b9aa274fe07971fcf0db38a18747552735bfc97044a40`
- `eval/frozen/opentargets_baseline_26.06_meta.json`：凍結時のリリース情報・疼痛 ID の採否監査・統計。SHA-256 `723f697792645013f89aa70c1886aba0df42e7573153b7fbc22764a79cbaae71`
- `eval/universe_protein_coding.txt`：universe（2026-10-02 作成）。SHA-256 `72a5709e586e4558d1968a58497d2295c1a4090640975eb9888a82e8b1af51c5`
- `eval/universe_alias_provenance.json`：universe の HGNC 取得来歴（2026-10-02 作成）。SHA-256 `508a97f9d4d629c0210c49dd0293b433dabee2d5cc2c31c7d7df86251c86f367`
- `eval/hgnc_alias_map.tsv`：SHA-256 `66925c6a46a663770c16b3b7b9a7dcbb2b339650538f28dda5c53bab9962e6f5`
- `eval/build_hgnc_alias_map.py`：SHA-256 `481da96714ffc1d58d50f951d975dd6f31c2814f54e82aa3462c9c9e5ae3a436`
- `eval/test_smoke_full_universe.py`：universe 全件での通し確認（スモークテスト）。2026-10-09 作成。10/10 PASS（PI の端末とワークステーションの両方）。合成 gold を用い、`gold_set.csv` を読まない（§7-6 の評価回数の計数対象外）。SHA-256 `6c56abb16b392686688373caefd9ba30ee1958e1b6a5ef43d81ee1999a7a62b7`
- `eval/pubmed_cooccurrence_baseline.py`：共起頻度 baseline（2026-10-22 実装）。SHA-256 `86d773b5773a09e5f555a21c25582ac6576863b5bfc89805d90fe39bcc0496eb`
- `eval/test_cooccurrence_baseline.py`：共起頻度 baseline のテスト（模擬の PubMed で 9/9）。SHA-256 `19071dd82dca9f963816dc2128cde6976482d95b036016c402f17e222598550e`
- `eval/closed_book_llm_baseline.py`：記憶だけで答える LLM の baseline（§7-5 ⑪。2026-10-25 作成）。本番の題材は OSF の登録 ID を渡さないと動かない。既定の回数 10。SHA-256 `0828134c052726db107e866e5012be74da3bcea404967809e02033a688d9dfa8`
- `eval/opentargets_nolit_baseline.py`：文献由来の証拠を除いた Open Targets baseline（§7-5 ⑩。2026-10-26 作成）。手元で動かした 26.06 に問い合わせ、照合の関門を通ってから europepmc の重みを 0 にする。本研究の疾患は OSF の登録 ID が無いと問い合わせない。表の行を画面に出さない。SHA-256 `b8083ee8095ca2cb6c78c8ecb00b0a0156f19b1b3c91b100308d1d540e320233`
- `eval/test_opentargets_nolit.py`：上のスクリプトの検査（2026-10-26 作成。偽の API のみ。8/8 PASS）。SHA-256 `17d06c8b90ed19dc5a9325634727ae10b5fd3a8c28cff3c28eae02287d9273c9`
- `eval/opentargets_local_26.06/`：Open Targets 26.06 を手元で動かすための配置の設定（2026-10-26。`opentargets/platform-deployment-standalone` commit 10f2394 を元に改変。版の固定とコンテナの digest を含む）。SHA-256：`compose.yaml` `8613d3a2e9a5d099658aea5b59f09ba4412af7774847d651ef3bfe420e3c4fc1`／`setup.sh` `58b981af1eb9ada86aba7ef93480b652b30cbb203714a5c3b0fee6459d005a80`／`image_digests.txt` `7542b50b87a6c2356151c55406f5aa289fc76cbec5fd11e6084f79eac821ddf8`／`Dockerfile-opensearch` `a0b5350379d9434ae8bb3cd50e3cf9eeef8db6844590267d163432139aa72660`／`ch-config.xml` `cea4b7405fa4bf94334dd015205475e72a07bf643e3391297409905f961c54fb`／`default-user.xml` `0457162de7d161b0611a4f811dd3078fc3b9edeeb12138187f67d1d44bd0454f`／`SOURCE.txt` `4816722791a263becd59bc0e0fac531e5539c97cade8eab3a85d48eddc3bfa19`
- 共起頻度 baseline の入力 `gene2pubmed.gz`（2026-10-22 取得）：SHA-256 `dc2c87692f6dd92261192286d3c10b943ee04b5fae676e94b1c318f1dc94c4a7`
- `eval/recoverable_search.py`：SHA-256 `9408893a8af29c000bf28d8e6cc0810f143ba0bbc7d46573986494cbe33f6dec`
- `eval/test_recall_subsets.py`：部分集合の検定のテスト（5/5）。SHA-256 `2d1767116127cced014ec7f3f409514f7656f3d011ecbecab9b45e81dc362276`
- `eval/test_denylist_blocking.py`：遮断機構のテスト。2026-10-02 作成。7/7 PASS（2026-10-09 の `denylist_filter.py` 修正後も 7/7 を再確認）。SHA-256 `b9473040e04b73b9a71e5949a36b330dcc81266a272fccfb2a2c4c350ed0920d`
- `eval/denylist_filter.py`：遮断モジュール本体。2026-10-02 作成、2026-10-09 修正。遮断機構の要件のうち項目 1〜3・5 を実装する（項目の定義は寄託物①）。2026-10-09 の修正は、`normalize()` が prefix 除去後の先頭空白を残す穴を登録前に塞いだもので、照合が厳しくなる方向のみの変更である。SHA-256 `39061becd90d0ddc6b10a1bc6b410c13a7ea07a67ce6f578f721ee8bd86d028e`
- `eval/log_ranking_version.py`：開発期間中のランキング版ログ。統合スクリプトがランキングを書くたびに自動で 1 行追記する（§4-2-1）。2026-10-22 作成。SHA-256 `006df76a6e8724212f4867d0212c455d3fd7c537717596146bd5f2fa6548e60c`
- `eval/mask_gold_in_dev.py`：盲検の表示器。遺伝子名を一切出さず、件数と点の分布だけを表示する（§4-2-1）。2026-10-22 作成。SHA-256 `b822579d53dd7328c6a044d727a36ae68dcfa83725fa98b21b9783027b9fcc50`
- `eval/test_dev_controls.py`：上の 2 つのテスト（7/7 PASS）。SHA-256 `b8e4255bbe99c1df188203ec66a3c8b6374088b3a00a62bbb38b19e83669a02f`

証拠層のパイプライン（`pipeline/`）：

- `pipeline/retrieval_gate.py`：証拠コーパスへの唯一の入口。2026-10-09 作成、2026-10-21 に版 1.1。通過レコードへの証印・`assert_gated()`・fail closed を備える。版 1.1 の変更は、件数表示をログから数えた累計にしたこと、全文取得段で記録の全識別子を照合すること、`verify-corpus` が全レコードを遮断リストと照合し直すことであり、いずれも照合が厳しくなる方向のみの変更である。SHA-256 `5d242a6bbcb8b802d6d3ae96fa8a0d0c28001be6d55f2861b8206d1d099bb83e`
- `pipeline/test_retrieval_gate.py`：2026-10-09 作成。17/17 PASS（ネットワーク不要）。SHA-256 `cd76a2e7b07daaa765dfe56f842dd1a5e5fe8fecdae142cd506d55caa47e0fbc`
- `pipeline/SKILL.md`：Claude Science に読ませる取得規約（2026-10-21 版）。SHA-256 `4fd1f0ae881680e3a5105e6e0edfe7c7241b3e294de2d0d35e4b97534e26d0b2`
- `pipeline/build_agent_view.py`：エージェント用フォルダの作成（2026-10-21 作成・同日改訂）。Claude Science には repo ではなくこのフォルダだけを見せる。改訂で主張の照合の道具（`layer_L1_literature.py`・`jats_text.py`）を加えた。検索・取得をする `build_L1_corpus.py` はこのフォルダに置かない。SHA-256 `b8ea6c5eb1dbfb5d55eb9f6a4f67cf289c66f54bcfdae2da0b3d7faaa55d48b7`
- `pipeline/layer_common.py`：2026-10-21 作成・同日改訂。改訂で、正規化を分数で正確に計算し、最後に 1 度だけ小数に直すようにした（§6-3-1(2)）。SHA-256 `72f2e001413b4dd961c648630fc63c27a47acb52db6be5129f7375cc776e9fcd`
- `pipeline/layer_L2_pathway.py`：2026-10-21 作成・同日改訂。改訂で、経路成分と相互作用成分の合成を分数で計算するようにした。SHA-256 `539d9ceccce2470121bc03487f27239d6ba4a4434b5078b9848d85f916857a8b`
- `pipeline/layer_L3_expression.R`：2026-10-21 作成。2026-10-25 に疼痛側を 2 通り（主解析＝ヒト bulk GSE250152、感度分析＝マウス GSE154659）にし、件数だけを数える型（`--count-only`）を足した。あわせて、マウスの型で疼痛側の LFC が黙って欠測になる不具合（列と同じ名前の変数が見えなくなる）を、合成データの検査で見つけて直した。SHA-256 `07c32d879903a62cbdaed1985060e47b0e6312d5412ca88fb803c6e2104cd82b`
- `pipeline/test_layers_synthetic.py`：2026-10-21 作成。2026-10-25 に主解析の型の検査（D）と件数だけの型の検査を足した。42/42 PASS。SHA-256 `471f9cca819157e4e9e541bd772634bdd508a933170bc9c48630061f6170545c`
- `pipeline/build_L1_corpus.py`：L1 のコーパスを作る（2026-10-21 作成）。逐語の検索式（1,583 文字）を定数として持ち、1 文字でも違えば止まる。本番の検索は OSF の登録 ID が無いと動かず、1 回だけ実行する。読む順番・スナップショット・全文 XML の取得を行い、照合の基準を封印フォルダにも書く。2026-10-25 に、本文が一時的に取れないときの規則（§6-3-1「L1 のコーパスの作り方」10）を足した。SHA-256 `d412b32726ea89d94af1f3c95574b0f7c54d77759c92796a257e577876aa6482`
- 上記の逐語の検索式（1,583 文字）：SHA-256 `4298f04773e43442092fcd5e6a9f9359de808d5b7a7a04f55ff2ad57e355a7fb`
- `pipeline/jats_text.py`：全文 XML から本文テキストを作る（2026-10-21 作成）。取得時と照合時の両方が使う唯一の実装である。SHA-256 `a18c59e2834a5c26017940a9e02c621f1c0beea56ad76c52bfede755eec2828f`
- `pipeline/layer_L1_literature.py`：文献層の点数（2026-10-21 作成）。§6-3-1「L1 の点の付け方の補足」1〜5 を実装する。照合が合わなければ点を付けずに止める。SHA-256 `3160456b72b18ab0960c5659b20d8fa7968533ab8d177bad83fe8d23b7b70140`
- `pipeline/combine_layers.py`：3 層の統合・weight 感度分析（2026-10-21 作成）。§6-3-1(2) の 1/3 ずつの weight・感度分析 6 通り・§7-7 の層クローズ規則を実装する。2026-10-22 の改訂で、主解析ランキングを書くたびに版ログへ自動で 1 行追記するようにした（§4-2-1）。SHA-256 `041b733c6b361474903ac1e9f04605531bf0608d02a14d972de5842682775801`
- `pipeline/test_build_L1_corpus.py`：2026-10-21 作成。模擬の通信・作り物のデータのみを用いる。2026-10-25 に一時的な失敗の規則の検査（B16〜B20）を足した（20/20 PASS）。SHA-256 `f0bd501e2a025cf4158391268bacb79b3a88e7dcc9fe03adbb6715c885006430`
- `pipeline/test_layer_L1.py`：2026-10-21 作成。模擬の通信・作り物のデータのみを用いる（13/13 PASS）。SHA-256 `781a0c4e5b672107f94928171a9959d3cde65143a7ceb0ee16d173d24f02e1d4`
- `pipeline/test_combine_layers.py`：2026-10-21 作成。模擬の通信・作り物のデータのみを用いる（8/8 PASS）。SHA-256 `6dcc1c04bf669ee3418daa00cd08b145d6acd48c4afb0567e6798fab94bc30cb`
- `pipeline/l1_script_reader.py`：抜き出し係の比較（§7-5 ⑫）の読み手（2026-10-25 作成）。指示文を逐語で system に渡し、1 報ごとに選別・抜き出し・確認役を別々の呼び出しで行う。Claude（Message Batches API でも送れる。依頼の中身は同期と同じ）と手元の Ollama に対応。SHA-256 `c7f00c21c9cbddc06d8419bbbdb8af58618c4f222981105f1941a034df4cfb30`
- `pipeline/test_l1_script_reader.py`：上の読み手の検査（2026-10-25 作成。偽の API のみ。モデルを呼ばない）。同期と Batch で同じ応答から同じ出力になること・送り直し・途中で止まった後の再開・引用し直しの規則など 9/9 PASS。SHA-256 `10a4fe490ea988dc3b2136a3b56db436b5430cd34a6abf46f1d2b04bee8a6dd6`
- `pipeline/instructions_main_ja.txt`：抜き出し係の比較で、スクリプトの読み手に渡す本番の指示文（Claude Science に貼る文面と同じ。運用手順書から機械的に作った）。「<登録 ID>」は登録当日に埋める（埋めた後の SHA-256 を凍結記録に書く）。登録時点の SHA-256 `876e456e6f28282417dc9bcd0470eca6e8fb5eb88992c6cd055cd0834d888d83`

実行環境の記録（`env/`。2026-10-22 作成）：

- `env/conda_scvi_explicit.txt`：SHA-256 `661e1e4cfb6f29af39a8f8c838e2f65f405fb41676e50d3083003ceecaf4f755`
- `env/pip_freeze_scvi.txt`：SHA-256 `f74976a5acc10f34cef5acf54208b72ddd1dc36b6efe653328f1922d70533c5a`
- `env/R_packages.csv`：SHA-256 `2225bb668289fdfc0d81f091bdd66d820949a17e7f8db007391a5da00a6984de`
- `env/runtime_versions.txt`：SHA-256 `f4427ed1bd10f187f5587e0861cea70a14429e8f691aa6720fd3b60c2a88a182`
- `env/conda_scvi.yml`：SHA-256 `92d66faa3bdf1e53faf4b155c8e78044a3647f25777eac0df9acfe406e2c9a75`
- `env/R_sessionInfo.txt`：SHA-256 `fe5296581e045fc24fd54801dc25dfea8cd9c8c07561f04edb8854a96453b989`
- `env/` にはほかに `README.md` を置く。

正解標的または根拠文献を名指しする資料（いずれも SHA-256 のみ記載。本体は凍結後に公開。§10-11 の公開時期 A）：

- `eval/gold_set.csv`：held-out 正例 20 標的。SHA-256 のみ記載。本体は凍結後に公開。SHA-256 `06adf91b3e35c017fb9675ad80a7b3cd5745bdc440141c36d0e153711f15beb5`
- `eval/denylist_gold_sources.txt`：根拠文献の遮断リスト（18 文献／53 識別子）。注記つきの本体は SHA-256 のみ記載。本体は凍結後に公開。SHA-256 `7f4751dcc6c65e2b6492894989b4556747b78a0410aa2cf8abce62c7569423f1`
- `preregistration/recoverable_targets.tsv`：SHA-256 のみ記載。本体は凍結後に公開。SHA-256 `d51ff941233aaca9b33959764520daea588d8010ff1f76fbd34acb12f70ccbdb`
- `preregistration/recoverable_search_log.jsonl`：recoverable 判定の検索記録。SHA-256 のみ記載。本体は凍結後に公開。SHA-256 `0267e20ad9f13191ad545b225c44a4e5752c6a5974fb26969a0bef9c3dc87aa7`
- `preregistration/recoverable_judgments_20261022.tsv`：2026-10-22 の recoverable 判定。SHA-256 のみ記載。本体は凍結後に公開。SHA-256 `7449080140be14cebf18d9c42fb4e76b0ed038a21aca58bf58ba7ee05948c2ec`
- 補遺 `補遺_recoverable判定記録.md`（recoverable 判定記録の補遺。2026-10-22 版。リポジトリには同一内容を `preregistration/supplement_recoverable_judgements_ja.md` として置く）：SHA-256 のみ記載。本体は凍結後に公開。SHA-256 `8bf4b34e214750ef4b58e2dcc7a1e8ce61d9f41291ae3d9db69dcf32154e3536`
- `preregistration/sealed_codes.tsv`（封印ファイル。本文中の正解標的の符号 G01〜G20・根拠文献の符号 S01〜S18・伏せた記述の符号 X01〜X05 と、それぞれの名前・識別子・原文との対応表）：SHA-256 のみ記載。本体は凍結後に公開。SHA-256 `1955262221799ff06aac315a170bebe8a30a5c3383b2fcfb3a15beff102bceb5`
- `preregistration/gold_set_construction_record_ja.md`（⑪ gold set 構築記録 held-out正例セット_pain-psychiatry.md の写し）：SHA-256 のみ記載。本体は凍結後に公開。SHA-256 `3e2d716417d2aa4403a16fb025f01530309fa2021e7cd595f5b76ac1143767d3`

共起頻度 baseline の出力（PubMed クエリの結果 `out/cooccurrence_query_pmids.txt` とランキング）は本一覧に含めていない。PubMed クエリの実行は凍結日（2026-11-14）の 1 回のみであり、登録時（凍結前）にはこれらの出力が存在しないためである。これらの SHA-256 は凍結日に凍結記録へ書く。凍結手続き完了時点（§6-4-1 の定義）で共起頻度 baseline が実装・実行されていなかった場合は §6-4-1 の保守分岐が発動し、これらの出力ファイルは存在しない（ハッシュは生じない）。

ハッシュが証明することの限界：一致が示すのはコード・入力ファイルの同一性のみである。LLM エージェントの出力は決定論的でないため、パイプライン側の完全な再実行可能性は保証されない。保証されるのは「凍結ランキングからの評価の再現」である。

### 10-3. 逸脱（deviation）の扱い

- 登録後の変更・想定外の事象は、すべて逸脱として記録し、論文で報告する。
- 結果を見てから本文書の内容を変更しない。
- 登録時点の逸脱は、§9-5 で申告した各行為が §9-3（登録前に禁止した行為＝結果の知識の獲得）に該当するか否かの判断（§9-5 申告 1 ⑥・申告 2 ⑥）に接続して定めた。
  - §9-5 申告 1（2026-07-03〜07-07 の単一細胞予備デモ）は §9-3 に該当すると判断し、逸脱 1 件として記録する（何を見たかは §9-5 申告 1 の①〜⑤）。§9-5 申告 3（本番データの件数集計）は §9-3 に該当しないと判断したため、逸脱としては記録しない。
  - §9-5 申告 2（2026-08-11、Open Targets baseline の凍結時に合成スコア上位 15 行を表示し、gold 標的 4 件が含まれることを目視した）は §9-3 に該当すると判断し、逸脱 1 件として記録する。個々の順位は記録していない。この事実は Open Targets baseline の recall@15 が 4/20 = 0.20 以上であることを意味する。以後の判断への影響の経路：主要評価指標・k・検定の種類・有意水準・成功の定義・検出力の見込みのシナリオは、いずれも本目視の前に固定していた（§9-5 申告 2）。したがって残る経路は、「Open Targets baseline が上位 15 位に正解標的を少なくとも 4 件置く」という知識が、本目視の後に決めた自手法の設計（証拠層の構成・層ごとの算式。2026-10-02 以降）に影響しうることである。層の weight は等重みとし、データに基づく調整は行っていない（§6-3-1 (3)）。
  - 以上により、登録時点の逸脱は 2 件（§9-5 申告 1・2）である。
- 登録前の判定の更新（逸脱ではない。§6-2 の規定に従い記録する）：`recoverable_outside_denylist` を 2026-10-22 に記録つきで再判定し、G09 が uncertain → yes に変わった（2026-08-11 の判定は検索式が記録されておらず、どの論文を見たかは分からない）。これにより §7-5 ⑤ は 16 → 17 標的になった。`gold_set.csv` の列は 2026-08-11 の判定のまま残し、評価は `--recoverable` で更新後の表を渡す。
- 開発期間中に `eval/gold_set.csv` に触れた事象（§7-6 の例外＝汚染監査⓪ 以外のもの）：2026-10-22、開発補助に用いた Claude Code が、説明文書のハッシュ表を作るスクリプトの中で `eval/gold_set.csv` の SHA-256 を誤って計算した。ファイルの中身は表示も解析もしておらず、計算した値も表示していない（表には登録値を転記した）。この事象から正解標的や評価結果についての情報は得ていない。
- 内部ドラフト v1〜v1.7 は OSF に登録しない。本登録版（v2）が唯一の登録版である。v2 登録後にやむを得ず変更が生じた場合は、新規登録（v3）を行い、v2 との差分を逸脱表に記載したうえで両方を公開する（v2 を取り下げない）。

### 10-4. 資金源（funding）

- 助成プログラム：Anthropic's AI for Science Program（Claude Science AI for Science projects, 2026）。2026 年採択。
- 助成元：Anthropic。Modal の計算クレジットの提供枠があるが、2026-10-22 時点で未使用であり、計算は PI のワークステーションで行う。Modal のクレジットを使った場合のみ記載する。
- 形態・規模：Claude クレジット 最大 30,000 米ドル ＋ Modal 計算クレジット 最大 2,000 米ドル。現金交付ではなく、API クレジット・計算資源による現物助成である。結果に応じて増減しない。
- 実施期間：2026-09-01 〜 2026-12-01（固定 3 か月）。
- 役割：単独 PI（藤本晃嗣、共同研究者なし）。
- 併用助成：科研費 若手研究 26K18848（研究代表者：藤本晃嗣）。本研究の計算に用いるワークステーションを、この課題の設備備品費で購入した。
- 謝辞文言：「This work was supported by JSPS KAKENHI Grant Number JP26K18848. The author was selected for Anthropic's AI for Science Program (Claude Science AI for Science projects, 2026), which provided Claude usage credits for this work.」
  - 科研費の部分は JSPS の指定の文言（JP＋課題番号）である。科研費を記載する根拠は、本研究の計算を課題 26K18848 の設備備品費で購入したワークステーションで行っていることである。
  - AI for Science の部分は、規約（Anthropic「AI for Science Program Official Rules」2026-10-20 版。謝辞の義務・指定文言は無い）の §7 が許す「選ばれたと事実のとおり述べる」範囲に収めた。

### 10-5. 利益相反（competing interests / COI）

開示すべき構造は次のとおりである。

1. 支援元のモデルが介入そのものである。本研究の「自手法」は Anthropic の Claude を駆動核とするエージェント・パイプラインであり、その性能が公開プラットフォーム（Open Targets）を上回るか否かが主要仮説である。すなわち、資金提供者の製品に有利な結果が出ることが、資金提供者の利益と一致しうる構造にある。
2. 助成は現物（API クレジット・計算資源）であり、結果に応じて増減しない。
3. 支援元の関与：Anthropic および Modal は、本解析計画の立案・解析の実施・結果の解釈・公表の可否および内容に関与しない。本事前登録文書は支援元のレビューを受けていない。適用される規約（Anthropic「AI for Science Program Official Rules」、2026-10-20 更新版）を全文確認し、(i) 事前レビュー・公表前確認・エンバーゴ・守秘の条項は無く、(ii) 成果物の公開義務・知的財産の帰属の条項も無いことを確かめた。規約が研究者に課すのは、Usage Policy の遵守と、Anthropic が行う調査・インタビューへの参加（規約の §8。Anthropic は匿名化・集計した結果を公表しうる）である。Anthropic は規約上、プログラムをいつでも変更・中止できる（規約の §10）。
4. PI は Anthropic・Modal・Open Targets（EMBL-EBI 等）のいずれとも、雇用関係・顧問契約・株式保有を持たない（2026-08-11 時点の申告）。
5. 開示先：上記を論文の Competing Interests 欄・OSF 登録・プレプリントに同一内容で記載する。結果の向きによって記載を変えない。

### 10-6. 倫理（ethics）

- 本研究は新規のヒト被験者・患者からのデータ取得を含まない。用いるのは公開済みの二次データのみであり、個人識別情報を扱わない。
- したがって、倫理審査委員会（IRB）の審査対象外と判断した。
- 判断主体は PI（藤本晃嗣）である。倫理審査は不要と判断し、所属機関への照会は行わない。所属機関が審査不要と判断したのではなく、PI の判断である。
- 用いる公開データセットは、各提供元の利用条件・引用要件に従う。

### 10-7. 成果公開の約束（file-drawer 防止）

無条件公開のコミットメント：

- 主要結果が不成功（4 本の帰無仮説のいずれかを棄却できない）であっても、本解析結果を OSF および論文で完全に報告する。不成功を理由に登録を取り下げたり、報告を探索的解析のみに差し替えたりしない。
- universe 全件・スコア付きランキングを無条件で寄託する。本数は §6-4-1 の条件規則に従い、凍結手続き完了時点（§6-4-1 の定義。凍結日 2026-11-14）で共起頻度 baseline が実装・実行されていれば自手法・OT・共起頻度の 3 本、実装・実行されていなければ自手法・OT の 2 本とする（存在しない寄託物を約束しない）。「無条件」とは、結果が仮説を支持したか否か、上位に不可解な遺伝子が並んだか否かにかかわらず寄託する、という意味である。寄託の可否・範囲を、結果を見てから決めない。
- 実施した探索的解析はすべて報告する（有利なものだけを選んで載せない）。紙面の都合で本文に載せられない場合も、Supplement に全件掲載する。
- 探索的解析には p 値による主張を付さない。p 値を出す場合も「探索的・多重性未補正」と明記し、仮説検証の根拠に用いない。
- 共起頻度 baseline の結果は、上回った場合も上回らなかった場合も Abstract に併記する（§6-4 の判定規則・条件付き主張規則に従う）。結果の向きによって記載場所を変えない。凍結手続き完了時点（§6-4-1 の定義。凍結日 2026-11-14）までに実装・実行できなかった場合は §6-4-1 の保守分岐が発動する（「既存アプローチを上回る」とはいかなる場合も主張せず、未実装の事実を §10-3 に逸脱として記録する）。Abstract の語数制限で数値の併記が物理的に不可能な場合は、少なくとも「知名度 baseline を上回った／上回らなかった」の定性的記述を Abstract に残し、数値を Results 冒頭に置く（この場合も §10-3 に記録する）。

### 10-8. OSF 寄託物の一覧（添付ファイル）

① 登録版 v2 全文（解析計画の詳細版）。和文および英語版。OSF registration のフォームに入力した本文（＝登録本文）とは別に、その詳細版として同一内容の解析計画全文を添付ファイルとして寄託する。§10-3 が「本登録版（v2）が唯一の登録版である」と言うときの v2 は登録本文を指し、本項の「登録版 v2 全文」はその詳細版の添付ファイルを指す。実体としては内部ドラフトの改版であるが、内部ドラフト v1〜v1.7 そのものは寄託しない（§10-3）。寄託するのは、内部ドラフトで判明していた不整合をすべて反映し、版表記を v2 に統一したファイルである。
② `eval/gold_set.csv`（登録時は SHA-256 のみ記載（§10-1）。本体は凍結後に公開）
③ `eval/denylist_gold_sources.txt`（登録時は SHA-256 のみ記載（§10-1）。注記つきの本体は凍結後に公開）
④ `eval/universe_protein_coding.txt`
⑤ `eval/hgnc_alias_map.tsv`
⑥ 凍結コード一式（§10-1 の一覧の全ファイル）
⑦ universe 全件・スコア付きランキング CSV。凍結手続き完了時点（§6-4-1 の定義。凍結日 2026-11-14）で共起頻度 baseline が実装・実行されていれば自手法・OT・共起頻度の 3 本、されていなければ自手法・OT の 2 本。
⑧ 全レポート JSON（失敗実行の JSON・標準出力ログを含む）
⑨ 汚染監査の JSON・TXT（§4-7 の計 3 回分＝⓪登録直前・①凍結時・②評価直前）と、除外後ヒットの分類表
⑩ deny-list 遮断ログ `out/denylist_blocks.jsonl`
⑪ gold set 構築記録 `held-out正例セット_pain-psychiatry.md`（リポジトリでは `preregistration/gold_set_construction_record_ja.md`。SHA-256 は §10-1。正解標的の名前を含むため、本体は凍結後に公開する）
⑫ recoverable 判定の検索記録（補遺 `補遺_recoverable判定記録.md` と `preregistration/recoverable_search_log.jsonl`・`preregistration/recoverable_judgments_20261022.tsv`。2026-10-22 作成）。正解標的の名前を含むため、公開時期 A により登録時は SHA-256 だけを載せ（§10-1）、本体は凍結後に寄託する。
⑬ 取得マニフェスト `out/retrieved_manifest.jsonl`
⑭ `eval/verify_manifest_vs_denylist.py` の出力 JSON
⑮ 共起頻度 baseline の PubMed クエリ結果 PMID 集合（`out/cooccurrence_query_pmids.txt`）と `gene2pubmed` のスナップショット情報。凍結手続き完了時点（§6-4-1 の定義。凍結日 2026-11-14）で共起頻度 baseline が実装・実行された場合に限り寄託する。
⑯ 開発期間中のランキング版ログ `out/ranking_versions.jsonl`（§4-2-1）
⑰ 登録時点のコミット番号（§10-1）。リポジトリの履歴には最初のコミット（2026-08-11）から `eval/gold_set.csv` が含まれるため、公開時期 A（正解は凍結後に公開。§10-11）に従い、登録時には登録時点のコミット番号（git のコミットハッシュ。履歴を含むリポジトリ全体の内容を固定する指紋）だけを本文に記載し、リポジトリは凍結（2026-11-14）後に公開する。公開後、第三者は、公開された履歴に当該コミットが存在し、内容がそれと一致することを確かめられる（commit–reveal）。凍結後 14 日以内に公開できなかった場合は、その事実を §10-3 に逸脱として記録し、公開予定日を OSF のプロジェクト側に追記する。「公開した」と書いて公開しないことは行わない（本節の「存在しない寄託物を約束しない」原則）。
⑱ 段階 (ii) 独立再実行 3 本のレポート JSON と、§7-6-1 の報告統計（recall@k 全値・最小・最大・標準偏差・上位 100 件 Jaccard の全ペア平均）。未実施の場合は「未実施」と明記する。

存在しない寄託物を約束しない。この原則に従い、凍結手続き完了時点（§6-4-1 の定義）で共起頻度 baseline が実装・実行されていなかった場合（§6-4-1 の保守分岐）は、⑮ を寄託せず、⑦ は 2 本になる。

### 10-9. データ・コードの可用性とライセンス

- コード：GitHub リポジトリ `pain-psychiatry-target-nomination`（Apache License 2.0）。登録時は登録時点のコミット番号だけを §10-1 と本欄に記載し、リポジトリは凍結（2026-11-14）後に公開する（履歴に正解リストが含まれるため。公開時期 A）。公開 URL は公開時に OSF のプロジェクト側に追記する。凍結後 14 日以内に公開できなかった場合は、§10-8 ⑰ のとおり逸脱として記録する。登録時点のコミット番号：〔登録時に記入〕
- データ：派生データ（ランキング CSV・gold set 等）は CC BY 4.0。上流データの利用条件がより厳しい場合は上流に従う。
- 継承条件：ChEMBL は CC BY-SA 3.0 であり、派生データセットに継承条件が及ぶ。コード（Apache-2.0）とデータ成果物のライセンスを分けて表示する。
- アクセス制限：なし（結果の向きにかかわらず無条件公開）。ただし、正解標的とその根拠文献を名指しする資料は、§10-11 の公開時期 A により凍結後に公開する。
- 実行環境：実行環境の記録（conda の環境定義と明示的な一覧・pip freeze・R のパッケージ一覧と sessionInfo・実行時の版）を `env/` に置き、各ファイルの SHA-256 を §10-1 に載せた。

### 10-10. 著者・貢献者の役割（CRediT）と AI の位置づけ

- 藤本晃嗣（単独 PI・唯一の著者候補、ORCID `0009-0008-7655-8680`、九州大学病院 心療内科／九州大学病院 集学的痛みセンター）：Conceptualization, Methodology, Software, Validation, Formal analysis, Investigation, Data curation, Writing – original draft, Writing – review & editing, Visualization, Supervision, Project administration, Funding acquisition（全ロール）。
- LLM／AI エージェントの位置づけ：解析実務の一部は Claude のマルチエージェントが担う設計であり（これは本研究の thesis そのものである）、本文書の起草・改稿にも AI アシスタントを使用している。AI は著者要件を満たさないため、著者に含めない。使用範囲（パイプライン実装・実行、文書の起草補助）と、使用モデル・バージョンを Methods および謝辞に記載する。

### 10-11. Category / License（OSF フォームの欄）

- Registration template：OSF Preregistration（第 4 版。AsPredicted 相当の短文テンプレートではなく、Analysis Plan を全文入れられるもの）。本文書の各節を同テンプレートの欄に割り当てて記入し、欄をまたいで参照できるよう節番号はそのまま残した。
- Category：Project / Analysis Plan
- License：CC BY 4.0
- Embargo：かけない（無条件公開のコミットメントによる）。適用される規約（2026-10-20 版）に、エンバーゴ・公表前確認の定めが無いことを確認した。
- 公開時期（本文書では「公開時期 A」と呼ぶ）：登録全体は公開するが、`eval/gold_set.csv`・注記つきの `eval/denylist_gold_sources.txt`・正解標的の名前を含む記述の本体は登録時に添付・記載せず、SHA-256 だけを載せる。本体は凍結（2026-11-14）後に公開する。本文中では正解標的を G01〜G20、根拠文献（遮断リストの 18 文献）を S01〜S18、正解を推測させる記述を X01〜X05 の符号で示し（G と S の符号は無作為に割り付けたもので、遺伝子記号の順や遮断リストの並び順とは関係しない）、符号と名前の対応表 `preregistration/sealed_codes.tsv` も SHA-256 だけを載せる（§10-1）。理由：登録〜凍結の間に本番の文献集めを行うため、公開された正解リストをエージェントがウェブで見つけうる。ハッシュを先に載せることで、登録時点で中身が固定されていたことは証明できる。
- DOI：登録時に発行され、論文の Methods に記載する。

§10 の各項目の詳細は寄託物①に記載した。
~~~~
