#!/usr/bin/env bash
# 公開前チェックを git push に結びつける（このリポジトリの作業コピーに一度だけ）。
set -euo pipefail
cd "$(dirname "$0")"
chmod +x hooks/pre-push
git config core.hooksPath hooks
echo "✅ core.hooksPath = hooks に設定した。"
echo "   以後 git push のたびに check_before_publish.py が走り、"
echo "   重大な指摘があれば push が止まる（解除は git push --no-verify）。"
git config --get core.hooksPath
