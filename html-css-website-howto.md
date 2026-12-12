---
title: "初心者向け｜HTMLでWebサイトを作る方法【その1：HTML編】"
title_html: "初心者向け｜HTML・CSSで<br/>\n  Webサイトを作る方法<br/>\n  【その1：HTML編】"
slug: "html-website-howto"
category: "WEB"
date: "2026-09-20"
publish_at: "2026-09-20T09:00:00+09:00"
draft: false
card_description: "VS Codeを使ってHTMLでWebサイトを作る方法を、ポートフォリオサイトの制作を通して解説します。"
lead: "VS Codeを使って、1ページのポートフォリオサイトをHTMLで作ります。ファイルの準備からコードの入力、ブラウザでの確認まで、初めての方でも順番に進められるように解説します。"
seo_title: "HTMLでWebサイトを作る方法｜初心者向けポートフォリオ制作・コード付き"
seo_description: "HTML初心者向けに、VS Codeの準備、index.htmlの作成、見出し・リンク・作品紹介の書き方、ブラウザでの確認まで完成コード付きで解説します。"
og_description: "VS Codeを使ってHTMLでWebサイトを作る方法を、初心者向けに実際のコードと一緒に紹介します。"
summary_title: "この記事でわかること"
summary: [{"text": "この記事で作るWebサイト", "href": "#sample-site"}, {"text": "1. Webサイトを作るために必要なもの", "href": "#what-you-need"}, {"text": "2. VS Codeを準備する", "href": "#vscode"}, {"text": "3. Webサイト用のフォルダを作る", "href": "#create-folder"}, {"text": "4. HTMLを書いてWebページを作る", "href": "#write-html"}, {"text": "5. HTMLで作ったページを確認する", "href": "#browser-check"}, {"text": "次はCSSでデザインを整えよう", "href": "#next"}, {"text": "自分で作るのが難しいときは", "href": "#portfolio-template"}]
product_cta: true
---

前の記事「[ポートフォリオサイトには何を載せる？](portfolio-site-content.html)」で整理した内容を、今回はHTMLで形にします。まだ内容が決まっていない場合は、架空のクリエイターmioのサンプルをそのまま使って進めましょう。

## この記事で作るWebサイト {#sample-site}

今回は、その1〜その3の3つの記事を通して、 シンプルな1ページのポートフォリオサイトを作ります。

その1ではHTMLを使ってページの内容や基本構造を作り、 その2ではCSSでデザインを整え、その3ではスマートフォンでも見やすくします。

最終的に完成するサイトがこちらです。

<div class="article-screenshot">
<img alt="HTMLとCSSで作るポートフォリオサイトの完成イメージ" src="../images/sample-portfolio.png"/>
<p class="article-image-caption" style="margin-bottom: 40px;">
  その1〜その3を通して作成するポートフォリオサイトの完成イメージ
</p>
<img alt="HTMLだけで作成したポートフォリオサイト" src="../images/sample-portfolioHTML.png" style="margin-top: 40px;"/>
<p class="article-image-caption">
  その1で完成するHTMLだけのWebページ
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
<span>WORK</span>
<span>↓</span>
<span>ABOUT</span>
<span>↓</span>
<span>CONTACT</span>
</div>
</div>

今回は、最初にWORKで作品を見せて 「何を作っている人なのか」を伝え、 そのあとにABOUTで制作者について紹介する構成にしています。

ポートフォリオの目的によって必要な内容や順番は変わるため、 自分の活動に合わせて変更してみてください。

## 1. Webサイトを作るために必要なもの {#what-you-need}

HTMLとCSSでWebサイトを作るために、 特別な機材や有料のソフトは必要ありません。

今回は、次の3つを使ってWebサイトを作っていきます。

<div class="article-checklist">
<p class="article-checklist-title">
    用意するもの
  </p>
<ul>
<li>パソコン（Windows・MacどちらでもOK）</li>
<li>Google ChromeやSafariなどのWebブラウザ</li>
<li>Visual Studio Code（VS Code）</li>
</ul>
</div>

パソコンはWindows・Macのどちらでも問題ありません。 今回使用するVS Codeは、どちらの環境でも利用できます。

WebサイトのコードをVS Codeで編集し、 作ったページをChromeやSafariなどのブラウザで開いて 実際の表示を確認しながら制作していきます。

この記事では、Webサイトの内容や構造を作るためのHTMLを使います。 初めてコードを書く方でも進められるように、 実際のコードを確認しながらひとつずつ作っていきます。

記事内のコードはコピー＆ペーストして使うことができるので、 コードをすべて自分で入力する必要はありません。 まずはコードをコピーして実際に表示してみながら、 少しずつHTMLの仕組みを知っていきましょう。

HTMLはページの構造、CSSは見た目を担当します。今回はHTMLだけを完成させます。サーバーの契約や公開作業はまだ必要ありません。

## 2. VS Codeを準備する {#vscode}

Webサイトのコードを書くために、 今回はVisual Studio Code（VS Code）というコードエディターを使用します。

### VS Codeとは？

VS Codeは、HTMLやCSSなどのコードを 書いたり編集したりするために使えるコードエディターです。

無料で利用でき、WindowsやMacに対応しているため、 初めてWebサイトを作る方にも使いやすいツールです。

### VS Codeをインストールする

まずはVS Codeの公式サイトから、 使用しているパソコンに合ったものをダウンロードします。

<p><a href="https://code.visualstudio.com/">Visual Studio Code 公式サイト →</a></p>

ダウンロードしたファイルを開き、 画面の案内に沿ってインストールを進めましょう。

インストールが完了したらVS Codeを起動します。 これでWebサイトを作る準備は完了です。

## 3. Webサイト用のフォルダを作る {#create-folder}

VS Codeの準備ができたら、 Webサイトで使用するファイルをまとめて保存するためのフォルダを作ります。

今回は「sample-portfolio」という名前のフォルダを作ってみましょう。 デスクトップなど、自分がわかりやすい場所に作成してください。

### フォルダをVS Codeで開く

VS Codeを起動したら、 先ほど作成した「sample-portfolio」フォルダをVS Codeで開きます。

Macの場合は、画面上部のメニューバーから 「File」→「Open Folder...」を選択します。

Windowsの場合は、VS Codeの画面上部にある 「File」→「Open Folder...」を選択します。

フォルダを選択する画面が表示されたら、 作成した「sample-portfolio」フォルダを選んで開きます。

<div class="article-example">
<p class="article-example-title">
    sample-portfolioの中身
  </p>
<div class="article-file-tree">
<span>sample-portfolio/</span>
<span>├── index.html</span>
<span>├── style.css</span>
<span>└── images/</span>
</div>
</div>

### ファイルとフォルダを作成する

<p>VS Codeの左側にあるエクスプローラーで「sample-portfolio」を選び、新しいファイルのアイコンから <code>index.html</code> と <code>style.css</code> を1つずつ作ります。新しいフォルダのアイコンから <code>images</code> も作成しましょう。</p>

<p>ファイル名は半角英数字で入力します。<code>index.html.txt</code> になっていないか確認してください。今回は <code>style.css</code> は空のままで大丈夫です。</p>

ファイルを作るときは、エクスプローラーで一番上のフォルダを選んでください。3つが同じ階層にあることを確認しましょう。日本語表示の場合は「File」が「ファイル」、「Open Folder」が「フォルダーを開く」と表示されます。

### index.html

Webページの内容や構造を書くためのファイルです。 このファイルに見出しや文章、リンクなどを書いていきます。

### style.css

Webページのデザインを設定するためのファイルです。 文字の大きさや色、余白、レイアウトなどをここで調整します。

### imagesフォルダ

Webサイトで使用する画像を保存するためのフォルダです。 今回のサンプルでは画像を使わなくても制作できますが、 自分の作品画像などを追加するときに使用できます。

## 4. HTMLを書いてWebページを作る {#write-html}

ファイルの準備ができたら、 「index.html」を使ってWebページの内容を作っていきます。

HTMLでは、見出しや文章、リンクなどに 「タグ」と呼ばれる記号を付けることで、 ページの内容や構造をブラウザに伝えます。

VS Codeで「index.html」を開いて、 次のコードを入力してみましょう。

### HTMLの基本部分を書く

まずは、Webページの土台になるHTMLを書きます。 「index.html」に次のコードを入力してください。

```html
<!DOCTYPE html>
<html lang="ja">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">

  <title>mio portfolio</title>

  <link rel="stylesheet" href="style.css">
</head>

<body>

</body>

</html>
```

HTMLでは、基本的に「< >」で囲まれた 「タグ」を使ってページの構造を作ります。

今回のコードでは、 「head」の中にページのタイトルや文字コード、 CSSファイルなどの設定を書き、 「body」の中に実際にブラウザへ表示する内容を書いていきます。

「link」では、先ほど作成した「style.css」を このHTMLから読み込むように設定しています。 あとでCSSを書いたときに、ここで設定したファイルのデザインが Webページに反映されます。

今の段階ですべてのタグの意味を覚える必要はありません。 実際にページを作りながら、 少しずつHTMLの構造を確認していきましょう。

<div class="article-example"><p class="article-example-title">基本設定の役割</p><ul><li><code>DOCTYPE</code>：HTML文書であることを宣言する</li><li><code>lang="ja"</code>：ページの言語を日本語に設定する</li><li><code>charset="UTF-8"</code>：文字コードを指定する</li><li><code>viewport</code>：端末の画面幅に合わせるための基本設定</li><li><code>title</code>：ブラウザのタブなどに表示するページ名</li></ul></div>

### タグと属性の基本

<p>例えば <code>&lt;p&gt;こんにちは&lt;/p&gt;</code> は段落を表します。開始タグと終了タグの間に文章を書きます。ただし、<code>meta</code> や <code>link</code> のように終了タグが不要な要素もあります。</p>

<p><code>class</code> はCSSでデザインを指定するときに使う名前、<code>id</code> はページ内の特定の場所を識別する名前です。<code>href="#works"</code> のリンクは <code>id="works"</code> の要素へ移動します。次のCSS編でも同じ名前を使うので、サンプルの名前はそのままにしておきましょう。</p>

<div class="article-example"><p class="article-example-title">よく使うHTML要素</p><ul><li><code>h1</code>：ページの主見出し</li><li><code>h2</code>：各セクションの見出し</li><li><code>h3</code>：作品などの小見出し</li><li><code>p</code>：段落</li><li><code>a</code>：リンク（hrefで移動先を指定）</li><li><code>div</code>：内容をまとめる汎用的な要素</li><li><code>br</code>：改行</li></ul></div>

見出しの番号は文字の大きさではなく、内容の階層を表します。見た目は次のCSS編で調整します。

### HeaderとHeroを作る

次に、Webページに実際に表示する内容を作っていきます。

先ほど作ったHTMLの「<body>」と「</body>」の間に、 次のコードを追加してください。

```html
<header class="header">

  <a href="#" class="logo">
    mio
  </a>

  <nav class="nav">
    <a href="#works">WORK</a>
    <a href="#about">ABOUT</a>
    <a href="#contact">CONTACT</a>
  </nav>

</header>

<main>

  <section class="hero">

    <p class="hero-label">
      PORTFOLIO SITE
    </p>

    <h1>
      つくることを、<br>
      仕事にしています。
    </h1>

    <p class="hero-text">
      Webデザインを中心に活動する、<br>
      個人クリエイターのポートフォリオです。
    </p>

    <a href="#works" class="button">
      View WORK ↓
    </a>

  </section>

</main>
```

「header」には、サイト名とページ内を移動するための ナビゲーションを配置しています。

「main」は、そのページの中心となる内容をまとめるためのタグです。 今回はこの中に、WORK、ABOUT、CONTACTも順番に追加していきます。

最初に表示されるHeroには、 サイトを訪れた人に「何をしている人なのか」が伝わるように、 簡単な活動内容とWORKへのリンクを配置しています。

これ以降は、すでにある終了タグを消さず、その直前にコードを追加します。コード全体を毎回置き換える必要はありません。

### WORKを作る

次に、制作した作品を紹介するWORKを作ります。

先ほど作ったHeroの「</section>」のあと、 「</main>」の前に次のコードを追加してください。

```html
<section id="works" class="section works">

  <p class="section-label">WORK</p>

  <h2>制作したもの</h2>

  <p class="section-text">
    Webサイトやバナーなどを制作しています。
  </p>

  <div class="works-grid">

    <article class="work-card">

      <div class="work-image">
        <span>WORK 01</span>
      </div>

      <h3>Web Site Design</h3>

      <p>
        個人ショップをイメージした
        Webサイトのデザインです。
      </p>

    </article>

    <article class="work-card">

      <div class="work-image">
        <span>WORK 02</span>
      </div>

      <h3>Banner Design</h3>

      <p>
        SNSで使用することを想定した
        バナーデザインです。
      </p>

    </article>

  </div>

</section>
```

「section」は、ページの内容をテーマごとにまとめるために使用します。 今回はWORK全体をひとつのsectionとして作っています。

その中にある「article」は、 それぞれの作品をひとつのまとまりとして表しています。 今回はWebサイトとバナーの2つの作品を用意しました。

「id="works"」を設定しているため、 Headerの「WORK」やHeroの「View WORK」をクリックすると、 このWORKまで移動できるようになります。

今は作品画像の代わりに「WORK 01」「WORK 02」と表示しています。 自分のポートフォリオを作るときは、 あとから実際の作品画像に変更することもできます。

自分の画像を使う場合は、画像をimagesフォルダに保存し、例えば次のように記述できます。ただし、今回は後続のCSS編と同じ構造で進めるため、完成コードでは文字のプレースホルダーを維持します。

```html
<img src="images/work01.png" alt="春のポストカードのデザイン">
```

ファイル名は実際の画像に合わせ、altには画像の内容を簡潔に書きましょう。

### ABOUTを作る

次に、自分について紹介するABOUTを作ります。

WORKの「</section>」のあと、 「</main>」の前に次のコードを追加してください。

```html
<section id="about" class="section about">

  <p class="section-label">ABOUT</p>

  <h2>はじめまして、mioです。</h2>

  <p class="about-text">
    Webデザインを中心に、
    個人で制作活動をしています。
  </p>

  <p class="about-text">
    シンプルで使いやすく、
    見る人に伝わりやすいデザインを大切にしています。
  </p>

</section>
```

ABOUTでは、名前や活動内容、 制作で大切にしていることなどを簡単に紹介しています。

今回のサイトでは、最初にWORKで作品を見せて 「何をしている人なのか」を伝えたあとにABOUTを配置しています。 作品や活動に興味を持ってもらったあとで、 制作者自身についても知ってもらえる構成です。

自分のポートフォリオを作るときは、 経歴や使用できるツール、得意なことなど、 活動に合わせて内容を変更してみましょう。

### CONTACTを作る

次に、連絡先を掲載するCONTACTを作ります。

ABOUTの「</section>」のあと、 「</main>」の前に次のコードを追加してください。

```html
<section id="contact" class="section contact">

  <p class="section-label">CONTACT</p>

  <h2>お問い合わせはこちら</h2>

  <p class="section-text">
    制作についてのご相談は、
    メールからお気軽にご連絡ください。
  </p>

  <a
    href="mailto:example@example.com"
    class="button"
  >
    Mail →
  </a>

</section>
```

CONTACTには、サイトを見た人が連絡できるように メールへのリンクを用意しています。

「mailto:」のあとにメールアドレスを指定すると、 「Mail」をクリックしたときに、 パソコンやスマートフォンに設定されているメールアプリから メールを作成できます。

実際に自分のサイトを作るときは、 「example@example.com」の部分を 自分の問い合わせ用メールアドレスに変更してください。

### Footerを作る

最後に、ページの一番下に表示するFooterを作ります。

「</main>」のあと、 「</body>」の前に次のコードを追加してください。

```html
<footer class="footer">
  <p>© 2026 mio portfolio</p>
</footer>
```

Footerは、Webサイトの一番下に表示される部分です。 今回は、サイト名と著作権表記だけをシンプルに掲載しています。

### 完成したHTMLの全体を確認する

<p>ここまでのコードをまとめると、次のようになります。途中で追加する位置がわからなくなった場合は、下のコード全体で <code>index.html</code> の内容を置き換えてください。</p>

```html
<!DOCTYPE html>
<html lang="ja">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">

  <title>mio portfolio</title>

  <link rel="stylesheet" href="style.css">
</head>

<body>
<header class="header">

  <a href="#" class="logo">
    mio
  </a>

  <nav class="nav">
    <a href="#works">WORK</a>
    <a href="#about">ABOUT</a>
    <a href="#contact">CONTACT</a>
  </nav>

</header>

<main>

  <section class="hero">

    <p class="hero-label">
      PORTFOLIO SITE
    </p>

    <h1>
      つくることを、<br>
      仕事にしています。
    </h1>

    <p class="hero-text">
      Webデザインを中心に活動する、<br>
      個人クリエイターのポートフォリオです。
    </p>

    <a href="#works" class="button">
      View WORK ↓
    </a>

  </section>


<section id="works" class="section works">

  <p class="section-label">WORK</p>

  <h2>制作したもの</h2>

  <p class="section-text">
    Webサイトやバナーなどを制作しています。
  </p>

  <div class="works-grid">

    <article class="work-card">

      <div class="work-image">
        <span>WORK 01</span>
      </div>

      <h3>Web Site Design</h3>

      <p>
        個人ショップをイメージした
        Webサイトのデザインです。
      </p>

    </article>

    <article class="work-card">

      <div class="work-image">
        <span>WORK 02</span>
      </div>

      <h3>Banner Design</h3>

      <p>
        SNSで使用することを想定した
        バナーデザインです。
      </p>

    </article>

  </div>

</section>

<section id="about" class="section about">

  <p class="section-label">ABOUT</p>

  <h2>はじめまして、mioです。</h2>

  <p class="about-text">
    Webデザインを中心に、
    個人で制作活動をしています。
  </p>

  <p class="about-text">
    シンプルで使いやすく、
    見る人に伝わりやすいデザインを大切にしています。
  </p>

</section>

<section id="contact" class="section contact">

  <p class="section-label">CONTACT</p>

  <h2>お問い合わせはこちら</h2>

  <p class="section-text">
    制作についてのご相談は、
    メールからお気軽にご連絡ください。
  </p>

  <a
    href="mailto:example@example.com"
    class="button"
  >
    Mail →
  </a>

</section>

</main>

<footer class="footer">
  <p>© 2026 mio portfolio</p>
</footer>
</body>

</html>
```

## 5. HTMLで作ったページを確認する {#browser-check}

ここまでで、ポートフォリオサイトのHTMLが完成しました。 最後に、作成したWebページをブラウザで確認してみましょう。

### HTMLファイルを保存する

まずは、VS Codeで「index.html」を保存します。

Macの場合は「Command + S」、 Windowsの場合は「Ctrl + S」で保存できます。

### ブラウザでWebページを開く

「sample-portfolio」フォルダを開き、 中にある「index.html」をダブルクリックします。

ChromeやSafariなどのブラウザで、 作成したWebページが表示されます。

<div class="article-screenshot">
<img alt="HTMLだけで作成したポートフォリオサイト" src="../images/sample-portfolioHTML.png"/>
<p class="article-image-caption">
    HTMLを作成した時点のWebページ
  </p>
</div>

編集後は保存してからブラウザを再読み込みします。別のファイルを開いていないか、ブラウザのアドレス欄も確認しましょう。

### 表示とリンクを確認する

ブラウザでページを開いたら、 次の内容が表示されているか確認してみましょう。

<div class="article-checklist">
<p class="article-checklist-title">
    確認すること
  </p>
<ul>
<li>サイト名とメインの見出しが表示されている</li>
<li>WORK・ABOUT・CONTACTの内容が表示されている</li>
<li>ナビゲーションのリンクで各セクションへ移動できる</li>
<li>「View WORK」からWORKへ移動できる</li>
</ul>
</div>

HTMLだけでも、見出しや文章、リンクなどの内容は ブラウザに表示されます。

ただし、この段階ではまだデザインを設定していないため、 文字やリンクが並んだシンプルな見た目になっています。

### うまく表示されないときは

<ul><li>変更が反映されない場合は、ファイルを保存してブラウザを再読み込みします。</li><li>コードが文字として表示される場合は、ファイルの拡張子が <code>.html</code> か確認します。</li><li>ページ内リンクが動かない場合は、<code>href</code> と移動先の <code>id</code> が一致しているか確認します。</li><li>メールリンクは端末のメールアプリの設定に依存します。サンプルのアドレスには送信せず、公開前に自分の連絡先へ変更しましょう。</li></ul>

表示に問題がなければ、HTML編はこれで完成です。

<div class="article-example"><p class="article-example-title">学習用サンプル｜HTML編</p><p>HTMLのみ完成した状態。style.cssは空のファイルです。 自分で書いたコードとの比較や、次のステップの準備に使えます。</p><p><a href="../downloads/sample-portfolio-html.zip" download="sample-portfolio-html.zip">HTML編の完成サンプルをダウンロード（ZIP）</a></p><p>ZIPを解凍し、sample-portfolioフォルダをVS Codeで開いてください。自分の作業ファイルは上書きせず、別の場所に保存しましょう。</p></div>

## 次はCSSでデザインを整えよう {#next}

ここまでで、HTMLを使ってポートフォリオサイトの 内容と基本的な構造を作ることができました。

HTMLだけでもWebページとして表示できますが、 この段階ではまだ文字やリンクが並んだシンプルな見た目です。

次の記事では、今回作ったHTMLにCSSを追加して、 文字の大きさや色、余白、レイアウトなどを整えていきます。

WORKをカードとして横に並べたり、 Heroに背景色を付けたり、 ポートフォリオサイトのデザインを整えていきましょう。スマートフォン向けの調整は、その3のレスポンシブ編で行います。

次のSTEP 04へ進むときは、今回のindex.htmlと空のstyle.cssをそのまま残しておきましょう。記事末尾のシリーズナビゲーションから進めます。

## 自分で作るのが難しいときは {#portfolio-template}

ポートフォリオサイトは自分で作ることもできますが、 HTMLやCSSを一から書いたり、デザインやページ構成を考えたりするには ある程度の時間が必要です。

「自分のサイトはほしいけれど、どこから作ればいいかわからない」 「デザインを一から考えるのが難しい」という場合は、 ポートフォリオ用のテンプレートを使う方法もあります。

テンプレートを使えば、あらかじめ用意されたページをもとに、 プロフィールや作品、文章、画像などを自分の内容に変更しながら サイトを作ることができます。

まずは[無料版テンプレート](https://shizuki-studio.booth.pm/items/9321645)でファイルの編集を試すこともできます。

### テンプレートを使って、自分のサイトを作る

shizuki-studioでは、 HTMLとCSSで作られたポートフォリオサイトのテンプレートを 用意しています。

ファイルの編集方法からWeb上に公開するまでの手順をまとめた 説明書も付属しているため、 初めて自分のWebサイトを作る方にも使っていただけます。

自分の活動をまとめる場所がほしいと思ったら、 まずは小さなサイトから作ってみてください。 作品や活動と一緒に少しずつ更新していけば、 自分らしいポートフォリオサイトに育てていくことができます。
