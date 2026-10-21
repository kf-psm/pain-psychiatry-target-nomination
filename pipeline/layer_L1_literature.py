#!/usr/bin/env python
"""
layer_L1_literature.py — 文献層（L1）の点を付ける（事前登録 OSF §6-3-1）

    s_L1(g) = max(0, P(g) − N(g))
      P(g) = g について「疼痛側と精神側の両方に関与する」ことを示す、検証済みの一次主張の件数
      N(g) = g の両側性を明示的に否定する、検証済みの一次所見の件数

  ★ 1 件 = 論文 1 報（2026-10-21 PI 確定）。1 報の中で、g について疼痛側と精神側の**両方に**
    採択（accept）された支持の所見があれば P に +1。採択された反証の所見があれば N に +1
    （1 報に反証が複数あっても 1）。

┌─ 点を付ける前の照合（合わなければ点を付けずに止める）────────────────┐
│ 試走（2026-10-21）で、エージェントが記憶から書いた DOI が 10 報中 9 報誤っていた。│
│ そこで主張は **PMID だけ**を読む順番の表から写させ、次をすべて機械的に照合する。   │
│   1 コーパス・読む順番の表がスナップショット作成時から変わっていない（SHA-256）     │
│   2 コーパスの全件が検問所を通っている（`assert_gated`）                           │
│   3 本文テキストを保存した XML から作り直し、保存時の SHA-256 と一致する            │
│   4 選別の表：読む順番と PMID・順位が一致、3 条件と「適格」の判定が矛盾しない、    │
│     本文を取得できなかった論文を適格にしていない                                   │
│   5 主張の表：PMID が適格な論文のもの、項目が決めた語のどれか、                    │
│     **採択した主張の引用文が、その論文の本文に実際にある**                          │
│ 合わない行は**捨てずに止める**（捨てると、書き写しの誤りで点が消えることを機械が   │
│ 黙って決めてしまう）。エラーを全部まとめて表示するので、直してから再実行する。     │
└───────────────────────────────────────────────────────┘

数える論文（登録手順 5・6 の機械的な当てはめ）:
  読む順番の先頭から見ていき、「選別済み・不適格」は飛ばし、「適格・読了（claims_done=yes）」は数え、
  **「未選別」または「適格だが未読了」に当たったところで止める**。そこより後ろは読み終えていても
  数えない（読みにくい論文を飛ばして先へ進むことに得が無いようにするため）。
  撤回論文（Europe PMC の出版種別 "Retracted Publication" / 訂正情報 "Retraction in"）の主張は数えない（基準 4②）。

遺伝子名（2026-10-21 PI 確定）:
  human        HGNC の公式記号（母集団内）。旧名・別名なら止める（公式記号に直させる）。
               母集団外（非コード RNA など）は点に入れず件数を報告する。
  mouse / rat  記号が（大文字小文字を除いて）母集団の人の記号と同じで、かつ HCOP がその組を
               人とネズミの対応遺伝子として載せているものだけを人の遺伝子に読み替える。
               それ以外は点に入れず件数を報告する。

エージェントが書くファイル（--in-dir の中。本番は /home/fujimoto/claude-science-agent-out/main）:
  L1_screening.csv  1 論文 1 行：order, pmid, primary, both_sides, gene_measured, eligible, stage, reason, claims_done
      primary / both_sides / gene_measured / eligible は yes か no。eligible=yes ⇔ 3 条件すべて yes
      （ただし本文を取得できなかった論文は、3 条件すべて yes でも eligible=no〔基準 4③〕）。
      stage は abstract（抄録で決まった）か fulltext（本文で決めた）。claims_done は適格な論文で yes / no。
  L1_claims.csv     1 所見 1 行：pmid, gene, species, side, kind, evidence_type, direction, quote, location, verdict, reason
      species = human / mouse / rat、side = pain / psych、kind = support / negative、
      evidence_type = intervention / observational、verdict = accept / reject（確認役 critic の判定）。
      quote は本文テキストからの逐語の引用（途中を省くときは "..." で区切る。各断片が本文に順に現れること）。
      doi / pmcid の列を足した場合は、コーパスの値と一致しなければ止める。

サブコマンド:
  check  照合だけを行う（遺伝子名の読み替えはしない。pandas も母集団ファイルも要らない）。
         エージェントが 1 報終えるごとに実行してよい。--seal-dir を渡さなければ出力フォルダ側の
         スナップショットと索引を基準にする（＝書き写しの誤りを見つけるための道具であり、書き換えへの防壁ではない）。
  score  照合のうえで点を付け、層ファイルを書く（Claude Code が WS で実行する）。**--seal-dir が必須**：
         スナップショットと全文の索引は封印側（エージェントが書き込めない場所）を基準にし、出力フォルダ側の
         写しが 1 バイトでも違えば止める（2026-10-21、自動のセキュリティ点検の指摘で追加）。

使い方:
  python pipeline/layer_L1_literature.py check --in-dir /home/fujimoto/claude-science-agent-out/main
  python pipeline/layer_L1_literature.py score --in-dir /home/fujimoto/claude-science-agent-out/main \\
      --hcop-mouse <data>/HCOP/human_mouse_hcop_fifteen_column.txt.gz \\
      --hcop-rat   <data>/HCOP/human_rat_hcop_fifteen_column.txt.gz \\
      --out out/layer_L1_literature.csv

⚠️ このスクリプトは gold_set.csv を開かない。
"""
from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import io
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from jats_text import jats_to_text  # noqa: E402  本文テキストの作り方は 1 か所だけ
from retrieval_gate import GateError, assert_gated, load_corpus  # noqa: E402

SCRIPT_VERSION = "layer_L1_literature/1.0"
REPO_ROOT = HERE.parent

YESNO = {"yes", "no"}
ENUMS = {
    "species": {"human", "mouse", "rat"},
    "side": {"pain", "psych"},
    "kind": {"support", "negative"},
    "evidence_type": {"intervention", "observational"},
    "verdict": {"accept", "reject"},
}
SCREEN_COLS = ["order", "pmid", "primary", "both_sides", "gene_measured", "eligible", "stage", "reason", "claims_done"]
CLAIM_COLS = ["pmid", "gene", "species", "side", "kind", "evidence_type", "direction", "quote",
              "location", "verdict", "reason"]
FRAGMENT_MIN = 15                     # "..." で区切った引用の 1 断片の最短の長さ（短すぎる断片はどこにでも当たる）


class L1Error(RuntimeError):
    pass


# ---------------------------------------------------------------- 文字の正規化（引用の照合用）

_TRANS = str.maketrans({
    "‐": "-", "‑": "-", "‒": "-", "–": "-", "—": "-", "―": "-",
    "−": "-", "﹣": "-", "－": "-",
    "‘": "'", "’": "'", "‚": "'", "‛": "'", "′": "'",
    "“": '"', "”": '"', "„": '"', "″": '"',
    " ": " ", " ": " ", " ": " ", " ": " ", " ": " ", " ": " ",
    "­": None, "​": None, "‌": None, "‍": None, "﻿": None,
})


def norm_text(s: str) -> str:
    """引用と本文を同じ形にそろえる（Unicode の互換正規化・ダッシュと引用符の統一・空白の圧縮・大文字小文字）。"""
    s = unicodedata.normalize("NFKC", s or "").translate(_TRANS)
    return re.sub(r"\s+", " ", s).strip().casefold()


def quote_in_text(quote: str, text_norm: str) -> bool:
    parts = [norm_text(p) for p in re.split(r"\.\.\.|…", quote)]
    parts = [p for p in parts if p]
    if not parts or any(len(p) < FRAGMENT_MIN for p in parts):
        return False
    pos = 0
    for p in parts:
        i = text_norm.find(p, pos)
        if i < 0:
            return False
        pos = i + len(p)
    return True


# ---------------------------------------------------------------- 入力の読み込み

def _sha(p: Path) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _read_csv(p: Path) -> list[dict]:
    if not p.exists():
        raise L1Error(f"ファイルがありません: {p}")
    with open(p, encoding="utf-8-sig", newline="") as f:
        return [{k.strip(): (v or "").strip() for k, v in r.items() if k is not None}
                for r in csv.DictReader(f)]


SEALED_FILES = ("L1_corpus_snapshot.json", "fulltext_index.jsonl")


def load_inputs(in_dir: Path, errors: list[str], seal_dir: Path | None = None) -> dict:
    base = in_dir
    if seal_dir is not None:
        for name in SEALED_FILES:
            a, b = in_dir / name, seal_dir / name
            if a.exists() != b.exists() or (a.exists() and a.read_bytes() != b.read_bytes()):
                raise L1Error(f"{name} が封印した写しと一致しません（出力フォルダ側が書き換えられた疑い）。"
                              "**原因を特定するまで進めない。**")
        base = seal_dir                                   # 基準は封印側
    snap_p = base / "L1_corpus_snapshot.json"
    if not snap_p.exists():
        raise L1Error(f"スナップショットがありません: {snap_p}（build_L1_corpus.py search の出力）")
    snap = json.loads(snap_p.read_text(encoding="utf-8"))
    for name, h in snap["files"].items():
        if _sha(in_dir / name) != h:
            raise L1Error(f"{name} がスナップショット作成後に変更されています（SHA-256 不一致）。"
                          "**原因を特定するまで進めない。**")
    corpus = load_corpus(in_dir / "corpus_records.jsonl")
    try:
        assert_gated(corpus)
    except GateError as e:
        raise L1Error(str(e)) from e
    by_pmid = {r["pmid"]: r for r in corpus if r.get("_gate", {}).get("stage") == "search"}
    with open(in_dir / "L1_reading_order.csv", encoding="utf-8", newline="") as f:
        order = list(csv.DictReader(f))

    idx: dict[str, dict] = {}
    ip = base / "fulltext_index.jsonl"
    if ip.exists():
        for ln in ip.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                r = json.loads(ln)
                if r["pmid"] in idx:                      # 取得は 1 論文 1 行（再試行は確定しない状態のときだけ）
                    errors.append(f"fulltext_index.jsonl: PMID {r['pmid']} の行が 2 つある")
                idx[r["pmid"]] = r
    return {"snap": snap, "by_pmid": by_pmid, "order": order, "index": idx}


_TEXT_CACHE: dict[str, str] = {}


def verified_text(in_dir: Path, pmid: str, idx: dict, errors: list[str]) -> str | None:
    """保存した XML から本文を作り直し、保存時の SHA-256 と照合して、正規化した本文を返す。"""
    if pmid in _TEXT_CACHE:
        return _TEXT_CACHE[pmid]
    ent = idx.get(pmid)
    if not ent or ent.get("status") != "ok":
        return None
    xml_p, txt_p = in_dir / "fulltext" / f"{pmid}.xml", in_dir / "fulltext" / f"{pmid}.txt"
    if not xml_p.exists() or _sha(xml_p) != ent["xml_sha256"]:
        errors.append(f"PMID {pmid}: 全文 XML が無いか、取得時から変わっている（SHA-256 不一致）")
        return None
    try:
        text = jats_to_text(xml_p.read_bytes())
    except Exception as e:                       # 壊れた XML は照合できない（主張は採択できない）
        errors.append(f"PMID {pmid}: 全文 XML から本文を作れない（{type(e).__name__}: {e}）")
        return None
    h = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if h != ent["txt_sha256"] or not txt_p.exists() or _sha(txt_p) != h:
        errors.append(f"PMID {pmid}: 本文テキストが XML から作り直したものと一致しない（書き換えの疑い）")
        return None
    _TEXT_CACHE[pmid] = norm_text(text)
    return _TEXT_CACHE[pmid]


# ---------------------------------------------------------------- 照合

def check(in_dir: Path, seal_dir: Path | None = None) -> dict:
    """照合だけを行う。errors が空なら合格。数える論文と、照合済みの主張を返す。"""
    errors: list[str] = []
    inp = load_inputs(in_dir, errors, seal_dir)
    order, by_pmid, idx = inp["order"], inp["by_pmid"], inp["index"]
    order_by_pmid = {r["pmid"]: r for r in order}

    # ---- 選別の表 ----
    screening = _read_csv(in_dir / "L1_screening.csv") if (in_dir / "L1_screening.csv").exists() else []
    if screening and set(SCREEN_COLS) - set(screening[0]):
        errors.append(f"L1_screening.csv に列が足りない: {sorted(set(SCREEN_COLS) - set(screening[0]))}")
        screening = []
    scr: dict[str, dict] = {}
    for i, r in enumerate(screening, 2):
        where = f"L1_screening.csv {i} 行目（PMID {r['pmid']}）"
        o = order_by_pmid.get(r["pmid"])
        if o is None:
            errors.append(f"{where}: 読む順番の表に無い PMID"); continue
        if r["order"] != o["order"]:
            errors.append(f"{where}: order が読む順番の表（{o['order']}）と違う")
        if r["pmid"] in scr:
            errors.append(f"{where}: 同じ PMID が 2 回ある"); continue
        bad = [c for c in ("primary", "both_sides", "gene_measured", "eligible") if r[c] not in YESNO]
        if bad:
            errors.append(f"{where}: {bad} は yes か no で書く（決まらないものは本文で判定して埋める）"); continue
        if r["stage"] not in ("abstract", "fulltext"):
            errors.append(f"{where}: stage は abstract か fulltext")
        all3 = all(r[c] == "yes" for c in ("primary", "both_sides", "gene_measured"))
        has_text = idx.get(r["pmid"], {}).get("status") == "ok"
        if r["eligible"] == "yes" and not all3:
            errors.append(f"{where}: eligible=yes なのに 3 条件のどれかが no（適格は 3 条件すべて yes のときだけ）")
        if r["eligible"] == "no" and all3 and has_text:
            errors.append(f"{where}: 3 条件すべて yes で本文もあるのに eligible=no（不適格にできるのは、"
                          "条件のどれかが no のときか、本文を取得できなかったとき〔基準 4③〕だけ）")
        if r["eligible"] == "yes":
            if r["claims_done"] not in YESNO:
                errors.append(f"{where}: 適格な論文は claims_done を yes か no で書く")
            if idx.get(r["pmid"], {}).get("status") != "ok":
                errors.append(f"{where}: 本文を取得できていない論文を適格にしている（基準 4③：本文にアクセスできない文献は除外）")
        if not r["reason"]:
            errors.append(f"{where}: 判定の理由が空（登録手順 3：判定と理由を 1 件ずつ記録する）")
        scr[r["pmid"]] = r

    # ---- 数える論文（読む順番の先頭から途切れずに読了したもの） ----
    counted: list[str] = []
    frontier = None
    for o in order:
        s = scr.get(o["pmid"])
        if s is None or (s["eligible"] == "yes" and s["claims_done"] != "yes"):
            frontier = o
            break
        if s["eligible"] == "yes":
            counted.append(o["pmid"])
    beyond_done = [p for p, s in scr.items() if s["eligible"] == "yes" and s["claims_done"] == "yes"
                   and p not in counted]

    # ---- 主張の表 ----
    claims = _read_csv(in_dir / "L1_claims.csv") if (in_dir / "L1_claims.csv").exists() else []
    if claims and set(CLAIM_COLS) - set(claims[0]):
        errors.append(f"L1_claims.csv に列が足りない: {sorted(set(CLAIM_COLS) - set(claims[0]))}")
        claims = []
    checked: list[dict] = []
    for i, c in enumerate(claims, 2):
        where = f"L1_claims.csv {i} 行目（PMID {c['pmid']}・{c['gene']}）"
        s = scr.get(c["pmid"])
        if c["pmid"] not in order_by_pmid:
            errors.append(f"{where}: 読む順番の表に無い PMID（PMID は表から写す）"); continue
        if s is None or s["eligible"] != "yes":
            errors.append(f"{where}: 選別で適格になっていない論文の主張"); continue
        bad = [k for k, allowed in ENUMS.items() if c[k] not in allowed]
        if bad:
            errors.append(f"{where}: {', '.join(f'{k}={c[k]!r}' for k in bad)} は決めた語のどれかで書く "
                          f"（{', '.join(f'{k}: {sorted(ENUMS[k])}' for k in bad)}）")
            continue
        if not c["gene"]:
            errors.append(f"{where}: gene が空"); continue
        rec = by_pmid[c["pmid"]]
        for col in ("doi", "pmcid"):
            if c.get(col) and c[col].lower() != (rec.get(col) or "").lower():
                errors.append(f"{where}: {col}={c[col]} がコーパスの値 {rec.get(col)!r} と違う（識別子は表から写す）")
        if c["verdict"] == "accept":
            text = verified_text(in_dir, c["pmid"], idx, errors)
            if text is None:
                errors.append(f"{where}: 本文が確認できない論文の主張を採択している")
                continue
            if not quote_in_text(c["quote"], text):
                errors.append(f"{where}: 引用文が本文に見つからない（本文テキストから逐語で写す。"
                              f"省略は \"...\" で区切り、各断片 {FRAGMENT_MIN} 文字以上）")
                continue
        checked.append({**c, "_row": i, "_retracted": rec.get("retracted") is True})

    retracted = sorted((p for p, r in by_pmid.items() if r.get("retracted") is True), key=int)
    return {"errors": errors, "snapshot": inp["snap"], "order": order, "screening": scr,
            "retracted_pmids": retracted,
            "counted_pmids": counted, "frontier": frontier, "done_beyond_frontier": sorted(beyond_done),
            "claims": checked, "n_claim_rows": len(claims), "index": idx}


# ---------------------------------------------------------------- 遺伝子名の読み替え

def _open_text(p: Path):
    return io.TextIOWrapper(gzip.open(p), encoding="utf-8") if str(p).endswith(".gz") else open(p, encoding="utf-8")


def load_hcop_pairs(path: Path, species: str) -> set[tuple[str, str]]:
    """HCOP の (人の記号, ネズミの記号) の組（大文字にそろえる）。support の数は問わない。"""
    with _open_text(path) as f:
        rd = csv.DictReader(f, delimiter="\t")
        col = f"{species}_symbol"
        if col not in rd.fieldnames or "human_symbol" not in rd.fieldnames:
            raise L1Error(f"{path}: human_symbol と {col} の列が必要です")
        return {(r["human_symbol"].upper(), r[col].upper()) for r in rd
                if r["human_symbol"] not in ("", "-") and r[col] not in ("", "-")}


def load_alias_upper(path: Path) -> dict[str, str]:
    with open(path, encoding="utf-8", newline="") as f:
        return {r["alias"].upper(): r["official_symbol"].upper() for r in csv.DictReader(f, delimiter="\t")}


def map_gene(gene: str, species: str, uni_upper: dict[str, str], alias: dict[str, str],
             pairs: dict[str, set[tuple[str, str]]]) -> tuple[str | None, str]:
    """(人の記号 or None, 状態)。状態は mapped / alias_error / out_of_universe / unmapped_rodent。"""
    g = gene.strip().upper()
    if species == "human":
        if g in uni_upper:
            return uni_upper[g], "mapped"
        if g in alias:
            return None, "alias_error"
        return None, "out_of_universe"
    if g in uni_upper and (g, g) in pairs[species]:
        return uni_upper[g], "mapped"
    return None, "unmapped_rodent"


# ---------------------------------------------------------------- 点数

def score(res: dict, uni: list[str], alias: dict[str, str], pairs: dict[str, set[tuple[str, str]]]) -> dict:
    uni_upper = {s.upper(): s for s in uni}
    counted = set(res["counted_pmids"])
    support = defaultdict(lambda: defaultdict(set))       # gene -> pmid -> {sides}
    negative = defaultdict(set)                           # gene -> {pmid}
    status_rows, errors = [], []
    st = Counter()
    breakdown = {"species": Counter(), "side": Counter(), "evidence_type": Counter(), "kind": Counter()}
    for c in res["claims"]:
        human, mstat = map_gene(c["gene"], c["species"], uni_upper, alias, pairs)
        if mstat == "alias_error":
            errors.append(f"L1_claims.csv {c['_row']} 行目: {c['gene']} は HGNC の旧名・別名"
                          f"（公式記号 {alias[c['gene'].strip().upper()]} に直す）")
        if c["verdict"] != "accept":
            s = "rejected_by_critic"
        elif c["pmid"] not in counted:
            s = "not_counted_beyond_reading_frontier"
        elif c["_retracted"]:
            s = "excluded_retracted"
        elif human is None:
            s = mstat
        else:
            s = "counted"
            for k in breakdown:
                breakdown[k][c[k]] += 1
            if c["kind"] == "support":
                support[human][c["pmid"]].add(c["side"])
            else:
                negative[human].add(c["pmid"])
        st[s] += 1
        status_rows.append({"row": c["_row"], "pmid": c["pmid"], "gene": c["gene"], "species": c["species"],
                            "human_symbol": human or "", "side": c["side"], "kind": c["kind"],
                            "verdict": c["verdict"], "status": s})
    if errors:
        return {"errors": errors}

    rows = []
    for g in sorted(set(support) | set(negative)):
        sp = sorted((p for p, sides in support[g].items() if sides >= {"pain", "psych"}), key=int)
        ng = sorted(negative[g], key=int)
        rows.append({"symbol": g, "raw_score": max(0, len(sp) - len(ng)),
                     "n_support_papers": len(sp), "n_negative_papers": len(ng),
                     "support_pmids": ";".join(sp), "negative_pmids": ";".join(ng)})
    return {"errors": [], "rows": rows, "status_rows": status_rows, "status_counts": dict(st),
            "breakdown_counted_claims": {k: dict(v) for k, v in breakdown.items()}}


def run_score(in_dir: Path, out: Path, universe_p: Path, alias_p: Path, hcop: dict[str, Path],
              seal_dir: Path) -> dict:
    import pandas as pd                      # score のときだけ使う（check は標準ライブラリだけで動く）
    from layer_common import load_universe, sha256, write_json, write_layer

    res = check(in_dir, seal_dir)
    if res["errors"]:
        raise L1Error("照合で問題が見つかりました（点は付けていない）:\n  - " + "\n  - ".join(res["errors"]))
    uni = load_universe(universe_p)
    alias = load_alias_upper(alias_p)
    pairs = {sp: load_hcop_pairs(p, sp) for sp, p in hcop.items()}
    sc = score(res, uni, alias, pairs)
    if sc["errors"]:
        raise L1Error("遺伝子名の問題（点は付けていない）:\n  - " + "\n  - ".join(sc["errors"]))

    cols = ["symbol", "raw_score", "n_support_papers", "n_negative_papers", "support_pmids", "negative_pmids"]
    df = pd.DataFrame(sc["rows"], columns=cols)
    write_layer(df, uni, out)
    audit_p = out.with_name(out.stem + "_claims_audit.csv")
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=["row", "pmid", "gene", "species", "human_symbol", "side", "kind",
                                        "verdict", "status"], lineterminator="\n")
    w.writeheader()
    w.writerows(sc["status_rows"])
    audit_p.write_bytes(buf.getvalue().encode("utf-8"))

    scr = res["screening"]
    order = res["order"]
    eligible = [p for p, s in scr.items() if s["eligible"] == "yes"]
    prov = {
        "script": SCRIPT_VERSION, "script_sha256": sha256(Path(__file__)),
        "run_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "counting_unit": "paper (one paper = one claim; 2026-10-21 PI)",
        "rodent_mapping": "same symbol (case-insensitive) and listed by HCOP (2026-10-21 PI)",
        "inputs": {
            "snapshot_pmid_list_sha256": res["snapshot"]["pmid_list_sha256"],
            "seal_dir": str(seal_dir),
            **{f"sealed_{n}": sha256(seal_dir / n) for n in SEALED_FILES},
            "corpus_records.jsonl": sha256(in_dir / "corpus_records.jsonl"),
            "L1_reading_order.csv": sha256(in_dir / "L1_reading_order.csv"),
            "L1_screening.csv": sha256(in_dir / "L1_screening.csv"),
            "L1_claims.csv": sha256(in_dir / "L1_claims.csv"),
            "universe": sha256(universe_p), "alias_map": sha256(alias_p),
            **{f"hcop_{sp}": sha256(p) for sp, p in hcop.items()},
        },
        "papers": {
            "n_in_reading_order": len(order),
            "n_screened": len(scr),
            "n_eligible": len(eligible),
            "n_counted": len(res["counted_pmids"]),
            "reading_frontier": (res["frontier"] or {}).get("order"),
            "n_not_reached_at_run": len(order) - (int(res["frontier"]["order"]) - 1 if res["frontier"] else len(order)),
            "n_done_but_beyond_frontier": len(res["done_beyond_frontier"]),
            "n_counted_retracted_excluded": len(set(res["counted_pmids"]) & set(res["retracted_pmids"])),
        },
        "claims": {"n_rows": res["n_claim_rows"], "status": sc["status_counts"],
                   "breakdown_counted": sc["breakdown_counted_claims"]},
        "genes": {"n_with_any_counted_claim": len(sc["rows"]),
                  "n_nonzero": int(sum(1 for r in sc["rows"] if r["raw_score"] > 0))},
        "output": {"path": str(out), "sha256": sha256(out), "claims_audit": str(audit_p),
                   "claims_audit_sha256": sha256(audit_p)},
    }
    write_json(prov, out.with_name(out.stem + "_provenance.json"))
    return prov


# ---------------------------------------------------------------- CLI

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", help="照合だけ（エージェントが随時実行してよい）")
    c.add_argument("--in-dir", required=True)
    c.add_argument("--seal-dir", default=None, help="封印フォルダ（渡せば封印側を基準にする）")
    s = sub.add_parser("score", help="照合のうえ点を付ける（Claude Code が WS で実行）")
    s.add_argument("--in-dir", required=True)
    s.add_argument("--out", required=True)
    s.add_argument("--seal-dir", required=True, help="build_L1_corpus.py と同じ封印フォルダ")
    s.add_argument("--hcop-mouse", required=True)
    s.add_argument("--hcop-rat", required=True)
    s.add_argument("--universe", default=str(REPO_ROOT / "eval" / "universe_protein_coding.txt"))
    s.add_argument("--alias-map", default=str(REPO_ROOT / "eval" / "hgnc_alias_map.tsv"))
    a = ap.parse_args(argv)
    try:
        if a.cmd == "check":
            res = check(Path(a.in_dir), Path(a.seal_dir) if a.seal_dir else None)
            if res["errors"]:
                print(f"✗ 照合で {len(res['errors'])} 件の問題:")
                for e in res["errors"]:
                    print("  - " + e)
                print("=== CHECK FAILED ===")
                return 1
            fr = res["frontier"]
            print(json.dumps({
                "ok": True, "n_screened": len(res["screening"]),
                "n_counted_papers": len(res["counted_pmids"]),
                "next_paper_in_order": ({"order": fr["order"], "pmid": fr["pmid"]} if fr else None),
                "done_but_beyond_frontier": res["done_beyond_frontier"],
                "n_claim_rows": res["n_claim_rows"],
            }, ensure_ascii=False, indent=2))
            print("=== CHECK OK ===")
            return 0
        prov = run_score(Path(a.in_dir), Path(a.out), Path(a.universe), Path(a.alias_map),
                         {"mouse": Path(a.hcop_mouse), "rat": Path(a.hcop_rat)}, Path(a.seal_dir))
        print(json.dumps({k: prov[k] for k in ("papers", "claims", "genes")}, ensure_ascii=False, indent=2))
        print("=== DONE ===")
        return 0
    except L1Error as e:
        print(f"✗ 中止：{e}", file=sys.stderr)
        print("=== ABORTED ===")
        return 2


if __name__ == "__main__":
    sys.exit(main())
