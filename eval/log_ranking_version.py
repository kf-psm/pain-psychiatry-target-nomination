#!/usr/bin/env python
"""
log_ranking_version.py — ランキングの版ログ（内部ドラフト §10-1-1・OSF 下書き §4-2-1 選択 A）

┌─ なぜ要るか ─────────────────────────────────────────────────┐
│ 凍結する版を自由に選べると、「いちばん良く見えた版」を凍結できてしまう。      │
│ そこで、主解析ランキング（out/pipeline_ranking.csv）を作るたびに、例外なく     │
│ 1 版 1 行の記録を残し、凍結日には「凍結日以前に作られた最大の版番号」を        │
│ 機械的に凍結する。**記録するかどうかを結果を見て決めない**ため、記録は          │
│ pipeline/combine_layers.py がランキングを書いた直後に自動で行う。              │
└──────────────────────────────────────────────────────────┘

記録（out/ranking_versions.jsonl。1 版 1 行の JSON・LF）の項目（内部 §10-1-1 の必須フィールド）:
  version        連番（1 から）
  created_at     作成時刻（ISO 8601・UTC）
  sha256         ランキング CSV の SHA-256
  n_rows         データ行数（見出し行を除く）
  layers_enabled 有効だった層（ファイルが存在した層）
  layer_weights  主解析の weight（分数の文字列）
  code_commit    パイプライン側リポジトリのコミット（作業ツリーに未コミットの変更があれば末尾に +dirty）
  config_diff    直前の版との構成の差分（機械生成。{項目: [前, 後]}。初版は {}）
  config         この版の構成（層ファイルの SHA-256・母集団の SHA-256 など）
  notes          自由記述（任意）

このスクリプトは**ランキングの中身（遺伝子名・点数）を記録も表示もしない**。SHA-256 と行数だけを扱う。
gold_set.csv は開かない。

使い方:
  python eval/log_ranking_version.py show --log out/ranking_versions.jsonl
  python eval/log_ranking_version.py freeze-target --log out/ranking_versions.jsonl \\
      --until 2026-11-14T23:59:59+09:00 --ranking out/pipeline_ranking.csv
      （凍結日以前の最大の版を示し、現物のランキングの SHA-256 がその版と一致するかを確かめる）
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SCRIPT_VERSION = "log_ranking_version/1.0"
LOG_NAME = "ranking_versions.jsonl"
REPO_ROOT = Path(__file__).resolve().parent.parent


def _sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _n_rows(p: Path) -> int:
    with open(p, "rb") as f:
        n = sum(1 for ln in f if ln.strip())
    return max(0, n - 1)


def code_commit(repo: Path = REPO_ROOT) -> str:
    try:
        head = subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"],
                              capture_output=True, text=True, check=True).stdout.strip()
        dirty = subprocess.run(["git", "-C", str(repo), "status", "--porcelain"],
                               capture_output=True, text=True, check=True).stdout.strip()
        return head + ("+dirty" if dirty else "")
    except Exception:
        return "unknown"


def read_log(log_path: Path) -> list[dict]:
    if not log_path.exists():
        return []
    recs = [json.loads(ln) for ln in log_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    for i, r in enumerate(recs, 1):
        if r.get("version") != i:
            raise SystemExit(f"版ログの版番号が連番になっていません（{i} 行目が version={r.get('version')}）: {log_path}")
    return recs


def _diff(prev: dict, cur: dict) -> dict[str, list[Any]]:
    keys = sorted(set(prev) | set(cur))
    return {k: [prev.get(k), cur.get(k)] for k in keys if prev.get(k) != cur.get(k)}


def log_version(ranking_path: Path | str, log_path: Path | str, layers_enabled: list[str],
                layer_weights: dict[str, str], config: dict[str, Any], notes: str = "") -> dict:
    """ランキング 1 版を版ログに追記し、その記録を返す。"""
    ranking_path, log_path = Path(ranking_path), Path(log_path)
    recs = read_log(log_path)
    prev_config = recs[-1]["config"] if recs else None
    rec = {
        "version": len(recs) + 1,
        "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "sha256": _sha256(ranking_path),
        "n_rows": _n_rows(ranking_path),
        "layers_enabled": list(layers_enabled),
        "layer_weights": dict(layer_weights),
        "code_commit": code_commit(),
        "config_diff": {} if prev_config is None else _diff(prev_config, config),
        "config": config,
        "notes": notes,
        "logger": SCRIPT_VERSION,
    }
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with open(log_path, "ab") as f:
        f.write((json.dumps(rec, ensure_ascii=False, sort_keys=False) + "\n").encode("utf-8"))
    return rec


def freeze_target(log_path: Path | str, until: str) -> dict:
    """created_at が until 以前の記録のうち、版番号が最大のもの。"""
    t = datetime.fromisoformat(until)
    if t.tzinfo is None:
        raise SystemExit("--until にはタイムゾーン付きの時刻を渡してください（例 2026-11-14T23:59:59+09:00）")
    cand = [r for r in read_log(Path(log_path)) if datetime.fromisoformat(r["created_at"]) <= t]
    if not cand:
        raise SystemExit(f"{until} 以前に作られた版がありません")
    return max(cand, key=lambda r: r["version"])


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("show", help="版の一覧（中身は表示しない）")
    s.add_argument("--log", default=f"out/{LOG_NAME}")
    f = sub.add_parser("freeze-target", help="凍結日以前の最大の版を示し、現物と照合する")
    f.add_argument("--log", default=f"out/{LOG_NAME}")
    f.add_argument("--until", required=True)
    f.add_argument("--ranking", default=None, help="照合する現物のランキング CSV")
    a = ap.parse_args(argv)
    if a.cmd == "show":
        for r in read_log(Path(a.log)):
            print(f"v{r['version']:>3}  {r['created_at']}  {r['sha256'][:16]}…  rows={r['n_rows']}  "
                  f"layers={','.join(r['layers_enabled'])}  commit={r['code_commit'][:12]}  "
                  f"changed={sorted(r['config_diff'])}")
        return 0
    rec = freeze_target(a.log, a.until)
    out = {"freeze_version": rec["version"], "created_at": rec["created_at"], "sha256": rec["sha256"]}
    rc = 0
    if a.ranking:
        actual = _sha256(Path(a.ranking))
        out["ranking_sha256"] = actual
        out["matches"] = actual == rec["sha256"]
        rc = 0 if out["matches"] else 3
    print(json.dumps(out, ensure_ascii=False, indent=2))
    if rc:
        print("✗ 現物のランキングが凍結すべき版と一致しません（逸脱として記録する）", file=sys.stderr)
    return rc


if __name__ == "__main__":
    sys.exit(main())
