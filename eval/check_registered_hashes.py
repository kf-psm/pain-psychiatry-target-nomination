#!/usr/bin/env python
"""
check_registered_hashes.py — repo のコード・記録ファイルの SHA-256 が、登録文に載っているかを照合する（登録当日の機械的検査）

  対象：git で管理している pipeline/・eval/・env/ のファイルと、preregistration/ の表・記録（.tsv / .jsonl）
  除外：eval/gold_set.csv（指紋の再計算は登録手順の別の段で 1 回だけ行う＝§0 #4）、README などの説明文、__pycache__
  判定：各ファイルの現在の SHA-256（64 桁）が、登録文のどこかに 1 回以上現れること。
        現れないファイルは「登録文に載っていない」か「登録後に中身が変わった」のどちらかなので、終了コード 1 で止める。

使い方:
  python eval/check_registered_hashes.py --draft preregistration/osf_registration_draft_ja.md
  python eval/check_registered_hashes.py --draft <清書した登録文.md>     # 清書の後にもう一度
gold_set.csv は開かない。
"""
from __future__ import annotations

import argparse
import hashlib
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKIP_NAMES = {"gold_set.csv", "README.md", ".gitkeep"}
INCLUDE_PREFIXES = ("pipeline/", "eval/", "env/")
PREREG_EXT = (".tsv", ".jsonl")


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def tracked_files(repo: Path) -> list[str]:
    out = subprocess.run(["git", "-C", str(repo), "ls-files"], capture_output=True, text=True, check=True).stdout
    files = []
    for f in out.splitlines():
        name = f.rsplit("/", 1)[-1]
        if name in SKIP_NAMES or "__pycache__" in f:
            continue
        if f.startswith(INCLUDE_PREFIXES) or (f.startswith("preregistration/") and f.endswith(PREREG_EXT)):
            files.append(f)
    return sorted(files)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--draft", type=Path, required=True, help="照合する登録文（Markdown）")
    ap.add_argument("--repo", type=Path, default=REPO)
    a = ap.parse_args(argv)
    text = a.draft.read_text(encoding="utf-8")
    missing, ok = [], 0
    for f in tracked_files(a.repo):
        h = sha256(a.repo / f)
        if h in text:
            ok += 1
        else:
            missing.append((f, h))
    print(f"照合したファイル {ok + len(missing)} 件：登録文に載っている {ok} 件／載っていない {len(missing)} 件")
    for f, h in missing:
        print(f"  ✗ {f}  {h}")
    print("=== DONE ===")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
