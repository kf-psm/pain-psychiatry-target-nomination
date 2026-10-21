#!/usr/bin/env python
"""
build_agent_view.py — Claude Science に見せる「エージェント用フォルダ」を作る

┌─ なぜ repo をそのまま見せないのか ───────────────────────────┐
│ 文献層（L1）はエージェントが文献を読んで作る。そのエージェントが        │
│ **正解標的（held-out gold 20 件）を知っていれば、文献の選び方そのもの   │
│ が正解寄りに歪む**。repo には正解を名指しするファイルが複数ある：       │
│   - `eval/gold_set.csv`（正解リストそのもの）                           │
│   - `eval/denylist_gold_sources.txt` の注記（「支持対象: TNF(#1)…」）    │
│   - `preregistration/*.md`・`eval/README.md`・`eval/recall_at_k.py` 等   │
│ 「読まないように指示する」のではなく**「置かない」**。                  │
└────────────────────────────────────────────────────────┘

このスクリプトが作るもの（許可リスト方式。ここに無いファイルは入らない）:
  pipeline/retrieval_gate.py        証拠コーパスへの唯一の入口
  pipeline/test_retrieval_gate.py   その単体テスト
  pipeline/SKILL.md                 Claude Science に読ませる取得規約
  eval/denylist_filter.py           遮断の本体（正規化の唯一の実装）
  pipeline/layer_L1_literature.py   主張の照合（check のみ動く。2026-10-21 追加）
  pipeline/jats_text.py             全文 XML から本文テキストを作る部品（照合が使う）
  eval/denylist_gold_sources.txt    ★**識別子の行だけ**（注記をすべて削る）
  AGENT_VIEW.json                   作成元コミット・各ファイルの SHA-256・検証結果

検証（1 つでも満たさなければ例外で止まり、フォルダを残さない）:
  1. 注記を削った遮断リストから読み取れる識別子集合が、元のファイルから
     読み取れるものと**完全に同一**（遮断の働きが 1 件も変わらない）
  2. 注記を削った遮断リストに `#` が 1 文字も残っていない
  3. フォルダの中身が許可リストと完全に一致する
  4. コード・スキルのファイル（COPY_VERBATIM）が repo の作業ツリーとバイト単位で同一

⚠️ このスクリプトは `eval/gold_set.csv` を**開かない**（開くと事前登録の
   停止規則〔gold を読むプロセスの起動回数〕の計数対象になるため）。
   正解名が含まれないことは「許可リストに入れたファイルだけを置く」ことで保証する。

出力先はこのフォルダの中に作らない。Claude Science では**このフォルダを Read-only で許可**し、
出力は別の専用フォルダ（例 /home/fujimoto/claude-science-agent-out）を Read & write で許可して `--out-dir` で指定させる。
⚠️ ファイルの読み取り専用属性は持ち主が戻せる（エージェントは持ち主と同じ利用者で動く）ので防壁ではない。
   防壁は、サンドボックスがこのフォルダを読み取り専用でつなぐこと（2026-10-21 訂正）。

使い方（WS 上で）:
  python pipeline/build_agent_view.py --dest /home/fujimoto/claude-science-agent-view

⚠️ 作成先は**ホームフォルダの下の、リンクでない本当のフォルダ**にする。Claude Science のフォルダ選択は
   リンクをたどった本当の場所がホームの下（または許可済みフォルダの下）でなければ拒否する
   （「Directory is not under $HOME or a granted root.」。2026-10-21 に /mnt の下で踏んだ）。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "eval"))
from denylist_filter import load_denylist  # noqa: E402  正規化は唯一の実装を使う

COPY_VERBATIM = [
    "pipeline/retrieval_gate.py",
    "pipeline/test_retrieval_gate.py",
    "pipeline/SKILL.md",
    "eval/denylist_filter.py",
    # 2026-10-21 追加：エージェントが 1 報ごとに主張の照合（check）を自分で走らせるため。
    # 検索・取得をする build_L1_corpus.py は**置かない**（取得の手段をエージェントに渡さない）。
    # layer_L1_literature.py の score は母集団ファイルと pandas を要するのでここでは動かない（check だけが動く）
    "pipeline/layer_L1_literature.py",
    "pipeline/jats_text.py",
]
DENYLIST = "eval/denylist_gold_sources.txt"
ALLOWED = set(COPY_VERBATIM) | {DENYLIST, "AGENT_VIEW.json"}


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def strip_comments(text: str) -> str:
    """各行の `#` 以降を削り、空になった行を落とす。識別子の行だけが残る。"""
    out = []
    for line in text.splitlines():
        body = line.split("#", 1)[0].strip()
        if body:
            out.append(body)
    return "\n".join(out) + "\n"


def git_head() -> str:
    try:
        return subprocess.run(["git", "-C", str(REPO), "rev-parse", "HEAD"],
                              capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        return "unknown"


def build(dest: Path, force: bool = False) -> dict:
    out_files = [p for p in (dest / "out").rglob("*") if p.is_file()] if (dest / "out").exists() else []
    if out_files and not force:
        raise SystemExit(
            f"作り直しを中止しました：{dest / 'out'} に出力が {len(out_files)} 件あります（例：{out_files[0].name}）。\n"
            "作り直すと証拠コーパスや遮断ログが消える。退避してから実行するか、消してよいと確認したうえで --force を付ける。")
    if dest.exists():
        # 既存のビューは書き込み不可にしてあるので、権限を戻してから消す
        for root, dirs, files in os.walk(dest):
            os.chmod(root, 0o755)
            for f in files:
                os.chmod(os.path.join(root, f), 0o644)
        shutil.rmtree(dest)

    tmp = Path(tempfile.mkdtemp(prefix=".agent-view-", dir=dest.parent))
    try:
        for rel in COPY_VERBATIM:
            (tmp / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(REPO / rel, tmp / rel)

        src_deny = REPO / DENYLIST
        view_deny = tmp / DENYLIST
        view_deny.write_bytes(strip_comments(src_deny.read_text(encoding="utf-8")).encode("utf-8"))

        # ---- 検証 ----
        a, b = load_denylist(src_deny), load_denylist(view_deny)
        if a != b:
            raise SystemExit(f"検証1 失敗：識別子集合が一致しない（元 {len(a)} / ビュー {len(b)}）")
        if "#" in view_deny.read_text(encoding="utf-8"):
            raise SystemExit("検証2 失敗：遮断リストに注記が残っている")
        for rel in COPY_VERBATIM:
            if sha256(REPO / rel) != sha256(tmp / rel):
                raise SystemExit(f"検証4 失敗：{rel} が repo と一致しない")

        manifest = {
            "built_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "source_repo_head": git_head(),
            "denylist_identifiers": len(b),
            "denylist_identifier_set_equal_to_source": True,
            "denylist_source_sha256": sha256(src_deny),
            "files": {rel: sha256(tmp / rel) for rel in sorted(COPY_VERBATIM + [DENYLIST])},
            "note": "gold_set.csv and every file naming a held-out target are deliberately absent. "
                    "Code and skill files are byte-identical to the repo; the deny-list keeps "
                    "identifier lines only.",
        }
        (tmp / "AGENT_VIEW.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
                                             encoding="utf-8")

        present = {str(p.relative_to(tmp)).replace(os.sep, "/") for p in tmp.rglob("*") if p.is_file()}
        if present != ALLOWED:
            raise SystemExit(f"検証3 失敗：許可リスト外 {sorted(present - ALLOWED)} / 欠落 {sorted(ALLOWED - present)}")

        tmp.rename(dest)
    except BaseException:
        shutil.rmtree(tmp, ignore_errors=True)
        raise

    # 属性も読み取り専用にしておく（誤操作の予防。防壁ではない——防壁は Claude Science の Read-only の許可）
    for root, dirs, files in os.walk(dest):
        for f in files:
            os.chmod(os.path.join(root, f), stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)
    for root, dirs, files in os.walk(dest, topdown=False):
        os.chmod(root, 0o555)
    return manifest


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dest", required=True, help="作成先（既存なら作り直す。out/ に出力があれば中止）")
    ap.add_argument("--force", action="store_true", help="out/ に出力があっても作り直す（出力は消える）")
    a = ap.parse_args()
    dest = Path(a.dest).resolve()
    home = Path.home().resolve()
    if home not in dest.parents:
        print(f"⚠️ 作成先の実体 {dest} はホーム（{home}）の下にありません。"
              "Claude Science のフォルダ選択では許可できない可能性が高い。", file=sys.stderr)
    m = build(dest, force=a.force)
    print(json.dumps(m, ensure_ascii=False, indent=2))
    print("=== AGENT VIEW BUILT ===")


if __name__ == "__main__":
    main()
