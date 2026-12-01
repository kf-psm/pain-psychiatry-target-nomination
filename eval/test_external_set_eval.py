#!/usr/bin/env python
"""
test_external_set_eval.py — external_set_eval.py のテスト（作り物の順位・セットだけ。本物の正解リストは開かない）

  V1 セット×k×方法ごとの当たりの数が手計算と一致する（全順序・上位 k）
  V2 本研究との McNemar（本研究だけ・相手だけの数）が手計算と一致する
  V3 外部セットの「正解 20 と重なる遺伝子を除いた」場合の数と、セットどうしの重なりの数
  V4 知名度の分け方：セットの中の中央値より上＝有名な側、中央値以下＝有名でない側。共起頻度に無い遺伝子は 0
  V5 出力：結果の JSON に遺伝子名を含まない・画面に遺伝子名を出さない・既にある結果を上書きしない

実行:  python eval/test_external_set_eval.py
"""
from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import external_set_eval as ev  # noqa: E402

PASS, FAIL = "✓ PASS", "✗ FAIL"
UNI = [f"Q{i:03d}" for i in range(300)]
# 本研究の順位：Q000 が 1 位 … Q299 が 300 位。相手：逆順（Q299 が 1 位）
OURS = {g: 300 - i for i, g in enumerate(UNI)}
BASE = {g: i + 1 for i, g in enumerate(UNI)}
GOLD = ["Q000", "Q010", "Q120", "Q290"]          # k=50：本研究 Q000・Q010（2）／相手 Q290（1）
SETA = ["Q005", "Q010", "Q060", "Q260", "Q295", "Q150"]   # k=50：本研究 Q005・Q010（2）／相手 Q260・Q295（2）。Q010 は正解と重なる
FAME = {"Q005": 10, "Q010": 50, "Q060": 1, "Q260": 30, "Q295": 0, "Q000": 100, "Q120": 5, "Q290": 20}   # Q150 は表に無い＝0


def write(td: Path):
    (td / "uni.txt").write_text("\n".join(UNI) + "\n", encoding="utf-8")
    for name, sc in (("ours", OURS), ("base", BASE)):
        (td / f"{name}.csv").write_text("symbol,score\n" + "".join(f"{g},{s}\n" for g, s in sc.items()), encoding="utf-8")
    (td / "gold.csv").write_text("symbol,cluster,source_id\n" + "".join(f"{g},c,s\n" for g in GOLD), encoding="utf-8")
    (td / "seta.csv").write_text("symbol\n" + "".join(f"{g}\n" for g in SETA), encoding="utf-8")
    (td / "fame.csv").write_text("symbol,score,n_pmids\n" + "".join(f"{g},{v},{v}\n" for g, v in FAME.items()), encoding="utf-8")


def main() -> None:
    res = []

    def rec(name, ok, detail=""):
        res.append(ok)
        print(f"{PASS if ok else FAIL}  {name}" + (f"  — {detail}" if detail else ""))

    with tempfile.TemporaryDirectory() as t:
        td = Path(t); write(td)
        out = td / "out"
        args = ["--ranking", str(td / "ours.csv"), "--baseline", f"base={td / 'base.csv'}", "--gold", str(td / "gold.csv"),
                "--set", f"A={td / 'seta.csv'}", "--fame", str(td / "fame.csv"), "--universe", str(td / "uni.txt"), "--k", "50", "--out-dir", str(out)]
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc1 = ev.main(args)
            rc2 = ev.main(args)
        rep = json.loads((out / "external_set_report.json").read_text(encoding="utf-8"))
        g = rep["sets"]["gold20"]["by_k"][0]["variants"]["all"]["methods"]
        A = rep["sets"]["A"]["by_k"][0]["variants"]
        rec("V1 当たりの数", g["ours"]["n_hit"] == 2 and g["base"]["n_hit"] == 1 and A["all"]["methods"]["ours"]["n_hit"] == 2
            and A["all"]["methods"]["base"]["n_hit"] == 2, f"gold {g['ours']['n_hit']}/{g['base']['n_hit']} A {A['all']['methods']['ours']['n_hit']}/{A['all']['methods']['base']['n_hit']}")
        mc = A["all"]["methods"]["base"]["mcnemar_vs_ours"]
        rec("V2 McNemar の数", mc["only_ours"] == 2 and mc["only_baseline"] == 2, str(mc))
        ex = A["excluding_gold20"]
        rec("V3 正解と重なる遺伝子を除く・重なりの数", ex["n"] == 5 and ex["methods"]["ours"]["n_hit"] == 1 and rep["overlap"] == {"gold20&A": 1}, f"{ex['n']} {rep['overlap']}")
        fa = rep["sets"]["A"]["by_k"][0]["fame"]
        # A の知名度：Q005 10, Q010 50, Q060 1, Q260 30, Q295 0, Q150 0 → 中央値 5.5。有名＝Q005・Q010・Q260（本研究 2・相手 1）／有名でない＝Q060・Q295・Q150（本研究 0・相手 1）
        rec("V4 知名度の分け方", rep["sets"]["A"]["fame_median"] == 5.5 and fa["high"]["n"] == 3 and fa["high"]["n_hit"] == {"ours": 2, "base": 1}
            and fa["low"]["n"] == 3 and fa["low"]["n_hit"] == {"ours": 0, "base": 1}, json.dumps(fa))
        txt = (out / "external_set_report.json").read_text(encoding="utf-8") + buf.getvalue()
        rec("V5 名前を出さない・上書きしない", rc1 == 0 and rc2 == 2 and not any(x in txt for x in GOLD + SETA))
    print(f"\n{sum(res)}/{len(res)} PASS")
    sys.exit(0 if all(res) else 1)


if __name__ == "__main__":
    main()
