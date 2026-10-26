# Open Targets Platform 26.06 をワークステーションで動かす（事前登録 §7-5 ⑩ 用）

- 目的：凍結した Open Targets baseline（26.06）と同じ版で、文献由来の証拠（europepmc）を除いた点数を作るため。
  公開の API は最新版（2026-10-26 時点で 26.09）しか提供しないので、26.06 を手元で動かす。
- データ：FTP `https://ftp.ebi.ac.uk/pub/databases/opentargets/platform/26.06/disk_images/`
  （`clickhouse.tgz` 73,155,270,506 bytes・`opensearch.tgz` 17,909,986,760 bytes。SHA-1 は配布元の
  `release_data_integrity` と一致を確認・2026-10-25）。展開後 ClickHouse 99 GB・OpenSearch 38 GB。
- 版（26.06 の作成に使われた版。`opentargets/pos` v26.6.0 の `config/config.yaml`）：OpenSearch 3.5.0・
  ClickHouse 25.8.18.1。API は `ghcr.io/opentargets/platform-api:26.6.3`。digest は `image_digests.txt`。
  API の `conf/application.conf` は GitHub のタグ v26.6.3 と 1 バイトも違わないことを確認（SHA-256 `5bd3a3c9…`）。
- 元にしたもの：`opentargets/platform-deployment-standalone`（commit 10f2394。Apache-2.0）の `etc/` 一式。
  変えた点は `compose.yaml` の冒頭に記した（webapp・AI の API を外した／API も 127.0.0.1 だけで待ち受ける／
  rootless Docker では memlock を無制限にできないので外した）。

## 立ち上げ（WS・通常権限）

```bash
cd /mnt/ssd_models/claude-science/opentargets_26.06_local   # 展開したデータもここ
./setup.sh            # 展開 → コンテナの取得 → 起動 → API の応答を確かめる（展開済みなら飛ばす）
docker compose ps     # 止めるときは docker compose stop。WS を再起動したら docker compose up -d
```

rootless Docker での注意（2026-10-26 に踏んだもの）：
- 展開したデータの所有グループが共有グループ（親フォルダの setgid で mlshare）だと、コンテナの中で持ち主を
  替えられない（user namespace に写されていないグループのため）。`chgrp -R fujimoto` と、ディレクトリの
  `chmod g-s` で直す。
- OpenSearch はコンテナの中で uid 1000 で動くので、データの持ち主をコンテナの中で 1000 に替える（`setup.sh`）。
  その後はホストからは消せない（subuid の所有）。消すときはコンテナの中から消す。

## 動作確認（2026-10-26。本研究と無関係の疾患＝喘息 MONDO_0004979）

`python eval/opentargets_nolit_baseline.py --smoke MONDO_0004979` → 既定の重みの一覧を明示して渡した結果は
何も渡さない結果と一致（最大の差 0.0）／europepmc を 0 にすると 7,175 件中 5,267 件の点が変わり、
API が返す件数は 6,101 件に減った（0 点の遺伝子を返さないことがある → 本番では 0 点の行として戻す）。
