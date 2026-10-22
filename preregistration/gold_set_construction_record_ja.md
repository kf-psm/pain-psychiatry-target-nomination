---
title: held-out 正例セット — 疼痛×精神疾患 共有標的（recall@k gold set）
aliases:
  - held-out gold set
  - 疼痛×精神 共有標的 正例セット
  - Direction B recall@k 正例
creation date: 2026-08-03
modification date: 2026-08-03
tags:
  - 研究費/claude-science
  - project/pain-psychiatry-shared
  - reference/gold-set
status: ドラフト確定（要Open Targets交差＋機関アクセス補完）
phase: M1事前登録
related:
  - "[[Project/研究費/Claude Science/申請ドラフト_v4.md]]"
  - "[[Project/研究費/Claude Science/採択後タスク管理_9月以降.md]]"
  - "[[Project/研究費/Claude Science/実装チェックリスト_単一細胞予備デモ・公開データ整備.md]]"
---

# held-out 正例セット — 疼痛×精神疾患 共有標的（recall@k gold set）

> [!success] 位置づけ
> Claude Science Cohort「Direction B」の成功指標 **recall@k（k=50/100）** で使う **gold set（正例）**。「慢性疼痛と精神疾患（うつ・不安）の"両方"に関与する共有創薬標的」を、**先行レビュー/一次文献の原典照合**で確定したもの。2026-08-03 に `academic-literature-searcher` 2エージェントで全書誌をPubMed/Europe PMC/CrossRef/bioRxiv API照合（著者・DOI・PMID捏造なし）。

> [!danger] 循環論法の隔離（レッドライン）
> **この正例セットと、その根拠14文献の本文は、パイプライン構築コーパス（evidence DB / curated corpus）に混ぜてはならない。** 混入すると recall@k が自明に上がる循環論法になる。gold set は「触れない封印リスト」として扱う。統合スコアの重みもこのセットでチューニングしない（M1-1 で事前固定）。

---

## 1. 正例セット（20標的・ドラフト）

| # | シンボル(HGNC) | 支持文献 (PMID/DOI) | 共有根拠の要約 | 疼痛 | 精神 |
|---|---|---|---|:--:|:--:|
| 1 | **TNF** | Walker 2014 (24335193)★; Campos 2020 (32849076); Fasick 2015 (25857253); Jin 2026 (41247667) | 中枢/海馬TNF-αが疼痛感作とうつ様行動双方の共通修飾因子（Walker本文で両側確認） | ○ | ○ |
| 2 | **IL6** | Walker 2014 (24335193)★; Zhao 2022 (35690777); Campos 2020; Jin 2026 | IL-6が神経損傷部とうつ側の双方で上昇（Walker）／前辺縁皮質IL-6/STAT3で機能実証（Zhao） | ○ | ○ |
| 3 | **IL1B** | Walker 2014 (24335193)★; Campos 2020 (32849076); Jin 2026 | IL-1βが両側で最も体系的に共有（BBB通過・脳内シグナル・allodynia, Walker） | ○ | ○ |
| 4 | **NLRP3** | Jin 2026 (41247667); Shi 2023 (PMC10031944) | HIF-1α/NLRP3阻害が卒中後疼痛×不安・うつ併存を同時改善 | ○ | ○ |
| 5 | **BDNF** | Campos 2020 (32849076); Zhu 2018 (30356873); Chen 2024 (39283715) | BDNF-CREB経路変調が疼痛×うつ併存モデルで共通観察 | ○ | ○ |
| 6 | **NTRK2**(TrkB) | Zhu 2018 (30356873) | BDNF/TrkB/CREBシグナリングとして#5と対で機能 | ○ | ○ |
| 7 | **P2RX7** | Liu 2024 (38642324) | P2X7R性グリア神経炎症が疼痛×不安/うつ併存の中核機序 | ○ | ○ |
| 8 | **FKBP5**(FKBP51) | Hestehave 2024 (bioRxiv 10.1101/2024.11.01.621278) ⚠️版差異 | ストレス軸調節因子の阻害が感覚症状と情動併存症状の両方を軽減 | ○ | ○ |
| 9 | **SLC6A4**(SERT) | Cohen 2002 (11920428); Ma 2025 (41112684, 5-HT総論) | 5-HTTLPR多型がFM×不安関連特性に関連（遺伝学的・弱め） | ○ | △ |
| 10 | **OPRM1** | Ma 2025 (41112684) | 内因性オピオイド系機能不全が疼痛×うつ双方の基盤として記述 | ○ | ○ |
| 11 | **OPRK1** | Leitl 2014 (24008352) | 内因性κ-オピオイドが疼痛誘発性中脳辺縁ドパミン抑制を媒介 | ○ | ○ |
| 12 | **DRD2** | Finan & Smith 2013 (22748562) | 中脳辺縁ドパミン系を不眠・疼痛・うつ三重併存の共通基盤と提案 | ○ | ○ |
| 13 | **GRIN2B**(NR2B) | Wu 2018 (29993042); Li 2025 (40822041) | NAc内NR2B電流増強が併存機序、ケタミンNMDAR標的としても共通 | ○ | ○ |
| 14 | **CCR2** | Wu 2018 (29993042) | CCR2阻害がNAcのNR2B電流を介し疼痛過敏とうつ様行動を同時軽減 | ○ | ○ |
| 15 | **KMO** | Athnaiel 2022 (36295852) ⚠️クラスタ | キヌレニン3-モノオキシゲナーゼ活性化が疼痛×うつ共有機序 | ○ | ○ |
| 16 | **IDO1** | Athnaiel 2022 (36295852) ⚠️クラスタ | IDOが炎症性疼痛症候群とうつ気分障害の双方に関与 | ○ | ○ |
| 17 | **TDO2** | Athnaiel 2022 (36295852) ⚠️クラスタ | トリプトファン2,3-ジオキシゲナーゼがキヌレニン経路入口酵素 | ○ | ○ |
| 18 | **PDE7A** | Chen 2024 (39283715) | cAMP-PKA-CREB-BDNF阻害＋海馬神経炎症で疼痛・うつ併存惹起（新規） | ○ | ○ |
| 19 | **ACP5** | Zhao 2022 (35690777) | 前辺縁皮質Acp5(TRAP5)発現亢進が併存の下流エフェクター（新規） | ○ | ○ |
| 20 | **STAT3** | Zhao 2022 (35690777) | IL-6/STAT3経路がAcp5転写を駆動する転写因子 | ○ | ○ |

> [!note] 申請書の代表例との対応（Q6/Q9 で名指しした6標的）
> **TNF**=#1／**IL6**=#2／**BDNF**=#5／**P2RX7**=#7／**SLC6A4**=#9／**FKBP5**=#8 をすべて原典で裏取り済み。旧引用（Oatu 2025・うつ単独）の穴は **Campos 2020**（TNF/IL-6/BDNFを疼痛×うつ併存で一括して論じる神経炎症レビュー）で解消。

---

## 2. TNF/IL-6/BDNF「疼痛×うつ共有」の主引用（旧引用の差し替え）

> [!important] 差し替え確定
> - **TNF/IL-6/IL-1β の統合引用＝Walker 2014**（Pharmacol Rev, 被引用多）★本文精読で確認（2026-08-03）。Abstract「inflammation is the **common mediator** of this comorbidity」「pharmaceutical targets that can treat **both conditions simultaneously**」。TNF-α・IL-6・IL-1βを疼痛側（神経損傷部で上昇・拮抗薬で疼痛回復）とうつ側（Reichenberg 2001: 循環TNF-α/IL-6と情動・認知障害の相関）の**双方で体系的に**論述。共有炎症フレーミングの権威的な単独引用に最適。
>   - ⚠️ **BDNFはWalkerでは弱い**：本文でのBDNF実体記述は1箇所のみ（疼痛側の侵害受容器感作因子）。他は参考文献欄。**BDNFの共有根拠にはWalkerを使わない**。
> - **BDNF の主引用＝Campos 2020**（Front Psychol）：治療介入（ketamine/omega-3等）が痛覚過敏・抑うつ様行動を同時改善しつつBDNFを増加、として神経炎症→可塑性の要に位置づけ。＋一次文献 **Zhu 2018**（併存モデルでBDNF-CREB低下）。
> - 分子別バックアップ：**TNF**=Fasick 2015（海馬TNF）／**IL6**=Zhao 2022（前辺縁皮質IL-6/STAT3）。
> - 補強レビュー：Campos 2020（3分子を疼痛×うつ併存で一括言及）／Li 2025 (IJMS 26(2):436, BDNFは報酬系文脈でやや間接的)。
> - **除外維持**：Oatu 2025（IJMS 26(23):11325 / PMC12692731）＝うつ単独で疼痛言及なし。使わない。

---

## 3. 書誌（原典照合済み・完全版）

### 中核レビュー
- **Campos ACP, Antunes GF, Matsumoto M, Pagano RL, Martinez RCR.** "Neuroinflammation, Pain and Depression: An Overview of the Main Findings." *Front Psychol* 2020;11:1825. DOI 10.3389/fpsyg.2020.01825 / PMID 32849076 / PMC7412934. **OA(CC-BY)** → [[Campos_2020_FrontPsychology_Neuroinflammation_PainDepression.pdf]]
- **Ma M, Zhang Y, Tao K, Lu Z.** "Neurochemical crossroads: exploring the neurotransmitter network in chronic pain and depression comorbidity." *Front Mol Neurosci* 2025;18:1675814. DOI 10.3389/fnmol.2025.1675814 / PMID 41112684 / PMC12531203. **OA(CC-BY)** → [[Ma_2025_FrontMolNeurosci_ChronicPainDepressionComorbidity.pdf]]
- **Liu J, Liu T-T, Mou L, Zhang Y, Chen X, Wang Q, Deng B-L, Liu J.** "P2X7 receptor: a potential target for treating comorbid anxiety and depression." *Purinergic Signal* 2025;21:829-839. DOI 10.1007/s11302-024-10007-0 / PMID 38642324 / PMC12454246. **OA(CC-BY)** → [[Liu_2024_PurinergicSignal_P2X7ComorbidAnxietyDepression.pdf]]
- **Jin Y, et al.** "Shared Mechanisms and Integrated Management of Post-Stroke Pain and Depression: A Comprehensive Review." *Pain Ther* 2026;15:19-39. DOI 10.1007/s40122-025-00795-7 / PMID 41247667 / PMC12804574. **OA(CC-BY-NC)** → [[Jin_2025_PainTherapy_PostStrokePainDepressionSharedMechanisms.pdf]]
- **Athnaiel O, Ong C, Knezevic NN.** "The Role of Kynurenine and Its Metabolites in Comorbid Chronic Pain and Depression." *Metabolites* 2022;12(10):950. DOI 10.3390/metabo12100950 / PMID 36295852 / PMC9611722. **OA(CC-BY)** → [[Athnaiel_2022_Metabolites_Kynurenine_PainDepression.pdf]]
- **Fasick V, Spengler RN, Samankan S, Nader ND, Ignatowski TA.** "The hippocampus and TNF: Common links between chronic pain and depression." *Neurosci Biobehav Rev* 2015;**53:139-159**（原典PDF1頁目準拠。旧記載 92:56-64 は誤りにつき訂正）. DOI 10.1016/j.neubiorev.2015.03.014 / PMID 25857253. **入手済(機関)** → [[Fasick_2015_NeurosciBiobehavRev_Hippocampus_TNF_PainDepression.pdf]]
- **Li M, She K, Zhu P, et al.** "Chronic Pain and Comorbid Emotional Disorders: Neural Circuitry and Neuroimmunity Pathways." *IJMS* 2025;26(2):436. DOI 10.3390/ijms26020436 / PMID 39859152 / PMC11764837. OA(CC-BY)。
- **Walker AK, Kavelaars A, Heijnen CJ, Dantzer R.** "Neuroinflammation and Comorbidity of Pain and Depression." *Pharmacol Rev* 2014;66(1):80-101. DOI 10.1124/pr.113.008144 / PMID 24335193. **入手済(機関)** → [[Walker_2014_PharmacolRev_Neuroinflammation_PainDepression_Comorbidity.pdf]]（被引用多の中核レビュー。TNF/IL-6/BDNFの共有性の**統合的単独引用**候補＝本文精読で確認後に採用可否を確定）
- **Yin N, Yan E, Duan W, et al.** "The role of microglia in chronic pain and depression: innocent bystander or culprit?" *Psychopharmacology* 2021. PMID 33544194. **入手済(機関)** → [[Yin_2021_Psychopharmacology_Microglia_ChronicPain_Depression.pdf]]
- （参考）Rizvi 2021 (33951413) / Finan & Smith 2013 (22748562, PMC3519938) / Kimura 2021 (34076891) / Zhang 2024 (38916052) / Li 2025 ketamine (40822041, PMC12350550)。

### 標的直接根拠の一次文献
- **Zhao Y-T, et al.** "Adaptation of prelimbic cortex mediated by IL-6/STAT3/Acp5 pathway... comorbidity of neuropathic pain and depression in rats." *J Neuroinflammation* 2022;19:144. DOI 10.1186/s12974-022-02503-0 / PMID 35690777 / PMC9188197. **OA** → [[Zhao_2022_JNeuroinflammation_IL6_PrelimbicCortex_PainDepression.pdf]]
- **Zhu C, et al.** "Loss of Microglia and Impaired Brain-Neurotrophic Factor Signaling... Comorbid Model of Chronic Pain and Depression." *Front Psychiatry* 2018;9:442. DOI 10.3389/fpsyt.2018.00442 / PMID 30356873 / PMC6190863. **OA** → [[Zhu_2018_FrontPsychiatry_BDNF_Microglia_PainDepression.pdf]]
- **Wu X-B, et al.** "Chemokine receptor CCR2 contributes to neuropathic pain and the associated depression via increasing NR2B-mediated currents." *Neuropsychopharmacology* 2018. DOI 10.1038/s41386-018-0115-8 / PMID 29993042 / PMC6135748. **OA** → [[Wu_2018_Neuropsychopharmacology_CCR2_NR2B_PainDepression.pdf]]
- **Leitl MD, et al.** "Pain-Related Depression of the Mesolimbic Dopamine System... Endogenous κ-opioids." *Neuropsychopharmacology* 2014. DOI 10.1038/npp.2013.236 / PMID 24008352 / PMC3895239. **OA** → [[Leitl_2014_Neuropsychopharmacology_KappaOpioid_MesolimbicDopamine.pdf]]
- **Chen S-C, et al.** "Upregulation of Phosphodiesterase 7A... via Inhibition of cAMP-PKA-CREB-BDNF Signaling." *Int J Neuropsychopharmacol* 2024;27(10):pyae040. DOI 10.1093/ijnp/pyae040 / PMID 39283715 / PMC11487153. **OA** → [[Chen_2024_IJNP_PDE7A_PainDepression.pdf]]
- **Cohen H, Buskila D, Neumann L, Ebstein RP.** "Confirmation of an association between fibromyalgia and 5-HTTLPR polymorphism..." *Arthritis Rheum* 2002;46(3):845-847. DOI 10.1002/art.10103 / PMID 11920428.
- **Shi Z-M, et al.** "Stellate ganglion block ameliorated central post-stroke pain... inhibiting HIF-1α/NLRP3." *J Neuroinflammation* 2023. DOI 10.1186/s12974-023-02765-2 / PMC10031944.

---

## 4. ⚠️ 取り違え注意（誤リンク・誤帰属の防止）

> [!warning] 個別に注意すべき点
> - **FKBP5 / Hestehave 2024（同一DOIでタイトルが版により異なる）**：DOI 10.1101/2024.11.01.621278。
>   - bioRxiv v1本文タイトル：「Acute and early stress axis modulation in joint disease permanently reduces pain and emotional comorbidities」
>   - CrossRef現行（accepted 2025-10-03）：「Analgesia through FKBP51 inhibition at disease onset confers lasting relief from sensory and emotional chronic pain symptoms」
>   - **査読前プレプリント**である点を明記して扱う。保存PDFは [[Hestehave_2024_bioRxiv_FKBP51ChronicPain.pdf]]。姉妹プレプリント Morgan 2025（10.1101/2025.01.07.631709）は補強証拠。
> - **P2X7（Liu 2024）**：タイトルは「comorbid anxiety and depression」だが本文で慢性疼痛併存を明記（chronic pain 9回）。タイトルだけ見て「疼痛と無関係」と誤判定しない。
> - **SLC6A4（#9）**：精神側根拠は5-HTTLPR×不安"特性"レベル（Cohen 2002）で診断レベルより弱い。Ma 2025は5-HT総論でSLC6A4遺伝子名の明示は0回。精神側を△として扱う。
> - **キヌレニン3酵素（#15-17 KMO/IDO1/TDO2）**：単一レビュー Athnaiel 2022 のみに依拠＝相関クラスタ。recall@k評価で3つを独立正例として重み付けると性能が偏る。**1クラスタ扱い、または個別除外時のrecallを感度分析で併記**する。

---

## 5. 未完・要対応

> [!todo] gold set 確定までの残タスク
> - [ ] **Open Targets 交差確認**：本20標的が MDD(MONDO:0002009) と 慢性疼痛(EFO集合) の**両方で高スコア**かを照合し、循環論法回避と両立する形で最終選抜（設計の正例組成方針）。→ M1でエージェント実行
> - [x] **OA本文取得（Europe PMC OA配信経由・2026-08-03）**：Athnaiel 2022（キヌレニン, 11p）／Chen 2024（PDE7A, 13p）／Wu 2018（CCR2, 11p）／Leitl 2014（OPRK1, 11p）／Guo 2020（taVNS/TNF, 10p）を取得・`%PDF`+EOF+ページ数で非破損確認。→ §3にwikilink追加済
> - [x] **機関アクセス3件 取得・検証済（2026-08-03）**：Fasick 2015（21p・書誌訂正 53:139-159）／Yin 2021（11p）／Walker 2014（22p）。`%PDF`+EOF+1頁目書誌照合で非破損・内容一致を確認、命名規約でリネーム。
> - [x] **Walker 2014 本文精読済（2026-08-03）**：TNF/IL-6/IL-1β＝疼痛×うつ双方で体系的に論述→**#1/#2/#3 の統合引用として採用**。BDNFは本文1箇所のみで弱い→**BDNFはCampos 2020/Zhu 2018を主根拠に維持**。変換MD: `reference/文献/論文/_converted/Walker_2014_...md`
> - [ ] **KMO/IDO1/TDO2 の独立性補強**：Athnaiel以外の疼痛×うつ共有レビューを追加探索（本文入手済＝内容精読で#15-17の根拠を再確認可）
> - [ ] **CRHR1/CRH（HPA軸）** の専用共有レビュー再探索（現状は候補保留）
> - [ ] 確定後、**gold set を CSV 化**（recall@k評価ハーネスの入力）＋**封印**（構築コーパスから隔離）

---

## 進捗ログ
- 2026-08-03: `academic-literature-searcher` 2エージェントで正例セット構築＋TNF/IL6/BDNF差し替えを実施。20標的ドラフト確定、OA PDF計7本を `reference/文献/論文/` に保管（新規4＋既存3）。全書誌を原典API照合。残：Open Targets交差・機関アクセス6件・キヌレニン独立性補強。
- 2026-08-03(追): OA自動DL不可分をEurope PMC OA配信で5本取得（Athnaiel/Chen/Wu/Leitl/Guo）。さらに**機関アクセス3本（Fasick/Yin/Walker）を取得・検証・リネーム**。原典PDFで **Fasick 2015の書誌誤り（92:56-64→53:139-159）を訂正**。→ 疼痛×うつ共有標的の根拠PDFは計15本が中央ライブラリに集約。残closed=なし。
- 2026-08-03(追2): **Walker 2014 精読完了**（MD変換→本文精査）。TNF/IL-6/IL-1βを疼痛×うつ双方で体系論述＝#1-3の統合引用に採用。BDNFは本文1箇所のみ（他は参考文献欄）＝共有根拠はCampos 2020/Zhu 2018を維持。§2差し替え確定・正例表#1-3にWalker追記。残作業＝Open Targets交差（M1）・キヌレニン3酵素の独立性補強。
