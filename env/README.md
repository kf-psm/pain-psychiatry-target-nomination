# 実行環境の固定（OSF 下書き §0 #8・2026-10-22 記録）

パイプライン（L2・L3・L1 の点数・統合・評価）を実行する WS の環境を、登録前に記録したもの。
**凍結日（2026-11-14）の実行はこの環境で行う。** 版が変わった場合は逸脱として記録する。

| ファイル | 内容 |
|---|---|
| `conda_scvi_explicit.txt` | conda 環境 `scvi` の明示的な一覧（パッケージの URL と MD5。`conda create --file` で同じ環境を作れる） |
| `conda_scvi.yml` | 同じ環境の export（build 番号なし・prefix 行を除去） |
| `pip_freeze_scvi.txt` | 同じ環境の pip パッケージ（`pip freeze --all`。scanpy・scvi-tools・pandas・numpy など） |
| `R_packages.csv` | R のパッケージと版（DESeq2 1.52.0・apeglm 1.34.0・data.table 1.18.6.1・jsonlite 2.0.0 を含む） |
| `R_sessionInfo.txt` | R の `sessionInfo()` |
| `runtime_versions.txt` | MAGMA（v1.10・実行ファイルの SHA-256）・Python・R・OS・カーネル・Claude Science の版と記録時刻 |

Claude Science は凍結期間中、自動更新を止めて起動する（`claude-science serve --no-browser --no-auto-update`。運用手順書 §6-4）。
