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

現在の凍結対象ハッシュ:

```
gold_set.csv                    6caeaffea6c9c99c5fd58a4a82a4e5bbd682683867c2bd4a2057604ec4b16731
recall_at_k.py                  54bf2168b968db04e581c823d57a84f85842d06e3f2fb7b17180d151ce04d71a
opentargets_baseline.py         130d5bb2b0cf0437996a4eb7ece288818b9efd76825fce5f5f9e81d2c2ac83f5
validate_ranking.py             3b7beb8223b669a9aedcc12cebdfe0d7dc8d23c46e5cda424ce44b345722a28c
denylist_gold_sources.txt       7f4751dcc6c65e2b6492894989b4556747b78a0410aa2cf8abce62c7569423f1
audit_gold_contamination.py     b514de8422fba16abc70660a5ba1b7304d7aa50b8545ee7024044f0e03082016
verify_manifest_vs_denylist.py  2a1f3be624854028d855cadbeed1bcef6eee0785408b424342ae7ec233ebac77
frozen/opentargets_baseline_26.06.csv  25651c3485bb8d74de4bac484593ee8865a6b0f60c5a45fe6e2c1efc4f71bd49
```

> ⚠️ 上記ハッシュは事前登録文書 **v1.3 時点**のものであり、`recall_at_k.py` /
> `opentargets_baseline.py` / `validate_ranking.py` は **§8-1 の改修 R1〜R13 で変更予定**である。
> **変更後は必ずハッシュを再計算し、事前登録文書 §8 と本 README の両方を更新する（改修 R7）。**
> **正典は事前登録文書であり、本 README と食い違った場合は事前登録文書側が正である。**
