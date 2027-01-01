#!/usr/bin/env python3
"""公開前チェック（門番）。

GitHub Pages の公開元は main ブランチの /docs なので、`git push origin main` が
そのまま公開になる。公開を止められるのはここだけ。

見るもの:
  1. 生成物のずれ  … build.py を走らせ直して docs/ と1バイトも違わないか
  2. 公開前の台帳  … 裏を取っていない記述が、但し書きなしで公開されていないか
  3. 戻してはいけない表記 … 一度直した表記が復活していないか
  4. 完成見本の出典 … example_content.json の出典が sources.txt に載っているか

使い方:
    python3 check_before_publish.py
    # ❌ が1件でもあれば終了コード 1（publish.sh と pre-push フックが止まる）
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

BASE = Path(__file__).resolve().parent
DOCS = BASE / "docs"
LEDGER = BASE / "公開前の台帳.md"
# 確認の記録のパスは「2027年担当授業シラバス」からの相対で書く
RECORD_ROOT = BASE.parent

errors: list[str] = []
warnings: list[str] = []
notes: list[str] = []


# ---------------------------------------------------------------- 台帳を読む
def read_tables(path: Path) -> dict[str, list[list[str]]]:
    """Markdown の表を読み、先頭列の見出しをキーにして本文行を返す。"""
    tables: dict[str, list[list[str]]] = {}
    header: list[str] | None = None
    rows: list[list[str]] = []

    def flush():
        nonlocal header, rows
        if header and rows:
            tables[header[0]] = rows
        header, rows = None, []

    for line in path.read_text(encoding="utf-8").split("\n"):
        s = line.strip()
        if s.startswith("|") and s.endswith("|"):
            cells = [c.strip() for c in s[1:-1].split("|")]
            if header is None:
                header, rows = cells, []
            elif set("".join(cells)) <= set("-: "):
                continue  # 区切り行
            else:
                rows.append(cells)
        else:
            flush()
    flush()
    return tables


def pages_for(target: str) -> list[Path]:
    if target.strip() == "*":
        return sorted(DOCS.glob("*.html"))
    return [DOCS / t.strip() for t in target.split("、") if t.strip()]


def check_ledger() -> None:
    if not LEDGER.exists():
        errors.append(f"台帳が無い: {LEDGER.name}")
        return
    tables = read_tables(LEDGER)
    ledger = tables.get("ID")
    if ledger is None:
        errors.append("台帳に『ID』で始まる表が見つからない")
        return

    counts = {"未確認": 0, "承知で公開": 0, "確認済み": 0}
    for row in ledger:
        if len(row) < 8:
            errors.append(f"台帳の行の列数が足りない: {row[:2]}")
            continue
        rid, kai, claim, state, target, needle, caveat, record = row[:8]
        if state not in counts:
            errors.append(f"[{rid}] 状態が未知の値: 「{state}」")
            continue
        counts[state] += 1
        found: list[Path] = []
        for p in pages_for(target):
            if not p.exists():
                errors.append(f"[{rid}] 対象ページが無い: {p.name}")
                continue
            if needle and needle in p.read_text(encoding="utf-8"):
                found.append(p)

        if state == "未確認":
            for p in found:
                errors.append(
                    f"[{rid}] 裏を取っていない記述が公開されようとしている: "
                    f"{p.name} に「{needle}」がある（{claim}）"
                )
        elif state == "承知で公開":
            if not found:
                warnings.append(
                    f"[{rid}] 「{needle}」がどの対象ページにも無い。"
                    f"公開をやめたなら台帳の行も消す"
                )
            for p in found:
                if not caveat:
                    errors.append(f"[{rid}] 承知で公開なのに但し書きが台帳に書かれていない")
                elif caveat not in p.read_text(encoding="utf-8"):
                    errors.append(
                        f"[{rid}] {p.name} に但し書き「{caveat}」が無い。"
                        f"裏の取れていない記述を但し書きなしで公開することになる"
                    )
        elif state == "確認済み":
            paths = re.findall(r"`([^`]+)`", record)
            real = [q for q in paths if (RECORD_ROOT / q).exists()]
            if not real:
                errors.append(
                    f"[{rid}] 確認済みなのに、確認の記録のファイルが見つからない"
                    f"（記録欄に `パス` の形で書く）"
                )
    notes.append(
        f"台帳 {len(ledger)} 行（未確認 {counts['未確認']}／"
        f"承知で公開 {counts['承知で公開']}／確認済み {counts['確認済み']}）"
    )


def check_banned() -> None:
    tables = read_tables(LEDGER) if LEDGER.exists() else {}
    banned = tables.get("戻してはいけない表記")
    if banned is None:
        warnings.append("台帳に『戻してはいけない表記』の表が無い")
        return
    targets = [
        p for p in DOCS.rglob("*")
        if p.is_file() and p.suffix in {".html", ".txt", ".csv", ".json"}
    ]
    for row in banned:
        needle = row[0]
        instead = row[2] if len(row) > 2 else ""
        for p in targets:
            try:
                text = p.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            if needle in text:
                errors.append(
                    f"戻してはいけない表記「{needle}」が "
                    f"{p.relative_to(DOCS)} に {text.count(needle)} 件ある"
                    + (f"。代わりに {instead}" if instead else "")
                )
    notes.append(f"戻してはいけない表記 {len(banned)} 件を {len(targets)} ファイルで検査")


# ------------------------------------------------------ 生成物がずれていないか
def check_rebuild() -> None:
    """build.py を一時コピーで走らせ、docs/ と1バイトも違わないことを確かめる。

    docs/ を手で直すと、次に build.py を走らせた人がそれを消してしまう。
    """
    if not (BASE / "build.py").exists():
        errors.append("build.py が無い")
        return
    with tempfile.TemporaryDirectory(prefix="joho-rebuild-") as tmp:
        work = Path(tmp) / "repo"
        shutil.copytree(
            BASE, work,
            ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc"),
        )
        r = subprocess.run(
            [sys.executable, "build.py"], cwd=work,
            capture_output=True, text=True,
        )
        if r.returncode != 0:
            tail = (r.stderr or r.stdout).strip().split("\n")[-6:]
            errors.append("build.py が失敗する:\n      " + "\n      ".join(tail))
            return
        mine = {
            p.relative_to(DOCS): p.read_bytes()
            for p in DOCS.rglob("*") if p.is_file()
        }
        theirs = {
            p.relative_to(work / "docs"): p.read_bytes()
            for p in (work / "docs").rglob("*") if p.is_file()
        }
        diff = sorted(
            {k for k in mine | theirs if mine.get(k) != theirs.get(k)}
        )
        for k in diff:
            if k not in theirs:
                errors.append(f"build.py が作らないファイルが docs/ にある: {k}")
            elif k not in mine:
                errors.append(f"build.py が作るはずのファイルが docs/ に無い: {k}")
            else:
                errors.append(
                    f"docs/{k} が build.py の生成物と違う"
                    f"（{len(mine[k])} vs {len(theirs[k])} バイト）。"
                    f"docs/ を手で直していないか"
                )
        notes.append(f"build.py の再実行と照合: {len(mine)} ファイル")


# ------------------------------------------------------------ 完成見本の出典
def check_sources() -> None:
    ec = BASE / "example_content.json"
    st = DOCS / "data" / "sources.txt"
    if not ec.exists() or not st.exists():
        warnings.append("example_content.json か sources.txt が無い。出典の照合をとばした")
        return
    listed = st.read_text(encoding="utf-8")
    data = json.loads(ec.read_text(encoding="utf-8"))
    n = 0
    for kai, body in data.items():
        for item in (body or {}).get("sources", []):
            if not isinstance(item, (list, tuple)) or len(item) < 2:
                continue
            title, url = item[0], item[1]
            n += 1
            if url not in listed:
                errors.append(
                    f"完成見本（第{kai}回）の出典が sources.txt に無い: {title} {url}"
                )
    notes.append(f"完成見本の出典 {n} 件を sources.txt と照合")


# ------------------------------------------------------- 完成見本が作り直せるか
def check_example_workbooks() -> None:
    """docs/examples/*.xlsx が、いまの仕様から作り直したものと中身が同じか。

    見本を手で直したり、example_workbooks.json だけ変えて見本を作り直さなかった
    場合に気づけるようにする。byte 比較ではなく、セル・書式・グラフ・ピボットの
    中身で比べる（生成ライブラリが違うので byte は一致しない）。
    """
    gen, chk = BASE / "make_example_workbooks.py", BASE / "check_example_workbooks.py"
    if not gen.exists() or not chk.exists():
        warnings.append("完成見本の生成・検証スクリプトが無い。照合をとばした")
        return
    with tempfile.TemporaryDirectory(prefix="joho-examples-") as tmp:
        r = subprocess.run([sys.executable, str(gen), "--out", tmp],
                           cwd=BASE, capture_output=True, text=True)
        if r.returncode != 0:
            tail = (r.stderr or r.stdout).strip().split("\n")[-5:]
            errors.append("完成見本を作り直せない:\n      " + "\n      ".join(tail))
            return
        r = subprocess.run([sys.executable, str(chk), tmp],
                           cwd=BASE, capture_output=True, text=True)
        out = (r.stdout or "").strip().split("\n")
        if r.returncode != 0:
            current = ""
            for line in out:
                s = line.strip()
                if s.startswith("❌"):
                    current = s.lstrip("❌ ")
                elif current and line.startswith("     ") and s:
                    errors.append(f"完成見本 {current}: {s}")
        notes.append(next((l.strip() for l in out if "冊中" in l), "完成見本を照合"))


# -------------------------------------------------------------------- 実行
def main() -> int:
    check_rebuild()
    check_example_workbooks()
    check_ledger()
    check_banned()
    check_sources()

    print("=" * 64)
    print("  公開前チェック：情報入門 2027年度")
    print("=" * 64)
    for nline in notes:
        print(f"  ・{nline}")
    print("-" * 64)
    if not errors and not warnings:
        print("  ✅ 問題なし。公開してよい。")
        print("=" * 64)
        return 0
    for e in errors:
        print(f"  ❌ {e}")
    for w in warnings:
        print(f"  ⚠️  {w}")
    print("-" * 64)
    print(f"  重大(❌) {len(errors)} 件 ／ 注意(⚠️) {len(warnings)} 件")
    if errors:
        print("  🛑 公開を止めた。上を直すか、公開前の台帳.md の状態を書き換えること。")
    print("=" * 64)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
