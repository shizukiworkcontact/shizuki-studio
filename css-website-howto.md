---
title: "初心者向け｜CSSでWebサイトをデザインする方法【その2：CSS編】"
title_html: "初心者向け｜CSSで<br/>\n  Webサイトをデザインする方法<br/>\n  【その2：CSS編】"
slug: "css-website-howto"
category: "WEB"
date: "2026-10-03"
publish_at: "2026-10-03T09:00:00+09:00"
draft: false
card_description: "HTMLで作ったポートフォリオサイトにCSSを追加し、文字や色、余白、レイアウトを整える方法を解説します。"
lead: "HTMLでWebページの内容を作ったら、\n  次はCSSを使ってサイトのデザインを整えていきます。\n  この記事では、その1で作成したポートフォリオサイトにCSSを追加して、\n  文字の大きさや色、余白、レイアウトを調整しながら、\n  Webサイトのデザインを完成させていきます。"
seo_title: "初心者向け｜CSSでWebサイトをデザインする方法【その2：CSS編】"
seo_description: "初心者向けに、HTMLで作ったWebサイトをCSSでデザインする方法を解説します。文字サイズ・配色・余白・Flexbox・Gridの基本を、ポートフォリオサイトの完成コードとともに学べます。"
og_description: "HTMLで作ったポートフォリオサイトにCSSを追加し、文字や色、余白、レイアウトを整える方法を初心者向けに紹介します。"
summary_title: "この記事でできること"
summary: [{"text": "この記事で作るWebサイト", "href": "#sample-site"}, {"text": "CSSを書く前に", "href": "#before-css"}, {"text": "1. CSSでWebサイトをデザインする", "href": "#write-css"}, {"text": "2. 完成版のCSS", "href": "#complete-css"}, {"text": "3. ブラウザで確認する", "href": "#final-check"}, {"text": "まとめ・次のステップ", "href": "#summary"}, {"text": "自分で作るのが難しいときは", "href": "#portfolio-template"}]
product_cta: true
---

## この記事で作るWebサイト {#sample-site}

今回は、HTML編で作った1ページのポートフォリオサイトにCSSを追加します。この記事のゴールは、パソコン向けのデザインを完成させ、色・文字・余白を自分で調整できるようになることです。スマートフォン向けの調整は次の記事で行います。

制作した作品を紹介する「Works」、 自分について紹介する「About」、 連絡先を掲載する「Contact」を用意して、 個人で活動する人が自分の作品や活動をまとめられるサイトにしていきます。

<div class="article-screenshot">
<img alt="HTMLとCSSで作るポートフォリオサイトの完成イメージ" src="../images/sample-portfolio.png"/>
<p class="article-image-caption">
    今回作成するポートフォリオサイト
  </p>
</div>

サイトの構成は、次のようになります。

<div class="article-example">
<p class="article-example-title">
      今回作るポートフォリオサイト
    </p>
<div class="article-example-flow">
<span>TOP</span>
<span>↓</span>
<span>WORKS</span>
<span>↓</span>
<span>ABOUT</span>
<span>↓</span>
<span>CONTACT</span>
</div>
</div>

掲載する内容や順番を見直したい場合は、[ポートフォリオサイトには何を載せる？](portfolio-site-content.html) を参考にしてください。今回はHTMLの構造を変えずに、見た目を整えていきます。

## CSSを書く前に {#before-css}

この記事では、「その1：HTML編」で作成したポートフォリオサイトに CSSを追加して、デザインを整えていきます。

<p>まだHTMLを作成していない場合は、 先に<a href="html-website-howto.html">「その1：HTML編」</a>を参考に HTMLを完成させてください。</p>

HTML編で作成した「sample-portfolio」フォルダをVS Codeで開き、 「style.css」を編集していきます。

<div class="article-example"><p class="article-example-title">作業するファイル</p><div class="article-file-tree"><span>sample-portfolio/</span><span>├── index.html（HTML編で完成）</span><span>├── style.css（今回編集）</span><span>└── images/</span></div></div>

以下のコードは、説明用の短い例を除き、style.css の末尾に順番に追加します。各段階で保存し、ブラウザを再読み込みすると変化を確認できます。

## 1. CSSでWebサイトをデザインする {#write-css}

CSSは「どの要素に」「どんな見た目を適用するか」を指定する言語です。例えば次のコードは、すべての見出し h1 の文字サイズを変更します。

```css
h1 {
  font-size: 32px;
}
```

h1 がセレクター、font-size がプロパティ、32px が値です。クラス名を指定するときは .hero のように先頭にピリオドを付けます。HTML編で設定した class と対応させて書いていきましょう。

<div class="article-example"><p class="article-example-title">CSSの基本ルール</p><ul><li>セレクター：どの要素に適用するか</li><li>プロパティ：何を変更するか</li><li>値：どのように変更するか</li></ul><p>波括弧の中に「プロパティ: 値;」を書きます。複数の設定はセミコロンで区切ります。</p></div>

上の h1 のコードは説明用です。style.css に追加する必要はありません。

<p>HTMLの head にある <code>&lt;link rel="stylesheet" href="style.css"&gt;</code> がCSSを読み込む設定です。index.html と style.css は同じフォルダに置いてください。</p>

HTMLでページの内容ができたら、 次は「style.css」を使ってWebサイトの見た目を整えていきます。

CSSでは、文字の大きさや色、余白、背景、 レイアウトなどを設定することができます。

VS Codeで「style.css」を開いて、 まずはページ全体の基本設定を書いてみましょう。

```css
* {
  box-sizing: border-box;
}

html {
  scroll-behavior: smooth;
}

body {
  margin: 0;
  font-family: Arial, sans-serif;
  color: #4f5d66;
  background: #f8fbfc;
}

a {
  color: inherit;
}
```

「body」では、ページ全体の文字色や背景色、 使用するフォントなどを設定しています。

また「margin: 0;」を指定することで、 ブラウザに最初から設定されているページ外側の余白をなくしています。

「box-sizing: border-box;」は、 要素の幅や高さを扱いやすくするための設定です。 今回はすべての要素に適用しています。

「scroll-behavior: smooth;」を設定すると、 HeaderのWorksやAboutなどをクリックしたときに、 ページ内をなめらかに移動できるようになります。

### Headerを整える

次に、ページ上部のHeaderを整えます。

「style.css」に次のコードを追加してください。

```css
.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 28px 10%;
}

.logo {
  font-size: 20px;
  font-weight: bold;
  text-decoration: none;
}

.nav {
  display: flex;
  gap: 30px;
}

.nav a {
  font-size: 14px;
  text-decoration: none;
}
```

「display: flex;」を使うと、 要素を横並びに配置することができます。

Headerでは「justify-content: space-between;」を使って、 左側にサイト名、右側にナビゲーションが配置されるようにしています。

「gap」では、Works・About・Contactの間隔を調整しています。align-items: center は横並びの要素の高さ方向の位置を揃えます。Flexboxは、このように一方向に要素を並べたいときに便利です。

### Heroを整える

次に、ページを開いたときに最初に表示される Heroのデザインを整えます。

「style.css」に次のコードを追加してください。

```css
.hero {
  min-height: 620px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  padding: 80px 10%;
  background: #eaf5f9;
}

.hero-label,
.section-label {
  margin: 0 0 24px;
  font-size: 12px;
  font-weight: bold;
  letter-spacing: .16em;
  color: #82aebe;
}

.hero h1 {
  margin: 0;
  font-size: 52px;
  line-height: 1.4;
}

.hero-text {
  margin: 28px 0 0;
  font-size: 16px;
  line-height: 2;
}

.button {
  width: fit-content;
  display: inline-block;
  margin-top: 32px;
  padding: 14px 24px;
  border: 1px solid #9bc2d0;
  border-radius: 8px;
  text-decoration: none;
  transition: .2s;
}

.button:hover {
  background: #d9edf4;
}
```

Heroには「min-height」を設定して高さを確保し、 「display: flex;」と「justify-content: center;」を使って 内容が縦方向の中央付近に配置されるようにしています。

「padding」ではHeroの内側に余白を作り、 「background」では背景色を設定しています。

<div class="article-example"><p class="article-example-title">余白の使い分け</p><ul><li>padding：枠の内側と内容の間の余白</li><li>margin：要素の外側の余白</li><li>gap：FlexboxやGridで並べた要素同士の間隔</li></ul><p>padding: 80px 10%; は上下80px、左右は親要素の幅の10%を指定しています。</p></div>

見出しには文字サイズや行間を設定し、 「button」ではリンクに余白や枠線を付けることで ボタンのようなデザインにしています。

また「:hover」を使うと、 マウスカーソルをボタンに重ねたときのデザインを変更できます。 今回は背景色が少し濃くなるようにしています。

### SectionとWorksを整える

次に、WorksやAbout、Contactで共通して使用する Sectionの余白や見出しを整えます。

「style.css」に次のコードを追加してください。

```css
.section {
  padding: 100px 10%;
}

.section h2 {
  margin: 0;
  font-size: 36px;
}

.section-text {
  margin: 20px 0 0;
  line-height: 2;
}
```

「section」には上下左右の余白を設定し、 各エリアの内容が詰まりすぎないようにしています。

続いて、Worksにある2つの作品を カードとして並べて表示します。

```css
.works-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 30px;
  margin-top: 50px;
}

.work-card {
  padding: 24px;
  border: 1px solid #d7e4e9;
  border-radius: 16px;
  background: #ffffff;
}

.work-image {
  aspect-ratio: 16 / 10;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 10px;
  background: #dceef4;
  color: #82aebe;
  font-size: 13px;
  letter-spacing: .12em;
}

.work-card h3 {
  margin: 24px 0 12px;
  font-size: 20px;
}

.work-card p {
  margin: 0;
  font-size: 14px;
  line-height: 1.8;
}
```

「display: grid;」を使うと、 複数の要素を行や列に並べることができます。

今回は「grid-template-columns: repeat(2, 1fr);」を指定して、 2つの作品カードが同じ幅で横に並ぶようにしています。 「gap」では、カード同士の間隔を設定しています。1fr は利用できる空間を分ける単位です。Flexboxが主に一方向の配置に向くのに対し、Gridは行と列を使った配置に向いています。

「work-image」は、今回は作品画像の代わりになるエリアです。 「aspect-ratio」を使って横と縦の比率を指定しています。

### About・Contact・Footerを整える

最後に、About、Contact、Footerのデザインを整えます。

「style.css」に次のコードを追加してください。

```css
.about {
  background: #eef6f8;
}

.about-text {
  max-width: 650px;
  margin: 24px 0 0;
  line-height: 2;
}

.contact {
  text-align: center;
}

.contact .section-label {
  text-align: center;
}

.contact .button {
  margin-top: 32px;
}

.footer {
  padding: 35px 10%;
  text-align: center;
  border-top: 1px solid #d7e4e9;
}

.footer p {
  margin: 0;
  font-size: 12px;
}
```

Aboutでは背景色を変更して、 Worksとの区切りがわかりやすくなるようにしています。

「max-width」を設定すると文章が横に広がりすぎないため、 画面が大きい場合でも読みやすい幅に保つことができます。

Contactでは「text-align: center;」を使って、 見出しや文章を中央に配置しています。

Footerはページの一番下に細い線を入れ、 著作権表記が中央に表示されるシンプルなデザインにしています。

<div class="article-screenshot">
<img alt="CSSでデザインを整えたポートフォリオサイト" src="../images/sample-portfolio.png"/>
<p class="article-image-caption">
    CSSを追加したポートフォリオサイト
  </p>
</div>

HTMLだけの状態と比べると、 文字の大きさや色、余白、背景、カードの配置などが整い、 Webサイトらしいデザインになりました。

このように、HTMLでページの内容や構造を作り、 CSSでその見た目を整えることでWebサイトを作ることができます。

## 2. 完成版のCSS {#complete-css}

ここまでのコードをひとつにまとめました。途中で入力場所がわからなくなった場合は、style.css の内容を以下のコードに置き換えてください。すでに書いたコードの末尾に重ねて追加する必要はありません。

```css
* {
  box-sizing: border-box;
}

html {
  scroll-behavior: smooth;
}

body {
  margin: 0;
  font-family: Arial, sans-serif;
  color: #4f5d66;
  background: #f8fbfc;
}

a {
  color: inherit;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 28px 10%;
}

.logo {
  font-size: 20px;
  font-weight: bold;
  text-decoration: none;
}

.nav {
  display: flex;
  gap: 30px;
}

.nav a {
  font-size: 14px;
  text-decoration: none;
}

.hero {
  min-height: 620px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  padding: 80px 10%;
  background: #eaf5f9;
}

.hero-label,
.section-label {
  margin: 0 0 24px;
  font-size: 12px;
  font-weight: bold;
  letter-spacing: .16em;
  color: #82aebe;
}

.hero h1 {
  margin: 0;
  font-size: 52px;
  line-height: 1.4;
}

.hero-text {
  margin: 28px 0 0;
  font-size: 16px;
  line-height: 2;
}

.button {
  width: fit-content;
  display: inline-block;
  margin-top: 32px;
  padding: 14px 24px;
  border: 1px solid #9bc2d0;
  border-radius: 8px;
  text-decoration: none;
  transition: .2s;
}

.button:hover {
  background: #d9edf4;
}

.section {
  padding: 100px 10%;
}

.section h2 {
  margin: 0;
  font-size: 36px;
}

.section-text {
  margin: 20px 0 0;
  line-height: 2;
}

.works-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 30px;
  margin-top: 50px;
}

.work-card {
  padding: 24px;
  border: 1px solid #d7e4e9;
  border-radius: 16px;
  background: #ffffff;
}

.work-image {
  aspect-ratio: 16 / 10;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 10px;
  background: #dceef4;
  color: #82aebe;
  font-size: 13px;
  letter-spacing: .12em;
}

.work-card h3 {
  margin: 24px 0 12px;
  font-size: 20px;
}

.work-card p {
  margin: 0;
  font-size: 14px;
  line-height: 1.8;
}

.about {
  background: #eef6f8;
}

.about-text {
  max-width: 650px;
  margin: 24px 0 0;
  line-height: 2;
}

.contact {
  text-align: center;
}

.contact .section-label {
  text-align: center;
}

.contact .button {
  margin-top: 32px;
}

.footer {
  padding: 35px 10%;
  text-align: center;
  border-top: 1px solid #d7e4e9;
}

.footer p {
  margin: 0;
  font-size: 12px;
}
```

## 3. ブラウザで確認する {#final-check}

style.css を保存し、index.html をブラウザで開き直すか、ページを再読み込みします。背景色や文字サイズ、作品カードの並びが変わっているか確認しましょう。

<div class="article-checklist"><p class="article-checklist-title">CSSが反映されないとき</p><ul><li>style.css を保存したか</li><li>index.html と style.css が同じフォルダにあるか</li><li>link タグの href とファイル名が一致しているか</li><li>クラス名のスペルやピリオド、波括弧が正しいか</li></ul></div>

### 自分好みのデザインに変更してみよう

完成した style.css の既存の値を一つずつ変更して、保存・再読み込みしてみましょう。

<div class="article-example"><p class="article-example-title">変更してみるポイント</p><ul><li>Heroの背景色：.hero の background</li><li>見出しの大きさ：.hero h1 の font-size</li><li>セクションの余白：.section の padding</li><li>カードの角の丸み：.work-card の border-radius</li><li>カードの間隔：.works-grid の gap</li></ul><p>色は #eaf5f9 のような16進数のカラーコードで指定できます。文字色と背景色のコントラストにも注意しましょう。</p></div>

変更前の値を控えておくと、元に戻すことも簡単です。小さな画面で横並びが窮屈になる場合は、次のレスポンシブ編で調整します。

<div class="article-example"><p class="article-example-title">学習用サンプル｜CSS編</p><p>HTMLと基本のCSSが完成した状態です。 自分で書いたコードとの比較や、次のステップの準備に使えます。</p><p><a href="../downloads/sample-portfolio-css.zip" download="sample-portfolio-css.zip">CSS編の完成サンプルをダウンロード（ZIP）</a></p><p>ZIPを解凍し、sample-portfolioフォルダをVS Codeで開いてください。自分の作業ファイルは上書きせず、別の場所に保存しましょう。</p></div>

## まとめ・次のステップ {#summary}

今回はHTMLで作ったページにCSSを追加し、パソコン向けのデザインを整えました。小さな画面での表示は次の記事で調整します。

次のレスポンシブ編では、今回の style.css を引き続き使用します。ファイルをそのまま保存しておきましょう。

## 自分で作るのが難しいときは {#portfolio-template}

ポートフォリオサイトは自分で作ることもできますが、 HTMLやCSSを一から書いたり、デザインやページ構成を考えたりするには ある程度の時間が必要です。

「自分のサイトはほしいけれど、どこから作ればいいかわからない」 「デザインを一から考えるのが難しい」という場合は、 ポートフォリオ用のテンプレートを使う方法もあります。

テンプレートを使えば、あらかじめ用意されたページをもとに、 プロフィールや作品、文章、画像などを自分の内容に変更しながら サイトを作ることができます。

### テンプレートを使って、自分のサイトを作る

shizuki-studioでは、 HTMLとCSSで作られたポートフォリオサイトのテンプレートを 用意しています。

ファイルの編集方法からWeb上に公開するまでの手順をまとめた 説明書も付属しているため、 初めて自分のWebサイトを作る方にも使っていただけます。

まず試してみたい方は、[無料版ポートフォリオテンプレート](https://shizuki-studio.booth.pm/items/9321645) も利用できます。

自分の活動をまとめる場所がほしいと思ったら、 まずは小さなサイトから作ってみてください。 作品や活動と一緒に少しずつ更新していけば、 自分らしいポートフォリオサイトに育てていくことができます。
