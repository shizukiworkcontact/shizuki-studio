---
title: "初心者向け｜Webサイトをスマホ対応する方法【その3：レスポンシブ編】"
title_html: "初心者向け｜Webサイトをスマホ対応する方法【その3：レスポンシブ編】"
slug: "responsive-website-howto"
category: "WEB"
date: "2026-10-10"
publish_at: "2026-10-10T09:00:00+09:00"
draft: false
card_description: "CSSのメディアクエリを使って、作ったWebサイトをスマートフォンでも見やすくします。"
lead: "HTML編・CSS編で作ったポートフォリオサイトを、スマートフォンでも見やすく整えます。メディアクエリの基本から、画面幅に合わせたレイアウトの変更、Chromeでの表示確認まで実践します。"
seo_title: "初心者向け｜Webサイトをスマホ対応する方法【その3：レスポンシブ編】"
seo_description: "初心者向けにCSSのメディアクエリでWebサイトをスマホ対応する方法を解説。ブレークポイントの決め方、作品カードの1列表示、Chromeでの確認方法も紹介します。"
og_description: "初心者向けにWebサイトをスマホ対応する方法を解説。CSSのメディアクエリを使って、パソコン向けに作ったポートフォリオサイトをレスポンシブ対応します。"
summary_title: "この記事でわかること"
summary: [{"text": "レスポンシブ対応とは", "href": "#responsive"}, {"text": "1. HTMLの設定を確認する", "href": "#viewport"}, {"text": "2. 小さな画面で表示してみよう", "href": "#before"}, {"text": "3. メディアクエリを追加する", "href": "#media-query"}, {"text": "4. 追加したCSSの意味を確認する", "href": "#details"}, {"text": "5. Chromeでスマートフォン表示を確認する", "href": "#check"}, {"text": "6. うまく表示されないときは", "href": "#trouble"}, {"text": "3つの記事でWebサイトが完成しました", "href": "#summary"}]
product_cta: true
---

## レスポンシブ対応とは {#responsive}

レスポンシブ対応とは、パソコン・タブレット・スマートフォンなど、画面幅に合わせて見やすいレイアウトへ変化させることです。同じHTMLを使いながら、CSSで文字の大きさや余白、作品の並び方を調整します。

<p>今回は、<a href="css-website-howto.html">その2：CSS編</a>で作ったポートフォリオサイトを使います。</p>

<div class="article-example"><p class="article-example-title">作品カードの並び方のイメージ</p><div style="display:flex;flex-wrap:wrap;gap:24px;align-items:flex-start"><div style="flex:2;min-width:150px"><p>パソコン：2列</p><div style="display:grid;grid-template-columns:1fr 1fr;gap:8px"><div style="background:#dceef4;padding:20px 8px;text-align:center">WORK 01</div><div style="background:#dceef4;padding:20px 8px;text-align:center">WORK 02</div></div></div><div style="flex:1;min-width:100px"><p>スマホ：1列</p><div style="display:grid;gap:8px"><div style="background:#dceef4;padding:20px 8px;text-align:center">WORK 01</div><div style="background:#dceef4;padding:20px 8px;text-align:center">WORK 02</div></div></div></div></div>

<div class="article-checklist"><p class="article-checklist-title">今回のゴール</p><ul><li>画面幅によってCSSを切り替えられる</li><li>作品カードを2列から1列に変更できる</li><li>複数の画面幅で表示を確認できる</li></ul></div>

HTML編とCSS編で使ったsample-portfolioフォルダをそのまま開きます。今回は主に `style.css` を編集します。別のスマホ専用HTMLを作る必要はありません。

## 1. HTMLの設定を確認する {#viewport}

まず、index.htmlのhead内に次の記述があることを確認します。HTML編で作成したファイルにはすでに入っているため、追加する必要はありません。

```
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

この設定は、ページの表示領域を端末の画面幅に合わせ、初期の拡大率を1にするためのものです。この設定だけでレイアウトが自動的に整うわけではありません。次の工程でCSSを追加します。利用者が拡大できるように、ズームを禁止する設定は加えないようにしましょう。

## 2. 小さな画面で表示してみよう {#before}

index.htmlをブラウザで開き、ウィンドウの横幅を小さくしてみましょう。HeaderのリンクやHeroの見出し、WORKのカードが窮屈になっていないか確認します。

画面幅を狭めながら、文字が読みにくくなる場所やカードが窮屈になる場所を探してみましょう。変更前の状態を覚えておくと、CSSを追加した後の違いがわかりやすくなります。

## 3. メディアクエリを追加する {#media-query}

メディアクエリは、画面幅などの条件に応じてCSSを適用する仕組みです。

```css
@media (max-width: 700px) {
  .hero h1 {
    font-size: 38px;
  }
}
```

この例では、表示領域の幅が700 CSSピクセル以下の場合に見出しの文字サイズが38pxになります。700pxは今回のサイトに合わせた目安であり、すべてのサイトで同じ値を使う必要はありません。

### ブレークポイントを決める

レイアウトを切り替える境界の画面幅をブレークポイントと呼びます。今回は700px以下でスマホ向けの設定を適用し、700pxを超える場合はCSS編の基本設定を使います。端末名ではなく、内容が読みづらくなる幅を基準に調整しましょう。

<div class="article-example"><p class="article-example-title">画面幅と適用される設定</p><ul><li>390px：スマホ向けの設定（1列）</li><li>700px：スマホ向けの設定（1列）</li><li>701px：基本設定（2列）</li></ul></div>

### style.cssに追加する

次のコードを、CSS編で完成させたstyle.cssの一番最後に追加します。上の短い例は説明用なので、別に追加しなくても大丈夫です。

```css
@media (max-width: 700px) {
  .header {
    padding: 22px 7%;
    flex-direction: column;
    gap: 16px;
  }
  .nav {
    gap: 18px;
    flex-wrap: wrap;
    justify-content: center;
  }
  .nav a { font-size: 14px; }
  .hero { min-height: 520px; padding: 70px 7%; }
  .hero h1 { font-size: 38px; }
  .hero-text br { display: none; }
  .section { padding: 80px 7%; }
  .section h2 { font-size: 30px; }
  .works-grid { grid-template-columns: minmax(0, 1fr); gap: 24px; }
  .work-card { padding: 20px; }
  .footer { padding: 30px 7%; }
}
```

同じセレクターで詳細度が等しい場合、後から書いた設定が優先されます。今回のメディアクエリは既存のCSSを残したまま、条件に合うときだけ必要な設定を上書きします。追加したら保存しましょう。

## 4. 追加したCSSの意味を確認する {#details}

### Header｜ロゴとリンクを縦に並べる

flex-direction: columnでロゴとナビゲーションを縦に並べます。flex-wrap: wrapを使うと、リンクが横幅に収まらない場合に折り返せます。

### Hero｜文字と余白を調整する

見出しを52pxから38pxに変更し、左右の余白を10%から7%に減らします。hero-text内のbrを非表示にすることで、文章が画面幅に合わせて自然に折り返されます。

### WORK｜作品カードを1列にする

CSS編ではgrid-template-columns: repeat(2, 1fr)で2列にしていました。minmax(0, 1fr)に変更すると、1列になり、列の最小幅も0に設定できます。長い文字列などがある場合は別途折り返しも確認しましょう。

### Section・Footer｜余白を調整する

小さな画面では左右や上下の余白を調整し、本文を表示できる幅を確保します。

### 自分のサイトに合わせて調整する

まずは見出しの38pxを32pxに変え、狭い画面で読みやすさを比較してみましょう。次にカードの間隔24pxを16pxに変えてみます。一度に複数の値を変更せず、保存と再読み込みを繰り返すと、どの設定が見た目に影響したか理解しやすくなります。

## 5. Chromeでスマートフォン表示を確認する {#check}

<ol><li>style.cssを保存し、Chromeでindex.htmlを開いて再読み込みします。</li><li>ページ上で右クリックし、「検証」を選択します。</li><li>開発者ツールのスマートフォンとタブレットの形をしたアイコンをクリックします。MacではCommand＋Shift＋M、WindowsではCtrl＋Shift＋Mでも切り替えられます（開発者ツールにフォーカスがある状態）。</li><li>端末の選択欄でResponsiveを選び、幅を320px、375px、390pxなどに変更します。</li><li>700pxと701pxでも確認し、レイアウトが切り替わることを確かめます。</li></ol>

開発者ツールは表示を確認するためのシミュレーションです。公開後は実際のスマートフォンでも確認しましょう。横向き表示や文字の拡大時にも、内容が欠けたり操作しにくくなったりしないか確認します。

<div class="article-checklist"><p class="article-checklist-title">スマホ表示のチェックリスト</p><ul><li>不要な横スクロールがない</li><li>ロゴやナビゲーションが画面に収まる</li><li>見出しや本文が読みやすい</li><li>作品カードが1列になっている</li><li>リンクやボタンが押しやすく、隣のリンクと間隔がある</li><li>パソコンの表示も崩れていない</li></ul></div>

## 6. うまく表示されないときは {#trouble}

<ul><li>style.cssを保存してページを再読み込みしたか確認する。</li><li>メディアクエリをCSSの最後に追加したか確認する。</li><li>波括弧の閉じ忘れやクラス名の間違いがないか確認する。</li><li>画像がはみ出す場合は、該当する画像にmax-width: 100%; height: auto;を設定する。</li><li>長いURLなどがはみ出す場合は、該当する要素にoverflow-wrap: anywhere;を設定する。</li></ul>

問題がある要素をひとつずつ確認して、原因に合わせて調整しましょう。Chromeの開発者ツールで該当要素を選択すると、Styles欄で適用されているCSSを確認できます。メディアクエリが効いていない場合は、viewportの設定や現在の表示幅も確認してください。横スクロールを単に隠すのではなく、はみ出している要素の幅や余白を見直しましょう。

<div class="article-example"><p class="article-example-title">学習用サンプル｜レスポンシブ編</p><p>スマートフォン対応まで完成した状態です。 自分で書いたコードとの比較や、次のステップの準備に使えます。</p><p><a href="../downloads/sample-portfolio-responsive.zip" download="sample-portfolio-responsive.zip">レスポンシブ編の完成サンプルをダウンロード（ZIP）</a></p><p>ZIPを解凍し、sample-portfolioフォルダをVS Codeで開いてください。自分の作業ファイルは上書きせず、別の場所に保存しましょう。</p></div>

## 3つの記事でWebサイトが完成しました {#summary}

その1でHTML、その2でCSS、その3でレスポンシブ対応までできました。これでシリーズの制作工程は完了です。STEP 02で準備した自分の活動名や作品、プロフィール、連絡先に置き換えながら、自分らしいサイトに育てていきましょう。次は、公開前に文章・画像・リンクなどをまとめて確認します。

公開前には、シリーズの次の記事にあるチェックリストを使って確認しましょう。
