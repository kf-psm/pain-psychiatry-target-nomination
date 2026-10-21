#!/usr/bin/env python
"""
jats_text.py — 全文 XML（JATS）から本文テキストを作る（文献層の唯一の実装）

build_L1_corpus.py（取得時に本文テキストを作る）と layer_L1_literature.py（照合時に XML から
作り直して、保存した本文テキストが書き換えられていないかを確かめる）の両方がこれを使う。
**本文の作り方を 2 か所に書かない**（片方だけ変わると、照合が必ず失敗するか、黙って通る）。

エージェント用フォルダにはこのファイルだけを置き、検索・取得をする build_L1_corpus.py は置かない
（エージェントに取得の手段を渡さない）。標準ライブラリだけで動く。
"""
from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from typing import Any

try:                                    # 外部実体・実体の展開を禁じたパーサがあれば使う
    from defusedxml.ElementTree import fromstring as _safe_fromstring
except ImportError:                     # 無ければ標準のパーサ。実体宣言を含む XML は拒否する
    _safe_fromstring = None

RENDERER_VERSION = "jats_text/1.0"


_SKIP_TAGS = {"ref-list", "ack", "fn-group", "notes", "glossary"}


def _local(tag: Any) -> str:
    return tag.rsplit("}", 1)[-1] if isinstance(tag, str) else ""


def _text(el: ET.Element) -> str:
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip()


def jats_to_text(xml_bytes: bytes) -> str:
    """JATS XML から本文テキストを作る。

    - 題名・抄録・本文（節の見出しは `## `）・図表の説明・表の中身・付録を含める
    - 参考文献リスト・謝辞・脚注は含めない（一次データではないため）
    - 斜体（`<italic>`）などの書式要素の中の文字はそのまま残る（試走で PMC の本文テキストから
      斜体の遺伝子記号が抜け落ちたのはこの点。XML なら抜けない）
    """
    if _safe_fromstring is not None:
        root = _safe_fromstring(xml_bytes)
    else:
        if b"<!ENTITY" in xml_bytes:
            raise ValueError("実体宣言（<!ENTITY）を含む XML は読みません（安全のため）")
        root = ET.fromstring(xml_bytes)
    out: list[str] = []

    title = root.find(".//{*}article-meta/{*}title-group/{*}article-title")
    if title is None:
        title = root.find(".//{*}article-title")
    if title is not None:
        out.append("# " + _text(title))

    for ab in root.findall(".//{*}article-meta/{*}abstract"):
        out.append("## Abstract")
        _walk(ab, out, level=2)

    body = root.find(".//{*}body")
    if body is not None:
        _walk(body, out, level=1)
    for fg in root.findall(".//{*}floats-group"):
        _walk(fg, out, level=1)
    back = root.find(".//{*}back")
    if back is not None:
        for child in back:
            if _local(child.tag) not in _SKIP_TAGS:
                _walk(child, out, level=1)
    return "\n".join(x for x in out if x.strip()) + "\n"


def _walk(el: ET.Element, out: list[str], level: int) -> None:
    for child in el:
        t = _local(child.tag)
        if t in _SKIP_TAGS:
            continue
        if t == "sec" or t == "app":
            ttl = child.find("{*}title")
            if ttl is not None and _text(ttl):
                out.append("#" * min(level + 1, 6) + " " + _text(ttl))
            _walk(child, out, level + 1)
        elif t == "title":
            continue                      # 見出しは sec の処理で出した
        elif t == "p":
            out.append(_text(child))
        elif t in ("fig", "table-wrap"):
            lab = child.find("{*}label")
            cap = child.find("{*}caption")
            head = "[" + (_text(lab) if lab is not None else t) + "]"
            out.append(head + (" " + _text(cap) if cap is not None else ""))
            for tr in child.iter():
                if _local(tr.tag) == "tr":
                    cells = [_text(c) for c in tr if _local(c.tag) in ("td", "th")]
                    if any(cells):
                        out.append(" | ".join(cells))
            for fn in child.iter():
                if _local(fn.tag) == "table-wrap-foot":
                    out.append(_text(fn))
        elif t in ("list", "boxed-text", "disp-quote", "statement", "def-list"):
            _walk(child, out, level)
        elif t in ("list-item", "def-item"):
            _walk(child, out, level)
        elif t == "supplementary-material":
            cap = child.find("{*}caption")
            if cap is not None:
                out.append("[Supplementary] " + _text(cap))
        else:
            if len(child):
                _walk(child, out, level)
