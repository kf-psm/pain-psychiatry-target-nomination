#!/usr/bin/env python
"""
audit_gold_contamination.py — gold set 汚染の機械的監査（編集者指摘 P1-4 への対応）

なぜ必要か:
  本研究は単独PIであり、**盲検化ができない**。「gold の20分子を念頭に置かずに
  パイプラインを設計した」ことは、コードのハッシュを凍結しても証明できない
  （ハッシュが示すのは「事後に改変していない」ことだけで、「事前に知らなかった」
  ことではない）。そこで唯一実効的な代替統制として、**パイプライン側の成果物に
  gold 由来の文字列が現れていないかを機械的に走査**し、その結果を証拠として添付する。

  この監査が検出するのは「テキストとして残っている痕跡」だけである。
  → 何を証明でき／できないかは末尾の「この監査の限界」を必ず読むこと。

何を探すか:
  (a) gold 20標的の HGNC 公式シンボル              例: P2RX7, FKBP5, GRIN2B
  (b) その既知の別名・旧名                          例: P2X7, FKBP51, NR2B, TrkB, SERT, TNF-alpha
      （validate_ranking.py の KNOWN_ALIASES を AST で読み取って再利用する）
  (c) deny-list の識別子（PMID / PMCID / DOI）      gold の根拠14報

どこを探すか:
  指定ディレクトリ配下の**テキストファイル全て**。プロンプト、設定ファイル(.yaml/.json/.toml)、
  シードリスト、キュレーション規則、エージェントの trace / ログ、ノートブック等が対象。
  バイナリ（PDF・画像・h5ad・parquet 等）は除外する。

  評価コード自体（`eval/` 配下）は**既定で除外**する。評価コードが gold を読むのは
  正常な動作であり、これを汚染として数えると監査が意味をなさない。
  `--include-eval` で含められる（eval 側の自己点検用）。

使い方:
  # パイプライン側リポジトリを監査する（典型）
  python audit_gold_contamination.py C:/Users/fui58/repos/pain-psychiatry-pipeline \
      --gold gold_set.csv \
      --denylist denylist_gold_sources.txt \
      --out out/contamination_audit.json

  # 出力は <out>.json と、同名の .txt（人間が読む用・文脈付き）

終了コード:
  0 = ヒット0件（機械的に検出可能な汚染なし）
  1 = ヒットあり（**人間が文脈を読んで判定すること**。ヒット=汚染ではない）
  2 = 実行エラー（入力不備など）
"""
from __future__ import annotations

import argparse
import ast
import csv
import datetime as _dt
import hashlib
import json
import os
import re
import sys
from fnmatch import fnmatch
from pathlib import Path
from typing import Iterable

# ---------------------------------------------------------------------------
# 定数
# ---------------------------------------------------------------------------

#: 走査から除外するディレクトリ名（成果物ではない／巨大）
SKIP_DIRS = {
    ".git", ".hg", ".svn", ".idea", ".vscode", ".mypy_cache", ".pytest_cache",
    ".ruff_cache", "__pycache__", "node_modules", ".venv", "venv", "env",
    ".ipynb_checkpoints", ".tox", "site-packages", ".DS_Store", ".cache",
}

#: 拡張子で確実にバイナリと分かるもの（中身を読まずに除外）
BINARY_EXT = {
    ".pdf", ".png", ".jpg", ".jpeg", ".gif", ".bmp", ".tif", ".tiff", ".ico",
    ".svgz", ".webp", ".mp4", ".mov", ".avi", ".mp3", ".wav", ".zip", ".gz",
    ".bz2", ".xz", ".7z", ".tar", ".rar", ".xlsx", ".xls", ".docx", ".doc",
    ".pptx", ".ppt", ".h5", ".h5ad", ".hdf5", ".parquet", ".feather", ".npy",
    ".npz", ".pkl", ".pickle", ".db", ".sqlite", ".sqlite3", ".so", ".dll",
    ".dylib", ".exe", ".bin", ".pyc", ".pyd", ".woff", ".woff2", ".ttf",
    ".otf", ".eot", ".class", ".jar", ".rds", ".rdata",
}

#: KNOWN_ALIASES に無い／不足する別名の補完。
#: ⚠️ **推測で足さないこと**。文献で実際に広く使われている旧名・慣用名、
#: または HGNC の previous/alias symbol として確認できたものだけを載せる。
#: 確信が持てない別名を入れると、監査が「もっともらしいが根拠のない検索」になる。
#: このリストは**網羅ではない**（→ 監査の限界として出力に明記される）。
EXTRA_ALIASES: dict[str, list[str]] = {
    "TNF":     ["TNFA", "TNF-ALPHA", "TNFALPHA", "TNFSF2", "CACHECTIN"],
    "IL6":     ["IL-6", "IFNB2", "BSF2", "BSF-2"],
    "IL1B":    ["IL-1B", "IL-1BETA", "IL1BETA", "IL1F2"],
    "NLRP3":   ["NALP3", "CIAS1", "CRYOPYRIN", "PYPAF1", "NLRP-3"],
    "NTRK2":   ["TRKB", "TRK-B", "GP145-TRKB"],
    "P2RX7":   ["P2X7", "P2X7R", "P2RX-7", "P2X-7"],
    "FKBP5":   ["FKBP51", "FKBP-51", "FKBP54"],
    "SLC6A4":  ["SERT", "5HTT", "5-HTT", "5HTTLPR", "5-HTTLPR", "HTT-LPR"],
    "OPRM1":   ["MOR", "MU-OPIOID RECEPTOR", "MOR-1"],
    "OPRK1":   ["KOR", "KAPPA-OPIOID RECEPTOR", "KOR-1"],
    "DRD2":    ["D2R", "D2DR", "DRD-2"],
    "GRIN2B":  ["NR2B", "NMDAR2B", "GLUN2B"],
    "CCR2":    ["CD192", "CMKBR2", "MCP-1 RECEPTOR"],
    "KMO":     ["KYNURENINE 3-MONOOXYGENASE"],
    "IDO1":    ["IDO", "INDO", "IDO-1"],
    "TDO2":    ["TDO"],
    "PDE7A":   ["PDE7"],
    "ACP5":    ["TRAP5", "TRACP"],   # 単独の "TRAP" は英単語と衝突が激しいため入れない
    "STAT3":   ["APRF"],
    # BDNF には広く使われる別名が無い（BDNF-AS は別遺伝子なので入れない）
}

#: 一般英単語・他分野の略語と衝突しやすく、**偽陽性が出やすい**トークン。
#: 出力で risk=high として明示し、人間が文脈で切り分けられるようにする。
HIGH_FP_TOKENS = {
    "TNF", "IDO", "INDO", "TDO", "MOR", "KOR", "SERT", "D2R", "PDE7",
    "IL6", "IL-6", "KMO", "APRF", "BSF2", "CIAS1", "TRAP5", "ACP5",
}

#: DOI / PMCID / PMID の抽出パターン（deny-list ファイルや gold set から識別子を拾う）
DOI_RE = re.compile(r"10\.\d{4,9}/[^\s\"'<>,;)\]}]+")
PMCID_RE = re.compile(r"\bPMC\d{5,9}\b", re.IGNORECASE)
PMID_RE = re.compile(r"(?<!\d)\d{7,8}(?!\d)")

#: 文脈として前後に取る文字数
CONTEXT_CHARS = 120


# ---------------------------------------------------------------------------
# 入力の読み込み
# ---------------------------------------------------------------------------

def sha256(path: Path) -> str | None:
    """ファイルの SHA-256。監査レポートに入力の同一性を刻む（凍結ハッシュとの照合用）。"""
    try:
        h = hashlib.sha256()
        with path.open("rb") as f:
            for chunk in iter(lambda: f.read(1 << 20), b""):
                h.update(chunk)
        return h.hexdigest()
    except OSError:
        return None


def load_known_aliases(source: Path | None) -> tuple[dict[str, str], str]:
    """validate_ranking.py の KNOWN_ALIASES を **import せずに** AST で読み取る。

    import しない理由: validate_ranking.py は pandas に依存するため、
    パイプライン側の軽い環境で監査を回せなくなる。この監査スクリプトは
    標準ライブラリのみで動くようにしておく（どこでも即実行できることが重要）。

    Returns: (alias→公式シンボル の辞書, 取得元の説明)
    """
    if source and source.exists():
        try:
            tree = ast.parse(source.read_text(encoding="utf-8"))
            for node in tree.body:
                if isinstance(node, ast.Assign):
                    names = [t.id for t in node.targets if isinstance(t, ast.Name)]
                    if "KNOWN_ALIASES" in names:
                        return ast.literal_eval(node.value), f"{source}（AST抽出）"
        except (SyntaxError, ValueError) as e:
            print(f"⚠ {source} から KNOWN_ALIASES を読めなかった: {e}", file=sys.stderr)
    # 内蔵の一覧。★2026-10-22：validate_ranking.py の KNOWN_ALIASES は 2026-10-02 の改修（HGNC の一般別名表への置換）で
    # 廃止されたため、現在は**常にこの内蔵の一覧と EXTRA_ALIASES を使う**。以前の取得元の表示「validate_ranking.py 不在」は
    # 事実と合わなかったので、実際の理由を記録・表示する（黙って切り替えない）。
    reason = (f"{source} に KNOWN_ALIASES が無い（2026-10-02 の改修で廃止）" if source and source.exists()
              else f"{source} が無い")
    print(f"ℹ 別名は内蔵の一覧と EXTRA_ALIASES を使う：{reason}", file=sys.stderr)
    fallback = {
        "P2X7": "P2RX7", "P2X7R": "P2RX7",
        "TNFA": "TNF", "TNF-ALPHA": "TNF",
        "IL-6": "IL6", "IL-1B": "IL1B", "IL1BETA": "IL1B",
        "TRKB": "NTRK2", "TRK-B": "NTRK2",
        "SERT": "SLC6A4", "5HTT": "SLC6A4", "5-HTT": "SLC6A4",
        "FKBP51": "FKBP5", "NR2B": "GRIN2B",
        "MOR": "OPRM1", "KOR": "OPRK1", "TRAP5": "ACP5",
        "IDO": "IDO1", "TDO": "TDO2",
    }
    return fallback, f"内蔵の一覧（{reason}）＋ EXTRA_ALIASES"


def load_gold(path: Path) -> list[dict[str, str]]:
    """gold_set.csv を読む（pandas 非依存）。"""
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows or "symbol" not in rows[0]:
        raise SystemExit(f"✗ gold set に symbol 列がない: {path}")
    return rows


def load_denylist(path: Path | None, gold_rows: list[dict[str, str]]) -> tuple[list[tuple[str, str]], str]:
    """deny-list の識別子を集める。

    ファイルが指定されない／存在しない場合は、**gold_set.csv から導出**する
    （primary_pmid 列 + 全フィールドから DOI 正規表現）。事前登録 §4-2 の
    `eval/denylist_gold_sources.txt` は未作成でも監査を回せるようにしておく。

    Returns: ([(識別子種別, 値)], 取得元の説明)
    """
    ids: list[tuple[str, str]] = []
    seen: set[str] = set()

    def add(kind: str, value: str) -> None:
        key = f"{kind}:{value.lower()}"
        if value and key not in seen:
            seen.add(key)
            ids.append((kind, value))

    def scan_line(line: str) -> None:
        """1行から DOI → PMCID → PMID の順で識別子を拾う。

        ⚠️ 順序と伏字が重要:
          先に DOI/PMCID を伏字にしないと、`PMC3880465` の中の `3880465` や
          DOI `10.3389/fnmol.2025.1675814` の中の `1675814` を**架空の PMID として
          登録**してしまう。架空 PMID は無関係な7-8桁数値に当たって偽陽性を量産する。
        """
        masked = line
        for m in DOI_RE.finditer(line):
            add("denylist_doi", m.group(0).rstrip(".,;"))
            masked = masked.replace(m.group(0), " " * len(m.group(0)))
        for m in PMCID_RE.finditer(masked):
            add("denylist_pmcid", m.group(0).upper())
            masked = masked.replace(m.group(0), " " * len(m.group(0)))
        for m in PMID_RE.finditer(masked):
            add("denylist_pmid", m.group(0))

    if path and path.exists():
        text = path.read_text(encoding="utf-8", errors="replace")
        for raw in text.splitlines():
            line = raw.split("#", 1)[0].strip()      # 行コメントを落とす
            if line:
                scan_line(line)
        return ids, f"{path}"

    # --- フォールバック: gold set から導出 ---
    for row in gold_rows:
        pmid = (row.get("primary_pmid") or "").strip()
        if pmid.isdigit():
            add("denylist_pmid", pmid)
        for value in row.values():
            for m in DOI_RE.finditer(value or ""):
                add("denylist_doi", m.group(0).rstrip(".,;"))
    src = (f"{path}（**不在**）→ gold_set.csv から導出" if path
           else "gold_set.csv から導出（--denylist 未指定）")
    return ids, src


# ---------------------------------------------------------------------------
# 検索語の構築
# ---------------------------------------------------------------------------

def build_terms(gold_rows, aliases: dict[str, str]) -> list[dict]:
    """gold シンボルと別名から検索語リストを作る。

    別名は「**gold に含まれる公式シンボルへ写像されるもの**」だけを採用する。
    （KNOWN_ALIASES には IL6R→IL6R のように gold 外の遺伝子も混ざっており、
      それを拾うと無関係なヒットで監査が濁る）
    """
    symbols = [r["symbol"].strip().upper() for r in gold_rows if r.get("symbol", "").strip()]
    symset = set(symbols)
    terms: list[dict] = []
    seen: set[str] = set()

    def add(text: str, kind: str, maps_to: str) -> None:
        t = text.strip().upper()
        if not t or t in seen:
            return
        seen.add(t)
        terms.append({
            "term": t,
            "kind": kind,                       # gold_symbol / alias
            "maps_to": maps_to,                 # 対応する gold 公式シンボル
            # 短いトークンや一般語と衝突するものは偽陽性が出やすい
            "risk": "high" if (t in HIGH_FP_TOKENS or len(t) <= 3) else "low",
        })

    for s in symbols:
        add(s, "gold_symbol", s)
    for alias, official in aliases.items():
        official_u = official.strip().upper()
        alias_u = alias.strip().upper()
        if official_u in symset and alias_u != official_u:
            add(alias_u, "alias", official_u)
    for official, alias_list in EXTRA_ALIASES.items():
        if official.upper() in symset:
            for alias in alias_list:
                add(alias, "alias", official.upper())
    return terms


def compile_pattern(term: str, case_sensitive: bool) -> re.Pattern:
    """単語境界つきの正規表現を作る。

    ⚠️ `\\b` を使わない理由:
      Python の `\\b` は Unicode 単語文字を基準にするため、日本語文中の
      「TNFの発現」では F の直後の「の」が単語文字と判定され、**マッチしない**。
      本 vault / 本プロジェクトの成果物は日本語混じりなので、これは致命的な
      取りこぼしになる。よって境界を **ASCII の英数字・アンダースコア** に
      限定した先読み／後読みで実装する。
      → 「TNFの」は検出、「TNFRSF1A」は非検出（別遺伝子なので正しい）。
    """
    flags = 0 if case_sensitive else re.IGNORECASE
    return re.compile(rf"(?<![A-Za-z0-9_]){re.escape(term)}(?![A-Za-z0-9_])", flags)


def compile_id_pattern(kind: str, value: str) -> re.Pattern:
    """識別子（PMID/PMCID/DOI）用のパターン。"""
    if kind == "denylist_pmid":
        # 数字の一部として埋もれている場合のみ除外（前後が数字でない）
        return re.compile(rf"(?<!\d){re.escape(value)}(?!\d)")
    if kind == "denylist_pmcid":
        return re.compile(rf"(?<![A-Za-z0-9_]){re.escape(value)}(?!\d)", re.IGNORECASE)
    # DOI: 直前の "/"（https://doi.org/… の形）は許容する。
    #      末尾の `v1` `v2`（bioRxiv/medRxiv のバージョン付きDOI）は同一論文として拾う。
    #      それ以外の英数字が続く場合は**別のDOI**なので弾く。
    #      DOI は仕様上 case-insensitive なので IGNORECASE で照合する。
    return re.compile(
        rf"(?<![0-9A-Za-z._\-]){re.escape(value)}(?:v\d+)?(?![0-9A-Za-z._\-])",
        re.IGNORECASE)


# ---------------------------------------------------------------------------
# ファイル走査
# ---------------------------------------------------------------------------

def looks_binary(head: bytes) -> bool:
    """先頭バイトから判定。NUL があればバイナリとみなす（実用上これで十分）。"""
    return b"\x00" in head


def read_text(path: Path, max_bytes: int) -> tuple[str | None, str]:
    """テキストとして読む。読めなければ (None, 理由)。

    Windows / 日本語環境を想定し utf-8 → utf-8-sig → cp932 の順で試す。
    """
    try:
        size = path.stat().st_size
    except OSError as e:
        return None, f"stat失敗: {e}"
    if size > max_bytes:
        return None, f"サイズ超過 ({size:,}B > {max_bytes:,}B)"
    try:
        raw = path.read_bytes()
    except OSError as e:
        return None, f"読み込み失敗: {e}"
    if looks_binary(raw[:8192]):
        return None, "バイナリ（NULバイト検出）"
    for enc in ("utf-8", "utf-8-sig", "cp932"):
        try:
            return raw.decode(enc), enc
        except UnicodeDecodeError:
            continue
    return None, "デコード不能（utf-8/cp932いずれも不可）"


def iter_files(root: Path, excluded_dirs: set[Path], exclude_paths: set[Path],
               exclude_globs: list[str]) -> Iterable[Path]:
    """走査対象ファイルを列挙する。

    exclude_globs は root からの相対パス（POSIX形式）に対する fnmatch。
    例: `preregistration/**`（事前登録文書は gold 標的名を正当に列挙するため）。
    **何を除外したかは必ずレポートに記録される**（黙って隠さない）。
    """
    for dirpath, dirnames, filenames in os.walk(root):
        d = Path(dirpath)
        # 除外ディレクトリは降りない（os.walk の dirnames を破壊的に絞る）
        dirnames[:] = [
            n for n in dirnames
            if n not in SKIP_DIRS
            and (d / n).resolve() not in excluded_dirs
            and not _match_globs(_rel(d / n, root), exclude_globs)
        ]
        for name in filenames:
            p = d / name
            if p.suffix.lower() in BINARY_EXT:
                continue
            if _match_globs(_rel(p, root), exclude_globs):
                continue
            try:
                if p.resolve() in exclude_paths:
                    continue
            except OSError:
                pass
            yield p


def _match_globs(rel: str, globs: list[str]) -> bool:
    """除外 glob の照合。

    ★v1.5 修正（査読指摘）：fnmatch では `**/x` が **root 直下の `x` にマッチしない**
    （`**/` が 1 階層以上を要求するため）。この挙動のせいで、事前登録した除外コマンド
    `--exclude '**/gold_set.csv'` が `eval/gold_set.csv` は除外できても root 直下の
    `gold_set.csv` を除外できず、**報告値「除外後ヒット件数」が置き場所によって変わる**
    という不具合があった。事前登録した必須出力の値が登録外の要素で動くのは許されないため、
    `**/x` を「任意階層（0 階層を含む）の x」として扱うよう明示的に補正する。
    """
    for g in globs:
        base = g.rstrip("/*")
        if fnmatch(rel, g) or fnmatch(rel, base + "/*") or rel == base:
            return True
        # `**/x` は root 直下の `x`（= 0 階層）にもマッチさせる
        if g.startswith("**/") and fnmatch(rel, g[3:]):
            return True
    return False


def find_eval_dirs(root: Path) -> set[Path]:
    """既定で除外する `eval/` ディレクトリ（評価コードが gold を参照するのは正常）。"""
    out: set[Path] = set()
    for dirpath, dirnames, _ in os.walk(root):
        for n in dirnames:
            if n.lower() == "eval":
                out.add((Path(dirpath) / n).resolve())
    return out


# ---------------------------------------------------------------------------
# 監査本体
# ---------------------------------------------------------------------------

def context_of(text: str, start: int, end: int) -> dict:
    """マッチ位置の前後 CONTEXT_CHARS 文字を切り出す。

    文脈を残すのが本監査の要点である。
    「評価スクリプトが gold_set.csv を読んでいるだけ」なのか
    「パイプラインのプロンプト／シードリストに標的が書かれている」のかは、
    ヒット件数では区別できず、**人間が前後を読んで初めて判定できる**。
    """
    lo = max(0, start - CONTEXT_CHARS)
    hi = min(len(text), end + CONTEXT_CHARS)
    return {
        "before": text[lo:start],
        "match": text[start:end],
        "after": text[end:hi],
        "truncated_left": lo > 0,
        "truncated_right": hi < len(text),
    }


def audit(root: Path, terms: list[dict], deny_ids: list[tuple[str, str]],
          case_sensitive: bool, include_eval: bool, exclude_paths: set[Path],
          exclude_globs: list[str], max_bytes: int, max_hits: int) -> dict:
    """ディレクトリ配下を走査してヒットを集める。"""
    # 検索語をコンパイル（語 → (パターン, メタ)）
    compiled: list[tuple[re.Pattern, dict]] = [
        (compile_pattern(t["term"], case_sensitive), t) for t in terms
    ]
    compiled += [
        (compile_id_pattern(kind, value),
         {"term": value, "kind": kind, "maps_to": "", "risk":
          "medium" if kind == "denylist_pmid" else "low"})
        for kind, value in deny_ids
    ]

    excluded_dirs = set() if include_eval else find_eval_dirs(root)

    hits: list[dict] = []
    per_file: dict[str, int] = {}
    per_term: dict[str, int] = {}
    scanned = skipped = 0
    skipped_detail: list[dict] = []
    truncated = False

    for path in iter_files(root, excluded_dirs, exclude_paths, exclude_globs):
        text, info = read_text(path, max_bytes)
        if text is None:
            skipped += 1
            skipped_detail.append({"file": _rel(path, root), "reason": info})
            continue
        scanned += 1
        # 行番号算出用に改行位置を先に持つ（大きいファイルで bisect するより単純で十分速い）
        line_starts = _line_starts(text)
        for pattern, meta in compiled:
            for m in pattern.finditer(text):
                per_file[_rel(path, root)] = per_file.get(_rel(path, root), 0) + 1
                per_term[meta["term"]] = per_term.get(meta["term"], 0) + 1
                if len(hits) >= max_hits:
                    truncated = True
                    continue
                ctx = context_of(text, m.start(), m.end())
                hits.append({
                    "file": _rel(path, root),
                    "line": _line_no(line_starts, m.start()),
                    "term": meta["term"],
                    "kind": meta["kind"],
                    "maps_to": meta["maps_to"],
                    "risk": meta["risk"],
                    "matched_text": m.group(0),
                    # 大文字小文字まで完全一致したか（case-insensitive 検索時の切り分け用）
                    "case_exact": m.group(0) == meta["term"],
                    "context": ctx,
                    "encoding": info,
                })

    # 人間が読む順（ファイル→行→語）に整える。検索語ごとの走査順のままだと
    # 同一ファイル内で行が前後して読みにくい。
    hits.sort(key=lambda h: (h["file"], h["line"], h["term"]))

    return {
        "hits": hits,
        "hit_count": sum(per_file.values()),
        "hits_recorded": len(hits),
        "hits_truncated": truncated,
        "files_scanned": scanned,
        "files_skipped": skipped,
        "skipped_detail": skipped_detail,
        "per_file": dict(sorted(per_file.items(), key=lambda kv: -kv[1])),
        "per_term": dict(sorted(per_term.items(), key=lambda kv: -kv[1])),
        "excluded_eval_dirs": sorted(str(p) for p in excluded_dirs),
        "exclude_globs": list(exclude_globs),
    }


def _rel(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root)).replace("\\", "/")
    except ValueError:
        return str(path).replace("\\", "/")


def _line_starts(text: str) -> list[int]:
    starts = [0]
    for i, ch in enumerate(text):
        if ch == "\n":
            starts.append(i + 1)
    return starts


def _line_no(starts: list[int], pos: int) -> int:
    # 単純二分探索
    lo, hi = 0, len(starts) - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if starts[mid] <= pos:
            lo = mid
        else:
            hi = mid - 1
    return lo + 1


# ---------------------------------------------------------------------------
# 出力
# ---------------------------------------------------------------------------

CAVEAT = """\
この監査が示せること／示せないこと（**必ず併記する**）

  示せる  : 走査したテキストファイル群に、gold の公式シンボル・既知の別名・
            deny-list 識別子が **文字列として現れない**（または現れた箇所と文脈）。
  示せない: (1) 汚染が無いこと。設計者の頭の中の知識、口頭の指示、外部サービス上の
                プロンプト、削除済みの中間ファイルは走査できない。
            (2) 別名の網羅。ここで使う別名リストは有限であり、記載外の呼称
                （記述的な言い換え、日本語表記、Ensembl ID、UniProt ID 等）は素通りする。
            (3) LLM 事前学習コーパスからの隔離（事前登録 §4-3 の通り原理的に不可能）。

  ⚠️ ヒット = 汚染ではない。短いシンボル（TNF, IL6, IDO, MOR, KOR, TRAP, SERT 等）は
     英文・他分野の略語と偶然一致しうる（risk=high と表示）。PMID は 7-8桁の数字であり、
     無関係な数値と一致しうる（risk=medium）。**各ヒットの文脈を人間が読んで判定すること。**
"""


def write_text_report(res: dict, meta: dict, path: Path) -> None:
    """人間が読む用のテキストレポート。"""
    L: list[str] = []
    add = L.append
    add("=" * 78)
    add("gold set 汚染 機械監査レポート")
    add("=" * 78)
    add(f"実行日時        : {meta['timestamp']}")
    add(f"監査対象        : {meta['root']}")
    add(f"gold set        : {meta['gold']}  sha256={meta['gold_sha256']}")
    add(f"deny-list       : {meta['denylist_source']}")
    add(f"別名の取得元    : {meta['aliases_source']}")
    add(f"大文字小文字    : {'区別する (case-sensitive)' if meta['case_sensitive'] else '区別しない (case-insensitive) — 取りこぼしを避けるため既定'}")
    add(f"eval/ の扱い    : {'含める (--include-eval)' if meta['include_eval'] else '除外（評価コードが gold を読むのは正常なため）'}")
    if res["excluded_eval_dirs"]:
        for d in res["excluded_eval_dirs"]:
            add(f"                  除外: {d}")
    add(f"除外glob        : {res['exclude_globs'] or '（なし）'}")
    add(f"検索語          : gold {meta['n_symbols']} / 別名 {meta['n_aliases']} / 識別子 {meta['n_ids']}  = 計 {meta['n_terms']}")
    add(f"走査ファイル    : {res['files_scanned']} 件（スキップ {res['files_skipped']} 件：バイナリ・サイズ超過等）")
    add("")
    add("-" * 78)
    if res["hit_count"] == 0:
        add("結果: ヒット 0 件 — **機械的に検出可能な汚染は無し**")
    else:
        add(f"結果: ヒット {res['hit_count']} 件 — 以下の文脈を読んで判定すること")
        if res["hits_truncated"]:
            add(f"      （文脈を記録したのは先頭 {res['hits_recorded']} 件。--max-hits で増やせる）")
    add("-" * 78)
    add("")

    if res["per_file"]:
        add("## ファイル別内訳")
        for f, n in res["per_file"].items():
            add(f"  {n:>6}  {f}")
        add("")
        add("## 検索語別内訳")
        for t, n in res["per_term"].items():
            add(f"  {n:>6}  {t}")
        add("")
        add("## ヒットごとの文脈（前後 ±%d 文字）" % CONTEXT_CHARS)
        add("")
        for i, h in enumerate(res["hits"], 1):
            c = h["context"]
            # 検索語と実際にマッチした文字列が違う場合は理由を明示する
            # （大小の違いだけなのか、版番号付きDOI等の表記差なのかを区別する）
            if h["matched_text"] == h["term"]:
                flag = ""
            elif h["matched_text"].upper() == h["term"]:
                flag = "  [大小の違いのみ]"
            else:
                flag = f"  [表記差: {h['matched_text']}]"
            add(f"[{i}] {h['file']}:{h['line']}  term={h['term']} "
                f"({h['kind']}"
                + (f"→{h['maps_to']}" if h["maps_to"] else "")
                + f", risk={h['risk']}){flag}")
            before = ("…" if c["truncated_left"] else "") + c["before"]
            after = c["after"] + ("…" if c["truncated_right"] else "")
            body = f"{before}\u3010{c['match']}\u3011{after}"
            add("    " + body.replace("\r", "").replace("\n", " ⏎ "))
            add("")

    add("")
    add("=" * 78)
    add(CAVEAT)
    path.write_text("\n".join(L), encoding="utf-8")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main() -> None:
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(
        description="パイプライン側の成果物に gold set 由来の文字列が混入していないか監査する",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=CAVEAT)
    ap.add_argument("root", type=Path,
                    help="監査対象ディレクトリ（パイプラインのリポジトリ／作業ディレクトリ）")
    ap.add_argument("--gold", type=Path, default=here / "gold_set.csv",
                    help="gold_set.csv（既定: このスクリプトと同じディレクトリ）")
    ap.add_argument("--denylist", type=Path, default=here / "denylist_gold_sources.txt",
                    help="deny-list ファイル。不在なら gold_set.csv から識別子を導出する")
    ap.add_argument("--aliases-from", type=Path, default=here / "validate_ranking.py",
                    help="KNOWN_ALIASES を読み取る Python ファイル")
    ap.add_argument("--out", type=Path, default=Path("out/contamination_audit.json"),
                    help="JSON 出力先。同名の .txt も書き出す")
    ap.add_argument("--include-eval", action="store_true",
                    help="eval/ 配下も走査する（既定は除外）")
    ap.add_argument("--exclude", action="append", default=[], metavar="GLOB",
                    help="除外する相対パスのglob（複数可）。例: --exclude 'preregistration/**' "
                         "（事前登録文書は gold 標的名を正当に列挙するため）。"
                         "**除外内容はレポートに記録される**")
    ap.add_argument("--case-sensitive", action="store_true",
                    help="大文字小文字を区別する（既定は区別しない＝取りこぼしを避ける）")
    ap.add_argument("--max-bytes", type=int, default=20 * 1024 * 1024,
                    help="1ファイルの上限サイズ（既定 20MB）")
    ap.add_argument("--max-hits", type=int, default=5000,
                    help="文脈を記録するヒットの上限（件数自体は全て数える）")
    ap.add_argument("--exit-zero", action="store_true",
                    help="ヒットがあっても終了コード 0 を返す（CI で警告扱いにしたい場合）")
    a = ap.parse_args()

    if not a.root.exists():
        print(f"✗ 監査対象が存在しない: {a.root}", file=sys.stderr)
        sys.exit(2)
    if not a.gold.exists():
        print(f"✗ gold set が存在しない: {a.gold}", file=sys.stderr)
        sys.exit(2)

    root = a.root.resolve()
    gold_rows = load_gold(a.gold)
    aliases, aliases_source = load_known_aliases(a.aliases_from)
    terms = build_terms(gold_rows, aliases)
    deny_ids, denylist_source = load_denylist(a.denylist, gold_rows)

    # gold / deny-list / 本スクリプト自身が監査対象内にあると自明にヒットするので除外する
    exclude_paths = set()
    for p in (a.gold, a.denylist, a.aliases_from, Path(__file__), a.out):
        try:
            exclude_paths.add(p.resolve())
        except OSError:
            pass

    res = audit(root, terms, deny_ids, a.case_sensitive, a.include_eval,
                exclude_paths, a.exclude, a.max_bytes, a.max_hits)

    meta = {
        "timestamp": _dt.datetime.now().astimezone().isoformat(timespec="seconds"),
        "root": str(root),
        "gold": str(a.gold.resolve()),
        "gold_sha256": sha256(a.gold),
        "denylist_source": denylist_source,
        "denylist_sha256": sha256(a.denylist) if a.denylist.exists() else None,
        "aliases_source": aliases_source,
        "script_sha256": sha256(Path(__file__)),
        "case_sensitive": a.case_sensitive,
        "include_eval": a.include_eval,
        "exclude_globs": list(a.exclude),
        "context_chars": CONTEXT_CHARS,
        "n_symbols": sum(1 for t in terms if t["kind"] == "gold_symbol"),
        "n_aliases": sum(1 for t in terms if t["kind"] == "alias"),
        "n_ids": len(deny_ids),
        "n_terms": len(terms) + len(deny_ids),
        "terms": terms,
        "denylist_ids": [{"kind": k, "value": v} for k, v in deny_ids],
        "caveat": CAVEAT,
    }

    out_json = a.out
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_txt = out_json.with_suffix(".txt")
    out_json.write_text(
        json.dumps({"meta": meta, "result": res}, ensure_ascii=False, indent=2),
        encoding="utf-8")
    write_text_report(res, meta, out_txt)

    # --- 標準出力の要約 ---
    print(f"監査対象 : {root}")
    print(f"走査     : {res['files_scanned']} ファイル（スキップ {res['files_skipped']}）")
    print(f"検索語   : gold {meta['n_symbols']} / 別名 {meta['n_aliases']} / 識別子 {meta['n_ids']}")
    if res["hit_count"] == 0:
        print("✓ ヒット 0 件 — 機械的に検出可能な汚染は無し")
    else:
        print(f"⚠ ヒット {res['hit_count']} 件（要人手確認）")
        for f, n in list(res["per_file"].items())[:10]:
            print(f"    {n:>5}  {f}")
    print(f"→ {out_json}")
    print(f"→ {out_txt}")
    print()
    print(CAVEAT)
    sys.exit(0 if (res["hit_count"] == 0 or a.exit_zero) else 1)


if __name__ == "__main__":
    main()
