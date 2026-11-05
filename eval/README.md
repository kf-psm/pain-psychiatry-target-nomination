# eval/ — recall@k 評価ハーネス

Direction B の成功指標（recall@k）を算出・検定する。**事前登録の対象**であり、
2026-09-01 の解析開始前に凍結する。設計判断の根拠は
[[Project/研究費/Claude Science/事前登録_解析計画_v1.md]] を参照。

## ファイル

| ファイル | 役割 | 凍結 |
|---|---|:--:|
| `gold_set.csv` | held-out 正例 20標的 / 13クラスタ / **14出典**（**封印**） | ✅ |
| `recall_at_k.py` | 指標・統計検定・provenance 記録 | ✅ |
| `opentargets_baseline.py` | 比較対象（OT association score の幾何平均） | ✅ |
| `validate_ranking.py` | パイプライン出力の契約チェック・ID名寄せ | ✅（v1.3 で凍結対象に追加。§8） |
| `denylist_gold_sources.txt` | gold 根拠文献の遮断リスト（18文献/53識別子。§4-2-1） | ✅ |
| `audit_gold_contamination.py` | 汚染監査（§4-7） | ✅ |
| `verify_manifest_vs_denylist.py` | 取得マニフェスト×deny-list 突合（URL照合付き。§4-2-3） | ✅ |
| `frozen/opentargets_baseline_26.06.csv` | **凍結済 OT baseline**（6,406行 / 非ゼロ260。§5-2-2） | ✅ |
| `frozen/opentargets_baseline_26.06_meta.json` | 上記の取得条件（dataVersion 26.06 / apiVersion 26.6.3 / 疼痛側 EFO 7件の導出） | ✅ |
| `universe_protein_coding.txt` | **母集団 N=19,299**（HGNC complete set の Approved × protein-coding） | ✅ |
| `hgnc_alias_map.tsv` | **一般の別名表 41,434件**（gold 標的のみを収録する非対称表を置換。§9-3） | ✅ |
| `build_hgnc_alias_map.py` | 上記2ファイルの生成スクリプト（衝突規則 R1〜R4） | ✅ |
| `universe_alias_provenance.json` | 母集団・別名表の来歴と `gold_check`（gold 20標的の母集団在籍・不在0） | ✅ |
| `denylist_filter.py` | **deny-list 遮断モジュール本体**（取得層に組み込む。§4-2-1） | ✅ |
| `test_denylist_blocking.py` | 遮断機構の単体テスト（**7/7 PASS**） | ✅ |
| `test_smoke_full_universe.py` | **universe 全件スモークテスト**（**10/10 PASS**）。凍結コードで登録した解析が母集団全件で完走することの実証 | ✅ |
| `l1_claim_filter_sensitivity.py` | **登録外の追加解析（探索的）**の入力を作る：文献層の主張の表に、読みの途中で定めた 2 つの規則（同じ文の観察だけで両側＝#19／同じ論文・同じ側の支持がある反証＝#20。規則は 2026-11-04、L1 の点を一度も計算していない時点で確定）を機械的に当てはめ、書き換えた表だけを別のフォルダに置く。主解析の `out/` と版ログには書かない。評価の段階 (i) の後に §7-6 の段階 (iii) として使う | 登録後に追加（2026-11-05） |
| `test_l1_claim_filter_sensitivity.py` | 上記のテスト（作り物の表だけ・**8/8 PASS**） | 登録後に追加（2026-11-05） |
| `l1_correct_alias_symbols.py` | 文献層の点の計算が照合で止まったとき（ヒトの所見の遺伝子が HGNC の旧名・別名）に、**書き写しを直して再実行する**（事前登録 §6-3-1 L1 の補足 3）ための写しを作る。別名表どおり公式記号に機械的に置き換えるだけで、採否・側・種類は変えない。Claude Science が書いた元の表には書かない | 登録後に追加（2026-11-05） |
| `test_l1_correct_alias_symbols.py` | 上記のテスト（作り物の表だけ・**5/5 PASS**） | 登録後に追加（2026-11-05） |

> [!important] `test_smoke_full_universe.py` は `gold_set.csv` を**読まない**
> 事前登録は「`gold_set.csv` を読み込むプロセスの起動回数」に上限を課し、
> **開発期間中は 0 回**と定めている。スモークテストが gold から必要としているのは
> 「recall@k のコードパスが完走すること」だけで、**本物の gold である必要はない**。
> そこで**母集団から決定論的に選んだ合成 gold（20件・salt 付き SHA-256 順）**を用いる。
> テスト自身が起動した全サブプロセスの引数を監査し、`gold_set.csv` が引数に
> 現れないことを **T9 で assert する**。
>
> ⚠️ ファイルの atime では判定していない。Windows は NTFS の最終アクセス時刻更新を
> 1 時間単位にスロットリングするため、直前に gold を読んでいた場合に**誤って合格する**。
>
> **経緯**：当初実装は `--no-gold` オプションを備えていたが、`recall_at_k.py` が `--gold` を
> 必須引数としていたため**分岐の両側で gold を渡しており機能していなかった**
> （1 回の実行で 3 プロセスが gold を読んでいた）。入力は全て合成でありスコアは
> シンボルの SHA-256 由来＝実パイプラインと無関係だったため情報漏洩は無かったが、
> **規則の文面に実装が従っていない**状態だったため、2026-10-09 に
> 「実行ログで会計を合わせる」のではなく**gold を読まない構成に作り替えて**解消した。

## 出力フォーマット契約（自手法のランキング）

パイプラインは**この形式で** `ranking.csv` を出力すること。

```csv
symbol,score,ensembl_id,evidence_layers,provenance_id
P2RX7,0.94,ENSG00000089041,"expression;genetics",run20260915_0412
TNF,0.91,ENSG00000232810,"expression;literature",run20260915_0413
```

| 列 | 必須 | 規則 |
|---|:--:|---|
| `symbol` | ✅ | **HGNC公式シンボル・大文字**。重複禁止。旧名/別名は解決済みであること |
| `score` | ✅ | float。**高いほど上位**。全件同値は不可 |
| `ensembl_id` | 任意 | `ENSG…`。将来の名寄せ検証用 |
| `evidence_layers` | 任意 | `;` 区切り。三層三角測量の由来 |
| `provenance_id` | 任意 | agent history への参照キー（監査証跡） |

> ⚠️ **旧名を出したまま評価に入れない**。`P2X7`→`P2RX7`、`FKBP51`→`FKBP5`、
> `NR2B`→`GRIN2B`、`TrkB`→`NTRK2`、`TNF-alpha`→`TNF` 等は gold と一致せず、
> **実際は当てているのに recall が下がる**（性能の過小評価をバグとして埋め込む）。
> `validate_ranking.py` が既知の別名を検出して停止する。
>
> ⚠️ **v1.3 の改修 R11 で名寄せを一般表に置換する予定**：現行の `KNOWN_ALIASES` は
> **gold 20標的の別名のみ**を収録しており、非 gold 遺伝子の表記ゆれが解決されない
> （gold だけ確実に拾い競合は脱落させる非対称＝recall@k を系統的に押し上げる）。
> HGNC の `alias_symbol`/`prev_symbol` から生成する `hgnc_alias_map.tsv` を全行に
> 一律適用する形に置き換える（事前登録文書 §9-3）。

## 実行手順

```bash
# 0) API疎通（初回のみ。GraphQLスキーマ確認）
python opentargets_baseline.py --smoke

# 1) OT baseline は 26.06 で凍結済み（再取得しない。§5-2-2）
#    → frozen/opentargets_baseline_26.06.csv をそのまま使う

# 2) パイプライン出力の契約チェック（エラーなら評価に進まない）
python validate_ranking.py out/pipeline_ranking.csv --gold gold_set.csv

# 3) recall@k 評価
python recall_at_k.py \
    --ranking  out/pipeline_ranking.csv \
    --baseline out/opentargets_baseline.csv \
    --gold     gold_set.csv \
    --universe out/universe_protein_coding.txt \
    --k 50 100 --out out/recall_report.json
```

## 出力の読み方

```
recall@50   = 0.600 (12/20)  random=0.00250 p=1.77e-27 | OT=0.000 diff=+0.600 [+0.400,+0.800] McNemar p=0.000488
```

- `random=` … ランダム順位での期待 recall（**= k/N**、正例数に依存しない）
- `p=` … 超幾何分布による**厳密**検定（対ランダム）
- `OT=` … Open Targets baseline の recall
- `diff=[…]` … recall 差のブートストラップ95%CI
- `McNemar p=` … 同一 gold 上の**対応のある**厳密検定（対 baseline）

**成功基準**：**4本の帰無仮説の同時棄却**（交差和集合検定 IUT）＝ 対ランダム（超幾何・**片側** exact）
と 対 Open Targets（McNemar・**片側** exact）を、**k=50 と k=100 の双方**で α=0.05 で棄却すること。
詳細は事前登録文書 §2-1／§2-2／§6-1 を参照（**両側検定は用いない**。参考値として併記のみ）。
なお対ランダムは **sanity floor** であり、実質的な検定は McNemar 2 本である（§2-2）。

## 必ず併記するもの（恣意性の排除）

| 併記項目 | 理由 |
|---|---|
| **主解析は「全順序」**（同点は固定 salt 付き SHA-256 昇順で決定論的に解消）。tie = 両群 pessimistic（下界）/ 両群 optimistic（上界）は**感度分析**として併記 | 同順位の扱いだけで baseline が 0.000↔0.300 と変動する実測あり。**全順序と optimistic/pessimistic は排他**（事前登録文書 §2-1・§5-2-1・§9-2） |
| クラスタ潰し（**全13クラスタ**をそれぞれ1件に潰す） | 単一文献由来クラスタの多重計上による過大評価を防ぐ |
| **出典単位の潰し（`source_id` の14件基準）** | gold 20標的の相関の実体はクラスタではなく出典であるため（§9-4） |
| **副次解析（`recoverable=yes` の16標的／`no` の2標的を除く18標的）** | 証拠アクセスの非対称への対処（§4-6-1） |
| **共起頻度 baseline（知名度交絡の対照）** | recall@k が文献上の知名度で説明されうるかの対照（§5-3）。Abstract 併記義務あり |
| **`n_nonzero_ours`・0点同点塊由来のヒット件数** | ノミネート集合の非ゼロ制約と recall の由来を明示するため（§7-3(a)・§11-3） |
| SLC6A4 除外時 | 精神側根拠が特性レベルで弱い（`psych_evidence=weak`） |

## provenance

`recall_at_k.py` は実行のたびに gold set・コード・入力の **SHA-256** をレポートJSONに
記録する。**事前登録時のハッシュと一致すること**をもって、事後改変が無かったことを示す。

現在の凍結対象ハッシュ（2026-10-22 に現物から再計算。`gold_set.csv` の行は登録文書の登録値。現物との照合は登録当日の手順で 1 回だけ行う）:

```
gold_set.csv                                 06adf91b3e35c017fb9675ad80a7b3cd5745bdc440141c36d0e153711f15beb5
recall_at_k.py                               197f470253051603a5fab1dea2fceca403cb6475596e630cbf471aed7e531a17
opentargets_baseline.py                      130d5bb2b0cf0437996a4eb7ece288818b9efd76825fce5f5f9e81d2c2ac83f5
validate_ranking.py                          553036e773b489f9b30f953e3a376966ee69a8d03a2987da56391fa06027a51a
denylist_gold_sources.txt                    7f4751dcc6c65e2b6492894989b4556747b78a0410aa2cf8abce62c7569423f1
audit_gold_contamination.py                  63e2d2983d16702cc944839910380ef5aa26f53920c3d1f3d5a1b8d193e3f978
verify_manifest_vs_denylist.py               e3a757a1dbb536b15ab590c3ff080057a4f29bce08c25958fc428a9f5b7736d5
check_registered_hashes.py                   c00b60be80b82854320f507808c32b62ba752ef3042fc78a6a00b96198499fbf
frozen/opentargets_baseline_26.06.csv        8ce95928ca0ad2370f4b9aa274fe07971fcf0db38a18747552735bfc97044a40
frozen/opentargets_baseline_26.06_meta.json  723f697792645013f89aa70c1886aba0df42e7573153b7fbc22764a79cbaae71
```

> 正典は OSF 登録文の §10-1（全ファイルの SHA-256 を載せる）である。本 README と食い違った場合は登録文が正である。
> 登録文に載っているかの照合は `python eval/check_registered_hashes.py --draft <登録文>` で行う（README・gold_set.csv は照合の対象外）。

## パイプライン側の取得ゲート（`pipeline/`）

遮断は**取得ツールの内部ではなく証拠コーパスの境界**に置いている。
`pipeline/retrieval_gate.py` が証拠コーパスへの唯一の入口であり、通過レコードに
証印 `_gate` を付す。スコアリングは `out/corpus_records.jsonl` のみを読み、
`assert_gated()` で証印を検査する（証印の無いレコードが 1 件でもあれば停止）。

> [!important] なぜ Claude Science の取得層を書き換えないのか
> `~/.claude-science/runtime/<version>/skills/` は**アップグレードで削除・置換される**
> （2026-10-09 実測：8 月に導入した 0.1.41 のディレクトリは既に存在せず
> `0.1.60-release` の 1 世代のみ）。`orgs/<uuid>/skills/` も同期で上書きされる。
> `literature-review/kernel.py` へのパッチやバージョン固定の import は、
> **次の更新で黙って失効する**。阻止要件にこの構成は使えない。

| ファイル | 役割 | 検証 |
|---|---|---|
| `pipeline/retrieval_gate.py` | 証拠コーパスへの唯一の入口。fail closed（deny-list が読めない／0 件なら例外） | — |
| `pipeline/test_retrieval_gate.py` | 単体テスト（ネットワーク不要） | **13/13 PASS** |
| `pipeline/SKILL.md` | Claude Science に読ませる取得規約 | — |

**限界**：エージェントが deny-list の文献を `web_search` や MCP 経由で**読むこと自体**は
防げない。保証されるのは「**コーパスに入らない＝スコアに入らない**」ことまでである。
混入の検知は `audit_gold_contamination.py` が担う（予防・保証・検知の3層）。
