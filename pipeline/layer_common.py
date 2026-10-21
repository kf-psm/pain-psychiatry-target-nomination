#!/usr/bin/env python
"""
layer_common.py — 層スクリプトの共通部品（事前登録 OSF §6-3-1）

  - rank_percentile()  層内正規化（§6-3-1(2)）。L2 の内部合成と、統合スコアの両方が使う
  - load_universe()    母集団（eval/universe_protein_coding.txt・19,299 遺伝子）
  - load_hgnc()        HGNC complete set から Entrez ID / UniProt accession → 公式記号の対応表
  - write_layer()      層出力の契約（母集団の全遺伝子を 1 行ずつ・記号順・LF・数値の書式固定）
  - sha256()           入力ファイルの来歴記録用

★ 正規化を各層スクリプトに複製しないこと。2 つの実装が並存すると、片方だけ登録文と
  食い違っても気づけない（遮断リストの正規化で 2026-10-02 に実際に起きた）。
"""
from __future__ import annotations

import hashlib
import io
import json
from pathlib import Path

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parent.parent
UNIVERSE_DEFAULT = REPO_ROOT / "eval" / "universe_protein_coding.txt"


def rank_percentile(raw: pd.Series) -> pd.Series:
    """§6-3-1(2) の層内正規化。

    raw > 0 の遺伝子だけに昇順の順位（同点は平均順位）を付けて n（raw > 0 の件数）で割る。
    最上位 = 1、最下位の非ゼロ = 1/n。raw が 0 以下・欠測の遺伝子は 0 のまま。

    説明用の仮の数値：raw = (10, 10, 50, 200000, 0) → (0.375, 0.375, 0.75, 1.0, 0)
    """
    raw = pd.to_numeric(raw, errors="coerce")
    out = pd.Series(0.0, index=raw.index)
    pos = raw.notna() & (raw > 0)
    n = int(pos.sum())
    if n:
        out[pos] = raw[pos].rank(method="average", ascending=True) / n
    return out.round(TIE_DECIMALS)


# 小数の計算誤差で「数学的には同じ点」が崩れないよう、点数は小数点以下 12 桁で丸める。
# 例：1/6 + 1/4 と 5/12 はどちらも 0.41666… だが、浮動小数点では 5/12 のほうが 6e-17 大きくなり、
# 丸めないと同点の決め方（事前登録：固定 salt の SHA-256 順）が働かずに誤差で順位が決まる（2026-10-21 合成テストで検出）。
# 真に異なる点どうしの差は 1/(2·19,299²) ≈ 1.3e-9 より大きいので、12 桁の丸めで区別が失われることはない。
TIE_DECIMALS = 12


def load_universe(path: Path | str = UNIVERSE_DEFAULT) -> list[str]:
    syms = [ln.strip() for ln in io.open(path, encoding="utf-8").read().splitlines() if ln.strip()]
    if len(set(syms)) != len(syms):
        raise SystemExit(f"母集団に重複があります: {path}")
    return syms


def load_hgnc(path: Path | str) -> tuple[dict[str, str], dict[str, str], dict]:
    """(entrez→記号, accession→記号, 診断) を返す。

    accession が複数の記号に結びつく場合は**対応づけない**（曖昧な対応は除外する。
    別名表の規則 R2 と同じ考え方）。
    """
    h = pd.read_csv(path, sep="\t", dtype=str, usecols=["symbol", "entrez_id", "uniprot_ids"])
    ent2sym = {e: s for e, s in zip(h["entrez_id"], h["symbol"]) if isinstance(e, str) and e}
    acc_map: dict[str, set[str]] = {}
    for s, u in zip(h["symbol"], h["uniprot_ids"]):
        if isinstance(u, str):
            for a in u.split("|"):
                a = a.strip()
                if a:
                    acc_map.setdefault(a, set()).add(s)
    acc2sym = {a: next(iter(v)) for a, v in acc_map.items() if len(v) == 1}
    diag = {"n_entrez": len(ent2sym), "n_accessions": len(acc_map),
            "n_accessions_ambiguous_dropped": sum(1 for v in acc_map.values() if len(v) > 1)}
    return ent2sym, acc2sym, diag


def _fmt(v) -> str:
    if v is None or (isinstance(v, float) and pd.isna(v)):
        return ""
    if isinstance(v, (bool,)):
        return "1" if v else "0"
    if isinstance(v, float):
        return f"{v:.10g}"
    return str(v)


def write_layer(df: pd.DataFrame, universe: list[str], path: Path | str) -> None:
    """層出力の契約：列 symbol, raw_score（＋任意列）、母集団の全遺伝子を 1 行ずつ、記号順。

    - 母集団に無い記号が混ざっていたら例外（黙って落とさない）
    - 母集団にあって df に無い遺伝子は raw_score = 0（行を落とさない）
    - 改行は LF、数値は有効数字 10 桁で固定（同じ入力から同じバイト列が出る）
    """
    if "symbol" not in df or "raw_score" not in df:
        raise SystemExit("出力には symbol と raw_score の列が必要です")
    extra = set(df["symbol"]) - set(universe)
    if extra:
        raise SystemExit(f"母集団外の記号が出力に混入: {sorted(extra)[:5]}")
    if df["symbol"].duplicated().any():
        raise SystemExit("出力に記号の重複があります")
    full = pd.DataFrame({"symbol": sorted(universe)}).merge(df, on="symbol", how="left")
    full["raw_score"] = pd.to_numeric(full["raw_score"]).fillna(0.0)
    cols = ["symbol", "raw_score"] + [c for c in df.columns if c not in ("symbol", "raw_score")]
    lines = [",".join(cols)]
    for row in full[cols].itertuples(index=False):
        lines.append(",".join(_fmt(v) for v in row))
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_bytes(("\n".join(lines) + "\n").encode("utf-8"))


def sha256(path: Path | str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def write_json(obj: dict, path: Path | str) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_bytes((json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=False) + "\n").encode("utf-8"))
