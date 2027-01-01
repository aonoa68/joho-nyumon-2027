#!/usr/bin/env python3
"""完成見本の Excel ブック（docs/examples/weekNN-example.xlsx）を作り直す。

もとは make_example_workbooks.mjs（Node）だったが、`@oai/artifact-tool` という
npm に存在しないパッケージ（404）に依存していて、手元では作り直せなかった。
同じ仕様を openpyxl で書き直したのがこれ。元ネタは mjs と同じ
example_workbooks.json・example_content.json で、出力も同じ9冊。

使い方:
    python3 make_example_workbooks.py                 # /tmp に出して比べる用
    python3 make_example_workbooks.py --out DIR       # 出力先を指定
    python3 make_example_workbooks.py --out DIR 11    # 第11回だけ

🔴 出力を docs/examples/ に上書きする前に、Excel で開いて壊れていないことを
確かめること。公開前の台帳.md の xlsx-regen の行を参照。
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from lxml import etree as ET

from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.chart.axis import ChartLines
from openpyxl.chart.data_source import AxDataSource, StrRef
from openpyxl.chart.shapes import GraphicalProperties
from openpyxl.chart.text import RichText
from openpyxl.drawing.text import (CharacterProperties, Paragraph, ParagraphProperties,
                                   RichTextProperties)
from openpyxl.drawing.line import LineProperties
from openpyxl.drawing.spreadsheet_drawing import AnchorMarker, TwoCellAnchor
from openpyxl.pivot.cache import CacheDefinition, CacheSource, CacheField, SharedItems, WorksheetSource
from openpyxl.pivot.fields import Index, Number, Text
from openpyxl.pivot.record import Record, RecordList
from openpyxl.pivot.table import (DataField, FieldItem, Index as ItemIndex, Location,
                                  PivotField, PivotTableStyle, RowColField, RowColItem,
                                  TableDefinition)
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import column_index_from_string, get_column_letter
from openpyxl.utils.cell import coordinate_from_string

BASE = Path(__file__).resolve().parent
FONT = "Helvetica Neue"
# セルの色は ARGB。6桁で渡すと openpyxl が alpha 00 を補い、参照と食い違う。
HEAD_FILL = "FFE8EFF3"
HEAD_COLOR = "FF233B50"
TITLE_SZ = 900          # 表題は9pt（公開済みの見本の実値。mjs の 12 とは違う）
AX_PRIMARY = (48650112, 48672768)     # 主軸（カテゴリ, 値）
AX_SECONDARY = (48650113, 48672769)   # 第2軸
# DrawingML（グラフ）の色は RGB 6桁
LINE_RGB = "233B50"
BAR_RGB = "336B87"

# mjs と同じ、回ごとの上書き指定
NUMBER_FORMATS = {
    ("10", "加工"): [("F2:F11", "0.00")],
    ("12", "集計"): [("F2:G6", "0.0%"), ("J2:L3", "0.0%")],
    ("13", "分類"): [("M2:M7", "0.0%")],
}
COL_WIDTHS = {
    ("1", "比較表"): {"A": 38, "B": 25, "C": 18, "D": 20, "E": 16, "F": 40},
    ("10", "加工"): {"I": 20},
    ("13", "分類"): {"N": 25},
}
WRAP_ROWS = {  # (範囲, 行の高さ)
    ("1", "比較表"): [("A1:F4", 32), ("B6:B8", 40)],
}


def cells_in(sheet, ref: str):
    for row in sheet[ref]:
        for c in row:
            yield c


def anchor(from_cell: str, to_cell: str) -> TwoCellAnchor:
    """mjs の setPosition(['D2','J14']) と同じ2セルアンカーを作る。

    アンカーの座標は0始まり。to 側は「そのセルまで覆う」ので1つ先を指す
    （D2〜J14 なら from=(3,1)、to=(10,14)）。
    """
    def marker(ref, inclusive=False):
        col, row = coordinate_from_string(ref)
        j = column_index_from_string(col) - 1
        i = row - 1
        return AnchorMarker(col=j + 1 if inclusive else j, row=i + 1 if inclusive else i)
    return TwoCellAnchor(editAs="oneCell", _from=marker(from_cell),
                         to=marker(to_cell, inclusive=True))


def style_sheet(ws, rows: list[list], spec_key: tuple[str, str]) -> None:
    n = max(len(r) for r in rows)
    last = ws.max_row

    for c in cells_in(ws, f"A1:{get_column_letter(ws.max_column)}{last}"):
        c.font = Font(name=FONT, size=10)
        c.alignment = Alignment(vertical="center")
    for c in cells_in(ws, f"A1:{get_column_letter(n)}1"):
        c.font = Font(name=FONT, size=10, bold=True, color=HEAD_COLOR)
        c.fill = PatternFill("solid", fgColor=HEAD_FILL)
        c.alignment = Alignment(vertical="center")

    for j in range(n):
        width = max(len(str(r[j])) if j < len(r) and r[j] is not None else 0 for r in rows)
        letter = get_column_letter(j + 1)
        ws.column_dimensions[letter].width = min(52, max(16, width * 1.5 + 3))
        if width > 24:
            # 折り返すのは仕様の行数ぶんだけ。extra や数式で下に伸びた行は含めない。
            for c in cells_in(ws, f"{letter}2:{letter}{max(2, len(rows))}"):
                c.alignment = Alignment(vertical=c.alignment.vertical, wrapText=True)

    for letter, width in COL_WIDTHS.get(spec_key, {}).items():
        ws.column_dimensions[letter].width = width
    for ref, height in WRAP_ROWS.get(spec_key, []):
        for c in cells_in(ws, ref):
            c.alignment = Alignment(vertical="center", wrapText=True)
        first, lastrow = ref.split(":")
        for r in range(coordinate_from_string(first)[1], coordinate_from_string(lastrow)[1] + 1):
            ws.row_dimensions[r].height = height
    for ref, fmt in NUMBER_FORMATS.get(spec_key, []):
        for c in cells_in(ws, ref):
            c.number_format = fmt

    ws.freeze_panes = "A2"
    ws.sheet_view.showGridLines = True


def set_title(chart, text: str) -> None:
    """表題と、その文字サイズ（公開済みの見本と同じ 9pt）を付ける。"""
    chart.title = text
    chart.title.overlay = False
    for para in chart.title.tx.rich.p:
        for run in (para.r or []):
            run.rPr = CharacterProperties(sz=TITLE_SZ)
    chart.title.txPr = RichText(
        bodyPr=RichTextProperties(anchorCtr=True),
        p=[Paragraph(pPr=ParagraphProperties(defRPr=CharacterProperties(sz=TITLE_SZ)), r=[])])


def gridlines() -> ChartLines:
    """目盛線（公開済みの見本と同じ、細い灰色の破線）。"""
    g = ChartLines()
    g.spPr = GraphicalProperties()
    g.spPr.line = LineProperties(w=9525, prstDash="dash")
    g.spPr.line.solidFill = "CCCCCC"
    return g


def text_categories(chart, ws, nrow: int) -> None:
    """カテゴリが文字のときは strRef で指す（openpyxl の既定は numRef）。"""
    ref = str(Reference(ws, min_col=1, min_row=2, max_row=nrow))
    for s in chart.series:
        s.cat = AxDataSource(strRef=StrRef(f=ref))


def set_axis_ids(chart, ids) -> None:
    chart.x_axis.axId, chart.y_axis.axId = ids
    chart.x_axis.crossAx, chart.y_axis.crossAx = ids[1], ids[0]


def add_charts(ws, sheet_spec: dict) -> None:
    rows = sheet_spec["rows"]
    nrow, ncol = len(rows), max(len(r) for r in rows)
    for spec in sheet_spec.get("charts", []):
        if spec["type"] == "combo":
            # 1列目=カテゴリ、2列目=折れ線（主軸）、3列目=棒（第2軸・右）
            line = LineChart()
            line.add_data(Reference(ws, min_col=2, min_row=1, max_row=nrow), titles_from_data=True)
            line.set_categories(Reference(ws, min_col=1, min_row=2, max_row=nrow))
            text_categories(line, ws, nrow)
            line.y_axis.scaling.min, line.y_axis.scaling.max = 0, 100
            set_axis_ids(line, AX_PRIMARY)
            line.y_axis.axPos, line.x_axis.axPos = "l", "b"
            line.y_axis.delete = line.x_axis.delete = False
            line.y_axis.majorGridlines = gridlines()   # 主軸だけ目盛線あり
            line.y_axis.crossBetween = "between"
            line.x_axis.majorGridlines = None
            bar = BarChart()
            bar.type, bar.grouping = "col", "clustered"
            bar.add_data(Reference(ws, min_col=3, min_row=1, max_row=nrow), titles_from_data=True)
            set_axis_ids(bar, AX_SECONDARY)
            bar.y_axis.scaling.min, bar.y_axis.scaling.max = 0, 25
            bar.y_axis.crosses = "max"
            bar.y_axis.axPos, bar.x_axis.axPos = "r", "b"
            bar.y_axis.delete = False
            bar.varyColors = False
            bar.gapWidth = None
            bar.y_axis.crossBetween = "between"
            bar.set_categories(Reference(ws, min_col=1, min_row=2, max_row=nrow))
            text_categories(bar, ws, nrow)
            bar.x_axis.delete = True          # 第2軸側のカテゴリ軸は出さない
            bar.y_axis.majorGridlines = None
            bar.x_axis.majorGridlines = None
            # += は相手のグラフを束ねるだけで series は合流しないので、
            # 系列の色はそれぞれのグラフに対して先に付ける。
            # 参照は <c:marker> を持たない＝描画側の既定（印あり）になる。
            # openpyxl は symbol=none を書いてしまうので消す。
            line.series[0].marker = None
            line.series[0].graphicalProperties.line.solidFill = LINE_RGB
            line.series[0].graphicalProperties.line.width = 25400
            bar.series[0].graphicalProperties.solidFill = BAR_RGB
            chart = line
            chart += bar
            chart.legend.position = "b"      # 凡例は下（公開済みの見本と同じ）
            chart.legend.overlay = False
        else:
            chart = BarChart()
            chart.type, chart.grouping = "col", "clustered"
            chart.add_data(Reference(ws, min_col=2, min_row=1, max_col=ncol, max_row=nrow),
                           titles_from_data=True)
            chart.set_categories(Reference(ws, min_col=1, min_row=2, max_row=nrow))
            chart.y_axis.scaling.min, chart.y_axis.scaling.max = spec["min"], spec["max"]
            chart.y_axis.numFmt = "0.0"
            set_axis_ids(chart, AX_PRIMARY)
            chart.y_axis.axPos, chart.x_axis.axPos = "l", "b"
            chart.gapWidth = None
            chart.y_axis.delete = chart.x_axis.delete = False
            chart.y_axis.majorGridlines = gridlines()
            chart.x_axis.majorGridlines = gridlines()
            chart.y_axis.crossBetween = "between"
            chart.legend = None
            text_categories(chart, ws, nrow)
            for s in chart.series:
                s.graphicalProperties.solidFill = BAR_RGB
        set_title(chart, spec["title"])
        chart.varyColors = False
        chart.roundedCorners = False
        chart.graphical_properties = GraphicalProperties()
        chart.graphical_properties.line = LineProperties(w=9525, prstDash="solid")
        chart.graphical_properties.line.solidFill = "D9D9D9"
        chart.anchor = anchor(*spec["pos"])
        ws._charts.append(chart)


def add_pivot(wb, spec: dict, data_sheet_name: str = "原データ") -> None:
    """Titanic の原データから、キャッシュごとピボットを組み立てる。

    openpyxl はピボットを「作る」API を持たないが、定義クラスは公開されている
    ので、共有アイテム・レコード・レイアウトを自分で計算して組み立てられる。
    """
    rows = next(s["rows"] for s in spec["sheets"] if s["name"] == data_sheet_name)
    head, body = rows[0], rows[1:]
    cols = list(zip(*body))

    row_field, col_field_idx = 0, [1, 3]   # 行=Class、列=Sex と Survived
    data_field_idx = len(head) - 1         # 値=Freq
    axis_fields = [row_field] + col_field_idx

    # 共有アイテムは行・列に使う列だけに付ける。使わない列（Age）は
    # レコードに文字列をそのまま持たせる（参照の作りと同じ）。
    shared: dict[int, list[str]] = {
        j: list(dict.fromkeys(cols[j])) for j in axis_fields
    }

    cache_fields = []
    for j, name in enumerate(head):
        if j in shared:
            items = SharedItems(_fields=[Text(v=v) for v in shared[j]], count=len(shared[j]),
                                containsSemiMixedTypes=True, containsNonDate=True,
                                containsDate=False, containsString=True, containsBlank=False,
                                containsMixedTypes=False, containsNumber=False, longText=False)
        elif all(isinstance(x, str) for x in cols[j]):
            items = SharedItems(containsSemiMixedTypes=True, containsNonDate=True,
                                containsDate=False, containsString=True, containsBlank=False,
                                containsMixedTypes=False, containsNumber=False, longText=False)
        else:
            items = SharedItems(containsSemiMixedTypes=False, containsNonDate=True,
                                containsDate=False, containsString=False, containsBlank=False,
                                containsMixedTypes=False, containsNumber=True, longText=False,
                                containsInteger=all(float(x).is_integer() for x in cols[j]),
                                minValue=min(cols[j]), maxValue=max(cols[j]))
        cache_fields.append(CacheField(name=name, numFmtId=0, sharedItems=items))

    records = RecordList(
        r=[Record(_fields=[
            Index(v=shared[j].index(v)) if j in shared
            else (Text(v=v) if isinstance(v, str) else Number(v=v))
            for j, v in enumerate(r)]) for r in body],
        count=len(body),
    )
    cache = CacheDefinition(
        cacheSource=CacheSource(type="worksheet",
                                worksheetSource=WorksheetSource(
                                    ref=f"A1:{get_column_letter(len(head))}{len(rows)}",
                                    sheet=data_sheet_name)),
        cacheFields=cache_fields, recordCount=len(body),
        createdVersion=5, refreshedVersion=8, minRefreshableVersion=3,
        invalid=False, saveData=True, refreshOnLoad=False, enableRefresh=True,
    )
    cache.records = records

    def order(j):
        """Excel と同じく、共有アイテムを昇順に並べたときの添字。"""
        return sorted(range(len(shared[j])), key=lambda i: shared[j][i])

    pivot_fields = []
    for j, name in enumerate(head):
        axis = "axisRow" if j == row_field else ("axisCol" if j in col_field_idx else None)
        items = []
        if axis:
            items = [FieldItem(x=i) for i in order(j)] + [FieldItem(t="default")]
        pivot_fields.append(PivotField(
            name=name, axis=axis, dataField=(j == data_field_idx),
            compact=False, outline=False, subtotalTop=True, showAll=False, items=items,
        ))

    # rowItems / colItems の x は、共有アイテムの添字ではなく
    # pivotField の items の並びのほうの位置を指す。
    n_row = len(shared[row_field])
    n_a, n_b = (len(shared[j]) for j in col_field_idx)

    row_items = [RowColItem(t="data", r=0, x=[ItemIndex(v=i)]) for i in range(n_row)]
    row_items.append(RowColItem(t="grand", r=0, x=[ItemIndex(v=0)]))

    # 列は Sex → Survived の入れ子。各 Sex の小計と、全体の総計が付く。
    col_items = []
    for a in range(n_a):
        for b in range(n_b):
            col_items.append(RowColItem(t="data", r=0, x=[ItemIndex(v=a), ItemIndex(v=b)]))
        col_items.append(RowColItem(t="default", r=0, x=[ItemIndex(v=a)]))
    col_items.append(RowColItem(t="grand", r=0, x=[ItemIndex(v=0)]))

    ncols = 1 + len(col_items)
    nrows = 3 + len(row_items)
    table = TableDefinition(
        name="TitanicExample", cacheId=1, dataOnRows=False, dataCaption="Values",
        updatedVersion=8, minRefreshableVersion=3, showDrill=True,
        rowGrandTotals=True, colGrandTotals=True, createdVersion=5,
        compact=False, outline=False, outlineData=False, compactData=False,
        location=Location(ref=f"A1:{get_column_letter(ncols)}{nrows}",
                          firstHeaderRow=1, firstDataRow=3, firstDataCol=1),
        pivotFields=pivot_fields,
        rowFields=[RowColField(x=row_field)], rowItems=row_items,
        colFields=[RowColField(x=j) for j in col_field_idx], colItems=col_items,
        dataFields=[DataField(name="人数の合計", fld=data_field_idx, subtotal="sum")],
        pivotTableStyleInfo=PivotTableStyle(showRowHeaders=True, showColHeaders=True,
                                            showRowStripes=False, showColStripes=False,
                                            showLastColumn=False),
    )
    table.cache = cache
    layout = {
        "data_name": "人数の合計",
        "row_name": head[row_field], "row_labels": [shared[row_field][i] for i in order(row_field)],
        "a_name": head[col_field_idx[0]], "a_labels": [shared[col_field_idx[0]][i] for i in order(col_field_idx[0])],
        "b_name": head[col_field_idx[1]], "b_labels": [shared[col_field_idx[1]][i] for i in order(col_field_idx[1])],
        "sums": _group_sums(head, body, row_field, col_field_idx, data_field_idx),
    }
    return table, layout


def _group_sums(head, body, row_field, col_field_idx, data_field_idx):
    """(行ラベル, 列ラベルA, 列ラベルB) ごとに値を足す（Age のような他の列は畳む）。"""
    sums: dict[tuple[str, str, str], float] = {}
    for r in body:
        key = (r[row_field], r[col_field_idx[0]], r[col_field_idx[1]])
        sums[key] = sums.get(key, 0) + r[data_field_idx]
    return sums


def write_pivot_cells(ws, L: dict) -> None:
    """ピボットの集計結果を、Excel が書くのと同じ並びでセルにも書く。

    Excel は開いたときに定義から描き直すが、キャッシュされた値がセルに無いと
    ほかのビューアでは空に見える。公開済みの見本も値を持っているので揃える。
    """
    b_n = len(L["b_labels"])
    block = b_n + 1

    def put(row, col, value):
        c = ws.cell(row=row, column=col, value=value)
        c.font = Font(name=FONT, size=11)

    put(1, 1, L["data_name"])
    put(1, 2, L["a_name"])
    put(1, 3, L["b_name"])
    put(3, 1, L["row_name"])
    for k, a in enumerate(L["a_labels"]):
        put(2, 2 + k * block, a)
        put(2, 2 + k * block + b_n, f"{a} Total")
        for m, b in enumerate(L["b_labels"]):
            put(3, 2 + k * block + m, b)
    last_col = 2 + len(L["a_labels"]) * block
    put(2, last_col, "Grand Total")

    col_total = {}
    for r, lab in enumerate(L["row_labels"]):
        row = 4 + r
        put(row, 1, lab)
        grand = 0
        for k, a in enumerate(L["a_labels"]):
            sub = 0
            for m, b in enumerate(L["b_labels"]):
                v = L["sums"].get((lab, a, b), 0)
                col = 2 + k * block + m
                put(row, col, v)
                col_total[col] = col_total.get(col, 0) + v
                sub += v
            col = 2 + k * block + b_n
            put(row, col, sub)
            col_total[col] = col_total.get(col, 0) + sub
            grand += sub
        put(row, last_col, grand)
        col_total[last_col] = col_total.get(last_col, 0) + grand

    row = 4 + len(L["row_labels"])
    put(row, 1, "Grand Total")
    for col, v in sorted(col_total.items()):
        put(row, col, v)


def build(i: str, spec: dict, content: dict, out: Path) -> Path:
    wb = Workbook()
    wb.remove(wb.active)
    # ブック全体の既定フォント（mjs の defaultFont に当たる）。
    # 書式を付けていないセル（出典シート・ピボットの余白）もこれで表示される。
    wb._named_styles["Normal"].font = Font(name=FONT, size=11)
    for s in spec["sheets"]:
        ws = wb.create_sheet(s["name"])
        rows = s["rows"]
        n = max(len(r) for r in rows)
        for r in rows:
            ws.append(list(r) + [None] * (n - len(r)))
        for cell, val in (s.get("extra") or {}).items():
            ws[cell] = val
        for cell, f in (s.get("formulas") or {}).items():
            ws[cell] = f
        style_sheet(ws, rows, (i, s["name"]))
        add_charts(ws, s)

    if spec.get("pivot"):
        ws = wb.create_sheet("ピボットテーブル")
        table, layout = add_pivot(wb, spec)
        ws.add_pivot(table)
        write_pivot_cells(ws, layout)

    src = wb.create_sheet("出典・確認")
    src["A1"], src["B1"] = "出典", "URL"
    for k, (title, url) in enumerate(content[i]["sources"], start=2):
        src[f"A{k}"], src[f"B{k}"] = title, url
    row = len(content[i]["sources"]) + 3
    src[f"A{row}"] = "使用条件"
    src[f"B{row}"] = "別題材の教材用見本。提出は自分のデータで行う。"
    src.column_dimensions["A"].width = 30
    src.column_dimensions["B"].width = 65
    for c in cells_in(src, f"A1:B{row}"):
        c.font = Font(name=FONT, size=11)
    for c in cells_in(src, "A1:B1"):
        c.fill = PatternFill("solid", fgColor=HEAD_FILL)
    src["B1"].alignment = Alignment(wrapText=True)

    path = out / f"week{i.zfill(2)}-example.xlsx"
    wb.save(path)
    add_chart_lang(path)
    return path


def add_chart_lang(path: Path, lang: str = "en-US") -> None:
    """グラフに <c:lang> を足す。

    openpyxl は chartSpace に lang を書かない（API が無い）。公開済みの見本は
    lang="en-US" を持っているので、保存後に入れて揃える。表示言語のヒントで
    あり、グラフの見た目は変わらない。
    """
    ns = "http://schemas.openxmlformats.org/drawingml/2006/chart"
    with ZipFile(path) as z:
        files = {n: z.read(n) for n in z.namelist()}
    charts = [n for n in files if re.search(r"charts/chart\d+\.xml$", n)]
    if not charts:
        return
    for n in charts:
        root = ET.fromstring(files[n])
        if root.find("{%s}lang" % ns) is None:
            el = ET.Element("{%s}lang" % ns)
            el.set("val", lang)
            root.insert(0, el)
        files[n] = ET.tostring(root, encoding="UTF-8", xml_declaration=True)
    tmp = path.with_suffix(".tmp")
    with ZipFile(tmp, "w", ZIP_DEFLATED) as z:
        for n, b in files.items():
            z.writestr(n, b)
    tmp.replace(path)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/tmp/example_workbooks",
                    help="出力先（既定は /tmp。docs/examples/ への上書きは実機確認のあと）")
    ap.add_argument("only", nargs="?", help="回の番号（例: 11）")
    args = ap.parse_args()

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    specs = json.loads((BASE / "example_workbooks.json").read_text(encoding="utf-8"))
    content = json.loads((BASE / "example_content.json").read_text(encoding="utf-8"))

    for i, spec in specs.items():
        if args.only and args.only != i:
            continue
        p = build(i, spec, content, out)
        print(f"  作成: {p.name}  ({p.stat().st_size:,} バイト)")
    print(f"出力先: {out}")


if __name__ == "__main__":
    main()
