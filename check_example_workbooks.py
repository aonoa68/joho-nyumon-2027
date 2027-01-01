#!/usr/bin/env python3
"""作り直した完成見本を、公開済みのものと突き合わせる。

make_example_workbooks.py（openpyxl 版）が、もとの make_example_workbooks.mjs
（`@oai/artifact-tool` 依存で実行できない）と同じものを作れているかを見る。

比べるもの:
  ・シートの構成・範囲・ウィンドウ枠の固定・枠線
  ・すべてのセルの値／数式／表示形式／フォント／塗り／配置
  ・列幅・行の高さ
  ・グラフの種類・表題・系列数・軸の範囲・軸の位置・2セルアンカー
  ・ピボットの定義・キャッシュ・レコードを XML の構造で

使い方:
    python3 make_example_workbooks.py --out /tmp/gen
    python3 check_example_workbooks.py /tmp/gen
    # 違いがあれば終了コード 1
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from zipfile import ZipFile

import openpyxl
from lxml import etree as E

BASE = Path(__file__).resolve().parent
PUBLISHED = BASE / "docs" / "examples"

RE_ANCHOR = re.compile(
    r"<(?:xdr:)?(from|to)>\s*<(?:xdr:)?col>(\d+)</(?:xdr:)?col>"
    r".*?<(?:xdr:)?row>(\d+)</(?:xdr:)?row>", re.S)


# ブック既定のフォント。これと同じフォントは「書式を付けていない」のと同じなので
# 指紋に入れない（公開済みは空セルを作り、openpyxl は作らない、という差が出るため）。
DEFAULT_FONT = ("Helvetica Neue", 11.0, False, None)


def cell_fp(c):
    d = {}
    if c.value is not None:
        d["v"] = c.value
    if c.number_format != "General":
        d["nf"] = c.number_format
    if c.font and (c.font.bold or c.font.name not in (None, "Calibri")):
        font = (c.font.name, c.font.sz, bool(c.font.bold),
                c.font.color.rgb if c.font.color and c.font.color.type == "rgb" else None)
        if font != DEFAULT_FONT:
            d["font"] = font
    if c.fill and c.fill.fgColor and c.fill.fgColor.type == "rgb" \
            and c.fill.fgColor.rgb not in (None, "00000000"):
        d["fill"] = c.fill.fgColor.rgb
    if c.alignment and (c.alignment.wrapText or c.alignment.vertical):
        d["al"] = (c.alignment.vertical, bool(c.alignment.wrapText))
    return d


def sheet_fp(ws):
    cells = {}
    for row in ws.iter_rows():
        for c in row:
            d = cell_fp(c)
            if d:
                cells[c.coordinate] = d
    return {
        "dims": ws.calculate_dimension(),
        "freeze": ws.freeze_panes,
        "gridlines": ws.sheet_view.showGridLines,
        "widths": {k: round(v.width, 2) for k, v in ws.column_dimensions.items() if v.width},
        "heights": {k: v.height for k, v in ws.row_dimensions.items() if v.height},
        "charts": [{
            "type": type(ch).__name__,
            "title": "".join(r.t or "" for p in (ch.title.tx.rich.p if ch.title and ch.title.tx
                                                 and ch.title.tx.rich else []) for r in (p.r or [])),
            "series": len(ch.series),
            "ymin": ch.y_axis.scaling.min, "ymax": ch.y_axis.scaling.max,
            "axpos": (ch.x_axis.axPos, ch.y_axis.axPos),
        } for ch in ws._charts],
        "cells": cells,
    }


def book_fp(path):
    wb = openpyxl.load_workbook(path)
    return {ws.title: sheet_fp(ws) for ws in wb.worksheets}


def anchors(path):
    out = {}
    with ZipFile(path) as z:
        for n in sorted(x for x in z.namelist() if re.search(r"drawings/drawing\d+\.xml$", x)):
            out[n.rsplit("/", 1)[-1]] = RE_ANCHOR.findall(z.read(n).decode("utf-8", "replace"))
    return out


def xml_parts(path, pattern):
    """該当する部品を、名前順に並べて返す。

    グラフは chart1/2/3 と複数あるので、名前でまとめず並び順で対応づける
    （公開済みは xl/drawings/charts/、openpyxl は xl/charts/ に置くため、
    パスそのものでは対応づかない）。
    """
    with ZipFile(path) as z:
        names = sorted(n for n in z.namelist() if re.search(pattern, n) and "rels" not in n)
        return [(n.rsplit("/", 1)[-1], E.fromstring(z.read(n))) for n in names]


def lname(e):
    return E.QName(e).localname


# 片側にしか無くても見た目が変わらない要素。
#   dispBlanksAs … openpyxl は既定の gap を明示する。省略と同義
#   lstStyle     … 空の要素。段落の既定一覧で、中身が無い
#   invertIfNegative … 既定 false。棒の負値反転をしないということ
#   prstDash     … solid（既定）の明示
#   numCache/strCache … 値の控え。Excel はシートから引き直すので見た目は同じ
#   tickLblPos/lblOffset … どちらも既定値の明示／省略
COSMETIC = {"dispBlanksAs", "lstStyle", "invertIfNegative", "prstDash",
            "numCache", "strCache", "tickLblPos", "lblOffset"}
cosmetic_notes: list[str] = []


def meaningful(children):
    """見た目に効かない要素を落とす。塗りも幅も持たない <a:ln> も落とす。"""
    out = []
    for c in children:
        n = lname(c)
        if n in COSMETIC:
            cosmetic_notes.append(n)
            continue
        if n == "numFmt" and c.get("formatCode") == "General":
            cosmetic_notes.append("numFmt=General")
            continue
        if n == "ln" and not c.attrib and all(lname(x) in COSMETIC for x in c):
            cosmetic_notes.append("空のln")
            continue
        out.append(c)
    return out


def cmp_xml(a, b, path="", out=None):
    """参照が持つ属性と構造が生成側にもあるかを見る（余分な既定値は許す）。"""
    out = [] if out is None else out
    if lname(a) != lname(b):
        out.append(f"{path}: 要素名 {lname(a)} vs {lname(b)}")
        return out
    p = f"{path}/{lname(a)}"
    if lname(a) == "numFmt" and a.get("formatCode") == "General":
        cosmetic_notes.append("numFmt=General")
        return out
    for k, v in a.attrib.items():
        key = E.QName(k).localname if "}" in k else k
        if key == "id":
            continue  # 関係IDは振り直される
        got = b.get(k, b.get(key))
        if got != v:
            out.append(f"{p}: 属性 {key} 参照={v} 生成={got}")
    if lname(a) == "tx":
        # 系列名は、公開済みが文字そのもの（c:v）、openpyxl が見出しセルへの
        # 参照（c:strRef の c:f）。Excel はどちらでも同じ文字を表示する。
        cosmetic_notes.append("系列名の持ち方(c:v/c:strRef)")
        return out
    ca, cb = meaningful(list(a)), meaningful(list(b))
    if len(ca) != len(cb):
        out.append(f"{p}: 子要素 {len(ca)}{[lname(x) for x in ca]} vs {len(cb)}{[lname(x) for x in cb]}")
    for i, (x, y) in enumerate(zip(ca, cb)):
        cmp_xml(x, y, f"{p}[{i}]", out)
    return out


def main() -> int:
    gen_dir = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/example_workbooks")
    books = sorted(PUBLISHED.glob("week*-example.xlsx"))
    if not books:
        print(f"公開済みの見本が見つからない: {PUBLISHED}")
        return 1

    bad = 0
    ncell = 0
    for pub in books:
        gen = gen_dir / pub.name
        msgs: list[str] = []
        if not gen.exists():
            print(f"❌ {pub.name}: 生成されていない（{gen}）")
            bad += 1
            continue

        A, B = book_fp(pub), book_fp(gen)
        if list(A) != list(B):
            msgs.append(f"シート構成 {list(A)} vs {list(B)}")
        for name in A:
            if name not in B:
                continue
            a, b = A[name], B[name]
            for key in ("dims", "freeze", "gridlines", "widths", "heights", "charts"):
                if a[key] != b[key]:
                    msgs.append(f"[{name}] {key}: {a[key]} vs {b[key]}")
            keys = set(a["cells"]) | set(b["cells"])
            ncell += len(keys)
            diff = sorted(k for k in keys if a["cells"].get(k) != b["cells"].get(k))
            if diff:
                msgs.append(f"[{name}] セル差分 {len(diff)}/{len(keys)}: {', '.join(diff[:5])}")
                k = diff[0]
                msgs.append(f"    例 {k} 参照={a['cells'].get(k)} 生成={b['cells'].get(k)}")

        if anchors(pub) != anchors(gen):
            msgs.append(f"グラフのアンカー {anchors(pub)} vs {anchors(gen)}")

        for pattern, label in ((r"charts/chart\d+\.xml$", "グラフ"), (r"pivot", "ピボット")):
            pa, pb = xml_parts(pub, pattern), xml_parts(gen, pattern)
            if len(pa) != len(pb):
                msgs.append(f"{label}の部品数 {[n for n, _ in pa]} vs {[n for n, _ in pb]}")
            for (na, xa), (nb, xb) in zip(pa, pb):
                for d in cmp_xml(xa, xb)[:8]:
                    msgs.append(f"{label} {na}: {d}")

        print(("✅ " if not msgs else "❌ ") + pub.name)
        for m in msgs:
            print("     " + m)
        bad += bool(msgs)

    print("-" * 60)
    print(f"  {len(books)} 冊中 {len(books) - bad} 冊が公開済みと一致（比べたセル {ncell:,}）")
    if cosmetic_notes:
        from collections import Counter
        kinds = ", ".join(f"{k}×{v}" for k, v in sorted(Counter(cosmetic_notes).items()))
        print(f"  ⚠️  見た目に効かない差（既定値の明示・空要素）は無視した: {kinds}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
