#!/usr/bin/env python
"""
test_layer_L1.py — 文献層の点数スクリプトのテスト（**作り物の論文だけ。ネットワークに出ない**）

作り物の論文 6 報（架空の PMID）と作り物の遺伝子（SYNGA〜SYNGE）でコーパスを作り
（build_L1_corpus.py を模擬の通信で動かす）、エージェントが書くはずの選別表・主張表を手で用意して、
登録した規則どおりに点が付くか・照合が書き写しの誤りを止めるかを確かめる。

読む順番（SHA-256 で決まる）の 1〜6 番目に、次の役を割り当てる:
  1 適格・読了   SYNGA 疼痛＋精神（人）→ +1 / SYNGB 疼痛のみ（マウス）→ 0 / SYNGC 疼痛＋精神＋精神（3 所見）→ +1
  2 不適格       （本文なし）
  3 適格・読了   SYNGA 疼痛（マウス）＋精神（ラット）→ +1 / SYNGC 反証 2 所見（疼痛・精神）→ −1（1 報で 1 件）
  4 適格・読了・撤回論文   SYNGD 疼痛＋精神 → 数えない
  5 適格・未読了  ← ここで止まる（数える範囲の終わり）
  6 適格・読了   SYNGE 疼痛＋精神 → 5 の後ろなので数えない
  期待：SYNGA = 2、SYNGC = 1 − 1 = 0、ほかは 0

確かめること:
  L1 期待どおりの点（論文 1 報 = 1 件・反証も 1 報 = 1 件・撤回は除外・数える範囲の終わりで止まる）
  L2 ネズミの遺伝子名：記号が同じで HCOP に載る組だけ読み替え、載らないものは点に入れず報告
  L3 母集団外の記号は点に入れず報告／HGNC の旧名・別名は止める
  L4 引用文の照合：本文に無い引用は止める／"..." の省略・引用符やダッシュの違いは通す
  L5 識別子の照合：読む順番に無い PMID・コーパスと違う DOI は止める
  L6 選別表の照合：3 条件と適格の矛盾・本文の無い論文を適格・理由が空、は止める。
     本文の無い論文は 3 条件すべて yes でも不適格にできる（基準 4③）
  L7 書き換えの検出：本文テキスト・コーパスを書き換えると止める
  L8 監査表・来歴の件数が合う（数えた論文 3・範囲の終わり 5 番・範囲の後ろの読了 1）
  L9 check は pandas を読み込まずに動く（エージェントの環境に pandas が無くても使える）
  L10 層ファイルは母集団の全遺伝子を持ち、統合スクリプトにそのまま渡せる
  L11 本文・XML・全文の索引をそろえて書き換えると、封印なしの check は見抜けないが、
      封印を基準にする score は止まる（封印が防壁であることの確認）。索引の重複行も止める

実行:  python pipeline/test_layer_L1.py
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "eval"))

import build_L1_corpus as B  # noqa: E402
import layer_L1_literature as L  # noqa: E402
from retrieval_gate import DEFAULT_DENYLIST  # noqa: E402

PASS, FAIL = "✓ PASS", "✗ FAIL"
results: list[tuple[str, bool, str]] = []


def rec(name, ok, detail=""):
    results.append((name, ok, detail))
    print(f"{PASS if ok else FAIL}  {name}" + (f"  — {detail}" if detail else ""))


B.time.sleep = lambda s: None
B.REQUIRE_SEAL_OUTSIDE_HOME = False
PMIDS = [f"9100000{i}" for i in range(1, 7)]
ORDERED = sorted(PMIDS, key=B.order_key)          # 読む順番の 1〜6 番目
P = {i + 1: p for i, p in enumerate(ORDERED)}      # 役 → PMID

SENT = {
    1: ["Knockout of SYNGA reduced mechanical allodynia in the chronic constriction model.",
        "Patients with major depression showed elevated serum SYNGA levels compared with controls.",
        "Syngb deletion attenuated thermal hyperalgesia after nerve injury in mice.",
        "SYNGC antagonism reversed allodynia in the spared nerve injury model.",
        "SYNGC antagonism also reduced immobility time in the forced swim test.",
        "Anxiety-like behaviour in the elevated plus maze was normalised by SYNGC blockade."],
    3: ["Mice lacking Synga did not develop the expected mechanical hypersensitivity – a robust effect.",
        "In rats, Synga knockdown in the hippocampus produced “depressive-like” behaviour in the sucrose preference test.",
        "Contrary to our hypothesis, Syngc knockout mice showed normal pain thresholds after nerve injury.",
        "Syngc knockout mice also showed no change in forced swim immobility compared with wild type."],
    4: ["SYNGD inhibition reduced neuropathic pain behaviour in rats.",
        "SYNGD inhibition reduced depressive-like behaviour in the same rats."],
    5: ["This paper is eligible but has not been read yet."],
    6: ["SYNGE deletion reduced allodynia in the chronic constriction model.",
        "SYNGE deletion reduced anxiety-like behaviour in the open field."],
}


def xml_for(role: int) -> bytes:
    # 遺伝子記号は斜体のタグで囲む（本物の JATS と同じ。引用の照合で斜体の中の文字が残ることも確かめる）
    ps = "".join("<p>" + re.sub(r"\b(SYNG[A-Z]|Syng[a-z0-9]+)\b", r"<italic>\1</italic>", s) + "</p>"
                 for s in SENT[role])
    return (f'<?xml version="1.0"?><article><front><article-meta><title-group><article-title>Decoy {role}'
            f'</article-title></title-group></article-meta></front><body><sec><title>Results</title>{ps}'
            f'</sec></body><back><ref-list><ref><mixed-citation>Ref SYNGE in role {role}</mixed-citation></ref>'
            f'</ref-list></back></article>').encode("utf-8")


def art(role: int) -> dict:
    pmid = P[role]
    r = {"id": pmid, "source": "MED", "pmid": pmid, "title": f"Decoy paper role {role}",
         "abstractText": f"Abstract role {role}.", "doi": f"10.9999/decoy.role{role}",
         "pubTypeList": {"pubType": ["Journal Article"] + (["Retracted Publication"] if role == 4 else [])}}
    if role != 2:
        r["pmcid"] = f"PMC91{role:05d}"
    return r


PMC2ROLE = {f"PMC91{r:05d}": r for r in SENT}


def fake_get(url: str):
    u = urllib.parse.urlparse(url)
    if u.path.endswith("/search"):
        cur = urllib.parse.parse_qs(u.query)["cursorMark"][0]
        res = [art(r) for r in range(1, 7)] if cur == "*" else []
        return 200, json.dumps({"hitCount": 6, "nextCursorMark": "c1" if cur == "*" else "c1",
                                "resultList": {"result": res}}).encode()
    pmc = u.path.split("/")[-2]
    return 200, xml_for(PMC2ROLE[pmc])


B.HTTP_GET = fake_get

UNI = ["C9orfSYN", "SYNGA", "SYNGB", "SYNGC", "SYNGD", "SYNGE", "SYNGF"]


def write_csv(path: Path, cols: list[str], rows: list[dict]) -> None:
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})


def screening_rows() -> list[dict]:
    rows = []
    for role in range(1, 7):
        elig = role != 2
        rows.append({"order": role, "pmid": P[role], "primary": "yes", "both_sides": "yes" if elig else "no",
                     "gene_measured": "yes", "eligible": "yes" if elig else "no",
                     "stage": "abstract", "reason": f"役 {role} の判定理由",
                     "claims_done": ("no" if role == 5 else "yes") if elig else ""})
    return rows


def claim(role, gene, species, side, kind, sent_idx, verdict="accept", **kw):
    return {"pmid": P[role], "gene": gene, "species": species, "side": side, "kind": kind,
            "evidence_type": "intervention", "direction": "na", "quote": kw.pop("quote", SENT[role][sent_idx]),
            "location": "Results", "verdict": verdict, "reason": "test", **kw}


def claims_rows() -> list[dict]:
    return [
        claim(1, "SYNGA", "human", "pain", "support", 0),
        claim(1, "SYNGA", "human", "psych", "support", 1),
        claim(1, "Syngb", "mouse", "pain", "support", 2),
        claim(1, "SYNGC", "human", "pain", "support", 3),
        claim(1, "SYNGC", "human", "psych", "support", 4),
        claim(1, "SYNGC", "human", "psych", "support", 5),
        claim(1, "SYNGF", "human", "pain", "support", 0, verdict="reject"),       # 確認役が却下
        claim(3, "Synga", "mouse", "pain", "support", 0,
              quote="Mice lacking Synga did not develop the expected mechanical hypersensitivity - a robust effect."),
        claim(3, "Synga", "rat", "psych", "support", 1,
              quote='In rats, Synga knockdown in the hippocampus produced "depressive-like" behaviour ... in the sucrose preference test.'),
        claim(3, "Syngc", "mouse", "pain", "negative", 2),
        claim(3, "Syngc", "mouse", "psych", "negative", 3),
        claim(3, "Syngx", "mouse", "pain", "support", 2),                          # HCOP に無い → 読み替えない
        claim(3, "LINC00999", "human", "pain", "support", 2),                      # 母集団外
        claim(4, "SYNGD", "rat", "pain", "support", 0),
        claim(4, "SYNGD", "rat", "psych", "support", 1),
        claim(6, "SYNGE", "mouse", "pain", "support", 0),
        claim(6, "SYNGE", "mouse", "psych", "support", 1),
    ]


def setup(td: Path) -> tuple[Path, dict]:
    out = td / "main"
    out.mkdir()
    seal = td / "seal"
    B.cmd_search(out, "https://osf.io/abcde", DEFAULT_DENYLIST, seal)
    B.cmd_fetch(out, DEFAULT_DENYLIST, seal)
    write_csv(out / "L1_screening.csv", L.SCREEN_COLS, screening_rows())
    write_csv(out / "L1_claims.csv", L.CLAIM_COLS, claims_rows())
    d = td / "ref"
    d.mkdir()
    (d / "universe.txt").write_text("\n".join(UNI) + "\n", encoding="utf-8")
    (d / "alias.tsv").write_text("alias\tofficial_symbol\nOLDSYNA\tSYNGA\n", encoding="utf-8")
    (d / "mouse.tsv").write_text("human_symbol\tmouse_symbol\tsupport\nSYNGA\tSynga\tX\nSYNGB\tSyngb\tX\n"
                                 "SYNGC\tSyngc\tX\nSYNGE\tSynge\tX\nSYNGB\tSyngx2\tX\n", encoding="utf-8")
    (d / "rat.tsv").write_text("human_symbol\trat_symbol\tsupport\nSYNGA\tSynga\tX\nSYNGD\tSyngd\tX\n",
                               encoding="utf-8")
    refs = {"universe": d / "universe.txt", "alias": d / "alias.tsv", "seal": seal,
            "hcop": {"mouse": d / "mouse.tsv", "rat": d / "rat.tsv"}}
    return out, refs


def run_score(out: Path, refs: dict, dest: Path):
    L._TEXT_CACHE.clear()
    return L.run_score(out, dest, refs["universe"], refs["alias"], refs["hcop"], refs["seal"])


def expect_error(fn, needle: str) -> tuple[bool, str]:
    L._TEXT_CACHE.clear()
    try:
        fn()
        return False, "止まらなかった"
    except L.L1Error as e:
        return needle in str(e), str(e).splitlines()[-1][:110]


def main():
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        out, refs = setup(td)
        res = L.check(out)
        rec("L0 正しく書かれた選別表・主張表は照合を通る", not res["errors"], "; ".join(res["errors"][:3]))

        dest = td / "layer" / "layer_L1_literature.csv"
        prov = run_score(out, refs, dest)
        import pandas as pd
        df = pd.read_csv(dest).set_index("symbol")
        want = {"SYNGA": 2, "SYNGB": 0, "SYNGC": 0, "SYNGD": 0, "SYNGE": 0, "SYNGF": 0, "C9orfSYN": 0}
        got = {g: int(df.at[g, "raw_score"]) for g in want}
        rec("L1 期待どおりの点（1 報 = 1 件・反証も 1 報 = 1 件・撤回は除外・範囲の終わりで止まる）",
            got == want and int(df.at["SYNGC", "n_support_papers"]) == 1
            and int(df.at["SYNGC", "n_negative_papers"]) == 1
            and df.at["SYNGA", "support_pmids"] == ";".join(sorted([P[1], P[3]], key=int)),
            f"{got}")

        audit = list(csv.DictReader(open(dest.with_name("layer_L1_literature_claims_audit.csv"), encoding="utf-8")))
        st = {(a["gene"], a["status"]) for a in audit}
        rec("L2 ネズミの名前：HCOP に載る組だけ読み替え（Synga→SYNGA・Syngd→SYNGD）、載らない Syngx は報告のみ",
            ("Synga", "counted") in st and ("Syngx", "unmapped_rodent") in st
            and ("SYNGD", "excluded_retracted") in st, "")
        rec("L3a 母集団外の記号（LINC00999）は点に入れず報告", ("LINC00999", "out_of_universe") in st)

        c = claims_rows()
        c[0]["gene"] = "OLDSYNA"
        write_csv(out / "L1_claims.csv", L.CLAIM_COLS, c)
        ok, msg = expect_error(lambda: run_score(out, refs, dest), "旧名・別名")
        rec("L3b HGNC の旧名・別名は点を付けずに止める（公式記号に直させる）", ok, msg)

        # ---- L4 ----
        c = claims_rows()
        c[0]["quote"] = "Knockout of SYNGA abolished all pain behaviour in every model tested."
        write_csv(out / "L1_claims.csv", L.CLAIM_COLS, c)
        L._TEXT_CACHE.clear()
        r4 = L.check(out)
        rec("L4 本文に無い引用文は止める（\"...\"の省略・引用符やダッシュの違いは L0 で通過済み）",
            any("引用文が本文に見つからない" in e for e in r4["errors"]) and len(r4["errors"]) == 1,
            r4["errors"][0][:80] if r4["errors"] else "止まらなかった")

        # ---- L5 ----
        c = claims_rows()
        c[1]["pmid"] = "12345678"
        c[3]["doi"] = "10.1038/wrong"
        cols = L.CLAIM_COLS + ["doi"]
        write_csv(out / "L1_claims.csv", cols, c)
        L._TEXT_CACHE.clear()
        r5 = L.check(out)
        rec("L5 読む順番に無い PMID・コーパスと違う DOI は止める",
            any("読む順番の表に無い PMID" in e for e in r5["errors"])
            and any("コーパスの値" in e for e in r5["errors"]), f"{len(r5['errors'])} 件")
        write_csv(out / "L1_claims.csv", L.CLAIM_COLS, claims_rows())

        # ---- L6 ----
        s = screening_rows()
        s[0]["primary"] = "no"                      # 適格なのに 1 条件が no
        s[1]["eligible"] = "yes"; s[1]["both_sides"] = "yes"; s[1]["claims_done"] = "yes"   # 本文の無い論文を適格
        s[2]["reason"] = ""
        write_csv(out / "L1_screening.csv", L.SCREEN_COLS, s)
        L._TEXT_CACHE.clear()
        r6 = L.check(out)
        msgs = " / ".join(r6["errors"])
        s7 = screening_rows()
        s7[0]["eligible"] = "no"; s7[0]["claims_done"] = ""          # 本文があるのに 3 条件 yes で不適格 → 止める
        s7[1]["both_sides"] = "yes"                                   # 本文の無い論文：3 条件 yes・不適格 → 許す
        write_csv(out / "L1_screening.csv", L.SCREEN_COLS, s7)
        L._TEXT_CACHE.clear()
        r6b = L.check(out)
        m6b = " / ".join(r6b["errors"])
        rec("L6 選別表：3 条件と適格の矛盾・本文の無い論文を適格・理由が空、をすべて止め、本文の無い論文の不適格は許す",
            "3 条件のどれかが no" in msgs and "本文を取得できていない" in msgs and "理由が空" in msgs
            and "本文もあるのに eligible=no" in m6b and not any(P[2] in e for e in r6b["errors"]),
            f"{len(r6['errors'])} 件 / {len(r6b['errors'])} 件")
        write_csv(out / "L1_screening.csv", L.SCREEN_COLS, screening_rows())

        # ---- L8 ----
        pp = prov["papers"]
        stc = prov["claims"]["status"]
        rec("L8 来歴の件数（数えた論文 3・範囲の終わり 5 番・範囲の後ろの読了 1・撤回 1）と監査表の状態の件数",
            pp["n_counted"] == 3 and pp["reading_frontier"] == "5" and pp["n_done_but_beyond_frontier"] == 1
            and pp["n_counted_retracted_excluded"] == 1 and pp["n_eligible"] == 5
            and stc == {"counted": 10, "rejected_by_critic": 1, "unmapped_rodent": 1, "out_of_universe": 1,
                        "excluded_retracted": 2, "not_counted_beyond_reading_frontier": 2},
            f"{pp} / {stc}")

        # ---- L9 ----
        code = ("import sys; sys.path.insert(0, %r); import layer_L1_literature as L; r = L.check(__import__('pathlib').Path(%r)); "
                "print(len(r['errors']), 'pandas' in sys.modules)") % (str(HERE), str(out))
        o = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
        rec("L9 check は pandas を読み込まずに動く", o.stdout.split() == ["0", "False"], o.stdout.strip() or o.stderr[-200:])

        # ---- L10 ----
        import combine_layers as C
        lay = td / "layer"
        cp = C.run(lay, {"L1": dest, "L2": lay / "none_L2.csv", "L3": lay / "none_L3.csv"}, refs["universe"])
        rk = pd.read_csv(lay / "pipeline_ranking.csv")
        rec("L10 層ファイルは母集団の全遺伝子を持ち、統合スクリプトにそのまま渡せる",
            len(pd.read_csv(dest)) == len(UNI) and rk.iloc[0]["symbol"] == "SYNGA"
            and cp["layers"]["L2"]["status"].startswith("missing"), f"1 位 {rk.iloc[0]['symbol']}")

        # ---- L11 ----
        pm = P[1]
        xp, tp, ip = out / "fulltext" / f"{pm}.xml", out / "fulltext" / f"{pm}.txt", out / "fulltext_index.jsonl"
        keep = {p: p.read_bytes() for p in (xp, tp, ip)}
        new_xml = keep[xp].replace(b"reduced mechanical", b"abolished mechanical")
        new_txt = L.jats_to_text(new_xml).encode("utf-8")
        lines = []
        for ln in keep[ip].decode("utf-8").splitlines():
            r = json.loads(ln)
            if r["pmid"] == pm:
                r["xml_sha256"] = hashlib.sha256(new_xml).hexdigest()
                r["txt_sha256"] = hashlib.sha256(new_txt).hexdigest()
            lines.append(json.dumps(r, ensure_ascii=False))
        xp.write_bytes(new_xml); tp.write_bytes(new_txt)
        ip.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
        c = claims_rows()
        c[0]["quote"] = "Knockout of SYNGA abolished mechanical allodynia in the chronic constriction model."
        write_csv(out / "L1_claims.csv", L.CLAIM_COLS, c)
        L._TEXT_CACHE.clear()
        r11a = L.check(out)                                   # 封印なし（エージェントの自己点検）
        ok11b, msg11 = expect_error(lambda: run_score(out, refs, dest), "封印した写しと一致しません")
        for p, b in keep.items():
            p.write_bytes(b)
        write_csv(out / "L1_claims.csv", L.CLAIM_COLS, claims_rows())
        # 索引の重複行（封印側にも同じ重複がある場合でも止める）
        dup = keep[ip] + keep[ip].splitlines(keepends=True)[0]
        ip.write_bytes(dup); (refs["seal"] / "fulltext_index.jsonl").write_bytes(dup)
        L._TEXT_CACHE.clear()
        r11c = L.check(out, refs["seal"])
        ip.write_bytes(keep[ip]); (refs["seal"] / "fulltext_index.jsonl").write_bytes(keep[ip])
        rec("L11 そろえた書き換えは封印なしの check では通るが、封印を基準にする score は止まる。索引の重複行も止める",
            not r11a["errors"] and ok11b and any("行が 2 つある" in e for e in r11c["errors"]),
            f"check(封印なし) の問題 {len(r11a['errors'])} 件／score: {msg11[:40]}")

        # ---- L7 ----
        t = out / "fulltext" / f"{P[1]}.txt"
        t.write_bytes(t.read_bytes().replace(b"reduced mechanical", b"abolished mechanical"))
        L._TEXT_CACHE.clear()
        r7 = L.check(out)
        ok7a = any("書き換えの疑い" in e for e in r7["errors"])
        cr = out / "corpus_records.jsonl"
        cr.write_bytes(cr.read_bytes() + b"\n")
        ok7b, msg7 = expect_error(lambda: L.check(out), "スナップショット作成後に変更")
        rec("L7 本文テキスト・コーパスの書き換えを検出して止める", ok7a and ok7b, msg7)

    n_fail = sum(1 for _, ok, _ in results if not ok)
    print("\n" + "=" * 66)
    print(f"結果: {len(results) - n_fail}/{len(results)} PASS")
    print("=== DONE ===")
    sys.exit(1 if n_fail else 0)


if __name__ == "__main__":
    main()
