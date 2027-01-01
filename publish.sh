#!/usr/bin/env bash
# 公開前チェック → 合格したときだけ公開（push）する。
#
#   bash publish.sh            点検だけ。push しない
#   bash publish.sh --push     点検に通ったら git push origin main
#
# このリポジトリは main ブランチの /docs が GitHub Pages の公開元なので、
# push がそのまま公開になる。mkdocs gh-deploy は使わない。

set -uo pipefail
cd "$(dirname "$0")"

echo "▶ 1/3 公開前チェック"
if ! python3 check_before_publish.py; then
  echo ""
  echo "🛑 重大な指摘があるので公開を中止した。"
  echo "   直すか、公開前の台帳.md の状態を書き換えてから、もう一度実行すること。"
  exit 1
fi

if [[ "${1:-}" != "--push" ]]; then
  echo ""
  echo "▶ 点検のみ（--push が無いので push しない）。"
  exit 0
fi

echo ""
echo "▶ 2/3 リモートの状態を確認"
if [[ -n "$(git status --porcelain)" ]]; then
  echo "   未コミットの変更がある。コミットしてから実行すること："
  git status --short
  exit 1
fi
git fetch origin main -q
behind=$(git rev-list --count HEAD..origin/main)
if [[ "$behind" != "0" ]]; then
  echo "   🛑 リモートに手元に無いコミットが ${behind} 件ある。"
  echo "      先に git pull で取り込んでから公開すること（上書きしない）。"
  exit 1
fi
ahead=$(git rev-list --count origin/main..HEAD)
echo "   手元が ${ahead} コミット先行。リモートの未取り込みは 0 件。"
if [[ "$ahead" == "0" ]]; then
  echo "   公開するものが無い。"
  exit 0
fi

echo ""
echo "▶ 3/3 公開（git push origin main → GitHub Pages が /docs を配信）"
git push origin main

echo ""
echo "✅ push 完了：https://aonoa68.github.io/joho-nyumon-2027/"
echo "   反映は公開ページを直接取って手元と byte 比較で確かめること。"
echo "   （gh api .../pages/builds は短い間隔で叩くと空を返すことがある）"
