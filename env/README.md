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

## 2026-10-28 の作り直し（登録前・計画の修正）

- Claude Science を **0.1.60 → 0.1.71**（ビルド ID `8db2454a` → `5f1d4ea8`）に更新した（証明書の発行元 emSign／eMudhra の鍵の漏洩への対応。0.1.69 が対策版）。これに合わせて `runtime_versions.txt` を作り直した。MAGMA・Python・R・OS・カーネルは 10-22 と同じ。
- 同じコマンドで作り直した `conda_scvi_explicit.txt` は 2 行が変わった。**`scvi` 環境の中身は 2026-08-11 から変わっていない**（`conda-meta/history` の最終更新が 08-11、`pip_freeze_scvi.txt`・`conda_scvi.yml`・R の記録は 10-22 と同一）。
  1. 先頭の `# created-by: conda 26.3.2` → `26.9.4`：base 環境の conda を 10-27 に更新したため（`conda update -n base pip certifi ca-certificates`）。解析は `scvi` 環境で行うので影響しない。
  2. `setuptools-84.0.0` の行が消えた：08-11 の環境作成時に conda が入れた setuptools 84.0.0 は、直後に pip が 78.1.0 で上書きしており、実際に入っているのは 78.1.0（`pip_freeze_scvi.txt` に記録済み）。conda の台帳に残っていた古い記録が、10-22 の記録コマンドの実行中（`conda-meta` の最終変更 2026-10-22 00:55:27 UTC）に整理されたとみられる。新しい一覧のほうが実態に合う。
- 登録文 §10-1 の SHA-256（この 2 ファイル）を更新した。登録から凍結までは `claude-science serve --no-browser --detached --no-auto-update` で版を固定する。

### 同日（2）：`scvi` 環境の証明書まわりの 3 パッケージを更新（登録前・計画の修正）

- **更新したもの（この 3 つだけ）**：pip 26.2.1→**26.2.2**・ca-certificates 2026.7.22→**2026.10.23**（どちらも conda・`--no-deps`）、certifi 2026.7.22→**2026.10.23**（pip・`--no-deps`）。emSign／eMudhra の鍵の漏洩への対応（vault の脆弱性対策ノート §4-11）。確認：pip の内蔵の束・certifi・ssl が読む束のいずれにも `emSign ECC Root CA - G3` が無い（3 つとも OK）。`pip check` は矛盾なし。
- **`--no-deps` にした理由**：手順どおりの `conda update pip certifi ca-certificates` は、上の setuptools の古い記録が消えたために **setuptools 84.2.1 を新しく入れる**計画を出した。torch 2.11.0 は `setuptools<82` を要求するので、入れると矛盾する。依存を追わずに名指しのものだけを入れ替え、setuptools（78.1.0）・openssl（3.6.3）・Python（3.11.15）は変えていない。
- **作り直した記録**：`conda_scvi_explicit.txt`・`conda_scvi.yml`・`pip_freeze_scvi.txt`（差分は上の 3 パッケージの行だけ）。`runtime_versions.txt` は記録時刻のほかに変わりが無いので作り直していない。R の記録 2 つは同一。
- **更新と無関係と確かめたこと**：`import pip` の後に `import setuptools` すると `_distutils_hack` の AssertionError になるが、更新前の pip 26.2.1 を環境を変えずに読み込んでも同じだった（元からの挙動）。解析のコードは pip を読み込まない。torch・scanpy・scvi-tools・anndata は普通に読み込める。
