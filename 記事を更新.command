#!/bin/bash
set -e
cd "$(dirname "$0")"

echo "記事を生成しています..."
python3 build.py

echo "GitHubへの反映を準備しています..."
git add -- content/ templates/ articles/ images/ build.py index.html style.css .gitignore "記事を更新.command"

if ! git diff --cached --quiet; then
    git commit -m "Update website $(date '+%Y-%m-%d %H:%M')"
fi

git push origin main

echo "更新完了！Netlifyで自動公開されます。"
