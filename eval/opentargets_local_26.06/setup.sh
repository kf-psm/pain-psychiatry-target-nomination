#!/bin/bash
# Open Targets 26.06 の立ち上げ（2026-10-26）。取得済みの disk images を展開 → 版を固定した 3 つのコンテナを起動 → API の応答を確かめる。
# 本研究の疾患（MDD・慢性疼痛）には問い合わせない（登録後に行う。§7-5 ⑩）。
set -u
D=/mnt/ssd_models/claude-science/opentargets_26.06_local
S=/mnt/ssd_models/claude-science/data/OpenTargets_26.06/disk_images
cd "$D" || exit 1
date -u +"start %FT%TZ"
fail() { echo "FAILED: $*"; date -u +"end %FT%TZ"; echo "RESULT NG"; echo "=== DONE ==="; exit 1; }

if [ ! -f .extracted ]; then
  mkdir -p clickhouse opensearch
  echo "[$(date +%T)] clickhouse.tgz を展開"
  tar --use-compress-program=pigz -xf "$S/clickhouse.tgz" -C clickhouse || fail "extract clickhouse"
  echo "[$(date +%T)] opensearch.tgz を展開"
  tar --use-compress-program=pigz -xf "$S/opensearch.tgz" -C opensearch || fail "extract opensearch"
  touch .extracted
fi
du -sh clickhouse opensearch

echo "[$(date +%T)] コンテナの取得"
for img in clickhouse/clickhouse-server:25.8.18.1 opensearchproject/opensearch:3.5.0 ghcr.io/opentargets/platform-api:26.6.3; do
  docker pull -q "$img" || fail "pull $img"
done
for img in clickhouse/clickhouse-server:25.8.18.1 opensearchproject/opensearch:3.5.0 ghcr.io/opentargets/platform-api:26.6.3; do
  echo "$img $(docker image inspect --format '{{index .RepoDigests 0}}' "$img")"
done > image_digests.txt
cat image_digests.txt

# OpenSearch はコンテナの中で uid 1000 で動く。rootless Docker ではホストの fujimoto の所有のままだと書けないので、
# コンテナの中（同じ user namespace）で持ち主を 1000 に替える（--user は使わない）
# 親フォルダの setgid で共有グループ（mlshare）になったままだと、コンテナの中で持ち主を替えられない
# （user namespace に写されていないグループのため）。自分の主グループにし、setgid を外す（2026-10-26 に踏んだ）
chgrp -R "$(id -gn)" clickhouse opensearch && find clickhouse opensearch -type d -exec chmod g-s {} + || fail "chgrp"

if [ ! -f .chowned ]; then
  echo "[$(date +%T)] OpenSearch のデータの持ち主を uid 1000 に"
  docker run --rm --entrypoint chown -v "$D/opensearch:/d" clickhouse/clickhouse-server:25.8.18.1 -R 1000:1000 /d || fail "chown opensearch"
  touch .chowned
fi

echo "[$(date +%T)] 起動"
docker compose up -d --build --quiet-pull 2>&1 | tail -5 || fail "compose up"

echo "[$(date +%T)] API の応答を待つ（最大 30 分）"
Q='{"query":"{ meta { name apiVersion { x y z } dataVersion { year month iteration } } }"}'
for i in $(seq 1 180); do
  r=$(curl -s -m 10 -H 'Content-Type: application/json' -d "$Q" http://127.0.0.1:8081/api/v4/graphql)
  if echo "$r" | grep -q dataVersion; then echo "$r"; break; fi
  sleep 10
done
echo "$r" | grep -q dataVersion || { docker compose logs --tail 40; fail "API did not answer"; }
docker compose ps
date -u +"end %FT%TZ"
echo "RESULT OK"
echo "=== DONE ==="
