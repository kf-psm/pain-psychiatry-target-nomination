#!/usr/bin/env python
"""
opentargets_nolit_baseline.py — 文献由来の証拠を除いた Open Targets baseline（事前登録 §7-5 ⑩。判定には用いない）

直観：Open Targets の点数には、論文を機械で読んで拾った証拠（Europe PMC のテキストマイニング）が入っている。
本研究が遮断した根拠論文もそこに含まれうるので、その証拠だけを除いた Open Targets でも比べる。

作り方（§7-5 ⑩）：
  0. 26.06 を手元で動かした API（platform-api 26.6.3。--api）に問い合わせる。meta が dataVersion 26.06・
     apiVersion 26.6.3 でなければ止める。
  1. 照合の関門（gate）：凍結 baseline を作ったスクリプト（eval/opentargets_baseline.py）の関数をそのまま使い、
     既定の重み（datasources を渡さない）で表を作り直す。凍結 CSV と、全遺伝子の 3 列（score_mdd・score_pain・
     score）と疾患 ID ごとの標的数が一致する（相対差 1e-9 以下）ことを確かめる。一致しなければ止める（⑩ は行わない）。
  2. 既定の重みの一覧（v26.6.3 の conf/application.conf の harmonic.datasources 7 件。下の DEFAULT_DATASOURCES）を
     すべて渡し、europepmc の重みだけを 0 にして同じ表を作る（一覧は既定を「置き換える」ので、europepmc だけを
     渡すと、ほかのデータ源の重みと propagate が既定から外れる）。表の作り方（疼痛側は max・幾何平均・並べ方）は
     凍結 baseline のスクリプトの build_baseline をそのまま使い、問い合わせの文だけを替える。
     文献の証拠しか無かった遺伝子は 0 点のまま残す（API は 0 点の遺伝子を返さないことがあるので、凍結 baseline の
     表にあって文献を除いた表に無い遺伝子は、3 列とも 0 の行として戻す）。
  疾患 ID：凍結 baseline の meta の MDD と疼痛側 ID をそのまま使う（解決し直さない）。

本研究の疾患への問い合わせは登録後：--osf-registration（OSF の登録 ID）が無ければ止まる。
動作確認（--smoke <疾患 ID>）：本研究と無関係の疾患 1 つで、(a) 既定の一覧を明示して渡した結果が、何も渡さない
  結果と一致すること、(b) europepmc を 0 にすると点数が変わる遺伝子の数、を件数だけ表示する（凍結 CSV は開かない）。

⚠️ このスクリプトは表の行（遺伝子の名前と点数）を画面に出さない。件数と最大の差だけを表示する。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import opentargets_baseline as OB  # noqa: E402  凍結 baseline と同じ関数を使う

SCRIPT_VERSION = "opentargets_nolit_baseline/1.0"
DEFAULT_API = "http://127.0.0.1:8081/api/v4/graphql"
EXPECT_DATA_VERSION = "26.06"
EXPECT_API_VERSION = "26.6.3"
FROZEN_CSV = HERE / "frozen" / "opentargets_baseline_26.06.csv"
FROZEN_META = HERE / "frozen" / "opentargets_baseline_26.06_meta.json"
REL_TOL = 1e-9
OSF_RE = re.compile(r"(osf\.io/[a-z0-9]{5,}|10\.17605/osf\.io/[a-z0-9]{5,})", re.I)

# platform-api v26.6.3 の conf/application.conf の harmonic.datasources（逐語。2026-10-26 に GitHub のタグから取得）
DEFAULT_DATASOURCES = [
    {"id": "europepmc", "weight": 0.2, "propagate": True, "required": False},
    {"id": "expression_atlas", "weight": 0.2, "propagate": False, "required": False},
    {"id": "impc", "weight": 0.2, "propagate": True, "required": False},
    {"id": "cancer_biomarkers", "weight": 0.5, "propagate": True, "required": False},
    {"id": "ot_crispr_validation", "weight": 0.5, "propagate": True, "required": False},
    {"id": "ot_crispr", "weight": 0.5, "propagate": True, "required": False},
    {"id": "encore", "weight": 0.5, "propagate": True, "required": False},
]
LITERATURE_IDS = {"europepmc"}       # Open Targets の datatype "literature"（26.06 では europepmc だけ）

Q_ASSOC_DS = """
query AssocTargets($efoId: String!, $index: Int!, $size: Int!, $ds: [DatasourceSettingsInput!]) {
  disease(efoId: $efoId) {
    id
    name
    associatedTargets(page: {index: $index, size: $size}, datasources: $ds) {
      count
      rows { target { id approvedSymbol } score }
    }
  }
}
"""


def nolit_datasources() -> list[dict]:
    return [{**d, "weight": 0.0} if d["id"] in LITERATURE_IDS else dict(d) for d in DEFAULT_DATASOURCES]


def fetch_disease_ds(efo_id: str, ds: list[dict] | None, page_size: int = 500, max_pages: int = 500,
                     pause: float = 0.15) -> pd.DataFrame:
    """OB.fetch_disease と同じ手順（ページング・記号の大文字化・同じ記号は最大値）で、datasources だけを渡す"""
    rows, index = [], 0
    while index < max_pages:
        data = OB.gql(Q_ASSOC_DS, {"efoId": efo_id, "index": index, "size": page_size, "ds": ds})
        disease = data["disease"]
        if disease is None:
            raise RuntimeError(f"{efo_id}: 疾患IDが解決できない")
        block = disease["associatedTargets"]
        batch = block["rows"]
        if not batch:
            break
        rows += [{"symbol": x["target"]["approvedSymbol"], "ensembl_id": x["target"]["id"],
                  "score": float(x["score"])} for x in batch]
        if len(rows) >= block["count"]:
            break
        index += 1
        time.sleep(pause)
    df = pd.DataFrame(rows)
    if df.empty:
        raise RuntimeError(f"{efo_id}: 0件")
    df["symbol"] = df["symbol"].str.upper()
    return df.groupby("symbol", as_index=False).agg(score=("score", "max"), ensembl_id=("ensembl_id", "first"))


def build_with(ds: list[dict] | None, pain_ids: list[str]) -> tuple[pd.DataFrame, dict]:
    """凍結 baseline の build_baseline をそのまま使い、fetch_disease だけを差し替える（ds=None なら元の関数）"""
    orig = OB.fetch_disease
    if ds is not None:
        OB.fetch_disease = lambda efo, **kw: fetch_disease_ds(efo, ds, **kw)
    try:
        return OB.build_baseline(pain_ids)
    finally:
        OB.fetch_disease = orig


def check_release() -> dict:
    rel = OB.get_release()
    if rel["data_version"] != EXPECT_DATA_VERSION or rel["api_version"] != EXPECT_API_VERSION:
        raise SystemExit(f"✗ API の版が違う：dataVersion {rel['data_version']}・apiVersion {rel['api_version']}"
                         f"（期待 {EXPECT_DATA_VERSION}・{EXPECT_API_VERSION}）")
    return rel


def compare(frozen: pd.DataFrame, got: pd.DataFrame) -> dict:
    """件数と最大の相対差だけを返す（行の中身は返さない）"""
    f = frozen.set_index("symbol")
    g = got.set_index("symbol")
    only_f, only_g = set(f.index) - set(g.index), set(g.index) - set(f.index)
    common = sorted(set(f.index) & set(g.index))
    res = {"n_frozen": len(f), "n_rebuilt": len(g), "n_only_in_frozen": len(only_f), "n_only_in_rebuilt": len(only_g)}
    worst = 0.0
    n_bad = 0
    for col in ("score_mdd", "score_pain", "score"):
        a = f.loc[common, col].astype(float)
        b = g.loc[common, col].astype(float)
        rel = (a - b).abs() / a.abs().clip(lower=1e-300)
        rel[(a == 0) & (b == 0)] = 0.0
        bad = int((rel > REL_TOL).sum())
        res[f"n_mismatch_{col}"] = bad
        n_bad += bad
        worst = max(worst, float(rel.max()) if len(rel) else 0.0)
    res["max_rel_diff"] = worst
    res["match"] = (not only_f and not only_g and n_bad == 0)
    return res


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--api", default=DEFAULT_API)
    ap.add_argument("--smoke", metavar="DISEASE_ID", help="本研究と無関係の疾患 1 つで動作確認だけをする")
    ap.add_argument("--osf-registration", help="OSF の登録 ID（本研究の疾患に問い合わせるときに必須）")
    ap.add_argument("--out-dir", type=Path, default=Path("out"))
    ap.add_argument("--image-digests", type=Path, help="ローカル配置のコンテナ digest の記録（あれば meta に写す）")
    a = ap.parse_args(argv)
    OB.API = a.api
    rel = check_release()
    print(f"API：dataVersion {rel['data_version']}・apiVersion {rel['api_version']}（{a.api}）")

    if a.smoke:
        meta_f = json.loads(FROZEN_META.read_text(encoding="utf-8"))
        if a.smoke == meta_f["mdd_id"] or a.smoke in meta_f["pain_ids_adopted"]:
            raise SystemExit("✗ --smoke に本研究の疾患 ID は使えない（本研究の疾患への問い合わせは登録後）")
        none_ = fetch_disease_ds(a.smoke, None)
        expl = fetch_disease_ds(a.smoke, [dict(d) for d in DEFAULT_DATASOURCES])
        nolit = fetch_disease_ds(a.smoke, nolit_datasources())
        m = none_.merge(expl, on="symbol", suffixes=("_none", "_expl"), how="outer").fillna(0.0)
        d_expl = float((m.score_none - m.score_expl).abs().max())
        m2 = none_.merge(nolit, on="symbol", suffixes=("_none", "_nolit"), how="outer").fillna(0.0)
        changed = int(((m2.score_none - m2.score_nolit).abs() > 1e-12).sum())
        to_zero = int(((m2.score_none > 0) & (m2.score_nolit == 0)).sum())
        print(json.dumps({"disease": a.smoke, "n_targets_default": len(none_),
                          "explicit_default_list_equals_none": d_expl <= 1e-12, "max_abs_diff_explicit": d_expl,
                          "n_targets_nolit": len(nolit), "n_scores_changed_by_nolit": changed,
                          "n_became_zero": to_zero}, ensure_ascii=False, indent=2))
        print("=== DONE ===")
        return 0 if d_expl <= 1e-12 and changed > 0 else 1

    if not (a.osf_registration and OSF_RE.search(a.osf_registration)):
        raise SystemExit("✗ 本研究の疾患への問い合わせは登録後：--osf-registration に OSF の登録 ID を渡す")
    meta_f = json.loads(FROZEN_META.read_text(encoding="utf-8"))
    pain_ids = list(meta_f["pain_ids_adopted"])
    frozen = pd.read_csv(FROZEN_CSV)
    a.out_dir.mkdir(parents=True, exist_ok=True)

    print("照合の関門：既定の重みで作り直して凍結 CSV と比べる")
    gate_df, gate_stats = build_with(None, pain_ids)
    gate = compare(frozen, gate_df)
    gate["per_disease_counts_match"] = gate_stats["per_disease_target_counts"] == meta_f["stats"]["per_disease_target_counts"]
    gate["passed"] = bool(gate["match"] and gate["per_disease_counts_match"])
    print(json.dumps(gate, ensure_ascii=False, indent=2))
    meta = {"script": SCRIPT_VERSION, "script_sha256": sha256(Path(__file__)), "run_at_utc":
            datetime.now(timezone.utc).isoformat(timespec="seconds"), "api": a.api, "release": rel,
            "osf_registration": a.osf_registration, "frozen_csv_sha256": sha256(FROZEN_CSV),
            "frozen_meta_sha256": sha256(FROZEN_META), "mdd_id": OB.MDD_ID, "pain_ids": pain_ids,
            "gate": gate, "image_digests": a.image_digests.read_text(encoding="utf-8") if a.image_digests else None}
    gate_df.to_csv(a.out_dir / "opentargets_gate_rebuilt_26.06.csv", index=False)
    if not gate["passed"]:
        (a.out_dir / "opentargets_nolit_baseline_26.06_meta.json").write_text(
            json.dumps({**meta, "nolit": "not built (gate failed)"}, ensure_ascii=False, indent=2), encoding="utf-8")
        print("✗ 照合の関門を通らなかった。⑩ は行わない（§7-5）。差は meta に記録した")
        print("=== DONE ===")
        return 2

    print("文献由来の証拠（europepmc）を重み 0 にして作る")
    ds = nolit_datasources()
    df, stats = build_with(ds, pain_ids)
    # 文献の証拠しか無かった遺伝子は、API が 0 点で返すことも、返さないこともある（2026-10-26 の動作確認：
    # 無関係の疾患で既定 7,175 件 → 6,101 件）。§7-5 ⑩「0 点のまま母集団に残す」に合わせ、凍結 baseline の表にある
    # 遺伝子で文献を除いた表に無いものは、3 列とも 0 の行として戻す（評価のスクリプトは表に無い遺伝子を 0 点より下に
    # 置くため、戻さないと「0 点の遺伝子」と「表に無い遺伝子」の並びが凍結 baseline と食い違う）
    missing = frozen.loc[~frozen["symbol"].isin(df["symbol"]), ["symbol", "ensembl_id"]].copy()
    for c in ("score_mdd", "score_pain", "score"):
        missing[c] = 0.0
    df = (pd.concat([df, missing[df.columns]], ignore_index=True)
            .sort_values(["score", "symbol"], ascending=[False, True]).reset_index(drop=True))
    stats = {**stats, "n_total_before_restoring": stats["n_total"], "n_restored_as_zero": int(len(missing)),
             "n_total": int(len(df)), "n_nonzero": int((df["score"] > 0).sum())}
    out = a.out_dir / "opentargets_nolit_baseline_26.06.csv"
    df.to_csv(out, index=False)
    meta.update({"datasources_sent": ds, "default_datasources": DEFAULT_DATASOURCES, "stats": stats,
                 "csv_file": out.name, "csv_sha256": sha256(out),
                 "n_nonzero_default": int((frozen["score"] > 0).sum()), "n_nonzero_nolit": stats["n_nonzero"]})
    (a.out_dir / "opentargets_nolit_baseline_26.06_meta.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"→ {out}（{stats['n_total']} 行・非ゼロ {stats['n_nonzero']}。既定では非ゼロ {meta['n_nonzero_default']}）")
    print("=== DONE ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
