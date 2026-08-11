# eval/ — recall@k 評価ハーネス

Direction B の成功指標（recall@k）を算出・検定する。**事前登録の対象**であり、
2026-09-01 の解析開始前に凍結する。設計判断の根拠は
[[Project/研究費/Claude Science/事前登録_解析計画_v1.md]] を参照。

## ファイル

| ファイル | 役割 | 凍結 |
|---|---|:--:|
| `gold_set.csv` | held-out 正例 20標的 / 13クラスタ（**封印**） | ✅ |
| `recall_at_k.py` | 指標・統計検定・provenance 記録 | ✅ |
| `opentargets_baseline.py` | 比較対象（OT association score の幾何平均） | ✅ |
| `validate_ranking.py` | パイプライン出力の契約チェック | — |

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

## 実行手順

```bash
# 0) API疎通（初回のみ。GraphQLスキーマ確認）
python opentargets_baseline.py --smoke

# 1) baseline 構築
python opentargets_baseline.py --out out/opentargets_baseline.csv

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

**成功基準**：ランダムと Open Targets の**両方**を上回り、両検定で有意（k=50, 100 の双方で）。

## 必ず併記するもの（恣意性の排除）

| 併記項目 | 理由 |
|---|---|
| tie = pessimistic / optimistic 両方 | 同順位の扱いだけで baseline が 0.000↔0.300 と変動する実測あり |
| クラスタ潰し（13クラスタ基準） | kynurenine 3酵素は単一文献由来。3重計上による過大評価を防ぐ |
| SLC6A4 除外時 | 精神側根拠が特性レベルで弱い（`psych_evidence=weak`） |

## provenance

`recall_at_k.py` は実行のたびに gold set・コード・入力の **SHA-256** をレポートJSONに
記録する。**事前登録時のハッシュと一致すること**をもって、事後改変が無かったことを示す。

現在の凍結対象ハッシュ:

```
gold_set.csv             69acdffeb7a7b8608ddc40371766a1161cae814278fdf930e08b7fd4e79a0cfe
recall_at_k.py           00585a699fe039c70819736a792c44ab19a9c0ff76f6aab2ab77658e6894164f
opentargets_baseline.py  46778952fc1f597c523937244a4364e512bd402646797bf3c92acbd2597a774a
```

> `opentargets_baseline.py` は慢性疼痛 EFO 集合の確定（M1-3）で変更予定。
> **変更後は必ずハッシュを再計算し、事前登録文書 §7 を更新する。**
