#!/bin/bash
cd "$(dirname "$0")"
/usr/bin/env python3 build.py
STATUS=$?
echo
if [ $STATUS -eq 0 ]; then
  echo "記事の更新が完了しました。"
  echo "確認: articles/index.html をブラウザで開いてください。"
else
  echo "更新中にエラーが発生しました。上のメッセージを確認してください。"
fi
echo
read -n 1 -s -r -p "何かキーを押すと閉じます..."