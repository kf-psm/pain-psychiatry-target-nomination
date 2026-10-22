#!/usr/bin/env python
"""
test_dev_controls.py — 開発期間中の統制 2 つのテスト（作り物の 6 遺伝子だけを使う。gold_set.csv を開かない）

  版ログ（eval/log_ranking_version.py）
    V1 統合スクリプトを走らせるたびに、版ログが自動で 1 行ずつ増え、版番号が連番になる
    V2 記録の SHA-256・行数が現物と一致し、構成の差分（層ファイルの変化）が機械的に記録される
    V3 凍結の対象は「指定時刻以前の最大の版」。現物と一致すれば合格、違えば終了コード 3
    V4 版番号が飛んだ・書き換えられた版ログは読まない
  盲検の表示器（eval/mask_gold_in_dev.py）
    M1 出力に遺伝子名が 1 つも現れない（--top-n を付けても <MASKED> だけ）
    M2 件数・分布・層ごとの非ゼロ数は正しい
    M3 表示器も版ログも gold_set.csv を開かない（開いたファイルを記録して確認）

実行:  python eval/test_dev_controls.py
"""
from __future__ import annotations

import builtins
import contextlib
import io
import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "pipeline"))

import combine_layers as C  # noqa: E402
import log_ranking_version as LV  # noqa: E402
import mask_gold_in_dev as MG  # noqa: E402

PASS, FAIL = "✓ PASS", "✗ FAIL"
results: list[tuple[str, bool, str]] = []


def rec(name, ok, detail=""):
    results.append((name, ok, detail))
    print(f"{PASS if ok else FAIL}  {name}" + (f"  — {detail}" if detail else ""))


UNI = ["SYNXA", "SYNXB", "SYNXC", "SYNXD", "SYNXE", "SYNXF"]
RAW = {"L1": {"SYNXA": 3, "SYNXB": 1, "SYNXC": 1},
       "L2": {"SYNXA": 0.2, "SYNXC": 0.9, "SYNXD": 0.5},
       "L3": {"SYNXB": 2.0, "SYNXD": 1.0, "SYNXE": 0.5}}

opened: list[str] = []
_real_open = builtins.open


def spy_open(file, *a, **k):
    opened.append(str(file))
    return _real_open(file, *a, **k)


def write_layers(d: Path, raw=RAW):
    for l in C.LAYERS:
        rows = ["symbol,raw_score"] + [f"{g},{raw[l].get(g, 0)}" for g in sorted(UNI)]
        (d / C.REGISTERED_PATHS[l]).write_text("\n".join(rows) + "\n", encoding="utf-8")


def main():
    builtins.open = spy_open
    try:
        with tempfile.TemporaryDirectory() as td:
            d = Path(td) / "out"
            d.mkdir()
            (d / "universe.txt").write_text("\n".join(UNI) + "\n", encoding="utf-8")
            write_layers(d)
            paths = {l: d / C.REGISTERED_PATHS[l] for l in C.LAYERS}
            p1 = C.run(d, paths, d / "universe.txt")
            p2 = C.run(d, paths, d / "universe.txt")                     # 同じ入力でもう 1 回
            raw2 = {k: dict(v) for k, v in RAW.items()}
            raw2["L3"]["SYNXF"] = 3.0                                    # L3 だけ変える
            write_layers(d, raw2)
            p3 = C.run(d, paths, d / "universe.txt")
            log = LV.read_log(d / LV.LOG_NAME)
            rec("V1 統合を走らせるたびに版ログが自動で 1 行ずつ増え、版番号が連番",
                [r["version"] for r in log] == [1, 2, 3] and [p1["ranking_version"], p2["ranking_version"], p3["ranking_version"]] == [1, 2, 3],
                f"{len(log)} 版")
            sha_now = LV._sha256(d / "pipeline_ranking.csv")
            rec("V2 SHA-256・行数が現物と一致し、構成の差分が機械的に記録される（同じ入力なら差分なし・L3 を変えたら L3 だけ）",
                log[2]["sha256"] == sha_now and log[2]["n_rows"] == len(UNI) and log[0]["config_diff"] == {}
                and log[1]["config_diff"] == {} and list(log[2]["config_diff"]) == ["L3_sha256"]
                and log[0]["layers_enabled"] == ["L1", "L2", "L3"],
                f"v3 の差分 {list(log[2]['config_diff'])}")

            # V3：時刻をずらした版ログで確かめる（実際の 3 版は同じ 1 秒の中で作られるため）
            fl = d / "timed.jsonl"
            recs = []
            for i, (r, t) in enumerate(zip(log, ["2026-11-13T10:00:00+00:00", "2026-11-14T10:00:00+00:00",
                                                  "2026-11-15T10:00:00+00:00"]), 1):
                recs.append(json.dumps({**r, "created_at": t}, ensure_ascii=False))
            fl.write_text("\n".join(recs) + "\n", encoding="utf-8")
            until = "2026-11-14T23:59:59+09:00"                       # 凍結日（日本時間）の終わり＝ 14:59:59Z
            tgt = LV.freeze_target(fl, until)
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
                rc_ng = LV.main(["freeze-target", "--log", str(fl), "--until", until,
                                 "--ranking", str(d / "pipeline_ranking.csv")])     # 現物は v3 の中身
            with contextlib.redirect_stdout(io.StringIO()):
                rc_ok = LV.main(["freeze-target", "--log", str(d / LV.LOG_NAME),
                                 "--until", "2099-01-01T00:00:00+00:00", "--ranking", str(d / "pipeline_ranking.csv")])
            rec("V3 凍結の対象は指定時刻以前の最大の版（凍結日の後に作った v3 は選ばない）。現物と一致すれば 0、違えば 3",
                tgt["version"] == 2 and rc_ng == 3 and rc_ok == 0,
                f"区切り {until} → v{tgt['version']}／現物（v3）との照合 {rc_ng}／最新版との照合 {rc_ok}")

            # V4：版番号の飛び
            bad = d / "broken.jsonl"
            lines = (d / LV.LOG_NAME).read_text(encoding="utf-8").splitlines()
            bad.write_text(lines[0] + "\n" + lines[2] + "\n", encoding="utf-8")
            try:
                LV.read_log(bad); ok4 = False
            except SystemExit:
                ok4 = True
            rec("V4 版番号が飛んだ版ログは読まない（書き換え・削除の検出）", ok4)

            # M1・M2
            s = MG.summarize(d / "pipeline_ranking.csv", top_n=6)
            text = json.dumps(s, ensure_ascii=False)
            rec("M1 出力に遺伝子名が 1 つも現れない（--top-n でも <MASKED> だけ）",
                not any(g in text for g in UNI) and all(r["symbol"] == "<MASKED>" for r in s["top_masked"]),
                f"上位 {len(s['top_masked'])} 件はすべて <MASKED>")
            import pandas as pd
            rk = pd.read_csv(d / "pipeline_ranking.csv")
            rec("M2 件数・分布・層ごとの非ゼロ数が正しい",
                s["n_rows"] == 6 and s["n_nonzero"] == int((rk["score"] > 0).sum())
                and s["score_max"] == float(rk["score"].max())
                and s["n_nonzero_by_layer"] == {c: int((rk[c] > 0).sum()) for c in MG.LAYER_COLS},
                f"非ゼロ {s['n_nonzero']}・層ごと {s['n_nonzero_by_layer']}")
    finally:
        builtins.open = _real_open

    gold_reads = [f for f in opened if f.replace("\\", "/").endswith("gold_set.csv")]
    rec("M3 表示器・版ログ・統合のどれも gold_set.csv を開かない", not gold_reads,
        f"開いたファイル {len(opened)} 件中 gold_set.csv は {len(gold_reads)} 件")

    n_fail = sum(1 for _, ok, _ in results if not ok)
    print("\n" + "=" * 66)
    print(f"結果: {len(results) - n_fail}/{len(results)} PASS")
    print("=== DONE ===")
    sys.exit(1 if n_fail else 0)


if __name__ == "__main__":
    main()
