---
title: "初心者向け｜作ったWebサイトを無料で公開する方法【GitHub・Netlify編】"
title_html: "初心者向け｜作ったWebサイトを無料で公開する方法【GitHub・Netlify編】"
slug: "website-publish-github-netlify"
category: "WEB"
date: "2026-10-31"
publish_at: "2026-10-31T09:00:00+09:00"
draft: false
card_description: "GitHubとNetlifyを使って、HTML・CSSで作ったWebサイトを無料で公開する方法を紹介します。"
lead: "HTML・CSSで作ったポートフォリオサイトを、GitHubとNetlifyを使って公開しましょう。ブラウザだけでファイルを登録し、公開URLを取得する方法から、公開後の更新まで順番に解説します。"
seo_title: "初心者向け｜作ったWebサイトを無料で公開する方法【GitHub・Netlify編】"
seo_description: "初心者向けにHTML・CSSで作ったWebサイトを無料で公開する方法を解説。GitHubにファイルを保存し、Netlifyと連携してサイトを公開するまでを紹介します。"
og_description: "初心者向けにHTML・CSSで作ったWebサイトを無料で公開する方法を解説。GitHubにファイルを保存し、Netlifyと連携してサイトを公開するまでを紹介します。"
summary_title: "この記事でわかること"
summary: [{"text": "GitHubとNetlifyとは？", "href": "#overview"}, {"text": "公開するファイルを準備する", "href": "#prepare"}, {"text": "1. GitHubにWebサイトを保存する", "href": "#github"}, {"text": "2. NetlifyでWebサイトを公開する", "href": "#netlify"}, {"text": "3. 公開されたサイトを確認する", "href": "#verify"}, {"text": "4. Webサイトを更新するには？", "href": "#update"}, {"text": "公開できないときに確認すること", "href": "#trouble"}, {"text": "これでWebサイト制作から公開まで完成", "href": "#complete"}]
product_cta: true
---

## GitHubとNetlifyとは？ {#overview}

シリーズの最終ステップです。HTML編・CSS編・レスポンシブ編で作った静的サイトを公開します。今回はターミナルやGitコマンドを使わず、ブラウザで操作する方法を紹介します。

GitHubはWebサイトのファイルを保存・管理できるサービス、Netlifyはそのファイルを使ってWebサイトを公開できるサービスです。

<div class="article-example"><p class="article-example-title">公開までの流れ</p><div class="article-example-flow"><span>パソコンで制作</span><span>↓</span><span>GitHubで管理</span><span>↓</span><span>Netlifyで公開</span></div></div>

<p><strong>パソコン → GitHub → Netlify → 公開されたWebサイト</strong> の順番で進めます。GitHubに保存しただけでは、今回の方法ではまだサイトは公開されません。Netlifyとの連携が必要です。</p>

小規模な静的サイトは無料プランの範囲で公開できます。ただし利用上限や料金体系は変更されることがあります。登録時に無料プランの条件を確認してください。独自ドメインの取得には別途費用がかかる場合があります。

<p>無料で始めたい場合は、<a href="https://www.netlify.com/pricing/">Netlifyの料金案内</a>で利用上限や超過時の扱いを確認し、無料プランを選びましょう。標準の netlify.app のURLを使えば、独自ドメインを購入する必要はありません。</p>

## 公開するファイルを準備する {#prepare}

これまでのHTML編・CSS編・レスポンシブ編で作ったファイルを一つのフォルダにまとめます。例えば次のような構成です。

```
sample-portfolio/
├── index.html
├── style.css
└── images/
    └── work01.jpg
```

画像名は実際のファイル名に合わせましょう。HTML内の画像パスが images/work01.jpg なら、同じ場所に同じ名前の画像が必要です。大文字と小文字も区別されます。

学習用サンプルでは作品画像の代わりに色付きの領域を使っているため、画像を追加していなければ images フォルダは不要です。index.html をブラウザで開き、保存した最新版が表示されることを確認しましょう。

<p>公開したくない個人情報、パスワード、APIキーなどは含めないでください。公開前には<a href="portfolio-site-checklist.html">公開前チェックリスト</a>も確認しましょう。</p>

## 1. GitHubにWebサイトを保存する {#github}

<p><a href="https://github.com/" rel="noopener noreferrer" target="_blank">GitHub公式サイト</a>を開き、アカウントを作成します。メール認証など、画面の案内に従って登録してください。</p>

### 新しいリポジトリを作る

リポジトリとは、サイトのファイルと変更履歴をまとめて管理する場所です。

初めての場合は、サイトごとにリポジトリを一つ作ると管理しやすくなります。ブランチとは変更履歴を管理する単位で、今回は通常 main を使います。

<ol><li>GitHubにログインし、新規リポジトリ作成画面（New repository）を開きます。</li><li>Repository name に sample-portfolio などの名前を入力します。</li><li>公開範囲を選びます。Public は誰でもファイルを閲覧でき、Private は許可された人だけが閲覧できます。Netlifyとの連携には対象リポジトリへのアクセス許可が必要です。</li><li>Create repository を選択します。</li></ol>

### ファイルをアップロードする

<ol><li>リポジトリの Add file → Upload files を選びます。空のリポジトリではファイルのアップロードを案内するリンクから進めます。</li><li>index.html、style.css、images フォルダなど、サイトに必要なファイルをアップロードします。</li><li>変更内容の説明を入力し、Commit changes を選択します。</li><li>リポジトリの一番上の階層に index.html があることを確認します。</li></ol>

Commit（コミット）とは、ファイルの変更を履歴として記録する操作です。アップロードしただけで終わらず、コミットまで行いましょう。

フォルダごとではなく、sample-portfolio の中身をアップロードします。GitHub上で index.html と style.css が同じ階層にあることを確認してください。Private リポジトリを使っても、Netlifyで公開したサイトが自動的に非公開になるわけではありません。

## 2. NetlifyでWebサイトを公開する {#netlify}

<p><a href="https://www.netlify.com/" rel="noopener noreferrer" target="_blank">Netlify公式サイト</a>でアカウントを作成します。GitHubアカウントを使って登録する方法もあります。</p>

<ol><li>管理画面から Add new project → Import an existing project に相当する項目を選びます。</li><li>GitHubを選択し、連携を許可します。</li><li>先ほど作った sample-portfolio リポジトリを選びます。表示されない場合はGitHub側の連携権限を確認してください。</li><li>デプロイ設定を確認し、公開を開始します。</li></ol>

### HTML・CSSサイトの設定例

今回のサイトはHTMLとCSSをそのまま配信するため、変換やコンパイルを行うビルド処理は不要です。

index.html がリポジトリ直下にある、ビルド不要のサイトの場合です。

<ul><li>Branch to deploy：main（実際のブランチ名に合わせる）</li><li>Base directory：空欄</li><li>Build command：空欄</li><li>Publish directory：.（リポジトリ直下）</li></ul>

デプロイとは、ファイルをWeb上で閲覧できる状態にすることです。完了後、管理画面に表示される https://〜.netlify.app のURLからアクセスできます。画面の名称や配置はサービスの更新によって変わる場合があります。

Publish directory は、公開する index.html が入っているフォルダを指定する項目です。例えばリポジトリ内の sample-portfolio フォルダに index.html がある場合は、Base directory が空欄なら Publish directory を sample-portfolio にします。今回の手順では直下に置くため . を指定します。

## 3. 公開されたサイトを確認する {#verify}

パソコンとスマートフォンの両方で公開URLを開きましょう。

<ul><li>トップページが表示される</li><li>CSSが反映され、画像が表示される</li><li>ナビゲーションや外部リンクが動く</li><li>スマートフォンで横スクロールが発生しない</li><li>HTTPSでアクセスできる</li></ul>

自分のパソコン上だけでなく、公開URLで確認することが大切です。問題がなければSNSやプロフィールにURLを掲載できます。

ログインしていないブラウザやシークレットウィンドウでも公開URLを開き、第三者から閲覧できることを確認しましょう。問い合わせ先や作品の公開許可も再確認してください。

## 4. Webサイトを更新するには？ {#update}

<ol><li>パソコンでHTMLやCSS、画像を修正します。</li><li>GitHubの同じリポジトリに変更したファイルをアップロードし、コミットします。</li><li>Netlifyのデプロイ画面で更新が完了するのを待ちます。</li><li>公開URLを開き、変更が反映されたことを確認します。</li></ol>

GitHubとの自動デプロイが有効であれば、公開対象ブランチの更新をきっかけにNetlifyが再デプロイします。通常は同じ公開URLを使い続けられます。

### 更新を試してみよう

例えば index.html の紹介文を一文変更し、同じファイル名・同じ階層でアップロードしてコミットします。Netlifyで新しいデプロイが成功したら公開URLを再読み込みしましょう。新しいリポジトリやプロジェクトを作る必要はありません。

ファイルを削除した場合はGitHub側でも削除をコミットしてください。アップロードだけでは不要になったファイルは自動で消えません。

## 公開できないときに確認すること {#trouble}

### 404エラーが表示される

公開ディレクトリの直下に index.html があるか確認します。サイトのフォルダを二重にアップロードしていないかも確認しましょう。

### CSSや画像が表示されない

ファイルがGitHubに存在するか、相対パスやファイル名の大文字・小文字が一致しているかを確認します。パソコン固有のファイルパスは使わないようにしましょう。

### 変更が反映されない

コミット先のブランチとNetlifyの公開対象ブランチが一致しているか、最新のデプロイが成功しているかを確認します。成功している場合はブラウザを再読み込みしましょう。

### デプロイに失敗する

Netlifyのデプロイログを開き、エラー内容と公開ディレクトリ、ビルド設定を確認します。

### リポジトリが選択できない

GitHubとNetlifyの連携設定で対象リポジトリへのアクセスが許可されているか確認します。必要なリポジトリだけに権限を付与する方法もあります。

### 無料プランの利用上限に達した

Netlifyの管理画面で利用状況とプランの条件を確認します。上限に達した場合の扱いは契約条件によって異なるため、料金が発生する操作を行う前に確認しましょう。

<p>詳しい操作や最新の画面については、<a href="https://docs.github.com/" rel="noopener noreferrer" target="_blank">GitHub公式ドキュメント</a>と<a href="https://docs.netlify.com/" rel="noopener noreferrer" target="_blank">Netlify公式ドキュメント</a>も参考にしてください。</p>

## これでWebサイト制作から公開まで完成 {#complete}

内容を決め、HTML・CSSで制作し、スマートフォン対応と公開前チェックをして、最後にWebへ公開できました。

<div class="article-checklist"><p class="article-checklist-title">シリーズの最終確認</p><ul><li>公開URLを取得した</li><li>パソコンとスマートフォンで閲覧できた</li><li>GitHubから更新できることを確認した</li></ul></div>

最初から完璧なサイトを作る必要はありません。公開したサイトに作品を追加したり、紹介文を見直したりしながら育てていきましょう。

<p>公開後も作品やプロフィールを更新しながら、自分の活動と一緒にサイトを育てていきましょう。シリーズ全体を振り返りたい方は<a href="portfolio-site-howto.html">ポートフォリオサイトの作り方</a>へ戻って確認できます。</p>


### テンプレートから始めたい方へ

<p>自分で一から作るのが難しい場合は、<a href="https://shizuki-studio.booth.pm/items/9321645">無料版ポートフォリオサイトテンプレート</a>から始める方法もあります。今回のシリーズで学んだ編集・公開の手順を活用できます。</p>
