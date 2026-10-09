#!/usr/bin/env python
"""
test_smoke_full_universe.py — 凍結コードで事前登録した解析が完走することの実証（改修 R14）

┌─ なぜこのテストが登録の阻止要件なのか ───────────────────────┐
│ 事前登録は「このコードでこの解析をする」という約束である。                │
│ ところが約束したコードが**約束した入力を処理できない**なら、              │
│ それは登録直後に判明する逸脱になる。                                     │
│                                                                          │
│ 実際、改修前の `validate_ranking.py` は、仕様どおりの universe 全件       │
│ ランキング（19,299 行）を **構造上必ず ERROR にした**。原因は 2 つ：      │
│   (i) `"IL6R": "IL6R"` の自己写像（IL6R は母集団に実在する公式シンボル）  │
│   (ii) 「大文字でない symbol は ERROR」（公式シンボル 199 件が小文字含む）│
│ どちらも**実際に走らせるまで気づけなかった**。ハッシュ照合は              │
│ 「コードが改変されていないこと」しか証明せず、「動くこと」は証明しない。  │
└──────────────────────────────────────────────────────────┘

┌─ 🔴 本テストは `gold_set.csv` を**一切読まない**（2026-10-09 改修）──────┐
│ 事前登録 §10-1 は「`gold_set.csv` を読み込むプロセスの起動回数」に        │
│ 上限を課す。旧実装は `--no-gold` を用意していたが、`recall_at_k.py` が   │
│ `--gold` を必須引数にしていたため**内部で結局 gold を渡しており、        │
│ 回避できていなかった**。スモークテスト 1 回で 3 プロセスが gold を読み、  │
│ 文面どおり数えると上限を超える状態だった。                               │
│                                                                          │
│ **会計で辻褄を合わせるのではなく、機構を直した。**                        │
│ スモークテストが gold から必要としていたのは「recall@k のコードパスが     │
│ 完走すること」だけで、**本物の gold である必要はない**。                  │
│ そこで**合成のダミー gold**（母集団から決定論的に 20 件選ぶ）を生成し、    │
│ それを `recall_at_k.py` に渡す。コードパスは完全に検証でき、              │
│ **開発期間中の gold 読み込みは構造的に 0 回**になる。                     │
│                                                                          │
│ 「gold 20 標的が母集団に全件含まれるか」の検証は                          │
│ `build_hgnc_alias_map.py` が実施済みで `universe_alias_provenance.json`   │
│ に記録されている（T1 はその記録を読む。gold 自体は読まない）。            │
└──────────────────────────────────────────────────────────┘

このテストが確認すること:
  T1. 母集団ファイルが読め、**記録済みの** gold 在籍検証が合格している
  T2. 別名表が読め、自己写像が 1 件も無い（生成規則 R1 の事後検証）
  T3. 別名表の写像先が全件母集団に含まれる
  T4. universe 全件（19,299 行）のランキングが validate_ranking.py を**通過する**
  T5. 別名を含むランキングは validate_ranking.py で**確実に止まる**（偽陰性でない）
  T6. recall_at_k.py が universe 全件 ＋ 凍結 OT baseline ＋ **合成 gold** で完走し、
      主解析・上下界・各感度分析・置換検定をすべて出力する
  T7. 主解析 recall が上下界 [pessimistic, optimistic] の内側にある（R8(ii)）
  T8. 同一入力で 2 回実行して**バイト同一の数値**が出る（決定論性）
  T9. 🔴 **起動した全サブプロセスの引数に `gold_set.csv` が一度も現れない**
      （ファイルの atime では判定しない。Windows は NTFS の最終アクセス時刻更新を
       1 時間単位にスロットリングするため、直前に読んでいた場合は atime が動かず
       **誤って PASS する**。引数監査は決定論的で OS に依存しない。）

使い方:
  python test_smoke_full_universe.py
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PY = sys.executable
REAL_GOLD_NAME = "gold_set.csv"   # ★読まない。引数監査の禁止語としてのみ使う

PASS, FAIL = "✓ PASS", "✗ FAIL"
results: list[tuple[str, bool, str]] = []
COMMANDS: list[list[str]] = []     # 起動した全サブプロセスの argv（T9 の監査対象）

# 合成 gold の生成パラメータ（決定論的・本物の gold とは無関係）
DUMMY_SALT = "synthetic-gold-for-smoke-test-only"
DUMMY_N = 20
DUMMY_CLUSTERS = 13
DUMMY_SOURCES = 14


def rec(name: str, ok: bool, detail: str = "") -> None:
    results.append((name, ok, detail))
    print(f"{PASS if ok else FAIL}  {name}" + (f"  — {detail}" if detail else ""))


def load_universe() -> list[str]:
    p = HERE / "universe_protein_coding.txt"
    return [ln.strip() for ln in io.open(p, encoding="utf-8").read().splitlines() if ln.strip()]


def load_alias() -> dict[str, str]:
    p = HERE / "hgnc_alias_map.tsv"
    m = {}
    with io.open(p, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            m[row["alias"].strip().upper()] = row["official_symbol"].strip().upper()
    return m


def write_dummy_gold(path: Path, universe: list[str]) -> list[str]:
    """母集団から決定論的に 20 件を選び、合成 gold セットを書き出す。

    **本物の gold とは無関係**。選択は salt 付きハッシュ順なので、
    実行ごとに同じ結果になり、かつ本物の gold を推測する手がかりにもならない。
    cluster / source_id / recoverable 列も合成し、recall_at_k.py の
    感度分析の全分岐（クラスタ潰し・出典潰し・recoverable 部分集合）を通す。
    """
    ranked = sorted(universe,
                    key=lambda s: hashlib.sha256(f"{DUMMY_SALT}|{s}".encode()).hexdigest())
    picked = ranked[:DUMMY_N]
    rows = ["symbol,cluster,pain_evidence,psych_evidence,primary_pmid,source_id,note,"
            "recoverable_outside_denylist,recoverable_ref"]
    for i, sym in enumerate(picked):
        rows.append(
            f"{sym},dummy_cluster_{i % DUMMY_CLUSTERS},strong,strong,"
            f"99000000,99{i % DUMMY_SOURCES:06d},SYNTHETIC-not-real-gold,"
            f"{'yes' if i % 5 else 'no'},"
        )
    path.write_bytes(("\n".join(rows) + "\n").encode())
    return picked


def write_ranking(path: Path, symbols: list[str], seed: int) -> None:
    """決定論的な合成スコアを与える（乱数ではなくハッシュ由来＝再現可能）。"""
    rows = ["symbol,score"]
    for sym in symbols:
        h = hashlib.sha256(f"{seed}|{sym}".encode()).hexdigest()
        rows.append(f"{sym},{int(h[:8], 16) / 0xFFFFFFFF:.12f}")
    path.write_bytes(("\n".join(rows) + "\n").encode())


def run(cmd: list[str]) -> tuple[int, str]:
    COMMANDS.append(list(cmd))
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8",
                       errors="replace", cwd=HERE)
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def main() -> None:
    uni = load_universe()
    alias = load_alias()
    uni_set = {s.upper() for s in uni}

    # ---- T1 記録済みの gold 在籍検証（gold 自体は読まない） ----
    prov = HERE / "universe_alias_provenance.json"
    if prov.exists():
        p = json.loads(prov.read_text(encoding="utf-8"))
        g = p.get("gold_check") or {}
        ok = (g.get("n_missing") == 0 and (g.get("n_gold") or 0) > 0
              and p["outputs"]["universe_protein_coding.txt"]["n"] == len(uni))
        rec("T1 記録済みの gold 在籍検証が合格（build_hgnc_alias_map.py 由来）",
            ok, f"n_gold={g.get('n_gold')} 不在={g.get('n_missing')} N={len(uni)}")
    else:
        rec("T1 (skip) universe_alias_provenance.json が無い", False,
            "build_hgnc_alias_map.py を先に実行する")

    # ---- T2 自己写像が無い ----
    self_map = [k for k, v in alias.items() if k == v]
    rec("T2 別名表に自己写像が無い（生成規則 R1 の事後検証）",
        not self_map, f"自己写像={self_map or 'なし'}")

    # ---- T3 写像先が母集団内 ----
    out_of_uni = sorted({v for v in alias.values() if v not in uni_set})
    rec("T3 別名の写像先が全件母集団に含まれる",
        not out_of_uni, f"母集団外={len(out_of_uni)} 件 {out_of_uni[:3]}")

    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        dummy_gold = td / "dummy_gold_SYNTHETIC.csv"
        picked = write_dummy_gold(dummy_gold, uni)
        dummy_name = dummy_gold.name
        assert dummy_name != REAL_GOLD_NAME, "合成 gold のファイル名が本物と同一"

        rk = td / "ranking_universe.csv"
        write_ranking(rk, uni, seed=1)

        # ---- T4 universe 全件が契約チェックを通過 ----
        code, out = run([PY, "validate_ranking.py", str(rk),
                         "--alias-map", "hgnc_alias_map.tsv",
                         "--universe", "universe_protein_coding.txt",
                         "--gold", str(dummy_gold)])
        rec("T4 universe 全件ランキングが validate_ranking を通過する",
            code == 0, f"exit={code}" + ("" if code == 0 else f" / {out.strip()[-300:]}"))

        # ---- T5 別名入りは確実に止まる ----
        some_alias = next(iter(sorted(alias)))
        rk_bad = td / "ranking_alias.csv"
        write_ranking(rk_bad, [some_alias] + uni[:50], seed=2)
        code_bad, _ = run([PY, "validate_ranking.py", str(rk_bad),
                           "--alias-map", "hgnc_alias_map.tsv"])
        rec("T5 別名を含むランキングは確実に止まる",
            code_bad == 1, f"exit={code_bad}（{some_alias}→{alias[some_alias]} を検出すべき）")

        # ---- T6 recall_at_k が完走（合成 gold で） ----
        frozen = HERE / "frozen" / "opentargets_baseline_26.06.csv"
        rep = td / "report.json"
        cmd6 = [PY, "recall_at_k.py", "--ranking", str(rk),
                "--baseline", f"opentargets={frozen}",
                "--universe", "universe_protein_coding.txt",
                "--gold", str(dummy_gold),            # ★合成 gold
                "--k", "50", "100", "--out", str(rep)]
        code6, out6 = run(cmd6)
        ok6 = code6 == 0 and rep.exists()
        rec("T6 recall_at_k.py が universe 全件＋凍結baseline＋合成goldで完走する",
            ok6, f"exit={code6}" + ("" if ok6 else f" / {out6.strip()[-400:]}"))

        if ok6:
            R = json.loads(rep.read_text(encoding="utf-8"))
            need = ["primary", "bounds_pessimistic", "bounds_optimistic", "provenance"]
            p0 = R["primary"][0]
            perm = p0["baselines"]["opentargets"].get("permutation_by_source", {})
            rec("T6b 必須出力（主解析・上下界・感度分析・置換検定）が揃う",
                all(k in R for k in need) and "sensitivity" in p0 and "baselines" in p0
                and "p_onesided" in perm and "B_eff" in perm,
                f"N={R['provenance']['n_universe']} / perm B_eff={perm.get('B_eff')}")

            inside = all(
                R["bounds_pessimistic"][i]["recall_at_k"] - 1e-12
                <= R["primary"][i]["recall_at_k"]
                <= R["bounds_optimistic"][i]["recall_at_k"] + 1e-12
                for i in range(len(R["primary"])))
            rec("T7 主解析 recall が上下界の内側（R8(ii)）", inside)

            # ---- T8 決定論性 ----
            rep2 = td / "report2.json"
            cmd8 = list(cmd6); cmd8[cmd8.index(str(rep))] = str(rep2)
            code8, _ = run(cmd8)
            same = False
            if code8 == 0 and rep2.exists():
                a1, a2 = (json.loads(p.read_text(encoding="utf-8")) for p in (rep, rep2))
                for d in (a1, a2):
                    d["provenance"].pop("ranking_sha256", None)
                same = json.dumps(a1, sort_keys=True) == json.dumps(a2, sort_keys=True)
            rec("T8 同一入力で 2 回実行して数値がバイト同一（決定論性）", same)

    # ---- T9 引数監査（gold_set.csv が一度も渡されていない） ----
    offenders = [(i, part) for i, cmd in enumerate(COMMANDS)
                 for part in cmd if REAL_GOLD_NAME in part]
    gold_args = [cmd[cmd.index("--gold") + 1] for cmd in COMMANDS if "--gold" in cmd]
    all_synth = all(Path(a).name == dummy_name for a in gold_args)
    rec("T9 🔴 全サブプロセスの引数に gold_set.csv が現れない",
        not offenders and all_synth,
        f"起動={len(COMMANDS)}プロセス / --gold 指定={len(gold_args)}件（全て合成）"
        if not offenders and all_synth
        else f"★違反={offenders[:3]} / gold引数={gold_args}")

    n_fail = sum(1 for _, ok, _ in results if not ok)
    print("\n" + "=" * 66)
    print(f"結果: {len(results) - n_fail}/{len(results)} PASS")
    print(f"合成 gold: {DUMMY_N} 件（母集団から salt 付き SHA-256 順に決定論的選択）")
    print(f"サブプロセス起動: {len(COMMANDS)} 件")
    print("**gold_set.csv の読み込み回数: 0**（事前登録 §10-1 の計数対象外）")
    if n_fail:
        print("\n✗ 失敗あり。**この状態で OSF 登録してはいけない**"
              "（登録したコードで登録した解析が走らない）")
    else:
        print("\n✓ 全項目 PASS。凍結コードで事前登録した解析が完走することを実証した")
    print("=== DONE ===")
    sys.exit(1 if n_fail else 0)


if __name__ == "__main__":
    main()
