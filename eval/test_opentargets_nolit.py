#!/usr/bin/env python
"""
test_opentargets_nolit.py — 文献由来の証拠を除いた Open Targets baseline のスクリプトを、偽の API で検証する
（ネットワークに出ない・凍結 CSV は作り物に差し替える・本物の凍結 baseline は開かない）

  N1 API の版が 26.06／26.6.3 でなければ止まる
  N2 OSF の登録 ID が無ければ、本研究の疾患には問い合わせずに止まる
  N3 照合の関門：作り直した表が凍結 CSV と一致すれば通り、文献を除いた表を作る
  N4 送る datasources は既定の 7 件そのもので、europepmc の重みだけが 0（ほかの重み・propagate は既定のまま）
  N5 文献の証拠しか無い遺伝子は 0 点のまま残り、行は消えない
  N6 凍結 CSV が 1 遺伝子でも 1e-9 を超えてずれていたら関門で止まり、文献を除いた表を作らない
  N7 --smoke は本研究の疾患 ID を受け付けず、無関係の疾患では「既定の一覧を明示 = 何も渡さない」を確かめる
  N8 画面に遺伝子の名前を出さない（件数だけ）

実行：python eval/test_opentargets_nolit.py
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
import opentargets_baseline as OB  # noqa: E402
import opentargets_nolit_baseline as NL  # noqa: E402

results = []


def rec(name, ok, detail=""):
    results.append((name, bool(ok)))
    print(f"{'✓ PASS' if ok else '✗ FAIL'}  {name}" + (f"  — {detail}" if detail else ""))


# ---- 偽の世界：疾患ごとに、遺伝子の「文献の点」と「それ以外の点」を持つ
MDD, PAIN = "MONDO_0002009", ["HP_0012532", "EFO_0010099"]
WORLD = {
    MDD: {"GENEA": (0.5, 0.4), "GENEB": (0.3, 0.0), "GENEC": (0.0, 0.6), "LITONLY": (0.7, 0.0)},
    "HP_0012532": {"GENEA": (0.2, 0.5), "GENEC": (0.0, 0.3), "LITONLY": (0.4, 0.0)},
    "EFO_0010099": {"GENEB": (0.1, 0.2), "GENEA": (0.6, 0.1)},
    "MONDO_0004979": {"GENEA": (0.3, 0.3), "GENED": (0.5, 0.0), "GENEE": (0.0, 0.2)},   # 無関係の疾患（喘息に見立てる）
}
SENT = []
META = {"version": ("26", "6", "3"), "data": ("26", "06")}


def score(lit, other, ds):
    w = 0.2
    if ds is not None:
        w = next(d["weight"] for d in ds if d["id"] == "europepmc")
    return round(w * lit + other, 12)          # 仕組みの検査なので計算は単純でよい


def fake_gql(query, variables=None, timeout=180):
    variables = variables or {}
    if "meta" in query:
        x, y, z = META["version"]; yy, mm = META["data"]
        return {"meta": {"name": "fake", "apiVersion": {"x": x, "y": y, "z": z},
                         "dataVersion": {"year": yy, "month": mm, "iteration": None}}}
    efo = variables["efoId"]
    ds = variables.get("ds")
    SENT.append((efo, ds))
    rows = [{"target": {"id": f"ENSG_{g}", "approvedSymbol": g}, "score": score(l, o, ds)}
            for g, (l, o) in WORLD[efo].items()]
    if ds is not None:            # 本物の API と同じく、重みを替えると 0 点の遺伝子を返さないことがある
        rows = [r for r in rows if r["score"] > 0]
    return {"disease": {"id": efo, "name": efo, "associatedTargets": {"count": len(rows), "rows": rows}}}


OB.gql = fake_gql
NL.time.sleep = lambda s: None
OB.time.sleep = lambda s: None


def run(argv):
    buf = io.StringIO()
    code, err = None, None
    with contextlib.redirect_stdout(buf):
        try:
            code = NL.main(argv)
        except SystemExit as e:
            err = str(e)
    return code, err, buf.getvalue()


def main():
    with tempfile.TemporaryDirectory() as tds:
        td = Path(tds)
        # 作り物の「凍結 baseline」を、凍結時と同じ関数（既定の重み）で作る
        df, stats = OB.build_baseline(PAIN)
        fz_csv, fz_meta = td / "frozen.csv", td / "frozen_meta.json"
        df.to_csv(fz_csv, index=False)
        fz_meta.write_text(json.dumps({"mdd_id": MDD, "pain_ids_adopted": PAIN, "stats": stats}), encoding="utf-8")
        NL.FROZEN_CSV, NL.FROZEN_META = fz_csv, fz_meta

        META["version"] = ("26", "9", "0")
        code, err, _ = run(["--osf-registration", "https://osf.io/abcde", "--out-dir", str(td / "o0")])
        rec("N1 API の版が 26.06／26.6.3 でなければ止まる", err and "版が違う" in err, err)
        META["version"] = ("26", "6", "3")

        SENT.clear()
        code, err, _ = run(["--out-dir", str(td / "o1")])
        rec("N2 OSF の登録 ID が無ければ止まり、疾患には 1 回も問い合わせない",
            err and "登録後" in err and not SENT, err)

        SENT.clear()
        code, err, out = run(["--osf-registration", "https://osf.io/abcde", "--out-dir", str(td / "o2")])
        meta = json.loads((td / "o2" / "opentargets_nolit_baseline_26.06_meta.json").read_text(encoding="utf-8"))
        rec("N3 照合の関門が通り、文献を除いた表を作る", code == 0 and meta["gate"]["passed"]
            and (td / "o2" / "opentargets_nolit_baseline_26.06.csv").exists(), json.dumps(meta["gate"]))
        sent_ds = [ds for _, ds in SENT if ds is not None]
        ok4 = bool(sent_ds) and all(
            [d["id"] for d in ds] == [d["id"] for d in NL.DEFAULT_DATASOURCES]
            and all((d["weight"] == 0.0) if d["id"] == "europepmc" else (d == o)
                    for d, o in zip(ds, NL.DEFAULT_DATASOURCES))
            for ds in sent_ds)
        rec("N4 送った datasources は既定の 7 件で、europepmc の重みだけが 0", ok4,
            f"文献を除いた問い合わせ {len(sent_ds)} 回")
        nl = __import__("pandas").read_csv(td / "o2" / "opentargets_nolit_baseline_26.06.csv").set_index("symbol")
        rec("N5 文献の証拠しか無い遺伝子は、API が返さなくても 0 点の行として戻る（行は消えない）",
            "LITONLY" in nl.index and nl.loc["LITONLY", "score"] == 0 and len(nl) == len(df)
            and meta["stats"]["n_restored_as_zero"] >= 1,
            f"{len(nl)} 行（凍結と同じ {len(df)} 行）・戻した行 {meta['stats']['n_restored_as_zero']}")
        rec("N8 画面に遺伝子の名前を出さない", not any(g in out for g in ("GENEA", "GENEB", "GENEC", "LITONLY")))

        bad = df.copy()
        bad.loc[bad.index[0], "score_mdd"] = bad.loc[bad.index[0], "score_mdd"] * (1 + 1e-6)
        bad.to_csv(fz_csv, index=False)
        code, err, out = run(["--osf-registration", "https://osf.io/abcde", "--out-dir", str(td / "o3")])
        rec("N6 凍結 CSV が 1 遺伝子でもずれていたら関門で止まり、文献を除いた表を作らない",
            code == 2 and not (td / "o3" / "opentargets_nolit_baseline_26.06.csv").exists()
            and "通らなかった" in out)
        df.to_csv(fz_csv, index=False)

        code, err, _ = run(["--smoke", MDD])
        ok7a = err and "本研究の疾患" in err
        code, err, out = run(["--smoke", "MONDO_0004979"])
        j = json.loads(out[out.index("{"):out.rindex("}") + 1])
        rec("N7 --smoke：本研究の疾患 ID は拒む／無関係の疾患で「既定の一覧を明示 = 何も渡さない」と、文献を除くと点が変わることを確かめる",
            ok7a and code == 0 and j["explicit_default_list_equals_none"] and j["n_scores_changed_by_nolit"] == 2,
            f"変わった {j['n_scores_changed_by_nolit']}・0 になった {j['n_became_zero']}")

    n_fail = sum(1 for _, ok in results if not ok)
    print("\n" + "=" * 66)
    print(f"結果: {len(results) - n_fail}/{len(results)} PASS")
    print("=== DONE ===")
    sys.exit(1 if n_fail else 0)


if __name__ == "__main__":
    main()
