#!/usr/bin/env python
"""
mask_gold_in_dev.py — 開発期間中にランキング・層の出力を見るための「盲検の表示器」
（内部ドラフト §10-1-2・OSF 下書き §4-2-1 選択 A。2026-10-22 に仕様を見直した）

┌─ なぜ「正解だけを伏せる」のではなく「遺伝子名を一切出さない」のか ─────────┐
│ 当初の仕様は「gold 20 標的の行だけを <MASKED> に置き換えて表示する」だった。   │
│ しかしそれでは、**伏せた行の位置そのものが正解の順位を教えてしまう**          │
│ （3 位と 17 位が伏せてあれば、そこに正解がいる）。正解の行を消す方式でも、     │
│ 順位の番号が飛ぶ・件数が減ることで同じことが起きる。加えて、どの行を伏せるか  │
│ を決めるには gold_set.csv を読む必要があり、開発期間中の読み込みを 0 回とする  │
│ 停止規則とぶつかる。                                                            │
│ そこで**遺伝子名を 1 つも出さず、件数と点の分布だけを表示する**。正解を知らずに │
│ 作れ、正解の順位について何も漏らさない（仕様より厳しい側への変更）。             │
└──────────────────────────────────────────────────────────┘

表示するもの:
  行数・点が 0 より大きい遺伝子の数・点の分布（最大・上位 1%・10%・中央値・最小の非ゼロ）・
  同点の数・層ごとの非ゼロ数（s_L1〜s_L3 列があれば）・証拠のある層の組み合わせごとの件数・
  上位 100 位の境目での同点の有無
表示しないもの:
  **遺伝子名・遺伝子ごとの点・順位**（--top-n を付けた場合も、遺伝子名は <MASKED> に置き換え、
  並び順は点の高い順のまま番号を付けない）

技術的な限界（Methods にそのまま書く）：この表示器は、PI がファイルを直接開くことを物理的には防げない
（単独 PI・自身の作業環境）。本統制は「規則の明文化 ＋ 既定の閲覧経路の変更 ＋ 記憶による目視が可能で
あることの開示」であり、強制力のある盲検化ではない。

使い方（開発期間中、ランキングや層の出力を見たいときは必ずこれを通す）:
  python eval/mask_gold_in_dev.py out/pipeline_ranking.csv
  python eval/mask_gold_in_dev.py out/layer_L2_pathway.csv --score-col raw_score
gold_set.csv は開かない（標準ライブラリだけで動く）。
"""
from __future__ import annotations

import argparse
import csv
import json
import statistics
import sys
from collections import Counter
from pathlib import Path

LAYER_COLS = ("s_L1", "s_L2", "s_L3")


def _quantile(sorted_desc: list[float], q: float) -> float:
    """上位 q（0〜1）の位置の値（降順の並びで）。"""
    if not sorted_desc:
        return 0.0
    i = min(len(sorted_desc) - 1, max(0, int(round(q * len(sorted_desc))) - 1))
    return sorted_desc[i]


def summarize(path: Path, score_col: str = "score", top_n: int = 0) -> dict:
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows or score_col not in rows[0]:
        raise SystemExit(f"{path}: 列 {score_col} がありません")
    scores = []
    for r in rows:
        try:
            scores.append(float(r[score_col]))
        except ValueError:
            raise SystemExit(f"{path}: 数値でない {score_col} があります") from None
    nz = sorted((s for s in scores if s > 0), reverse=True)
    out: dict = {
        "file": str(path),
        "n_rows": len(rows),
        "n_nonzero": len(nz),
        "score_max": nz[0] if nz else 0.0,
        "score_top1pct_of_nonzero": _quantile(nz, 0.01),
        "score_top10pct_of_nonzero": _quantile(nz, 0.10),
        "score_median_of_nonzero": statistics.median(nz) if nz else 0.0,
        "score_min_nonzero": nz[-1] if nz else 0.0,
        "n_tied_values_among_nonzero": sum(c - 1 for c in Counter(nz).values() if c > 1),
    }
    desc = sorted(scores, reverse=True)
    if len(desc) > 100:
        out["tie_across_rank_100_boundary"] = desc[99] == desc[100]
    if all(c in rows[0] for c in LAYER_COLS):
        out["n_nonzero_by_layer"] = {c: sum(1 for r in rows if float(r[c]) > 0) for c in LAYER_COLS}
    if "evidence_layers" in rows[0]:
        out["n_by_evidence_layers"] = dict(sorted(Counter(r["evidence_layers"] or "(none)" for r in rows).items()))
    if top_n:
        order = sorted(range(len(rows)), key=lambda i: -scores[i])[:top_n]
        out["top_masked"] = [{"symbol": "<MASKED>", score_col: scores[i],
                              **({c: float(rows[i][c]) for c in LAYER_COLS} if all(c in rows[0] for c in LAYER_COLS) else {})}
                             for i in order]
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", type=Path, help="ランキング CSV または層の出力 CSV")
    ap.add_argument("--score-col", default="score", help="点の列（層の出力なら raw_score）")
    ap.add_argument("--top-n", type=int, default=0, help="上位 n 件を、遺伝子名を <MASKED> にして点の分布だけ表示")
    a = ap.parse_args(argv)
    print(json.dumps(summarize(a.file, a.score_col, a.top_n), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
