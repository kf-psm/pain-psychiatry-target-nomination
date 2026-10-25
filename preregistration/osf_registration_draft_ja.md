---
title: OSF登録下書き
aliases:
  - OSF registration draft
  - Claude Science Direction B OSF 登録文面
creation date: 2026-08-31
modification date: 2026-08-31
tags:
  - 研究費/claude-science
  - project/pain-psychiatry-shared
  - preregistration
status: 下書き（未登録）。登録前に §0 の未確定リストを閉じ、§F の清書と検証を行うこと
phase: M1事前登録
related:
  - "[[Project/研究費/Claude Science/事前登録_解析計画_v1.md]]"
  - "[[Project/研究費/Claude Science/_前提.md]]"
  - "[[Project/研究費/Claude Science/held-out正例セット_pain-psychiatry.md]]"
  - "[[Project/研究費/Claude Science/eval/README.md]]"
---

> [!important] 2026-10-25 以降、登録文の正本は [[OSF登録文_清書_ja]]・[[OSF登録文_清書_en]]（OSF に貼るのは [[OSF登録文_貼り付け用_第4版]]）
> PI が清書に直接コメント・修正を入れている。**本下書きは 2026-10-22 までの経緯の記録として残し、以後の修正は清書の側で行う**（本下書きの要旨は 10-25 の修正＝「抑うつ・不安」の表現・種の違いの説明を反映していない）。修正の経緯は [[研究計画_決定ログ_証拠層とweight]] に記録する。

# OSF registration 登録文面（下書き）

> [!danger] このノートの位置づけ
> **OSF の registration フォームの各フィールドに貼る文面を作るための作業ノート**である。
> 内部ドラフト [[Project/研究費/Claude Science/事前登録_解析計画_v1.md]]（v1.7・2237行）は
> **版表記を v2 に統一したうえで添付ファイルとして寄託する前提**であり、本ノートの各フィールドは
> **「要約 ＋ 内部ドラフトの参照節番号」**の形で書いてある。
>
> 🔴 **本ノートは、現状のままでは貼れない。** §1・§2 以外の節には A/B 両分岐・PI 宛の作業指示・
> 空欄・査読メタ・wikilink が残っている。**貼る前に必ず §F（登録文面への清書手順）を実行する。**
> **§0・§F・§11 は作業節であり、登録文面には含めない。**
>
> **OSF registration は登録後に編集できない。** §0 の未確定リストがすべて閉じ、
> §F の清書と検証が終わるまで登録しない。

> [!warning] 用語の扱い（誤読防止・厳守）
> - 本研究は **Registered Report ではない**。**Stage 1 の査読を受けていない。**
>   内部レビュー（PI 自身と AI エージェントによる査読ループ）のみである。
> - したがって Title / Description で **"pre-registered" を単独の修飾語として置かない**。
>   置く場合は必ず **"public preregistration; not peer-reviewed"** と併記する。
> - OSF の UI が自動的に "Registration" と表示することは、査読の存在を意味しない。
>   この点を Description 本文にも 1 文で明記してある。

---

## 0. 登録前に閉じる未確定項目（このまま登録してはいけない）

> [!danger] 以下はすべて **登録時点で未確定**である。埋めたふりをしない。
> 各項目は、(A) 数値を確定して本文面に転記する／(B) 「未確定である」と明記したまま登録する、
> のいずれかを **PI が明示的に選択**すること。選択結果を内部ドラフト §12 に記録する。
> **⚠️ ただし #7（共起頻度 baseline）はこの総則の対象外である。** #7 の分岐（§6-4-1）は
> **凍結日 2026-11-14 時点の実装状態のみで機械的に決まる**ため、登録時に選ぶことができない
> （**類型 II の条件規則**。下記の 🔴 段落と §F-2-1 を参照）。
>
> **⚠️ ただし【v2 登録の阻止要件】と表示した項目は (A) のみである。(B) を選べない。**
> 阻止要件が閉じないまま登録してはならない。**閉じられないなら登録日を後ろにずらす。**
> **阻止要件＝ #1・#2・#3・#14・#16・#17 ＋「#5 の位置づけ（阻止要件とするか否か）を一意に
> 決めること」**（内部ドラフト §7-1-1・§9-1・§9-3・§8-1-1・§4-7-1・§14 による）。
> **この 7 つで阻止要件の全件である**（#5 は *決定* が阻止要件であり、*実装* は阻止要件ではない。
> 下記の 🔴 段落を参照）。
> **#14 を阻止要件に格上げした理由**：§6-6 と §10-1 は既に「登録前に一般表へ置換する」「R11 は
> 登録前実施の前提」と**無条件に**書いており、#14 を非阻止としたままでは §0 と両節が矛盾する。
> さらに現行 `KNOWN_ALIASES` は **recall@k を系統的に押し上げる非対称**を持つ（§6-6）ため、
> 未確定のまま登録すると**確認的仮説の主要評価指標にバイアスを抱えた凍結コードで登録する**ことになる。
> **#3（universe / N）を阻止要件に格上げした理由**（#14 と同型）：
> (a) §6-5・§10-1 の「未作成のため登録時にハッシュを追加するもの」表・§10-8 ④ の 3 箇所が既に
> **無条件に**「登録時に作成する／寄託する」と書いており、非阻止のままでは §0 と 3 節が矛盾する。
> (b) **N は確認的仮説そのものの構成要素**である——§3-2 の H0(1)（超幾何・片側 exact）の期待値は
> `k / N` であり、§6-5 は参考値 N = 19,299 から期待 recall@50 ≒ 0.00258 を導いている。
> universe ファイルを凍結しないまま登録すると、**11 月に HGNC を取り直して N を変える自由度**
> （`locus_group` の解釈・リリース差で数百件は動きうる）が残り、§6-5 が自ら禁じた
> 「N を後から選べる状態」が復活する。
> (c) **阻止要件 #16（R14 universe 全件スモークテスト）は `eval/universe_protein_coding.txt` の
> 存在を前提とする。** #3 を (B) にすると **#16 が実行不能**になり、阻止要件が非阻止項目に
> 依存するという構造的破綻が生じる。
> **⚠️ PI が #3 を非阻止へ差し戻す判断をする場合**は、#15・#7 と同型の A/B 分岐を新設し、
> §6-5・§10-1 の追加ハッシュ表・§10-8 ④ を**全件条件化**したうえで、
> **「N が凍結されていないため、ランダム baseline（sanity floor）の期待値と閾値は事後に変わりうる」**
> という限界を登録本文に明記すること。
>
> **🔴 #5（deny-list 遮断機構）を阻止要件とするか否かは、それ自体が登録前の PI 判断事項である**
> （下記「不整合」4）。内部ドラフト §14 は §4-2-2 の項目 1〜3／項目 4／項目 5・R15 を
> **【v2 登録の阻止要件】と明記**する一方、内部 §4-2-3 の末尾は「v2 登録前に完了しない場合、
> **登録を延期するか**、『遮断機構は未実装であり…』と明記したうえで**登録する**」と fallback を
> 認めている。**両者は矛盾しており、本文面は勝手にどちらかへ寄せない。** PI が登録前に
> **(a)「阻止要件とする」**（(A) のみ。§2-3 の選択 B と §11 の該当括弧を削除する）か、
> **(b)「fallback を認める」**（§2-3 の選択 B と伝播リストを適用する）かを**一意に決める。**
> **この決定が閉じるまで登録しない**（決定すること自体は阻止要件である）。
> 決定結果は §2-3・§11 チェックリスト・内部ドラフト §12 に記録する。
>
> **#15（版ログ・マスクラッパ）と #7（共起頻度 baseline）は阻止要件ではない。ただし両者の
> 性質は異なる**（§F-2-1 の類型 I／類型 II の別）：
> - **#15 は類型 I**（**登録日までに PI が実装状態を事実として確定できる**）。(B) を選ぶ場合は
>   **§4-2-1 の A/B 分岐と伝播リストを全件適用する**（版ログが無ければ §7-7 の凍結対象を
>   一意に同定できない）。清書時には選んだ側だけを残す。
> - 🔴 **#7 は類型 II（事前拘束の条件規則）であり、「登録時に (A)/(B) を選ぶ」対象ではない。**
>   §6-4-1 の分岐は **凍結日 2026-11-14 時点の実装状態のみで機械的に決まり、結果を見て
>   選ぶことはできない。** したがって **§6-4-1 の条件文は登録文面にそのまま残す**
>   （清書時に削除しない。削除すると「実装できなかったので条件付き主張規則は適用されない」と
>   11 月に言える自由度が復活し、§6-4-1 が封じた当のものが戻る）。
>   凍結日時点で未実装であれば保守分岐が自動発動し、主張範囲は機械的に
>   「Open Targets を上回る」へ縮小される。

| # | 未確定項目 | 内部ドラフト | 現状 | 影響するフィールド |
|---|---|---|---|---|
| 1 | **証拠層の一覧（層名・入力データの版／アクセッション／取得日・**種**・per-gene 算式・非ゼロ見込み・🔴 **per-gene スコア出力ファイルのパス**）** | §7-1・§7-1-1(1) | **✅ 2026-10-21 解消。** §6-3-1 (1) に 3 層（L1 文献共有証拠層・L2 経路・相互作用層・L3 発現層）の層名・入力（版・取得日・種・SHA-256）・per-gene 算式・非ゼロ見込み・出力パス（逐語）をすべて記載した（層構成は 2026-10-02 PI 確定、空欄は 2026-10-21 までにすべて解消）。各層のスクリプトの SHA-256 は §10-1 | Design Plan / Variables / Analysis Plan |
| 2 | **統合スコアの層 weight の数値と、その由来の申告** | §7-1-1(2)(3) | **✅ 2026-10-02 解消（PI 確定）。** `w_L1 = w_L2 = w_L3 = 1/3`（等重み・データに基づく調整なし）と、weight 感度分析 6 通り・由来の申告を §6-3-1 (2)(3) に記載した。統合は `pipeline/combine_layers.py`（2026-10-21 作成。分数で計算） | Variables / Analysis Plan |
| 3 | **母集団 N の実数値・HGNC リリース・取得日**、`eval/universe_protein_coding.txt` | §9-1 | **✅ 2026-10-02 解消。** `eval/universe_protein_coding.txt`（**N = 19,299**・HGNC Approved × protein-coding）を作成・凍結した。SHA-256 `72a5709e586e4558d1968a58497d2295c1a4090640975eb9888a82e8b1af51c5`（取得来歴は `eval/universe_alias_provenance.json`） | Variables / Analysis Plan / Other |
| 4 | **gold set の最終 SHA-256** | §4-1・§8 | 現行 `06adf91b…`（2026-08-31 に再実測して一致を確認）。**v2 登録直前に再計算して確定値とする** | Variables / Other |
| 5 | **deny-list 遮断機構の実装**（検索段・全文取得段・遮断ログ・最小テスト・取得マニフェスト） | §4-2-2・§4-2-3・**§4-2-4** | **★解消。2026-10-02 に選択 A で確定し、2026-10-09 に実装完了**（`eval/denylist_filter.py` ＋ `pipeline/retrieval_gate.py`。**7/7 PASS ／ 17/17 PASS**〔2026-10-21 の版 1.1 で 13→17〕）。遮断は取得ツール内部ではなく**証拠コーパスの境界**に置いた（Claude Science の `runtime/<version>/skills/` はアップグレードで削除されるため）。**§2-3 は清書時に A の文面のみを残す** | Design Plan / Other（**Description は選択肢 A を採用**） |
| 6 | **抽出基準（extraction criteria）の事前登録** | §7-1 関連 | **✅ 2026-10-02 解消（(A) 逐語登録・PI 確定）＋ 2026-10-21 補足 6〜9。** §6-3-1 の「抽出基準 5 項目」と「補足規定 6〜9」、および「L1 の点の付け方の補足」に逐語で記載した。§4-8 は (A) の側だけを残す | Design Plan / Variables |
| 7 | **共起頻度 baseline の実装**（`eval/pubmed_cooccurrence_baseline.py`・`gene2pubmed` 取得日／SHA-256／行数） | §5-3 | **🟡 2026-10-22：実装済み・凍結日に実行。** `eval/pubmed_cooccurrence_baseline.py`（テスト 9/9）を作成し、`gene2pubmed.gz`（NCBI。サーバー側の更新 2026-10-20 05:50:03 GMT／**取得 2026-10-22T01:29:39Z**／289,628,289 bytes／全 83,847,730 行・ヒト〔tax_id 9606〕3,348,219 行／SHA-256 `dc2c87692f6dd92261192286d3c10b943ee04b5fae676e94b1c318f1dc94c4a7`／gzip の完全性検査 OK）を取得した。PubMed クエリは**凍結日（日本時間 2026-11-14）より前には動かず**、1 回だけ実行する（出力があれば再実行しない）。ESearch の 1 万件の上限は、出版日で区切った検索の合計が区切らない検索の件数と一致することを確かめて回避する。**§6-4-1 の条件規則（類型 II）は凍結日の成果物の有無で決まるので、条件文として残す** | Variables / Analysis Plan |
| 8 | **実行環境の lockfile**（conda env / requirements の固定とハッシュ） | §8 関連 | **✅ 2026-10-22 解消。** WS の実行環境を repo の `env/` に記録した（conda の明示一覧・export、pip、R のパッケージと sessionInfo、MAGMA v1.10 の実行ファイルの SHA-256、Python 3.11.15・R 4.6.1・Ubuntu 24.04.5・Claude Science 0.1.60）。SHA-256 は §10-1。凍結日の実行はこの環境で行い、版が変わったら逸脱として記録する | Other |
| 9 | **謝辞の指定文言** | §11-8(a) | **✅ 2026-10-22 解消（PI 確定）。** 規約に謝辞の義務・指定文言は無い。科研費（JSPS の指定の文言）と、規約 §7 の範囲の AI for Science の 1 文を併記する文面を §10-4 に記入した | Other |
| 10 | **倫理審査の該当性照会**（九州大学病院規程の該当条項の参照または事務局照会） | §11-8(c) | **✅ 2026-10-22 解消（PI 確定）：倫理審査は不要。** 公開済みの二次データのみで、新規のヒトのデータ取得・個人識別情報を含まない。所属機関への照会は行わず、PI の判断である旨を §10-6 に記載した | Other |
| 11 | **助成契約・コホート規約の条項**（事前レビュー・公表前確認・エンバーゴの有無） | §11-8(b) | **✅ 2026-10-22 調査済み。** 同規約に事前レビュー・公表前確認・エンバーゴ・守秘・公開義務・知的財産の条項は無い。§8 で調査・インタビューへの参加義務あり。§10-5 の 3・§10-11 の Embargo に反映。採択通知メールの個別条件は PI が確認する | Other |
| 12 | **GitHub 公開 URL と公開時点のコミットハッシュ** | §11-8(d) | **✅ 2026-10-22 解消（PI 確定）。** 登録時は登録時点のコミット番号だけを記載し、リポジトリは凍結（2026-11-14）後に公開する（履歴に `gold_set.csv` が最初のコミットから含まれるため。公開時期 A）。§10-8 ⑰・§10-9 | Other |
| 13 | **dev gold を「用いる／用いない」の二択** | §10-1(5) | **✅ 2026-10-22 解消（PI 確定）：用いない。** §7-6 末尾を平叙文に書き換えた（dev gold は作成もしていない） | Analysis Plan |
| 14 | **`eval/hgnc_alias_map.tsv` と生成スクリプト**（名寄せの一般表） | §9-3・§8 | **✅ 2026-10-02 解消。** HGNC から全遺伝子一律に作った別名表 `eval/hgnc_alias_map.tsv`（41,434 件）と生成スクリプト `eval/build_hgnc_alias_map.py` を作成・凍結した。gold 標的だけの非対称表は廃止した。SHA-256 `66925c6a46a663770c16b3b7b9a7dcbb2b339650538f28dda5c53bab9962e6f5` | Variables / Other |
| 15 | **開発期間中の統制スクリプト** `log_ranking_version.py` / `mask_gold_in_dev.py` | §10-1-1・§10-1-2 | **✅ 2026-10-22 解消（PI 確定：選択 A）。** `eval/log_ranking_version.py`（版ログ。統合スクリプトが自動で追記）と `eval/mask_gold_in_dev.py`（遺伝子名を一切出さない盲検の表示器。内部 §10-1-2 の仕様より厳しい側に変更）を作成し、テスト 7/7。清書時に §4-2-1 と §7-7 の【選択 B】を削除する | Design Plan / Analysis Plan / Other |
| 16 | **`eval/test_smoke_full_universe.py`**（universe 全件スモーク） | §8-1-1・R14 | **★解消（2026-10-09）。10/10 PASS を端末・WS の両方で実証。** 改修 R14b により**合成 gold を用い `gold_set.csv` を一度も開かない**構成とした（§7-6 の計数対象外）。SHA-256 `6c56abb16b392686688373caefd9ba30ee1958e1b6a5ef43d81ee1999a7a62b7` | Other |
| 17 | **汚染監査の逐語実行コマンドの確定**（`<PIPELINE_ROOT>` の絶対パス・除外 glob・`--max-bytes` / `--max-hits`）と、**登録直前の再実行結果**（除外後ヒット件数・分類 (a)/(b)/(c) の内訳・出力 JSON の SHA-256・実行日時） | §4-7・§4-7-1・§14 | **未確定**（除外設定が確定しなければ報告値が一意に定まらない。**【v2 登録の阻止要件】**） | Design Plan / Analysis Plan / Other |
| 18 | **`補遺_recoverable判定記録.md`**（標的ごとの検索式・DB・検索日・ヒット件数・スクリーニング基準・判定根拠の所在） | §4-6-2・§14 | **✅ 2026-10-22 解消（PI 確定）。** 手順を先に固定してから Europe PMC で再検索し、補遺 `補遺_recoverable判定記録.md` を作成した（標的ごとの検索式・検索日・件数・読んだ件数・判定・根拠の文）。**結果 yes 17 ／ uncertain 1 ／ no 2**（8/11 は 16 ／ 2 ／ 2）。**SLC6A4 が uncertain → yes**。判定の途中で当てはめた 3 点の解釈を含め、PI が提案どおりで確定した。副次解析 ⑤ は 16 → 17 標的、⑥ は 18 標的のまま。`gold_set.csv` は書き換えず、評価は `--recoverable preregistration/recoverable_judgments_20261022.tsv` で行う（§7-5） | Analysis Plan / Other |
| 19 | **§5-2 のデータ源すべての取得日・SHA-256**——(a) PubMed / PMC OA コーパスのスナップショット取得日、(b) `gene2pubmed` の取得日・SHA-256・行数、(c) **疼痛側 scRNA-seq 5 件**（GSE59739 / GSE103892 / GSE103840 / Tavares-Ferreira 処理済版 / CELLxGENE ヒト DRG `.h5ad`）、(d) **精神側 snRNA-seq**（GSE144136）、(e) **GWAS 2 件**（Johnston 2019 / Howard 2019 23andMe 除外版） | §5-3・§11-7(d) | **2026-10-22 現況に合わせて書き直し。** L2・L3 の入力の取得日・SHA-256 は §6-3-1 に記載済み。(b) `gene2pubmed` は **2026-10-22 に取得**（§9-4・§10-1）。(c) の疼痛側 5 件はいずれも発現層に用いない（§9-4）。**残るのは (a) L1 のコーパスのスナップショット**——登録後に 1 回だけ構築し、実行日時と PMID 一覧の SHA-256 を凍結記録に書く（§6-3-1「L1 のコーパスの作り方」7） | Sampling Plan / Other |
| 20 | **`gold_set.csv` の FKBP5 行の `source_id`** をどちらで確定するか | §4-4 | **✅ 2026-10-22 解消（PI 確定）：CSV は変更しない**（bioRxiv DOI `10.1101/2024.11.01.621278` のまま）。内部 §4-4 の記載を実態に合わせた。遮断リストにはプレプリント版と出版版（PMID `41166420`）の両方が入っているので、遮断の働きはどちらでも同じ。`gold_set.csv` に触れずに済む | Variables / Other |
| 22 | **文献層の抽出基準の明確化（試走で判明）** | §6-3-1 L1 | **✅ 2026-10-21 解消（PI 確定）：§6-3-1 に補足規定 6〜9 を追加。** 以下は経緯： 2026-10-21 の試走で、逐語の 5 項目では一意に決まらない場面が 4 種類あった：①論文で測定しただけの遺伝子（読み出し指標）を主張に数えるか〔見込み数を 3〜5 倍動かす〕 ②負例の範囲 ③新しい解析と既報の再掲が混ざる論文 ④その側として数える表現型の範囲。**基準は逐語で登録するので、登録前に文言を足す** | Analysis Plan |
| 23 | **文献層のコーパスの作り方（検索式・選別・報数）** | §6-3-1 L1 (b) | **✅ 2026-10-21 解消（PI 確定）：§6-3-1「L1 のコーパスの作り方」に逐語で記載。** 以下は経緯： 登録文は「PubMed / PMC OA の全文コーパス」とだけ書き、申請書は「数百報」とだけ書く。**どの論文を読むかで L1 の点数は決まる**ので、検索式（逐語）・データベース・選別の基準・報数の上限・凍結日までに処理しきれない場合の扱いを登録前に固定する | Sampling Plan / Analysis Plan |
| 21 | **正解標的名の封印（公開時期＝A の帰結）** | §10-11 | **未着手。** 本文面には正解標的の名前が **35 行（18 節）** ある（§6-2 の正解リストの説明・§7-5 の SLC6A4 除外の感度分析・§9-5 の申告 1・2 など。2026-10-21 実測）。登録時は名前を伏せ（例：「正解標的 4 件」）、**伏せた名前を書いた封印ファイルの SHA-256 を本文に載せ**、凍結後に公開する。**清書時に全件を処理し、`grep` で残存 0 件を確認する** | 全欄 |
| 24 | **汚染監査⓪（登録直前）が `gold_set.csv` を読み込むこと** | §4-7・§7-6 | **✅ 2026-10-22 解消（PI 確定：(a)）。** §7-6 に「汚染監査⓪の 1 回だけは検索語を作るために読み込むが、recall@k・順位・スコアは計算せず、評価の実行回数に含めない」と例外を明記した。経緯は §4-7 の #17 下書きの末尾 | — |
| 25 | **文献層の点の数え方・ネズミの遺伝子名・汚染監査の範囲** | §6-3-1 L1・§4-7 | **✅ 2026-10-21 解消（PI 確定・3 つとも推奨案）**：1 件＝論文 1 報／記号が同じで HCOP に載る組だけ読み替え／文献由来のファイルは名前の監査から外し機械的検査で代える。§6-3-1「L1 の点の付け方の補足」・§4-7 に逐語 | — |

> [!question] 内部ドラフトに見つけた不整合（**勝手に直していない。PI の判断を仰ぐ**）
> 1. **gold_set.csv の SHA-256 が §4 と §8 で異なる。** §4 冒頭は `a5407a8d63942a47…`（v1.2 時点）、
>    §8 の表は `06adf91b3e35c017…`（v1.6 で `source_id` 列追加後）。**ディスク上の実測値は
>    `06adf91b…`**（2026-08-31 実測）で §8 と一致する。§4 の記載が更新漏れと思われる。
> 2. **置換検定の実装方法が §6-5 と §14 で矛盾。** §6-5（v1.6）は「**全数列挙（乱数を使わない）**」
>    と確定しているが、§14 のチェックリスト R4 は「**100,000 回・seed 20260901**」のままである。
>    **本文面は §6-5（全数列挙）に従って書いた。**
> 3. **MDD の標的数が §5-2-2 と §11-4 で異なる。** §5-2-2 の凍結表は「MDD `MONDO_0002009`（6,324 標的）」、
>    §11-4 のスモークテスト表は「`associatedTargets.count` = 6,601」。同じ 2026-08-11 の記録である。
>    別々の量（API の count と取得後の行数）を指している可能性が高いが、**本文面では断定を避け、
>    凍結 CSV の総行数 6,406 と非ゼロ 260 のみを記載した。**
> 4. 🔴 **deny-list 遮断機構（#5）が阻止要件かどうかが §14 と §4-2-3 で矛盾する。**
>    §14 は §4-2-2 の**項目 1〜3／項目 4／項目 5・R15** の 3 行すべてに **【v2 登録の阻止要件】**と
>    明記する。一方 §4-2-3 の末尾は「**未実装の場合の扱い（事前固定）**：v2 登録前に完了しない場合、
>    **登録を延期する**か、『遮断機構は未実装であり、隔離は §4-7 の監査による事後検知のみである』と
>    §4-2 の表・Abstract・Methods に明記したうえで**登録する**」と fallback を認めている。
>    **「阻止要件」と「fallback を認める」は両立しない。** 本文面はどちらにも寄せず、
>    §0 前文で**PI の一意な決定を登録前に要求する**形にした（→ §2-3・§11）。
> 5. **共起頻度 baseline の PMID 集合ファイルのハッシュ登録時期について、内部 §5-3 の規定と
>    内部 §8 の表の記載が食い違っている。** 内部 §5-3 は `out/cooccurrence_query_pmids.txt` の
>    **SHA-256 を §8 のハッシュ表に登録する**と規定し、かつ同じ §5-3 が **PubMed クエリの実行日を
>    「1 回のみ・凍結日 2026-11-14 と同日」**と固定している。**凍結日に生成されるファイルの
>    ハッシュを、登録時（凍結前）に登録することはできない。** 一方、内部 §8 の表の当該行は
>    既に「（未取得。**凍結日に取得し v2／Results に記載**）／予定」となっており、**表の側は
>    実行可能な形になっている。矛盾しているのは §5-3 の規定文である。**
>    本文面は §10-1 の「登録時にハッシュを追加するもの」に当該ファイルを**入れていない**（§8 の表と同じ扱い）。
>    **PI は §5-3 の規定文を §8 の表に合わせて是正すること**（例：「登録時に登録するのは
>    `gene2pubmed` とスクリプトのハッシュに限り、PMID 集合のハッシュは凍結記録に記載する」）。
>    **勝手に直していない。**
> 6. 🔴 **内部ドラフト v1.7 の事前アクセス申告が、本文面 §9-5 申告 1（単一細胞予備デモ）と
>    正面から矛盾する。** 内部 §11-1 は「**実施済みなのは以下のみ**」として 6 項目を
>    **排他的に列挙**しており、単一細胞の予備解析は含まれない。内部 §11-7(d) の申告表は
>    「**公開 scRNA-seq データ（発現層 scVI 用）｜未実施（ダウンロードしていない）**」と明記する。
>    さらに内部ドラフト全文を `予備デモ` / `scvi_demo` / `CELLxGENE` / `DRG` / `単一細胞` /
>    `score_genes` / `2026-07` で grep して**ヒット 0 件**であり（2026-08-31 実測）、
>    予備デモは内部ドラフトのどこにも存在しない。
>    **内部ドラフトは §10-8 ① として本登録と同時に寄託される**ため、登録本文が「取得済・解析済」、
>    添付が「未実施」と述べる状態で登録されることになる。
>    **勝手に直していない。PI が内部ドラフト側（§11-1 の実施済み列挙・§11-7(d) の該当行）を
>    §9-5 申告 1 に合わせて更新する**（→ §11 のチェック項目）。
> 7. **内部 §14 のチェックリスト「§5-2 疼痛側 EFO 集合（7 件）を `opentargets_baseline.py` の
>    `PAIN_IDS` に反映」は実装と食い違う。** v1.5 で決定規則方式（`HP_0012532` の descendants の
>    うち `associatedTargets.count ≥ 10`）へ変更済であり、**現行スクリプトに `PAIN_IDS` という
>    定数は存在しない**（2026-08-31 実測）。登録文面 §6-4 の記述（疼痛 EFO 7 採用 / 3 除外）は
>    `eval/frozen/opentargets_baseline_26.06_meta.json` と完全一致しており**登録文面への実害は無い**が、
>    内部ドラフトを寄託する以上、PI が内部 §14 の当該行を是正すること。
> 8. **内部 §4-2-3 は `eval/verify_manifest_vs_denylist.py` を「（未作成）」と書くが、実ファイルが
>    存在し、内部 §8 のハッシュ表には `2a1f3be6…` として登録済である**（2026-08-31 にディスク値と
>    一致を実測）。同一文書内で「未作成」と「凍結済ハッシュあり」が同居している。
>    PI が内部 §4-2-3 の記載を実態に合わせること。
> 9. 🔴 **内部 §11-7(d) の申告表の Open Targets 行が、本文面 §9-5 申告 2 および内部 §5-2-2 と
>    矛盾する（不整合 6 と同じ表の隣接行）。** 内部 §11-7(d)（「申告：2026-08-11 時点で実際に
>    アクセス済みのデータ」）の Open Targets 行は、観察内容を「`dataVersion 26.06` /
>    `apiVersion 26.6.3`、疾患 ID の解決可否と `associatedTargets.count`。**個別標的のスコアも
>    gold との突き合わせも見ていない**」と**断定**している。一方、同じ内部ドラフトの **§5-2-2 は
>    「baseline 構築時、確認のため合成スコア上位 15 行を表示した。その中に gold 標的が含まれて
>    いること（`OPRM1` / `OPRK1` / `SLC6A4` / `GRIN2B`）を目視した」と申告**しており、
>    **内部ドラフト内で自己矛盾している**（2026-08-31 に内部 §11-7(d)・§5-2-2 の両方を実測）。
>    **本文面 §9-5 の申告 2 は §5-2-2 側に従って記載した。勝手に直していない。**
>    **PI が内部 §11-7(d) の当該行を §5-2-2 に合わせて更新する**（→ §11 のチェック項目）。
>    ⚠️ 内部ドラフトは §10-8 ① として本登録と同時に寄託されるため、是正しないまま登録すると
>    **登録本文が「上位 15 行を目視した」と自主申告し、添付が「見ていない」と否定する**状態になる。
>    🔴 **是正は当該行のセルだけでは足りない。内部 §11-7(d) の表頭「観察した内容（構造情報のみ）」も
>    あわせて改める。** 本文面 §9-4 の対応する表頭は既に「**原則として構造情報。例外は §9-5 に
>    申告する**」に改めてある。**行だけを直しても、表の見出しが「構造情報のみを見た」と宣言し
>    続ける限り矛盾は解消しない**（同じことは不整合 6 の是正——CELLxGENE 行——にも当てはまる）。

---

## 1. Title

> [!note] コピー用（英語）
> ```
> Cross-Tissue Mining of Shared Molecular Pathways and Cell-State Programs in Chronic Pain and Psychiatric Comorbidity: An Agentic, Benchmarked, Reproducible Target-Nomination Pipeline — Analysis Plan (public preregistration, v2; not peer-reviewed)
> ```

> [!note] コピー用（日本語・OSF の説明欄先頭に併記する）
> ```
> 慢性疼痛と精神疾患併存に共有される分子経路・細胞状態プログラムの組織横断マイニング
> — エージェント駆動・ベンチマーク付き・再現可能な創薬標的ノミネーション・パイプライン
> 解析計画（公開事前登録 v2。査読は受けていない）
> ```

- 課題名の本体部分は採択申請書 [[Project/研究費/Claude Science/申請ドラフト_v4.md]] §1 の表記をそのまま用いる。
- **副題に "not peer-reviewed" を明記**することで、OSF の "Registration" 表示や
  "preregistration" の語から **Registered Report と誤読されることを防ぐ**。
- **"novel" / "first" を用いない**（新規性の主張は §4-4「先行研究との関係」で位置づける）。

> 内部ドラフト §冒頭（版の扱い）・§14 を参照。

---

## 2. Description / 要旨

> [!important] このフィールドの構成
> ①目的 → ②設計 → ③**確認的部分と探索的部分の切り分け（1文で明示）** → ④先行研究との関係
> → ⑤**held-out の原理的限界**（内部ドラフト §4-3 により Abstract 記載義務）
> → ⑥**共起頻度 baseline の併記**（§5-3 により Abstract 記載義務）
> → ⑦遮断機構の状態（**選択 A / B のどちらかを必ず選ぶ**）

### 2-1. English（コピー用・約 450 words）

```
Chronic pain and psychiatric conditions (depression, anxiety) co-occur far more often
than chance, and a shared low-grade inflammatory / neuroimmune substrate has been
repeatedly proposed. This project asks which molecular pathways and cell-state programs
are shared across the two conditions, and which of those are druggable or repurposable.

Design. This is an entirely in-silico, secondary-data study using public resources only
(PubMed / PMC OA, Open Targets, HGNC, NCBI gene2pubmed, public scRNA-seq / snRNA-seq and
GWAS). An LLM multi-agent pipeline (driven by Anthropic Claude) mines a citation-verified
literature corpus, builds a cross-database target map (UniProt / Reactome / ChEMBL / GEO /
ClinVar), re-analyses pain-side (mouse DRG) and psychiatric-side (human
cortex) single-nucleus data for direction-concordance, and emits a single ranking over the
protein-coding gene universe. Species differ between the two sides: the pain-side
single-nucleus data are mouse DRG from a nerve-injury model only, and no human pain-side
single-cell data and no spinal dorsal horn data are used; the psychiatric side
is human cortex. Cross-side direction-concordance therefore depends on ortholog mapping,
which we state as a limitation. Blinding is impossible: a single PI develops, runs and
reports the analysis. Procedural controls (a fixed calendar freeze date, capped evaluation
runs, frozen code hashes, full deposition of logs) replace blinding and are described
explicitly, including their limits. Note on the word "reproducible" in the title: it refers
to the evaluation stage (frozen ranking CSV -> frozen metric code -> reported numbers), not
to re-execution of the generative pipeline, whose LLM agents are not deterministic.

Confirmatory vs exploratory. Only one part of this project is confirmatory: whether the
pipeline recovers a set of 20 held-out, previously known shared targets at higher
recall@k (k = 50 and 100, both fixed in advance) than a frozen Open Targets baseline
(dataVersion 26.06, frozen 2026-08-11). Everything else — the newly nominated targets
outside the held-out set and their biological interpretation — is exploratory and has NOT
been experimentally validated. The rigour of the confirmatory benchmark does not transfer
to the nominated targets.

Relation to prior work. Multi-agent LLM systems for therapeutic hypothesis generation and
target discovery, citation-verifying literature agents, and benchmarking of LLM target
rankings against Open Targets by top-K recovery of known targets have all been reported
previously. In particular, TargetBench 1.0 has already compared a panel of LLMs — including
Claude-Opus-4 — against Open Targets by how many known clinical-stage targets they
recover in their top K (precision at top K) over an
HGNC protein-coding gene universe of comparable size to the one used here. This project
does not claim any of these as new. Its increments are (i) the controlled conditions — a
publicly registered analysis plan fixed before any ranking is generated, a deny-list of the
evidence sources behind the held-out set whose identifiers are published in full, exact
inference, and a stopping rule — and (ii) the application domain, the pain-psychiatry
comorbid pair (a co-occurring pair of conditions rather than a single disease) evaluated
across peripheral and central tissue and across species (mouse DRG in a nerve-injury
model on the pain side, human cerebral cortex from patients with major depressive
disorder on the psychiatric side, linked by one-to-one orthologs).

Limits stated up front. Isolation from an LLM's pre-training corpus is impossible in
principle. "Held-out" here means held out from the pipeline-construction corpus only, so
the claim is calibration of reconstruction from public information, not prediction of
unknown biology. Because the 20 targets are among the most-studied molecules in the field,
recall@k may partly measure literature prominence; a PubMed co-occurrence ranking is
therefore registered as a third baseline and will be reported alongside the main result
regardless of outcome. Whether this baseline is available for the main analysis is fixed
in advance by a pre-committed rule that does not depend on when it is implemented: if the
script eval/pubmed_cooccurrence_baseline.py and its outputs do not exist at the time the
freeze procedure is completed, we will under no circumstance claim to outperform "existing
approaches"; the claim will be restricted to outperforming Open Targets, and the statement
that recall@k may be explained by literature prominence will be placed in both the Abstract
and the Discussion - that is, the same treatment as if the co-occurrence baseline had not
been outperformed. The failure to implement will be recorded as a deviation. The rule is
mechanical: no discretion is exercised at the freeze date.

This is a public preregistration. It has not undergone peer review and is not a
Registered Report.
```

### 2-2. 日本語（コピー用・英語版の直後に併記する）

```
慢性疼痛と精神疾患（うつ・不安）は偶然を大きく超えて併存し、その背景に低グレードの
炎症・神経免疫の共有基盤があると繰り返し提案されてきた。本研究は「両者に共有される
分子経路・細胞状態プログラムは何か」「そのうち創薬可能／リポジショニング可能な標的は
どれか」を問う。

設計。完全に in silico の二次データ研究であり、公開データのみを用いる（PubMed / PMC OA、
Open Targets、HGNC、NCBI gene2pubmed、公開 scRNA-seq / snRNA-seq、公開 GWAS）。
LLM マルチエージェント（Anthropic Claude を駆動核とする）が引用検証付きの文献コーパスを
マイニングし、cross-database の標的マップ（UniProt / Reactome / ChEMBL / GEO / ClinVar）を
構築し、疼痛側（マウス後根神経節）と精神側（ヒト大脳皮質）の単一核データを
同一パイプラインで再解析して方向一致を検証し、protein-coding gene の母集団に対する
ランキングを 1 本だけ出力する。**両側で種が異なる**——疼痛側の単一核データは
**マウス後根神経節の神経損傷モデルのみ**であり、**ヒトの疼痛側の単一細胞データと
脊髄後角のデータは用いない**。精神側はヒト大脳皮質である。したがって両側の方向一致は
**オルソログ写像を介した比較に依存する**。この点を限界として明記する。単独 PI が開発・実行・執筆をすべて担うため**盲検化は
行えない**。凍結日の暦日固定・評価実行回数の上限・コードのハッシュ凍結・ログの全件寄託
という手続き的統制でこれを代替し、その**限界も含めて**明示する。なお課題名の
「**再現可能（reproducible）**」は**評価段階**（凍結ランキング CSV →凍結済み指標コード→報告数値）を
指すのであって、**LLM エージェントが非決定的である生成パイプラインの再実行を指すものではない。**

確認的部分と探索的部分。**確認的なのは 1 点のみ**である——すなわち、本パイプラインが
held-out とした既知の共有標的 20 件を、凍結済み Open Targets baseline（dataVersion 26.06、
2026-08-11 凍結）より高い recall@k（k = 50 および 100。いずれも事前固定）で回収できるか。
**それ以外——held-out 外の新規標的ノミネーションとその生物学的解釈——はすべて探索的であり、
実験的検証はされていない。** 確認的ベンチマークの厳密さは、ノミネートされた標的の確からしさ
には転移しない。

先行研究との関係。創薬仮説生成・標的探索のためのマルチエージェント LLM、引用検証を行う
文献エージェント、および LLM の標的ランキングを Open Targets に対し「上位 K 件での既知標的の
回収」で評価するベンチマークは、**いずれも既に報告されている。** とりわけ **TargetBench 1.0**
は、**Claude-Opus-4 を含む複数の LLM と Open Targets を、本研究とほぼ同規模の HGNC
protein-coding 遺伝子の母集団上で「上位 K 件に既知の臨床段階標的をどれだけ回収できるか（precision at top K）」により比較済み**である。
**本研究はこれらを新規とは主張しない。** 本研究の増分は (i) **統制条件**——ランキングを 1 本も
生成する前に公開登録された解析計画、held-out の根拠文献の deny-list（識別子を全件公開する）、
厳密検定、停止規則——と、(ii) **適用領域**——単一疾患ではなく**併存する 2 疾患**という問いを、
末梢組織と中枢組織、さらに種をまたいで評価する疼痛×精神の併存ペア（疼痛側は**マウス後根神経節の
神経損傷モデル**、精神側は**ヒト大うつ病患者の大脳皮質**。1 対 1 オルソログで結ぶ）——の 2 点に限られる。

限界を先に述べる。**LLM の事前学習コーパスからの隔離は原理的に不可能である。** 本研究の
"held-out" は**パイプライン構築コーパスからの隔離に限定**され、主張は「公開情報からの
再構成能力の較正」であって「未知の生物学の予測」ではない。また 20 標的は当該分野で
最も研究された分子を多く含むため、recall@k は文献上の知名度を部分的に測っている可能性が
ある。そのため **PubMed 共起頻度ランキングを第 3 の baseline として事前登録し、結果の
向きにかかわらず主結果と併せて報告する。** ただし**この baseline を主解析で用いられるか否かは、
実装の時期に依存しない事前拘束の条件規則によって決まる**——**凍結手続きが完了した時点で
`eval/pubmed_cooccurrence_baseline.py` とその出力が存在しない場合、本研究は
「既存アプローチを上回る」とはいかなる場合も主張せず**、主張を「**Open Targets を上回る**」に
限定し、「recall@k は文献上の知名度で説明されうる」旨を Abstract と Discussion の双方に
明記する（＝「上回らなかった」場合と同じ扱いとする）。実装できなかった事実は逸脱として記録する。
**この判定は成果物の有無で機械的に決まり、凍結日に裁量を働かせる余地はない。**

本文書は公開事前登録である。**査読を受けておらず、Registered Report ではない。**
```

### 2-3. 遮断機構の状態（**★2026-10-02 に選択 A で確定、2026-10-09 に実装完了**）

> [!success] **確定：選択 A（遮断機構・取得マニフェストを実装して登録する）。**
> 実装は `eval/denylist_filter.py`（遮断本体）＋ `pipeline/retrieval_gate.py`
> （証拠コーパスへの唯一の入口）。テストは **7/7 PASS ／ 17/17 PASS**（いずれもネットワーク不要。後者は 2026-10-21 の版 1.1 で 13 項目から 17 項目に増えた：累計件数・記録の全識別子での照合・コーパスの遮断リスト再照合）。
> **清書時は下記 A の文面のみを残し、B の分岐と伝播リストは削除する**（類型 I・§F-2-1）。
> 設計の根拠と限界は内部ドラフト **§4-2-4** に記載した。
> **★2026-10-21**：Claude Science には repo ではなく、**正解標的を名指しするファイルを 1 つも含まない専用フォルダ**（`pipeline/build_agent_view.py` が作成。遮断リストは識別子の行だけ）**だけを見せる**。経緯と限界は内部 §4-2-4。

> [!danger] 未確定項目 #5 に対応する（**以下は確定前の記録として残す**）。**選ばずに登録してはいけない。**
> **⚠️ この選択は §2-3 のローカルな分岐ではない。** 選択結果は登録文面全体に伝播させる。
> **選択 B を採ると、実装を前提に書かれた記述が履行不能な約束として登録本文に残る。**
> 内部ドラフト §4-2-3 は「『取得マニフェストを実装した』と書いて実装しないことは、
> いかなる場合も行わない」と明記している。
>
> **選択 B を採る場合に、あわせて必ず修正する箇所（全リスト）**：
> | 箇所 | B のときの扱い |
> |---|---|
> | **§4-3 の約束 2**（取得マニフェスト `out/retrieved_manifest.jsonl` の寄託と積集合の報告） | **削除し、代わりに次の 1 文を同じ位置に置く**：「**deny-list の遮断機構と取得マニフェストは実装しておらず、隔離は §4-7 の事後の文字列監査のみである。**」（削除だけでは、約束 1・3 が残るために「遮断が未実装である」ことを §4-3 から読み取れなくなる） |
> | **§5-2 のデータ源表**「**deny-list 適用後**のコーパスを用いる」 | 「**deny-list は識別子リストとして公開するが、コーパス構築段での機械的遮断は行わない**」に置き換える |
> | **§10-8 の寄託物 ⑩ 遮断ログ ／ ⑬ 取得マニフェスト ／ ⑭ 突合検証 JSON** | **一覧から削除する**（存在しない寄託物を約束しない） |
> | **§7-7 の凍結日作業**「取得マニフェスト突合検証」 | **削除する** |
> | **§2-1・§2-2 の Description 増分 (i)** | 現行の文言は既に B でも履行可能（「識別子を全件公開する deny-list」）であり**修正不要**。**選択 A の場合にのみ**下記の追記文で遮断実装に言及する |
> | **§10-1 の「未作成のため登録時にハッシュを追加するもの」リスト** | `eval/test_denylist_blocking.py`（内部 §4-2-2 項目 4 の遮断機構テスト）と**パイプライン側の deny-list 遮断モジュール**を**リストから削除する**（B では存在せずハッシュを追加できない）。あわせて §10-1 のハッシュ表に既掲載の `eval/verify_manifest_vs_denylist.py` に「**取得マニフェストが未実装のため本研究では実行しない**」旨の注記を付す（出力を生む対象が存在しない凍結コードであることを明示する） |
> | **§4-7 の除外対象リスト** | 除外理由に挙げた「**取得マニフェストと遮断ログ**（専用の突合スクリプトで正規化つき照合を行う対象）」の行を**削除する**（または「**選択 A の場合に限る**」と条件化する）。B ではこの 2 ファイルが存在せず、除外理由の説明が空振りするため。**§4-7 の報告値＝除外後ヒット件数の定義に直接かかわる** |
> | 🔴 **§4-4 の増分 1**（「本研究が主張する増分は次の 2 点に限られる」の 1 番目。**登録本文に逐語で置く文**） | 「deny-list による**根拠文献の隔離**」を「**deny-list の識別子を全件公開すること、および §4-7 の事後の文字列監査**」に置き換える。**B では機械的な遮断機構が存在しないため「隔離」と書かない**（§4-3 に置く 1 文「遮断機構と取得マニフェストは実装しておらず、隔離は §4-7 の事後の文字列監査のみである」と正面から矛盾するため）。**選択 A の場合のみ**「**検索段・全文取得段での deny-list 遮断と取得マニフェストによる根拠文献の隔離**」と書く。§4-4 は A/B の両方の逐語文を併記してあるので、清書時に選んだ側だけを残す（**類型 I**。§F-2-1） |
>
> **最も安全なのは、遮断機構と取得マニフェストを実装してから選択 A で登録することである。**

**【選択 A：遮断機構・取得マニフェストを実装して登録する場合】** 以下を追記する。

```
Isolation is implemented, not merely declared: the pipeline filters both the search stage
and the full-text retrieval stage against a frozen deny-list, and records every document
it did retrieve in out/retrieved_manifest.jsonl. The verification we will report is the
intersection of the retrieved-identifier set with the deny-list; it will be reported even
if it is empty, and any non-empty intersection will be reported in full as a deviation
without rebuilding the ranking. We verify this only to the extent that it is mechanically
detectable, and we do not claim completeness. Blocking sits on the corpus boundary rather
than inside the retrieval tools: the scoring code reads only the gated corpus and aborts if
any record lacks the gate's stamp, so material obtained outside the gate cannot enter the
score. We do not claim that it cannot be read -- detection of that case rests on the
contamination audit, which we report whatever it finds.
```

和文 Description の末尾に併記する追記文（**英文と同時に追記する**）：

```
隔離は宣言ではなく実装で担保する。パイプラインは検索段と全文取得段の双方で凍結済み
deny-list による遮断を行い、実際に取得した文献を out/retrieved_manifest.jsonl に全件記録する。
報告する検証値は「取得した識別子集合と deny-list の積集合」であり、0 件でも記載する。
積集合が空でなかった場合は全件を逸脱として報告し、ランキングを作り直さない。
この検証は機械的に検出可能な範囲に限られ、網羅性は主張しない。
遮断は取得ツールの内部ではなく証拠コーパスの境界に置く。スコアリングはゲートを通った
コーパスのみを読み、ゲートの証印が無いレコードが 1 件でもあれば停止する。したがって
ゲート外で取得した文献はスコアに入りえない。ただし読むこと自体を防げるとは主張せず、
その場合の検知は汚染監査に委ね、結果は内容にかかわらず報告する。
```

**【選択 B：未実装のまま登録する場合】** 以下を追記する（**内部ドラフト §4-2-3 の逃げ道封鎖規定に従う逐語文**）。

```
The deny-list blocking mechanism is NOT implemented at the time of registration. Isolation
therefore rests on post-hoc string-level auditing only, and whether blocking worked cannot
be verified: a block log can only show how often a filter fired, and cannot show the
absence of leaks. We state this regardless of the direction of our results.
```

和文 Description の末尾に併記する追記文（**英文と同時に追記する**）：

```
deny-list の遮断機構は登録時点で実装されていない。したがって隔離は事後の文字列監査のみに
依拠しており、遮断が機能したか否かは検証できない。遮断ログは「フィルタが何回作動したか」を
示せるだけであり、漏れが無かったことは示せない。この記載は結果の向きにかかわらず行う。
```

> 内部ドラフト §1・§2・§4-3・§5-3・§7・§11-6・§13 を参照。先行研究の位置づけは
> 2026-08-31 の novelty 監査報告に基づく（→ §4-4「先行研究との関係」）。

---

## 3. Hypotheses

> [!important] **確認的仮説のみ**を記載する。探索的な問いはここに書かない。

### 3-1. 主要仮説（1 本）

> エージェント駆動・引用検証付きの標的ノミネーション・パイプライン（**§6-3-1 で層一覧と
> 統合 weight を一意に定義した構成 1 本**）は、**held-out 正例 20 標的を、Open Targets
> baseline より高い recall@k（k = 50 および 100）で回収する。**

> [!danger] **この仮説文が指す「構成」は §6-3-1 で定義される。**
> §6-3-1 が空欄のままでは主要仮説の介入が未定義であり、**確認的事前登録として成立しない。**
> §6-3-1 は **【v2 登録の阻止要件】**である（未確定 #1・#2）。

方向性仮説であるため、**すべての検定を片側とする**。

### 3-2. 帰無仮説（4 本を明示）

| # | 帰無仮説 H0 | 検定 | 位置づけ |
|---|---|---|---|
| **H0(1, k=50)** | recall@50 はランダム順位から期待される水準（= k/N）と差がない | 超幾何分布・**片側 exact** | **sanity floor**（下限確認） |
| **H0(1, k=100)** | recall@100 はランダム順位から期待される水準と差がない | 超幾何分布・**片側 exact** | **sanity floor** |
| **H0(2, k=50)** | recall@50 は Open Targets baseline と差がない | McNemar・**片側 exact**（二項） | **実質的な検定** |
| **H0(2, k=100)** | recall@100 は Open Targets baseline と差がない | McNemar・**片側 exact**（二項） | **実質的な検定** |

> [!warning] 厳密さの水増しをしない（**この段落をそのまま登録する**）
> **対ランダム（H0(1)）は sanity floor であり、実質的な仮説検定ではない。** 期待 recall@k は
> k/N ≒ 0.0026（k=50）〜 0.0052（k=100）であり、機能しているパイプラインならほぼ確実に
> 棄却される。棄却できない場合は「仮説が支持されなかった」ではなく **実装の不具合を疑う**。
> したがって本研究の**実質的な仮説検定は McNemar の 2 本（k=50, 100）である**と本文・Methods に
> 明記する。「4 本の仮説検定を行った」とは書かない。
> ただし**成功判定の条件式そのものは 4 本の同時棄却のまま変更しない**（sanity floor を
> 通らない結果を「成功」と呼ばないため）。

### 3-3. 探索的な問い（**仮説として登録しない**）

- held-out 外の新規標的ノミネーションとその生物学的解釈（**実験的検証なし**）
- 三層三角測量（発現 scVI ／ 遺伝 Evo 2 ／ 構造 Boltz-2・OpenFold3）の解釈
- cross-tissue の方向一致の詳細
- recall@k 曲線の連続図示、層サブセット・weight 変更・モデル変更による別構成の recall@k
- **同一構成での独立再実行 3 回による recall@k のばらつき評価**（§7-6 段階 (ii)。
  内部ドラフト §8-2-1。**完全に探索的であり、主解析を差し替えない**）

> 内部ドラフト §2-1・§2-2・§6-1・§13 を参照。

---

## 4. Design Plan

### 4-1. Study type

**Observational / computational（in silico の二次データ解析）。** 介入試験ではない。
ただし**本研究における「介入」はパイプラインそのもの**であり、**§6-3-1 で
（証拠層の一覧と統合 weight を数値で列挙して）構成 1 本を一意に定義**する
（構成を変えて主解析に差し替えることを禁じるため）。
**§6-3-1 が確定していない状態では確認的仮説の介入が未定義であるため、登録しない。**

### 4-2. Blinding（**申告**）

> [!danger] **盲検化は行わない（行えない）。**
> 実施者は単独 PI（藤本晃嗣）1 名であり、パイプライン開発・評価実行・執筆をすべて担当する。
> 代替として以下の手続き的統制を置く：
> - **主解析ランキングの凍結日を暦日で事前固定**（2026-11-14。技術的理由に限り最大 3 営業日の
>   遅延を許容し、結果や中間出力の見え方を理由とする延期・前倒しは行わない）
> - **gold に対する評価実行回数の上限**（段階ごとに 1 + 3 + 5 = **合計 9 回**）
> - **凍結コードの SHA-256 による provenance**
> - **【§4-2-1 の選択 A の場合のみ】開発期間中に生成した全ランキング版のログ**
>   （`out/ranking_versions.jsonl`）の寄託。**選択 B（版ログ未実装）では、この統制は存在しない**
> - **全レポート JSON（失敗実行分を含む）の寄託**（版ログの有無にかかわらず行う）
>
> **統制の強制力の限界も申告する（この段落を登録本文に含める）**：
> 1. **PI は gold 20 標的を記憶している**（自らキュレーションしたため）。中間ランキング CSV を
>    直接開けば、`recall_at_k.py` を一度も起動せずに recall@100 を概算できる。
>    **【選択 A の場合】**マスクラッパ（`eval/mask_gold_in_dev.py`）は既定の閲覧経路を変えるにすぎず、
>    **物理的に防止できない**。
>    **【選択 B の場合】**マスクラッパは実装されていない。したがって内部ドラフト §10-1-2 の
>    規定に従い、次の文を**そのまま**登録本文・Methods に置く——
>    **「開発者の記憶による gold 標的の目視という経路は統制されていない」。**
> 2. **【選択 A の場合】版ログは「記録した版」しか示さない。** 記録せずに生成した版の不在は示せない。
>    **【選択 B の場合】版ログ自体が存在しない。** したがって「凍結日時点の最新版を凍結した」ことは
>    版ログでは示せず、§7-7 の代替規則（凍結記録への SHA-256 とタイムスタンプの転記）に依拠する。
> 3. したがって本研究の held-out の主張は **「規則を明文化し、検証可能な痕跡を最大限残した
>    うえでの自己申告」**である。**「盲検化された」「第三者に検証された」とは書かない。**

#### 4-2-1. 版ログ・マスクラッパの実装状態（**登録前に A / B のどちらかを選ぶ**。未確定 #15）

> [!danger] **#5（§2-3）と同型の分岐である。実装しない成果物を約束しない。**
> `eval/log_ranking_version.py`（版ログ）と `eval/mask_gold_in_dev.py`（開発時マスクラッパ）は
> **2026-08-31 時点で未作成**である（内部ドラフト §10-1-1・§10-1-2・§14 の R16）。
> R16 は §14 で **阻止要件として表示されていない**ため、(B) を選ぶことは制度上可能である。
> **ただし (B) を選ぶと、§7-7 の凍結手続きの同定手段そのものが失われる**——版ログが無ければ
> 「凍結日時点の最新版」を機械的に同定できず、**「最も良く見えた版を凍結する」自由度が復活する。**
> **最も安全なのは、両スクリプトを実装してから選択 A で登録することである。**

> [!success] **★2026-10-22 PI 確定：選択 A（両スクリプトを実装した）。清書時に下の【選択 B】と伝播リストを削除する（類型 I）**
> `eval/log_ranking_version.py`（版ログ）は内部 §10-1-1 の仕様どおり。**ランキングを書く統合スクリプト（`pipeline/combine_layers.py`）が自動で
> 1 行追記する**ので、記録するかどうかを人が決める余地がない。`freeze-target` で「凍結日以前に作られた最大の版」を示し、現物と照合する。
> `eval/mask_gold_in_dev.py` は内部 §10-1-2 の仕様から**厳しい側に変更**した：仕様の「gold 20 標的の行だけを `<MASKED>` にする」方式は、
> **伏せた行の位置そのものが正解の順位を教えてしまう**（3 位と 17 位が伏せてあれば、そこに正解がいる）うえ、伏せる行を決めるのに
> 開発期間中に `gold_set.csv` を読む必要がある（§7-6 の読み込み回数 0 とぶつかる）。そこで**遺伝子名を 1 つも出さず、件数と点の分布だけを
> 表示する**盲検の表示器とした。正解を知らずに作れ、正解の順位について何も漏らさない。テスト 7/7（表示に遺伝子名が出ないこと・
> どの道具も `gold_set.csv` を開かないことを含む）。技術的な限界（PI がファイルを直接開くことは防げない）は内部 §10-1-2 のとおり Methods に書く。

**【選択 A：両スクリプトを実装して登録する場合】** §4-2 の統制箇条書き・§7-7・§10-8 ⑯ を
現行のまま用いる。両スクリプトを凍結対象とし、SHA-256 を §10-1 に登録する（内部 §14 の R16）。

**【選択 B：未実装のまま登録する場合】** 以下を**全件**適用する（**伝播リスト**）。

| 箇所 | B のときの扱い |
|---|---|
| **§4-2 の統制箇条書き**「全ランキング版のログ…の寄託」 | **条件化済**（本節 A の場合のみ）。あわせて内部 §10-1-2 の逐語文 **「開発者の記憶による gold 標的の目視という経路は統制されていない」** を §4-2 の限界申告 1 と Methods にそのまま置く |
| **§4-2 の限界申告 1**（マスクラッパへの言及） | **条件化済**。B では「マスクラッパは実装されていない」と明記する（実在を前提にした文言を残さない） |
| **§7-7 の凍結対象の同定手段** | **版ログ以外で一意に定義する**（§7-7 の【選択 B】欄。凍結日時点の `out/pipeline_ranking.csv` の **SHA-256 とファイル更新時刻（UTC）を凍結記録に転記**する） |
| **§10-8 の寄託物 ⑯**（`out/ranking_versions.jsonl`） | **一覧から削除する**（存在しない寄託物を約束しない） |
| **§10-1 の「登録時にハッシュを追加するもの」** | `eval/log_ranking_version.py` / `eval/mask_gold_in_dev.py` を**リストから削除する** |

> [!warning] **§7-7 の代替規則は内部ドラフトに規定が無い（PI の採否判断が要る）**
> 内部 §10-1-1・§10-2 は凍結対象を**版ログのみ**で定義しており、**版ログを実装しない場合の
> 代替規則を置いていない。** 本文面はその空白を埋めるために §7-7 に代替規則を明記したが、
> **これは本文面が新たに提案した規則であり、内部ドラフトからの転記ではない。**
> **PI は登録前に採否を判断し、採る場合は内部ドラフト §10-1-1／§10-2 にも同じ規則を追記すること。**

### 4-3. 隔離（isolation）の設計 — **「したことの全リスト」として書く**

> [!important] 本研究は「混入がないこと」を証明しない（**この方針を登録本文に含める**）
> 完全性の証明は原理的に不可能であるため、**代わりに次の 3 つを約束する**。
> 1. **遮断した識別子の全リストを公開する**：`eval/denylist_gold_sources.txt`
>    （**18 文献 / 53 識別子**。内訳 PMID 18 / PMCID 15 / DOI 20。プレプリント版 DOI 2 件を含む）。
>    このファイルが唯一の正典であり、SHA-256 を凍結する。**登録後に識別子を追加・削除しない。**
> 2. **【選択 A を採る場合に限る】取得した文献の全マニフェストを寄託する**：`out/retrieved_manifest.jsonl`
>    （1 文献 1 レコード。識別子が取れなかった文献も `identifier: null` として `source_url` 付きで記録する）。
>    報告値は **「取得マニフェスト N 件と deny-list 53 識別子の積集合の件数と、一致した識別子の全リスト」**。
>    **0 件でも記載する。**
>    **⚠️ 選択 B（遮断機構・取得マニフェストが未実装）で登録する場合は、本項目を登録本文から
>    削除する**（§2-3 の伝播リスト参照。**実装しない寄託物を約束しない**）。
> 3. **gold 評価の実行回数の上限を事前に定め、実行ログを全件公開する**（1 + 3 + 5 = 9 回）。

> [!note] **「deny-list 18 文献」と「gold の出典 14 件」の関係**（不整合ではない）
> gold 構築記録の支持文献を重複排除すると **17 報**であり、これに **FKBP5 の姉妹文献 1 報**を
> 加えて **18 文献**が deny-list の対象である。一方 `gold_set.csv` の `source_id` 列の
> ユニーク値は **14 件**であり、これは **18 文献の部分集合**（各標的に 1 件だけ代表として
> 割り当てた主出典）である。**置換検定の主ブロック（§7-4）は後者の 14 グループを用いる。**
>
> **検証は「機械的に検出可能な範囲」に限定される。** 逸脱が判明した場合は
> **全件を逸脱として報告し、ランキングを作り直さない。**

**隔離の原理的限界（登録本文に明記する）**：
**LLM の事前学習コーパスからの隔離は原理的に不可能**であり、本研究の held-out は
**「パイプライン構築コーパスからの隔離」に限定される。**

### 4-4. 先行研究との関係（**新規性を過大に主張しない**）

> [!warning] 以下は 2026-08-31 の novelty 監査報告からの転記である。
> **DOI は PI が登録前に原典照合すること（2026-08-31 時点で PI 未照合）。未照合のまま登録しない。**
>
> **⚠️ 照合できなかった文献の扱い（fallback を改訂）**：**行ごと削除してはならない。**
> 以前の版は「照合できない DOI は本節から削除し、著者名・誌名の記載も削る」としていたが、
> それを適用すると**登録文面から先行研究の同定情報が消え、「既出であることを先に認める」という
> 本節の機能そのものが失われる**（Description は具体的な研究名を挙げていないため、
> どこにも先行研究への言及が残らなくなる）。したがって：
> - 照合できた文献：DOI・著者・誌名・年をそのまま残す。
> - 照合できなかった文献：**DOI を削除するのではなく「著者・年・媒体は未照合」と注記**し、
>   **同定可能な最小限の情報（研究名・プラットフォーム名・大意）は残す。**
> - **とくに TargetBench 1.0 は Description（英文・和文）でも名指しする**
>   （本研究と母集団規模・比較枠組みがほぼ同一であるため、名指しを省くと
>   「先行研究を知らなかった／伏せた」と受け取られる）。
> - 🔴 **ベンチマーク名 "TargetBench 1.0" を原典で確認できなかった場合の Description の扱い
>   （本節の fallback と同型に事前に定める）**：**Description（英文・和文）から当該名称のみを削り、
>   DOI で同定する形に落とす。** 英文は "a recent benchmark study
>   (`10.1038/s41598-026-47765-3`; preprint `10.1101/2025.08.06.668866`) has already compared
>   a panel of LLMs — including Claude-Opus-4 — against Open Targets by top-K recovery of known
>   clinical targets over an HGNC protein-coding gene universe of comparable size to the one
>   used here."、和文は「**ある先行ベンチマーク研究（`10.1038/s41598-026-47765-3`／preprint
>   `10.1101/2025.08.06.668866`）が、Claude-Opus-4 を含む複数の LLM と Open Targets を、
>   本研究とほぼ同規模の HGNC protein-coding 遺伝子の母集団上で「上位 K 件の既知臨床標的の
>   回収率」により比較済みである**」とする。
>   **名称を確認できないことを理由に、先行研究への言及そのものを削ることはしない**
>   （行ごと削除しないという本節の原則を Description にも同型に適用する）。

| 既出の要素 | 先行研究（監査報告） | 本研究の扱い |
|---|---|---|
| マルチエージェント LLM による標的探索・創薬仮説生成 | Co-Scientist（*Nature* 2026, `10.1038/s41586-026-10644-y`）／Robin（*Nature* 2026, `10.1038/s41586-026-10652-y`）／Biomni（`10.1101/2025.05.30.656746`） | **新規と主張しない** |
| 引用検証を行う文献エージェント | PaperQA2（`10.48550/arXiv.2409.13740`） | **新規と主張しない** |
| LLM ランキング × Open Targets を「上位 K 件での既知標的の回収」で比較するベンチマーク | TargetBench 1.0（*Sci Rep* 2026, `10.1038/s41598-026-47765-3`／preprint `10.1101/2025.08.06.668866`） | **新規と主張しない**。母集団規模（HGNC protein-coding ≒ 19,291）も本研究とほぼ同一 |
| held-out 既知正例による順位法の較正 | ENDEAVOUR（*Nat Biotechnol* 2006, `10.1038/nbt1203`）以来の leave-one-out | **新規と主張しない** |
| 多層証拠の triangulation | Lawlor, Tilling & Davey Smith（*IJE* 2016, `10.1093/ije/dyw314`） | **新規と主張しない** |
| 疼痛モデル×ストレスモデル間の経路レベルの方向一致 | Descalzi et al.（*Sci Signal* 2017, `10.1126/scisignal.aaj1549`） | 概念・結論は既出。**残る差分は適用単位のみ**——疼痛側を**マウス後根神経節の神経損傷モデル**（GSE154659。SpNT / ScNT / Crush vs Naive）、精神側を**ヒト MDD 患者の大脳皮質 snRNA-seq**（GSE144136）とし、**種をまたいで（HCOP 1 対 1 オルソログ）末梢と中枢を同一パイプラインで結ぶ**組合せ。**⚠️ ヒトの疼痛側単一細胞データは用いない**。したがって差分は「両側をヒト化したこと」でも「ヒト末梢とヒト中枢を結ぶこと」でもなく、**「動物の疼痛モデルの末梢組織と、患者の中枢組織を結ぶこと」**である（Descalzi らは疼痛モデルとストレスモデルの双方がマウスの脳）。★2026-10-16：発現層の入力確定（2026-10-02）に合わせて事実を訂正した。**旧文言の「ヒト末梢（DRG）とヒト中枢（皮質）を同一パイプラインで結ぶこと」は、実際の入力と合わない** |

**したがって本研究が主張する増分は次の 2 点に限られる**（登録本文にこの文をそのまま置く）：

> [!danger] 🔴 **増分 1 の文言は §2-3 の選択 A / B で変わる（本項は類型 I。§F-2-1）**
> **選択 B（遮断機構・取得マニフェストが未実装）の下で「deny-list による隔離」と書くと、
> 同じ登録文面の §4-3 に置く 1 文「遮断機構と取得マニフェストは実装しておらず、隔離は
> §4-7 の事後の文字列監査のみである」と正面から矛盾する。**
> **本節は新規性を過大に主張しないために置かれた節であり、その結論文が過大主張になってはならない。**
> 下の A 用・B 用の逐語文を併記しておき、**清書時に §2-3 で選んだ側だけを残す**（§2-3 の伝播リスト）。

1. **統制条件**
   - **【選択 A：遮断機構・取得マニフェストを実装して登録する場合の逐語文】**
     ランキングを 1 本も生成する前に公開登録された解析計画、**検索段・全文取得段での
     deny-list 遮断と取得マニフェストによる根拠文献の隔離**、厳密（exact）検定、停止規則、
     全ランキングの無条件寄託。
   - **【選択 B：未実装のまま登録する場合の逐語文】**
     ランキングを 1 本も生成する前に公開登録された解析計画、**根拠文献の deny-list の識別子を
     全件公開すること、および §4-7 の事後の文字列監査**、厳密（exact）検定、停止規則、
     全ランキングの無条件寄託。**B では「隔離」という語を用いない。**
2. **適用領域** — 疼痛×精神の併存ペアを、末梢組織（疼痛側：**マウス**後根神経節の神経損傷モデル）と
   中枢組織（精神側：**ヒト** MDD 患者の大脳皮質）にまたがって、**種をまたいで（HCOP 1 対 1 オルソログ）**評価すること
   （**ヒトの疼痛側単一細胞データと脊髄後角データは用いない**。§5-2 の限界 callout）。

> [!note] 🔴 **本節の増分 1・2 と、Description（§2-1・§2-2）の増分 (i)・(ii) の関係**
> **Description ではこれを要約して (i)・(ii) として記載する。** すなわち Description の増分 (i) は
> 本節の増分 1 の**要約**であり、**逐語一致しない**——本節の逐語文が含む「**全ランキングの
> 無条件寄託**」（§10-7）と、選択 B における「**§4-7 の事後の文字列監査**」は、
> Description では字数の制約から明示されていない。**これは意図した省略であり、
> 増分の範囲を Description で広げたものではない**（§2-3 の伝播表のとおり、Description の
> 増分 (i) は選択 A / B のいずれでも履行可能な文言になっている）。
> **登録文面に置く「増分はこの 2 点に限られる」という結論文は本節の逐語文である。**

**"novel" / "first" / "the first citation-verified …" といった表現は用いない。**

### 4-5. 背景の最新文献（登録時点の参照。**★2026-10-22 PI 確定：登録文に含める**。4 件とも原典照合済み）

> [!warning] 以下は 2026-08-31 の文献調査報告からの転記であり、**PDF は中央ライブラリに未所蔵**である。
> DOI は調査時に CrossRef 照合されたと報告されているが、**PI 自身は原典を確認していない。**
> 登録本文に載せるかどうかは PI が判断し、**載せる場合は登録前に原典照合する。**
> **★2026-10-22 照合済み（Claude Code）**：4 件とも CrossRef で著者・誌名・年・巻・頁を照合し一致。**Maitra の論文番号は 2929 ではなく 2912**（訂正済み）。GSE246443 は GEO の題名が Chawla 2025 の論題と一致（snATAC-seq・dlPFC BA9）、GSE213982 は GEO で PMID 37217515（Maitra 2023）に紐づき試料 38、本文（PMC10203145）に「20 female subjects with MDD and 18 neurotypical female controls」。**登録本文に含めるかどうかは未決（PI）。**

- Vitali E et al. *Int J Mol Sci* 2025;26(19):9382, `10.3390/ijms26199382` — MDD と併存疾患に共有される
  低グレード炎症のナラティブレビュー
- Sedda S et al. *Biomedicines* 2025;13(2):503, `10.3390/biomedicines13020503` — 線維筋痛症×うつ病×
  自己免疫疾患の共有炎症経路（PRISMA 準拠 SR）
- Chawla A, Turecki G et al. *Nat Genet* 2025;57(8):1890-1904, `10.1038/s41588-025-02249-4` —
  MDD の snATAC-seq（GEO **GSE246443**、dlPFC BA9）。**エピゲノム層の候補リソース**
- Maitra M et al. *Nat Commun* 2023;14:2912, `10.1038/s41467-023-38530-5` — **GSE213982**、
  **女性 38 名**（MDD 20・対照 18）dlPFC。現行の GSE144136（Nagy 2020, **男性のみ**）の
  性別偏りを補いうる候補

> [!danger] **本節に挙げたデータセットは、主解析の証拠層には含まれない。**
> §5-2 のとおり精神側の単一核データは **GSE144136** と定めており、**§6-3 は登録後の層の
> 追加・削除・分割・統合を禁じている。** GSE246443（snATAC-seq）・GSE213982 は
> **「主解析の層には含めない」**。**含める場合は、登録時に §6-3-1 の層一覧へ確定記載する
> 以外に方法はない**（登録後に足すことはできない）。これらを用いた追加解析は**すべて探索的**であり、
> 確認的仮説の判定には一切用いない。

### 4-6. 実施期間・環境

- **実施期間：2026-09-01 〜 2026-12-01（固定 3 か月・延長不可）**
- 主解析ランキングの**凍結日：2026-11-14（金）**
- 計算環境：ローカル GPU ワークステーション（RTX 5090 / Ubuntu 24.04）＋ Modal（バースト）

### 4-7. 汚染監査（contamination audit）の事前登録

> [!important] **監査の定義と除外設定を登録する。** 報告値は除外設定によって変わるため、
> 定義を登録しなければ**報告値を事後に有利な側へ動かせる余地が残る**。

| 項目 | 事前固定する内容 |
|---|---|
| スクリプト | `eval/audit_gold_contamination.py`（標準ライブラリのみ。SHA-256 は §10-1） |
| **検索語** | gold 公式シンボル **20** ＋ 別名 ＋ deny-list 識別子 **53**。**別名は監査スクリプトに固定した 2 つの一覧の和**——内蔵の一覧（19 件。gold の記号に対応するものだけを使う）と `EXTRA_ALIASES`（文献で広く使われる旧名・慣用名。gold 20 標的に対して手で確認したもの）。★2026-10-22 訂正：以前の文面は「`validate_ranking.py` の `KNOWN_ALIASES` を AST 抽出したもの」としていたが、`KNOWN_ALIASES` は 2026-10-02 の改修（名寄せを HGNC の一般別名表へ置換）で廃止されており、監査は以後この 2 つの一覧を使っている（出力の provenance に取得元と理由を記録する）。HGNC の一般別名表は、gold 20 標的に対して 50 件あるが「AII」「HSF」「DIF」など他の意味と衝突する短い語が多いため、監査の検索語には加えない。**語数は登録直前の実行（⓪）の実測値を本欄に転記する**（作り物の gold での予行では 識別子 53 を確認） |
| 語境界 | Python の `\b` は日本語文中で誤動作するため使用せず、ASCII 英数字＋`_` に限定した先読み／後読みで実装（「TNFの発現」は検出、`TNFRSF1A` / `GRIN2A` / `IL6ST` は非検出） |
| 出力 | `<out>.json`（provenance＋全ヒット）と `<out>.txt`（人間可読・前後 ±120 文字の文脈付き）。provenance に gold・deny-list・監査スクリプト自身の SHA-256、実行日時、検索語全リスト、**除外設定**を記録する |
| 終了コード | 0 = ヒット 0 件／1 = ヒットあり／2 = 入力不備 |
| **実行タイミング（計 3 回・事前固定）** | ⓪ **登録直前に 1 回**（阻止要件 #17。結果を §4-7 に転記する）、① 主解析ランキング CSV の**凍結時**（2026-11-14）、② `recall_at_k.py` 実行の**直前**。**解析フェーズでの実行は ①② の 2 回であり、⓪ はそれとは別の登録手続き上の実行である。** 監査対象は パイプライン側リポジトリおよび作業ディレクトリ全体（`eval/` は既定で除外＝評価系が gold を参照するのは当然のため） |
| **報告値の定義** | **「除外後ヒット件数」**（下記の除外 glob を適用した後の件数）。除外前の総件数は参考値としてレポート JSON に残るが、**Methods・Abstract で言及する数値は除外後の値に統一する** |
| **0 件でも報告する** | 両回の JSON・TXT を**全件 OSF に添付**し、Methods に「監査を実施した事実・除外後ヒット件数・ヒットの分類結果」を記載する。**ヒット 0 件でも報告する** |
| **既知の限界** | 現行の `PMID_RE = (?<!\d)\d{7,8}(?!\d)` は **7 桁未満の古い PMID を検出しない**。**現行 deny-list の PMID 18 件はすべて 8 桁であるため実害はない**（2026-08-11 実測）が、**将来 deny-list に古い文献を追加した場合は静かに取りこぼす**。この限界を仕様として登録する |

**除外する対象と理由（構造上必ずヒットするもの）**：事前登録文書そのもの（gold 20 シンボルと
deny-list 53 識別子を正当に列挙する）／universe 全件のランキング CSV・baseline CSV
（§6-3 が全件出力を義務づけるため gold 20 標的を**構造上必ず**含む）／deny-list ファイルと
gold ファイル自体／**【§2-3 の選択 A の場合に限る】**取得マニフェストと遮断ログ
（専用の突合スクリプトで正規化つき照合を行う対象）／`.git/**`／
**文献由来のファイル**（★2026-10-21 PI 確定）＝L1 のコーパス `corpus_records.jsonl`・全文 `fulltext/**` と
その索引・読む順番の表・選別表・主張表、3 層の出力 `out/layer_L*`、weight 感度分析のランキング `out/sensitivity/**`、
評価レポート `out/recall_report.json`、試走の出力（喘息×アトピーの文献）。
**理由**：疼痛と精神の文献には正解の遺伝子名が当然、数千回現れ、層の出力とランキングは母集団の全遺伝子を含む。
名前の文字列一致では「文献に遺伝子名が出た」ことと「正解の**リスト**が手順に漏れた」ことを区別できず、
監査は必ず「ヒットあり」になって意味を失う。**本監査が見張るのは後者である。**
**代わりに、文献由来のファイルは次の機械的検査で確かめる**（結果はすべて OSF に添付する）：
① `pipeline/retrieval_gate.py verify-corpus`——コーパスの全件が検問所の証印を持ち、**全レコードの識別子を
遮断リストと照合し直して 0 件**であること（1 件でもあれば終了コード 4。解析を進めない）
② `eval/verify_manifest_vs_denylist.py`——全文取得の記録と遮断リストの突合（§4-2-3）
③ `pipeline/layer_L1_literature.py score`——コーパス・読む順番・全文の索引・本文が、エージェントの書き込めない
場所に封印した写しと 1 バイトも違わないこと。
**名前の監査の対象**は、文献から来ない場所——コード・設定・Claude Science への指示文・エージェント用フォルダ・
エージェントの報告文——に絞る。エージェントには**遺伝子名を選別表と主張表の中にだけ書き、報告文には書かない**よう
指示する（運用手順書 §6）。したがって**報告文に正解の遺伝子名が現れたら、それ自体を (c) の候補として扱う。**
**⚠️ 選択 B（遮断機構・取得マニフェストが未実装）ではこの 2 ファイルは存在しないため、
除外対象リストから当該行を削除する**（§2-3 の伝播リスト参照。存在しないファイルの除外理由を
残すと、報告値＝除外後ヒット件数の定義が空振りする）。
**除外内容はスクリプトがレポート JSON に記録するため、第三者が除外の妥当性を検証できる。**

**分類手順（除外後ヒットの全件について、この順に判定する）**：
(b) 偶発的な文字列一致（遺伝子・文献識別子として用いられていない）→ (a) 正当な言及
（**パイプラインの入力にならないファイル**で評価設計を論じている）→ **(c) 真の混入**
（gold 標的名・別名・deny-list 識別子が、**パイプラインの入力・中間生成物・プロンプト**に現れている。
**文献由来のファイルは上の除外の対象であり、そこに遮断リストの識別子が現れるかは機械的検査①②で判定する**。
★2026-10-21 改訂：旧文面は「コーパス」も (c) に含めていたが、コーパスの正解遺伝子名は文献の正当な内容であるため）。**判定は 1 件ごとに「ヒット語／ファイルパス／分類／判定根拠 1 文」を
表にして OSF に添付する。判定者は PI 単独である。**

> [!warning] **「ヒット＝汚染」ではない。** `TNF` `IL6` `IDO` `MOR` `KOR` `SERT` 等は一般語・
> 他語の部分文字列と衝突しやすく、スクリプトはこれらを `risk=high` として印付けする。
> **本監査は文字列一致に基づく事後検知であり、汚染が無いことを証明するものではない**
> （記載外の呼称・削除済み中間ファイル・LLM 事前学習コーパスは走査できない。§4-3）。
> **(c) が 1 件でもあれば逸脱として記録し、影響範囲を Discussion に記述する。
> 監査結果を見てランキングを作り直すことはしない。**

> [!important] **(c) が 0 件だった場合に Methods へ書く文言（事前固定・逐語。内部 §4-7-1 から移植）**
> 結果の向きで表現を変えないため、**以下の文をそのまま記載する**：
>
> > 「汚染監査（`audit_gold_contamination.py`、§4-7 の固定コマンド）を凍結時と評価直前の
> > 2 回実施した。除外後ヒットは各 n 件であり、全件を人手で分類した結果、分類 (c)（真の混入）は
> > 0 件であった。**なお、登録直前にも同一のコマンドで 1 回実施しており、その結果は事前登録文書
> > §4-7 に記載した**（解析フェーズでの実行は上記 2 回であり、登録直前の 1 回はそれとは別の
> > 登録手続き上の実行である）。ただし本監査は文字列一致に基づく事後検知であり、**汚染が無いことを
> > 証明するものではない**（記載外の呼称・削除済み中間ファイル・LLM 事前学習コーパスは
> > 走査できない。§4-3）。」
>
> **(c) が 1 件以上だった場合**は、上記の「0 件であった」を**実件数に置き換えた**うえで、
> §10-3 の逸脱記録と Discussion での影響評価を必ず併記する。

> [!danger] **未確定 #17（【v2 登録の阻止要件】）**
> **逐語の実行コマンド**（`<PIPELINE_ROOT>` の絶対パス・除外 glob の全リスト・
> `--max-bytes` / `--max-hits`）は**登録前に確定して本節に転記する**。
> あわせて**登録直前に監査を再実行**し、**①除外後ヒット件数 ②分類 (a)/(b)/(c) の内訳
> ③出力 JSON の SHA-256 ④実行日時**を本節に記載する。
> 過去の試行値（38 件・116 件）は**いずれも除外を適用していない旧条件での値であり、
> v2 の報告値とは比較できない。確定値として扱わない。**

> [!todo] **#17 の逐語コマンドの下書き（2026-10-21・Claude Code。PI 確認待ち・登録直前の実行で確定）**
> 上の「文献由来のファイルは別の検査で」（2026-10-21 PI 確定）を反映した版。監査スクリプトは 1 回に 1 つのフォルダしか見ないので、
> **3 つのフォルダを 3 回に分けて**監査し、報告値＝**3 回の除外後ヒット件数の合計**（内訳も報告）とする。
> 実行場所は WS、作業フォルダは repo（`R=/mnt/ssd_models/claude-science/repo/pain-psychiatry-target-nomination`）。`<段階>` は `0prereg`／`1freeze`／`2preeval`。
> 実行の前に、Claude Science に貼った指示文（運用手順書 §2-1・§6 の貼り付け文）を `/home/fujimoto/claude-science-agent-out/_instructions/` に写す（指示文を監査対象に含めるため）。
>
> ```
> COMMON="--max-bytes 20971520 --max-hits 5000"
> # ① repo（コード・設定・層とランキングの出力。eval/ は既定で除外）
> python eval/audit_gold_contamination.py "$R" --out out/contamination_audit_<段階>_repo.json $COMMON \
>   --exclude 'preregistration/**' --exclude '.git/**' --exclude 'out/contamination_audit*' \
>   --exclude 'out/pipeline_ranking.csv' --exclude 'out/sensitivity/**' --exclude 'out/layer_L*' \
>   --exclude 'out/cooccurrence_baseline.csv' --exclude 'out/recall_report.json'
> # ② エージェント用フォルダ（検問所・取得規約・照合の道具。遮断リストの写しは eval/ の下なので既定で除外）
> python eval/audit_gold_contamination.py /home/fujimoto/claude-science-agent-view \
>   --out out/contamination_audit_<段階>_view.json $COMMON --exclude 'eval/denylist_gold_sources.txt'
> # ③ エージェントの出力フォルダ（文献由来のファイルを除き、報告文・指示文の写し・その他を見る）
> python eval/audit_gold_contamination.py /home/fujimoto/claude-science-agent-out \
>   --out out/contamination_audit_<段階>_agentout.json $COMMON \
>   --exclude 'main/corpus_records.jsonl' --exclude 'main/fulltext/**' --exclude 'main/fulltext_index.jsonl' \
>   --exclude 'main/L1_reading_order.csv' --exclude 'main/L1_corpus_snapshot.json' \
>   --exclude 'main/L1_screening.csv' --exclude 'main/L1_claims.csv' \
>   --exclude 'main/denylist_blocks.jsonl' --exclude 'main/retrieved_manifest.jsonl' --exclude 'pilot_decoy/**'
> # ④（⓪のときだけ）清書した登録文の封印の確認：清書版を 1 つのフォルダに置いて監査する。期待値はヒット 0（正解標的の名前・別名・
#    遮断リストの識別子が 1 つも残っていない）。⓪ と同じ 1 回の中で行い、gold_set.csv を読む回数を増やさない（§7-6 の例外の範囲）
python eval/audit_gold_contamination.py <清書版を置いたフォルダ> --out out/contamination_audit_0prereg_registrationtext.json $COMMON
# 文献由来のファイルの機械的検査（§4-7 の①②。③は layer_L1_literature.py score の中で行われる）
> python pipeline/retrieval_gate.py --out-dir /home/fujimoto/claude-science-agent-out/main verify-corpus
> python eval/verify_manifest_vs_denylist.py --manifest /home/fujimoto/claude-science-agent-out/main/retrieved_manifest.jsonl \
>   --denylist eval/denylist_gold_sources.txt --out out/manifest_verification_<段階>.json
> ```
>
> 注：`out/contamination_audit*` の除外は、前の段階の監査結果（ヒットの前後の文脈を含む）が次の段階で再びヒットしないようにするため。
>
> ✅ **2026-10-22 PI 確定（§0 #24）：(a) §7-6 に例外を明記する。** 監査スクリプトは検索語を作るために `gold_set.csv` を読み込むため、
> ⓪（登録直前）は開発期間中の読み込みになる。§7-6 に「汚染監査⓪の 1 回だけは読み込むが、recall@k・順位・スコアは計算しない。
> 評価の実行回数には含めない」と明記した（§7-6 の 🔴 例外の項）。①（凍結時）②（評価直前）は開発期間の後に行う。
> 経緯：2026-10-21 に Claude Code が、§7-6 の「開発期間中の読み込み回数 0 は機構で保証されている」という文面と食い違うことに気づき、
> (a) 例外の明記／(b) ⓪の取りやめ、の 2 案を示した。(b) では登録時点の監査結果が §4-7 に載らなくなるため、PI は (a) を選んだ。

### 4-8. 文献コーパスからの抽出基準（extraction criteria）— **未確定 #6 の受け皿**

> [!danger] **本節は 2026-08-31 時点で未確定である（未確定 #6）。**
> **文献コーパスからの抽出は、ランキング＝介入を生む最上流の工程**である。何を証拠として採択し
> 何を捨てるかが事前に規定されていなければ、9〜11 月に自由に決められる。
> **#6 は §0 の阻止要件ではないが、(A)/(B) のいずれかを必ず選ぶ**（どちらも選ばずに登録すると、
> #6 は登録記録から完全に消える——§0 は登録文面に含めないため）。
>
> **⚠️ 採択申請書（`申請ドラフト_v4.md`）の WS-D は「actor–critic loop が数百報の curated corpus を
> 事前登録した抽出基準の下でマイニングする」と記載している。** 本節を (B) で通す場合、
> **申請書の当該記述と登録文面の状態は一致しない。** PI はこの差を認識したうえで登録すること。
> なお **Description（英文・和文）の現行文言は「事前登録した抽出基準」に相当する含意を持たない**
> （該当語を含まない。2026-08-31 実測）。(B) を採る場合も Description の修正は不要である。

**【選択 A：抽出基準を確定して事前登録する場合】** 以下の 5 項目を**逐語で**本節に記載し、
**同じ内容を §6-3-1 の文献層の (c)「per-gene スコアの算式」欄にも書く**（両者を乖離させない）：

1. **対象種**（ヒトのみ／ヒト＋げっ歯類。げっ歯類を含める場合の重み付けの有無）
2. **方向性の要件**（発現・活性の増減の向きを要求するか、関連の存在のみで採択するか）
3. **採択するエビデンス型**（例：介入実験／観察的関連／in silico 予測 の別と、それぞれの扱い）
4. **除外する主張の型**（例：総説での二次的言及のみ／撤回論文／本文にアクセスできない文献）
5. **critic による負例収集の規則**（何をもって「支持しない証拠」とし、どう反映するか）

**【選択 B：抽出基準を事前登録しない場合】** 以下を**登録本文（本節・§6-3-1 の文献層の (c) 欄・Methods）
の 3 箇所に逐語で明記する**（結果の向きにかかわらず）：

```
文献コーパスからの抽出基準は事前登録していない。したがって文献層の per-gene スコアは
実装時の事後判断に依存しており、確認的仮説の「介入」のうちこの部分は事前固定されていない。
本研究はこの範囲について、事前登録による自由度の制限を主張しない。
```

- **(B) を採った場合でも、§6-3-1 (1) の (c) 欄を空欄にすることは許されない**（#1 は阻止要件である）。
  実装した算式は登録時点で確定させ、**「算式は確定しているが、どの主張を証拠として拾うかの
  基準は事前登録していない」**という状態を正確に書く。
- **登録後に抽出基準を変更した場合は §10-3 の逸脱として記録する**（(A)(B) いずれの場合も）。

> 内部ドラフト §4-2・§4-2-1・§4-2-2・§4-2-3・§4-3・§4-7・§4-7-1・§7・§7-1・§10-1-2・§10-2・§11-6 を参照。
> **⚠️ 内部ドラフト v1.7 にも `抽出基準` / `extraction` の語は存在しない**（2026-08-31 全文 grep で 0 件）。
> **本節は本文面が新設した受け皿であり、内部ドラフトからの転記ではない。** PI が採否を判断する。

---

## 5. Sampling Plan / データ源

### 5-1. **既存データの申告（★重要）**

> [!danger] **本研究は既存の公開データのみを用いる二次データ研究である。**
> **登録時点でデータは既に存在する。** したがって「データを見ていない」という前提は成り立たず、
> **どこまで見たかを申告することで**事前登録の信頼性を担保する。詳細は §9（Existing data）に記載する。

**新規のヒト被験者・患者からのデータ取得は一切行わない。個人識別情報を扱わない。**

### 5-2. データ源の一覧

| 区分 | データ源 | **種** | 版・凍結状態 |
|---|---|---|---|
| 文献コーパス（L1） | **Europe PMC**（検索 API・全文 XML。オープンアクセス・PubMed 収載・英語・総説除外。§6-3-1「L1 のコーパスの作り方」） | —（ヒト＋げっ歯類の文献） | スナップショット取得日は**登録後のコーパス構築時に確定**し凍結記録に記載する。以後追加取得しない。**deny-list を通過し `pipeline/retrieval_gate.py` 経由で取り込んだ文献のみ**を用いる（#5 = 選択 A・§4-2-4） |
| baseline（本命） | **Open Targets Platform** | ヒト | **dataVersion 26.06 / apiVersion 26.6.3 で 2026-08-11T03:22:43Z に凍結済**。`eval/frozen/opentargets_baseline_26.06.csv`。**主解析では再取得しない** |
| 母集団 | **HGNC complete set** | ヒト | Approved × protein-coding。**`eval/universe_protein_coding.txt`（N = 19,299）として凍結済**（SHA-256 は §10-1） |
| baseline（知名度対照） | **NCBI `gene2pubmed`** ＋ PubMed クエリ | —（Gene ID ベース。集計対象は母集団＝ヒト protein-coding gene） | **未取得**（未確定 #7） |
| 経路・相互作用（L2） | **Reactome 第 97 版** ／ **UniProt 2026_03**（ヒト reviewed の相互作用欄） ／ HGNC complete set（ID 対応づけ用） | ヒト | **2026-10-16 取得**。SHA-256 は §6-3-1「L2 の入力」 |
| 追加確認（層ではない） | ChEMBL ／ ClinVar | — | **further checks**。スコアに入れない |
| 疼痛側 単一核（L3） | **GSE154659**（Renthal 2020, DRG・神経損傷モデル SpNT / ScNT / Crush と Naive） | 🔴 **マウス** | **2026-10-09 取得**。SHA-256 は §6-3-1「L3 の入力」 |
| 精神側 単一核（L3） | **GSE144136**（Nagy 2020, dlPFC・MDD 17 / 対照 17・**全例男性**） | **ヒト** | **2026-10-09 取得**。解析上の反復単位はバッチ 6 対 6（§6-3-1）。追加候補（GSE213982 等）は探索的 |
| オーソログ（L3） | **HCOP** ヒト–マウス 15 列 | — | **2026-10-09 取得**。1 対 1 対応のみ（§6-3-1） |
| GWAS | Johnston 2019 疼痛 GWAS ／ Howard 2019 MDD GWAS **23andMe 除外版（PGC 公開）** | ヒト | 23andMe 込版は DTA 必須のため**用いない** |

> [!note] **夏に候補とした疼痛側データは発現層に用いない**
> GSE59739（Usoskin, マウス DRG）／GSE103892（Sathyamurthy, マウス脊髄）／GSE103840（Häring, マウス脊髄後角）／
> Tavares-Ferreira ヒト DRG 処理済版／CELLxGENE ヒト DRG `.h5ad` は、**いずれも健常個体のアトラスで損傷と対照の比較が無く、
> LFC を算出できない**ため、発現層の入力に用いない（2026-10-02 の層設計）。
> **CELLxGENE ヒト DRG `.h5ad` は登録前に取得・解析済であり、§9-5 申告 1 ⑥ で §9-3 に該当すると判断したため、
> この理由とは別にも主解析入力から除外している**（§9-5 申告 1 ⑥・§10-3）。

> [!danger] **疼痛側と精神側で種が異なる（限界として登録本文に明記する）**
> **発現層の疼痛側はマウス（GSE154659）のみであり、ヒトの疼痛側単一細胞データは用いない。**
> 精神側は**ヒト大脳皮質**（GSE144136）である。
> - したがって **cross-tissue の方向一致の解釈は、齧歯類–ヒト間のオルソログ写像を介した比較に
>   依存する。** オルソログの対応が付かない遺伝子・一対多の対応・種間で保存されない機能に
>   ついては、方向一致の解釈が成り立たない可能性がある。**この限界を Methods と Discussion に
>   明記する**（結果の向きにかかわらず）。
> - **オルソログは HCOP の 1 対 1 対応のみを用いる**。そのため発現層が評価できるのは母集団の 44.6%（8,612 遺伝子）に限られ、
>   遺伝子ファミリーに属する遺伝子は構造的に 0 になる（§6-3-1）。
> - **§6-3-1 (1) の (b) 欄には、層の入力ごとに種を必ず書く**（阻止要件 #1 の記載事項に種を含める）。
> - `_前提.md` のレッドラインは「組織が異なるため cross-tissue は方向一致で評価する」と定めるが、
>   **種が異なることは別個の限界であり、本 callout で独立に申告する。**

### 5-3. 標本サイズ（＝ held-out 正例の件数）と、それが決める検出力

**サンプルサイズは事後に増やせない。** held-out 正例は **20 標的**であり、
これは検定の離散性から**検出可能な効果量に硬い下限**を与える。

| 制約 | 内容 |
|---|---|
| McNemar の離散性 | discordant pair が **5 組未満**（b + c ≤ 4）の場合、**いかなる配置でも片側 p < 0.05 に到達しない** |
| 置換検定の離散性 | 有効ブロック数 `B_eff ≤ 4` では **原理的に p < 0.05 に到達しない**（達成可能な最小 p ≒ 2^−B_eff） |
| 同時棄却の要求 | 成功は **k=50 と k=100 の両方**での棄却を要求するため、**同時検出力は単一 k の検出力より低い** |

**参考：単一 k・独立仮定（保守的）での片側検出力**

| 自手法 recall | OT recall | 片側・G=20 | 片側・13クラスタ |
|---|---|---:|---:|
| 0.60 | 0.30 | 0.46 | 0.27 |
| 0.70 | 0.30 | 0.72 | 0.47 |
| 0.80 | 0.30 | 0.91 | 0.69 |
| 0.60 | 0.20 | 0.73 | 0.48 |
| 0.90 | 0.30 | 0.99 | 0.89 |

（**本表は下の同時検出力表と同じ 5 シナリオを扱う。**「片側・G=20」列は下表の「単一 k」列と一致する。
数値は内部ドラフト §6-2 の表からの転記であり、本文面で新たに計算していない。）

**成功基準（k=50 かつ k=100 の同時棄却）に対する検出力**（内部ドラフト §6-2 から転記）。
両 k の検定結果の相関は未知であるため、**仮定範囲で挟んで提示する**。

| 自手法 recall | OT recall | 単一 k（片側・G=20） | **同時・上限**（完全相関） | **同時・下限**（両 k の棄却事象が**正に関連する**という仮定＝独立時 p²） | **無仮定の下界**（Fréchet, max(0, 2p−1)） |
|---|---|---:|---:|---:|---:|
| 0.60 | 0.30 | 0.46 | 0.46 | **0.21** | 0.00 |
| 0.70 | 0.30 | 0.72 | 0.72 | **0.52** | 0.44 |
| 0.80 | 0.30 | 0.91 | 0.91 | **0.83** | 0.82 |
| 0.60 | 0.20 | 0.73 | 0.73 | **0.53** | 0.46 |
| 0.90 | 0.30 | 0.99 | 0.99 | **0.98** | 0.98 |

> [!danger] **検出力に関する事前宣言（この 4 文をそのまま登録本文に含める）**
> 1. **中程度の効果（自手法 0.60 対 OT 0.30）では、同時検出力は 0.21〜0.46**
>    （**両 k の棄却事象が正に関連するという仮定のもと**。無仮定の Fréchet 下界は 0.00）
>    **にとどまる。すなわち真に差があっても不成功と判定される確率のほうが高い。**
> 2. **したがって不成功（4 本のいずれかを棄却できない）という結果は、効果の不在の証拠として
>    解釈してはならない。**
> 3. **不成功時には本表を引用し、仮定つき下限（p²）ではなく、仮定を明示したうえで区間を提示する**
>    （検出力を実際より高く見せない）。
> 4. **Results では実測の b・c から事後に検出力を計算し直さない**（観測検出力は情報を持たない）。
>
> なお本表は **McNemar 2 本（k=50, 100）を対象**とした区間である。§8-1 の成功判定は 4 本の
> 同時棄却であるが、**対ランダムの 2 本は期待 recall@k ≒ 0.0026〜0.0052 に対する下限確認であり
> 棄却確率は事実上 1 であるため、同時検出力は McNemar 2 本の同時棄却確率で近似できる**
> （§8-2 の「実質的な検定は 2 本」と対応する）。
> また本表は **k=50 と k=100 の recall が同水準**という仮定のもとでの区間である。実際には
> k=100 の recall は k=50 以上であるため、シナリオによっては区間の外に出うる。
> **検出力不足への対処として、gold の拡大・k の追加・片側／両側の変更を登録後に行うことはしない。**

> [!warning] **この設計は「両手法の的中が gold 上で 4 標的以下しか違わない領域」を検出できない。**
> この事実を登録時点で宣言する。非有意だった場合に「効果が無かった」と「検出力が足りなかった」を
> 混同して書かない。

> 内部ドラフト §5-2・§5-2-2・§6-2・§9-1・§11-7 を参照。

---

## 6. Variables

### 6-1. 従属変数（主要評価指標）

**recall@k = （上位 k 件に含まれる held-out 正例の数）/（held-out 正例の総数）**

- **k = 50 および 100 の 2 点を事前固定する。事後に有利な k を選ばない。**
- **なぜ precision ではなく recall か**：上位 k 件のうち正例以外は「偽陽性」ではなく
  **新規標的候補（本研究の主成果）**でありうる。全候補の真の正解は未知であるため
  precision は誠実に計算できない。

### 6-2. held-out 正例セット（gold set）

- **実体**：`eval/gold_set.csv` — **20 標的 / 13 クラスタ / 出典 14 件**
- **内容（全 20 件。登録後の追加・削除を行わない）**：
  **TNF, IL6, IL1B, NLRP3, BDNF, NTRK2, P2RX7, FKBP5, SLC6A4, OPRM1, OPRK1, DRD2,
  GRIN2B, CCR2, KMO, IDO1, TDO2, PDE7A, ACP5, STAT3**
- 列：`symbol, cluster, pain_evidence, psych_evidence, primary_pmid, source_id, note,
  recoverable_outside_denylist, recoverable_ref`
- **20 標的は互いに独立ではない**：13 クラスタ・14 出典に由来する
  （例：PMID 24335193 から TNF・IL6・IL1B の 3 標的、PMID 36295852 から KMO・IDO1・TDO2 の 3 標的）。
  この相関は検定の仮定に影響するため、Analysis Plan で明示的に扱う。
- **証拠アクセスの非対称**：`recoverable_outside_denylist` は **yes 17 / uncertain 1 / no 2**
  （`no` = **PDE7A, ACP5**。uncertain = TDO2。★2026-10-22 に手順を固定して再判定した結果。2026-08-11 は yes 16 / uncertain 2 / no 2 で、
  **SLC6A4 が uncertain → yes** に変わった。記録は補遺 `補遺_recoverable判定記録.md`）。`no` は「探索範囲内で見つからなかった」であって**不在の証明ではない**。
- **構築記録**は [[Project/研究費/Claude Science/held-out正例セット_pain-psychiatry.md]] を
  **補遺として同時公開**する。

> [!success] ✅ **`recoverable_outside_denylist` の判定を、記録つきで再実行した（2026-10-22・#18）**
> 2026-08-11 の判定は検索式・検索日・スクリーニング基準が記録されておらず再現できなかったため、内部 §4-6-2 の規定どおり
> **手順を先に固定してから**再検索した：Europe PMC（PubMed 収載・プレプリント除外）で `(<遺伝子の語>) AND (<疼痛の語群>) AND (<精神の語群>)`
> （疼痛・精神の語群は L1 の登録した検索式と同じ）、遮断リストの 18 報を除き、関連度の順に最大 50 件の題名・抄録を読んで判定した。
> 標的ごとの検索式・検索日・件数・読んだ件数・判定・根拠の文は補遺 `補遺_recoverable判定記録.md` と
> `preregistration/recoverable_search_log.jsonl`（SHA-256 は §10-1）。**結果 yes 17 / uncertain 1 / no 2**。
> **判定が変わったのは SLC6A4（uncertain → yes）だけ**で、その差分は §10-3 に記録した。判定の途中で手順の文面だけでは決まらなかった
> 3 点（慢性疼痛の病態でない痛覚の測定は数えない／関与を否定した研究は根拠にしない／経路の酵素として名前が挙がるだけなら uncertain）は
> 補遺に開示した。**補遺は正解標的の名前を含むため、公開時期 A により登録時は SHA-256 だけを載せ、凍結後に公開する**（§0 #21）。

> [!note] **FKBP5 行の `source_id` の扱い（未確定 #20）**
> ディスク上の `gold_set.csv` は FKBP5 の `primary_pmid` が空、`source_id` に bioRxiv DOI
> `10.1101/2024.11.01.621278` が入っている（2026-08-31 実測）。一方 内部ドラフト §4-4 は
> 「`source_id` に入れるのは**出版版 PMID `41166420`**」と規定している。**両者は食い違っている。**
> ブロック定義（14 グループ）の同一性には影響しないが、**PI がどちらを正とするか登録前に判断する。**
> CSV を変更する場合は SHA-256 を再計算して §10-1 と内部 §8 の両方を更新する。

### 6-3. 自手法のランキング（＝介入の出力）

| 項目 | 事前固定する内容 |
|---|---|
| 出力形式 | `symbol`（**HGNC 公式シンボル・重複禁止。照合は大文字に正規化して行う**）, `score`（float・高いほど上位）, 任意列 `ensembl_id` / `evidence_layers` / `provenance_id` |
| **出力パス（逐語固定）** | **`out/pipeline_ranking.csv`。この名前以外で書き出さない**（別名で書くと universe 全件 CSV が汚染監査の走査対象に残り、報告値が一意に定まらなくなる） |
| 出力範囲 | **母集団（universe）の全遺伝子にスコアを与える**。証拠が無い遺伝子は `score = 0`。行を落とさない |
| 契約チェック | `eval/validate_ranking.py` を通過しないランキングは評価に投入しない。重複 ID・NaN score・全件同値はエラー停止。**（2026-08-11 に判明した既知欠陥 2 件は 2026-10-02 に改修済み。下記 callout）** |
| **必ず報告する量** | **`n_nonzero_ours`**（score > 0 の遺伝子数）／上位 100 位のうち score = 0 の枠数／**0 点同点塊由来のヒット件数（手法ごとに分離）** |
| 証拠層の構成 | **3 層で確定（#1・2026-10-02）**：L1 文献共有証拠層／L2 経路・相互作用層／L3 発現層。各層の 5 項目は §6-3-1。**登録後は層の追加・削除・分割・統合を行わない** |
| 統合式 | **重み付き線形和** `score = Σ_l w_l · s_l`、**`w_l = 1/3`（3 層等重み・#2 確定）**。層内は**順位ベースのパーセンタイル正規化**（§6-3-1(2)）。**min-max 正規化は採らない** |
| weight の由来 | **gold set / Open Targets スコア / gold×baseline の突き合わせを weight 決定に一切用いていないことを明示的に申告する。** 等重み以外を採る場合は根拠データを OSF に寄託し SHA-256 を登録する。**寄託できない根拠に基づく weight は採用しない** |

> [!success] **（2026-10-02 解消）旧 `validate_ranking.py` は、上表の仕様どおりの universe 全件ランキングを
> 構造上必ず ERROR にしていた**（内部ドラフト §8-1-1 が 2026-08-11 に実測で確認した既知欠陥。経緯として
> **登録本文で開示する**）
> | # | 欠陥 | 機序 |
> |---|---|---|
> | (a) | **例外表に自己写像エントリがある** | `KNOWN_ALIASES` に `"IL6R": "IL6R"` が含まれ、判定が**キーとの積集合**であるため、**現行の公式 protein-coding シンボル `IL6R` を含むランキングは「旧名/別名が未解決」として ERROR** になる。universe 全件ランキングには `IL6R` が必ず含まれる |
> | (b) | **大小文字検査が公式シンボルの綴りと矛盾する** | `lower = (s != s.str.upper()).sum()` により小文字を含むシンボルを ERROR とするが、HGNC の公式シンボルには **`C1orf112` 型**が多数ある |
>
> **解消手段（2026-10-02 実施済み）**：改修 **R11(i)** 例外表から自己写像キーを除去／**R11(ii)**
> 大小文字検査を廃止し **universe の公式シンボルとの厳密照合（大文字に正規化したうえでの完全一致）**に置換（`--fix-case` は廃止）。
> **加えて、改修 R14（`eval/test_smoke_full_universe.py` による universe 全件スモークテスト）の
> 通過を v2 登録の阻止要件とする**（未確定 #16）。**★2026-10-09 達成：10/10 PASS。**
> **同テストは合成 gold を用い `gold_set.csv` を開かない**（§7-6 の計数対象外）。
> **これらの改修により `validate_ranking.py` の SHA-256 は必ず変わる**ため、§10-1 の該当行は
> 登録直前に再計算して差し替える。

#### 6-3-1. 証拠層の一覧と統合 weight（**確認的仮説の「介入」の定義。【v2 登録の阻止要件】**）

> [!success] **2026-10-21 時点：§6-3-1 の空欄はすべて解消した**（層構成・算式・weight・3 層の非ゼロ見込み・L3 の差分手法・L1 の抽出基準の補足・L1 のコーパスの作り方）
> 層構成（#1）・weight（#2）・抽出基準（#6）は 2026-10-02 に確定し、L3 の試料集合・検出フィルタ・
> 性別・オーソログ定義は 2026-10-09 に**実データを測ったうえで**確定した（決定の経緯は
> 研究計画_決定ログ_証拠層とweight.md）。**🔲 が 1 つでも残っている間は登録しない。**
>
> | 🔲 | 欄 | 埋める手段 |
> |---|---|---|
> | ~~1~~ | ~~L1 (d) 非ゼロ見込み~~ | **✅ 2026-10-21 解消**：試走（10 報で 7 遺伝子）・抽出基準の補足 6〜9・コーパスの作り方（ヒット 1,004 件・適格全件）から、上限およそ 90〜115 と記入 |
> | ~~2~~ | ~~L2 (b) の取得日と SHA-256~~ | **✅ 2026-10-16 解消**：Reactome・UniProt・HGNC（06:24Z）と GWAS 2 本（08:26Z）を取得し、配布元のチェックサム・サイズと照合したうえで SHA-256 を記録（下の「L2 の入力」） |
> | ~~3~~ | ~~L2 (d) 非ゼロ見込みの実測値~~ | **✅ 2026-10-16 解消（PI 確定）**：**登録前には実測しない**。実測は経路層の点数を全遺伝子で計算することになり §9-3 の「部分的なランキングの生成」に当たるおそれがあるため、上限 15,786 と元論文の有意遺伝子数を根拠に見込みを書く |
> | ~~4~~ | ~~L2 に UniProt をどう入れるか~~ | **✅ 2026-10-16 解消**：UniProt の直接の相互作用を算式に入れる。直接の相手のみ・両側の少ない方・経路成分と半分ずつ（下の「L2 の算式」） |
> | ~~6~~ | ~~L2 のアンカーの選び方~~ | **✅ 2026-10-16 解消（PI 確定）**：MAGMA v1.10 の遺伝子単位検定（元論文 2 本と同じソフト）・既定値（`snp-wise=mean`・窓なし）・1000 Genomes European 参照・疼痛は `P_BOLT_LMM`（下の「L2 の算式」1） |
> | ~~5~~ | ~~L3 の差分手法~~ | **✅ 2026-10-16 解消（PI 確定）**：DESeq2 1.52.0 で差分を計算し、apeglm 1.34.0 で LFC を縮小推定する。その他は DESeq2 の既定値（下の「L3 の試料集合と算式」7） |

**(1) 各層の 5 項目**（L = 3）。🔴 (b) には入力ごとに**種**を書く。🔴 (e) のファイルが、凍結する版（§7-7）を統合スクリプトが作った時点で
存在したか否かだけで §7-7 の層クローズ規則（未完成の層は全遺伝子 0）を機械的に判定する（層ごとの読み込みの記録は版ログに残る。★2026-10-22 PI 確定：凍結の締め切りは 11-14 で固定）。

| 層 | (a) 層名 | (b) 入力データ（DB・版／アクセッション・取得日・**種**） | (c) per-gene スコアの算式 | (d) 非ゼロ見込みと根拠 | (e) 出力パス（逐語） |
|---|---|---|---|---|---|
| **L1** | **文献共有証拠層** | **Europe PMC の全文 XML**。下の「**L1 のコーパスの作り方**」の検索式・選別で得た適格論文の全件。**deny-list を通過し、`pipeline/retrieval_gate.py` 経由で取り込んだ文献のみ**（§4-2-4）。**スナップショット取得日は登録後のコーパス構築時に確定し、凍結記録に記載する**。種：**ヒト＋げっ歯類**（文献。種による重み付けなし） | `s_L1(g) = max(0, P(g) − N(g))`。**P(g)** ＝ g が「疼痛側と精神側の両方に関与する」ことを示す**検証済み一次主張**の件数。**N(g)** ＝ g の両側性を**明示的に否定する**検証済み一次主張の件数。**生の言及数は使わない**。主張の採否は下の**抽出基準 5 項目**に従う | **上限およそ 90〜115**。根拠：検索式のヒット 1,004 件 × 試走の適格率 12.5〜16%（80 件中 10〜13 件。題材が違うので目安）＝適格 およそ 125〜160 報、× 試走の **1 報あたり 0.70 遺伝子**（10 報で 7 遺伝子・2026-10-21）。同じ遺伝子が複数の論文に出るので、実際はこれより小さい | `out/layer_L1_literature.csv` |
| **L2** | **経路・相互作用層** | **Reactome 第 97 版** `NCBI2Reactome_All_Levels.txt`（2,866 パスウェイ）＋ **UniProt 2026_03** ヒト reviewed エントリの「Interacts with」欄（タンパク質間の直接相互作用）＋ **HGNC** complete set（Entrez・UniProt ID から公式記号への対応づけ）。以上 3 件は **2026-10-16T06:24:03Z 取得**（SHA-256 は下の「L2 の入力」）。＋**疼痛 GWAS** Johnston 2019（UK Biobank・387,649 人・BOLT-LMM。Glasgow Enlighten Research Data 822）＋**MDD GWAS** Howard 2019（PGC 33 コホート＋UK Biobank・**23andMe 除外**・500,199 人〔症例 170,756／対照 329,443〕。Edinburgh DataShare `10.7488/ds/2458`）。GWAS 2 本は **2026-10-16T08:26:18Z 取得**。利用条件はいずれも **CC BY 4.0**。種：**ヒト** | 両疾患それぞれで**遺伝子レベル Bonferroni 有意**（p < 0.05 / 19,299 ≈ 2.6×10⁻⁶。遺伝子単位の p 値は MAGMA v1.10）な遺伝子を**アンカー**とする。**経路成分**＝疼痛・MDD 両方のアンカーを含む Reactome パスウェイ（共有パスウェイ）に g が所属する数。**相互作用成分**＝g 自身と、UniProt で g と直接相互作用するタンパク質の中にいる、疼痛アンカー数と MDD アンカー数の**少ない方**。両成分を順位で 0〜1 にして**半分ずつ**足す。逐語は下の「**L2 の算式**」 | **上限 15,786**（Reactome に収載 11,327 ∪ UniProt で相互作用の相手が 1 つ以上 12,713。**母集団の 81.8%**）。実際に点が付くのは両疾患のアンカーに届く遺伝子に限られるためこれより小さい。**根拠**：元論文の MAGMA で有意だった遺伝子は疼痛 113・MDD 269（ただし MDD の 269 は 23andMe を含む 807,553 人の解析であり、本研究の 500,199 人の版ではこれより少なくなる）。**登録前には実測しない**（§9-3。2026-10-16 PI 確定） | `out/layer_L2_pathway.csv` |
| **L3** | **発現層（方向一致）** | **疼痛側** GSE154659（Renthal 2020 *Neuron*, PMID 32810432。**マウス** DRG snRNA-seq）／**精神側** GSE144136（Nagy 2020。**ヒト** dlPFC snRNA-seq）／**オーソログ** HCOP ヒト–マウス 15 列。ファイル名・取得日時・SHA-256 は下の「L3 の入力」に全件記載。種：**マウス＋ヒト**。**CELLxGENE ヒト DRG `.h5ad`（§9-5 申告 1 で登録前に解析済と申告し、同 ⑥ で §9-3 該当と判断したもの）は用いない** | 下の「**L3 の試料集合と算式**」に逐語で記載。要約：両側で擬似バルク差分（DESeq2・apeglm で縮小推定）から LFC を 1 つずつ出し、**符号が一致すれば `min(\|LFC_pain\|, \|LFC_psych\|)`、不一致または片側欠測は 0** | **上限 8,612**（両側で LFC を算出できる遺伝子数。2026-10-09 実測・母集団の 44.6%。疼痛側検出 17,046 → HCOP 1 対 1 でヒト化 9,569 → 精神側でも検出 8,821 → 母集団内 8,612）。**点が付くには両側の LFC の符号が一致する必要があるため、実際の非ゼロはこれより小さい**（両側の向きが無関係だと仮定した場合の目安は約半数） | `out/layer_L3_expression.csv` |

**L1 の (c) の続き：抽出基準 5 項目（逐語。#6・2026-10-02 確定）**

1. **対象種**：ヒト＋げっ歯類。**重み付けは行わない**（どちらの種の所見も 1 件 = 1 件）。種は記録し、種別の内訳を探索的に報告する。
2. **方向性の要件**：疼痛側・精神側の**両方への関与を要求するが、増減の向きの一致は要求しない**。向きが報告されている場合は記録し、探索的に報告する。
3. **採択するエビデンス型**：**介入実験**（ノックアウト・薬理学的遮断・過剰発現等）と**観察的関連**を採択する。**in silico 予測は除外する**。
4. **除外する主張の型**：①総説での二次的言及のみ（一次データを持たない） ②撤回論文 ③本文にアクセスできない文献（抄録のみでは検証できない）。
5. **critic による負例収集**：当該遺伝子の**両側性を明示的に否定する一次所見**（例：ノックアウトで片側のみ表現型変化なし／効果が再現しなかったとの一次報告）を **1 件 = −1** とする。**「言及がない」ことは負例にしない。**

> 上記 5 項目は**生物学・実装上の原理のみで決定**しており、gold 20 標的のどれが各基準を満たすかは参照していない。

**L1 の抽出基準の補足規定（2026-10-21 PI 確定。逐語。試走で 5 項目だけでは一意に決まらなかった 4 点を、登録前に文言で固定）**

6. **主張の定義**（基準 2・3 の補足）：「主張」とは、著者がその遺伝子（または遺伝子産物）**自体を操作または測定の対象とし**、その結果に基づいて当該側の病態への関与を述べた一次所見をいう。**測定項目として読み出しただけで、著者が関与を論じていない遺伝子は、主張に数えない。**
7. **負例の範囲**（基準 5 の補足）：負例は、**その遺伝子の当該側への関与を確かめるよう計画された実験・解析**で、関与が否定された（効果なし・再現されず）一次所見に限る。補完実験の中での「変化なし」（外から与えた状態での欠損など）、発現が変化しなかったこと、別の目的の研究での帰無結果は、負例にしない。
8. **既報の再掲**（基準 4① の補足）：一次データの有無は**所見ごとに**判定する。同じ論文の中でも、その論文で新たに行った解析・実験の所見は数え、既報の引用・要約（要約表を含む）は数えない。
9. **両側の範囲**（基準 2 の補足）：**疼痛側＝慢性疼痛**（**片頭痛などの頭痛性疾患を含む**。ヒトは診断または尺度、げっ歯類は疼痛様行動の検査）。**精神側＝うつ病・不安症**（ヒトは診断または尺度、げっ歯類はうつ様・不安様行動の検査）。ストレス曝露だけ・睡眠障害だけ・「併存症全般」など、どちらの側にも特定できない上位概念は、その側として数えない。

> 補足 6〜9 も 1〜5 と同じく**生物学・手続きの原則のみで決定**し、正解リストの標的が各規定でどう扱われるかは参照していない。
> 決めた経緯：無関係な疾患ペア（喘息×アトピー性皮膚炎）での 10 報の試走で、当てはめに迷った具体例が出たため（決定ログ §2026-10-21）。
> とくに補足 6 は、**測定しただけの遺伝子を数えると点が付く遺伝子が 3〜5 倍に増え、どの論文でも測る定番の遺伝子が機械的に点を得る**ことが試走で分かったため、
> 文献層を「検証済みの主張」に限り生の言及数を使わないとした方針（Q4・基準 1〜5）と整合させた。

**L2 の入力（2026-10-16 取得。WS `/mnt/ssd_models/claude-science/data/`）**

| ファイル | 版 | bytes | SHA-256 |
|---|---|---:|---|
| `Reactome/NCBI2Reactome_All_Levels.txt` | Reactome **第 97 版** | 98,024,930 | `53bbe42b357655e341630898547af8d23badab592e6050c34d4317fbffc04ce4` |
| `UniProt/human_reviewed_interactions.tsv`（`organism_id:9606 AND reviewed:true`、列 accession・gene_primary・cc_interaction） | UniProt **2026_03** | 1,888,385 | `bc03a7111e0d72e1e686f8b1537501bf059e026368f4ecedf56677864119b506` |
| `HGNC/hgnc_complete_set.txt` | 2026-10-16 取得時点 | 16,982,276 | `2828618d23d315be76ea415f7ef0e951858716ebab07e2d584190f52e5178c1e` |
| `GWAS_Johnston2019/chronic_pain-bgen.stats.gz`（多部位慢性疼痛・BOLT-LMM 出力。9,926,106 SNP・常染色体のみ・GRCh37） | Glasgow 822/1 | 436,727,270 | `23ddcba4f2d6d8943dd12cd3a9b564df478c885d7f006e020b49b5d1dfa4e7f2` |
| `GWAS_Johnston2019/SUMSTATS_README.pdf`（列の説明。**記載は 12 列だが実ファイルは 16 列**〔`INFO`・`CHISQ_LINREG`・`P_LINREG`・`CHISQ_BOLT_LMM_INF` 等〕） | Glasgow 822/2 | 62,283 | `bbac9812ee3fb4895c15d643f93a992ca88527619901a4798ed6f845cb4f4010` |
| `GWAS_Howard2019/PGC_UKB_depression_genome-wide.txt`（**23andMe を含まない全ゲノム版**。8,483,301 SNP。列は rs 番号・アレル・頻度・logOR・SE・P で、**染色体と位置を持たない**） | Edinburgh DataShare | 364,301,885 | `082a1602e405fa5e8b40917521f063444131db68e2f435e7aacfd80084852110`（配布元 MD5 `ed4597a4e7fa168fb96970e3286a0b31` と一致） |
| `GWAS_Howard2019/ReadMe.txt` | 同上 | 2,458 | `e3ad710a2f79eb46d07890313513446f3e42537adbb6a333c14fc5479d0b66a2` |
| `MAGMA/magma_v1.10_static.zip`（Linux 静的リンク版。**取得のみで未実行**） | MAGMA v1.10 | 3,278,944 | `d8b20778b773f47b4fb0f1020baefebc92b11ee65946e708a618d494d6819e39` |
| `MAGMA/NCBI37_gene_loc.zip`（`NCBI37.3.gene.loc`） | Gene locations, build 37 | 355,626 | `8c2bc9cba581819b2df5a63e741a360d92efef7d819f553a06e2d946ae60a90b` |
| `MAGMA/g1000_eur.zip`（`g1000_eur.bed/.bim/.fam/.synonyms`） | 1000 Genomes European | 511,626,945 | `83a48fd9dcaa0b9a874b18c63143a4ede93f05505b215b0bd8790130a0d7a954` |
| `MAGMA/magma_manual_v1.10.pdf` | manual version 1.10 | 526,190 | `2528587cb151177ab693aacc274bb5c528974e3ceee77f4cb6b60e2e9b4d4ffe` |

> [!note] **23andMe の契約について**：配布元の ReadMe によれば、23andMe とのデータ移転契約が公開を制限しているのは
> **23andMe を含む解析の上位 1 万 SNP のファイル**（`PGC_UKB_23andMe_depression_10000.txt`）であり、本研究が用いる
> `PGC_UKB_depression_genome-wide.txt` は 23andMe を含まないため契約は要らない。上位 1 万 SNP のファイルは**取得していない**。

> [!note] **「Reactome 11,788 遺伝子」との差について**：2026-10-02 に記録した 11,788 は Reactome のヒト行に現れる **Entrez ID の総数**であり、
> 母集団（Approved × protein-coding 19,299）に絞ると **11,327** になる（HGNC で記号に対応がつくもの 11,360 → うち protein-coding 11,331 →
> うち母集団に含まれるもの 11,327。★2026-10-22 訂正：旧文面「それ以外 29 を除いた値」は引き算が合わなかった）。**L2 の評価可能範囲は母集団内の値で書く。**

**L1 のコーパスの作り方（逐語。2026-10-21 PI 確定）**

1. **データベース**：Europe PMC（REST の検索 API）。**本文は Europe PMC の全文 XML（`fullTextXML`）から取得する**
   （PMC の本文テキストでは斜体の遺伝子記号が抜け落ちることを試走で確認したため）。
2. **検索式**（逐語・1,583 文字。**遺伝子名は 1 つも含めない**）：

   ```
   (TITLE:"chronic pain" OR ABSTRACT:"chronic pain" OR TITLE:"neuropathic pain" OR ABSTRACT:"neuropathic pain" OR TITLE:"inflammatory pain" OR ABSTRACT:"inflammatory pain" OR TITLE:"persistent pain" OR ABSTRACT:"persistent pain" OR TITLE:"chronic widespread pain" OR ABSTRACT:"chronic widespread pain" OR TITLE:fibromyalgia OR ABSTRACT:fibromyalgia OR TITLE:"chronic low back pain" OR ABSTRACT:"chronic low back pain" OR TITLE:allodynia OR ABSTRACT:allodynia OR TITLE:hyperalgesia OR ABSTRACT:hyperalgesia OR TITLE:"pain-like behavior" OR ABSTRACT:"pain-like behavior" OR TITLE:migraine OR ABSTRACT:migraine OR TITLE:headache OR ABSTRACT:headache) AND (TITLE:depression OR ABSTRACT:depression OR TITLE:depressive OR ABSTRACT:depressive OR TITLE:"major depressive disorder" OR ABSTRACT:"major depressive disorder" OR TITLE:"depressive-like" OR ABSTRACT:"depressive-like" OR TITLE:anxiety OR ABSTRACT:anxiety OR TITLE:"anxiety-like" OR ABSTRACT:"anxiety-like" OR TITLE:"anxiety disorder" OR ABSTRACT:"anxiety disorder" OR TITLE:anhedonia OR ABSTRACT:anhedonia) AND (TITLE:gene OR ABSTRACT:gene OR TITLE:genes OR ABSTRACT:genes OR TITLE:genetic OR ABSTRACT:genetic OR TITLE:protein OR ABSTRACT:protein OR TITLE:receptor OR ABSTRACT:receptor OR TITLE:expression OR ABSTRACT:expression OR TITLE:knockout OR ABSTRACT:knockout OR TITLE:knockdown OR ABSTRACT:knockdown OR TITLE:polymorphism OR ABSTRACT:polymorphism OR TITLE:variant OR ABSTRACT:variant OR TITLE:mRNA OR ABSTRACT:mRNA OR TITLE:signaling OR ABSTRACT:signaling) AND OPEN_ACCESS:y AND SRC:MED AND LANG:eng AND NOT PUB_TYPE:"review"
   ```

   - 3 つの語群（慢性疼痛〔片頭痛・頭痛を含む〕／うつ・不安／遺伝子・タンパク質・発現）それぞれから 1 語以上を**題名か抄録**に含む論文。
   - **オープンアクセス・PubMed 収載（査読誌。プレプリントは含めない）・英語・総説を除く**。
   - 2026-10-21T11:57:48Z の時点で **1,004 件**（件数のみ確認。§9-5 申告 3）。
3. **選別**：抄録で次の 3 つをすべて満たすものを適格とし、抄録で決まらないものは本文で判定する——
   ①一次研究である ②補足 9 の疼痛側と精神側の両方を扱う ③遺伝子またはタンパク質を操作または測定している。
   **選別の判定と理由は 1 件ずつ記録する。**
4. **読む範囲**：**適格な論文を全件読む**（上限を設けない）。
5. **読む順番**：PMID ごとに SHA-256(`claude-science-directionB-L1order-20261021|<PMID>`) を計算し、**その昇順に読む**
   （凍結日までに読み切れなかった場合でも、読めた論文が全体から偏りなく選ばれたものになるようにするため。
   乱数を発生させる仕組みに頼らないので、どの環境でも同じ順番になる）。
6. **凍結日（2026-11-14）までに読み切れなかった場合**：読めなかった論文は数えず（その論文からの点は 0）、件数を凍結記録に書く。
7. **スナップショット**：本番の検索の実行日時と、得られた PMID の一覧の SHA-256 を凍結記録に書き、以後追加しない。
8. **取得はすべて検問所 `pipeline/retrieval_gate.py` を通す**（§4-2-4）。主張の識別子は取得記録から写し、**主張とコーパス・取得記録の対応を機械的に照合する**（試走で、記憶から書いた DOI が 10 報中 9 報誤っていたため）。
9. **検索と全文の取得はエージェントではなくスクリプト `pipeline/build_L1_corpus.py` が行う**（★2026-10-21）。エージェントは並べた順に読んで判定するだけで、検索・取得の手段を持たない（エージェント用フォルダに置かない）。本番の検索は**登録後に 1 回だけ**実行し（OSF の登録 ID を引数に要する）、検索結果・読む順番・全文の索引の SHA-256 を、**エージェントが書き込めない場所（ホームの外の封印フォルダ）にも写して封印する**。点数を付けるときは封印側を基準にし、エージェントの出力フォルダ側の写しが 1 バイトでも違えば止める。

**L1 の点の付け方の補足（逐語。2026-10-21 PI 確定。本番の処理スクリプトを書く途中で、上の算式だけでは一意に決まらない点が見つかったため）**

1. **1 件の単位**：`P(g)`・`N(g)` の「1 件」は**論文 1 報**とする。1 報の中で g について疼痛側と精神側の**両方に**、確認役（critic）が採択した支持の所見があれば `P(g)` に +1。採択した反証の所見があれば `N(g)` に +1（疼痛側・精神側のどちらか一方の所見でよい。★2026-10-22 コード（`layer_L1_literature.py` の score は側を区別せず数える）に合わせて明記。1 報に反証の所見が複数あっても 1）。
   （理由：所見ごとに数えると、実験の多い論文ほど点が高くなり、所見をどこで区切るかで点が変わる。別々の論文の片側どうしを組み合わせることはしない〔「両方に関与することを示す主張」という定義と合わないため〕）
2. **遺伝子名**：ヒトの所見は **HGNC の公式記号**（母集団内）。**マウス・ラットの所見は、記号が（大文字小文字を除いて）母集団のヒトの記号と同じで、かつ HCOP（ヒト–マウス 2026-10-09 取得・ヒト–ラット 2026-10-21 取得。SHA-256 は「L3 の入力」と §10-1）がその組を対応遺伝子として載せているものだけ**をヒトの遺伝子に読み替える。それ以外の記号（母集団外の非コード RNA、対応表に無いネズミの記号）は点に入れず件数を報告する。
   （理由：発現層と同じ「1 対 1 の対応」に限ると、A2M・AARS1 のように明らかに同じ遺伝子でも、対応表に弱い別の対応が載っているだけで外れるものがマウスで約 5,100 ある〔記号が同じ組 16,375 に対し 1 対 1 は 11,538〕。対応表での確認を付けるのは、綴りが偶然同じ別の遺伝子を数えないため）
3. **照合が合わない主張は捨てずに止める**：主張の PMID が読む順番の表に無い、引用文が本文に見つからない、選別の判定が 3 条件と矛盾する、HGNC の旧名・別名で書かれている、などは**点を付けずに止め**、書き写しを直してから再実行する（捨てると、書き写しの誤りで点が消えるかどうかを機械が黙って決めることになる）。
4. **撤回論文**（基準 4②）：Europe PMC の出版種別 "Retracted Publication" または訂正情報 "Retraction in" で判定し、その論文の主張は数えない。件数を報告する。
5. **数える論文の範囲**（コーパスの作り方 5・6 の機械的な当てはめ）：読む順番の先頭から見ていき、選別で不適格の論文は飛ばし、適格で読み終えた論文は数え、**未選別の論文か、適格なのに読み終えていない論文に当たったところで止める**。そこより後ろは読み終えていても数えない（読みにくい論文を飛ばして先へ進むことに得が無いようにするため）。範囲の終わりの位置と、その後ろで読み終えていた論文の数を報告する。

> [!warning] **限界（登録本文に書く）**：オープンアクセスに限るので、購読誌だけに載った研究は入らない。
> 全文を API で取得し、確認役（critic）が本文で照合できることを優先した（基準 4③「本文にアクセスできない文献は除外」と同じ理由）。

**L2 の算式（逐語。2026-10-16 PI 確定）**

1. **アンカー**：疼痛 GWAS（Johnston 2019）と MDD GWAS（Howard 2019・23andMe 除外版）のそれぞれで、
   **遺伝子レベルの p 値が `0.05 / 19,299`（≈ 2.6×10⁻⁶）未満**の母集団内の遺伝子。疼痛側を `A_pain`、MDD 側を `A_mdd` とする。
   **遺伝子単位の p 値は MAGMA v1.10 の遺伝子単位検定で求める**（2026-10-16 PI 確定。元論文 2 本と同じソフト）：
   - **入力**：SNP ごとの p 値（`--pval`）。疼痛は SNP ID 列 `SNP`・p 値列 **`P_BOLT_LMM`**・N = 387,649。MDD は SNP ID 列 `MarkerName`・p 値列 `P`・N = 500,199。
     `P_BOLT_LMM` を用いるのは、BOLT-LMM がこの統計量（非無限小モデル）を「検出力が上がる」と判断した場合にのみ計算するためである（BOLT-LMM マニュアル）。`P_LINREG` は血縁・集団構造を補正しないので用いない。
   - **連鎖不平衡の参照**（`--bfile`）：MAGMA 配布の 1000 Genomes **European** 参照データ `g1000_eur`（GRCh37）。
   - **SNP の位置**：両 GWAS とも参照データ `g1000_eur.bim` の位置（GRCh37）を用いる（MDD のファイルは位置を持たないため、両側を同じ方法にそろえる）。参照データに無い SNP は用いない。
   - **遺伝子の位置**：MAGMA 配布の `NCBI37.3.gene.loc`。**遺伝子の転写領域内の SNP だけを割り当て、周辺の窓は付けない**（MAGMA の既定。マニュアル v1.10 は窓を小さく保つことを勧めている）。
   - **検定モデル**：**`snp-wise=mean`**（SNP の p 値を入力にした場合の MAGMA の既定。マニュアル v1.10）。
   - MAGMA の遺伝子 ID（Entrez）は HGNC complete set の `entrez_id` で公式記号に対応づけ、母集団内のものに限る。**MAGMA の既定の処理以外に SNP・遺伝子の除外条件を加えない。**
   - **登録前には MAGMA を実行しない**（実行するとアンカーと経路層の点数が決まり、§9-3 の「部分的なランキングの生成」に当たるおそれがあるため）。
2. **経路成分 `p(g)`**：Reactome のヒトのパスウェイ（`NCBI2Reactome_All_Levels.txt` の Homo sapiens 行。Entrez ID は HGNC で
   公式記号に対応づけ、母集団内のものに限る）のうち、`A_pain` と `A_mdd` の**両方を 1 つ以上含む**ものを**共有パスウェイ**とする。
   `p(g)` ＝ g が所属する共有パスウェイの数（g 自身がアンカーである場合も含む）。
3. **相互作用成分 `i(g)`**：UniProt 2026_03 のヒト reviewed エントリの「Interacts with」欄から**直接の相互作用だけ**を用いる。
   accession は HGNC で公式記号に対応づけ（アイソフォームの接尾辞 `-n` は除く。**切断産物 `PRO_… [ACC]` は括弧内の親の accession として扱う**〔★2026-10-21 実装時に明確化：相互作用欄に 22,920 件のアイソフォームのほか、APP のペプチド鎖などの切断産物が現れるため。アイソフォームと同じく親遺伝子の産物である〕。**HGNC で 2 つ以上の記号に結びつく accession は対応づけない**）、母集団外の相手と自分自身との相互作用は除き、
   向きを持たない重複なしの組にする。g の**閉近傍** `N[g]` ＝ g 自身と g の直接の相手。
   `i(g) = min( |N[g] ∩ A_pain| , |N[g] ∩ A_mdd| )`。片側のアンカーにしか届かなければ 0。
   - **相手の相手（2 段目）は用いない**：2 段目まで辿ると 1 遺伝子あたり中央値 326 遺伝子に届き（2026-10-16 実測・無作為 500 遺伝子）、
     ほぼすべての遺伝子が両側のアンカーに届いて区別できなくなるため。
   - **自分自身を含める（閉近傍）**：経路成分では g 自身がアンカーでも共有パスウェイに数えるので、それと揃えるため
     （例：疼痛アンカーである g が MDD アンカーと直接相互作用していれば `i(g) = 1`）。
   - **両側の少ない方を取る**：片側だけにつながる遺伝子を 0 にするため。L3 の `min(|LFC_pain|, |LFC_psych|)` と同じ考え方。
4. **合成**：`s_L2_raw(g) = ½ · r_p(g) + ½ · r_i(g)`。`r_p`・`r_i` は各成分を §6-3-1(2) と同じ順位ベースのパーセンタイルで
   0〜1 にしたもの（0 は 0 のまま）。**半分ずつにするのは、どちらを重く見る根拠もないため**（層の等重みと同じ考え方）。
   そのうえで層スコアとして §6-3-1(2) の正規化を適用する。
5. **報告義務（診断）**：L2 の上位 100 遺伝子について、UniProt の相互作用の相手数を報告する（下の限界を読者が判断できるようにするため）。

> [!success] **★2026-10-21：L2・L3 のスクリプトを作成し、合成データで 26/26 PASS**（`pipeline/layer_L2_pathway.py`・`pipeline/layer_L3_expression.R`・共通部品 `pipeline/layer_common.py`・テスト `pipeline/test_layers_synthetic.py`。SHA-256 は §F）。
> 手計算した期待値との一致、MAGMA で仕込んだ遺伝子だけがアンカーになること、誤った p 値列を読まないこと、除外・方向・オーソログ・検出フィルタの各規則、2 回の実行でバイト同一の出力、**実データのファイル名が引数に 1 つも現れないこと**を確認した。

**L3 の入力（2026-10-09 取得。WS `/mnt/ssd_models/claude-science/data/`）**

| ファイル | bytes | SHA-256 | 取得日時（UTC） |
|---|---:|---|---|
| `GSE154659/GSE154659_C57_Raw_counts.RDS.gz` | 396,166,355 | `8273dfba7b9a0ab1010ee66f000ea9a38afa3dcb58c2fca6395c891118f0d837` | 2026-10-09T08:38:37Z |
| 同・外側 gzip を剥がした実体 `…RDS`（**GEO の配布物は二重 gzip**） | 399,206,112 | `fb3fbd81c583efa8147aaa388ba5843439ad2c85d530a37d7dc8e7744e3dbba6` | 同 |
| `HCOP/human_mouse_hcop_fifteen_column.txt.gz` | 3,454,647 | `0cfb78e4eb273751e0557e8230445a60e844bfaf958e32740d4a266fb41cdb35` | 2026-10-09T08:59:28Z |
| `GSE144136/GSE144136_GeneBarcodeMatrix_Annotated.mtx.gz` | 433,491,143 | `1ef75029aa844385a0d53b5485179da86917d7ff0df7bebbf114453ec9b08b7c` | 2026-10-09T09:00:39Z |
| `GSE144136/GSE144136_GeneNames.csv.gz` | 189,740 | `afa091c9c350ee9246b06493320bfd1cd21353414d5a9845a933c65ad4abaf93` | 同 |
| `GSE144136/GSE144136_CellNames.csv.gz` | 687,372 | `5cda02a21cee1bc89e1290c99010b1f1305bc9eb5ec3e7d595a8f5786f735cc9` | 同 |
| `GSE144136/_series_matrix.txt.gz`（被験者の群・性別の確認用） | — | `5a77eb88e3fd48997a2408d561a80d1d252af97260455443b5af66d994ff6f0d` | 同 |

HCOP の取得元は `https://storage.googleapis.com/public-download-files/hcop/`（旧 `ftp.ebi.ac.uk/pub/databases/genenames/` は 2026-10-09 時点で配下ごと 404）。

**L3 の試料集合と算式（逐語）**

1. **疼痛側の試料集合**：**SpNT 20・ScNT 12・Crush 16 の計 48 試料を損傷群**、**Naive 5 試料を対照群**とする。損傷型も時点もまとめて 1 群とし、**遺伝子ごとに LFC を 1 つだけ**算出する。**CFA（48 時間・1 試料）と Paclitaxel（168 時間・2 試料）は主解析から除外**し、探索的に別途報告する。
2. **性別**：両側とも **male のみ**。疼痛側は male 核 130,012 を用いる（female 核 6,430 は 4 試料〔Crush 168h の 2 試料・Naive の 2 試料〕に混在していたもので、除いても試料数 53 は変わらない）。精神側は 34 例全例が男性。
3. **擬似バルク**：試料ごとに全核のカウントを合算する（細胞型には分けない）。
4. **精神側の反復単位**：GEO の被験者は **MDD 17・対照 17**（全例自殺による死亡の MDD 例と対照）だが、**配布行列は被験者 ID を持たずバッチ B1〜B6 のみを持ち、GSM 側にはバッチ情報が無い**ため、被験者単位の擬似バルクは作れない。したがって**バッチ B1〜B6 × 条件（Control / Suicide）の 12 擬似バルク試料**を用い、バッチは条件と交差しているので**バッチを対応因子とする**。
5. **検出フィルタ**：各側で **「10 カウント以上の試料が 2 つ以上」** の遺伝子のみを用いる（疼痛側 17,046・精神側 23,714）。
6. **オーソログ**：**HCOP で双方向に一意な 1 対 1 対応のみ**（あるヒト記号に対応するマウス記号が 1 つ、かつそのマウス記号に対応するヒト記号も 1 つ）。**support（支持データベース数）のしきい値は設けない**（1 対 1 ペア 12,953。しきい値 ≥2 / ≥4 でも (d) は 8,609 / 8,604 で 3〜8 遺伝子しか変わらないことを実測で確認した）。
7. **差分**：各側で **DESeq2 1.52.0**（Bioconductor 3.23）により擬似バルク差分を計算し、**apeglm 1.34.0 で log fold-change を縮小推定する**（`lfcShrink(..., type = "apeglm")`。2026-10-16 PI 確定）。
   - **式**：疼痛側は `~ group`（係数＝損傷 vs Naive）。精神側は `~ batch + condition`（バッチを対応因子とし、係数＝Suicide vs Control）。
   - **縮小推定をする理由**：L3 は変化の大きさで遺伝子に点を付けるため、縮小推定をしないとカウントの少ない遺伝子の偶然の大きな変化が上位を占める。
     DESeq2 の解説書（Bioconductor 3.23 版）は「**LFC の縮小推定は遺伝子の可視化と順位付けに有用である**」と明記し、apeglm を「**従来の推定法を改良したもの**」として用いている。
   - 正規化（サイズ因子）・分散の推定などは **DESeq2 の既定値**のまま。p 値は L3 のスコアに用いない。
   - **登録前には実データで実行しない**（§9-3。スクリプトは合成データで動作確認する）。
8. **層スコア**：**縮小推定した** LFC を用い、`s_L3(g) = min(|LFC_pain(g)|, |LFC_psych(g)|)`（両側の LFC の符号が一致する場合）。符号が不一致、または検出フィルタ・オーソログ対応で片側が欠けた遺伝子は **0**。

> [!warning] **構造的な限界（登録本文に明記する）**：**0 点は「証拠が無い」だけでなく「評価できなかった」を含む**。
> L2 は Reactome に収載されているか UniProt に相互作用が記録されている遺伝子（**母集団の 81.8%**。Reactome だけなら 58.7%）しか評価できず、L3 は HCOP で 1 対 1 対応がとれ両側で検出された遺伝子（**44.6%**）しか評価できない。L3 の律速は 1 対 1 制約であり（HCOP ヒト–マウス全 66,790 ペアのうち 1 対 1 は 12,953）、遺伝子ファミリーに属する遺伝子は構造的に 0 になる。**L2 の相互作用成分は、相互作用の相手が多い遺伝子ほど両側のアンカーに届きやすい**（相手 100 以上の遺伝子が 226 個、最大 792。2026-10-16 実測）。**この偏りは補正しない**（補正の仕方が新たな自由度になるため）。代わりに上位 100 遺伝子の相手数を報告する。**精神側の対比は「自殺により死亡した MDD 例 vs 対照」であり、MDD と自殺死を分離できない。所見は男性に限られる。**

**(2) weight と層内正規化**

- **L = 3、`w_L1 = w_L2 = w_L3 = 1/3`**（#2・2026-10-02 確定）。
- **層内正規化**：各層で raw スコアが 0 より大きい遺伝子だけに層内順位を付け、`s_l(g) = rank_asc(raw_l(g)) / n_l` とする（`n_l` ＝ 当該層で raw > 0 の遺伝子数。同点は平均順位。最上位 = 1、最下位の非ゼロ遺伝子 = `1/n_l` となり 0 と区別される）。**raw = 0 の遺伝子は 0 のまま**。**正規化後の値・L2 の合成値・3 層の統合値は、分数（有理数）のまま正確に計算し、最後に 1 度だけ倍精度の小数に直す**（★2026-10-21 確定。正規化後の値は必ず「整数 ÷ (2·n_l)」の分数になるので誤差なく表せる。小数で計算すると、数学的に同じ点〔例：1/6 + 1/4 と 5/12、1/3·1 + 1/3·1/3 と 1/3·2/3 + 1/3·2/3〕が浮動小数点の誤差で別の値になり、事前登録した同点の決め方〔固定 salt の SHA-256 順〕が働かずに誤差で順位が決まる。初版の「小数 12 桁で丸める」方式は、丸めを 2 回重ねると誤差が繰り上がりの境目をまたいで同点が崩れることが統合スクリプトの合成テストで分かったため差し替えた。真に異なる点どうしの差は最小でも 1/(6·19,299³) ≈ 2.3×10⁻¹⁴ で、倍精度の分解能〔1 付近で約 1.1×10⁻¹⁶〕より大きいので、小数に直しても区別は失われない。出力ファイルには往復で同じ値に戻る最短の表記で書く）。**min-max 正規化は採らない**（裾の重い分布では最上位 1 件以外が 0 付近に潰れるため。説明用の仮の数値：最上位 200,000 に対し 10 の遺伝子は min-max で 0.00005 になる）。
- **weight 感度分析（判定には用いない・必須併記）**：①1 層を落とし残り 2 層を 1/2 ずつ（3 通り） ②1 層を 0.5・残り 2 層を 0.25 ずつ（3 通り）。

**(3) weight の由来の申告**：**(a) 等重みを既定として採用した**（データに基づく調整を一切行っていない）。あわせて以下を申告する。

1. **gold set** を weight の決定に一切用いていない。
2. **Open Targets スコア**を weight の決定に一切用いていない。
3. **gold × baseline の突き合わせ**を weight の決定に一切用いていない。
4. 🔴 **2026-07-06〜07-07 の予備デモで観察した内容**（`neuroinflammation_score` の細胞集団間の分布、Leiden 14 クラスタ、マーカー由来の `cell_type` 分布。§9-5 申告 1）を、**発現層の定義・層の粒度・per-gene 算式・`w_l` の決定に用いていない**。L3 は予備デモと**別のデータセット**（GSE154659・GSE144136）を用い、**細胞型に分けない擬似バルク**であり、群設計は「登録した算式が遺伝子あたり LFC 1 つを要求すること」「反復 1 の試料セルがあること」「精神側が単一比較であること」から決めた（決定ログ L3-a〜e）。
   > [!warning] **なぜ 4 を独立の申告項目にするか**
   > PI は既に「gold 標的 4 件を含むシグネチャが疼痛側 DRG のどの細胞集団で高いか」を知っている。
   > この知識で発現層の算式・粒度・weight を選べば、**`gold_set.csv` を一度も開かなくても
   > recall@k を押し上げる方向に介入を調整できる。** 上記 1〜3 の申告はこの経路を塞がない。

**(4) 層の粒度の凍結**：**登録後は層の追加・削除に加えて、層の分割・統合も行わない。**
等重みの実質的な重み配分が変わるためである。粒度を変えた構成は**すべて探索的**である（§3-3）。

> [!note] **介入に含まれないもの**（申請書 §6 の「上位標的の三角測量」）
> **scVI concordance（発現）・Evo 2 のバリアント効果（遺伝）・Boltz-2 / OpenFold3 の druggability（構造）**は
> **② 上位標的の三角測量スコア**として上位標的にのみ事後に適用し、**recall@k の対象外の探索的成果**として報告する。
> **ChEMBL と Mendelian randomization は層ではなく further checks**、**引用検証は層ではなく L1 内のゲート**である。

### 6-4. baseline（3 本。うち判定に用いるのは 1 本）

| baseline | 定義 | 判定への使用 |
|---|---|:--:|
| **Open Targets**（本命） | MDD（`MONDO_0002009`）× 慢性疼痛 EFO 集合の per-disease association score を**幾何平均**で合成。**dataVersion 26.06 で凍結済**（全 **6,406 行 / 非ゼロ 260**） | **用いる** |
| **ランダム／帰無** | 超幾何分布による期待 recall@k = **k / N** | **用いる（sanity floor）** |
| **共起頻度**（知名度交絡の対照） | `gene2pubmed` の遺伝子–PMID 集合と、PubMed クエリ `("chronic pain"[TIAB] OR "chronic pain"[MeSH]) AND ("depression"[TIAB] OR "depressive"[TIAB] OR "Depressive Disorder"[MeSH])` の結果 PMID 集合との**積集合件数**。**deny-list の 18 報は集計から除外**。**シンボル文字列検索ではなく Gene ID ベース**。**tie 処理は主解析と同じ全順序規則**（§7-2 の固定 salt 付き SHA-256 昇順）に従う | **用いない（記述的・Abstract 併記義務あり）**。**未実装（#7）→ §6-4-1 の保守分岐** |

> [!important] **「共起頻度 baseline を上回った」の一意な判定規則（事前固定・内部 §5-3 から移植）**
> G=20 では recall **12/20 と 11/20 の差は純粋な偶然の範囲**である。**点推定の大小だけで
> 「上回った」と書けば、事前登録の外側で最も目立つ主張が生成される。** そこで：
>
> **「共起頻度 baseline を上回った」＝ k = 50 と k = 100 の両方において、
> (i) recall の点推定が 自手法 > 共起頻度 baseline であり、かつ
> (ii) McNemar 片側 exact の p < 0.05 である**、を**すべて**満たす場合をいう。
> - 上記を満たさない場合はすべて「**上回らなかった**」と記述する
>   （「同等であった」「わずかに上回った」等の曖昧な表現を用いない）。
> - **片方の k のみで満たした場合は「上回らなかった（k=◯ でのみ両条件を満たした）」と書く。
>   部分的成功を「上回った」と丸めない。**

> [!danger] **結果に応じた条件付き主張規則（事前拘束・内部 §5-3 から移植）**
> **共起頻度 baseline を上記定義で「上回らなかった」場合、本研究は
> 「パイプラインが既存アプローチを上回る」とは主張しない。** 主張は
> **「キュレーション済みプラットフォームスコア（Open Targets）を上回る」に限定**し、
> **「recall@k は文献上の知名度で説明されうる」旨を Abstract と Discussion の双方に明記する。**
> - **この制約は、§8-1 の成功判定（4 本の同時棄却）が満たされた場合でも適用する。**
> - **すなわち「成功」と「既存アプローチを上回る」は別の主張であり、後者には共起頻度 baseline の
>   通過を要する。**
> - 逆に「上回った」場合も、§4-3 の交絡が完全に排除されたとは主張しない（共起頻度は知名度の
>   一指標にすぎない）。
> - **共起頻度 baseline を §8-1 の IUT（成功基準）には加えない**（加えると同時検出力の再計算が
>   必要になり、G=20 の下では成功基準が事実上到達不能になるため）。代わりに上記の条件付き
>   主張規則で、**主張の範囲を機械的に縮小する**方式を採る。

**疼痛側 EFO 集合は決定規則で機械的に定めた**（結果を見て足さない）：
`HP_0012532`（Chronic pain）**とその全 descendants のうち、OT 26.06 で
`associatedTargets.count ≥ 10` を満たすものを全件採用**。適用結果は **7 件採用 / 3 件除外**。

| 採用（count） | 除外（count） |
|---|---|
| `HP_0012532`(342) / `EFO_0022195`(81) / `EFO_0010100`(61) / `EFO_0022861`(19) / `EFO_0022864`(17) / `EFO_0022862`(15) / `EFO_0010099`(14) | `EFO_0022960`(0) / `EFO_0022863`(0) / `EFO_0022865`(0) |

> [!success] 0 点同点塊からの繰り上がりは主解析では発生しない（事前に確定）
> baseline の非ゼロ件数 **`n_nonzero` = 260** は **k（50, 100）を上回る**ため、
> **baseline 側の上位 k 件はすべて非ゼロ標的で構成される。**
> 一方 **自手法側の `n_nonzero_ours` は未知**であり、凍結時に必ず算出・報告する。

#### 6-4-1. 共起頻度 baseline が未実装のまま登録する場合の保守分岐（**事前固定**。未確定 #7）

> [!danger] **未実装の baseline を前提にした「無条件の約束」を残さない。**
> `eval/pubmed_cooccurrence_baseline.py` は **2026-08-31 時点で未実装**であり、`gene2pubmed` も
> **未取得**である。**#7 は §0 の阻止要件に含まれていないため、未実装のまま登録することは
> 制度上可能である。** しかし §6-4 の**条件付き主張規則**は、この baseline の存在に
> 全面的に依存している。未実装のまま何も定めずに登録すると、11 月時点で
> **「実装できなかったので条件付き主張規則は適用されない」という解釈が可能**になり、
> **結果を見てから最も目立つ主張の可否を事後に決められる。**

> [!important] **本節は「類型 II：事前拘束の条件規則」である**（§F-2-1）。
> **この分岐は凍結日 2026-11-14 時点の実装状態のみで機械的に決まり、結果を見て選ぶことはできない。**
> **登録時に PI が選ぶ性質の項目ではないため、清書時にどちらかを削除してはならない——
> 両方を条件文として登録文面に残す。**

> [!important] 🔴 **発動条件は「時点」ではなく「成果物の有無」で定義する**
> 本節でいう「**実装・実行されていた**」とは、**凍結手続きが完了した時点**（§7-7 の定義。技術的遅延があった場合は、
> 遅延後に凍結日の手続きの最後のものが完了した時点）において、次の **2 条件がともに満たされている**ことをいう：
> **(a) `eval/pubmed_cooccurrence_baseline.py` が存在する**、かつ
> **(b) その出力（共起頻度ランキング CSV と `out/cooccurrence_query_pmids.txt`）が生成されている。**
> **2 条件をともに満たせばランキング 3 本、いずれかを欠けば下記の保守分岐**であり、判定に
> PI の裁量はない。
> ⚠️ **なぜ「凍結日時点」と書かないか**：§7-7 は共起頻度 baseline の PubMed クエリを
> 「**凍結日当日に 1 回のみ**」実行すると定めている。したがって「凍結日 2026-11-14 の時点」と
> だけ書くと、**同日内のどの時刻で判定するかが定まらず、「凍結日時点では未実行だった」と
> 後から言える余地が残る。** 成果物の有無で定義すれば機械的に一意に決まる。

**凍結手続き完了時点で共起頻度 baseline が実装・実行されていた場合**（上記 (a)(b) をともに
満たす場合）：§6-4 の判定規則と
条件付き主張規則をそのまま適用する。§10-7・§10-8 ⑦⑮ の寄託も本文どおり（ランキング 3 本）行う。

**凍結手続き完了時点で実装・実行されていなかった場合**（(a)(b) のいずれかを欠く場合）：以下を**自動的に**適用する
（PI の裁量を残さない。**この分岐は結果を見る前に発動が確定する**——凍結日時点の実装状態のみで決まる）。

```
共起頻度 baseline を凍結日までに実装・実行できなかった場合、本研究は
**いかなる場合も「既存アプローチを上回る」とは主張しない。**
主張は「**Open Targets を上回る**」に限定し、
「**recall@k は文献上の知名度で説明されうる**」旨を **Abstract と Discussion の双方に明記する**
（＝ §6-4 で「上回らなかった」場合とまったく同じ扱いとする）。
未実装の事実は §10-3 に**逸脱として記録**する。
```

- **この制約は、§8-1 の成功判定（4 本の同時棄却）が満たされた場合でも適用する。**
- §10-7 の「universe 全件ランキング **3 本**の無条件寄託」と §10-8 ⑦⑮ は、
  **未実装であった場合は 2 本（自手法・OT）に読み替える**（存在しない寄託物を約束しない）。
- **未実装であった場合でも、§6-4 の baseline 表から共起頻度の行を削除しない**
  （事前登録した対照が何であったかを残すため）。「未実装であった」と注記して残す。

### 6-5. 母集団（universe）

- **出所**：HGNC complete set（`hgnc_complete_set.txt`。取得 2026-10-02T01:54:16Z・45,140 行・SHA-256 91d0ad20c34f26fb12c8cce3f80a65a6fc694f3a508040b19f6bfa29ae0d889e。来歴は `eval/universe_alias_provenance.json`。★2026-10-22 追記）。**フィルタ規則**：`locus_group = "protein-coding gene"`
- **参考値 N = 19,299**（2026-08-11 取得）→ 期待 recall@50 ≒ **0.00258**、期待 recall@100 ≒ **0.00515**
- **確定値・取得日・HGNC リリースは登録時に記載する（未確定 #3。【v2 登録の阻止要件】）。**
  `eval/universe_protein_coding.txt` を作成し SHA-256 を登録する。
  > [!danger] **#3 は §0 前文で阻止要件に格上げした**（理由＝ §6-5・§10-1・§10-8 ④ が既に無条件に
  > 約束している／N は §3-2 H0(1) の期待値 `k/N` を直接決める／阻止要件 #16（R14）が本ファイルの
  > 存在に依存する）。**PI が非阻止へ差し戻す判断をした場合は**、§6-5・§10-1 の追加ハッシュ表・
  > §10-8 ④ を #15・#7 と同型の A/B 分岐として全件条件化したうえで、
  > **「N が凍結されていないため、ランダム baseline（sanity floor）の期待値と閾値は事後に変わりうる」**
  > を登録本文（§6-5・Methods）に明記する。**この記載を省いて (B) で登録することは行わない。**
- **全手法で共通の母集団を用いる。** スコアを付けていない遺伝子は **−inf（最下位）**として扱い、
  **除外しない**（N を後から選べる状態を作らないため。N はランダム baseline の期待値を直接動かす）。

### 6-6. ID 正規化（名寄せ）

- 参照元は **HGNC complete set**（§6-5 と同じ取得物）。公式シンボルに統一し、照合は大文字に正規化して行う（`C1orf112` のように小文字を含む公式記号も、大文字でないことを理由に誤りとしない。★2026-10-22 訂正：旧文面「大文字に統一する」は R11(ii) と紛らわしかった）。
- **適用規則の順序**：公式シンボル優先 → 曖昧別名は改名しない → 一般表による改名 → 改名衝突は取り消し。
- **一般表 `eval/hgnc_alias_map.tsv` と生成スクリプトは未作成（未確定 #14。【v2 登録の阻止要件】）。**
  現行の `KNOWN_ALIASES` は、**自己写像 `IL6R`→`IL6R` を除く全エントリの写像先が gold 20 標的**
  である（2026-08-31 に `eval/validate_ranking.py` を実測して確認：P2RX7 / TNF / IL6 / IL1B /
  NTRK2 / SLC6A4 / FKBP5 / GRIN2B / OPRM1 / OPRK1 / ACP5 / IDO1 / TDO2）。すなわち
  **gold だけ確実に拾い競合を脱落させる非対称**として recall@k を系統的に押し上げる。
  **登録前に一般表へ置換する。**
  > [!danger] **本項を (B)「未確定のまま登録」で通す場合の必須記載（代替措置）**
  > §0 では #14 を**阻止要件に格上げ**したが、PI が非阻止へ差し戻す判断をした場合は、
  > 次の文を **§6-6・Methods・Abstract の 3 箇所に明記する**（結果の向きにかかわらず）：
  > **「主解析の名寄せは gold 標的の別名のみを解決する非対称な表を用いており、
  > recall@k を系統的に押し上げる方向のバイアスを持つ」。**
  > **この記載を省いて (B) で登録することは、いかなる場合も行わない。**
- 名寄せ統計（`n_official_kept`・`n_alias_collision`）をレポート JSON に出力する。

### 6-7. 除外基準（**OSF の "exclusion criteria" 欄はこの節を指す**）

> [!important] **gold 標的の事後除外条件（事前固定・内部ドラフト §4-4）**
> 以下に該当した標的は、**その事実が判明した時点で §10-3（逸脱）に記録**し、
> **当該標的を除外した感度分析を併記する。**
> **主解析は登録時 gold のまま実施し、事後に主解析を差し替えない。**
> 1. **根拠論文が撤回（retraction）された。**
> 2. **プレプリント依拠標的（FKBP5）について、査読版で当該所見が撤回・大幅変更されたことが
>    判明した。**（※当該プレプリントは *PNAS* 2025;122(44)（PMID `41166420`）として**出版済**
>    であることを 2026-08-11 に原典 API で確認済であり、所見の撤回・大幅変更は認めていない。
>    本条件は「**今後、出版版が撤回された場合**」に備えて残す。）
> 3. **原典照合で帰属の誤り**（当該遺伝子の所見ではない等）**が判明した。**
>
> **上記 3 条件以外の理由で gold 標的を除外しない。とくに結果を見たうえでの除外は行わない。**
> §6-2 の「登録後の追加・削除を行わない」は**主解析の gold を差し替えないという意味**であり、
> 上記の感度分析（主解析とは別に併記する）を妨げない。

**ランキング候補の適格条件・エラー停止条件**（内部ドラフト §11-2）：

- **universe（§6-5、HGNC protein-coding gene）に含まれる遺伝子のみ**をランキング候補とする。
  universe 外の候補（非コード RNA・複合体・パスウェイ名など）は**評価対象から除外する**
  （ただし探索的解析では報告してよい。§7-8）。
- **重複 ID・NaN score・全件同値**は `eval/validate_ranking.py` により**エラーとして停止**し、
  評価に進まない。
- **gold 標的が universe に不在**の場合もエラー停止する。修正手段は「§6-5 と同一規則での
  HGNC スナップショット再取得」のみに限定し、**手動での遺伝子の追加・除外は一切行わない**（§7-9）。

> 内部ドラフト §3・§4・§4-4・§4-6-1・§5-2・§5-2-2・§5-3・§6-3・§7-1・§7-3・§9-1・§9-3・§11-2 を参照。

---

## 7. Analysis Plan

### 7-1. 主解析（primary analysis）の一意な定義

> [!important] **主解析条件（これ以外の条件で成功／不成功を判定しない）**
> **主解析 =（ランキング：**§6-3-1 で層一覧と weight を確定した主解析構成 1 本のみ** ／
> tie：**全順序** ／ gold：**20 標的基準・SLC6A4 を含む** ／ k：**50 かつ 100** ／
> 検定：**片側 exact・α = 0.05**）**

### 7-2. 同順位（tie）の処理 — **主解析は全順序**

- **主解析**：同点スコア群を **固定 salt 付き SHA-256 の昇順**で決定論的に並べ、**全順序**にする。
  **salt = `claude-science-directionB-tiebreak-20260901`**。両群（自手法・baseline）に**同一規則**を適用する。
  同点は残らず、順位は一意に定まる。
- **感度分析（判定に用いない・必ず併記）**：全順序を課さない場合の**上下界**
  （両群 pessimistic ＝下界／両群 optimistic ＝上界）。
- **全順序と optimistic/pessimistic は排他である**（同時には適用できない）。主解析は常に全順序側。

> なぜ固定するか：**同順位処理の違いだけで baseline の recall@50 が 0.000 ↔ 0.300 と変動する**ことを
> 合成データで確認済みである。

### 7-3. 統計手法

| 目的 | 手法 | 側性 | 判定 |
|---|---|:--:|:--:|
| 対ランダム | **超幾何分布による厳密検定** `P(X ≥ 観測値)` | 片側 | **用いる（sanity floor）** |
| 対 Open Targets | **McNemar 厳密検定（二項・`alternative="greater"`）** | 片側 | **用いる（実質的な検定）** |
| 対 Open Targets（並置） | **出典／クラスタ・ブロック符号反転置換検定** | 片側 | **用いない（必須出力）** |
| 対 共起頻度 baseline | McNemar 厳密検定（二項） | 片側 | **用いない（必須出力）** |
| 効果量 | recall 差の**クラスタ単位**ブートストラップ 95%CI（seed **20260901**） | — | **用いない（記述のみ）** |

> [!danger] **McNemar が仮定する discordant pair の独立性は、本 gold では成り立たない**（事前宣言）
> 20 標的は 13 クラスタ・14 出典に由来し、同一出典の標的は的中パターンが強く相関する。
> したがって **discordant pair の実効サンプルサイズは b+c より小さく、二項検定の p 値は
> anti-conservative（有意に出やすい）側へ振れうる。**
> 対処（事前固定）：(1) この仮定違反を Methods に明記する。(2) 下記の置換検定を主解析と
> **並置する必須出力**とする。(3) 主解析と置換検定の結論が食い違った場合は **Abstract に明記**する。
> **主解析の検定を置換検定に差し替えることはしない**（判定規則を事後に変えないため）。

### 7-4. 出典ブロック符号反転置換検定（相関を考慮した並置検定）

| 項目 | 事前固定する内容 |
|---|---|
| 帰無仮説 | H0(2) と同一 |
| 検定統計量 | `T =（自手法の的中数）−（baseline の的中数）`（gold 20 標的上、k ごと） |
| ブロック | **出典（`source_id`、14 グループ）を主**とし、**クラスタ（13 グループ）版も算出**して両方報告 |
| 置換 | **ブロック単位の符号反転**（ブロック内の標的をまとめて入れ替え、ブロック内相関を保存する） |
| **列挙方法** | **全数列挙。乱数を使わない。** 寄与ゼロのブロックは `T` を変えないため、**有効ブロック `B_eff` のみを列挙すれば数学的に等価**。上限 `B_eff ≤ 20`（超えたらエラー停止・逸脱記録） |
| **乱数 seed** | **不要**（全数列挙のため。p 値の非再現性という問題が構造的に消滅する） |
| p 値 | 片側・**厳密**。`p = #{T* ≥ T_obs} / 2^{B_eff}`。add-one 補正は不要 |
| **必須出力** | **`B_eff`** を k ごと・ブロック定義ごとに出力する |

> [!warning] `B_eff ≤ 4` では、いかなる配置でも置換検定は p < 0.05 に到達しない。
> 「McNemar は有意・置換検定は非有意」となった場合は、**まず `B_eff` を報告し、
> `B_eff ≤ 4` なら「本デザインでは原理的に有意になりえなかった（検出力不足）」と明記する。**
> 検出力不足と、相関を考慮した結果としての非有意とを混同して書かない。

### 7-5. 感度分析・副次解析（**すべて判定に用いない。結果の向きにかかわらず報告する**）

| # | 内容 |
|---|---|
| ① | **tie の上下界**（全順序を課さない場合の両群 pessimistic ＝下界／両群 optimistic ＝上界） |
| ② | **13 クラスタ基準**（全クラスタをそれぞれ 1 件に潰す。baseline 側も同様に潰して McNemar と CI を算出） |
| ③ | **SLC6A4 除外**（精神側根拠が特性レベルで弱い＝`psych_evidence=weak`） |
| ④ | **出典 14 件基準**（グルーピングキーは `source_id`） |
| ⑤ | **`recoverable_outside_denylist == "yes"` の 17 標的限定**（2026-10-22 の再判定。8/11 の判定では 16） |
| ⑥ | **`no` の 2 標的（PDE7A, ACP5）を除いた 18 標的** |
| ⑦ | 出典ブロック置換検定（§7-4） |
| ⑧ | 共起頻度 baseline に対する McNemar |

- すべて **`gold_set.csv` を書き換えずに実施する**（CSV を手編集すると SHA-256 が変わり、provenance の論理が壊れるため）。
  ★2026-10-22 実装：`eval/recall_at_k.py` が ③⑤⑥ の部分集合ごとに、自手法の recall と、各 baseline の recall・McNemar・出典ブロック置換検定を
  同じ JSON（`subsets`）に出す。⑤⑥ の判定は **`--recoverable preregistration/recoverable_judgments_20261022.tsv`** で渡す（gold の列は 8/11 の判定の
  記録として残し、どの標的で違うかを JSON に記録する）。※ それまでの文面にあった `--exclude-symbols` は実装されておらず、⑥ と ⑤⑥ の McNemar も
  実装されていなかったことを、この実装の際に見つけた。
- **⑤⑥ の解釈の方向を事前に固定する**：副次解析で自手法の優越が**強まる**なら
  「主解析は証拠アクセスの非対称により自手法に不利な側へ偏っていた」、**弱まる**なら
  「主解析の優越の一部は deny-list 外に豊富な証拠がある標的に依存していた」と記述する。
  **どちらの結果でも報告する。**

> [!note] **⑤⑥ の部分集合定義（2026-10-22 に記録つきで再判定・#18）**
> ⑤⑥ は 2026-10-22 の再判定（yes 17 / uncertain 1 / no 2）を用いる。手順・検索式・根拠は補遺 `補遺_recoverable判定記録.md`。
> 判定は Claude Code が抄録を読んで行い、PI が 2026-10-22 に提案どおりで確定したものであり、**「探索範囲内で見つからなかった」は不在の証明ではない**（`no` の意味の限定は §6-2 のとおり）。

> [!important] **非一致時の報告義務（事前固定）**
> **主解析が有意で、いずれかの感度分析・副次解析が非有意だった場合、その事実を
> Abstract と Discussion に必ず明記する。**「主解析でのみ有意」と読める形で記載し、
> 感度分析の結果を Supplement のみに置くことを禁じる。

### 7-6. 停止規則（評価の実行回数の上限）

> [!danger] **開発期間中に gold に対する recall を算出しない（回数 0）。**
> `eval/gold_set.csv` を読み込む処理を開発ループで実行しない。
> **さらに、中間ランキング中の gold 標的の順位を参照しない**（スクリプトによる算出だけでなく、
> **CSV の目視・検索・ソート**を含む）。**PI は gold 20 標的を記憶しているため、
> この経路は `gold_set.csv` を読み込まなくても成立する。**

| 段階 | 内容 | 許容回数 |
|---|---|---:|
| **(i)** | **凍結後の主解析実行。この 1 回で、主解析・全感度分析・全副次解析・全 baseline・置換検定を同一 JSON にすべて出力する**（1 プロセス 1 実行） | **1 回** |
| **(ii)** | (i) の完了後に限り、**同一構成での独立再実行 3 本**に対する評価（各 1 回）。**内容は §7-6-1 に定義する** | **3 回** |
| **(iii)** | 探索的別構成（層サブセット・weight 変更・モデル／プロンプト変更）に対する評価。**(i) 完了後に限る** | **上限 5 回** |
| | **合計上限** | **9 回** |

- **すべてのレポート JSON を実行日時付きで OSF に全件添付する**（回数の超過・不足が第三者に検証可能になる）。
- 技術的失敗（クラッシュ・入力誤り）による再実行は上記回数に含めないが、**失敗実行の JSON（部分出力を含む）と
  標準出力・標準エラーの全ログも保存し全件寄託する。** **結果を見たうえでの再実行は認めない。**
- **(ii)(iii) の結果で主解析を差し替えない。**
- 🔴 **スモークテスト（`eval/test_smoke_full_universe.py`）は本計数に含まれない。**
  同テストは**母集団から決定論的に選んだ合成 gold（20 件）**を用い、`gold_set.csv` を
  **一度も開かない**。テスト自身が起動した全サブプロセスの引数を監査し、`gold_set.csv` が
  引数に現れないことを assert する。
  **したがって開発ループ（スモークテスト・層スクリプト・統合スクリプトの試験）での読み込み回数 0 は、
  方針表明ではなく機構で保証されている。**
- 🔴 **例外は汚染監査⓪の 1 回だけである**（★2026-10-22 PI 確定・§0 #24）。§4-7 の汚染監査は、正解標的の
  公式記号・別名を検索語にするため、**登録直前の 1 回（⓪）に限り開発期間中に `gold_set.csv` を読み込む。**
  この 1 回は **recall@k・順位・スコアを一切計算せず**、ランキングや層の出力を開かない（登録前にはそれらが
  存在せず、§4-7 の除外の対象でもある）。したがって本節が防ぐもの——評価の結果を見て手順を直すこと——には当たらず、
  **本計数（評価の実行回数）に含めない。** 実行日時・逐語のコマンド・出力 JSON の SHA-256 を §4-7 に記載する。
  凍結時（①）と評価直前（②）の 2 回は開発期間の後に行う。
- **dev gold（本番 gold と交差しない別セット）は用いない**（★2026-10-22 PI 確定・#13）。開発期間中の対 gold 評価を一切行わず、
  較正なしでランキングを凍結する（dev gold は作成もしていない）。

#### 7-6-1. 段階 (ii)：独立再実行 3 本の目的・報告義務（**探索的。内部ドラフト §8-2-1 から移植**）

**なぜ行うか**：LLM パイプラインは**非決定的**であり（同一コード・同一入力・同一 seed でも
同一出力が保証されない）、**1 回の実行のばらつきが自手法と OT の recall 差と同程度であれば、
主結果は運の産物でありうる。** これは本研究の主張の解釈に直結する。

| 項目 | 事前固定する内容 |
|---|---|
| 再実行の条件 | **同一構成（§6-3-1 の主解析構成）・同一プロンプト・同一コーパススナップショット・同一モデルバージョン**で、**独立に 3 回**再実行する |
| 報告する統計 | 3 回＋主解析の 1 回目＝**計 4 本**の recall@50 / recall@100 の**全値・最小・最大・標準偏差**、および**上位 100 件の集合一致度（Jaccard 係数の全ペア平均）** |
| **選択の禁止** | **「3 回のうち最も良い回」を主解析にすることは、いかなる場合も行わない。** 主解析は §7-7 の凍結手続きで確定した **1 回目のランキング**のままである |
| 実施タイミング | **段階 (i) の完了後**に限る（再実行結果を見て主解析を選び直す余地を作らないため、この順序を事前固定する） |
| **報告義務** | ばらつきの大小に**かかわらず報告する**。**ばらつきが自手法と OT の recall 差と同程度以上であった場合は、その事実を Abstract または Discussion に明記**し、「単一実行に基づく比較である」という限界として記述する |
| 実施できない場合 | 計算資源・API 制約・モデル退役等で実施できなかった場合は、**「未実施」と §10-3 に記録**し、ばらつきが未評価であることを限界として記載する。**実施できたふりをしない** |

### 7-7. 主解析ランキングの凍結

- **凍結日：2026-11-14（金）。暦日で事前固定する。**
- **凍結対象の同定手段**（**§4-2-1 で選んだ分岐に従う。版を選ばない**。★2026-10-22 PI 確定：**選択 A**。清書時に【選択 B】の項を削除する）
  - **【選択 A：版ログを実装した場合】** **凍結日時点で存在する最新版**——版ログ
    `out/ranking_versions.jsonl` で `created_at` が **2026-11-14T23:59:59+09:00（凍結日の終わり。日本時間）以前**の**最大 `version`**——を凍結する。
    **この締め切りは、下記の技術的遅延があっても動かさない**（★2026-10-22 PI 確定）。
  - **【選択 B：版ログが未実装の場合】** 版ログでは同定できないため、代替として
    **凍結日当日に `out/pipeline_ranking.csv` の SHA-256 とファイル更新時刻（mtime, ISO 8601・UTC）を
    凍結記録に転記し、これを唯一の凍結対象の同定情報とする。**
    転記は凍結日当日に 1 回のみ行い、**以後この 2 値を変更しない。**
    ⚠️ **この代替規則は本文面が新たに定めたものであり、内部ドラフトからの転記ではない**
    （内部 §10-1-1・§10-2 は版ログのみで凍結対象を定義している）。**PI は登録前に採否を判断し、
    採る場合は内部ドラフトにも同じ規則を追記する**（§4-2-1 の warning）。
    **B では「凍結日時点の最新版を凍結した」ことを機械的に示す手段が版ログより弱いことを、
    §4-2 の限界申告 2 に明記する。**
- 🔴 **技術的遅延の規則（類型 II の条件規則。§F-2-1。清書時に削除しない）**：技術的理由
  （インフラ障害・データ取得失敗）で**凍結日に実施する手続き（下記「同日に実施」）**を当日に実施できない場合は、理由を記録したうえで
  **最大 3 営業日**まで遅延を認める。**遅延を認めるのはこれらの手続きだけであり、凍結する版（上記の締め切り）と層クローズ規則の判定は動かさない**（遅延の間にランキングを作り直す余地を残さないため）。**結果・中間出力の見え方を理由とする延期・前倒しは行わない。**
  本文書でいう「**凍結手続きが完了した時点**」とは、これらの手続きのうち最後のものが完了した時点をいう（遅延がなければ凍結日当日）。
  （★2026-10-22 PI 確定。**経緯**：旧文面は「遅延した場合、層の判定時点を遅延後の凍結完了日に読み替える」としていたが、凍結する版は 11-14 以前の版なので、遅延中に完成した層は凍結される版に入らず、読み替えが効く場面がなかった（英訳の担当者が発見）。）
- 同日に実施：**汚染監査（§4-7 の逐語コマンドによる 1 回目）**／**【選択 A の場合のみ】取得マニフェスト
  突合検証**／共起頻度 baseline の PubMed クエリ実行（**1 回のみ・再実行しない**）。
- 🔴 **層クローズ規則（類型 II の条件規則。§F-2-1。清書時に削除しない）**：
  **実装が完了していない層は、当該層のスコアを全遺伝子で 0（寄与なし）として主解析を実行する。**
  **「完成した層だけで組み直す」「層構成を差し替える」ことはしない**（§6-3-1 (4) の粒度凍結）。

> [!important] 🔴 **層クローズ規則の発動条件は「時点」ではなく「成果物の有無」で定義する**
> （**§6-4-1 と同一様式**。§6-4-1 の同名の定義段落も併せて参照する）
> 本節でいう「**層 *l* の実装が完了していない**」とは、**凍結する版（上記の締め切りで決まる版）を統合スクリプト `pipeline/combine_layers.py` が作った時点で**、
> **§6-3-1 (1) の (e) 欄に逐語登録した当該層の per-gene スコア出力ファイルが存在しなかった**ことをいう。
> 統合スクリプトは層ごとに読み込んだファイルの SHA-256（存在しなければ missing）を版ログに記録するので、判定は凍結した版の記録から機械的に一意に決まる。
> **ファイルが存在すれば当該層は寄与し、存在しなければ当該層のスコアを全遺伝子で 0 とする。
> 判定に PI の裁量はない。**
> ⚠️ **なぜ「凍結日時点」と書かないか**（§6-4-1 の同名の警告と同一の理由）：本節は凍結日当日にも
> 汚染監査・共起頻度 baseline の PubMed クエリを実行すると定めている。したがって
> 「**凍結日 2026-11-14 の時点**」とだけ書くと、**同日内のどの時刻で判定するかが定まらず、
> 「凍結日時点ではまだ完了していなかった」「完了していた」と後から言える余地が残る。**
> 成果物の有無で定義すれば機械的に一意に決まる。
> 🔴 **本規則が動かすのは §6-3-1 が定義する証拠層の構成＝介入そのものである。** §6-3-1 は
> 層の追加・削除・分割・統合を禁じ、それを【v2 登録の阻止要件】に格上げしている。
> 発動条件に裁量が残れば、中間出力を見た PI が「その層はまだ完了していない」と宣言して層を
> 実質的に無効化でき、§6-3-1 の禁止が空文化する。

> [!warning] 🔴 **§7-7 は類型 I と類型 II が同居する節である**（§F-2-1）
> **類型 I**（清書時に選ばなかった側を削除する）＝**凍結対象の同定手段の【選択 A】/【選択 B】**。
> **類型 II**（条件文として登録文面に残す）＝**上記の技術的遅延の規則**と**層クローズ規則**。
> **節単位で条件表示を削除してはならない。**

### 7-8. 新規標的ノミネーション（**主成果。ただし探索的**）の出力規則

- **ノミネート集合 = 主解析ランキングのうち `score > 0` かつ上位 100 位以内の全件から、gold 20 標的を除いたもの。**
  **件数は事後に増減させない**（上位 100 位以内の非ゼロが n 件、うち gold が h 件なら必ず n − h 件）。
- **この集合の全件**を `symbol / rank / score / 層別スコア内訳` 付きで論文の表に掲載する。**部分掲載しない。**
- **ノミネート集合は protein-coding gene に限定される。** 非コード RNA・複合体・パスウェイ・
  細胞状態プログラムは評価対象外であり、探索的報告に回す（別表・全件掲載・「主解析のノミネート集合ではない」と明記）。
- **本文で深く議論する標的の選定は、本質的に結果依存であり confirmatory ではない。**
  選定基準を事前に数値で固定するふりをしない。代わりに次を約束する：
  1. **「ノミネート集合 N 件のうち、著者が事後に選んだ M 件について論じている」と件数を明記する。**
  2. 選定理由を各標的について 1 文で記述する（事後の理由でよいが、**書くこと自体を義務とする**）。
  3. **本研究のデータで検証済みであるかのように書かない。**
  4. **上位 100 件のうち「解釈できなかった」「既知文献と整合しない」標的の件数も報告する。**

### 7-9. 欠測・失敗時の扱い（事前固定）

| 事象 | 対処 |
|---|---|
| Open Targets API が不通 | 主解析は凍結 CSV を用いるため影響しない。再取得が必要になった場合は 24 時間間隔で最大 3 日再試行し、リリースが 26.06 でなければ実際のリリース番号を逸脱として記録して続行 |
| 疾患 ID が解決できない | 当該 ID を除外して残りで構築し記録する。**代替 ID の追加・規則の変更はしない** |
| 疼痛側 ID の count が後日閾値を割る | 規則は**固定リリース 26.06 での判定**であり、後日の変動で集合を変えない |
| `score > 0` の候補が k 件未満 | **k は変更しない。** `n_nonzero_ours` を報告し、`n_nonzero_ours < 100` なら (i) recall@100 に構造的上限があること、(ii) 上位 100 位のうち 0 点塊由来の枠数、(iii) 0 点塊由来のヒット件数を Results に明記する |
| gold 標的が universe に不在 | エラー停止。**修正手段は「同一規則での HGNC スナップショット再取得」のみに限定**し、手動での遺伝子の追加・除外は一切行わない |

> 内部ドラフト §2-1・§2-3・§4-6-1・§5-2-1・§6・§6-1・§6-3・§6-5・§7-1・§7-3・§9-2・§9-3・§10-1・§10-2・§11-3 を参照。

---

## 8. Inference criteria（成功の定義）

### 8-1. 判定規則

> [!important] **成功 = 4 本の帰無仮説の同時棄却（交差和集合検定 IUT）**
> - **α = 0.05、すべて片側。**
> - 4 本＝ 対ランダム（超幾何・片側 exact）× {k=50, 100} ＋ 対 Open Targets（McNemar・片側 exact）× {k=50, 100}。
> - **IUT であり全帰無仮説の同時棄却を要求するため、多重比較補正は不要**
>   （family-wise error rate は各検定の α を超えない。むしろ補正は過度に保守的になる）。
> - 片側検定で有意なら `b > c`（recall 差の点推定は自動的に正）となるため、
>   「点推定の優越」を別条件として重ねない。

### 8-2. 「4 本検定した」と数えない（**この段落を登録本文に含める**）

> [!warning] 厳密さの水増しをしない
> **実質的な仮説検定は McNemar の 2 本（k = 50, 100）である。**
> 対ランダムの 2 本は **sanity floor** であり、期待 recall@k ≒ 0.0026〜0.0052 に対する
> 下限確認にすぎない。棄却できない場合は「仮説が支持されなかった」ではなく
> **実装の不具合を疑うべき事象**として扱う。
> **成功判定の条件式は 4 本の同時棄却のまま変更しない**（sanity floor を通らない結果を
> 「成功」と呼ばないため）が、本文・Methods では「実質的な検定は 2 本」と明記する。

### 8-3. 判定に用いないもの（明示）

- 共起頻度 baseline に対する検定（**記述的。ただし Abstract 併記義務あり**）
  - **⚠️ 「判定に用いない」は「主張に影響しない」という意味ではない。** §6-4 の
    **一意な判定規則**（k=50 と k=100 の**両方**で、点推定の優越**かつ** McNemar 片側 exact p<0.05）と
    **条件付き主張規則**（上回らなかった場合は「既存アプローチを上回る」と主張せず
    「Open Targets を上回る」に限定し、「recall@k は文献上の知名度で説明されうる」旨を
    Abstract と Discussion の双方に明記する）が適用される。
  - **この条件付き主張規則は、§8-1 の成功判定を満たした場合でも適用する。
    「成功」と「既存アプローチを上回る」は別の主張である。**
- 出典ブロック置換検定（**必須出力だが判定には用いない**）
- 全感度分析（tie 上下界・13 クラスタ・SLC6A4 除外・出典 14 件）
- 全副次解析（recoverable=yes の 17 標的／no の 2 標的を除く 18 標的。2026-10-22 の再判定）
- ブートストラップ 95%CI（**記述目的のみ**）

### 8-4. 検出不能領域の事前宣言

**b + c ≤ 4（両手法の的中が gold 上で 4 標的以下しか違わない領域）は、本デザインでは
原理的に検出できない。** 非有意だった場合、この可能性を必ず併記する。

> 内部ドラフト §2-2・§6-1・§6-2・§6-4・§6-5 を参照。

---

## 9. Existing data の申告（★登録時点でどこまでデータに触れたか）

> [!important] OSF の "Existing data" 欄には
> **"Registration prior to analysis of the data"** に相当する選択（データは存在するが、
> **結果に関する解析は未実施**）を選ぶ。以下をその根拠として記載する。

> [!danger] ⚠️ **上記の選択は、§9-5 の申告 1（2026-07-03〜07-07 の予備デモ）を踏まえて登録前に再確認する。**
> CELLxGENE ヒト DRG `.h5ad` は**登録前に取得され、gold 標的 4 件を含む遺伝子セットでスコアリングまで実行されている。**
> **2026-10-16 に PI が §9-5 申告 1 ⑥ を「§9-3 に該当する」と確定し、§10-3 に逸脱 1 件として記録した。** 当該 `.h5ad` は
> 主解析入力に用いない。**2026-10-22 には §9-5 申告 2（Open Targets baseline の上位 15 行の目視）も「§9-3 に該当する」と確定し、
> 逸脱は計 2 件となった。**加えて **§9-5 申告 3** のとおり、本番の入力データは登録前に**件数の集計まで**行っている
> （LFC・方向・遺伝子ごとの値は未算出）。主解析ランキング・recall@k・gold との突き合わせはいずれも未実施である。
> **以上を踏まえて、下の選択肢を登録画面で一意に決める。**
> より保守的な選択肢（"Registration prior to **any** human observation of the data" を**選ばない**、
> あるいは "Data collection completed / analysis begun" 相当を選ぶ）を採るか否かを含めて、
> **登録前に一意に決める。** 決定は §11 のチェックリストに記録する。
> **⚠️ 上に挙げた選択肢名は本文面の作成時点の想定であり、OSF フォーム上の実際の文言と
> 一字一句対応しているかは未確認である。** この欄は**機械可読の単一値として永久に残り、
> 登録後は編集できない。** したがって**登録画面で実際の選択肢文言を読んだうえで確定する**
> （→ §11 のチェック項目）。

### 9-1. 現時点の状態（申告）

- **主解析用ランキングは未生成。中間ランキングの生成も 0 回。**
- **gold set に対する recall の算出回数は 0 回**（**自手法・baseline のいずれについても算出して
  いない。ただし baseline の合成スコア上位 15 行の目視については §9-5 の申告 2 を参照**）。
- **中間ランキング中の gold 標的の順位を目視した回数も 0 回。**
- 🔴 **ただし、単一細胞データに対する予備解析は 2026-07-03〜07-07 に 1 回実施済である**
  （**gold 標的 4 件を含む遺伝子セットで疼痛側データにスコアを付与した**）。
  **上記 3 項目とは別の行為であるため、§9-5 の申告 1 に全項目を記載する。必ず併せて読むこと。**
- 🔴 **また、baseline 凍結時に合成スコア上位 15 行を表示し、gold 標的 4 件が含まれることを
  目視している。§9-5 の申告 2 に全項目を記載する。申告 1 とあわせて必ず読むこと。**

### 9-2. 登録前に**実施してよい**と定めた行為（＝**構造**の知識の獲得）

- 公開データセットのダウンロードと保管
- **破損・完全性チェック**（ファイルサイズ、チェックサム、細胞数・遺伝子数、`obs` 列一覧、
  batch key の存在、欠損の有無）
- ライセンス・利用条件・引用要件の確認
- **Open Targets のスコア取得と非ゼロ件数の集計**（baseline の構造的性質を知るため。
  **gold との突き合わせは含まない**）
- HGNC からの universe 取得と件数確認
- **gold set の構成確定**（原典照合・クラスタ定義・列の形式統一）
- deny-list の識別子照合と、汚染監査スクリプトの試行

> [!warning] **2026-07-03〜07-07 の単一細胞予備デモは、上記の許容行為の範囲を超えている。**
> scVI 統合・Leiden クラスタリングまでは「構造の知識」だが、**gold 標的 4 件を含む遺伝子セットでの
> `score_genes` によるスコアリングと、そのスコアの UMAP 上の分布の目視**は、上記リストの
> いずれにも該当しない。**§9-5 の申告 1 に全項目を記載した。** §9-2 のリストを事後に広げて
> 「許容されていた」と書き換えることはしない。

### 9-3. 登録前に**禁止**した行為（＝**結果**の知識の獲得）

> [!danger] 以下は 1 回でも実施したら事前登録が毀損される
> - **recall@k の計算（1 回でも不可）**
> - **パイプラインを走らせた候補ランキングの生成**（部分的・試行的なものを含む）
> - **cross-tissue の方向一致の確認**
> - **gold と baseline の突き合わせ**（OT スコアの高低で gold 標的を眺める行為を含む）
> - **中間ランキング中の gold 標的の順位を参照する行為（目視・検索・ソートを含む）**
> - **凍結タイミングを、中間出力の見え方を理由に前倒し・延期する行為**
>
> 誤って実施した場合は、**隠さず逸脱として記録**し、何を見たか・それが以後の判断にどう
> 影響しうるかを記述する。

### 9-4. アクセス済みデータの一覧（**2026-10-16 更新**。登録時に再更新する）

| データ | 状況 | 観察した内容（**原則として構造情報。例外は §9-5 に申告する**） |
|---|---|---|
| Open Targets Platform（GraphQL API） | **アクセス済** | `dataVersion 26.06` / `apiVersion 26.6.3`、疾患 ID の解決可否と `associatedTargets.count`。凍結 CSV は全 6,406 行・非ゼロ 260。<br>🔴 **⚠️ 加えて、凍結時に合成スコア上位 15 行を表示し、gold 標的 4 件（OPRM1 / OPRK1 / SLC6A4 / GRIN2B）が含まれることを目視した。§9-5 の申告 2 に全件申告する。構造情報にとどまらない。** |
| HGNC（`rest.genenames.org`） | **アクセス済** | protein-coding gene の `numFound = 19,299`（2026-08-11）。**遺伝子リスト本体は未ファイル化** |
| PubMed / Europe PMC / CrossRef | **アクセス済** | deny-list 18 文献 53 識別子の照合、`recoverable_outside_denylist` の判定に用いた検索 |
| 公開 scRNA-seq（発現層 scVI 用）— **CELLxGENE ヒト DRG `.h5ad`** | 🔴 **取得済・解析済（取得 2026-07-03／統合・スコアリング 2026-07-06〜07-07）。§9-5 申告 1 に全件申告する** | scVI 統合後の UMAP／`donor_id`（6 ドナー）／**Leiden 14 クラスタ**／マーカーによる `cell_type` 注釈／**神経炎症シグネチャ 12 遺伝子の `score_genes` スコアの UMAP 上の分布**。**構造情報にとどまらない**（→ §9-5 で判断を明示） |
| 公開 scRNA-seq — **上記以外**（GSE59739 / GSE103892 / GSE103840 / Tavares-Ferreira 処理済版） | **未取得**。**発現層には用いない**（いずれも健常個体のアトラスで、損傷と対照の比較が無く、LFC を算出できないため。2026-10-02 の層設計で決定） | — |
| **公開 snRNA-seq（疼痛側・GSE154659）** | **取得済（2026-10-09）**。L3 の (d) を記入するために実測した | 核数 141,093・遺伝子数 25,105／条件×時点ごとの反復数・核数／性別ごとの核数（female 6,430 は 4 試料に混在）／擬似バルク後の**検出遺伝子数**（しきい値 4 通り。主解析の試料集合では 17,046）。**→ §9-5 申告 3** |
| **公開 snRNA-seq（精神側・GSE144136）** | **取得済（2026-10-09）**。同上 | 核数 78,886・遺伝子数 30,062／細胞名に含まれる識別子（バッチ B1〜B6 × Control / Suicide）／series matrix の GSM 34 件（MDD 17・対照 17・全例男性）／擬似バルク後の**検出遺伝子数**（23,714）。**→ §9-5 申告 3** |
| **HCOP ヒト–マウス オーソログ** | **取得済（2026-10-09）** | 全ペア 66,790・1 対 1 ペア 12,953・支持データベース数の分布／**多対多の例 5 件**（OR9A2・LRP1・HOOK1・H2AB3・ANKRD19P。HCOP の対応表から表示したもので、発現データではない）／L3 の (d) ＝ 8,612。**→ §9-5 申告 3** |
| **NCBI `gene2pubmed`**（共起頻度 baseline 用） | **取得済（2026-10-22）**。完全性の検査のため行数を数えた | `gene2pubmed.gz`（NCBI。サーバー側の更新 2026-10-20 05:50:03 GMT／**取得 2026-10-22T01:29:39Z**／289,628,289 bytes／全 83,847,730 行・ヒト〔tax_id 9606〕3,348,219 行／SHA-256 `dc2c87692f6dd92261192286d3c10b943ee04b5fae676e94b1c318f1dc94c4a7`／gzip の完全性検査 OK）。**遺伝子ごとの件数・PubMed クエリの結果は一切計算していない**（クエリは凍結日に 1 回だけ実行する） |
| **Europe PMC（recoverable の再判定）** | **検索済（2026-10-22）** | 正解 20 標的それぞれの検索式のヒット件数と、遮断リストを除いた上位の候補の題名・抄録（§6-2・補遺 `補遺_recoverable判定記録.md`）。**自手法・baseline のランキングとは無関係で、gold と baseline の突き合わせではない** |
| **Reactome 第 97 版／UniProt 2026_03／HGNC complete set** | **取得済（2026-10-16）**。L2 の評価可能範囲を記入するために集計した | 母集団内で Reactome に収載 11,327・UniProt で相互作用の相手が 1 つ以上 12,713・和集合 15,786／相互作用の相手数の分布（中央値 5・最大 792）。**MAGMA を実行していないためアンカーは未算出であり、遺伝子ごとの L2 スコアは一切計算していない** |
| **公開 GWAS（L2 のアンカー用：Johnston 2019 / Howard 2019 23andMe 除外版）** | **取得済（2026-10-16）**。配布元のチェックサム・サイズと照合 | 説明書（ReadMe・PDF）・利用条件・列の名前・**先頭 1 行**・行数（SNP 数）・染色体の値の一覧。**遺伝子単位の検定は行っておらず、アンカーは未算出。遺伝子ごとの値は一切計算・表示していない** |
| PubMed / PMC OA コーパスのスナップショット取得 | **未実施（登録時に更新）** | — |
| NCBI `gene2pubmed`（共起頻度 baseline） | **未実施（登録時に更新）** | — |

### 9-5. **既に観察してしまった部分情報の自主申告**（隠さない）

> [!danger] **申告 1：単一細胞予備デモ（2026-07-03〜07-07 実施）— gold 標的 4 件を含む遺伝子セットで
> 疼痛側データにスコアを付与済である。**
> 採択申請時の実行可能性を示すため、**登録の約 2 か月前に予備デモを完走している。**
> 以下は `Project/研究費/Claude Science/実装チェックリスト_単一細胞予備デモ・公開データ整備.md`
> （WS-D1）、`Project/研究費/Claude Science/demo/` 配下のスクリプト、および成果物
> `umap_scvi_integrated.png` の実測に基づく（**推測で書いていない**）。
>
> | 項目 | 内容 |
> |---|---|
> | **① 実施日**（**実行ログを保存していないため、成果物とスクリプトのファイル更新時刻から同定した**） | **データ取得：2026-07-03**（`demo/fetch_data.py`、更新時刻 2026-07-03 22:04:52）。**scVI 統合〜`score_genes` によるスコアリングと UMAP 図の生成：2026-07-06〜07-07**（`demo/geo_to_h5ad.py` 2026-07-06 20:48:53／成果物 `demo/out/figures/umap_scvi_integrated.png` の最終更新 **2026-07-06 13:47:06**／`NEUROINFLAMMATION_SIGNATURE` と `sc.tl.score_genes` を含む版の `demo/scvi_demo.py` の最終更新 **2026-07-06 22:43:18**／同成果物 PNG が vault 上に置かれた時刻 **2026-07-07 10:06:08**（＝当該 PNG の **NTFS 作成時刻（CreationTime）**。同 PNG の**最終更新時刻は 07-06 13:47:06 のまま**である。参考：`demo/out/figures/`ディレクトリの作成時刻も同一の 10:06:08、同ディレクトリの最終更新時刻は 10:06:10。2026-08-31 実測）／WS-D1 のチェックが入った `実装チェックリスト_….md` の実ファイル最終更新 **2026-07-07 10:07:50**）。**すべて 2026-08-31 に実測した値である。**<br>⚠️ **注記 1**：本文面 R2 まで「実施日 2026-07-03」と記載していたが、**これは誤りであった。** 2026-07-03 は当該チェックリストの frontmatter `creation date` / `modification date` の値、および WS-D2（データセット識別子の WebFetch 照合）の実施日であって、**予備デモの実行日ではない。** 当該 frontmatter の日付は**実ファイルの最終更新時刻 2026-07-07 10:07:50 と食い違っており更新漏れである**（2026-08-31 実測）。<br>⚠️ **注記 2**：成果物 PNG の最終更新（07-06 13:47）は、`score_genes` を含む版のスクリプトの最終更新（07-06 22:43）**より前**である。すなわち**図を生成した版と、現在ディスク上にあるスクリプトは同一とは限らない。実行ログを保存していないため、図を生成した正確なリビジョンは特定できない。** この不確実性を隠さず記載する |
> | **② データセット** | **Single-nucleus transcriptomic analysis of human dorsal root ganglion neurons**（CELLxGENE Discover）。collection: `https://cellxgene.cziscience.com/collections/741abcf7-af4b-425d-88db-7e0b0d845719` ／ **PMC8626086** ／ ヒト DRG snRNA-seq・**6 ドナー**（`donor_id`）。<br>**★2026-10-16 に出所を一次情報で確認**：CELLxGENE curation API によれば、本コレクションは **Nguyen ら *eLife* 2021（DOI `10.7554/eLife.71752`）**、生データは **GEO GSE168243**（NIDCR/NIH・健常ドナー 6 人〔女性 5・男性 1、34〜55 歳〕・1,837 細胞）。<br>**本番の発現層の入力（GSE154659・GSE144136）とは重ならない**：①**試料（GSM）の重なりは 0 件**（GSE168243 の 6 件 × GSE154659 の 78 件 × GSE144136 の 34 件で総当たり。いずれも SuperSeries 関係なし） ②**種が違う**（GSE154659 はマウス） ③**組織が違う**（GSE144136 は前頭前野） ④**ドナーの性が違う**（GSE144136 は 34 例全例男性のため、女性 5 人は同一人物ではありえない。残る男性 1 人も DRG と前頭前野で組織・提供機関〔NIDCR/NIH と McGill〕・国が異なり、同一人物である経路は無い） ⑤**本番データのファイルは登録前の夏に一度も取得していない**（WS・端末・WSL を探索し、GSE154659・GSE144136 のファイルは 2026-10-09 取得のもののみ） |
> | **③ 実行した処理** | `demo/scvi_demo.py` により：scVI 統合（`--batch-key donor_id --use-raw --symbol-col feature_name --max-epochs 200`）→ 近傍グラフ・**Leiden クラスタリング（14 クラスタ）** → マーカー由来スコアによる `cell_type` 注釈 → **`sc.tl.score_genes` による神経炎症シグネチャのスコアリング**（`neuroinflammation_score`）→ UMAP 図の保存 |
> | **④ スコアに用いた遺伝子リスト（全件）** | **TNF, IL6, IL1B, TLR4, NFKB1, P2RX7, CCL2, TSPO, AIF1, CX3CR1, C1QA, C1QB**（12 遺伝子）。このうち **gold 20 標的に該当するのは TNF・IL6・IL1B・P2RX7 の 4 件**である。加えて **CCL2 は gold 標的 CCR2 のリガンド**であり、無関係ではない |
> | **⑤ 観察した内容** | 構造情報（細胞数・`obs` 列・バッチ列の水準数・UMAP 上のバッチ混ざり・クラスタ数 14・`cell_type` の分布）に加えて、**`neuroinflammation_score` を色付けした UMAP を目視した**（成果物 `umap_scvi_integrated.png` は `donor_id` / `leiden` / `cell_type` / `neuroinflammation_score` の 4 面で構成される）。すなわち**シグネチャスコアの細胞集団間の高低は目視している。** 一方、**gold 標的の個別遺伝子ごとの順位・重み・寄与は算出しておらず、recall@k に相当する量は一切算出していない** |
> | **⑥ §9-3 の禁止事項に該当するか（PI 判断）** | **★2026-10-16 PI 確定：該当する（判断 B）。** §9-3 が禁ずる「cross-tissue の方向一致の確認」には、本デモの時点では精神側データを一度も取得・解析していないため文言上は当たらない（★2026-10-22 時点を明記。精神側 GSE144136 の取得は 10-09）。しかし**gold 標的 4 件を含むシグネチャが疼痛側 DRG のどの細胞集団で高いかを PI が知っている**ことは事実であり、この知識は発現層の設計に影響しうる位置にある。**境界事例を有利な側に解釈せず、該当として扱う** |
>
> **判断 B の帰結（2026-10-16 確定・反映済み）**：
>
> 1. **§10-3 に逸脱として記録した**（何を見たかは上の①〜⑤のとおり。以後の判断への影響の経路は §6-3-1 (3) の第 4 項で申告する）。
> 2. **当該 `.h5ad` は発現層の主解析入力に用いない**（判断 B の (2)。(3) の「用いたうえで Abstract に明記する」は採らない）。
>    なお発現層の入力は 2026-10-02 の層設計で既に **GSE154659（マウス DRG・神経損傷モデル）と GSE144136（ヒト前頭前野）**に決まっていた。
>    夏に候補とした疼痛側 5 件（当該 `.h5ad`・GSE59739・GSE103892・GSE103840・Tavares-Ferreira 処理済版）は
>    **いずれも健常個体のアトラスで損傷と対照の比較が無く、LFC を算出できない**ため、もともと発現層の入力になりえない。
>    **したがって本判断によって主解析の入力は変わらない。**
> 3. 当該 `.h5ad`（GEO GSE168243）は本番の入力と**試料・種・組織・ドナーのいずれも重ならない**（② の確認結果）。
>
> ⑥ に連動する箇所（§4-4 の Descalzi 行／§5-2 のデータ源表と種の callout／§6-3-1／§9 冒頭の Existing data の callout／
> §10-3）は **2026-10-16 にすべて反映した**。§9-4 の CELLxGENE 行は申告としてそのまま残す。
>
> - **この予備デモの成果物（`umap_scvi_integrated.png`・`demo/scvi_demo.py`）はリポジトリの `demo/` に置いており（登録時点のコミットに含まれる。★2026-10-22 PI 確定で repo に収載）、GitHub 公開時に
>   第三者が閲覧できる。** したがって**登録文面に書かないという選択肢は取らない。**
> - 🔴 **同じ理由で、上記①の日付は第三者がファイルのタイムスタンプと突き合わせて検証できる。**
>   したがって①には**実測値のみ**を書き、根拠（何のタイムスタンプか）を併記する。
> - **予備デモの観察内容を層設計・weight に用いていないことの申告は、§6-3-1 (3) の第 4 項として
>   独立に義務づけた**（本項の申告だけでは、その経路は塞がれない）。
> - **§6-3-1 の発現層でこの `.h5ad` を用いる場合は、層の (b) 欄に「登録前に解析済（§9-5）」と
>   明記する**（§6-3-1 の danger callout）。
> - **⚠️ 本項は §9-1 の「主解析用ランキングは未生成・recall 算出 0 回・gold 順位の目視 0 回」と
>   矛盾しない**（本デモはランキングを生成しておらず、gold_set.csv も参照していない）。

> [!warning] **申告 3：発現層・経路層の入力データを、非ゼロ見込み (d) を記入するために登録前に集計した（2026-10-09・10-16）**
> §6-3-1 は各層の「スコアが非ゼロになる遺伝子数の見込み」を**登録前に**記入することを求めており、
> その値は入力データを取得して数えなければ得られない。そのため次を行った（§9-4 の該当行）。
>
> | | 内容 |
> |---|---|
> | **行ったこと** | GSE154659・GSE144136・HCOP・Reactome・UniProt・HGNC の取得、破損チェック、SHA-256 記録／核数・遺伝子数・試料構造（条件・時点・反復・バッチ・性別）の集計／試料ごとに全核を合算した擬似バルク行列の作成と、**しきい値を通過した遺伝子の件数**の集計／オーソログ対応・Reactome 収載・相互作用の有無による**件数**の集計 |
> | **表示したもの** | 上記の**件数**と試料構造の表のみ。遺伝子名として表示したのは、HCOP の多対多の例 5 件（OR9A2・LRP1・HOOK1・H2AB3・ANKRD19P。**オーソログ対応表の内容であり発現データではない**）と、細胞名の先頭 3 件（バーコード） |
> | **行っていないこと** | **log fold-change・差分発現の統計量・発現の向きは一度も計算していない**（L3 の差分手法は未確定であり、計算する手段がまだ無い）。**遺伝子ごとの発現量・検出の有無を表示していない。GWAS は 2026-10-16 に取得したが MAGMA は実行しておらず、アンカー・遺伝子ごとの L2 スコアは未算出。`gold_set.csv` は開いていない** |
>
> - **§9-3 の 6 項目との関係**：recall@k の計算・ランキングの生成・**cross-tissue の方向一致の確認**・gold と baseline の
>   突き合わせ・gold 標的の順位の参照・凍結時期の操作の**いずれも行っていない**。とくに方向一致は、両側の LFC を
>   計算していないため原理的に確認できていない。**★2026-10-16 PI 確定：§9-3 に該当しない**（したがって §10-3 の逸脱には数えない）。
> - **★2026-10-21 追記（PI 承認）**：文献層のコーパスの検索式を決めるため、Europe PMC で**検索式のヒット件数だけ**を数えた（2026-10-21T11:50:13Z に案の検索式で 693 件、片頭痛・頭痛を足した確定版で 2026-10-21T11:57:48Z に 1,004 件。途中段階の件数を含む）。**論文名・抄録・識別子は取得していない。** 件数は決定ログ §2026-10-21「コーパスの作り方」。
> - **§9-2 との関係**：§9-2 が許容する「細胞数・遺伝子数」の集計を、**しきい値通過後の遺伝子数**にまで広げた点で、
>   §9-2 の文言をわずかに超える。§9-2 を事後に広げて「許容されていた」とは書かず、ここに申告する。

> [!warning] **申告 2**：baseline 凍結時に、確認のため合成スコア**上位 15 行**を表示した。
> その中に gold 標的が含まれていること（**OPRM1 / OPRK1 / SLC6A4 / GRIN2B**）を**目視した。**
> - これは **baseline 側の順位に関する部分的情報**であり、**自手法の性能（recall@k）については
>   何も観察していない。**
> - 🔴 **§9-2 が許容するのはスコア取得と非ゼロ件数の集計までであり、上位 15 行に含まれる
>   gold 標的を目視した行為は §9-2 の許容範囲外である。** §9-2 の当該項目は
>   「Open Targets のスコア取得と非ゼロ件数の集計（baseline の構造的性質を知るため。
>   **gold との突き合わせは含まない**）」と、gold 突合を**明示的に除外**している。
>   したがって「**登録前の OT スコア取得は §9-2 で許容されていた**」を本目視の弁明に用いることは
>   できない。`n_nonzero` の実測が全標的の合成スコア計算を必然的に伴うことは事実であるが、
>   それが正当化するのはスコアの**計算**であって、上位行に並んだ gold 標的の**目視**ではない。
>   **この訂正は下記 ⑥ の判断 A / B のどちらを採っても必要である。**
> - **本目視は、主要評価指標（held-out 正例に対する recall@k）と k = 50 / 100 を事前に固定した後に行った**
>   （★2026-10-22 記録で確認・PI 確定）。recall@k を主要評価指標とし k = 50 / 100 とすることは、本研究の採択申請書
>   （2026-07-07・07-08 の版。Claude Science Cohort へ提出）に既に記載している。本目視は Open Targets baseline の取得・凍結
>   （`retrieved_at_utc` 2026-08-11T03:22:43Z＝日本時間 12:22:43、凍結のコミット `baa311b` 12:25）の際に行ったが、
>   公開予定のリポジトリの履歴では、それより前に、評価ハーネスと解析計画の初版（`f9f25a4`・同日 09:52。k = 50 / 100 を含む）、
>   検出力の見込みの表（`96f3f57`・10:26。Open Targets の recall を 0.20 / 0.30 と仮定する 5 シナリオ）、検定の種類・有意水準・
>   成功の定義（`4ec9291`・12:15。片側の正確検定・α = 0.05・McNemar・4 本すべての棄却）が既にコミットされている。
>   本目視の後の同日 13:27（`d081464`）に、並置の置換検定の p 値を乱数による近似（モンテカルロ）から全数列挙による厳密計算に改めた。
>   これは計算精度の変更であり、k・指標・検定の種類・成功の定義は変えていない。（コミットの時刻は作成者が設定できる値であるため、
>   申請書の提出記録と合わせて示す。）
> - **隠さず申告する。** この目視（2026-08-11）以後、凍結 CSV と gold set を突き合わせる行為（＝ baseline の
>   recall@k の算出）は行っておらず、停止規則が定める主解析実行まで**一切行わない。**（★2026-10-22「以後」の起点を明記）
> - **⑥ §9-3 の禁止事項に該当するか（PI 判断）**：**★2026-10-22 PI 確定：該当する（判断 B）。**
>   本目視は、§9-3 の 4 番目「gold と baseline の突き合わせ（OT スコアの高低で gold 標的を眺める行為を含む）」の逐語の定義に当たる。
>   Open Targets の合成スコアの高い順に並んだ上位 15 行に、gold 標的が含まれることを目で確かめたからである。§9-2 は Open Targets の
>   スコア取得と非ゼロ件数の集計を許すが、gold との突き合わせを明示的に除いているため、本目視の弁明には用いない。申告 1 と同じく、
>   境界の事例を有利な側に解釈せず、該当として扱う。
>
> **判断 B の帰結（2026-10-22 確定・反映済み）**：
>
> 1. **§10-3 に逸脱として記録した**（登録時点の逸脱は 2 件）。何を見たか——合成スコア上位 15 行を表示したこと、そこに gold 標的 4 件が
>    含まれること、個々の順位は記録していないこと——と、以後の判断への影響の経路は §10-3 に書いた。
> 2. **Methods に次の 1 文を書く**：「主要評価指標（recall@k、k = 50 / 100）を事前に固定した後の 2026-08-11 に、Open Targets baseline の
>    合成スコア上位 15 件に held-out 正例 4 件が含まれることを目視した（事前登録 §9-5 申告 2）。」
>
> 経緯：判断の文面は 2026-10-22 に Claude Code が起草し、PI が判断 B を選んだ。判断 A（該当しない）は、「OT スコアの高低で gold 標的を眺める
> 行為」に当たらない理由を文面から立てられず、申告 1 を判断 B とした方針とも揃わないため採らなかった。前後関係は推測ではなく、
> 申請書の版と公開予定のリポジトリの履歴で確認した（調べる途中で「検出力の想定は 2026-10-02 に初めて現れる」と一度誤って報告したが、
> 検索した文字列の書式違いによる誤りで、正しくは目視前の 10:26 の版にある）。

### 9-6. なぜこの線引きを置くか

**事前登録を毀損するのは「構造の知識」ではなく「結果の知識」である。**
データの実在・形式・規模を確認せずに書いた計画は実行可能性が担保されず、
「そのデータには batch key が無かった」「その疾患 ID は標的を返さなかった」という理由で
登録後に大量の逸脱を生む。逸脱が多い事前登録は事前登録として機能しない。
したがって本研究は **§9-2 を積極的に実施したうえで登録し、§9-3 を厳格に禁じる。**

> 内部ドラフト §5-2-2（凍結時の観察申告）・§11-1・§11-4・§11-7 を参照。

---

## 10. Other

### 10-1. 凍結ファイルと SHA-256（**内部ドラフト §8 および `eval/README.md` から転記。手で作らない**）

> [!warning] **下表は 2026-08-31 時点の実測値である。登録時のハッシュではない。**
> - 2026-08-31 に vault 上の実ファイルで再計算し、下表の 9 件すべてが**内部ドラフト §8 の記載と
>   一致することを確認した**（実測）。
> - **ただし `eval/README.md` に記載されているハッシュは 8 件であり、
>   `frozen/opentargets_baseline_26.06_meta.json` の行が無い**（2026-08-31 実測）。
>   したがって「§8 と README の**両方**と一致」という表現は、この 1 件について不正確である。
>   → **登録前に README 側へ当該 1 行を追加**して両者を一致させる。
> - 🔴 **`eval/validate_ranking.py` のハッシュ `3b7beb82…` は、登録時には必ず古い値になる。**
>   §6-3 の callout に開示した既知欠陥 (a)(b) を解消する改修 **R11(i)(ii)** が
>   登録前実施の前提（未確定 #14・#16）であるためである。
> - **したがって下表は、R11・R14 実施後に再計算して登録する。**

| ファイル | 役割 | SHA-256 |
|---|---|---|
| `eval/gold_set.csv` | held-out 正例 20 標的（封印） | `06adf91b3e35c017fb9675ad80a7b3cd5745bdc440141c36d0e153711f15beb5` |
| `eval/recall_at_k.py` | 指標・検定・provenance。★2026-10-22 改訂：③⑤⑥ の部分集合ごとの recall・McNemar・置換検定と `--recoverable`（主解析の計算は不変） | `197f470253051603a5fab1dea2fceca403cb6475596e630cbf471aed7e531a17` |
| `eval/opentargets_baseline.py` | baseline 構築 | `130d5bb2b0cf0437996a4eb7ece288818b9efd76825fce5f5f9e81d2c2ac83f5` |
| `eval/validate_ranking.py` | ID 正規化・契約チェック | `553036e773b489f9b30f953e3a376966ee69a8d03a2987da56391fa06027a51a` |
| `eval/denylist_gold_sources.txt` | 根拠文献の遮断リスト（18 文献 / 53 識別子） | `7f4751dcc6c65e2b6492894989b4556747b78a0410aa2cf8abce62c7569423f1` |
| `eval/audit_gold_contamination.py` | 汚染監査。★2026-10-22 改訂：別名の取得元を事実どおりに記録（検索語は不変） | `63e2d2983d16702cc944839910380ef5aa26f53920c3d1f3d5a1b8d193e3f978` |
| `eval/check_registered_hashes.py` | 登録当日の検査：repo のコード・記録ファイルの SHA-256 が登録文に載っているかの照合 | `c00b60be80b82854320f507808c32b62ba752ef3042fc78a6a00b96198499fbf` |
| `eval/verify_manifest_vs_denylist.py` | 取得マニフェスト × deny-list の突合検証。**【§2-3 の選択 B の場合】取得マニフェストが未実装のため、本研究では実行しない**（出力を生む対象が存在しない凍結コードである旨を注記して残す） | `e3a757a1dbb536b15ab590c3ff080057a4f29bce08c25958fc428a9f5b7736d5` |
| `eval/frozen/opentargets_baseline_26.06.csv` | **凍結済 OT baseline 実体**（6,406 行 / 非ゼロ 260） | `8ce95928ca0ad2370f4b9aa274fe07971fcf0db38a18747552735bfc97044a40` |
| `eval/frozen/opentargets_baseline_26.06_meta.json` | 凍結時のリリース情報・疼痛 ID 採否監査・統計 | `723f697792645013f89aa70c1886aba0df42e7573153b7fbc22764a79cbaae71` |

> [!danger] **改行コードは LF に固定**（`.gitattributes` に `* text=auto eol=lf`）。
> Git for Windows の既定（`core.autocrlf=true`）は checkout 時に LF→CRLF 変換を行うため、
> 同じコミットでもプラットフォームによって SHA-256 が変わり、**改変とは無関係な理由で
> 照合が失敗する。** v1.7 で全ファイルを LF に正規化し、上表を LF 版に更新済み
> （内容不変。**改行コードのみの正規化であり、データの追加・削除・改変はしていない**）。

**🔴 登録時にハッシュを「差し替える」もの（改修により値が必ず変わる）**：
`eval/validate_ranking.py`（**R11(i)(ii)**：例外表からの自己写像キー `IL6R` の除去／
大小文字検査の廃止と universe 公式シンボルとの厳密照合への置換／一般別名表の一律適用）。
**あわせて出力仕様が変わるコード（`eval/recall_at_k.py` 等、改修 R1〜R12 の対象）についても、
改修を行った場合は登録直前に再計算して差し替える。**
🔴 **`eval/audit_gold_contamination.py` も差し替え対象に明示的に含める。** 同スクリプトは
R1〜R12 ではなく **R13** の対象であるため上の一文だけでは拾われないが、`KNOWN_ALIASES` を
AST 抽出して検索語を組み立てる以上、**#14／R11 による例外表の縮小で出力（検索語数）が変わる。**
**§4-7 の検索語欄の実測値と本表のハッシュは、#17 の登録直前再実行と同一のリビジョンで揃える。**
**改修後は `eval/README.md` の実行コマンド例（`--fix-case` 廃止）も同時に更新する。**
🔴 **#20（`gold_set.csv` の FKBP5 行の `source_id` をどちらを正とするか）の判断で CSV を変更した
場合は、本表の `eval/gold_set.csv` 行も差し替える**（→ §0 #4「v2 登録直前に再計算して確定値と
する」。**差し替え対象の列挙が本節の中で 2 系統に分かれないよう、ここに明記する**）。

> [!danger] **R14（universe 全件スモークテスト）の通過を v2 登録の阻止要件とする（未確定 #16）。**
> §6-3 の callout に開示したとおり、**現行の凍結 `validate_ranking.py` は仕様どおりの
> universe 全件ランキングを構造上必ず ERROR にする。** これまでの動作確認は合成（ダミー）
> 小データに限られており、**universe 全件での通し確認が一度も行われていない。**
> 未通過のまま登録すると、**§7-6 が 1 回しか認めない主解析実行の場面で初めて表面化**し、
> 「事前登録した必須出力が凍結コードから出せない」という状態を登録直後に招く。

**未作成のため登録時にハッシュを追加するもの（未確定 #3・#5・#7・#14・#15・#16）**
——**⚠️ 各項目の「実装するか否か」は下記の分岐に従う。実装しないものはこのリストから削除する
（存在しないファイルのハッシュを「登録時に追加する」と約束しない）**：

| ファイル | 未確定 | 条件 |
|---|---|---|
| `eval/universe_protein_coding.txt` ＋ `eval/universe_alias_provenance.json` | #3 | **2026-10-02 作成。** SHA-256 順に `72a5709e586e4558d1968a58497d2295c1a4090640975eb9888a82e8b1af51c5`・`508a97f9d4d629c0210c49dd0293b433dabee2d5cc2c31c7d7df86251c86f367`（HGNC 取得来歴） |
| `eval/hgnc_alias_map.tsv` ＋ `eval/build_hgnc_alias_map.py` | #14 | **無条件**（§0 で阻止要件に格上げ）。SHA-256 順に `66925c6a46a663770c16b3b7b9a7dcbb2b339650538f28dda5c53bab9962e6f5`・`481da96714ffc1d58d50f951d975dd6f31c2814f54e82aa3462c9c9e5ae3a436`（2026-10-22 に現物と一致を確認。内部 §8 と同じ値） |
| `eval/test_smoke_full_universe.py` | #16 | **★2026-10-09 作成・10/10 PASS（端末・WS）。** SHA-256 `6c56abb16b392686688373caefd9ba30ee1958e1b6a5ef43d81ee1999a7a62b7`。**合成 gold を用い `gold_set.csv` を読まない**（§7-6 の計数対象外） |
| `eval/pubmed_cooccurrence_baseline.py` | #7 | 🔴 **類型 II の条件規則（§F-2-1）。この行は清書時に削除せず、条件文として登録文面に残す。** 登録時点で実装済であれば登録時にハッシュを追加する。登録時点で未実装の場合は、**凍結日 2026-11-14 までに実装・実行できたときに凍結記録へハッシュを記載**し、**できなかったときは §6-4-1 の保守分岐が発動して本ファイルは存在しない**（ハッシュは生じない） |
| `eval/pubmed_cooccurrence_baseline.py`（★2026-10-22 実装済み）・`eval/test_cooccurrence_baseline.py` | #7 | SHA-256 順に `86d773b5773a09e5f555a21c25582ac6576863b5bfc89805d90fe39bcc0496eb`・`19071dd82dca9f963816dc2128cde6976482d95b036016c402f17e222598550e`（模擬の PubMed で 9/9）。入力 `gene2pubmed.gz` の SHA-256 `dc2c87692f6dd92261192286d3c10b943ee04b5fae676e94b1c318f1dc94c4a7`（2026-10-22 取得）。**クエリの結果 `out/cooccurrence_query_pmids.txt` とランキングの SHA-256 は凍結日に凍結記録へ書く** |
| `eval/recoverable_search.py`・`eval/test_recall_subsets.py` | #18 | SHA-256 順に `9408893a8af29c000bf28d8e6cc0810f143ba0bbc7d46573986494cbe33f6dec`・`2d1767116127cced014ec7f3f409514f7656f3d011ecbecab9b45e81dc362276`（部分集合の検定のテスト 5/5） |
| `preregistration/recoverable_targets.tsv`・`recoverable_search_log.jsonl`・`recoverable_judgments_20261022.tsv` | #18 | SHA-256 順に `d51ff941233aaca9b33959764520daea588d8010ff1f76fbd34acb12f70ccbdb`・`0267e20ad9f13191ad545b225c44a4e5752c6a5974fb26969a0bef9c3dc87aa7`・`7449080140be14cebf18d9c42fb4e76b0ed038a21aca58bf58ba7ee05948c2ec`。**正解標的の名前を含むため、公開時期 A により登録時は SHA-256 だけを載せる**。補遺 `補遺_recoverable判定記録.md`（2026-10-22 PI 確定版）の SHA-256 `8bf4b34e214750ef4b58e2dcc7a1e8ce61d9f41291ae3d9db69dcf32154e3536`（登録時に現物と再照合する） |
| `eval/test_denylist_blocking.py` | #5 | **★2026-10-02：#5=A で確定し作成・7/7 PASS**（2026-10-09 の `denylist_filter.py` 修正後も 7/7 を再確認）。SHA-256 `b9473040e04b73b9a71e5949a36b330dcc81266a272fccfb2a2c4c350ed0920d` |
| `eval/denylist_filter.py`（遮断モジュール本体） | #5 | **★2026-10-02 作成／2026-10-09 修正。** 項目1〜3・5 を実装。SHA-256 `39061becd90d0ddc6b10a1bc6b410c13a7ea07a67ce6f578f721ee8bd86d028e`（`normalize()` が prefix 除去後の先頭空白を残す穴を登録前に塞いだ。照合が厳しくなる方向のみの変更） |
| `pipeline/retrieval_gate.py`（証拠コーパスへの唯一の入口） | #5 | **★2026-10-09 作成／2026-10-21 版 1.1。** 通過レコードへの証印・`assert_gated()`・fail closed。SHA-256 `5d242a6bbcb8b802d6d3ae96fa8a0d0c28001be6d55f2861b8206d1d099bb83e`（1.1：件数表示をログから数えた累計に／全文取得段で記録の全識別子を照合／`verify-corpus` が全レコードを遮断リストと照合し直す。照合が厳しくなる方向のみの変更） |
| `pipeline/test_retrieval_gate.py` | #5 | **★2026-10-09 作成・17/17 PASS**（ネットワーク不要）。SHA-256 `cd76a2e7b07daaa765dfe56f842dd1a5e5fe8fecdae142cd506d55caa47e0fbc` |
| `pipeline/SKILL.md`（Claude Science に読ませる取得規約） | #5 | **★2026-10-21 確定。** SHA-256 `4fd1f0ae881680e3a5105e6e0edfe7c7241b3e294de2d0d35e4b97534e26d0b2` |
| `pipeline/build_agent_view.py`（エージェント用フォルダの作成） | #5 | **★2026-10-21 作成・同日改訂。** SHA-256 `b8ea6c5eb1dbfb5d55eb9f6a4f67cf289c66f54bcfdae2da0b3d7faaa55d48b7`。Claude Science には repo ではなくこのフォルダだけを見せる。改訂で主張の照合の道具（`layer_L1_literature.py`・`jats_text.py`）を加えた。検索・取得をする `build_L1_corpus.py` は置かない |
| `pipeline/layer_common.py` | #1 | **★2026-10-21 作成・同日改訂。** SHA-256 `72f2e001413b4dd961c648630fc63c27a47acb52db6be5129f7375cc776e9fcd`（改訂：正規化を分数で正確に計算し、最後に 1 度だけ小数に直す。§6-3-1(2)） |
| `pipeline/layer_L2_pathway.py` | #1 | **★2026-10-21 作成・同日改訂。** SHA-256 `539d9ceccce2470121bc03487f27239d6ba4a4434b5078b9848d85f916857a8b`（改訂：経路成分と相互作用成分の合成を分数で計算） |
| `pipeline/layer_L3_expression.R` | #1 | **★2026-10-21 作成。** SHA-256 `13e84750115999b5fc66ac212205cddd65d891830c6e6943f342dabad5fbbd79` |
| `pipeline/test_layers_synthetic.py` | #1 | **★2026-10-21 作成。** SHA-256 `922c714746501b2ec1fdb7deff2933055f155916e5e7d7cfa3349f546493cb6b`（26/26 PASS） |
| `pipeline/build_L1_corpus.py`（L1 のコーパスを作る） | #23 | **★2026-10-21 作成。** SHA-256 `9d3432fbf7e05a57c949be46e79e633f4a50b6ec918ecfc308a0ac41f04a570e`。逐語の検索式（1,583 文字・SHA-256 `4298f04773e43442092fcd5e6a9f9359de808d5b7a7a04f55ff2ad57e355a7fb`）を定数として持ち、1 文字でも違えば止まる。本番の検索は OSF の登録 ID が無いと動かず、1 回だけ。読む順番・スナップショット・全文 XML の取得。照合の基準を封印フォルダにも書く |
| `pipeline/jats_text.py`（全文 XML から本文テキストを作る） | #23 | **★2026-10-21 作成。** SHA-256 `a18c59e2834a5c26017940a9e02c621f1c0beea56ad76c52bfede755eec2828f`。取得時と照合時の両方が使う唯一の実装 |
| `pipeline/layer_L1_literature.py`（文献層の点数） | #1 | **★2026-10-21 作成。** SHA-256 `3160456b72b18ab0960c5659b20d8fa7968533ab8d177bad83fe8d23b7b70140`。§6-3-1「L1 の点の付け方の補足」1〜5 を実装。照合が合わなければ点を付けずに止める |
| `pipeline/combine_layers.py`（3 層の統合・weight 感度分析） | #2 | **★2026-10-21 作成。** SHA-256 `041b733c6b361474903ac1e9f04605531bf0608d02a14d972de5842682775801`。§6-3-1(2) の 1/3 ずつ・感度分析 6 通り・§7-7 の層クローズ規則。2026-10-22 改訂：主解析ランキングを書くたびに版ログへ自動で 1 行追記する（§4-2-1 選択 A） |
| `pipeline/test_build_L1_corpus.py`・`test_layer_L1.py`・`test_combine_layers.py` | #1・#23 | **★2026-10-21 作成。** 模擬の通信・作り物のデータのみ（15/15・13/13・8/8 PASS）。SHA-256 順に `be32558b33f6bc854337310b09bef067e811e91c13454c491e57bc853774aa63`・`781a0c4e5b672107f94928171a9959d3cde65143a7ceb0ee16d173d24f02e1d4`・`6dcc1c04bf669ee3418daa00cd08b145d6acd48c4afb0567e6798fab94bc30cb` |
| `eval/log_ranking_version.py` ／ `eval/mask_gold_in_dev.py` | #15 | **★2026-10-22 作成（選択 A・PI 確定）。** SHA-256 順に `006df76a6e8724212f4867d0212c455d3fd7c537717596146bd5f2fa6548e60c`・`b822579d53dd7328c6a044d727a36ae68dcfa83725fa98b21b9783027b9fcc50`。テスト `eval/test_dev_controls.py`（7/7 PASS）`b8e4255bbe99c1df188203ec66a3c8b6374088b3a00a62bbb38b19e83669a02f`。表示器は遺伝子名を一切出さない（内部 §10-1-2 の仕様より厳しい側への変更） |
| `env/`（実行環境の記録） | #8 | **★2026-10-22 作成。** `env/conda_scvi_explicit.txt` `661e1e4cfb6f29af39a8f8c838e2f65f405fb41676e50d3083003ceecaf4f755`・`env/pip_freeze_scvi.txt` `f74976a5acc10f34cef5acf54208b72ddd1dc36b6efe653328f1922d70533c5a`・`env/R_packages.csv` `2225bb668289fdfc0d81f091bdd66d820949a17e7f8db007391a5da00a6984de`・`env/runtime_versions.txt` `f4427ed1bd10f187f5587e0861cea70a14429e8f691aa6720fd3b60c2a88a182`・`env/conda_scvi.yml` `92d66faa3bdf1e53faf4b155c8e78044a3647f25777eac0df9acfe406e2c9a75`・`env/R_sessionInfo.txt` `fe5296581e045fc24fd54801dc25dfea8cd9c8c07561f04edb8854a96453b989`（ほかに `README.md`） |

> [!note] `out/cooccurrence_query_pmids.txt` は本リストに**入れていない。**
> 内部 §5-3 は同ファイルの SHA-256 を §8 のハッシュ表に登録すると規定するが、同じ §5-3 が
> PubMed クエリの実行を**凍結日（2026-11-14）1 回のみ**と定めており、**登録時（凍結前）には
> 存在しないためハッシュ化できない。** この内部規定の矛盾は §0 の不整合 5 として PI に差し戻した。

> [!warning] **ハッシュが証明することの限界**（登録本文に含める）
> 一致が示すのは**コード・入力ファイルの同一性**のみである。**LLM エージェントの出力は
> 決定論的でないため、パイプライン側の完全な再実行可能性は保証されない。**
> 保証されるのは「凍結ランキングからの**評価**の再現」である。

### 10-2. 停止規則（要約・再掲）

- 開発期間中の gold 評価：**0 回**（**スモークテストは合成 gold を用い `gold_set.csv` を開かないため計数対象外**。§7-6）
- 凍結後：**(i) 1 回 ＋ (ii) 3 回 ＋ (iii) 5 回 = 合計上限 9 回**
- **全レポート JSON（失敗実行分・標準出力ログを含む）を実行日時付きで全件寄託する**
- **監査結果を見てランキングを作り直さない。** 混入が判明したら「**混入したまま報告し、
  影響を論じる**」

### 10-3. 逸脱（deviation）の扱い

- 登録後の変更・想定外の事象は、すべて**逸脱として記録し、論文で報告する。**
- **結果を見てから本文書の内容を変更してはならない。**
- 🔴 **登録時点の逸脱**は、**§9-5 の申告 1 ⑥ および申告 2 ⑥（§9-3 該当性の PI 判断）に接続する。**
  - ★**2026-10-16 確定**：**§9-5 申告 1（2026-07-03〜07-07 の単一細胞予備デモ）を逸脱 1 件として記録する**
    （PI 判断 B。何を見たかは §9-5 申告 1 の①〜⑤）。**§9-5 申告 3（本番データの件数集計）は §9-3 に該当しないと
    PI が確定した**ため逸脱としては記録しない。
  - ★**2026-10-22 確定**：**§9-5 申告 2（2026-08-11、Open Targets baseline の凍結時に合成スコア上位 15 行を表示し、gold 標的 4 件が
    含まれることを目視した）を逸脱 1 件として記録する**（PI 判断 B）。個々の順位は記録していない。この事実は Open Targets baseline の
    recall@15 が 4/20 = 0.20 以上であることを意味する。**以後の判断への影響の経路**：主要評価指標・k・検定の種類・有意水準・成功の定義・
    検出力の見込みのシナリオは、いずれも本目視の前に固定していた（§9-5 申告 2）。したがって残る経路は、「Open Targets baseline が
    上位 15 位に正解標的を少なくとも 4 件置く」という知識が、本目視の後に決めた自手法の設計（証拠層の構成・層ごとの算式。2026-10-02 以降）に
    影響しうることである。層の weight は等重みとし、データに基づく調整は行っていない（§6-3-1 (3)）。
  - **以上により、登録時点の逸脱は 2 件（§9-5 申告 1・2）である。**
  - **登録前の判定の更新（逸脱ではない・§6-2 の指示どおり記録する）**：`recoverable_outside_denylist` を 2026-10-22 に記録つきで再判定し、
    **SLC6A4 が uncertain → yes** に変わった（2026-08-11 の判定は検索式が記録されておらず、どの論文を見たかは分からない）。
    これにより §7-5 ⑤ は 16 → 17 標的になった。`gold_set.csv` の列は 8/11 の判定のまま残し、評価は `--recoverable` で更新後の表を渡す。
  - **開発期間中に `eval/gold_set.csv` に触れた事象（§7-6 の例外＝汚染監査⓪ 以外のもの）**（★2026-10-22 PI 確定：登録文に 1 文で書く）：2026-10-22、開発補助に用いた Claude Code が、説明文書のハッシュ表を作るスクリプトの中で `eval/gold_set.csv` の SHA-256 を誤って計算した。ファイルの中身は表示も解析もしておらず、計算した値も表示していない（表には登録値を転記した）。この事象から正解標的や評価結果についての情報は得ていない。
  - ⚠️ **「登録時点で逸脱なし」とだけ書いて §9-5 の申告と無関係に並べることはしない。**
    申告した行為に §9-3 該当性の判断を与えないまま「逸脱なし」と断言する状態を作らない。
- 内部ドラフト v1〜v1.7 は**内部ドラフトであり、OSF に登録しない**。
  **本登録版（v2）が唯一の登録版である。**
  v2 登録後にやむを得ず変更が生じた場合は、**新規登録（v3）を行い、v2 との差分を逸脱表に
  記載したうえで両方を公開する（v2 を取り下げない）。**

### 10-4. 資金源（funding）

| 項目 | 内容 |
|---|---|
| 助成プログラム | **Anthropic's AI for Science Program（Claude Science AI for Science projects, 2026）**（2026 年採択。vault 内の通称「Claude Science Cohort」は公式の文書では確認できない名称のため、登録本文では正式名を用いる。★2026-10-22 確認） |
| 助成元 | **Anthropic**（Modal の計算クレジットは提供枠があるが、**2026-10-22 時点で未使用**。計算は PI のワークステーションで行う。使った場合のみ記載する） |
| 形態・規模 | **Claude クレジット 最大 $30,000 ＋ Modal 計算クレジット 最大 $2,000。現金交付ではなく、API クレジット・計算資源による現物助成。** 結果に応じて増減しない |
| 実施期間 | **2026-09-01 〜 2026-12-01**（固定 3 か月） |
| 役割 | **単独 PI（藤本晃嗣、共同研究者なし）** |
| 併用助成 | **科研費 若手研究 26K18848**（研究代表者：藤本晃嗣。本研究の計算に用いるワークステーションをこの課題の設備備品費で購入した） |
| 謝辞文言 | **★2026-10-22 PI 確定（#9）**：「This work was supported by JSPS KAKENHI Grant Number JP26K18848. The author was selected for Anthropic's AI for Science Program (Claude Science AI for Science projects, 2026), which provided Claude usage credits for this work.」。科研費は JSPS の指定の文言（JP＋課題番号）。科研費を書く根拠は、本研究の計算を課題 26K18848 の設備備品費で購入したワークステーションで行っていること。AI for Science の文言は、規約（Anthropic「AI for Science Program Official Rules」2026-10-20 版。謝辞の義務・指定文言は無い）§7 が許す「選ばれたと事実のとおり述べる」範囲に収めた（調査の詳細は `コホート規約と謝辞_調査.md`） |

### 10-5. 利益相反（competing interests / COI）

> [!danger] **開示すべき構造（登録本文にそのまま記載する）**
> 1. **支援元のモデルが介入そのものである。** 本研究の「自手法」は Anthropic の Claude を
>    駆動核とするエージェント・パイプラインであり、**その性能が公開プラットフォーム
>    （Open Targets）を上回るか否かが主要仮説である。** すなわち **資金提供者の製品に
>    有利な結果が出ることが、資金提供者の利益と一致しうる**構造にある。
> 2. 助成は**現物**（API クレジット・計算資源）であり、**結果に応じて増減しない。**
> 3. **支援元の関与**：Anthropic および Modal は、本解析計画の立案・解析の実施・結果の解釈・
>    公表の可否および内容に関与しない。本事前登録文書は支援元のレビューを受けていない。
>    **★2026-10-22 確認（#11）**：適用される規約（Anthropic「AI for Science Program Official Rules」、2026-10-20 更新版）を
>    全文確認し、(i) **事前レビュー・公表前確認・エンバーゴ・守秘の条項は無く**、(ii) **成果物の公開義務・知的財産の帰属の条項も無い**
>    ことを確かめた。規約が研究者に課すのは、Usage Policy の遵守と、Anthropic が行う**調査・インタビューへの参加**（§8。Anthropic は
>    匿名化・集計した結果を公表しうる）である。Anthropic は規約上プログラムをいつでも変更・中止できる（§10）。
>    ⚠️ 採択通知に個別の条件が書かれていないかは PI が通知メールで確認する（Claude Code の確認できるメールには届いていない）。
> 4. PI は Anthropic・Modal・Open Targets（EMBL-EBI 等）のいずれとも**雇用関係・顧問契約・
>    株式保有を持たない**（2026-08-11 時点の申告）。
> 5. **開示先**：上記を**論文の Competing Interests 欄・OSF 登録・プレプリントに同一内容で記載する。
>    結果の向きによって記載を変えない。**

### 10-6. 倫理（ethics）

- 本研究は**新規のヒト被験者・患者からのデータ取得を含まない。** 用いるのは公開済みの
  二次データのみであり、**個人識別情報を扱わない。**
- したがって**倫理審査委員会（IRB）の審査対象外**と判断する。
- **判断主体は PI（藤本晃嗣）である。**（★2026-10-22 PI 確定・#10：倫理審査は不要と判断し、所属機関への照会は行わない。）
  **所属機関が審査不要と判断したのではなく、PI の判断である**ことをそのまま記載する。
- 用いる公開データセットは**各提供元の利用条件・引用要件に従う。**

### 10-7. 成果公開の約束（file-drawer 防止）

> [!important] **無条件公開のコミットメント**
> - **主要結果が不成功（4 本の帰無仮説のいずれかを棄却できない）であっても、本解析結果を
>   OSF および論文で完全に報告する。** 不成功を理由に登録を取り下げたり、報告を
>   探索的解析のみに差し替えたりしない。
> - **universe 全件・スコア付きランキングを無条件で寄託する。** 本数は §6-4-1 の条件規則に従う——
>   **凍結手続き完了時点（§6-4-1 の定義。凍結日 2026-11-14）で共起頻度 baseline が実装・実行
>   されていれば自手法・OT・共起頻度の 3 本、実装・実行されていなければ自手法・OT の 2 本**
>   （存在しない寄託物を約束しない）。
>   **この条件文は類型 II（§F-2-1）であり、登録文面にそのまま残す。**
>   「無条件」とは、結果が仮説を支持したか否か、上位に不可解な遺伝子が並んだか否かに
>   かかわらず寄託する、という意味である。**寄託の可否・範囲を結果を見てから決めない。**
> - **実施した探索的解析はすべて報告する**（有利なものだけを選んで載せない）。
>   紙面の都合で本文に載せられない場合も Supplement に全件掲載する。
> - 探索的解析には **p 値による主張を付さない。** p 値を出す場合も「探索的・多重性未補正」と
>   明記し、仮説検証の根拠に用いない。
> - **共起頻度 baseline の結果は、上回った場合も上回らなかった場合も Abstract に併記する**
>   （§6-4 の判定規則・条件付き主張規則に従う）。**結果の向きによって記載場所を変えない。**
>   **凍結手続き完了時点（§6-4-1 の定義。凍結日 2026-11-14）までに実装・実行できなかった場合は
>   §6-4-1 の保守分岐が発動する**
>   （「既存アプローチを上回る」とはいかなる場合も主張せず、未実装の事実を §10-3 に逸脱として記録する）。
>   Abstract の語数制限で数値の併記が物理的に不可能な場合は、**少なくとも「知名度 baseline を
>   上回った／上回らなかった」の定性的記述を Abstract に残し**、数値を Results 冒頭に置く
>   （この場合も §10-3 に記録する）。

### 10-8. OSF 寄託物の一覧（添付ファイル）

① **登録版 v2 全文**（解析計画の詳細版）— 和文および英語版。
   ⚠️ **用語の区別**：**OSF registration のフォームに入力した本文（＝登録本文）とは別に、
   その詳細版として同一内容の解析計画全文を添付ファイルとして寄託する**、という意味である。
   §10-3 が「本登録版（v2）が唯一の登録版である」と言うときの v2 は**登録本文**を指し、
   本項の「登録版 v2 全文」は**その詳細版の添付ファイル**を指す。実体としては内部ドラフトの改版だが、
   **内部ドラフト v1〜v1.7 そのものは寄託しない**（下記）。
   ⚠️ **内部ドラフト v1〜v1.7 そのものは寄託しない**（§10-3）。寄託するのは、
   🔴 **§0 の不整合リスト（本文面作成時点で 9 点）に挙げた全項目を反映し、版表記を v2 に
   統一したファイル**である（→ §11）。
   ⚠️ **本項では個別の不整合番号を列挙しない。** 番号を二重管理すると、§0 に項目が追加された
   ときに本項が追随し損ね、**追加分が無言で寄託版へ持ち越される**（実際、不整合 9 を新設した
   際に本項は 6・7・8 のまま取り残されていた）。**個数と番号は §0 の不整合リストと §11 の
   チェック項目の 2 箇所だけで管理する。**
② `eval/gold_set.csv`
③ `eval/denylist_gold_sources.txt`
④ `eval/universe_protein_coding.txt`
⑤ `eval/hgnc_alias_map.tsv`
⑥ 凍結コード一式（§10-1 のハッシュ表の全ファイル）
⑦ **universe 全件・スコア付きランキング CSV**（**凍結手続き完了時点（§6-4-1 の定義。凍結日
   2026-11-14）で共起頻度 baseline が実装・実行されていれば自手法・OT・共起頻度の 3 本、
   されていなければ自手法・OT の 2 本**。
   §6-4-1 の条件規則＝**類型 II**であり、この条件文は清書時に削除しない）
⑧ 全レポート JSON（**失敗実行の JSON・標準出力ログを含む**）
⑨ 汚染監査の JSON・TXT（**§4-7 の計 3 回分＝⓪登録直前・①凍結時・②評価直前**）と、
   除外後ヒットの分類表
⑩ **【選択 A の場合のみ】** deny-list 遮断ログ `out/denylist_blocks.jsonl`
⑪ **gold set 構築記録**（[[Project/研究費/Claude Science/held-out正例セット_pain-psychiatry.md]]）
⑫ `recoverable` 判定の検索記録（補遺 `補遺_recoverable判定記録.md` と `preregistration/recoverable_search_log.jsonl`・`recoverable_judgments_20261022.tsv`。**★2026-10-22 作成（#18）。正解標的の名前を含むため、公開時期 A により登録時は SHA-256 だけを載せ、本体は凍結後に寄託する**）
⑬ **【選択 A の場合のみ】** 取得マニフェスト `out/retrieved_manifest.jsonl`
⑭ **【選択 A の場合のみ】** `verify_manifest_vs_denylist.py` の出力 JSON
⑮ **【凍結手続き完了時点（§6-4-1 の定義。凍結日 2026-11-14）で共起頻度 baseline が実装・実行された場合のみ】** 共起頻度 baseline の
   PubMed クエリ結果 PMID 集合（`out/cooccurrence_query_pmids.txt`）と `gene2pubmed` の
   スナップショット情報。**§6-4-1 の条件規則＝類型 II であり、この条件表示は清書時に削除しない**
⑯ **【§4-2-1 の選択 A の場合のみ】** 開発期間中のランキング版ログ `out/ranking_versions.jsonl`
⑰ **登録時点のコミット番号**（★2026-10-22 PI 確定・#12）。リポジトリの履歴には最初のコミット（2026-08-11）から
   `eval/gold_set.csv` が含まれるため、公開時期 A（正解は凍結後に公開。§10-11）に従い、**登録時には登録時点のコミット番号
   （git のコミットハッシュ。履歴を含むリポジトリ全体の内容を固定する指紋）だけを本文に記載し、リポジトリは凍結（2026-11-14）後に公開する。**
   公開後、第三者は公開された履歴に当該コミットが存在し、内容がそれと一致することを確かめられる（commit–reveal）。
   **⚠️ 凍結後 14 日以内に公開できなかった場合**は、その事実を §10-3 に逸脱として記録し、公開予定日を OSF のプロジェクト側に追記する。
   **「公開した」と書いて公開しないことは行わない**（§10-8 の「存在しない寄託物を約束しない」原則）。
⑱ **段階 (ii) 独立再実行 3 本のレポート JSON と、§7-6-1 の報告統計**（recall@k 全値・最小・最大・
   標準偏差・上位 100 件 Jaccard の全ペア平均）。**未実施の場合は「未実施」と明記する**

> [!warning] **存在しない寄託物を約束しない**（**この原則を 3 つの分岐すべてに一律に適用する**）
> | 分岐 | 類型（§F-2-1） | 該当した場合の扱い |
> |---|---|---|
> | **§2-3 選択 B**（deny-list 遮断機構・取得マニフェストが未実装。#5） | **類型 I**（登録前に確定） | **⑩⑬⑭を一覧から削除する**（清書時に条件表示ごと削除する） |
> | **§4-2-1 選択 B**（版ログ・マスクラッパが未実装。#15） | **類型 I**（登録前に確定） | **⑯を一覧から削除する**（清書時に条件表示ごと削除する） |
> | **§6-4-1**（凍結日時点で共起頻度 baseline が未実装。#7） | 🔴 **類型 II**（凍結日の事実で発動） | **⑮は寄託されず、⑦は「2 本」になる。ただし登録時点では確定しないため、⑦⑮の条件表示は清書時に削除せず条件文として残す** |
>
> 内部ドラフト §4-2-3 は「『取得マニフェストを実装した』と書いて実装しないことは、
> いかなる場合も行わない」と規定している。**本表はこの規定を #15・#7 にも同型に適用したものである。**

### 10-9. データ・コードの可用性とライセンス

| 区分 | 内容 |
|---|---|
| **コード** | GitHub リポジトリ `pain-psychiatry-target-nomination`（**Apache License 2.0**）。**★2026-10-22 PI 確定（#12）：登録時は登録時点のコミット番号だけを §10-1 と本欄に記載し、リポジトリは凍結（2026-11-14）後に公開する**（履歴に正解リストが含まれるため。公開時期 A）。公開 URL は公開時に OSF のプロジェクト側に追記する。凍結後 14 日以内に公開できなかった場合は §10-8 ⑰ のとおり逸脱として記録する |
| **データ** | 派生データ（ランキング CSV・gold set 等）は **CC BY 4.0**。**上流データの利用条件がより厳しい場合は上流に従う** |
| **⚠️ 継承条件** | **ChEMBL は CC BY-SA 3.0** であり、派生データセットに継承条件が及ぶ。**コード（Apache-2.0）とデータ成果物のライセンスを分けて表示する** |
| **アクセス制限** | **なし（結果の向きにかかわらず無条件公開）** |
| **実行環境** | **lockfile（conda env / requirements の固定とハッシュ）は未確定（#8）** |

### 10-10. 著者・貢献者の役割（CRediT）と AI の位置づけ

- **藤本晃嗣**（単独 PI・唯一の著者候補、ORCID `0009-0008-7655-8680`、
  九州大学病院 心療内科／九州大学病院 集学的痛みセンター。★2026-10-22 PI 確定で併記）：Conceptualization, Methodology, Software, Validation,
  Formal analysis, Investigation, Data curation, Writing – original draft,
  Writing – review & editing, Visualization, Supervision, Project administration,
  Funding acquisition（**全ロール**）。
- **LLM／AI エージェントの位置づけ**：解析実務の一部は Claude のマルチエージェントが担う設計であり
  （これは本研究の thesis そのものである）、**本文書の起草・改稿にも AI アシスタントを使用している。**
  **AI は著者要件を満たさないため著者に含めない。** 使用範囲（パイプライン実装・実行、文書の起草補助）と
  使用モデル・バージョンを Methods および謝辞に記載する。

### 10-11. Category / License（OSF フォームの選択欄）

| 欄 | 選択 |
|---|---|
| Registration template | **★2026-10-22 PI 確定：OSF Preregistration 第 4 版**（AsPredicted 相当の短文テンプレートではなく、Analysis Plan を全文入れられるもの）。本文書の各節を同テンプレートの欄に割り当てて記入し、欄をまたいで参照できるよう節番号はそのまま残す。**経緯**：2026-10-22 に OSF の API で確認したところ、現行の OSF Preregistration は第 4 版で、下書きが想定していた 8 欄とは欄の立て方が違っていた（節と欄の対応は [[登録当日の手順]]）。既存データの事前知識（Foreknowledge）欄は「Authors have observed the data, but have not performed the proposed analyses」を選ぶ（PI 確定） |
| Category | Project / Analysis Plan |
| License | **CC BY 4.0** |
| Embargo | **かけない**（無条件公開のコミットメントによる）。**★2026-10-22：規約（2026-10-20 版）にエンバーゴ・公表前確認の定めが無いことを確認した（#11）**。<br>**★2026-10-21 PI 確定（公開時期＝A）**：登録全体は公開するが、**`eval/gold_set.csv`・注記つきの `eval/denylist_gold_sources.txt`・正解標的の名前を含む記述の本体は登録時に添付・記載せず、SHA-256 だけを載せる**。本体は凍結（2026-11-14）後に公開する。理由：登録〜凍結の間に本番の文献集めを行うため、公開された正解リストをエージェントがウェブで見つけうる。ハッシュを先に載せることで、登録時点で中身が固定されていたことは証明できる |
| DOI | 登録時に発行 → [[Project/研究費/Claude Science/採択後タスク管理_9月以降.md]] と論文 Methods に記録 |

> 内部ドラフト §8・§8-2・§10-1・§10-2・§11-5・§11-8(a)(b)(c)(d)(e)・§12・§13-1 を参照。

---

## F. 登録文面への清書手順（**この節自体は登録しない**）

> [!danger] **本ノートは、現状のままでは OSF に貼れない。**
> §1〜§2 には「コピー用」の確定ブロックがあるが、**§3〜§10 には次のものが残っている**——
> **(a) A/B 両分岐の並記**、**(b) PI 宛の作業指示**（「登録前に選ぶ」「PI が判断する」
> 「勝手に直していない」）、**(c) 空欄の表**（§6-3-1 (1) の `*（未確定）*` 行）、
> **(d) 査読者向けメタ**（「2026-08-31 実測」「未確定 #n」「内部ドラフト §X を参照」）、
> **(e) Obsidian の wikilink**（OSF 上では解決されず、リテラル文字列として残る）。
>
> **OSF registration は登録後に編集できない。**
> **A/B が並記されたまま登録されれば、読者はどちらが実際の設計かを判別できず、
> §2-3・§4-2-1・§6-4-1 が封じたはずの「事後に有利な分岐を主張する自由度」がそのまま復活する**
> （「登録文面には両方書いてある」と言えてしまう）。
> **「登録前に選ぶ」「PI が判断する」という未来形の指示が永久記録に残ることは、
> 登録時点で設計が確定していなかったことの自認として読まれる。**

### F-1. OSF フィールドごとの「コピー用」ブロックを作る

§1・§2 と**同じ形式**で、次の 8 欄について確定文面のブロックを作る。
**貼るのはこのブロックだけであり、本ノートの解説文・表・callout は貼らない。**

| # | OSF フィールド | 本ノートの対応節 |
|---|---|---|
| 1 | Title | §1 |
| 2 | Description | §2（§2-3 で選んだ側の追記文を末尾に連結する） |
| 3 | Hypotheses | §3 |
| 4 | Design Plan（blinding / study type / 隔離 / 汚染監査 / 抽出基準） | §4 |
| 5 | Sampling Plan（データ源 / 標本サイズと検出力） | §5 |
| 6 | Variables（指標 / gold set / 証拠層と weight / baseline / universe / 名寄せ / 除外基準） | §6 |
| 7 | Analysis Plan（主解析 / tie / 統計手法 / 置換検定 / 感度分析 / 停止規則 / 凍結 / 欠測） | §7 |
| 8 | Inference criteria ／ Existing data ／ Other | §8・§9・§10 |

### F-2. 清書のとき必ず行う 5 つの操作

1. 🔴 **A/B 分岐は、選んだ側の文だけを残す。ただし、削除してよいのは「類型 I」の分岐だけである。**

   > [!danger] **分岐の 2 類型（清書前に必ず区別する）**
   > - **類型 I（登録前に解決する分岐）** ＝ **登録日までに PI が事実として確定できる**もの。
   >   該当：**§2-3 の #5**（遮断機構の実装状態）／**§4-2-1 の #15**（版ログ・マスクラッパの
   >   実装状態）／**§4-8 の #6**（抽出基準を事前登録するか否か）／**§9-5 申告 1 ⑥**
   >   （§9-3 該当性の PI 判断）／🔴 **§9-5 申告 2 ⑥**（同上。baseline 上位 15 行の目視についての
   >   §9-3 該当性の PI 判断）／🔴 **§7-6 末尾の #13**（dev gold を用いるか否かの二択）。
   >   → **清書時に、選ばなかった側の文・分岐表・「【選択 X の場合】」の条件表示を削除する。**
   > - 🔴 **類型 II（事前拘束の条件規則）** ＝ **登録後の事実**（凍結日時点の実装状態・公開の
   >   成否・データの欠測）**によって機械的に発動する**もの。
   >   該当：**§6-4-1**（共起頻度 baseline）／**§10-1 の追加ハッシュ条件表の #7 行**／
   >   **§10-7**（寄託ランキングの本数）／**§10-8 ⑦⑮**／**§10-8 ⑰**（登録当日に GitHub 公開
   >   できなかった場合）／**§6-7**（gold 標的の事後除外条件）／**§7-6-1**（段階 (ii) を実施
   >   できない場合）／**§7-9**（欠測・失敗時の扱い）／
   >   🔴 **§7-7 の層クローズ規則**（凍結手続き完了時点で (e) 欄の出力ファイルが存在しない層の
   >   スコアを全遺伝子で 0 とする規則）／🔴 **§7-7 の技術的遅延の規則**（最大 3 営業日）。
   >   → **登録文面に条件文としてそのまま残す。削除しない。**
   >   **これは事前登録の中核である。** 削除すると、11 月に「その条件は登録文面に無いので
   >   適用されない」と言える自由度が復活し、当の節が封じたものが戻る。
   >   逆に、登録時点で凍結日の事実を断定して書くことは**11 月の事実を 8 月に主張する**ことであり、
   >   不成立か、さもなくば履行不能な約束になる。

   選ばなかった側の文・分岐表・「**【選択 X の場合】**」という条件表示を削除するのは
   **類型 I に限る。**
   **伝播リスト（§2-3・§4-2-1・§10-8 の分岐表）は清書のための作業指示であって
   登録文面ではない。登録文面には残さない。**
   対象箇所（**すべて類型 I。この列挙が全リストであり、§11 のチェックはこれを逐語で復唱する**）：
   §4-2 の統制箇条書き ／ §4-2 限界申告 1・2 ／ §4-3 約束 2 ／ 🔴 **§4-4 の増分 1 の A/B 逐語文** ／
   §4-7 の除外対象リスト ／ 🔴 **§4-8 の (A)/(B)**（#6：抽出基準を事前登録するか否か） ／
   §5-2 データ源表 ／ 🔴 **§4-4 の Descalzi 行の「＋ §9-5 申告 1 ⑥ の判断次第で」条件表示**
   （**§9-5 申告 1 ⑥ の伝播リスト**。「§4-4 の増分 1」とは別の行である） ／
   🔴 **§5-2 の種横断 callout の 2 箇所**（「§9-5 申告 1 ⑥ の判断次第で CELLxGENE…」／
   「§9-5 申告 1 ⑥ で判断 B の (2) を採った場合…」。**§5-2 データ源表とは別の箇所である**） ／
   🔴 **§7-6 末尾の dev gold の二択（#13）**（「用いるか否かは二択で確定する」「確定できない場合は
   『用いない』を選び」という指示形を、確定した側の平叙文に書き換える） ／ §6-5 ／
   🔴 **§6-6 の「本項を (B)『未確定のまま登録』で通す場合の必須記載
   （代替措置）」callout**（#14 は阻止要件のため通常は callout ごと削除する。**非阻止へ差し戻した
   場合のみ、指示形を平叙文の限界記述に書き換えて残す**） ／ §7-7 の凍結対象の同定手段 ／
   🔴 **§9-5 申告 1 ⑥ の【判断 A】【判断 B】と帰結表**（**および同 ⑥ の伝播リスト**——伝播リストは
   清書のための作業指示であり登録文面には残さないが、**その全行への反映は清書時に必ず行う**） ／
   🔴 **§9-5 申告 2 ⑥ の【判断 A】【判断 B】と帰結表** ／
   §10-1 のハッシュ表の注記と追加ハッシュ条件表——ただし #7 の
   `eval/pubmed_cooccurrence_baseline.py` 行だけは類型 II なので削除せず条件文として残す ／
   §10-8 ⑩⑬⑭⑯ ／ 🔴 **§10-8 ⑫**（`補遺_recoverable判定記録.md`。作成できた場合は条件表示と
   「未作成＝未確定 #18」の注記を削除して平叙文にし、作成できなかった場合は本項目を一覧から
   削除して §7-5 に限界を明記する）。
   **⚠️ §6-4 baseline 表・§6-4-1・§10-7・§10-8 ⑦⑮⑰ は削除対象に含めない**（類型 II）。
   §6-4 の baseline 表は §6-4-1 が明示的に「共起頻度の行を削除しない」と定めている。
   🔴 **⚠️ §7-7 の層クローズ規則と技術的遅延の規則も削除対象に含めない**（類型 II）。
   **§7-7 は類型 I と類型 II が同居する節である**——上の対象箇所リストに載っている
   「§7-7 の凍結対象の同定手段」は類型 I（【選択 A】/【選択 B】の一方を残す）だが、
   **層クローズ規則と技術的遅延の規則は類型 II であり条件文のまま残す。**
   **節単位で条件表示を削除してはならない。** 層クローズ規則が落ちると、
   「実装が間に合わなかった層をどう扱うか」の事前拘束が登録文面から消え、11 月に自由に決められる。
2. 🔴 **PI 宛の指示文・査読メタを削除する。** 「登録前に A / B のどちらかを選ぶ」
   「選ばずに登録してはいけない」「PI が登録前に判断する」「勝手に直していない」
   「本文面が新たに定めた規則であり内部ドラフトからの転記ではない」「2026-08-31 実測」
   「未確定 #n」「内部ドラフト §X を参照」——これらは登録文面に含めない。
   **⚠️ ただし「読者に伝えるべき限界」は削除しない。指示形を平叙文の限界記述に書き換える。**
   例：
   - 「§7-7 の代替規則は PI が採否を判断する」→ **削除**（作業指示）
   - 「マスクラッパを実装するか否かを選ぶ」→ **「マスクラッパは実装していない。
     開発者の記憶による gold 標的の目視という経路は統制されていない。」**（限界記述として残す）
   - 「N は登録時に確定する」→ **確定した実数値・HGNC リリース・取得日を書く**（#3 は阻止要件）
3. 🔴 **空欄を残さない。** §6-3-1 (1) の層一覧の `*（未確定）*` 行は、
   **確定値で埋める以外の処理を認めない**（#1・#2 は阻止要件）。
4. 🔴 **wikilink を、OSF 上で解決可能な表記に置換する。**
   `[[Project/研究費/Claude Science/…]]` は OSF ではリンクにならずリテラル文字列として残る。
   → **寄託物のファイル名**（例：`held-out正例セット_pain-psychiatry.md`（OSF 寄託物 ⑪））、
   **OSF 内リンク**、または **GitHub URL** に置き換える。
   対象箇所：**§4-5／§6-2／§10-8 ⑪⑫／§10-11／§10-9** ほか、全文の `[[` を検索して全件処理する。
5. 🔴 **§0・§F・§11 は登録文面に含めない。** これらは作業節である
   （§0 は冒頭で「このまま登録してはいけない」と自認している）。
   **ただし §0 の未確定項目のうち (B) を選んだものは、限界記述として本体の該当節に必ず着地させる**
   （§0 を落とすと、着地していない未確定は登録記録から完全に消える）。

### F-3. 清書後の機械的検証（**§11 のチェック項目にする**）

清書済みの各フィールドのテキストに対し、次の文字列で検索して**ヒット 0 件**を確認する：

| 検索語 | 何を検出するか |
|---|---|
| `未確定` | 未着地の未確定項目・空欄 |
| `選択` ／ `【選択` | 削除し忘れた**類型 I** の A/B 分岐（**類型 II の条件規則は「【選択 X の場合】」という書式を用いず条件文で書いてあるため、この検索には掛からない**。掛かった場合は書式が直っていない） |
| 🔴 `【判断` ／ `判断 A` ／ `判断 B` ／ 🔴 `判断次第` | 削除し忘れた**類型 I** の分岐。**§9-5 申告 1 ⑥・申告 2 ⑥ は `【選択 A】/【選択 B】` ではなく `【判断 A】/【判断 B】` という書式を用いるため、上の `選択` の検索では検出できない。**<br>🔴 **さらに、§9-5 申告 1 ⑥ の伝播先（§4-4 の Descalzi 行・§5-2 のデータ源表・§5-2 の種横断 callout）は `【判断 A】` ではなく「**判断次第で**」という表記を使うため、`【判断` / `判断 A` / `判断 B` のいずれでも検出できない**（`判断する` にも一致しない）。**`判断次第` を独立の検索語として必ず含める。**<br>⚠️ §9-5 の書式を `【選択 A】/【選択 B】` に統一する案を採る場合でも、**伝播先の「判断次第で」は分岐の宣言箇所ではないため書式統一の効果が及ばない。** 書式統一は宣言箇所にしか効かず、**伝播先は別途書式を揃える必要がある。したがって `判断次第` の検索語はいずれにせよ残す。** |
| `PI が` ／ `PI 判断` ／ `判断する` ／ 🔴 `確定する` ／ 🔴 `決める` ／ 🔴 `どちらを正とするか` | 残った作業指示。**🔴 後半 3 語は、本文に実在する指示形を `PI が` / `判断する` が取りこぼすために追加した**——「どちらを正とするか登録前に**判断する**」（§6-2 の FKBP5 注記＝#20）は `判断する` で捕まるが、「**二択で確定する**」（§7-6・#13）・「登録前に**一意に決める**」（§9 冒頭の Existing data callout）は既存の検索語のいずれにも一致しない |
| `（未確定）` | §6-3-1 の空欄行 |
| `[[` | 未置換の wikilink |
| `実測` ／ `2026-08-31` | 査読メタ（**限界記述として意図的に残す箇所は個別に確認する**） |
| `内部ドラフト §` | 添付を読まないと意味が取れない参照 |

> [!warning] **「内部ドラフト §X を参照」を全部消してよいわけではない。**
> 評価軸は「**読者が添付なしで主旨を理解できるか**」である。参照そのものは残してよいが、
> **参照を辿らないと確認的仮説・介入・判定規則が確定しない状態にしてはならない。**
> 参照は「詳細は寄託物 ① を見よ」の補足に留め、**主旨は登録文面だけで完結させる。**

---

## 11. 登録直前の最終チェック

**🔴 登録を止める項目（1 つでも欠けたら登録しない。#1・#2・#3・#14・#16・#17 は (A) のみ。
#5 は「阻止要件とするか否かの *決定*」だけが阻止要件であり、*実装* は阻止要件ではない）**

- [ ] **#1・#2：§6-3-1 を確定した** — 全層について (a) 層名 (b) 入力データの DB 名・版／アクセッション・取得日・
      🔴 **種（ヒト／マウス。§5-2 の種列と一致）**
      (c) per-gene スコアの算式 (d) 非ゼロ遺伝子数の見込みと根拠
      🔴 **(e) 当該層の per-gene スコア出力ファイルのパス（逐語。§7-7 の層クローズ規則が
      成果物の有無で判定するための必須項目。(e) が無いと判定に PI の裁量が残る）**、を列挙し、
      `w_l` を数値で列挙し、
      weight の由来を (a)/(b) 様式で申告した（(b) なら根拠データを寄託し SHA-256 を登録した）。
      **§6-3-1 (3) の申告 4 項目**（gold ／ OT スコア ／ gold×baseline の突き合わせ ／
      **2026-07-06〜07-07 の予備デモで観察した内容**を weight・層の定義・層の粒度・per-gene 算式の
      決定に一切用いていない）**をすべて記載した**
- [ ] 🔴 **#3：HGNC を再取得し、母集団 N の実数値・HGNC リリース・取得日を §6-5 に記載した。
      `eval/universe_protein_coding.txt` を作成し、SHA-256 を §10-1 に登録した**
      （**#16 の R14 スモークテストは本ファイルの存在を前提とする**。N は §3-2 H0(1) の期待値
      `k/N` を直接決める）。**非阻止へ差し戻す判断をした場合は、§6-5・§10-1・§10-8 ④ を
      A/B 分岐として全件条件化し、「N が凍結されていないため sanity floor の閾値は事後に
      変わりうる」を登録本文に明記した**
- [ ] **#14：`eval/hgnc_alias_map.tsv` と `eval/build_hgnc_alias_map.py` を作成し、
      名寄せを一般表へ置換した**（現行 `KNOWN_ALIASES` は自己写像 `IL6R` を除く全写像先が
      gold 20 標的であり、**recall@k を系統的に押し上げる非対称**である。§6-6）。
      **非阻止へ差し戻す判断をした場合は、§6-6 の代替措置文を §6-6・Methods・Abstract の
      3 箇所に明記した**
- [ ] 🔴 **#5 を「阻止要件とする／fallback を認める」のどちらにするかを PI が一意に決めた**
      （内部 §14 と §4-2-3 の矛盾＝不整合 4。**決定自体が阻止要件**）。
      決定を §2-3・内部 §12 に記録した
- [ ] （**阻止要件ではない**）**#5：deny-list 遮断機構・取得マニフェストの実装**を確定した
      （未実装で §2-3 選択 B を採る場合は、**§2-3 の伝播リストの 7 箇所をすべて修正した**——
      **① §4-3 約束 2 を削除し、代わりに「遮断機構と取得マニフェストは実装しておらず、隔離は
      §4-7 の事後の文字列監査のみである」の 1 文を同じ位置に置いた** ／ **② §5-2 表** ／
      **③ §7-7** ／ **④ §10-8 ⑩⑬⑭** ／ **⑤ §10-1 の「登録時にハッシュを追加するもの」**
      （`test_denylist_blocking.py`・遮断モジュールを削除／`verify_manifest_vs_denylist.py` に注記）
      ／ **⑥ §4-7 の除外対象リスト**（取得マニフェストと遮断ログの行）／
      🔴 **⑦ §4-4 の増分 1**——「deny-list による**根拠文献の隔離**」を「**識別子の全件公開＋
      §4-7 の事後の文字列監査**」に置き換え、B 用の逐語文だけを残した）
- [ ] 🔴 **選択 B を採った場合：登録文面のどこにも「deny-list による隔離を実施した／実装した」と
      読める記述が残っていないことを、§2-1・§2-2 の Description ／ §4-3 ／ §4-4 の増分 1 ／
      §5-2 のデータ源表 の 5 箇所について個別に確認した**（**§4-4 は「増分はこの 2 点に限られる」
      という最も目立つ結論文であり、ここに過大主張が残ると §4-3 と正面から矛盾する**）
- [ ] **#16：R14（universe 全件スモークテスト）を作成し、`validate_ranking.py` → `recall_at_k.py` が
      エラーなく完走することを確認した**（R11(i)(ii) の改修を含む）
- [ ] **#17：§4-7 の逐語実行コマンド**（`<PIPELINE_ROOT>` 絶対パス・除外 glob 全件・
      `--max-bytes` / `--max-hits`）を確定し、**登録直前に監査を再実行**して
      除外後ヒット件数・分類 (a)/(b)/(c) の内訳・出力 JSON の SHA-256・実行日時を §4-7 に記載した

**その他**

- [ ] §0 の未確定 20 項目について、**(A) 数値確定 / (B) 「未確定」と明記して登録**のいずれかを選択し、記録した
      （**阻止要件は (A) のみ**）
- [ ] §0 の**不整合 9 点**（gold ハッシュ／置換検定の実装方法／MDD 標的数／
      **#5 が阻止要件かどうかの §14 と §4-2-3 の矛盾**／
      **`out/cooccurrence_query_pmids.txt` のハッシュ登録時期（§5-3 の規定文 対 §8 の表）**／
      🔴 **内部 §11-1・§11-7(d) が §9-5 申告 1 と矛盾**／
      **内部 §14 の `PAIN_IDS`**／**内部 §4-2-3 の `verify_manifest_vs_denylist.py`「（未作成）」**／
      🔴 **内部 §11-7(d) の Open Targets 行が §9-5 申告 2・内部 §5-2-2 と矛盾**）
      を PI が判断し、内部ドラフトを更新した
- [ ] 🔴 **不整合 9 の是正：内部 §11-7(d) の Open Targets 行から
      「個別標的のスコアも gold との突き合わせも見ていない」を削り、
      「**baseline 凍結時に合成スコア上位 15 行を表示し、gold 4 標的（OPRM1 / OPRK1 / SLC6A4 /
      GRIN2B）が含まれることを目視した（内部 §5-2-2）**」に改めた。**
      **これを行わずに寄託すると、登録本文（§9-5 申告 2）が「目視した」と自主申告し、
      添付が「見ていない」と否定する状態になる**（不整合 6 と同型・同じ表の隣接行）。
      🔴 **あわせて、内部 §11-7(d) の表頭「観察した内容（構造情報のみ）」を、本文面 §9-4 と
      同じ「原則として構造情報。例外は §9-5 に申告する」に改めた**——**行のセルだけを直しても、
      表頭が「構造情報のみ」と宣言し続ける限り矛盾は解消しない**
- [ ] 🔴 **不整合 6 の是正：内部 §11-1 の「実施済みなのは以下のみ」の列挙に単一細胞予備デモを追加し、
      内部 §11-7(d) の「公開 scRNA-seq データ（発現層 scVI 用）｜未実施（ダウンロードしていない）」の行を
      「CELLxGENE ヒト DRG `.h5ad`＝取得済・解析済（§9-5 申告 1 を参照）」と
      「それ以外（GSE59739 / GSE103892 / GSE103840 / Tavares-Ferreira 処理済版）＝未実施」に分割した。**
      **これを行わずに寄託すると、登録本文が「取得済・解析済」、添付が「未実施」と述べる状態になる**
- [ ] 🔴 **§9-5 申告 1 ① の日付を、成果物とスクリプトの実タイムスタンプで再確認した**
      （**単一日付ではなく「取得 07-03 ／ 統合・スコアリング・図生成 07-06〜07-07」の形で記載し、
      根拠が何のタイムスタンプかを併記した。実行ログが無いこと・図を生成した正確なリビジョンが
      特定できないことも明記した**）。**§0 #19・§5-2・§6-3-1・§9-1・§9-2・§9-4・§9-5・§11 の
      全箇所を同時に訂正し、単一日付「2026-07-03」の記載が残っていないことを確認した**
- [ ] 🔴 **#15：`log_ranking_version.py` / `mask_gold_in_dev.py` について §4-2-1 の A / B を選んだ。**
      B の場合は伝播リストを全件適用した（**§4-2 の統制箇条書きと限界申告 1 ／ §7-7 の凍結対象の
      代替同定手段 ／ §10-8 ⑯ ／ §10-1 のハッシュ追加リスト**）。**内部 §10-1-2 の逐語文
      「開発者の記憶による gold 標的の目視という経路は統制されていない」を Methods に入れた。**
      **§7-7 の代替規則（SHA-256 ＋更新時刻の凍結記録への転記）の採否を PI が判断した**
- [ ] 🔴 **#7：共起頻度 baseline を実装するか否かを確定した（両側を手当てする）。**
      **① 未実装で登録する場合**：**§6-4-1 の保守分岐**（「既存アプローチを上回る」とは
      いかなる場合も主張しない）が Description（英文・和文）・§6-4-1・§10-7・§10-8 ⑦⑮ に
      一貫して反映されていることを確認した。
      🔴 **② 実装して登録する場合**：`eval/pubmed_cooccurrence_baseline.py` の SHA-256 を
      §10-1 に追加し、Description（英文・和文）に**登録時点の実装状態を断定する記述が
      入っていない**ことを確認した（**Description は §6-4-1 の条件規則の要約として書いてあり、
      実装状態から独立である。**「登録時点で未実装である」等の事実断定を書き足さない）。
      ⚠️ **§10-1 の追加ハッシュ条件表の #7 行は「登録時点で実装済であれば登録時にハッシュを
      追加する」と明示的に想定しており、②は仮想的な分岐ではない**（#7 は §0 の阻止要件ではなく、
      登録日が後ろにずれた場合に実装されうる）
- [ ] 🔴 **Description（英文・和文）に含まれる「登録時点の事実断定」を全件洗い出し、
      登録日時点の実態と 1 文ずつ照合した。** 少なくとも次を照合する：
      **`dataVersion 26.06, frozen 2026-08-11`（凍結 OT baseline のリリースと凍結日）**／
      **`20 held-out targets`（gold の件数）**／**`k = 50 and 100`（事前固定した k）**／
      **共起頻度 baseline に関する記述が実装状態の断定になっていないこと**／
      **疼痛側 single-cell に齧歯類データが含まれること**／**TargetBench 1.0 の名称と DOI**。
      **登録後に編集できないため、実態と食い違う事実断定を 1 文も残さない**
      （実際より不利に、しかし不正確に書くことも同じ瑕疵である）
- [ ] 🔴 **§9-5 に「予備デモの申告」（申告 1）を追加した**——実施日（**取得 2026-07-03 ／
      統合・スコアリング・図生成 2026-07-06〜07-07。根拠のタイムスタンプ併記**）／
      データセット正式名・CELLxGENE collection URL・PMC8626086 ／ 実行処理（scVI 統合・Leiden・
      `score_genes`）／ **スコアに用いた 12 遺伝子の全件と、うち gold 該当 4 件（TNF・IL6・IL1B・P2RX7）**／
      観察内容 ／ **§9-3 該当性の PI 判断（⑥ は暫定であり PI が確定する）**。
      §9-4 の当該行を「未実施」から改め、§9-1 に相互参照を置いた
- [ ] 🔴 **§9-5 申告 1 ⑥ について、PI が【判断 A】【判断 B】のどちらかを一意に確定し、
      確定した側だけを平叙文の申告として登録本文に残し、選ばなかった側の文と帰結表を削除した**
      （**本判断は類型 I である**。§6-4-1（類型 II）と異なり、条件文として両方を残してはならない。
      両分岐が残ると **§6-3-1 の発現層の入力集合が登録文面から一意に定まらず**、
      「11 月にうまくいった構成を事後に主解析と称する自由度」が復活する）。
      判断 B の場合は **(1) 逸脱記録は必ず行い、(2) 当該 `.h5ad` を発現層の主解析入力から除外 ／
      (3) 用いる場合は「発現層の入力は登録前に gold 標的 4 件を含む遺伝子セットで解析済である」を
      Abstract と Methods の双方に明記** のうち **(2)/(3) のどちらを採るかも確定し、
      採った側だけを平叙文で残した**（(2) を採るとヒトの疼痛側は Tavares-Ferreira 処理済版
      1 件のみになる。§5-2）
- [ ] **§6-3-1 の発現層で CELLxGENE ヒト DRG `.h5ad` を用いるか否かを決め、用いる場合は
      層の (b) 欄に「登録前に解析済（§9-5 申告 1）」と明記した**（用いない場合も明示した）
- [ ] 🔴 **#6：文献抽出基準について §4-8 の (A)/(B) を選んだ。**
      (A) なら 5 項目（対象種・方向性の要件・エビデンス型・除外する主張の型・critic の負例収集規則）を
      **§4-8 と §6-3-1 文献層の (c) 欄の両方に逐語で記載した**。
      (B) なら **§4-8 の逐語の限界文を §4-8・§6-3-1 の (c) 欄・Methods の 3 箇所に明記した**。
      **申請書 WS-D の「事前登録した抽出基準」という記述との差を PI が認識したことを記録した**
- [ ] **#19：§5-2 の全データ源**（PubMed / PMC OA、`gene2pubmed`、疼痛側 scRNA-seq 5 件、
      精神側 snRNA-seq、GWAS 2 件）**の取得日・SHA-256 を §9-4 に記載した**
- [x] ✅ 2026-10-22（判断 B）🔴 **§9-5 申告 2 ⑥ について、PI が【判断 A】【判断 B】のどちらかを一意に確定し、
      確定した側だけを平叙文で登録本文に残した**（本判断は**類型 I**。§9-3 の 4 番目の禁止項目
      「**gold と baseline の突き合わせ（OT スコアの高低で gold 標的を眺める行為を含む）**」に
      **本目視が文言上あてはまる**ため、該当性の判断を欠いたまま登録できない）。
      **判断 A の場合**は、§9-3 の逐語に当たらない理由を **§9-2 の除外文言（「gold との
      突き合わせは含まない」）との関係を含めて**平叙文で書き、**§10-3 に「§9-5 の申告 1・2 に
      記載した登録前のデータ接触は §9-3 該当なしと判断したため逸脱としては記録していない」と
      接続する 1 文**を置いた。**判断 B の場合**は、**(1) §10-3 に逸脱として記録し
      （§10-3 の「登録時点で逸脱なし」を件数付きの記載に改めた）／(2) 「OT baseline の上位 15 件に
      gold 4 件が含まれることを k の事前固定の前／後に目視した」を Methods に明記した**
- [ ] 🔴 **§9-3 の禁止 6 項目のそれぞれについて、§9-5 の申告 1・2 が該当を報告しているか否かを
      1 件ずつ照合し、該当を報告している項目にはすべて帰結（逸脱記録の有無・Abstract / Methods への
      記載の要否）が登録前に確定していることを確認した**
      （**申告した行為に §9-3 該当性の判断を与えないまま登録しない。**
      §9-3・§9-5・§10-3 の 3 箇所を並べて矛盾がないことを通読で確認する）
- [x] ✅ 2026-10-22 🔴 **§9-5 申告 2 の弁明文が §9-2 と整合していることを確認した**——「登録前の OT スコア取得は
      §9-2 で明示的に許容しており」という記述を残していない（**§9-2 は gold 突合を明示的に除外して
      いるため、上位 15 行の gold 目視を許容しない**）。この訂正は判断 A / B のどちらでも必要である
- [x] ✅ 2026-10-22（目視は固定の後。記録で確認）🔴 **§9-5 申告 2 に、主要評価指標（recall@k・k = 50 / 100）を事前固定した時点と、
      2026-08-11 の OT baseline 合成スコア上位 15 行の目視との前後関係を、1 文の平叙文で記載した**
      （**2026-08-31 時点では未確認**。凍結の `retrieved_at_utc` と内部ドラフト起草日が同日のため
      第三者は日付から順序を判別できない。**PI が実際の順序を確認して書く。推測で書かない**）
- [ ] **§10-11 の Registration template を一意に確定した**（本文書の節分けは OSF Preregistration の
      欄立てに合わせてあるため、別テンプレートを選ぶ場合は節と欄の対応を取り直した）
- [ ] **#20：`gold_set.csv` FKBP5 行の `source_id`**（実測 = bioRxiv DOI／内部 §4-4 = PMID `41166420`）
      のどちらを正とするか判断した。CSV を変更した場合はハッシュを再計算し §10-1 と内部 §8 を更新した
- [ ] §2-3 の**選択 A / B**（遮断機構の実装状態）を選び、**英文・和文の両方の** Description 本文に追記した
- [ ] §4-4・§4-5 の **DOI をすべて原典照合した**（照合できなかったものは「著者・年・媒体は未照合」と
      注記し、**同定可能な最小限の情報は残した**。行ごと削除していない）
- [ ] 🔴 **§4-4 の差分主張が §5-2 の登録データ源（種を含む）と一致することを照合した**
      （Descalzi 行の「残る差分」に**ヒトの脊髄後角**が現れていないこと。§5-2 の脊髄後角データは
      3 件とも齧歯類であり、ヒトの脊髄後角 single-cell データは登録していない）
- [ ] 🔴 **Description（英文・和文）が、疼痛側 single-cell に齧歯類データが含まれること・
      ヒトの脊髄後角データを用いないことを開示していることを確認した。**
      増分 (ii) の「ヒトの末梢組織と中枢組織」が**ヒト DRG とヒト大脳皮質**を指すと読めることも確認した
- [ ] 🔴 **種横断であることの限界**（「疼痛側はマウス後根神経節のデータであり、方向一致の解釈は
      オルソログ写像を介した比較に依存する」）**を、§5-2 の限界 callout・Methods・Discussion に
      明記した**
- [ ] **Description（英文・和文）に TargetBench 1.0 を名指しで記載していることを確認した。**
      🔴 **さらに、Description が TargetBench 1.0 について述べる 4 点——(1) 複数の LLM と
      Open Targets を比較していること (2) その LLM 群に Claude-Opus-4 が含まれること
      (3) 母集団が HGNC protein-coding 遺伝子で本研究とほぼ同規模であること
      (4) 評価が「上位 K 件の既知臨床標的の回収率」であること——を原典で確認した。**
      **ベンチマーク名 "TargetBench 1.0" が当該論文中で用いられている名称であることも確認した**
      （⚠️ 2026-08-31 時点の照合では、`10.1038/s41598-026-47765-3` の論題に "TargetBench" の語は
      含まれない："Advancing target discovery through disease-specific integration of multi-modal
      target identification models and comprehensive benchmarking system"。
      **本文中で当該名称が使われているかを PI が原典で確認する**）
      **★2026-10-22 Claude Code が原典（PMC13230693 の全文）で照合**：名称は本文に "Target Identification Benchmark (TargetBench 1.0)" として 14 回出現。(1) LLM 群と Open Targets の比較あり (2) Claude-Opus-4 を含む (3) "19,291 protein-coding genes annotated in the HGNC database" (4) 指標は **precision at top K**（上位 K 件のうち臨床段階標的の割合）。Description の「回収率」は recall と読めるため、英文・和文とも「上位 K 件にどれだけ回収できるか（precision at top K）」に直した。名称を削る fallback は不要。§4-4 の DOI 9 件も CrossRef／arXiv で照合し一致。
- [ ] **#18：`補遺_recoverable判定記録.md` を作成した**（作成できない場合は §7-5 に
      「判定手続きが再現不能である」という限界を明記した）
- [ ] **§9-4「アクセス済みデータの一覧」を登録時点の状態に更新した**（未取得のものは「未実施」のまま残す）
- [ ] **OSF の "Existing data" 欄の選択を、§9-5 申告 1 を踏まえて確定した**
      （"Registration prior to analysis of the data" を維持するか、より保守的な選択に改めるか）。
      🔴 **登録画面で実際の選択肢文言を読んだうえで確定した**——本文面が引用している選択肢名は
      作成時点の想定であり、フォームの文言と一字一句対応しているかは未確認である。
      **この欄は機械可読の単一値として永久に残り、登録後に編集できない**
- [ ] §10-1 のハッシュを**登録直前に再計算**し、内部ドラフト §8 と `eval/README.md` の両方を更新した
      （**`validate_ranking.py` は R11 により必ず値が変わる**／README に
      `frozen/opentargets_baseline_26.06_meta.json` の 1 行を追加した）
- [ ] **`eval/README.md` の記述を登録版 v2 と一致させた**（gold ハッシュ・成功基準・側性・
      tie 規則＝全順序・§7-8 のノミネート出力規則・§7-5 の副次解析・`--fix-case` 廃止に伴う実行コマンド例）
- [ ] 🔴 **§10-8 ①（寄託する「登録版 v2 全文」の定義）の列挙と、§0 の不整合リストの
      項目数・内容が一致することを照合した**（**§10-8 ① は個別番号を持たず「§0 の不整合リストに
      挙げた全項目」と書く方式に改めてある**。§0 に項目を追加したときは §0 と §11 の 2 箇所だけを
      更新すればよい。⚠️ 不整合 9 を新設した際に §10-8 ① が 6・7・8 のまま取り残された前歴がある）
- [ ] 内部ドラフトの**版表記を v2 に統一した新規ファイル**を作成し、添付する準備ができた
      （※現行の内部ドラフトは frontmatter `title` が v1.7、本文冒頭の見出しが v1.4 のまま混在している。
      **ファイル名・frontmatter・見出しをすべて統一する**）
- [ ] **英語版**（全訳、または要旨＋主要節の対訳）を作成した
- [ ] [[Project/研究費/Claude Science/held-out正例セット_pain-psychiatry.md]] を補遺として同時公開する準備ができた
- [ ] 登録時点のコミット番号を控え、§10-1・§10-9・§10-8 ⑰ に記載した（リポジトリの公開は凍結後。2026-10-22 PI 確定 #12）
- [ ] **Title / Description に "pre-registered" が単独で置かれていないことを再確認した**
- [ ] **"novel" / "first" が使われていないことを再確認した**
- [ ] 登録後に DOI を [[Project/研究費/Claude Science/_前提.md]] と
      [[Project/研究費/Claude Science/採択後タスク管理_9月以降.md]] に記録する段取りができた

**🔴 §F の清書（貼る直前に行う。これを飛ばして貼らない）**

- [ ] **§F-1：8 つの OSF フィールドすべてについて「コピー用」ブロックを作った**
      （Title / Description / Hypotheses / Design Plan / Sampling Plan / Variables /
      Analysis Plan / Inference criteria・Existing data・Other）
- [ ] 🔴 **登録画面で各欄の文字数上限を実測し、清書後の各ブロックが収まることを確認した**
      （**2026-08-31 時点で上限は未実測**。上限を測らずに清書すると、貼付段階で圧縮を強いられ
      論理が壊れる。現行の Description は英文で約 450 words）
- [ ] **§F-2-1**：**類型 I** の A/B 分岐について、**選んだ側の文だけを残し、選ばなかった側の文・
      分岐表・「【選択 X の場合】」「【判断 X】」の条件表示・伝播リストをすべて削除した**
      （§4-2／§4-3／🔴 **§4-4 の増分 1**／§4-7／🔴 **§4-8 の (A)/(B)**／§5-2／§6-5／
      🔴 **§6-6 の (B) 必須記載 callout**／§7-7／🔴 **§9-5 申告 1 ⑥**／
      §10-1 のハッシュ表注記と追加ハッシュ条件表の 🔴 **#5・#15 行のみ**／§10-8 ⑩⑬⑭⑯／
      🔴 **§10-8 ⑫**／🔴 **§4-4 の Descalzi 行**／🔴 **§5-2 の種横断 callout の 2 箇所**／
      🔴 **§7-6 末尾の dev gold の二択（#13）**／🔴 **§9-5 申告 2 ⑥**）。
      🔴 **⚠️ §10-1 の追加ハッシュ条件表のうち #14（`hgnc_alias_map.tsv` ＋生成スクリプト）と
      #16（`test_smoke_full_universe.py`）は A/B 分岐ではない**——同表は両者を
      **「無条件（阻止要件）」**と明記している。**類型 I の削除対象に数えず、平叙文のまま残す**
      （分岐として列挙すると、清書の実行者が条件表示ごと行を落としかねない）。
      **§6-4 baseline 表・§6-4-1・§10-7・§10-8 ⑦⑮⑰・§10-1 の #7 行には手を付けていない**（類型 II）
- [ ] 🔴 **§F-2-1：類型 I の分岐が登録文面に 1 つも残っていないことを、§2-3 ／ §4-2-1 ／ §4-4
      （増分 1 **および** Descalzi 行）／ §4-8 ／ §5-2 の種横断 callout ／ §6-5 ／ §6-6 ／
      §7-6 の #13（dev gold の二択）／ §9-5 申告 1 ⑥ ／ §9-5 申告 2 ⑥ ／ §10-8 ⑩⑬⑭⑯⑫
      の全箇所について個別に確認した**
      （⚠️ **§F-3 の `選択` 検索では §9-5 の `【判断 A】/【判断 B】` を検出できない。**
      §F-3 の `【判断` 行の検索も併せて実施する。
      🔴 **さらに ⑥ の伝播先は「判断次第で」という表記であり `【判断` でも検出できないため、
      §F-3 の `判断次第` の検索も必ず実施する**）
- [ ] 🔴 **§9-5 申告 1 ⑥ の判断を確定したのち、その判断が同項の伝播リストの全行に反映され、
      登録文面に「⑥ の判断次第で」「⑥ で判断 B の (2) を採った場合」と読める記述が
      1 つも残っていないことを、§4-4 の Descalzi 行 ／ §5-2 のデータ源表 ／ §5-2 の種横断 callout ／
      §6-3-1（(b) 欄と danger callout）／ §9-4 の CELLxGENE 行 ／ §9 冒頭の Existing data callout
      の 6 箇所について個別に確認した**
      （**残ると発現層の主解析入力の集合が登録文面から一意に定まらず、§6-3-1 が未確定になる**）
- [x] ✅ 2026-10-22（用いない）🔴 **#13：dev gold（本番 gold と交差しない別セット）を「用いる／用いない」の二択を確定し、
      §7-6 末尾の指示形（「二択で確定する」「確定できない場合は『用いない』を選び」）を、
      確定した側の平叙文に書き換えた**（**本項は類型 I** であり、§F-2-1 の対象箇所に含まれる）
- [ ] 🔴 **§F-2-1：類型 II の条件規則が登録文面に条件文として残っていることを、
      §6-4-1 ／ §10-1 の追加ハッシュ条件表 #7 行 ／ §10-7 ／ §10-8 ⑦ ／ §10-8 ⑮ ／ §10-8 ⑰ ／
      §6-7（gold の事後除外条件）／ §7-6-1（段階 (ii) を実施できない場合）／ §7-9（欠測・失敗時）／
      🔴 **§7-7 の層クローズ規則** ／ 🔴 **§7-7 の技術的遅延の規則（最大 3 営業日）**
      の **9 箇所**について個別に確認した**（**§10-8 の ⑦⑮⑰ の 3 項目を 1 箇所として数えるため、
      上の列挙は 11 項目だが 9 箇所である**）。
      **いずれも発動条件が明記され、PI の裁量を残していないことも確認した。**
      🔴 **§7-7 は類型 I（凍結対象の同定手段）と類型 II（層クローズ・技術的遅延）が同居する節で
      あり、節単位で条件表示を削除していないことを確認した**
- [ ] 🔴 **登録文面に残る「凍結日時点」「凍結手続き完了時点」の判定条件がすべて、
      成果物の有無で一意に決まる形になっており、PI の裁量が残っていないことを、
      §6-4-1 ／ §7-7 の層クローズ規則 ／ §7-7 の凍結対象の同定手段 ／ §10-7 ／ §10-8 ⑦ ／
      §10-8 ⑮ の全箇所について個別に確認した**
      （**「凍結日 2026-11-14 の時点」とだけ書いた判定条件が 1 つも残っていないこと**——
      同日内のどの時刻で判定するかが定まらず、「その時点では未完了だった」と後から言える余地を
      残すため。§6-4-1 の「なぜ『凍結日時点』と書かないか」の警告を参照）
- [ ] **§F-2-2：PI 宛の指示文・査読メタを削除し、読者に伝えるべき限界は平叙文の限界記述に
      書き換えた**（例：「マスクラッパは実装していない。開発者の記憶による gold 標的の目視という
      経路は統制されていない。」）
- [ ] **§F-2-3：§6-3-1 (1) の層一覧に `*（未確定）*` 行が残っていない**
- [ ] **§F-2-4：すべての wikilink を、寄託物のファイル名・OSF 内リンク・GitHub URL に置換した**
- [ ] **§F-2-5：§0・§F・§11 を登録文面に含めていない。**
      **(B) を選んだ未確定項目は、すべて本体の該当節に限界記述として着地している**
- [ ] **§F-3：清書済みテキストを `未確定` / `選択` / `【選択` / 🔴 `【判断` / 🔴 `判断 A` /
      🔴 `判断 B` / 🔴 `判断次第` / `PI が` / `PI 判断` / `判断する` / 🔴 `確定する` / 🔴 `決める` /
      🔴 `どちらを正とするか` / `（未確定）` / `[[` / `実測` / `2026-08-31` / `内部ドラフト §`
      で検索し、ヒット 0 件（または意図的に残した箇所のみ）であることを確認した**
      （🔴 **`判断次第` は §9-5 申告 1 ⑥ の伝播先を、`確定する` / `決める` / `どちらを正とするか` は
      §7-6 の #13・§9 冒頭の Existing data callout・§6-2 の FKBP5 注記を捕まえるために必要である**）
- [ ] **添付を読まずに登録文面だけで、確認的仮説・介入（証拠層と weight）・判定規則・
      成功の定義が確定することを、通読して確認した**

---

## 改訂履歴

### R6（2026-08-31）— 第 6 回査読への対応

査読で指摘された **major 4 件・minor 8 件**に対応した。
**本ラウンドで新たに計算・生成した数値は 1 件もない。** すべて既存の確定値の転記・整合化、
有限列挙の補完、および条件文の**成果物ベースへの言い換え**である。
**未確定は「未確定」と明示したまま残した**（§9-5 申告 2 の「k 固定と目視の前後関係」は
**未確認**のまま。§6-3-1 の層一覧は `*（未確定）*` のまま列を 1 つ増やした）。
**自由度を減らす方向にのみ改稿した。**

**major 1（§9-5 申告 2 に §9-3 該当性の判断と帰結が無い／弁明文が §9-2 と食い違う／§10-3 が無関係に「逸脱なし」と断言）**
- **§9-5 申告 2 に、申告 1 ⑥ と同一様式の「⑥ §9-3 の禁止事項に該当するか（PI 判断）」欄と
  【判断 A】/【判断 B】の帰結表を新設した。** §9-3 の 4 番目の禁止項目
  「gold と baseline の突き合わせ（**OT スコアの高低で gold 標的を眺める行為を含む**）」に
  **本目視が文言上あてはまる**ことを明記し、**判断を保留したまま登録できない**とした。
  判断 B の帰結は **(1) §10-3 への逸脱記録**（何を見たか＝上位 15 行・gold 4 件・順位は未記録／
  以後の判断への影響＝**recall@15 ≥ 4/20 = 0.20 の含意**が §5-3 の検出力表のシナリオ選択・
  k の選択に影響しうること）と **(2) Methods への明記**（前後関係の確定と同時に行う）の
  **両方**に事前固定した。本判断が**類型 I** であることも明示した。
- 🔴 **弁明文を訂正した。** 「登録前の OT スコア取得は §9-2 で明示的に許容しており」は、
  §9-2 が「**gold との突き合わせは含まない**」と gold 突合を明示的に除外している以上、
  上位 15 行の gold 目視を正当化しない。**「§9-2 が許容するのはスコア取得と非ゼロ件数の集計
  までであり、本目視は §9-2 の許容範囲外である」**と書き換えた（**判断 A/B のどちらでも必要**）。
- **§10-3 の「登録時点で逸脱なし」を、§9-5 申告 1 ⑥・申告 2 ⑥ の判断に明示的に接続する
  条件記述に改めた**（判断 A なら「該当なしと判断したため逸脱としては記録していない」、
  判断 B なら件数付きで記載。確定した側だけを平叙文で残す＝類型 I）。
  **申告した行為に該当性判断を与えないまま「逸脱なし」と断言する状態を作らない**と明記した。
- **§F-2-1 の類型 I 定義・対象箇所リストに §9-5 申告 2 ⑥ を追加**し、**§11 に 3 項目を新設**
  （申告 2 ⑥ の確定／**§9-3 の禁止 6 項目を 1 件ずつ §9-5 と照合**／弁明文と §9-2 の整合確認）。

**major 2（§9-5 申告 1 ⑥ に伝播リストが無い／§F-2-1 の「全リスト」に漏れ／§F-3 の grep が空振り）**
- **§9-5 申告 1 ⑥ の帰結表の直後に、§2-3・§4-2-1 と同じ様式の「伝播リスト（全リスト）」を
  新設した**（6 行：**§4-4 の Descalzi 行**／**§5-2 データ源表の CELLxGENE 行**／
  **§5-2 の種横断 callout の 2 箇所**／**§6-3-1 の (b) 欄と danger callout**／
  **§9-4 の CELLxGENE 行**（申告としてそのまま残す）／**§9 冒頭の Existing data 選択**）。
  判断 B(2) では §5-2 の行を**削除するだけにせず、「登録前に取得・解析済であるため除外した」の
  1 文を同じ位置に置く**（削除だけでは §9-5 申告 1 との対応が取れなくなる）とした。
- **§F-2-1 の類型 I 対象箇所リストに「§4-4 の Descalzi 行」と「§5-2 の種横断 callout の 2 箇所」を
  追加した**（現行は「§4-4 の**増分 1**」「§5-2 データ源表」のみで、いずれも**別の箇所**である）。
  §11 の該当括弧内列挙も同じ範囲に更新した。
- 🔴 **§F-3 の grep 表の `【判断` 行に `判断次第` を追加した。** 伝播先の 3 箇所は
  「**判断次第で**」という表記であり、`【判断` / `判断 A` / `判断 B` / `判断する` の
  **いずれにも一致しない**（＝3 箇所が残ったまま全項目がヒット 0 件で通過しうる）。
  あわせて「**書式統一（`【選択 A】/【選択 B】` への統一）は分岐の宣言箇所にしか効かず、
  伝播先の『判断次第で』は別途書式を揃える必要がある**」ことを明記した。
- **§11 に検証項目を新設**：⑥ の判断が伝播リストの全行に反映され、
  「⑥ の判断次第で」と読める記述が **6 箇所のどこにも残っていない**ことを個別に確認する。

**major 3（§6-4-1 の「成果物ベース」是正が §7-7 の層クローズ規則に伝播していない／類型分類も欠落）**
- 🔴 **§7-7 の層クローズ規則の発動条件を、§6-4-1 と同一様式で成果物ベースに定義し直した。**
  「層 *l* の実装が完了していない」＝「**凍結手続きが完了した時点**（技術的遅延を認めた場合は
  遅延後の凍結完了日）において、**§6-3-1 (1) の (e) 欄に逐語登録した当該層の per-gene スコア
  出力ファイルが存在しない**こと」と定義し、**判定に PI の裁量はない**と明記した。
  §6-4-1 の「**なぜ『凍結日時点』と書かないか**」の警告も同型で置いた。
- 🔴 **§6-3-1 (1) の記載事項を 4 項目→5 項目に増やし、`(e) 当該層の per-gene スコア出力ファイルの
  パス（逐語）` を追加した**（阻止要件 #1 の記載事項に含める。**(e) が無ければ成果物ベースの
  判定ができない**）。**§0 #1 の行と §11 の #1・#2 チェック項目にも (e) を加えた。**
- **§F-2-1 の類型 II 該当箇所リストに「§7-7 の層クローズ規則」と「§7-7 の技術的遅延（最大 3
  営業日）」を追加**し、**「削除対象に含めない」注記にも両条項を明記**した。
  🔴 **§7-7 が「類型 I（凍結対象の同定手段）と類型 II（層クローズ・技術的遅延）が同居する節」
  であることを、§7-7 本文と §F-2-1 の両方に明示した**（節単位の削除を防ぐため）。
- **§11 の類型 II チェック項目を「7 箇所」→「9 箇所」に更新**（列挙は 11 項目）。
  **§11 に検証項目を新設**：登録文面に残る全ての「凍結日時点／凍結手続き完了時点」の判定条件が
  成果物の有無で一意に決まることを、**§6-4-1 ／ §7-7 の層クローズ ／ §7-7 の凍結対象同定 ／
  §10-7 ／ §10-8 ⑦⑮** について個別に確認する。

**major 4（Description に登録時点で偽になりうる事実断定が残っている）**
- 🔴 **§2-1・§2-2 の「This baseline is not yet implemented at the time of registration.」
  「この baseline は登録時点で未実装である。」を削除し、§6-4-1 の条件規則の要約に置き換えた**
  （英文：*Whether this baseline is available for the main analysis is fixed in advance by a
  pre-committed rule that does not depend on when it is implemented: if the script … and its
  outputs do not exist at the time the freeze procedure is completed, …*）。
  **これにより Description は #7 の実装状態から独立になり、§2 に A/B 分岐を持ち込む必要がなくなった**
  （提案 (1) を採用。分岐を増やさずに閉じる方が安全である）。
  §10-1 の追加ハッシュ条件表 #7 行が「**登録時点で実装済であれば登録時にハッシュを追加する**」と
  明示的に想定していることとの矛盾も、これで解消した。
- **§11 の #7 チェック項目を両側に拡張した**（① 未実装で登録する場合＝保守分岐の一貫性／
  ② **実装して登録する場合＝ハッシュを §10-1 に追加し、Description に実装状態の断定を書き足さない**）。
- **§11 に検証項目を新設**：**Description（英文・和文）の「登録時点の事実断定」を全件洗い出し、
  登録日時点の実態と 1 文ずつ照合する**（`dataVersion 26.06, frozen 2026-08-11`／
  `20 held-out targets`／`k = 50 and 100`／齧歯類データの開示／TargetBench 1.0 の名称と DOI）。

**minor（8 件）**
1. **§10-7 の「凍結日 2026-11-14 の時点で」を「凍結手続き完了時点（§6-4-1 の定義。凍結日
   2026-11-14）」に揃えた**（§10-8 ⑦⑮ と同じ表記。同節内の「凍結日までに実装・実行できなかった
   場合」も同様に揃えた）。
2. **#13（dev gold の二択）を §F-2-1 の類型 I 定義・対象箇所リストに追加し、§11 に個別の
   チェック項目を新設した**（§7-6 末尾の指示形を確定側の平叙文に書き換える）。
3. **§F-3 の grep 表の指示表現に `確定する` / `決める` / `どちらを正とするか` を追加した**
   （「二択で**確定する**」§7-6・#13／「登録前に一意に**決める**」§9 冒頭／
   「**どちらを正とするか**登録前に判断する」§6-2 の FKBP5 注記＝#20 を、既存の検索語が取りこぼす）。
4. **§11 の §F-2-1 括弧内列挙を `#5・#15 行のみ` に限定し、#14・#16 は「無条件（阻止要件）で
   あり A/B 分岐ではないため平叙文のまま残す」と明記した**（分岐として列挙すると清書の実行者が
   条件表示ごと行を落としかねない）。
5. **§4-7 の (c)=0 時の逐語 Methods 文に、⓪（登録直前）の実施を述べる 1 文を追加した**
   （逐語文は単独で読まれるため。「解析フェーズでの実行は 2 回、登録直前の 1 回は登録手続き上の
   実行」という区別も同文中に置いた）。
6. **§4-4 の増分リストの直後に、Description の増分 (i)・(ii) との関係を述べる note を追加した**
   （「Description ではこれを要約して記載する」「逐語一致しないのは意図した省略であり、
   増分の範囲を広げたものではない」「登録文面に置く結論文は §4-4 の逐語文である」）。
7. **TargetBench 1.0 の名称を原典で確認できなかった場合の Description の fallback を、
   §4-4 の warning に事前に定めた**（**名称のみを削り DOI で同定する形に落とす**。英文・和文の
   逐語案を併記。**名称を確認できないことを理由に先行研究への言及自体を削らない**）。
8. **§10-1 の「登録時にハッシュを差し替えるもの」の段落に、#20 の判断で `gold_set.csv` を
   変更した場合は gold 行も差し替える旨を追記した**（→ §0 #4。差し替え対象の列挙が同一節内で
   2 系統に分かれないようにするため）。

### R5（2026-08-31）— 第 5 回査読への対応

査読で指摘された **major 3 件・minor 6 件**に対応した。
**本ラウンドで新たに計算・生成した数値は 1 件もない。** すべて既存の確定値の転記・整合化、
および有限列挙の補完である。**未確定は「未確定」と明示したまま残した**（とくに §9-5 申告 2 の
「k 固定と目視の前後関係」は**未確認**と書き、PI が実際の順序を確認して埋める形にした）。
指摘 3 件はいずれも「**前回の是正が別の場所へ伝播していない＝有限列挙の漏れ**」という同一機序で
あったため、**列挙の補完に加えて、二重管理をやめる構造変更**（§10-8 ①）も行った。

**major 1（§4-4 の増分 1 が §2-3 選択 B と両立しない／伝播リストと §11 に §4-4 が無い）**
- **§4-4 の増分 1 を A/B の 2 通りの逐語文に書き分けた。** B 用は
  「**根拠文献の deny-list の識別子を全件公開すること、および §4-7 の事後の文字列監査**」とし、
  **B では「隔離」という語を用いない**ことを明記した（§4-3 に置く 1 文「遮断機構と取得
  マニフェストは実装しておらず、隔離は §4-7 の事後の文字列監査のみである」と矛盾させないため）。
  本項が**類型 I** であること（清書時に選んだ側だけを残す）を danger callout で明示した。
- **§2-3 の伝播表に「§4-4 の増分 1」の行を追加した**（表は自ら「全リスト」と名乗っており、
  漏れがあること自体が指摘対象になる）。
- **§11 の #5 チェック項目を 6 箇所→7 箇所に更新**し、⑦として §4-4 を加えた。
- **§F-2-1 の類型 I 対象箇所リストに §4-4 の増分 1 を追加した。**
- **§11 に検証項目を新設**：「選択 B を採った場合、『deny-list による隔離を実施した／実装した』と
  読める記述が **§2-1・§2-2 ／ §4-3 ／ §4-4 ／ §5-2 の 5 箇所**のどこにも残っていないことを
  個別に確認した」。

**major 2（§9-5 申告 1 ⑥ の扱いが §9-5・§F-2-1・§11 で食い違う／類型 I リストの漏れ）**
- **§11 の当該項目を「条件文として残した」→「確定した側だけを平叙文で残し、選ばなかった側の
  文と帰結表を削除した（類型 I）」に訂正した。** 両分岐が残ると **§6-3-1 の発現層の入力集合が
  登録文面から一意に定まらない**ことを理由として明記した。判断 B の (2)/(3) についても
  「採った側だけを平叙文で残した」に改めた。
- **§9-5 ⑥ 帰結表の前置きから「§6-4-1 と同じ書式」を削除し**、「本判断は類型 I である」
  「§6-4-1（類型 II）と混同しないこと」と書き換えた。
- **§F-2-1 の類型 I 対象箇所リストに、§4-8（#6）・§9-5 申告 1 ⑥・§10-8 ⑫・§6-6 の
  『(B) で通す場合の必須記載』callout を追加した**（§4-4 とあわせて 5 項目の追加）。
  §11 の §F-2-1 チェック項目の括弧内列挙も同じ範囲へ更新した。
- **§F-3 の grep 表に `【判断` ／ `判断 A` ／ `判断 B` の行を追加した**——
  **§9-5 は `選択` ではなく `判断` という書式を使うため、既存の `選択` 検索では
  「削除し忘れた類型 I」を検出できない。** あわせて「§9-5 の書式を `【選択 A】/【選択 B】` に
  統一するなら本行は不要になる」旨を注記した。
- **§11 に検証項目を新設**：「類型 I の分岐が登録文面に 1 つも残っていないことを、
  §2-3 ／ §4-2-1 ／ §4-4 ／ §4-8 ／ §6-5 ／ §6-6 ／ §9-5 申告 1 ⑥ ／ §10-8 ⑩⑬⑭⑯⑫ の
  全箇所について個別に確認した」。

**major 3（§10-8 ① の列挙が不整合 9 を含まない／表頭が未是正）**
- **§10-8 ① から個別番号の列挙をやめ、「§0 の不整合リスト（本文面作成時点で 9 点）に挙げた
  全項目を反映し、版表記を v2 に統一したファイル」に改めた。** 二重管理をやめ、
  **個数と番号は §0 と §11 の 2 箇所だけで管理する**ことを本文に明記した
  （不整合 9 の新設時に本項が 6・7・8 のまま取り残された前歴も記録した）。
- **§0 の不整合 9 と §11 の是正チェック項目に、表頭の是正を追記した**——内部 §11-7(d) の表頭
  「観察した内容（**構造情報のみ**）」を、本文面 §9-4 と同じ「**原則として構造情報。例外は
  §9-5 に申告する**」に改める。**行のセルだけを直しても表頭が「構造情報のみ」と宣言し続ける
  限り矛盾は解消しない**ことを理由として明記した。
- **§11 に検証項目を新設**：「§10-8 ① の列挙と §0 の不整合リストの項目数・内容が一致することを
  照合した」。

**minor**
- **§11 の類型 II チェック項目の個数を「8 箇所」→「7 箇所」に訂正**（列挙 9 項目のうち
  §10-8 ⑦⑮⑰ の 3 項目を 1 箇所として数えるため）。
- **§F-2-1 の「⚠️ 削除対象に含めない」注記に §10-8 ⑰ を追加**（同節の類型 II 定義段落は
  ⑰ を挙げていたが注記行だけが欠いていた）。§11 の §F-2-1 チェック項目の
  「手を付けていない」列挙にも ⑰ を追加した。
- **疼痛側入力から齧歯類 DRG が落ちていた 3 箇所を修正した**——§4-4 の Descalzi 行を
  「**齧歯類（マウス）の後根神経節（GSE59739）・脊髄後角（GSE103892 / GSE103840）**」に、
  Description 英文の増分 (ii) を `rodent (mouse) DRG and spinal dorsal horn data` に、
  和文を「**齧歯類（マウス）の後根神経節・脊髄後角**データ」に改め、§4-4 の増分 2 も
  「疼痛側の単一細胞データには齧歯類（マウス）の後根神経節・脊髄後角が含まれ」に改めた
  （§5-2 の種列・§2-1 の設計段落と一致させた）。
- **§6-4-1 の発動条件を「時点」から「成果物の有無」に定義し直した**——
  **凍結手続き完了時点**（§7-7 の技術的遅延を認めた場合はその完了日）で
  **(a) `eval/pubmed_cooccurrence_baseline.py` が存在し、(b) その出力が生成されている**か否かで
  機械的に決まる、とした。§7-7 が PubMed クエリを「凍結日当日に 1 回のみ」と定めているため
  「凍結日時点」では同日内の解釈の余地が残ることを理由として明記した。
  **§10-8 ⑦⑮ の条件表示も「凍結手続き完了時点（§6-4-1 の定義。凍結日 2026-11-14）」に揃えた。**
- **§9-5 申告 2 に、主要評価指標（k = 50 / 100）の事前固定と 2026-08-11 の目視との前後関係が
  2026-08-31 時点で未確認であることを明記**し、凍結の `retrieved_at_utc`
  `2026-08-11T03:22:43Z`（`*_meta.json` の実測値）と内部ドラフト起草日が同日であるため
  第三者が順序を判別できないことを書いた。**PI が実際の順序を確認して 1 文で書く**ことを
  §11 のチェック項目にした（**推測で書かない**）。
- **§6-6 の「(B) で通す場合の必須記載」callout を §F-2-1 の類型 I 対象箇所リストに入れた**
  （#14 は阻止要件のため通常は callout ごと削除されるが、リストに無いと清書時に見落とされる）。

**本ラウンドで行っていないこと**
- gold 20 標的の追加・削除、deny-list の識別子の増減、ハッシュ・PMID・DOI の新規記載は
  **一切していない。**
- 内部ドラフトの本体は**書き換えていない**（不整合の是正は §0・§11 の指示として置くに留めた）。

### R4（2026-08-31）— 第 4 回査読への対応

査読で指摘された **major 3 件・minor 9 件**に対応した。
**新たに計算・生成した数値は、`demo/out/figures/` 配下のタイムスタンプ種別の実測 1 件のみである。**
それ以外は既存の確定値の転記・整合化であり、**未確定は「未確定」と明示したまま残した。**

**major 1（§F が 2 種類の分岐を混同していた）**
- **§F-2-1 に「分岐の 2 類型」の定義を新設した。**
  **類型 I（登録前に解決する分岐）** ＝ §2-3 #5 ／ §4-2-1 #15 ／ §4-8 #6 ／ §9-5 申告 1 ⑥。
  清書時に選ばなかった側を削除する。
  **類型 II（事前拘束の条件規則）** ＝ §6-4-1 ／ §10-1 追加ハッシュ条件表の #7 行 ／ §10-7 ／
  §10-8 ⑦⑮⑰ ／ §6-7 ／ §7-6-1 ／ §7-9。**登録文面に条件文としてそのまま残す（削除しない）。**
- **§F-2-1 の削除対象リストから §6-4 baseline 表・§10-7・§10-8 ⑦⑮・§10-1 の #7 行を外した。**
  §11 の §F-2-1 チェック項目の括弧内列挙も同じ範囲に訂正した。
- **§6-4-1・§10-7・§10-8 ⑦⑮ の「【選択 A/B】」表記を条件文の書式に改めた**
  （「凍結日 2026-11-14 の時点で実装・実行されていた場合は…／されていなかった場合は…。
  この分岐は凍結日時点の実装状態のみで機械的に決まり、結果を見て選ぶことはできない」）。
  **これにより §F-3 の grep 対象語（`選択` / `【選択`）に掛からなくなり、機械的検証と両立する。**
- **§0 #7 の行を §6-4-1 に合わせて訂正した**（「(B) を選ぶと」→「登録時に選ぶ性質の項目ではない。
  凍結日時点で未実装であれば自動発動する」）。**§0 前文の総則「(A)/(B) を PI が明示的に選択する」が
  #7 には当てはまらないことを注記した。**
- **§11 に「類型 II の条件規則が条件文として残っていることを 8 箇所について個別に確認した」
  というチェック項目を新設した。**
- §10-8 の「存在しない寄託物を約束しない」分岐表に**類型列を追加**し、§6-4-1 の行を
  「条件表示を削除せず条件文として残す」に改めた。

**major 2（§4-4 の差分主張が §5-2 の登録データ源と矛盾していた）**
- **§4-4 の Descalzi 行を実態に合わせて書き直した。** 「ヒト DRG／脊髄後角」→
  「**ヒト DRG（Tavares-Ferreira 処理済版。＋ §9-5 申告 1 ⑥ の判断次第で CELLxGENE ヒト DRG）と
  齧歯類（マウス）の脊髄後角**を疼痛側、**ヒト大脳皮質 snRNA-seq（GSE144136）**を精神側とする
  末梢–中枢の組合せ。**ヒトの脊髄後角 single-cell データは用いない**」。
  §4-4 の増分 2 も同様に限定した。
- **§2-1・§2-2 の Description に、疼痛側 single-cell が齧歯類データを含むこと・
  ヒトの脊髄後角データを用いないことを明記した。** 増分 (ii) の「ヒトの末梢組織と中枢組織」が
  **ヒト DRG とヒト大脳皮質**を指すと読める形にした。
- **§5-2 のデータ源表に「種」列を追加**し、疼痛側の 5 件を 1 行ずつに分割してヒト／マウスを
  一意に示した。**種横断であることの限界 callout を新設**（オルソログ写像への依存、
  判断 B(2) を採るとヒトの疼痛側が 1 件のみになること）。
- **§6-3-1 (1) の (b) 欄に「種」を必須記載事項として追加**し、**§0 #1 の記載事項と §11 の
  #1 チェック項目にも「種」を加えた**（阻止要件 #1 の記載事項）。
- §11 に「§4-4 と §5-2 の照合」「Description の齧歯類開示」「種横断の限界の明記」の 3 項目を新設。

**major 3（内部 §11-7(d) の Open Targets 行が §9-5 申告 2 と矛盾）**
- **§0 の不整合 callout に第 9 項を追加した**（内部 §11-7(d) は「個別標的のスコアも gold との
  突き合わせも見ていない」と断定するが、内部 §5-2-2 は「合成スコア上位 15 行を表示し
  gold 標的 `OPRM1` / `OPRK1` / `SLC6A4` / `GRIN2B` を目視した」と申告しており**内部ドラフト内で
  自己矛盾している**。2026-08-31 に両節を実測。**本文面 §9-5 申告 2 は §5-2-2 側に従っており、
  勝手に直していない**）。§11 に是正チェック項目を新設し、**「不整合 8 点」を「9 点」に更新**した。
- **§9-1 の導線を「申告 1 および申告 2」に改め**、「recall の算出回数 0 回」に
  「自手法・baseline のいずれについても算出していない。ただし baseline 上位 15 行の目視は
  §9-5 申告 2 を参照」と括弧書きを付した。
- **§9-4 の Open Targets 行に、CELLxGENE 行と同じ書式で 🔴 相互参照を置いた。**

**minor**
- §9-5 ⑥ 判断 B を「3 つをすべて行う」→「**(1) は必ず行う。(2) と (3) は排他の二択**」に書き分けた。
- §4-7 の検索語を固定値「計 132 語」から「**#17 の登録直前再実行時の実測値を転記する**」に改めた
  （#14／R11 で `KNOWN_ALIASES` が縮小して別名数が変わること、`load_known_aliases()` が
  **警告なしに 19 エントリの fallback へ静かに落ちる**ことを併記）。
  **§10-1 の差し替え対象に `eval/audit_gold_contamination.py` を明示的に加えた**（R13 の対象であり、
  現行の「R1〜R12 の対象」という書き方では拾われないため）。
- §4-7 の「実行タイミング（2 回）」を「**計 3 回＝⓪登録直前・①凍結時・②評価直前**」に改め、
  §10-8 ⑨ の表記も揃えた。
- §11 の TargetBench チェック項目を「名指ししたことの確認」から「**Description が述べる 4 点を
  原典で確認し、ベンチマーク名が当該論文中で用いられている名称であることも確認する**」に強化した
  （2026-08-31 の照合で `10.1038/s41598-026-47765-3` の**論題に "TargetBench" の語が含まれない**
  ことが分かっているため、その事実も注記した）。
- §9-5 ① の「2026-07-07 10:06:08」に**タイムスタンプの種別**を明記した——当該 PNG の
  **NTFS 作成時刻（CreationTime）**であり、同 PNG の最終更新時刻は 07-06 13:47:06 のまま、
  `demo/out/figures/` ディレクトリの作成時刻も同一の 10:06:08、同ディレクトリの最終更新時刻は
  10:06:10（**2026-08-31 に実測**）。
- §10-8 ① に「**登録本文**（OSF フォームに入力する本文）と**その詳細版の添付ファイル**は別物である」
  という用語の区別を明記し、§10-3 の "v2" との混同を解消した。
- §11 に「**登録画面で各欄の文字数上限を実測し、清書後の各ブロックが収まることを確認した**」を追加。
- `_前提.md` を更新：完了済み欄の予備デモを「（2026-07-03）」から
  「取得 2026-07-03 ／ 統合・スコアリング・図生成 2026-07-06〜07-07（§9-5 申告 1）」に訂正し、
  `deadlines` を「阻止要件を閉じる作業期限」と「登録日（未確認）」に分けて記載した。

---

### R3（2026-08-31）— 第 3 回査読への対応

査読で指摘された **major 6 件・minor 11 件**に対応した。**新たに計算・生成した数値は 1 つも無い。**
本ラウンドで追加した事実は、すべて **vault 実ファイルのタイムスタンプ実測**、
**内部ドラフト v1.7 の grep 実測**、**内部ドラフト §6-2 の表からの転記**である。
**未確定は「未確定」と明示したまま残し、PI の判断事項は勝手に決めていない。**

> [!danger] 🔴 **本ラウンドで、R2 の是正の中核事実（予備デモの実施日）が誤っていたことが判明した。**
> R2 は「実施日 2026-07-03」を 7 箇所に伝播させていたが、**2026-07-03 はチェックリストの
> frontmatter 日付および WS-D2（識別子照合）の実施日であって、予備デモの実行日ではない。**
> 実測（2026-08-31）：`demo/fetch_data.py` 07-03 22:04:52 ／ `demo/geo_to_h5ad.py` 07-06 20:48:53 ／
> **`demo/scvi_demo.py`（`score_genes` を含む版）07-06 22:43:18** ／
> **成果物 `umap_scvi_integrated.png` の最終更新 07-06 13:47:06**（vault 上に置かれたのは 07-07 10:06:08）／
> **チェックリストの実ファイル最終更新 07-07 10:07:50**（frontmatter の 2026-07-03 は更新漏れ）。
> **この成果物群は GitHub で公開されるため、第三者がタイムスタンプと登録文面を突き合わせられる。**
> §9-5 ① を「取得 07-03 ／ 統合・スコアリング・図生成 07-06〜07-07」に訂正し、
> **根拠が何のタイムスタンプか・実行ログを保存していないこと・図を生成した正確なリビジョンが
> 特定できないこと**を併記した。全 8 箇所を同時に訂正した。

| # | 指摘 | 対応 |
|---|---|---|
| major 1 | §9-5 申告 1 の「実施日 2026-07-03」が実ファイルのタイムスタンプと食い違う | **§9-5 ① を全面改訂**（取得日と実行日を分離／根拠タイムスタンプを逐一併記／**注記 1＝ 2026-07-03 の出所は frontmatter と WS-D2 であり実行日ではない、frontmatter は実ファイル mtime と食い違う更新漏れである**／**注記 2＝ PNG の mtime がスクリプトの mtime より前であり、図を生成したリビジョンは特定できない**）。**§0 #19・§5-2・§6-3-1・§9 冒頭・§9-1・§9-2・§9-4・§11 の全 8 箇所を同時訂正**。§11 に「成果物のタイムスタンプで再確認した」チェック項目を新設。**§9-5 に「①の日付は第三者が検証できるため実測値のみを書く」旨を追記** |
| major 2 | 内部 §11-1・§11-7(d) が §9-5 申告 1 と矛盾するのに §0 の不整合リストに無い | **§0 の不整合 callout に第 6 項を追加**（内部 §11-1 の「実施済みなのは以下のみ」の**排他的列挙**／§11-7(d) の「公開 scRNA-seq＝未実施（ダウンロードしていない）」／**内部ドラフト全文の grep で予備デモへの言及 0 件**／**内部ドラフトは §10-8 ① として同時に寄託される**旨）。**§11 に是正チェック項目を新設**（§11-1 の列挙に追加し、§11-7(d) の行を「CELLxGENE ヒト DRG `.h5ad`＝取得済・解析済」と「それ以外＝未実施」に分割する）。**§10-8 ① を「内部ドラフト」から「登録版 v2 全文」に改称**（§10-3 との字面の衝突を解消） |
| major 3 | #3（universe / N）が #14 と同型の分類漏れ（§6-5・§10-1・§10-8 ④ は無条件、§0 は非阻止、#16 が #3 に依存） | **#3 を §0 の阻止要件に格上げ**。**§0 前文の列挙を「#1・#2・#3・#14・#16・#17 ＋ #5 の位置づけの決定」に改め**、格上げ理由 3 点（(a) 3 節が既に無条件に約束 (b) N は H0(1) の期待値 `k/N` を直接決める (c) **阻止要件 #16 が #3 に依存する**）を明記。**#3 の表の行を更新**。**§6-5 に danger callout を追加**（非阻止へ差し戻す場合は A/B 分岐として全件条件化し「N が凍結されていないため sanity floor の閾値は事後に変わりうる」を明記する）。**§11 に #3 の独立チェック項目を新設** |
| major 4 | 「そのままコピペする文面」と称しながら A/B 両分岐・PI 宛の指示・空欄・wikilink が残り、清書工程が §11 に無い | **§F「登録文面への清書手順」を新設**（§10 と §11 の間）。**F-1＝ 8 つの OSF フィールドごとのコピー用ブロックの作成**、**F-2＝清書の 5 操作**（①選ばなかった分岐と伝播リストの全削除・対象 10 節を列挙／②指示文と査読メタの削除、**ただし限界は平叙文の限界記述に書き換える**・書き換え例 3 件／③ `*（未確定）*` の禁止／④ wikilink の置換／⑤ **§0・§F・§11 は登録しない。ただし (B) の未確定は本体に着地させる**）、**F-3＝清書後の機械的検証**（`未確定` / `選択` / `PI が` / `（未確定）` / `[[` / `内部ドラフト §` で grep）。**冒頭の位置づけ callout を「作業ノート」に改訂**。**§11 に清書チェック 8 項目を新設** |
| major 5 | 予備デモの「帰結」が事前固定されていない（⑥ が「該当する」場合の扱い／層設計・weight への非利用申告） | **§9-5 ⑥ に「両方の帰結を事前固定する」表を新設**（【判断 A】理由を登録本文に残し発現層に用いてよい／**【判断 B】(1) 逸脱記録 (2) 当該 `.h5ad` を発現層の主解析入力から除外 (3) 用いる場合は「発現層の入力は登録前に gold 標的 4 件を含む遺伝子セットで解析済」を Abstract と Methods に明記**。§6-4-1 と同じ書式で**結果を見る前に発動が確定する**）。**§6-3-1 (3) の必須申告を 3 項目から 4 項目に拡張**し、第 4 項として「**予備デモで観察した `neuroinflammation_score` の細胞集団間分布・Leiden 14 クラスタ・`cell_type` 分布を、層の定義・粒度・per-gene 算式・`w_l` の決定に用いていない**」を追加（**なぜ独立の項目が必要か＝ gold_set.csv を開かずに recall@k を押し上げられる経路だから**を warning で明記）。§11 に 2 項目を追加 |
| major 6 | #6（抽出基準）が §0 の表以外どこにも着地していない | **§4-8「文献コーパスからの抽出基準」を新設**（(A) 確定する場合の記載必須 5 項目＝対象種・方向性の要件・エビデンス型・除外する主張の型・critic の負例収集規則／**(B) 事前登録しない場合の逐語の限界文**を §4-8・§6-3-1 の (c) 欄・Methods の 3 箇所に明記）。**申請書 WS-D の「事前登録した抽出基準」という記述との差**と、**現行 Description が該当含意を持たないこと**（実測）を明記。**内部ドラフトにも `抽出基準`/`extraction` が 0 件であり本節が新設であること**を開示。§0 #6 の行を更新し、§11 にチェック項目を新設 |
| minor 1 | §0 前文の阻止要件の等号列挙が、直後の「#5 の決定自体が阻止要件」と噛み合わない | 列挙を「**#1・#2・#3・#14・#16・#17 ＋『#5 の位置づけを一意に決めること』＝この 7 つで全件**」と書き切った |
| minor 2 | §11 の「🔴 阻止要件」の見出しの下に、B を許容する #5 の実装項目が同居 | 見出しを「**登録を止める項目（… #5 は「阻止要件とするか否かの *決定*」だけが阻止要件であり *実装* は阻止要件ではない）**」に改め、#5 の実装項目の先頭に「（**阻止要件ではない**）」を付した |
| minor 3 | §5-3 の 2 つの検出力表で行数が異なる（4 行 対 5 行） | 1 表目に **0.90 / 0.30 の行（片側 G=20 = 0.99、片側 13 クラスタ = 0.89）**を追加して 5 行に揃え、「両表は同じ 5 シナリオを扱う」旨と**内部 §6-2 からの転記である**旨を注記（**値は転記であり計算していない**） |
| minor 4 | 内部 §14 の `PAIN_IDS` に関するチェックリストが実装と食い違う | **§0 の不整合 7 として追加**（v1.5 で決定規則方式に変更済・現行スクリプトに `PAIN_IDS` は存在しない・**登録文面 §6-4 の 7 採用 / 3 除外は `*_meta.json` と完全一致するため実害は無い**）。§11 の不整合チェック項目を 5 点→8 点に更新 |
| minor 5 | 内部 §4-2-3 の「（未作成）」と内部 §8 の凍結済ハッシュが同居 | **§0 の不整合 8 として追加**（実ファイルが存在し `2a1f3be6…` がディスク値と一致することを 2026-08-31 に実測） |
| minor 6 | §0 の不整合 5 が、内部 §8 の表が既に実行可能な形になっている事実を踏まえていない | 不整合 5 を「**§5-3 の規定文と §8 の表の記載が食い違っている。矛盾しているのは §5-3 の規定文である**」という形に書き直し、§8 の表の現行記載（「凍結日に取得し v2／Results に記載」）を明示 |
| minor 7 | §10-8 ① の「内部ドラフト」表記が §10-3 と字面で衝突 | **「登録版 v2 全文（和文・英語版）」に統一**し、内部ドラフト v1〜v1.7 そのものは寄託しない旨・不整合 6/7/8 を反映した版を寄託する旨を明記（major 2 と同時対応） |
| minor 8 | §2-3 選択 B のとき、§4-3 に「遮断は未実装である」と積極的に書く指示が無い | 伝播表の §4-3 行を「**削除し、代わりに『deny-list の遮断機構と取得マニフェストは実装しておらず、隔離は §4-7 の事後の文字列監査のみである』の 1 文を同じ位置に置く**」に改訂（削除だけでは約束 1・3 が残り未実装であることを読み取れないため）。§11 の #5 チェック項目にも反映 |
| minor 9 | §10-8 ⑰・§10-9（GitHub 公開）に、登録当日に公開できなかった場合の分岐が無い | **⑰ に保守分岐を事前固定**（逸脱として §10-3 に記録／公開予定日を登録本文に記載／公開後にコミットハッシュを OSF のプロジェクト側へ追記／「公開した」と書いて公開しない状態は作らない）。**§10-9 のコード行からも参照** |
| minor 10 | OSF "Existing data" 欄の選択肢名が実フォームの文言と対応しているか未確認 | §9 冒頭 callout に「**選択肢名は作成時点の想定であり、フォームの文言との一字一句の対応は未確認である。この欄は機械可読の単一値として永久に残る**」と明記し、**§11 のチェック項目に「登録画面で実際の選択肢文言を読んだうえで確定した」を追加** |
| minor 11 | （検証結果）ハッシュ 9 件・gold 20/13/14・deny-list 53 識別子・検索語 79/132・OT 6,406/260・EFO 7/3 等は全件一致、捏造 0 件 | **変更なし**（数値には一切触れていない） |

**このラウンドで新たに確定した事実**：(a) 予備デモ関連ファイルの**実タイムスタンプ 5 件**、
(b) 内部ドラフト v1.7 に予備デモへの言及が**0 件**であること（grep 実測）、
(c) 内部 §11-1・§11-7(d)・§14・§4-2-3 の**記載内容**。
いずれも**既存ファイルの読み取りであり、生成した数値ではない。**
**PI の判断に委ねた事項**（R2 から継続＋本ラウンド追加）：#5 の阻止要件性（不整合 4）／
内部 §5-3 の規定文の是正（不整合 5）／**内部 §11-1・§11-7(d) の更新（不整合 6）**／
**内部 §14 の `PAIN_IDS`（不整合 7）**／**内部 §4-2-3 の「（未作成）」（不整合 8）**／
§7-7 の凍結対象の代替同定規則の採否／**§9-5 申告 1 ⑥ の分岐選択（判断 A / B、B なら (2)/(3)）**／
**#3 を阻止要件のままとするか（本文面は阻止要件として書いた）**／**#6 の (A)/(B) の選択**。

### R2（2026-08-31）— 第 2 回査読への対応

査読で指摘された **major 5 件・minor 8 件**に対応した。**新たに生成した数値は 1 つも無い。**
本ラウンドで本文に追加した事実は、すべて vault 実ファイル
（`実装チェックリスト_単一細胞予備デモ・公開データ整備.md` / `demo/scvi_demo.py` /
`eval/validate_ranking.py` / `_前提.md`）と内部ドラフト v1.7 からの**転記または実測**である。
**未確定は「未確定」と明示したまま残し、PI の判断事項は勝手に決めていない。**

| # | 指摘 | 対応 |
|---|---|---|
| major 1 | 2026-07-03 完了の単一細胞予備デモが未申告で、§9-4 は「未実施」と断定していた | **§9-5 に「申告 1」を新設**し、①実施日 2026-07-03 ②データセット正式名・CELLxGENE collection URL・PMC8626086・6 ドナー ③実行処理（scVI 統合／Leiden 14 クラスタ／`cell_type` 注釈／`score_genes`）④**スコア遺伝子 12 件の全リストと、うち gold 該当 4 件（TNF・IL6・IL1B・P2RX7）／CCL2 が gold の CCR2 のリガンドであること** ⑤観察内容（`neuroinflammation_score` を色付けした UMAP を目視した事実を含む）⑥**§9-3 該当性の暫定判断と理由（境界事例である旨・PI が確定する旨）**を記載。**§9-4 の当該行を「取得済・解析済」に改め**、他の scRNA-seq／snRNA-seq を別行に分離。**§9-1 に相互参照**、**§5-2 表に注記**、**§6-3-1 に「層の入力が登録前に解析済かを (b) 欄に明記する」danger callout**、**§0 #19 を全データ源に拡張**、**§11 にチェック 2 項目**を追加 |
| major 2 | #15（版ログ・マスクラッパ）が未実装なのに §4-2・§7-7・§10-8 ⑯ が無条件に約束していた | **§4-2-1 を新設**し #5 と同型の **A / B 分岐＋伝播リスト（5 箇所）**を設置。§4-2 の統制箇条書きと限界申告 1・2 を条件化し、**内部 §10-1-2 の逐語文「開発者の記憶による gold 標的の目視という経路は統制されていない」を B の必須記載として移植**。**§7-7 に B のときの凍結対象の代替同定手段**（凍結日当日に `out/pipeline_ranking.csv` の SHA-256 とファイル更新時刻を凍結記録へ転記）を明記し、**これが本文面の新規提案であり内部ドラフトに規定が無いこと・PI が採否を判断すべきことを warning で開示**。§10-8 ⑯・§10-1 のハッシュ追加リストを条件化。§11 にチェック項目を追加 |
| major 3 | #7（共起頻度 baseline）が未実装なのに Description・§10-7・§10-8 が無条件に約束し、§6-4 の条件付き主張規則に「算出できなかった」分岐が無かった | **§6-4-1 を新設**し、**凍結日までに実装・実行できなかった場合は「既存アプローチを上回る」といかなる場合も主張せず、主張を「Open Targets を上回る」に限定し、知名度で説明されうる旨を Abstract と Discussion の双方に明記し、未実装を §10-3 に逸脱記録する**保守分岐を事前固定（PI の裁量を残さず、凍結日時点の実装状態のみで発動が決まる）。**Description の英文・和文の「regardless of outcome」に同じ保守分岐を併記**。§10-7 の「3 本」と §10-8 ⑦⑮ を条件化。**内部 §5-3 の `out/cooccurrence_query_pmids.txt` のハッシュ登録時期の矛盾**を §0 の不整合 5 として PI に差し戻し、§10-1 に「本リストに入れていない」理由を note で明記 |
| major 4 | 阻止要件の定義が自己矛盾（§0 前文「#5 は (B) を選べない」対 §2-3「選択 B」）／#14 の分類漏れ | **§0 前文を全面改訂**：阻止要件を **#1・#2・#14・#16・#17** とし、**#5 は「阻止要件とするか否かの決定自体を阻止要件」**とした（内部 §14＝阻止要件／§4-2-3＝fallback 可の矛盾を**勝手に解消せず PI に一意な決定を要求**）。**不整合 callout に第 4 項（§14 対 §4-2-3）を追加**。**#14 を阻止要件に格上げ**（§6-6・§10-1 が既に無条件に「登録前に置換する」と書いており、非阻止のままでは §0 と両節が矛盾するため）。**§6-6 に、非阻止へ差し戻す場合の代替措置文**（「gold 標的の別名のみを解決する非対称な表を用いており recall@k を系統的に押し上げる」を §6-6・Methods・Abstract の 3 箇所に明記）を追加。§0 の #5・#7・#14・#15 の各行も更新 |
| major 5 | §2-3 の「全リスト」に漏れ（§10-1・§4-7） | **伝播表に 2 行を追加**：**§10-1**（B では `eval/test_denylist_blocking.py` とパイプライン側遮断モジュールを「登録時にハッシュを追加するもの」から削除／`eval/verify_manifest_vs_denylist.py` に「取得マニフェスト未実装のため実行しない」注記）、**§4-7**（除外対象リストから「取得マニフェストと遮断ログ」の行を削除、または「選択 A の場合に限る」と条件化）。§4-7 本文と §10-1 の該当箇所も同時に条件化し、**§11 の #5 チェック項目にも同じ 2 箇所を追加** |
| minor 1 | §10-1 の凍結ハッシュ 9 件・deny-list 53 識別子・gold 20/13/14・EFO 採否・6,406/260 の実測一致 | **問題なしとの査読結果。変更なし**（数値は一切触っていない） |
| minor 2 | Title の "Reproducible" と §10-1 の「再実行可能性は保証されない」の緊張 | **Description（英文・和文）に 1 文を追加**：「reproducible は**評価段階**（凍結ランキング→凍結済み指標コード→報告数値）を指し、**LLM エージェントが非決定的である生成パイプラインの再実行を指すものではない**」 |
| minor 3 | 内部 §4-7 の「(c) が 0 件だった場合の逐語文言」が未移植 | **§4-7 に important callout として逐語移植**（(c) が 1 件以上なら実件数に置き換えたうえで逸脱記録と影響評価を併記する旨も含む） |
| minor 4 | §5-2 の scRNA-seq / snRNA-seq / GWAS の取得日・SHA-256 が #19 にもチェックリストにも無い | **#19 の対象を §5-2 の全データ源 (a)〜(e) に拡張**し、**§11 にチェック項目**を追加 |
| minor 5 | §5-3 の検出力表（McNemar 2 本）と §8-1 の成功判定（4 本）の対応が不明瞭 | §5-3 に **「対ランダムの 2 本は棄却確率が事実上 1 であるため、同時検出力は McNemar 2 本の同時棄却確率で近似できる」** の 1 行を追加（§8-2 と対応づけ） |
| minor 6 | §10-11 の Registration template が未確定のまま書かれている | **「未確定。登録前に一意に確定する」と明示**し、本文書の節分けが OSF Preregistration の欄立てに合わせてあることを注記。**§11 にチェック項目**を追加 |
| minor 7 | `_前提.md` の `PAIN_IDS` に関する記述が古い | **`_前提.md` を更新**（`PAIN_IDS` 定数は存在せず、決定規則が `opentargets_baseline.py` に実装され採否監査が `*_meta.json` に記録される方式に v1.5 で変更済であることを反映）。**登録文面には影響しない** |
| minor 8 | §4-4・§4-5 の DOI が本レビューでも未照合 | **変更なし**（現行の fallback＝「照合できなかったものは行ごと削除せず『著者・年・媒体は未照合』と注記」が適切との査読結果。§11 のチェック項目も現行のまま） |

**このラウンドで新たに確定した数値・事実**：実測で確認したのは
(a) 予備デモの実施内容（実施日・データセット・処理・シグネチャ 12 遺伝子・gold 該当 4 件）、
(b) `KNOWN_ALIASES` の写像先が自己写像 `IL6R` を除きすべて gold 20 標的であること、の 2 点である。
いずれも**既存ファイルからの読み取りであり、生成した数値ではない。**
**PI の判断に委ねた事項**：#5 の阻止要件性（不整合 4）／`out/cooccurrence_query_pmids.txt` の
ハッシュ登録時期（不整合 5）／§7-7 の凍結対象の代替同定規則の採否／§9-5 申告 1 ⑥ の最終判断。

### R1（2026-08-31）— 初回査読への対応

査読で指摘された **major 10 件・minor 10 件**に対応した。**数値・ハッシュ・識別子は
すべて内部ドラフト v1.7 または vault 実ファイルからの転記であり、新たな数値を生成していない。**
**未確定項目は「未確定」と明示したまま残し、埋めたふりをしていない。**

| # | 指摘 | 対応 |
|---|---|---|
| major 1 | 確認的仮説の「介入」（証拠層一覧・統合 weight）が未確定のまま登録できる建て付け | §0 前文に「**阻止要件と表示した項目は (A) のみ**」を追記し、**#1・#2 を阻止要件に格上げ**（(B) を廃止）。**§6-3-1 を新設**し、内部 §7-1-1 の記載必須 4 項目（層ごとの (a)〜(d)／`w_l` の数値／由来の (a)(b) 様式申告／層粒度の凍結）を登録フィールドとして構造化。§3-1・§4-1・§7-1 の「Design Plan で定義する構成」を**§6-3-1 への実参照**に書き換え |
| major 2 | §2-3 の A/B 選択が §4-3・§5-2・§10-8・Description と整合していない | §2-3 に**伝播リスト（全 5 箇所）**を追加。§4-3 約束 2・§10-8 ⑩⑬⑭・§7-7 を**「選択 A の場合に限る」と条件化**、§5-2 表を A/B 併記に変更。**Description 増分 (i) は B でも履行可能な文言**（「識別子を全件公開する deny-list」）に書き換え、遮断実装への言及は A の追記文へ移した |
| major 3 | 共起頻度 baseline の一意判定規則・条件付き主張規則が登録文面から欠落 | §6-4 に内部 §5-3 の**2 つの callout を移植**（両 k で点推定の優越かつ p<0.05／片方の k のみなら「上回らなかった（k=◯ でのみ）」／**成功判定を満たした場合でも適用**／「成功」と「既存アプローチを上回る」は別の主張）。§6-4 表に**tie 処理が主解析と同じ全順序規則**である旨を追記。§8-3・§10-7 からも参照 |
| major 4 | 汚染監査が登録文面に事実上存在しない | **§4-7 を新設**（検索語 132 語の内訳／語境界の実装／出力・provenance／終了コード／**実行タイミング 2 回**／**報告値＝除外後ヒット件数**／**0 件でも報告**／分類 (a)(b)(c) の手続き／`PMID_RE` の既知の限界／除外対象と理由）。**逐語実行コマンドを §0 #17（阻止要件）**として追加し、§11 チェックリストにも入れた |
| major 5 | `補遺_recoverable判定記録.md` が未作成である事実がどこにも書かれていない | **§0 #18 を追加**。§6-2 に danger callout（再現不能である旨・登録前の再実行手続き・判定が変わった場合の差分記録・**再実行できない場合は §7-5 に限界を明記**）、§7-5 に同旨の warning、§10-8 ⑫ に未作成である旨を追記 |
| major 6 | gold 標的の事後除外条件が登録文面に無い（OSF の exclusion criteria 欄が空になる） | **§6-7「除外基準」を新設**。内部 §4-4 の 3 条件（撤回／プレプリント依拠標的の査読版での撤回・大幅変更／帰属誤り）と「**該当時は逸脱に記録し、当該標的を除外した感度分析を併記する。主解析は登録時 gold のまま差し替えない**」を明記。内部 §11-2 の適格条件・エラー停止条件も同節に集約 |
| major 7 | §10-1 が「9 件すべて一致を確認」としているが、R11 により `validate_ranking.py` は必ず値が変わる／既知欠陥が未開示 | success callout を **warning に変更**し「2026-08-31 時点の実測値であり、**R11・R14 実施後に再計算して登録する**」と明記。**「登録時にハッシュを差し替えるもの」の節を新設**。§6-3 に**内部 §8-1-1 の既知欠陥 (a) `IL6R` 自己写像・(b) 大小文字検査**と解消手段 R11(i)(ii) を開示し、**R14 の通過を阻止要件**として明記 |
| major 8 | 同時検出力が定性記述のみ | §5-3 に内部 §6-2 の**同時検出力の表**（単一 k／上限＝完全相関／下限＝正の関連仮定の p²／無仮定の Fréchet 下界）を転記し、**4 つの事前宣言**（0.21〜0.46／不成功は効果の不在の証拠ではない／仮定を明示した区間で提示／**観測検出力を事後に計算しない**）を登録文面に含めた |
| major 9 | §7-6 段階 (ii) の独立再実行 3 本の中身が未記載 | **§7-6-1 を新設**し、内部 §8-2-1 の目的・再実行条件・報告統計（全値・最小・最大・SD・上位 100 件 Jaccard）・**「最も良い回を主解析にしない」拘束**・**Abstract 記載義務**・**未実施時の申告義務**を移植。§3-3 の探索的な問いに再実行を追加し、§10-8 に ⑱ として寄託物を追加 |
| major 10 | §4-4 の DOI fallback が先行研究の同定情報を消す／Description が先行研究を名指ししていない | §4-4 の fallback を改訂（**行ごと削除しない**。照合できないものは「著者・年・媒体は未照合」と注記し同定可能な最小情報は残す）。**Description の英文・和文の双方に TargetBench 1.0 を名指しで追加**（Claude-Opus-4 を含む LLM 群との比較・同規模の HGNC universe）。増分は PI 合意どおり (i) 統制条件・(ii) 併存ペアの 2 点に限定したまま |
| minor 1 | 「18 文献」と「出典 14 件」の関係が未説明 | §4-3 に note callout（17 報＋FKBP5 姉妹文献 1 報＝18 文献／`source_id` ユニーク 14 件はその部分集合／置換検定の主ブロックは後者）を追加 |
| minor 2 | `eval/README.md` にはハッシュが 8 件しかない | §10-1 の callout で**実測に基づき明記**し、登録前に README へ `frozen/opentargets_baseline_26.06_meta.json` の 1 行を追加する旨をチェックリスト化 |
| minor 3 | §2-3 の追記文が英語のみ | **A / B それぞれの和文追記文を追加**し、「英文と同時に追記する」と明記 |
| minor 4 | §4-5 の GSE246443 / GSE213982 が層候補と誤読されうる | §4-5 に danger callout（**主解析の層には含めない**／含めるなら §6-3-1 に確定記載する以外にない／追加解析はすべて探索的）を追加 |
| minor 5 | §9-4 の更新がチェックリストに無い | §11 に項目を追加 |
| minor 6 | `eval/README.md` の登録版一致がチェックリストに無い | §11 に項目を追加（実行コマンド例の `--fix-case` 廃止を含む） |
| minor 7 | PubMed / PMC OA スナップショット取得日が未確定リストに無い | **§0 #19 を追加**し、§5-2 表からも参照 |
| minor 8 | 内部ドラフトの版表記が混在 | §11 の該当項目に、現状（frontmatter v1.7・見出し v1.4）と統一対象を明記 |
| minor 9 | §0 前文の二択と「阻止要件」表示が自己矛盾 | 前文に「**阻止要件は (A) のみ**」を明記し、該当項目（#1・#2・#5・#16・#17）を列挙 |
| minor 10 | FKBP5 の `source_id` が実 CSV と内部 §4-4 で食い違う | **§0 #20 を追加**（実測値と内部規定の双方を併記）。§6-2 に note callout、§11 にチェック項目を追加。**勝手に CSV を変更していない** |

**このラウンドで新たに確定した数値・事実はない。** 実測で確認したのは
(a) `eval/README.md` のハッシュ記載が 8 件であること、(b) `gold_set.csv` の FKBP5 行の
`source_id` が bioRxiv DOI であること、の 2 点のみであり、いずれも**判断を PI に委ねる形で
未確定リストに記載**した。
