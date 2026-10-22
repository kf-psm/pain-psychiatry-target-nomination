---
title: 補遺_recoverable判定記録
aliases:
  - recoverable 判定記録
creation date: 2026-10-22
modification date: 2026-10-22
tags:
  - 研究費
  - ClaudeScience
  - 事前登録
---

# 補遺：`recoverable_outside_denylist` 判定の記録（内部ドラフト §4-6-2・OSF 下書き §0 #18）

> [!danger] 🔴 **正解標的の名前を含む。公開時期 A により、登録時は本ファイルの SHA-256 だけを載せ、本体は凍結（2026-11-14）後に公開する**（OSF §10-11・§0 #21）。
> Claude Science のエージェントには見せない（エージェント用フォルダにも出力用フォルダにも置かない）。

## 1. なぜ作り直すか

副次解析（内部 §4-6-1）は、正解 20 標的を「遮断リストの 18 報**以外**にも、慢性疼痛とうつ・不安の**両方**への関与を論じる査読文献があるか」で分け、
**yes の標的だけ**に絞った解析と、**no の標的を除いた**解析を行う。2026-08-11 の判定（yes 16・uncertain 2・no 2）は
**検索式・検索日・読んだ候補が記録されておらず、第三者が再現できない**（内部 §4-6-2）。そこで、**手順を先に決めてから**検索をやり直す。

## 2. 手順（2026-10-22 検索の前に固定）

| 項目 | 固定した内容 |
|---|---|
| データベース | **Europe PMC**（REST の検索 API）。**PubMed 収載（SRC:MED）に限り、プレプリントを除く** |
| 検索式（型・逐語） | `(<遺伝子の語>) AND (<疼痛の語群>) AND (<精神の語群>) AND SRC:MED AND NOT SRC:PPR`。疼痛・精神の語群は**文献層（L1）の登録した検索式と同じ**（題名か抄録。疼痛＝慢性疼痛・神経障害性疼痛・炎症性疼痛・持続痛・慢性広範痛・線維筋痛症・慢性腰痛・アロディニア・痛覚過敏・疼痛様行動・片頭痛・頭痛／精神＝うつ・抑うつ・大うつ病性障害・うつ様・不安・不安様・不安症・アンヘドニア） |
| 遺伝子の語 | 標的ごとに、記号・正式名称・論文でよく使われる表記を**題名か抄録**で探す。逐語は `preregistration/recoverable_targets.tsv`（下の表 3 にも転記） |
| 遮断リストの扱い | 候補から遮断リストの 18 報（53 識別子）を `eval/denylist_filter.py` で除く |
| 読む範囲 | Europe PMC の関連度の順に、遮断リストの論文を除いた**上位 50 件まで**の題名・抄録 |
| **yes** | 題名か抄録で、**その標的（遺伝子・タンパク質）を、慢性疼痛と、うつ・不安の両方に関わるものとして論じている**論文が 1 報でもある（介入・測定・関連のいずれでもよい。総説も可）。見つかった時点で読むのをやめ、その論文と根拠の文を記録する |
| **uncertain** | yes は無いが、標的が疼痛と精神の両方と**同じ文脈に名前として挙がるだけ**（経路の構成要素の列挙など）の論文がある |
| **no** | 上位 50 件（またはヒットのすべて）を読んで、yes にも uncertain にも当たる論文が無い |
| 判定する人 | Claude Code（抄録を読んで判定し、根拠の文を逐語で記録する。PI が確認する） |
| 2026-08-11 の判定との違い | 判定が変わった標的は**黙って書き換えず**、§5 に差分として記録する。`gold_set.csv` の列は書き換えない（副次解析は `--exclude-symbols` で行うため。内部 §4-6-1） |

## 3. 遺伝子の語（逐語・`preregistration/recoverable_targets.tsv` と同じ）

| 標的 | 題名か抄録で探した語 |
|---|---|
| TNF | TNF; TNF-alpha; TNF-α; tumor necrosis factor; tumour necrosis factor |
| IL6 | IL-6; IL6; interleukin-6; interleukin 6 |
| IL1B | IL-1β; IL-1beta; IL1B; interleukin-1β; interleukin-1beta; interleukin 1 beta |
| NLRP3 | NLRP3 |
| BDNF | BDNF; brain-derived neurotrophic factor |
| NTRK2 | NTRK2; TrkB; tropomyosin receptor kinase B |
| P2RX7 | P2RX7; P2X7; P2X7R |
| FKBP5 | FKBP5; FKBP51 |
| OPRM1 | OPRM1; mu-opioid receptor; μ-opioid receptor; mu opioid receptor |
| OPRK1 | OPRK1; kappa-opioid receptor; κ-opioid receptor; kappa opioid receptor |
| DRD2 | DRD2; dopamine D2 receptor; D2 receptor |
| GRIN2B | GRIN2B; GluN2B; NR2B |
| CCR2 | CCR2 |
| KMO | KMO; kynurenine 3-monooxygenase; kynurenine monooxygenase |
| IDO1 | IDO1; IDO; indoleamine 2,3-dioxygenase |
| STAT3 | STAT3 |
| SLC6A4 | SLC6A4; SERT; serotonin transporter; 5-HTT; 5-HTTLPR |
| TDO2 | TDO2; TDO; tryptophan 2,3-dioxygenase |
| PDE7A | PDE7A; PDE7; phosphodiesterase 7 |
| ACP5 | ACP5; tartrate-resistant acid phosphatase; TRAP; TRACP |

## 4. 結果（2026-10-22 検索・判定）

**yes = 17 ／ uncertain = 1 ／ no = 2**（2026-08-11 は yes 16 ／ uncertain 2 ／ no 2）。🔁 は 8/11 から判定が変わった標的。

| 標的 | 検索日時（UTC） | ヒット | 遮断で除外 | 読んだ件数 | **判定** | 根拠の論文（PMID・関連度の順位） | 根拠の記述（抄録・逐語） | 8/11 の判定（代表 PMID） |
|---|---|---:|---:|---:|---|---|---|---|
| TNF | 2026-10-22T01:21:25+00:00 | 287 | 0 | 1 | **yes** | PMID 42670051（1 位）<br>Comorbidity Mechanism and Management of Chronic Low Back Pain and Major Depressive Disorder（総説・2026） | Microglial toll-like receptor 4/nuclear factor-κB (TLR4/NF-κB) activation increases cerebrospinal fluid interleukin-6 (IL-6) and tumor necrosis factor-α (TNF-α) by 3.2- and 2.7-fold, respectively. | yes（41112598） |
| IL6 | 2026-10-22T01:21:30+00:00 | 219 | 1 | 1 | **yes** | PMID 42670051（1 位）<br>同上（総説・2026） | 同上（IL-6 の記述） | yes（41112598） |
| IL1B | 2026-10-22T01:21:33+00:00 | 193 | 0 | 1 | **yes** | PMID 42874881（1 位）<br>CAP1 mediates chronic inflammatory pain-induced anxiety …（2026） | … reduced p-PKA/p-P65, cAMP, and pro-inflammatory cytokines (Interleukin-6, IL-6; Interleukin-1 beta, IL-1β; Tumor Necrosis Factor alpha, TNF-α). | yes（41112598） |
| NLRP3 | 2026-10-22T01:21:37+00:00 | 45 | 1 | 1 | **yes** | PMID 41977237（1 位）<br>Molecular Hydrogen Reverses Nociplastic Pain and Depressive-like Behaviors …（2026） | … it fully reversed NLRP3 upregulation and HO-1 downregulation in the amygdala. | yes（38852510） |
| BDNF | 2026-10-22T01:21:39+00:00 | 193 | 2 | 1 | **yes** | PMID 42800040（1 位）<br>α7 nicotinic acetylcholine receptor potentiation modulates cytokine/chemokines and brain derived neurotrophic factor … neuropathic pain and associated comorbidities（2026） | Furthermore, PAM-4 restored the levels of pro BDNF and mature BDNF in the spinal cord and brain. | yes（31601968） |
| NTRK2 | 2026-10-22T01:21:43+00:00 | 25 | 0 | 1 | **yes** | PMID 42111073（1 位）<br>S-ketamine mitigates paclitaxel-induced pain-related anxiety-like behavior … BDNF/TrkB signaling pathway（2026） | （題名）… through downregulation of mGluR5 and activation of the BDNF/TrkB signaling pathway. | yes（29882089） |
| P2RX7 | 2026-10-22T01:21:45+00:00 | 31 | 1 | 1 | **yes** | PMID 41135808（1 位）<br>Olfactory ensheathing cells reduce trigeminal neuralgia pain and anxiety by suppressing P2X7R-mediated A1 Astrocyte activation（2026） | This is the first study to investigate whether exogenous OECs transplantation alleviates TN-induced pain and anxiety symptoms by inhibiting P2X7R … | yes（41547067） |
| FKBP5 | 2026-10-22T01:21:48+00:00 | 14 | 2 | 1 | **yes** | PMID 42649572（1 位）<br>… Cognitive-behavioral Therapies for Chronic Low Back Pain and Depression（IMPACT 試験・2026） | Baseline biomarkers and FKBP5 genotype predicted treatment response … | yes（34236339） |
| OPRM1 | 2026-10-22T01:21:50+00:00 | 128 | 0 | 1 | **yes** | PMID 42685990（1 位）<br>Buspirone attenuates neuropathic pain and related depression following sciatic nerve injury in mice: Role of opioid receptors（2027） | Also, hippocampal μ-opioid receptor mRNA was decreased, whereas κ-opioid receptor mRNA was increased in CCI mice 14 days after surgery. | yes（41460692） |
| OPRK1 | 2026-10-22T01:21:54+00:00 | 38 | 0 | 1 | **yes** | PMID 42685990（1 位）<br>同上（2027） | 同上（κ-opioid receptor の記述） | yes（35265942） |
| DRD2 | 2026-10-22T01:21:57+00:00 | 23 | 1 | 2 | **yes** | PMID 35696012（2 位）<br>Electroacupuncture Alleviates Anxiety-Like Behaviors Induced by Chronic Neuropathic Pain via Regulating Different Dopamine Receptors of the Basolateral Amygdala（2022） | … their potential roles in the BLA in neuropathic pain-induced anxiety have not been examined.（DRD1・DRD2 の発現と薬理学的操作） | yes（31836522） |
| GRIN2B | 2026-10-22T01:21:59+00:00 | 65 | 1 | 1 | **yes** | PMID 41777141（1 位）<br>[Differential effects of GluN2A and GluN2B subunits in the medial prefrontal cortex on chronic pain and anxiety/depressive-like behaviors]（2026） | GluN2A antagonist (PEAQX) and GluN2B antagonist (Ifenprodil) were microinjected into the mPFC … | yes（41777141） |
| CCR2 | 2026-10-22T01:22:02+00:00 | 10 | 1 | 1 | **yes** | PMID 38157119（1 位）<br>CCL2 Potentiates Inflammation Pain and Related Anxiety-Like Behavior Through NMDA Signaling in Anterior Cingulate Cortex（2024） | Our findings suggest that local bilateral injection of CCR2 antagonist in the ACC inhibits CFA-induced inflammatory pain and anxiety-like behavior. | yes（24907405） |
| KMO | 2026-10-22T01:22:05+00:00 | 9 | 0 | 3 | **yes** | PMID 41515464（3 位）<br>Gingerol-Enriched Ginger Extract Effects on Anxiety-like Behavior in a Neuropathic Pain Model …（2026） | GEG further alleviated neurotoxicity through downregulated gene expression of SIRT1, KMO, IDO1, and HAAO in different brain regions. | yes（28709913） |
| IDO1 | 2026-10-22T01:22:07+00:00 | 18 | 1 | 2 | **yes** | PMID 41765235（2 位）<br>α-(Phenylselanyl) acetophenone reverses comorbid depressive-like behavior and mechanical allodynia induced by partial sciatic nerve ligation in mice（2026） | … it downregulated the expression of pro-inflammatory markers such as NF-κB p65, TNF-α, and IDO mRNA in the affected brain regions. | yes（22751107） |
| STAT3 | 2026-10-22T01:22:09+00:00 | 8 | 1 | 1 | **yes** | PMID 41942028（1 位）<br>Anti-inflammatory and antinociceptive effects of fasudil in a reserpine-induced fibromyalgia model: Role of ROCK-regulated leptin-STAT3 signaling（2026） | Fasudil significantly suppressed ObRb-linked JAK2/STAT3 hyperactivation … paralleling behavioral recovery from depressive-like states. | yes（42393024） |
| SLC6A4 | 2026-10-22T01:22:11+00:00 | 49 | 1 | 8 | **yes** 🔁 | PMID 34501464（8 位）<br>The Occurrence of Pain-Induced Depression Is Different between Rat Models of Inflammatory and Neuropathic Pain（2021） | … the CFA-injected rats exhibited more noticeable depression-like behavior and had significantly reduced SERT expression in the brain regions (thalamus and striatum) … | uncertain（34730627） |
| TDO2 | 2026-10-22T01:22:14+00:00 | 2 | 0 | 2 | **uncertain** | PMID 41089498（2 位）<br>Design, Synthesis, and Biological Evaluation of Dual Functional Inhibitors Targeting IDO1 and TDO（2025） | … overactivation of indoleamine 2,3-dioxygenases (IDOs) and tryptophan 2,3-dioxygenase (TDO), has been implicated in various pathological conditions, including cancer, depression, chronic pain …（列挙のみ） | uncertain（32842609） |
| PDE7A | 2026-10-22T01:22:16+00:00 | 1 | 1 | 0 | **no** | （候補 0 件：ヒット 1 件が遮断リストの論文） |  | no（—） |
| ACP5 | 2026-10-22T01:22:17+00:00 | 5 | 1 | 4 | **no** | （候補 4 件はいずれも別の意味の TRAP／trap に当たった無関係な論文） |  | no（—） |

- 検索式は標的ごとに `(<遺伝子の語>) AND (<疼痛の語群>) AND (<精神の語群>) AND SRC:MED AND NOT SRC:PPR`（逐語と SHA-256 は `preregistration/recoverable_search_log.jsonl`）。読んだ候補の順番も同じファイルに残した。
- 「読んだ件数」は、手順どおり**最初に yes に当たった論文までの件数**（yes でない標的は候補の全件）。
- 判定と根拠の文は Claude Code が抄録を読んで記録した（2026-10-22）。**同日、PI が提案どおりで確定した**（下の 3 点の解釈を含む）。

### 判定の途中で当てはめた解釈（手順の文面だけでは決まらなかった 3 点。開示する）

1. **疼痛の側は慢性疼痛の病態（またはそのモデル）に限る**：DRD2 の 1 位（PMID 41245390。父親のトラウマが子の「痛覚の感度」と不安に影響）と、SLC6A4 の 2 位（PMID 41967651。アルツハイマー病モデルの痛覚過敏）は、慢性疼痛の病態ではないため採らなかった（文献層の補足 9 と同じ考え方）。
2. **関与を否定した研究は yes の根拠にしない**：SLC6A4 の 3 位（PMID 37463371。線維筋痛症で遺伝子多型と関連なし）・4 位（PMID 34320725。片頭痛＋うつで関連なし）・7 位（PMID 37891852。SERT の低下はうつ病のみで線維筋痛症では正常）は採らなかった。
3. **経路の酵素として名前が挙がるだけのものは uncertain**：KMO・IDO1 の 1 位（PMID 42577036。外傷性脳損傷後の疼痛・うつとキヌレニン経路の総説）は、経路全体を論じ KMO・IDO は経路の酵素として挙がるだけなので採らず、次の候補に進んだ。TDO2 は 2 件とも同じ理由で uncertain（PMID 32842609 は IDO・KMO の関与を論じるが TDO は酵素として挙がるだけ）。
- SLC6A4 の 1 位（PMID 42670051 の総説）は、デュロキセチンの効果の低下を「セロトニントランスポーターの増加に関係すると推測される」と述べるだけなので採らなかった（推測の記述）。

## 5. 2026-08-11 の判定との差分

| 標的 | 8/11 | 10/22 | 理由 |
|---|---|---|---|
| **SLC6A4** | uncertain（PMID 34730627＝総説の中の群としての言及） | **yes**（PMID 34501464） | 炎症性疼痛のラットで、うつ様行動と脳の SERT の減少を同時に示した一次研究が、決めた検索式の候補の 8 位にあった。8/11 は検索式を記録しておらず、この論文を見ていたかは分からない |

- 他の 19 標的は判定が変わらない（yes の代表文献は、GRIN2B を除いて新しい検索で別の論文になったが、判定の区分は同じ）。
- **帰結（内部 §4-6-2 の規定どおり判定を更新する）**：副次解析 ①「yes の標的に限る」は **16 → 17 標的**（SLC6A4 が加わる）。副次解析 ②「no を除く」は **18 標的のまま**（PDE7A・ACP5 を除く）。
  `gold_set.csv` の `recoverable_outside_denylist` 列は**書き換えない**（副次解析は `--exclude-symbols` で行うため。列は 2026-08-11 時点の判定の記録として残る）。
- この差分は内部 §12（変更の記録）と OSF 下書きの該当箇所に記録する。
