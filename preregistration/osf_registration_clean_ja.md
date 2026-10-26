---
title: OSF登録文_清書_ja
aliases:
  - OSF 登録文（清書・日本語）
creation date: 2026-10-22
modification date: 2026-10-22
tags:
  - 研究費
  - ClaudeScience
  - 事前登録
---

# OSF 登録文（清書・日本語・節の順の全文）

> [!summary] このノートの位置づけ
> 登録文の全文を節の順に並べたもの（寄託物 ① の本体）。OSF の欄への貼り付けは [[OSF登録文_貼り付け用_第4版]] を使う。
> 正解標的と根拠文献は符号（G01〜G20・S01〜S18・X01〜X05）で伏せてある。対応表は `preregistration/sealed_codes.tsv`（凍結後に公開）。
> 作成：2026-10-22（下書き [[OSF登録下書き]] から 6 部に分けて清書 → 英訳 → 機械的検査）。経緯は [[研究計画_決定ログ_証拠層とweight]] の 2026-10-22 の節。

## 1. Title

英語の課題名：

Cross-Tissue Mining of Shared Molecular Pathways and Cell-State Programs in Chronic Pain and Psychiatric Comorbidity: An Agentic, Benchmarked, Reproducible Target-Nomination Pipeline — Analysis Plan (public preregistration, v2; not peer-reviewed)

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
## 4. Design Plan（研究デザイン）

### 4-1. 研究の種類（Study type）

観察研究・計算研究（in silico の二次データ解析）であり、介入試験ではない。
ただし本研究における「介入」はパイプラインそのものであり、§6-3-1 で、証拠層の一覧と統合 weight を数値で列挙して構成 1 本を一意に定義する。理由：構成を変えて主解析に差し替えることを禁じるため。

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
## 5. Sampling Plan / データ源

### 5-1. 既存データの申告

本研究は既存の公開データのみを用いる二次データ研究である。登録時点でデータは既に存在する。したがって「データを見ていない」という前提は成り立たず、どこまで見たかを申告することで事前登録の信頼性を担保する。詳細は §9（Existing data）に記載する。

新規のヒト被験者・患者からのデータ取得は一切行わない。個人識別情報を扱わない。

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

### 6-5. 母集団（universe）

- 出所：HGNC complete set（hgnc_complete_set.txt。取得 2026-10-02T01:54:16Z・45,140 行・SHA-256 91d0ad20c34f26fb12c8cce3f80a65a6fc694f3a508040b19f6bfa29ae0d889e）。フィルタ規則：locus_group = "protein-coding gene"（Approved × protein-coding）。
- N = 19,299。eval/universe_protein_coding.txt として作成・凍結した（2026-10-02 作成。SHA-256 は §10-1。HGNC からの取得来歴は eval/universe_alias_provenance.json に記録した）。2026-08-11 の HGNC 照会でも protein-coding gene は 19,299 件であった。
- 期待 recall@50 ≒ 0.00258、期待 recall@100 ≒ 0.00515。
- 全手法で共通の母集団を用いる。スコアを付けていない遺伝子は −inf（最下位）として扱い、除外しない（N を後から選べる状態を作らないため。N はランダム baseline の期待値を直接動かす）。

### 6-6. ID 正規化（名寄せ）

- 参照元は HGNC complete set（§6-5 と同じ取得物）。公式シンボルに統一し、照合は大文字に正規化して行う（C1orf112 のように小文字を含む公式記号も、大文字でないことを理由に誤りとしない）。
- 適用規則の順序：公式シンボル優先 → 曖昧別名は改名しない → 一般表による改名 → 改名衝突は取り消し。
- 一般表：HGNC から全遺伝子一律に作成した別名表 eval/hgnc_alias_map.tsv（41,434 件）と生成スクリプト eval/build_hgnc_alias_map.py を用いる（SHA-256 は §10-1）。特定の遺伝子だけを対象にした別名表は用いない。
- 名寄せ統計（n_official_kept・n_alias_collision）をレポート JSON に出力する。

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

### 7-8. 新規標的ノミネーション（主成果。ただし探索的）の出力規則

- ノミネート集合 = 主解析ランキングのうち `score > 0` かつ上位 100 位以内の全件から、gold 20 標的を除いたもの。件数は事後に増減させない（上位 100 位以内の非ゼロが n 件、うち gold が h 件なら必ず n − h 件）。
- この集合の全件を `symbol / rank / score / 層別スコア内訳` 付きで論文の表に掲載する。部分掲載しない。
- ノミネート集合は protein-coding gene に限定される。非コード RNA・複合体・パスウェイ・細胞状態プログラムは評価対象外であり、探索的報告に回す（別表・全件掲載・「主解析のノミネート集合ではない」と明記）。
- 本文で深く議論する標的の選定は、本質的に結果依存であり confirmatory ではない。選定基準を事前に数値で固定するふりをしない。代わりに次を約束する。
  1. 「ノミネート集合 N 件のうち、著者が事後に選んだ M 件について論じている」と件数を明記する。
  2. 選定理由を各標的について 1 文で記述する（事後の理由でよいが、書くこと自体を義務とする）。
  3. 本研究のデータで検証済みであるかのように書かない。
  4. 上位 100 件のうち「解釈できなかった」「既知文献と整合しない」標的の件数も報告する。

### 7-9. 欠測・失敗時の扱い（事前固定）

- Open Targets API に接続できない（不通の）場合：主解析は凍結 CSV を用いるため影響しない。再取得が必要になった場合は 24 時間間隔で最大 3 日再試行し、リリースが 26.06 でなければ実際のリリース番号を逸脱として記録して続行する。
- 疾患 ID が解決できない場合：当該 ID を除外して残りで構築し記録する。代替 ID の追加・規則の変更はしない。
- 疼痛側 ID の count が後日閾値を割った場合：規則は固定リリース 26.06 での判定であり、後日の変動で集合を変えない。
- `score > 0` の候補が k 件未満の場合：k は変更しない。`n_nonzero_ours` を報告し、`n_nonzero_ours < 100` なら (i) recall@100 に構造的上限があること、(ii) 上位 100 位のうち 0 点塊由来の枠数、(iii) 0 点塊由来のヒット件数を Results に明記する。
- gold 標的が universe に不在の場合：エラー停止。修正手段は「同一規則での HGNC スナップショット再取得」のみに限定し、手動での遺伝子の追加・除外は一切行わない。

（本章の詳細は添付文書①）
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

### 10-2. 停止規則（要約・再掲）

- 開発期間中の gold 評価：0 回（スモークテストは合成 gold を用い `gold_set.csv` を開かないため計数対象外。§7-6）
- 凍結後：(i) 1 回 ＋ (ii) 3 回 ＋ (iii) 5 回 = 合計上限 9 回
- 全レポート JSON（失敗実行分・標準出力ログを含む）を実行日時付きで全件寄託する。
- 監査結果を見てランキングを作り直さない。混入が判明したら「混入したまま報告し、影響を論じる」。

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
