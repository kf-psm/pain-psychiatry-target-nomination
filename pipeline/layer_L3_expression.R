#!/usr/bin/env Rscript
# =============================================================================
# layer_L3_expression.R — 発現層（L3・方向一致）。事前登録 OSF §6-3-1「L3 の試料集合と算式」の逐語実装
#
# 直観：「痛みのある組織で動く遺伝子」と「うつ病で亡くなった人の前頭前野で動く遺伝子」が、
# **同じ向きに**動いていれば点を付ける。点＝両側の変化の大きさの小さい方。
#
# 疼痛側の入力は 2 通り（--pain-source で選ぶ。2026-10-25 PI 確定）：
#   human_bulk  … 主解析。GSE250152（ヒト末梢神経：モートン神経腫 MN_* vs 対照神経 CON_*、bulk RNA-seq）
#   mouse_snrna … 感度分析。GSE154659（マウス後根神経節の単一核：神経損傷 vs Naive）
#
# 手順（登録文の番号）：
#   1 疼痛側の試料
#       human_bulk ：列名の接頭辞 MN を病態群、CON を対照群とする（それ以外の列があれば止める）
#       mouse_snrna：SpNT・ScNT・Crush を 1 つの損傷群、Naive を対照群。CFA・Paclitaxel は除外
#   2 性別
#       human_bulk ：両性を使い、性別を共変量に入れる（series matrix の「Sex:」の属性。欠けていれば止める）
#       mouse_snrna：male のみ
#       精神側     ：GSE144136 は全例 male（そのまま）
#   3 擬似バルク：単一核のデータは試料ごとに全核のカウントを合算（細胞型に分けない）。bulk はそのまま
#   4 精神側の反復単位：バッチ B1〜B6 × 条件（Control / Suicide）の 12 試料。バッチを対応因子に
#   5 検出フィルタ：10 カウント以上の試料が 2 つ以上（両側とも、それぞれの側で）
#   6 遺伝子の対応づけ
#       human_bulk ：Ensembl の遺伝子 ID を HGNC complete set の ensembl_gene_id で公式記号に。
#                    1 つの ID が 2 つ以上の記号に結びつく場合は対応づけない（L2 の load_hgnc と同じ規則）
#       mouse_snrna：HCOP で双方向に一意な 1 対 1 対応のみ（support のしきい値なし）
#   7 差分：DESeq2 1.52.0、LFC は apeglm 1.34.0 で縮小推定。
#       疼痛 human_bulk ~ sex + group（係数 group_Neuroma_vs_Control）
#       疼痛 mouse_snrna ~ group（係数 group_injury_vs_Naive）
#       精神 ~ batch + condition（係数 condition_Suicide_vs_Control）
#   8 層スコア：縮小推定した LFC の符号が一致すれば min(|LFC_pain|, |LFC_psych|)、それ以外は 0
#
# 実データでの実行は事前登録の後。登録前は pipeline/test_layers_synthetic.py の合成データだけで動かす。
#
# 使い方（主解析）：
#   Rscript pipeline/layer_L3_expression.R --pain-source human_bulk \
#     --pain-counts  data/GSE250152/GSE250152_ens_genes_toc_all.csv.gz \
#     --pain-series  data/GSE250152/GSE250152_series_matrix.txt.gz \
#     --hgnc         data/HGNC/hgnc_complete_set.txt \
#     --psych-mtx    data/GSE144136/GSE144136_GeneBarcodeMatrix_Annotated.mtx.gz \
#     --psych-genes  data/GSE144136/GSE144136_GeneNames.csv.gz \
#     --psych-cells  data/GSE144136/GSE144136_CellNames.csv.gz \
#     --universe     eval/universe_protein_coding.txt \
#     --out          out/layer_L3_expression.csv
# 感度分析（マウス）：--pain-source mouse_snrna --pain-rds data/GSE154659/GSE154659_C57_Raw_counts.RDS \
#     --hcop data/HCOP/human_mouse_hcop_fifteen_column.txt.gz … --out out/sensitivity_L3mouse/layer_L3_expression.csv
#   出力：--out（母集団の全遺伝子 1 行ずつ）と <out>_provenance.json
#
# 件数だけ（--count-only）：登録文 §6-3-1 の (d)「非ゼロ見込み」を、本番と同じ読み込み・検出フィルタ・
#   遺伝子の対応づけで数える。**DESeq2 を一度も呼ばない**（shrunk_lfc の入口で止める）ので、LFC・向き・点数は
#   計算されない。--out は .json（件数と記録だけを書く。層の CSV は書かない）。§9-5 申告 3 と同じ範囲の集計
# =============================================================================

suppressPackageStartupMessages({
  library(Matrix); library(DESeq2); library(apeglm); library(data.table); library(jsonlite)
})

# ---- 事前登録で固定した値。変えるときは登録文の改訂＝逸脱 ----
REQ_VERSIONS  <- c(DESeq2 = "1.52.0", apeglm = "1.34.0")
PAIN_SOURCES  <- c("human_bulk", "mouse_snrna")
HB_CASE_PREFIX    <- "MN"
HB_CONTROL_PREFIX <- "CON"
HB_SEX_LEVELS     <- c("F", "M")
PAIN_INJURY   <- c("SpNT", "ScNT", "Crush")
PAIN_CONTROL  <- "Naive"
SEX_KEEP      <- "male"
PSYCH_LEVELS  <- c("Control", "Suicide")
DETECT_MIN_COUNT   <- 10
DETECT_MIN_SAMPLES <- 2

stop_ <- function(...) stop(paste0(...), call. = FALSE)
COUNT_ONLY <- "--count-only" %in% commandArgs(trailingOnly = TRUE)

for (p in names(REQ_VERSIONS)) {
  if (as.character(packageVersion(p)) != REQ_VERSIONS[[p]])
    stop_(p, " の版が登録と違います（登録 ", REQ_VERSIONS[[p]], " / 実際 ", as.character(packageVersion(p)), "）")
}

# ---- 引数 ----
args <- commandArgs(trailingOnly = TRUE)
getarg <- function(name, default = NULL) {
  i <- match(paste0("--", name), args)
  if (is.na(i)) { if (is.null(default)) stop_("--", name, " が必要です"); return(default) }
  args[i + 1]
}
SOURCE <- getarg("pain-source")
if (!(SOURCE %in% PAIN_SOURCES)) stop_("--pain-source は ", paste(PAIN_SOURCES, collapse = " / "), " のどちらか")
A <- list(psych_mtx = getarg("psych-mtx"), psych_genes = getarg("psych-genes"), psych_cells = getarg("psych-cells"),
          universe = getarg("universe"), out = getarg("out"))
if (COUNT_ONLY && !endsWith(A$out, ".json")) stop_("--count-only のときの --out は .json（件数だけを書く）")
if (SOURCE == "human_bulk") {
  A$pain_counts <- getarg("pain-counts"); A$pain_series <- getarg("pain-series"); A$hgnc <- getarg("hgnc")
} else {
  A$pain_rds <- getarg("pain-rds"); A$hcop <- getarg("hcop")
}
sha256 <- function(f) sub(" .*", "", system2("sha256sum", shQuote(f), stdout = TRUE))
prov <- list(script = "layer_L3_expression.R", pain_source = SOURCE, count_only = COUNT_ONLY,
             run_at_utc = format(Sys.time(), "%Y-%m-%dT%H:%M:%SZ", tz = "UTC"),
             R = R.version.string,
             packages = lapply(c(DESeq2 = "DESeq2", apeglm = "apeglm", Matrix = "Matrix",
                                 data.table = "data.table"), function(p) as.character(packageVersion(p))),
             inputs = lapply(A[setdiff(names(A), "out")], sha256))

# data.table は R.utils が無いと gzip を直接読めないので、zcat 経由で読む
read_any <- function(f, ...) if (endsWith(f, ".gz")) fread(cmd = paste("zcat", shQuote(f)), ...) else fread(f, ...)
read_lines_any <- function(f) {
  con <- if (endsWith(f, ".gz")) gzfile(f, "r") else file(f, "r")
  on.exit(close(con)); readLines(con, warn = FALSE)
}

detect <- function(m) rowSums(m >= DETECT_MIN_COUNT) >= DETECT_MIN_SAMPLES

shrunk_lfc <- function(counts, coldata, design, coef) {
  # 件数だけのときは DESeq2 を呼ばず、検出された遺伝子の名前だけを返す（値は NA）。差分を計算する唯一の入口がここ
  if (COUNT_ONLY) return(setNames(rep(NA_real_, nrow(counts)), rownames(counts)))
  dds <- DESeqDataSetFromMatrix(countData = counts, colData = coldata, design = design)
  dds <- DESeq(dds, quiet = TRUE)
  if (!(coef %in% resultsNames(dds))) stop_("係数 ", coef, " がありません：", paste(resultsNames(dds), collapse = ", "))
  res <- lfcShrink(dds, coef = coef, type = "apeglm", quiet = TRUE)
  setNames(res$log2FoldChange, rownames(res))
}

set.seed(1)

uni <- read_lines_any(A$universe); uni <- uni[nzchar(trimws(uni))]
dt <- data.table(symbol = uni, pain_gene_id = NA_character_, lfc_pain = NA_real_)

# ============================================================ 疼痛側
if (SOURCE == "human_bulk") {
  # --- 試料の属性：series matrix の !Sample_title と、!Sample_characteristics_ch1 のうち「Sex:」の行だけを読む
  #     （!Series_summary などの記述は読まない）
  sl <- read_lines_any(A$pain_series)
  cells_of <- function(ln) gsub('^"|"$', "", strsplit(ln, "\t", fixed = TRUE)[[1]][-1])
  t_ln <- grep("^!Sample_title\t", sl, value = TRUE)
  if (length(t_ln) != 1) stop_("series matrix に !Sample_title の行が 1 つありません")
  titles <- cells_of(t_ln)
  ch_ln <- grep("^!Sample_characteristics_ch1\t", sl, value = TRUE)
  sex_ln <- Filter(function(ln) all(grepl("^Sex:", cells_of(ln))), ch_ln)
  if (length(sex_ln) != 1) stop_("series matrix に「Sex:」の属性の行が 1 つありません")
  sexes <- trimws(sub("^Sex:", "", cells_of(sex_ln[[1]])))
  if (length(sexes) != length(titles)) stop_("series matrix の試料数が行ごとに合いません")
  if (!all(sexes %in% HB_SEX_LEVELS)) stop_("性別の値が想定外：", paste(setdiff(unique(sexes), HB_SEX_LEVELS), collapse = ","))
  sex_of <- setNames(sexes, titles)

  # --- カウント表：1 列目が Ensembl の遺伝子 ID、以降が試料
  x <- read_any(A$pain_counts, header = TRUE)
  ids <- as.character(x[[1]])
  if (anyDuplicated(ids)) stop_("疼痛側のカウント表に重複した遺伝子 ID があります")
  cm <- as.matrix(x[, -1, with = FALSE]); rownames(cm) <- ids
  if (!is.numeric(cm) || any(is.na(cm)) || any(cm < 0) || any(cm != round(cm)))
    stop_("疼痛側のカウント表に 0 以上の整数でない値があります")
  storage.mode(cm) <- "integer"
  pref <- sub("_.*", "", colnames(cm))
  if (!all(pref %in% c(HB_CASE_PREFIX, HB_CONTROL_PREFIX)))
    stop_("疼痛側の列名の接頭辞が想定外：", paste(setdiff(unique(pref), c(HB_CASE_PREFIX, HB_CONTROL_PREFIX)), collapse = ","))
  if (!all(colnames(cm) %in% names(sex_of))) stop_("カウント表の列のうち series matrix に無い試料があります")
  cd_pain <- data.frame(sex = factor(sex_of[colnames(cm)], levels = HB_SEX_LEVELS),
                        group = factor(ifelse(pref == HB_CONTROL_PREFIX, "Control", "Neuroma"),
                                       levels = c("Control", "Neuroma")),
                        row.names = colnames(cm))
  det_pain <- detect(cm)
  lfc_pain_id <- shrunk_lfc(cm[det_pain, , drop = FALSE], cd_pain, ~ sex + group, "group_Neuroma_vs_Control")
  pain_detected_ids <- names(lfc_pain_id)

  # --- Ensembl → 公式記号（HGNC complete set。曖昧な ID は対応づけない）
  h <- read_any(A$hgnc, header = TRUE, select = c("symbol", "ensembl_gene_id"), sep = "\t", quote = "")
  h <- unique(h[!is.na(ensembl_gene_id) & nzchar(ensembl_gene_id) & !is.na(symbol) & nzchar(symbol)])
  h[, n_sym := uniqueN(symbol), by = ensembl_gene_id]
  ens2sym <- h[n_sym == 1, .(ensembl_gene_id, symbol)]
  map <- data.table(pain_gene_id = names(lfc_pain_id), lfc = unname(lfc_pain_id))
  map[ens2sym, symbol := i.symbol, on = .(pain_gene_id = ensembl_gene_id)]
  map <- map[!is.na(symbol)]
  if (anyDuplicated(map$symbol)) stop_("2 つ以上の Ensembl ID が同じ公式記号に対応しました（HGNC の対応表を確認）")
  dt[map, `:=`(pain_gene_id = i.pain_gene_id, lfc_pain = i.lfc), on = .(symbol)]
  tab_sex <- function(s) as.list(table(factor(s, levels = HB_SEX_LEVELS)))
  prov$pain <- list(
    n_samples = ncol(cm), n_samples_control = sum(cd_pain$group == "Control"),
    n_samples_case = sum(cd_pain$group == "Neuroma"),
    sex_control = tab_sex(cd_pain$sex[cd_pain$group == "Control"]),
    sex_case = tab_sex(cd_pain$sex[cd_pain$group == "Neuroma"]),
    samples = I(colnames(cm)), n_genes = nrow(cm), n_genes_detected = sum(det_pain),
    n_detected_mapped_to_symbol = nrow(map), n_detected_in_universe = sum(map$symbol %in% uni))
  prov$id_mapping <- list(n_hgnc_rows_with_ensembl = nrow(h),
                          n_ensembl_ambiguous_dropped = uniqueN(h[n_sym > 1, ensembl_gene_id]))
  rm(x, cm); invisible(gc())
} else {
  x <- readRDS(A$pain_rds)
  parts <- strsplit(colnames(x), "_", fixed = TRUE)
  if (any(lengths(parts) < 5)) stop_("疼痛側の列名が想定の書式（性別_系統_条件_時点_反復_…）ではありません")
  sex  <- vapply(parts, `[`, "", 1)
  cond <- vapply(parts, `[`, "", 3)
  smp  <- paste(cond, vapply(parts, `[`, "", 4), vapply(parts, `[`, "", 5), sep = "_")
  keep <- sex == SEX_KEEP & cond %in% c(PAIN_INJURY, PAIN_CONTROL)
  f <- factor(smp[keep])
  pb_pain <- as.matrix(x[, keep, drop = FALSE] %*% sparse.model.matrix(~ 0 + f))
  colnames(pb_pain) <- levels(f)
  storage.mode(pb_pain) <- "integer"
  smp_cond <- sub("_.*", "", colnames(pb_pain))
  cd_pain <- data.frame(group = factor(ifelse(smp_cond == PAIN_CONTROL, "Naive", "injury"),
                                       levels = c("Naive", "injury")), row.names = colnames(pb_pain))
  det_pain <- detect(pb_pain)
  # ⚠️ dt に同名の列（lfc_pain）があるので、ベクトルには別の名前を付ける。data.table の [ ] の中では列名が優先され、
  #    同名の外のベクトルは見えない（2026-10-25：同名にしていたため全遺伝子の lfc_pain が黙って NA になった）
  lfc_pain_mouse <- shrunk_lfc(pb_pain[det_pain, , drop = FALSE], cd_pain, ~ group, "group_injury_vs_Naive")
  pain_detected_ids <- names(lfc_pain_mouse)
  prov$pain <- list(
    n_nuclei_total = ncol(x), n_nuclei_used = sum(keep),
    n_nuclei_excluded_by_sex = sum(sex != SEX_KEEP),
    excluded_conditions = I(sort(unique(setdiff(cond, c(PAIN_INJURY, PAIN_CONTROL))))),
    n_samples = ncol(pb_pain), n_samples_control = sum(cd_pain$group == "Naive"),
    n_samples_injury = sum(cd_pain$group == "injury"), samples = I(colnames(pb_pain)),
    n_genes = nrow(x), n_genes_detected = sum(det_pain))
  rm(x); invisible(gc())

  # --- オーソログ（HCOP 1 対 1）
  h <- read_any(A$hcop, header = TRUE, select = c("human_symbol", "mouse_symbol"))
  h <- unique(h[!(human_symbol %in% c("-", "")) & !(mouse_symbol %in% c("-", ""))])
  h[, nh := .N, by = human_symbol][, nm := .N, by = mouse_symbol]
  one2one <- h[nh == 1 & nm == 1, .(human_symbol, mouse_symbol)]
  dt[one2one, pain_gene_id := i.mouse_symbol, on = .(symbol = human_symbol)]
  dt[, lfc_pain := unname(lfc_pain_mouse[pain_gene_id])]
  prov$orthology <- list(n_pairs = nrow(h), n_one_to_one = nrow(one2one))
}

# ============================================================ 精神側（ヒト）
# 1 行目は「,x」（先頭の欄が空）で、fread は見出しと自動判定しない。判定させると名前が 1 つずれるので明示する
genes <- read_any(A$psych_genes, header = TRUE)[[2]]
cells <- read_any(A$psych_cells, header = TRUE)[[2]]
if (any(lengths(regmatches(cells, gregexpr(".", cells, fixed = TRUE))) != 1))
  stop_("精神側の細胞名に「.」が 1 つでないものがあります（細胞型.クラスタ_条件_バッチ_バーコード を想定）")
after_dot <- sub("^[^.]*\\.", "", cells)
cp <- strsplit(after_dot, "_", fixed = TRUE)
p_cond  <- vapply(cp, `[`, "", 2)
p_batch <- vapply(cp, `[`, "", 3)
if (!all(p_cond %in% PSYCH_LEVELS)) stop_("精神側の条件が想定外：", paste(setdiff(unique(p_cond), PSYCH_LEVELS), collapse = ","))
cell_group <- paste(p_batch, p_cond, sep = "_")

con <- gzfile(A$psych_mtx, "r"); hdr <- character(0)
repeat { ln <- readLines(con, n = 1); hdr <- c(hdr, ln); if (!startsWith(ln, "%")) break }
close(con)
dims <- as.numeric(strsplit(trimws(tail(hdr, 1)), "\\s+")[[1]])
if (dims[1] != length(genes) || dims[2] != length(cells)) stop_("行列の次元が遺伝子名・細胞名の数と合いません")
trip <- fread(cmd = paste("zcat", shQuote(A$psych_mtx)), skip = length(hdr), header = FALSE,
              col.names = c("i", "j", "v"))
trip[, grp := cell_group[j]]
agg <- trip[, .(v = sum(as.numeric(v))), by = .(i, grp)]
rm(trip); invisible(gc())
grp_levels <- sort(unique(cell_group))
pb_psych <- matrix(0, nrow = length(genes), ncol = length(grp_levels), dimnames = list(genes, grp_levels))
pb_psych[cbind(agg$i, match(agg$grp, grp_levels))] <- agg$v
storage.mode(pb_psych) <- "integer"
cd_psych <- data.frame(batch = factor(sub("_.*", "", grp_levels)),
                       condition = factor(sub(".*_", "", grp_levels), levels = PSYCH_LEVELS),
                       row.names = grp_levels)
det_psych <- detect(pb_psych)
lfc_psych_sym <- shrunk_lfc(pb_psych[det_psych, , drop = FALSE], cd_psych, ~ batch + condition,
                        "condition_Suicide_vs_Control")
prov$psych <- list(n_nuclei = length(cells), n_samples = ncol(pb_psych),
                   n_batches = nlevels(cd_psych$batch), samples = I(grp_levels),
                   n_genes = length(genes), n_genes_detected = sum(det_psych))

# ============================================================ 件数だけ（--count-only）
if (COUNT_ONLY) {
  pain_ok  <- !is.na(dt$pain_gene_id) & dt$pain_gene_id %in% pain_detected_ids
  psych_ok <- dt$symbol %in% names(lfc_psych_sym)
  prov$count_only_result <- list(
    note = "件数だけ。DESeq2 は呼んでいない（LFC・向き・点数は計算していない）",
    n_universe = length(uni),
    n_pain_detected_in_universe = sum(pain_ok),
    n_psych_detected_in_universe = sum(psych_ok),
    n_both_detected_in_universe = sum(pain_ok & psych_ok))
  dir.create(dirname(A$out), showWarnings = FALSE, recursive = TRUE)
  writeLines(toJSON(prov, auto_unbox = TRUE, pretty = TRUE, digits = NA), A$out)
  cat(toJSON(prov$count_only_result, auto_unbox = TRUE), "\n")
  cat("=== L3 COUNT-ONLY DONE ===\n")
  quit(save = "no", status = 0)
}

# ============================================================ 層スコア
dt[, lfc_psych := unname(lfc_psych_sym[symbol])]   # 列名と同名にしない（上の ⚠️ と同じ理由）
concord <- with(dt, !is.na(lfc_pain) & !is.na(lfc_psych) & sign(lfc_pain) == sign(lfc_psych) & sign(lfc_pain) != 0)
dt[, raw_score := ifelse(concord, pmin(abs(lfc_pain), abs(lfc_psych)), 0)]
setorder(dt, symbol)

fmt <- function(v) ifelse(is.na(v), "", formatC(v, digits = 10, format = "g"))
lines <- c("symbol,raw_score,lfc_pain,lfc_psych,pain_gene_id",
           paste(dt$symbol, fmt(dt$raw_score), fmt(dt$lfc_pain), fmt(dt$lfc_psych),
                 ifelse(is.na(dt$pain_gene_id), "", dt$pain_gene_id), sep = ","))
dir.create(dirname(A$out), showWarnings = FALSE, recursive = TRUE)
con <- file(A$out, "wb"); writeLines(lines, con, sep = "\n"); close(con)

prov$score <- list(n_universe = length(uni),
                   n_both_lfc = sum(!is.na(dt$lfc_pain) & !is.na(dt$lfc_psych)),
                   n_concordant_nonzero = sum(dt$raw_score > 0),
                   n_discordant = sum(!is.na(dt$lfc_pain) & !is.na(dt$lfc_psych) & !concord))
prov$outputs <- list(layer = A$out)
writeLines(toJSON(prov, auto_unbox = TRUE, pretty = TRUE, digits = NA),
           sub("\\.csv$", "_provenance.json", A$out))
cat("=== L3 DONE ===\n")
