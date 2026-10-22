#!/usr/bin/env python
"""
combine_layers.py — 3 層を合わせて主解析ランキングを作る（事前登録 OSF §6-3-1(2)・§7-7）

    score(g) = 1/3 · s_L1(g) + 1/3 · s_L2(g) + 1/3 · s_L3(g)

  s_l(g) は層 l の raw スコアを §6-3-1(2) の順位パーセンタイルにしたもの
  （raw > 0 の遺伝子だけに昇順の順位を付けて n_l で割る。同点は平均順位。0 は 0 のまま）。
  正規化は `layer_common.rank_percentile_exact` を使う（L2 の内部合成と同じ実装。複製しない）。
  合成は**分数のまま**行い、最後に 1 度だけ小数に直す（数学的に同じ点が誤差で別の値にならないように。
  丸めを 2 回すると崩れることを本スクリプトの合成テストで検出した〔2026-10-21〕）。

層クローズ規則（§7-7。判定に裁量を残さない）:
  §6-3-1 (1)(e) に逐語登録した出力ファイルが**存在しなければ**、その層は全遺伝子 0 とする。
  ファイルが**存在するのに壊れている**（列が無い・母集団と遺伝子が一致しない・数値でない）場合は
  0 にせず**止める**（壊れたファイルを「無い」と扱うと、層を黙って無効化できてしまうため）。

出力:
  out/pipeline_ranking.csv          主解析（この名前以外で書かない。事前登録 §6-3）
      列：symbol, score, rank, s_L1, s_L2, s_L3, evidence_layers
      rank は事前登録の全順序（score の降順 → 同点は固定 salt の SHA-256 の昇順）。
      recall_at_k.py は同じ規則で順位を付け直すので、この列は確認用。
  out/sensitivity/pipeline_ranking_<variant>.csv   weight 感度分析 6 通り（判定に用いない）
      drop_L1 / drop_L2 / drop_L3   1 層を落とし残り 2 層を 1/2 ずつ
      heavy_L1 / heavy_L2 / heavy_L3 1 層を 0.5・残り 2 層を 0.25 ずつ
  out/pipeline_ranking_provenance.json  入力の SHA-256・層ごとの状態（存在／欠如→0）・非ゼロ件数
  out/ranking_versions.jsonl     版ログ（主解析ランキングを書くたびに**自動で** 1 行追記する。
                                 eval/log_ranking_version.py。凍結日以前の最大の版を凍結する〔§7-7〕）

開発期間中にランキングの中身を見るときは、遺伝子名を出さない eval/mask_gold_in_dev.py を通す。

使い方（WS 上・登録後）:
  python pipeline/combine_layers.py --out-root out
  （層ファイルは --out-root の下の登録したパス。別の場所を使うときは --l1/--l2/--l3 で指定）

⚠️ このスクリプトは gold_set.csv を開かない（評価は recall_at_k.py の仕事）。
"""
from __future__ import annotations

import argparse
import hashlib
import sys
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "eval"))
from log_ranking_version import LOG_NAME, log_version  # noqa: E402
from layer_common import (UNIVERSE_DEFAULT, load_universe, rank_percentile_exact,  # noqa: E402
                          sha256, to_float, write_json)

SCRIPT_VERSION = "combine_layers/1.0"
LAYERS = ("L1", "L2", "L3")
# §6-3-1 (1)(e) の逐語の出力パス（--out-root からの相対）
REGISTERED_PATHS = {
    "L1": "layer_L1_literature.csv",
    "L2": "layer_L2_pathway.csv",
    "L3": "layer_L3_expression.csv",
}
MAIN_WEIGHTS = {"L1": Fraction(1, 3), "L2": Fraction(1, 3), "L3": Fraction(1, 3)}
# 同点の並べ方（§7-2。recall_at_k.py の TIEBREAK_SALT と同じ値。テストで一致を確かめる）
TIEBREAK_SALT = "claude-science-directionB-tiebreak-20260901"


def sensitivity_weights() -> dict[str, dict[str, Fraction]]:
    """§6-3-1(2) の weight 感度分析 6 通り（分数）。"""
    v: dict[str, dict[str, Fraction]] = {}
    for l in LAYERS:
        others = [x for x in LAYERS if x != l]
        v[f"drop_{l}"] = {l: Fraction(0), others[0]: Fraction(1, 2), others[1]: Fraction(1, 2)}
        v[f"heavy_{l}"] = {l: Fraction(1, 2), others[0]: Fraction(1, 4), others[1]: Fraction(1, 4)}
    return v


def _w_json(w: dict[str, Fraction]) -> dict[str, str]:
    return {k: str(v) for k, v in w.items()}


class CombineError(RuntimeError):
    pass


def tiebreak_key(symbol: str) -> str:
    return hashlib.sha256(f"{TIEBREAK_SALT}|{symbol}".encode()).hexdigest()


def load_layer(path: Path, universe: list[str]) -> tuple[pd.Series | None, dict]:
    """層ファイルを読む。無ければ (None, 状態)。壊れていれば止める。"""
    if not path.exists():
        return None, {"status": "missing -> all zero (layer closure rule, §7-7)", "path": str(path)}
    df = pd.read_csv(path, dtype={"symbol": str})
    if "symbol" not in df or "raw_score" not in df:
        raise CombineError(f"{path}: symbol と raw_score の列が必要です（層出力の契約）")
    if df["symbol"].duplicated().any():
        raise CombineError(f"{path}: 遺伝子記号に重複があります")
    got, want = set(df["symbol"]), set(universe)
    if got != want:
        raise CombineError(f"{path}: 遺伝子が母集団と一致しません（母集団外 {len(got - want)} 件・"
                           f"欠落 {len(want - got)} 件）。層出力は母集団の全遺伝子を 1 行ずつ持つ契約です")
    raw = pd.to_numeric(df["raw_score"], errors="coerce")
    if raw.isna().any():
        raise CombineError(f"{path}: 数値でない raw_score が {int(raw.isna().sum())} 行あります")
    if (raw < 0).any():
        raise CombineError(f"{path}: 負の raw_score が {int((raw < 0).sum())} 行あります（3 層とも 0 以上の定義）")
    s = pd.Series(raw.to_numpy(), index=df["symbol"]).reindex(universe)
    return s, {"status": "present", "path": str(path), "sha256": sha256(path),
               "n_nonzero_raw": int((s > 0).sum())}


def combine(norm: dict[str, pd.Series], weights: dict[str, Fraction], universe: list[str]) -> pd.DataFrame:
    """norm は分数（Fraction）の Series。分数のまま重み付きで足し、最後に 1 度だけ小数に直す。"""
    total = [sum((weights[l] * norm[l].iat[i] for l in LAYERS), Fraction(0)) for i in range(len(universe))]
    df = pd.DataFrame({"symbol": universe,
                       "score": to_float(pd.Series(total, dtype=object)).to_numpy()})
    for l in LAYERS:
        df[f"s_{l}"] = to_float(norm[l]).to_numpy()
    df["evidence_layers"] = [";".join(l for l in LAYERS if df.at[i, f"s_{l}"] > 0)
                             for i in df.index]
    df["_tb"] = [tiebreak_key(s) for s in df["symbol"]]
    df = df.sort_values(["score", "_tb"], ascending=[False, True]).reset_index(drop=True)
    df.insert(2, "rank", range(1, len(df) + 1))
    return df.drop(columns="_tb")


def write_ranking(df: pd.DataFrame, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [",".join(df.columns)]
    for row in df.itertuples(index=False):
        vals = []
        for v in row:
            vals.append(repr(float(v)) if isinstance(v, float) else str(v))   # 往復で同じ値に戻る表記
        lines.append(",".join(vals))
    path.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))


def run(out_root: Path, layer_paths: dict[str, Path], universe_path: Path) -> dict:
    universe = load_universe(universe_path)
    raw, status = {}, {}
    for l in LAYERS:
        raw[l], status[l] = load_layer(layer_paths[l], universe)
    zero = pd.Series([Fraction(0)] * len(universe), index=universe, dtype=object)
    norm = {l: (rank_percentile_exact(raw[l]) if raw[l] is not None else zero) for l in LAYERS}
    if all(raw[l] is None for l in LAYERS):
        raise CombineError("3 層ともファイルがありません。パスの指定を確認してください（全遺伝子 0 のランキングは作らない）")

    main = combine(norm, MAIN_WEIGHTS, universe)
    main_path = out_root / "pipeline_ranking.csv"
    write_ranking(main, main_path)

    sens = {}
    for name, w in sensitivity_weights().items():
        p = out_root / "sensitivity" / f"pipeline_ranking_{name}.csv"
        d = combine(norm, w, universe)
        write_ranking(d, p)
        sens[name] = {"weights": _w_json(w), "path": str(p), "sha256": sha256(p),
                      "n_nonzero": int((d["score"] > 0).sum())}

    prov = {
        "script": SCRIPT_VERSION, "script_sha256": sha256(Path(__file__)),
        "layer_common_sha256": sha256(HERE / "layer_common.py"),
        "run_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "universe": str(universe_path), "universe_sha256": sha256(universe_path), "n_universe": len(universe),
        "weights_main": _w_json(MAIN_WEIGHTS), "arithmetic": "exact fractions, converted to float once",
        "tiebreak_salt": TIEBREAK_SALT,
        "layers": status,
        "n_nonzero_normalized": {l: int(sum(1 for v in norm[l] if v > 0)) for l in LAYERS},
        "main": {"path": str(main_path), "sha256": sha256(main_path),
                 "n_nonzero": int((main["score"] > 0).sum())},
        "sensitivity": sens,
    }
    write_json(prov, out_root / "pipeline_ranking_provenance.json")

    # 版ログ（例外なく 1 版 1 行。記録するかどうかを結果を見て決めない）
    rec = log_version(
        main_path, out_root / LOG_NAME,
        layers_enabled=[l for l in LAYERS if raw[l] is not None],
        layer_weights=_w_json(MAIN_WEIGHTS),
        config={
            "combine_script_sha256": prov["script_sha256"],
            "layer_common_sha256": prov["layer_common_sha256"],
            "universe_sha256": prov["universe_sha256"],
            **{f"{l}_sha256": status[l].get("sha256", "missing") for l in LAYERS},
        })
    prov["ranking_version"] = rec["version"]
    return prov


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out-root", default="out", help="出力先（登録したパスの out/）")
    for l in LAYERS:
        ap.add_argument(f"--{l.lower()}", default=None, help=f"{l} の層ファイル（既定は --out-root/{REGISTERED_PATHS[l]}）")
    ap.add_argument("--universe", default=str(UNIVERSE_DEFAULT))
    a = ap.parse_args()
    root = Path(a.out_root)
    paths = {l: Path(getattr(a, l.lower()) or root / REGISTERED_PATHS[l]) for l in LAYERS}
    try:
        prov = run(root, paths, Path(a.universe))
    except CombineError as e:
        print(f"✗ 中止：{e}", file=sys.stderr)
        print("=== ABORTED ===")
        return 2
    for l in LAYERS:
        print(f"{l}: {prov['layers'][l]['status']}  非ゼロ {prov['n_nonzero_normalized'][l]}")
    print(f"主解析: {prov['main']['path']}  非ゼロ {prov['main']['n_nonzero']}")
    print("=== DONE ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
