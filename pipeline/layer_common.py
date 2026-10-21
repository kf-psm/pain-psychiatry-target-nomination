#!/usr/bin/env python
"""
layer_common.py — 層スクリプトの共通部品（事前登録 OSF §6-3-1）

  - rank_percentile_exact() 層内正規化（§6-3-1(2)）を**分数のまま**返す。L2 の内部合成と統合スコアが使う
  - rank_percentile()  同じ値を小数（倍精度）にしたもの（表示・報告用）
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
from fractions import Fraction
from pathlib import Path

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parent.parent
UNIVERSE_DEFAULT = REPO_ROOT / "eval" / "universe_protein_coding.txt"


def rank_percentile_exact(raw: pd.Series) -> pd.Series:
    """§6-3-1(2) の層内正規化を**分数（Fraction）のまま**返す。

    raw > 0 の遺伝子だけに昇順の順位（同点は平均順位）を付けて n（raw > 0 の件数）で割る。
    最上位 = 1、最下位の非ゼロ = 1/n。raw が 0 以下・欠測の遺伝子は 0 のまま。
    平均順位は必ず整数か「整数 + 1/2」なので、値は `k / (2n)`（k は整数）の分数として誤差なく表せる。

    説明用の仮の数値：raw = (10, 10, 50, 200000, 0) → (3/8, 3/8, 3/4, 1, 0)
    """
    raw = pd.to_numeric(raw, errors="coerce")
    out = pd.Series([Fraction(0)] * len(raw), index=raw.index, dtype=object)
    pos = raw.notna() & (raw > 0)
    n = int(pos.sum())
    if n:
        twice = raw[pos].rank(method="average", ascending=True) * 2      # 半整数 × 2 = 整数（倍精度で厳密）
        out[pos] = [Fraction(int(round(v)), 2 * n) for v in twice]
    return out


def to_float(exact: pd.Series) -> pd.Series:
    """分数を**最後に 1 度だけ**倍精度の小数に直す。"""
    return pd.Series([float(v) for v in exact], index=exact.index, dtype=float)


def rank_percentile(raw: pd.Series) -> pd.Series:
    """rank_percentile_exact を小数にしたもの（表示・報告用。合成には exact を使う）。"""
    return to_float(rank_percentile_exact(raw))


# ★ 合成（L2 の内部合成・3 層の統合）は**分数のまま足し、最後に 1 度だけ小数に直す**（2026-10-21）。
# 初版は「各層の値を小数 12 桁に丸め、足したあとにもう一度丸める」実装だったが、**2 回の丸めの誤差が
# 繰り上がりの境目をまたぐと、数学的に同じ点が別の値になる**（例：1/3·1 + 1/3·1/3 と 1/3·2/3 + 1/3·2/3 は
# どちらも 4/9 だが、2/3 を先に 0.666666666667 に丸めると後者だけ 0.444444444445 になる。統合スクリプトの
# 合成テストで検出）。分数で計算すれば、同じ点は必ず同じ小数になる。違う点どうしの差は最小でも
# 1/(6·19,299³) ≈ 2.3×10⁻¹⁴ で、倍精度の分解能（1 付近で約 1.1×10⁻¹⁶）より大きいので、小数に直しても
# 区別は失われない。小数は repr（往復で同じ値に戻る最短の表記）で書き出す。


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
        return repr(float(v))          # 往復で同じ倍精度の値に戻る最短の表記（同点を崩さない）
    return str(v)


def write_layer(df: pd.DataFrame, universe: list[str], path: Path | str) -> None:
    """層出力の契約：列 symbol, raw_score（＋任意列）、母集団の全遺伝子を 1 行ずつ、記号順。

    - 母集団に無い記号が混ざっていたら例外（黙って落とさない）
    - 母集団にあって df に無い遺伝子は raw_score = 0（行を落とさない）
    - 改行は LF、小数は repr（往復で同じ値に戻る最短の表記）で固定（同じ入力から同じバイト列が出る）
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
