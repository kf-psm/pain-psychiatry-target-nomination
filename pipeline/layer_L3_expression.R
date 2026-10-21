#!/usr/bin/env Rscript
# =============================================================================
# layer_L3_expression.R — 発現層（L3・方向一致）。事前登録 OSF §6-3-1「L3 の試料集合と算式」の逐語実装
#
# 直観：「神経を傷つけたマウスの後根神経節で動く遺伝子」と「うつ病で亡くなった人の前頭前野で
# 動く遺伝子」が、**同じ向きに**動いていれば点を付ける。点＝両側の変化の大きさの小さい方。
#
# 手順（登録文の番号）：
#   1 疼痛側の試料：SpNT・ScNT・Crush を 1 つの損傷群、Naive を対照群。CFA・Paclitaxel は除外
#   2 性別：両側とも male のみ
#   3 擬似バルク：試料ごとに全核のカウントを合算（細胞型に分けない）
#   4 精神側の反復単位：バッチ B1〜B6 × 条件（Control / Suicide）の 12 試料。バッチを対応因子に
#   5 検出フィルタ：10 カウント以上の試料が 2 つ以上
#   6 オーソログ：HCOP で双方向に一意な 1 対 1 対応のみ（support のしきい値なし）
#   7 差分：DESeq2 1.52.0、LFC は apeglm 1.34.0 で縮小推定。疼痛 ~group、精神 ~batch+condition
#   8 層スコア：縮小推定した LFC の符号が一致すれば min(|LFC_pain|, |LFC_psych|)、それ以外は 0
#
# 実データでの実行は事前登録の後。登録前は pipeline/test_layers_synthetic.py の合成データだけで動かす。
#
# 使い方：
#   Rscript pipeline/layer_L3_expression.R \
#     --pain-rds     data/GSE154659/GSE154659_C57_Raw_counts.RDS \
#     --psych-mtx    data/GSE144136/GSE144136_GeneBarcodeMatrix_Annotated.mtx.gz \
#     --psych-genes  data/GSE144136/GSE144136_GeneNames.csv.gz \
#     --psych-cells  data/GSE144136/GSE144136_CellNames.csv.gz \
#     --hcop         data/HCOP/human_mouse_hcop_fifteen_column.txt.gz \
#     --universe     eval/universe_protein_coding.txt \
#     --out          out/layer_L3_expression.csv
#   出力：--out（母集団の全遺伝子 1 行ずつ）と <out>_provenance.json
# =============================================================================

suppressPackageStartupMessages({
  library(Matrix); library(DESeq2); library(apeglm); library(data.table); library(jsonlite)
})

# ---- 事前登録で固定した値。変えるときは登録文の改訂＝逸脱 ----
REQ_VERSIONS  <- c(DESeq2 = "1.52.0", apeglm = "1.34.0")
PAIN_INJURY   <- c("SpNT", "ScNT", "Crush")
PAIN_CONTROL  <- "Naive"
SEX_KEEP      <- "male"
PSYCH_LEVELS  <- c("Control", "Suicide")
DETECT_MIN_COUNT   <- 10
DETECT_MIN_SAMPLES <- 2

stop_ <- function(...) stop(paste0(...), call. = FALSE)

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
A <- list(pain_rds = getarg("pain-rds"), psych_mtx = getarg("psych-mtx"),
          psych_genes = getarg("psych-genes"), psych_cells = getarg("psych-cells"),
          hcop = getarg("hcop"), universe = getarg("universe"), out = getarg("out"))
sha256 <- function(f) sub(" .*", "", system2("sha256sum", shQuote(f), stdout = TRUE))
prov <- list(script = "layer_L3_expression.R", run_at_utc = format(Sys.time(), "%Y-%m-%dT%H:%M:%SZ", tz = "UTC"),
             R = R.version.string,
             packages = lapply(c(DESeq2 = "DESeq2", apeglm = "apeglm", Matrix = "Matrix",
                                 data.table = "data.table"), function(p) as.character(packageVersion(p))),
             inputs = lapply(A[c("pain_rds", "psych_mtx", "psych_genes", "psych_cells", "hcop", "universe")], sha256))

# data.table は R.utils が無いと gzip を直接読めないので、zcat 経由で読む
read_any <- function(f, ...) if (endsWith(f, ".gz")) fread(cmd = paste("zcat", shQuote(f)), ...) else fread(f, ...)

detect <- function(m) rowSums(m >= DETECT_MIN_COUNT) >= DETECT_MIN_SAMPLES

shrunk_lfc <- function(counts, coldata, design, coef) {
  dds <- DESeqDataSetFromMatrix(countData = counts, colData = coldata, design = design)
  dds <- DESeq(dds, quiet = TRUE)
  if (!(coef %in% resultsNames(dds))) stop_("係数 ", coef, " がありません：", paste(resultsNames(dds), collapse = ", "))
  res <- lfcShrink(dds, coef = coef, type = "apeglm", quiet = TRUE)
  setNames(res$log2FoldChange, rownames(res))
}

set.seed(1)

# ============================================================ 疼痛側（マウス）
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
lfc_pain <- shrunk_lfc(pb_pain[det_pain, , drop = FALSE], cd_pain, ~ group, "group_injury_vs_Naive")
prov$pain <- list(
  n_nuclei_total = ncol(x), n_nuclei_used = sum(keep),
  n_nuclei_excluded_by_sex = sum(sex != SEX_KEEP),
  excluded_conditions = I(sort(unique(setdiff(cond, c(PAIN_INJURY, PAIN_CONTROL))))),
  n_samples = ncol(pb_pain), n_samples_control = sum(cd_pain$group == "Naive"),
  n_samples_injury = sum(cd_pain$group == "injury"), samples = I(colnames(pb_pain)),
  n_genes = nrow(x), n_genes_detected = sum(det_pain))
rm(x); invisible(gc())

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
lfc_psych <- shrunk_lfc(pb_psych[det_psych, , drop = FALSE], cd_psych, ~ batch + condition,
                        "condition_Suicide_vs_Control")
prov$psych <- list(n_nuclei = length(cells), n_samples = ncol(pb_psych),
                   n_batches = nlevels(cd_psych$batch), samples = I(grp_levels),
                   n_genes = length(genes), n_genes_detected = sum(det_psych))

# ============================================================ オーソログ（HCOP 1 対 1）
h <- read_any(A$hcop, header = TRUE, select = c("human_symbol", "mouse_symbol"))
h <- unique(h[!(human_symbol %in% c("-", "")) & !(mouse_symbol %in% c("-", ""))])
h[, nh := .N, by = human_symbol][, nm := .N, by = mouse_symbol]
one2one <- h[nh == 1 & nm == 1, .(human_symbol, mouse_symbol)]

# ============================================================ 層スコア
uni <- readLines(A$universe); uni <- uni[nzchar(trimws(uni))]
dt <- data.table(symbol = uni)
dt[one2one, mouse_symbol := i.mouse_symbol, on = .(symbol = human_symbol)]
dt[, lfc_pain := unname(lfc_pain[mouse_symbol])]
dt[, lfc_psych := unname(lfc_psych[symbol])]
concord <- with(dt, !is.na(lfc_pain) & !is.na(lfc_psych) & sign(lfc_pain) == sign(lfc_psych) & sign(lfc_pain) != 0)
dt[, raw_score := ifelse(concord, pmin(abs(lfc_pain), abs(lfc_psych)), 0)]
setorder(dt, symbol)

fmt <- function(v) ifelse(is.na(v), "", formatC(v, digits = 10, format = "g"))
lines <- c("symbol,raw_score,lfc_pain,lfc_psych,mouse_symbol",
           paste(dt$symbol, fmt(dt$raw_score), fmt(dt$lfc_pain), fmt(dt$lfc_psych),
                 ifelse(is.na(dt$mouse_symbol), "", dt$mouse_symbol), sep = ","))
dir.create(dirname(A$out), showWarnings = FALSE, recursive = TRUE)
con <- file(A$out, "wb"); writeLines(lines, con, sep = "\n"); close(con)

prov$orthology <- list(n_pairs = nrow(h), n_one_to_one = nrow(one2one))
prov$score <- list(n_universe = length(uni),
                   n_both_lfc = sum(!is.na(dt$lfc_pain) & !is.na(dt$lfc_psych)),
                   n_concordant_nonzero = sum(dt$raw_score > 0),
                   n_discordant = sum(!is.na(dt$lfc_pain) & !is.na(dt$lfc_psych) & !concord))
prov$outputs <- list(layer = A$out)
writeLines(toJSON(prov, auto_unbox = TRUE, pretty = TRUE, digits = NA),
           sub("\\.csv$", "_provenance.json", A$out))
cat("=== L3 DONE ===\n")
