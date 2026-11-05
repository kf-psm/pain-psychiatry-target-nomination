#!/usr/bin/env bash
# =============================================================================
# freeze_day_job.sh — 凍結日（2026-11-14）の手続きを WS で自動実行する
#
# なぜ自動実行か（2026-11-05 PI 決定）:
#   PI は 11-14 に研究室に来られない。凍結日は登録文 §7-7 で暦の日付に固定され、前倒しの規定は無く、
#   共起頻度の PubMed クエリのスクリプトは日本時間 11-14 より前には動かない。凍結日の手続きはどれも
#   決まったコマンドで人の判断を要さないので、WS の cron でその日に実行する（「同じ日に行う」を守る）。
#   監査で見つかった語の分類（判定者は PI のみ）は、後日 PI が行う。
#
# 段（cron から呼ぶ）:
#   day       2026-11-14（JST）だけ動く。終わった手続きは印（state/*.ok）で飛ばすので、
#             同じ日に何度呼んでも、失敗した手続きだけがやり直される（9:30・13:30・18:30 に呼ぶ）
#               1 汚染監査①（登録文 §4-7 の固定コマンド。<段階> = 1freeze）
#               2 文献由来のファイルの機械的検査（verify-corpus・取得記録と遮断リストの突き合わせ）
#               3 共起頻度 baseline：PubMed クエリ（1 回だけ。失敗したときだけ --retry-reason を付けて再試行）→ 点数
#               4 ⑨ 発現層の感度分析（マウス）とその統合（監査①の 3 つが終わってから。PI 決定 A・逸脱の記録 #23）
#   record    2026-11-15 00:00（JST）以降だけ動く。凍結する版（11-14 23:59:59 までの最大の版）を版ログから
#             機械的に確定し、現物のランキングの SHA-256 と一致するか確かめる。記録を読み取り専用で保存する
#   rehearse  事前の試走（いつでも）。正解リストを読む監査は動かさず、
#               a 固定コマンドが登録文と 1 字ずつ一致するか（登録文のコードブロックから機械的に取り出して比べる）
#               b 機械的検査・⑨ を一時フォルダに出力して最後まで動くか
#               c PubMed クエリが 11-14 より前は日付の門番で止まるか
#             を確かめる。主解析の out/ と版ログには何も書かない
#
# 出力: 登録した場所（out/ の下）。ログと状態は repo の外 /mnt/ssd_models/claude-science/freeze_day/
#       （監査の画面出力には語が入りうるので、ログは repo の外に置き、開かずに件数だけを要約する）
# =============================================================================
set -u
STAGE="${1:-}"
R=/mnt/ssd_models/claude-science/repo/pain-psychiatry-target-nomination
D=/home/fujimoto/work/claude-science/data
AO=/home/fujimoto/claude-science-agent-out
S=/mnt/ssd_models/claude-science/freeze_day
REC=/mnt/ssd_models/claude-science/audit_records/1freeze_20261114
mkdir -p "$S/state" "$S/logs"
exec 9>"$S/.lock"
flock -n 9 || { echo "another freeze_day_job is running; exit"; exit 0; }
LOG="$S/logs/$(date +%Y%m%d_%H%M%S)_${STAGE:-none}.log"
exec >>"$LOG" 2>&1
echo "=== freeze_day_job.sh stage=$STAGE start $(date -Iseconds) host=$(hostname) ==="
# shellcheck disable=SC1091
source /home/fujimoto/miniforge3/etc/profile.d/conda.sh && conda activate scvi
cd "$R" || exit 3
echo "repo commit: $(git log -1 --format=%H) dirty: $(git status --porcelain | grep -vc '^??')"
TODAY=$(TZ=Asia/Tokyo date +%F)
NOW=$(TZ=Asia/Tokyo date +%FT%T)

# ---- 登録文 §4-7 の固定コマンド（<段階> を 1freeze にしたもの。rehearse で登録文と 1 字ずつ照合する）----
# BEGIN-FIXED-COMMANDS
audit_repo() {
COMMON="--max-bytes 20971520 --max-hits 5000"
python eval/audit_gold_contamination.py "$R" --out out/contamination_audit_1freeze_repo.json $COMMON \
  --exclude 'preregistration/**' --exclude '.git/**' --exclude 'out/contamination_audit*' \
  --exclude 'out/pipeline_ranking.csv' --exclude 'out/sensitivity/**' --exclude 'out/layer_L*' \
  --exclude 'out/cooccurrence_baseline.csv' --exclude 'out/recall_report.json'
}
audit_view() {
COMMON="--max-bytes 20971520 --max-hits 5000"
python eval/audit_gold_contamination.py /home/fujimoto/claude-science-agent-view \
  --out out/contamination_audit_1freeze_view.json $COMMON --exclude 'eval/denylist_gold_sources.txt'
}
audit_agentout() {
COMMON="--max-bytes 20971520 --max-hits 5000"
python eval/audit_gold_contamination.py /home/fujimoto/claude-science-agent-out \
  --out out/contamination_audit_1freeze_agentout.json $COMMON \
  --exclude 'main/corpus_records.jsonl' --exclude 'main/fulltext/**' --exclude 'main/fulltext_index.jsonl' \
  --exclude 'main/L1_reading_order.csv' --exclude 'main/L1_corpus_snapshot.json' \
  --exclude 'main/L1_screening.csv' --exclude 'main/L1_claims.csv' \
  --exclude 'main/denylist_blocks.jsonl' --exclude 'main/retrieved_manifest.jsonl' --exclude 'pilot_decoy/**'
}
verify_corpus() {
python pipeline/retrieval_gate.py --out-dir /home/fujimoto/claude-science-agent-out/main verify-corpus
}
verify_manifest() {
python eval/verify_manifest_vs_denylist.py --manifest /home/fujimoto/claude-science-agent-out/main/retrieved_manifest.jsonl \
  --denylist eval/denylist_gold_sources.txt --out out/manifest_verification_1freeze.json
}
# END-FIXED-COMMANDS

# ---- そのほかの手続き（運用手順書 §6-4 の 5・⑨）----
cooc_query() {
  if [ -e out/cooccurrence_query_pmids.txt ]; then echo "query output exists (not re-run)"; return 0; fi
  if [ -e out/cooccurrence_query_attempts.jsonl ]; then
    python eval/pubmed_cooccurrence_baseline.py query \
      --retry-reason "freeze-day automatic retry ($NOW JST) after a technical failure recorded in cooccurrence_query_attempts.jsonl"
  else
    python eval/pubmed_cooccurrence_baseline.py query
  fi
}
cooc_score() {
  python eval/pubmed_cooccurrence_baseline.py score --gene2pubmed "$D/NCBI_gene2pubmed/gene2pubmed.gz" --hgnc "$D/HGNC/hgnc_complete_set.txt"
}
l3_mouse() {   # $1 = 出力のフォルダ（本番は out/sensitivity_L3mouse）
  mkdir -p "$1"
  /usr/local/bin/Rscript pipeline/layer_L3_expression.R --pain-source mouse_snrna \
    --pain-rds "$D/GSE154659/GSE154659_C57_Raw_counts.RDS" --hcop "$D/HCOP/human_mouse_hcop_fifteen_column.txt.gz" \
    --psych-mtx "$D/GSE144136/GSE144136_GeneBarcodeMatrix_Annotated.mtx.gz" \
    --psych-genes "$D/GSE144136/GSE144136_GeneNames.csv.gz" --psych-cells "$D/GSE144136/GSE144136_CellNames.csv.gz" \
    --universe eval/universe_protein_coding.txt --out "$1/layer_L3_expression.csv"
}
combine_mouse() {   # $1 = l3_mouse と同じフォルダ
  python pipeline/combine_layers.py --out-root "$1" --l1 out/layer_L1_literature.csv --l2 out/layer_L2_pathway.csv \
    --l3 "$1/layer_L3_expression.csv"
}

# ---- 段の実行の枠：終わった手続きは飛ばし、終了コードを記録する ----
# 監査は「語が見つかった」ときに 1 を返す（登録した仕様）。0 と 1 を完了とし、2 以上を失敗とする。
FLAGS="$S/state/FLAGS.txt"
run_step() {   # run_step 名前 完了とみなす終了コード（空白区切り） 関数 [引数]
  local name=$1 okcodes=$2; shift 2
  if [ -e "$S/state/$name.ok" ]; then echo "[skip] $name (done $(cat "$S/state/$name.ok"))"; return 0; fi
  echo "[run ] $name $(date -Iseconds)"
  "$@"; local rc=$?
  echo "[rc  ] $name rc=$rc $(date -Iseconds)"
  for c in $okcodes; do
    if [ "$rc" = "$c" ]; then echo "rc=$rc at $(date -Iseconds)" > "$S/state/$name.ok"; return 0; fi
  done
  echo "$(date -Iseconds) $name rc=$rc" >> "$S/state/FAILED.txt"
  return 1
}

summary() {   # 語は出さず、件数・終了コード・SHA-256 だけ
  {
    echo "# freeze-day summary written $(date -Iseconds)"
    for n in audit_repo audit_view audit_agentout verify_corpus verify_manifest cooc_query cooc_score l3_mouse combine_mouse; do
      printf "%-16s %s\n" "$n" "$( [ -e "$S/state/$n.ok" ] && cat "$S/state/$n.ok" || echo NOT-DONE)"
    done
    for f in out/contamination_audit_1freeze_repo.json out/contamination_audit_1freeze_view.json out/contamination_audit_1freeze_agentout.json; do
      [ -e "$f" ] && python -c "import json,sys;d=json.load(open('$f'));print('$f', 'hit_count=', d.get('hit_count'), 'n_terms=', d.get('n_terms', d.get('meta',{}).get('n_terms')))"
    done
    [ -e "$FLAGS" ] && { echo "## FLAGS"; cat "$FLAGS"; }
    [ -e "$S/state/FAILED.txt" ] && { echo "## FAILED attempts"; cat "$S/state/FAILED.txt"; }
    for f in out/manifest_verification_1freeze.json out/cooccurrence_query_pmids.txt out/cooccurrence_query_attempts.jsonl \
             out/cooccurrence_baseline.csv out/sensitivity_L3mouse/layer_L3_expression.csv out/sensitivity_L3mouse/pipeline_ranking.csv \
             out/pipeline_ranking.csv out/ranking_versions.jsonl; do
      [ -e "$f" ] && echo "$(sha256sum "$f" | cut -c1-64)  $f"
    done
  } > "$S/summary_$1.txt"
}

save_records() {   # 監査①と機械的検査の出力を、読み取り専用の控えにする（⓪ と同じ扱い）
  mkdir -p "$REC"
  for f in out/contamination_audit_1freeze_* out/manifest_verification_1freeze.json out/verify_corpus_1freeze.txt; do
    [ -e "$f" ] && cp -pf "$f" "$REC/"
  done
  (cd "$REC" && rm -f SHA256SUMS && find . -type f ! -name SHA256SUMS | sort | xargs -r sha256sum > SHA256SUMS && chmod 444 ./*)
}

case "$STAGE" in
day)
  if [ "$TODAY" != "2026-11-14" ]; then echo "not the freeze date (today $TODAY JST); exit"; exit 0; fi
  run_step audit_repo "0 1" audit_repo
  run_step audit_view "0 1" audit_view
  run_step audit_agentout "0 1" audit_agentout
  if [ ! -e "$S/state/verify_corpus.ok" ]; then
    verify_corpus > out/verify_corpus_1freeze.txt 2>&1; rc=$?
    echo "[rc  ] verify_corpus rc=$rc"
    if [ "$rc" = 0 ]; then echo "rc=0 at $(date -Iseconds)" > "$S/state/verify_corpus.ok"
    elif [ "$rc" = 4 ]; then echo "rc=4 at $(date -Iseconds)" > "$S/state/verify_corpus.ok"; echo "$(date -Iseconds) verify_corpus rc=4: a deny-listed paper is in the corpus -> the evaluation does not proceed (registration 4-7)" >> "$FLAGS"
    else echo "$(date -Iseconds) verify_corpus rc=$rc" >> "$S/state/FAILED.txt"; fi
  fi
  if [ ! -e "$S/state/verify_manifest.ok" ]; then
    verify_manifest; rc=$?
    echo "[rc  ] verify_manifest rc=$rc"
    if [ "$rc" = 0 ]; then echo "rc=0 at $(date -Iseconds)" > "$S/state/verify_manifest.ok"
    elif [ "$rc" = 1 ]; then echo "rc=1 at $(date -Iseconds)" > "$S/state/verify_manifest.ok"; echo "$(date -Iseconds) verify_manifest rc=1: the retrieval manifest matches the deny-list" >> "$FLAGS"
    else echo "$(date -Iseconds) verify_manifest rc=$rc" >> "$S/state/FAILED.txt"; fi
  fi
  save_records
  run_step cooc_query "0" cooc_query && run_step cooc_score "0" cooc_score
  if [ -e "$S/state/audit_repo.ok" ] && [ -e "$S/state/audit_view.ok" ] && [ -e "$S/state/audit_agentout.ok" ]; then
    run_step l3_mouse "0" l3_mouse out/sensitivity_L3mouse && run_step combine_mouse "0" combine_mouse out/sensitivity_L3mouse
  else
    echo "[wait] l3_mouse: audit 1 not finished yet (PI decision A: run after audit 1)"
  fi
  summary day
  ;;
record)
  if [[ "$TODAY" < "2026-11-15" ]]; then echo "before the end of the freeze date (today $TODAY JST); exit"; exit 0; fi
  if [ -e "$S/state/record.ok" ]; then echo "record already done"; exit 0; fi
  python eval/log_ranking_version.py freeze-target --log out/ranking_versions.jsonl \
    --until 2026-11-14T23:59:59+09:00 --ranking out/pipeline_ranking.csv > out/freeze_target_20261114.txt 2>&1; rc=$?
  { echo "rc=$rc"; sha256sum out/pipeline_ranking.csv out/ranking_versions.jsonl; stat -c '%y %n' out/pipeline_ranking.csv out/ranking_versions.jsonl; } >> out/freeze_target_20261114.txt
  mkdir -p "$REC" && cp -pf out/freeze_target_20261114.txt out/ranking_versions.jsonl "$REC/"
  (cd "$REC" && rm -f SHA256SUMS && find . -type f ! -name SHA256SUMS | sort | xargs -r sha256sum > SHA256SUMS && chmod 444 ./*)
  [ "$rc" = 0 ] && echo "rc=0 at $(date -Iseconds)" > "$S/state/record.ok"
  summary record
  ;;
rehearse)
  T=$(mktemp -d /tmp/freeze_rehearse.XXXX)
  echo "rehearsal folder: $T"
  # a 固定コマンドの照合（登録文のコードブロックから取り出し、<段階> を 1freeze にして比べる）
  python - "$0" <<'PY'
import re, sys
reg = open("preregistration/osf_registration_clean_en.md", encoding="utf-8").read()
m = re.search(r"Fixed commands:.*?```\n(.*?)```", reg, re.S)
block = [l for l in m.group(1).replace("<段階>", "1freeze").splitlines()]
want = [l for l in block if not l.startswith("#") and "only at" not in l and "<清書版" not in l and l.strip()]
job = open(sys.argv[1], encoding="utf-8").read()
seg = job.split("# BEGIN-FIXED-COMMANDS")[1].split("# END-FIXED-COMMANDS")[0]
have = [l for l in seg.splitlines() if l.strip() and not re.match(r"^\w+\(\) \{$|^\}$", l)]
have_dedup = []
for l in have:
    if l.startswith("COMMON=") and any(h.startswith("COMMON=") for h in have_dedup):
        continue
    have_dedup.append(l)
print("fixed-command lines: registration", len(want), "| job", len(have_dedup), "| identical:", want == have_dedup)
if want != have_dedup:
    for a, b in zip(want, have_dedup):
        if a != b: print("  REG:", a); print("  JOB:", b)
PY
  python eval/audit_gold_contamination.py --help > /dev/null && echo "audit script loads (gold not read): ok"
  verify_corpus > "$T/verify_corpus.txt" 2>&1; echo "verify-corpus rc=$?"
  python eval/verify_manifest_vs_denylist.py --manifest "$AO/main/retrieved_manifest.jsonl" \
    --denylist eval/denylist_gold_sources.txt --out "$T/manifest_verification.json"; echo "verify_manifest rc=$?"
  python eval/pubmed_cooccurrence_baseline.py query --out-dir "$T/cooc" > "$T/cooc.txt" 2>&1; rc=$?
  echo "pubmed query before the freeze date: rc=$rc (expected non-zero) | gate message present: $(grep -c '凍結日' "$T/cooc.txt")"
  l3_mouse "$T/L3mouse"; echo "l3_mouse rc=$?"
  combine_mouse "$T/L3mouse"; echo "combine_mouse rc=$?"
  python -c "import json;p=json.load(open('$T/L3mouse/layer_L3_expression_provenance.json'));print('L3 mouse:', {k:p['pain'][k] for k in p['pain'] if k.startswith('n_')}, p.get('score',{}))"
  echo "main version log untouched: $(wc -l < out/ranking_versions.jsonl) line(s)"
  rm -rf "$T"; echo "rehearsal folder removed"
  ;;
*)
  echo "usage: $0 day|record|rehearse"; exit 2 ;;
esac
echo "=== freeze_day_job.sh stage=$STAGE end $(date -Iseconds) ==="
