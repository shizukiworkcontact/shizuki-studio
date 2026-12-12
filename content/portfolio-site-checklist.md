---
title: "ポートフォリオサイトを公開する前に確認したいチェックリスト"
title_html: "ポートフォリオサイトを公開する前に確認したいチェックリスト"
slug: "portfolio-site-checklist"
category: "WEB"
date: "2026-10-24"
publish_at: "2026-10-24T09:00:00+09:00"
draft: false
card_description: "ポートフォリオサイトを公開する前に確認しておきたい内容・表示・リンクなどをまとめます。"
lead: "HTML・CSS・レスポンシブ対応ができたら、公開前の最終確認をしましょう。30項目のチェックリストを使って、文章・画像・リンク・スマホ表示・個人情報を順番に確認できます。"
seo_title: "ポートフォリオサイト公開前チェックリスト30項目｜初心者向け"
seo_description: "ポートフォリオサイトを公開する前に確認したいポイントをチェックリストで紹介。文章・画像・リンク・スマホ表示・個人情報・HTMLなどを順番に確認できます。"
og_description: "ポートフォリオサイトを公開する前に確認したいポイントをチェックリストで紹介。文章・画像・リンク・スマホ表示・個人情報・HTMLなどを順番に確認できます。"
summary_title: "この記事でわかること"
summary: [{"text": "1. 内容を確認する", "href": "#content"}, {"text": "2. 画像とリンクを確認する", "href": "#links"}, {"text": "3. パソコンとスマートフォンで確認する", "href": "#display"}, {"text": "4. HTMLと検索向けの設定を確認する", "href": "#metadata"}, {"text": "5. 個人情報と公開許可を確認する", "href": "#privacy"}, {"text": "6. 初めて見る人のつもりで確認する", "href": "#final"}, {"text": "公開準備ができたら", "href": "#next"}]
product_cta: true
---

チェックボックスをクリックして、確認できた項目に印を付けましょう。該当しない項目は確認済みとして扱って構いません。チェック状態は同じブラウザに保存されます（保存機能が利用できない場合はページを開いている間のみ）。別のサイトを確認するときはリセットしてください。

HTML・CSS・レスポンシブ編で作ったサイトをブラウザで開き、この記事と見比べながら進めましょう。問題が見つかったら修正し、確認できてからチェックを付けます。

<div class="article-checklist"><p aria-live="polite" id="check-progress" role="status">確認済み：0 / 30</p><progress id="check-meter" max="30" style="width:100%;accent-color:#7299bf" value="0"></progress><p><button id="check-reset" type="button">チェックをリセット</button></p></div>

## 1. 内容を確認する {#content}

TOP・WORK・ABOUT・CONTACTを順番に読み、初めて訪れた人にも活動内容が伝わるか確認します。特にサンプルの活動名「mio」や仮のメールアドレスが残っていないか見直しましょう。

<div class="article-checklist"><ul style="list-style:none;padding-left:0"><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>名前・活動名と紹介文が正しい</span></label></li><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>仮の文章やサンプル文章が残っていない</span></label></li><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>誤字・脱字がない</span></label></li><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>作品名・制作内容・プロフィールが最新の情報になっている</span></label></li><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>自主制作や架空案件はその旨を明記している</span></label></li></ul></div>

## 2. 画像とリンクを確認する {#links}

画像が表示されない場合は、ファイル名の大文字・小文字や相対パスを確認しましょう。リンクは実際にクリックして確かめます。画像の容量が大きすぎないかも確認し、必要に応じて圧縮しましょう。メールリンクは宛先が正しいか確認し、フォームは送信後の受信まで試します。

<div class="article-checklist"><ul style="list-style:none;padding-left:0"><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>すべての作品画像が正しく表示される</span></label></li><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>意味のある画像に内容を伝えるalt属性がある</span></label></li><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>装飾だけの画像には空のalt属性を設定している</span></label></li><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>Headerのリンクが目的のセクションへ移動する</span></label></li><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>SNS・ショップ・問い合わせ先のリンクが正しい</span></label></li><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>問い合わせフォームがある場合はテスト送信できる</span></label></li></ul></div>

## 3. パソコンとスマートフォンで確認する {#display}

ブラウザの幅を変えたり、開発者ツールを使ったりして確認します。幅320px・390px・768px・1280pxなどで確認し、文字を拡大した場合も読めるか試します。操作方法は[レスポンシブ編](responsive-website-howto.html)を参考にしてください。公開後は実際のスマートフォンでも試しましょう。

<div class="article-checklist"><ul style="list-style:none;padding-left:0"><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>文字や画像が重なっていない</span></label></li><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>不要な横スクロールがない</span></label></li><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>HeaderやWORKが画面内に収まる</span></label></li><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>文字の大きさや背景とのコントラストが読みやすい</span></label></li><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>ボタンやリンクを押しやすい</span></label></li><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>Tabキーでリンクに移動でき、フォーカス位置がわかる</span></label></li></ul></div>

## 4. HTMLと検索向けの設定を確認する {#metadata}

HTMLのhead内にページのタイトルと説明文を設定します。検索結果での表示内容は検索エンジンによって変わることがあります。

### 設定例

```html
<title>mio portfolio｜Webデザイン・制作実績</title>
<meta name="description" content="個人クリエイターmioの制作実績と活動内容を紹介します。">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

既存のtitleやviewportは重複させず、必要な箇所だけ変更してください。公開したいページに意図しないnoindex設定がないかも確認しましょう。検索への掲載や順位を保証する設定ではありません。

<div class="article-checklist"><ul style="list-style:none;padding-left:0"><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>titleに活動名やサイトの内容が入っている</span></label></li><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>meta descriptionにサイトの説明が入っている</span></label></li><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>viewportを設定している</span></label></li><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>index.html、style.css、画像のファイル名と参照先が一致している</span></label></li><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>見出しが内容に沿った順序になっている</span></label></li></ul></div>

## 5. 個人情報と公開許可を確認する {#privacy}

Webに公開した情報は第三者が閲覧・保存できる可能性があります。公開するファイル自体にも注意しましょう。HTMLのコメントやJavaScript、GitHubの公開リポジトリにも秘密情報を含めないでください。すでに公開した認証情報は削除だけでなく無効化・再発行が必要です。販売を行う場合は、適用される法令や利用サービスの表示要件も確認しましょう。

<div class="article-checklist"><ul style="list-style:none;padding-left:0"><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>住所・電話番号など意図しない個人情報がない</span></label></li><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>作品や写真、フォントなどの公開・利用許可を確認した</span></label></li><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>画像に不要な位置情報などが含まれていない</span></label></li><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>パスワード・APIキー・非公開資料を公開フォルダに含めていない</span></label></li></ul></div>

## 6. 初めて見る人のつもりで確認する {#final}

サイトを上から下まで見て、次のことが自然に伝わるか確認します。可能であれば、制作に関わっていない人にも見てもらい、説明なしで活動内容や問い合わせ先がわかるか確かめましょう。

<div class="article-checklist"><ul style="list-style:none;padding-left:0"><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>誰のサイトかがわかる</span></label></li><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>何をしている人かがわかる</span></label></li><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>どんな作品があるかがわかる</span></label></li><li><label style="display:flex;align-items:baseline;gap:.65em;cursor:pointer"><input class="publish-check" style="flex-shrink:0;accent-color:#7299bf" type="checkbox"/> <span>問い合わせや購入など次の行動がわかる</span></label></li></ul></div>

## 公開準備ができたら {#next}

未確認の項目があれば、修正してからもう一度確認しましょう。公開後にもパソコンとスマートフォンから表示やリンクを確認します。公開URLがHTTPSで開けるか、別のブラウザやログアウト状態でも閲覧できるかを確認しましょう。公開前の確認が済んだら、次のGitHub・Netlify編へ進みます。

<p><a href="website-publish-github-netlify.html">初心者向け｜作ったWebサイトを無料で公開する方法【GitHub・Netlify編】</a></p>

<script>(() => { const checks = [...document.querySelectorAll('.publish-check')]; const meter = document.getElementById('check-meter'); const status = document.getElementById('check-progress'); const reset = document.getElementById('check-reset'); if (!meter || !status || !reset) return; const key = 'shizuki-studio:portfolio-checklist:v1'; try { const saved = JSON.parse(localStorage.getItem(key) || 'null'); if (Array.isArray(saved) && saved.length === checks.length) checks.forEach((c,i)=>{c.checked = saved[i] === true;}); } catch(e) {} function update(){ const n=checks.filter(c=>c.checked).length; meter.max=checks.length; meter.value=n; status.textContent=`確認済み：${n} / ${checks.length}` + (n===checks.length ? '（すべて確認済み）' : ''); } function save(){ try { localStorage.setItem(key, JSON.stringify(checks.map(c=>c.checked))); } catch(e) {} } checks.forEach(c=>c.addEventListener('change',()=>{update();save();})); reset.addEventListener('click',()=>{if (!window.confirm('すべてのチェックをリセットしますか？')) return; checks.forEach(c=>c.checked=false);update();save();}); update(); })();</script>
