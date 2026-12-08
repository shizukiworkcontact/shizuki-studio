shizuki-studio 記事更新システム

【普段触る場所】
content フォルダだけです。

【新しい記事を書く】
1. content/_template.md を複製します。
2. ファイル名を「記事のslug.md」に変更します。
3. 上部の設定と本文を編集します。
4. draft を false にします。
5. 「記事を更新.command」をダブルクリックします。
6. articles/index.html を開いて表示を確認します。
7. 問題なければ、サイト一式をいつもの方法でGitHubへ反映します。

【予約公開】
publish_at に「2026-10-12T09:00:00+09:00」の形式で公開日時を書きます。
未来日時の記事は、公開サイトの記事一覧・トップページではその日時まで非表示です。
個別記事URLも公開日時までは COMING SOON になります。
Mac上で file:// として開いた場合は、公開前でも記事本文を確認できます。

draft: true の記事は一覧とトップページには出ません。
個別HTMLはローカル確認用に生成されますが、公開サイトでは COMING SOON になります。

【Markdownの基本】
## 大見出し {#section-id}
### 小見出し

本文は普通に文章を書きます。

- 箇条書き
- 箇条書き

[リンク文字](https://example.com)
![画像の説明](../images/example.png)

```html
<p>コード例</p>
```

【記事上部の主な設定】
title             記事タイトル（テキスト）
title_html        表示用タイトル。改行したい位置に <br> を入れられます
slug              URLに使う英数字名
category          WEB などのカテゴリ
date              表示する日付
publish_at        公開日時（日本時間なら +09:00）
draft             true=下書き / false=公開対象
card_description  記事一覧・トップに出す短い説明
lead               記事冒頭の説明
seo_title          検索結果・OGP用タイトル
seo_description    検索結果用説明
og_description     SNS共有用説明
summary            記事上部の目次
product_cta        trueなら記事末尾にポートフォリオテンプレート導線を表示

※ content 内の .md が記事の元データです。articles 内の個別 .html は build.py が作り直すので、今後は直接編集しません。
