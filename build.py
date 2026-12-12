#!/usr/bin/env python3
from pathlib import Path
from datetime import datetime
import html, json, re

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / 'content'
ARTICLES = ROOT / 'articles'
TEMPLATES = ROOT / 'templates'
BASE_URL = 'https://shizuki-studio.netlify.app'


def esc(v): return html.escape(str(v), quote=True)

def parse_frontmatter(text):
    if not text.startswith('---\n'):
        raise ValueError('front matter がありません')
    end = text.find('\n---\n', 4)
    if end < 0: raise ValueError('front matter の終端がありません')
    meta = {}
    for line in text[4:end].splitlines():
        if not line.strip() or line.lstrip().startswith('#'): continue
        key, sep, value = line.partition(':')
        if not sep: continue
        try: meta[key.strip()] = json.loads(value.strip())
        except json.JSONDecodeError: meta[key.strip()] = value.strip()
    return meta, text[end+5:].strip()


def inline(s):
    s=esc(s)
    s=re.sub(r'!\[([^]]*)\]\(([^ )]+)(?:\s+&quot;([^&]*)&quot;)?\)', lambda m:f'<img src="{m.group(2)}" alt="{m.group(1)}">', s)
    s=re.sub(r'\[([^]]+)\]\(([^ )]+)\)', r'<a href="\2">\1</a>', s)
    s=re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    s=re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    return s


def markdown_to_html(src):
    lines=src.splitlines(); out=[]; i=0
    while i<len(lines):
        line=lines[i]
        if not line.strip(): i+=1; continue
        if line.startswith('```'):
            lang=line[3:].strip(); i+=1; buf=[]
            while i<len(lines) and not lines[i].startswith('```'):
                buf.append(lines[i]); i+=1
            i+=1
            cls=f' class="language-{esc(lang)}"' if lang else ''
            out.append(f'<pre><code{cls}>{esc(chr(10).join(buf))}</code></pre>'); continue
        # raw HTML custom block: keep it unchanged until the opening tag is balanced
        if line.lstrip().startswith('<'):
            buf=[]; depth=0; started=False
            while i<len(lines):
                x=lines[i]; buf.append(x)
                for tag in ('div','aside','figure'):
                    depth += len(re.findall(rf'<{tag}(?:\s|>)',x)) - len(re.findall(rf'</{tag}>',x))
                if re.search(r'<(?:div|aside|figure)(?:\s|>)',x): started=True
                i+=1
                if started and depth<=0: break
                if not started and (i>=len(lines) or not lines[i].strip()): break
            out.append('\n'.join(buf)); continue
        m=re.match(r'^(#{2,4})\s+(.+?)(?:\s+\{#([\w-]+)\})?$',line)
        if m:
            level=len(m.group(1)); ident=f' id="{esc(m.group(3))}"' if m.group(3) else ''
            out.append(f'<h{level}{ident}>{inline(m.group(2))}</h{level}>'); i+=1; continue
        if re.match(r'^[-*]\s+',line):
            items=[]
            while i<len(lines) and re.match(r'^[-*]\s+',lines[i]):
                items.append(re.sub(r'^[-*]\s+','',lines[i])); i+=1
            out.append('<ul>'+''.join(f'<li>{inline(x)}</li>' for x in items)+'</ul>'); continue
        if re.match(r'^\d+\.\s+',line):
            items=[]
            while i<len(lines) and re.match(r'^\d+\.\s+',lines[i]):
                items.append(re.sub(r'^\d+\.\s+','',lines[i])); i+=1
            out.append('<ol>'+''.join(f'<li>{inline(x)}</li>' for x in items)+'</ol>'); continue
        # paragraph: join consecutive plain lines
        buf=[line.strip()]; i+=1
        while i<len(lines) and lines[i].strip() and not re.match(r'^(#{2,4})\s+|^```|^[-*]\s+|^\d+\.\s+|^\s*<',lines[i]):
            buf.append(lines[i].strip()); i+=1
        text=' '.join(buf)
        img_only=re.fullmatch(r'!\[([^]]*)\]\(([^ )]+)\)',text)
        if img_only:
            out.append(f'<div class="article-screenshot"><img src="{esc(img_only.group(2))}" alt="{esc(img_only.group(1))}"></div>')
        else: out.append(f'<p>{inline(text)}</p>')
    return '\n\n'.join(out)


def load_articles():
    rows=[]
    for p in CONTENT.glob('*.md'):
        if p.name.startswith('_'): continue
        meta,body=parse_frontmatter(p.read_text(encoding='utf-8'))
        required=['title','slug','date','publish_at','card_description','lead']
        missing=[x for x in required if not meta.get(x)]
        if missing: raise ValueError(f'{p.name}: 必須項目がありません: {", ".join(missing)}')
        meta['_body']=body; meta['_source']=p.name
        rows.append(meta)
    rows.sort(key=lambda x:x['publish_at'],reverse=True)
    return rows


def make_head(a):
    slug=a['slug']; seo=a.get('seo_title') or a['title']; desc=a.get('seo_description') or a['card_description']; og=a.get('og_description') or desc
    return f'''<head>\n<meta charset="UTF-8">\n<meta name="viewport" content="width=device-width, initial-scale=1.0">\n<title>{esc(seo)} | shizuki-studio</title>\n<meta name="description" content="{esc(desc)}">\n<meta property="og:title" content="{esc(seo)} | shizuki-studio">\n<meta property="og:description" content="{esc(og)}">\n<meta property="og:type" content="article">\n<meta property="og:url" content="{BASE_URL}/articles/{esc(slug)}.html">\n<meta property="og:image" content="{BASE_URL}/images/ogp.png">\n<meta property="og:site_name" content="shizuki-studio">\n<meta name="twitter:card" content="summary_large_image">\n<link rel="stylesheet" href="../style.css">\n<link rel="icon" type="image/png" href="../images/favicon.png">\n<link rel="canonical" href="{BASE_URL}/articles/{esc(slug)}.html">\n</head>'''


def summary_html(a):
    items=a.get('summary') or []
    if not items:return ''
    lis=[]
    for x in items:
        label=esc(x.get('text','')); href=x.get('href','')
        lis.append(f'<li><a href="{esc(href)}">{label}</a></li>' if href else f'<li>{label}</li>')
    return f'<div class="article-summary"><p class="article-summary-title">{esc(a.get("summary_title","この記事でわかること"))}</p><ul>{"".join(lis)}</ul></div>'


def guard(a):
    # Draft pages are generated for local preview, but blocked on the deployed site.
    draft='true' if a.get('draft') else 'false'; pub=esc(a['publish_at']); d=esc(a['date'].replace('-','.'))
    return f'''<script>\n(() => {{\n const isLocal = window.location.protocol === "file:";\n const isDraft = {draft};\n const publishDate = new Date("{pub}");\n if (!isLocal && (isDraft || new Date() < publishDate)) {{\n   document.body.innerHTML = `<main style="min-height:100vh;display:grid;place-items:center;padding:40px;text-align:center;font-family:sans-serif"><div><p style="margin-bottom:16px;font-size:13px;letter-spacing:.12em;color:#8aaebe">COMING SOON</p><h1 style="margin-bottom:20px;color:#596775">この記事はまだ公開されていません。</h1><p style="margin-bottom:30px;color:rgba(89,103,117,.68)">公開予定：{d}</p><p><a href="index.html" style="color:#8aaebe;text-decoration:none">Articlesへ戻る →</a></p></div></main>`;\n }}\n}})();\n</script>'''


def card(a,home=False,step=None):
    cls='home-article-card' if home else 'article-card'; met='home-article-meta' if home else 'article-card-meta'; read='home-article-read' if home else 'article-read'; h='h3' if home else 'h2'; prefix='articles/' if home else ''
    return f'''<a href="{prefix}{esc(a['slug'])}.html" class="{cls}" data-publish="{esc(a['publish_at'])}">\n<div class="{met}"><span>{esc((f'STEP {step:02d} · ' if step else '') + a.get('category','WEB'))}</span><time datetime="{esc(a['date'])}">{esc(a['date'].replace('-','.'))}</time></div>\n<{h}>{a.get('title_html') or esc(a['title'])}</{h}>\n<p>{esc(a['card_description'])}</p>\n<span class="{read}">記事を読む →</span>\n</a>'''




SERIES = [
    ('portfolio-site-howto','全体像'),
    ('portfolio-site-content','内容・構成'),
    ('html-website-howto','HTML'),
    ('css-website-howto','CSS'),
    ('responsive-website-howto','スマホ対応'),
    ('portfolio-site-checklist','公開前チェック'),
    ('website-publish-github-netlify','公開'),
]

SERIES_TITLE = 'はじめてのポートフォリオサイト制作'

def series_nav(a, articles, compact=False):
    by_slug = {x['slug']: x for x in articles}
    entries = [(slug, label) for slug, label in SERIES if slug in by_slug]
    slugs = [slug for slug, _ in entries]
    if a['slug'] not in slugs: return ''
    i = slugs.index(a['slug'])
    total = len(entries)
    steps = []
    for j, (slug, label) in enumerate(entries):
        current = j == i
        cls = 'series-step is-current' if current else 'series-step'
        inner = f'<span class="series-number">{j+1:02d}</span><span>{esc(label)}</span>'
        steps.append(f'<a class="{cls}" href="{esc(slug)}.html"'+(' aria-current="page"' if current else '')+f'>{inner}</a>')
    heading = f'<div class="series-heading"><p class="article-series-label">{SERIES_TITLE}</p><span class="series-count">STEP {i+1:02d} / {total:02d}</span></div>'
    pn = []
    for j, label in ((i-1, '← 前の記事'), (i+1, '次の記事 →')):
        if 0 <= j < total:
            item = by_slug[slugs[j]]
            pn.append(f'<a href="{esc(item["slug"])}.html"><span>{label}</span><strong>{esc(item["title"])}</strong></a>')
    bottom = '' if compact else '<div class="series-prev-next">'+''.join(pn)+'</div>'
    if not compact and i == total-1:
        bottom += '<p class="series-finish">これで制作から公開までの全ステップが完了です。</p>'
    cls = 'article-series series-compact' if compact else 'article-series'
    return f'<nav class="{cls}" aria-label="{SERIES_TITLE}：'+('学習順' if compact else '前後の記事')+'">'+heading+'<div class="series-steps">'+''.join(steps)+'</div>'+bottom+'</nav>'

def build():
    articles=load_articles(); tpl=(TEMPLATES/'article.html').read_text(encoding='utf-8'); product=(TEMPLATES/'product-cta.html').read_text(encoding='utf-8')
    for a in articles:
        page=tpl
        repl={'{{HEAD}}':make_head(a),'{{CATEGORY}}':esc(a.get('category','WEB')),'{{DATE}}':esc(a['date']),'{{DATE_DISPLAY}}':esc(a['date'].replace('-','.')),'{{TITLE_HTML}}':a.get('title_html') or esc(a['title']),'{{LEAD}}':esc(a['lead']),'{{SUMMARY}}':series_nav(a,articles,compact=True)+summary_html(a),'{{BODY}}':markdown_to_html(a['_body']),'{{SERIES_NAV}}':series_nav(a,articles),'{{PRODUCT}}':product if a.get('product_cta',True) else '','{{PUBLISH_GUARD}}':guard(a)}
        for k,v in repl.items(): page=page.replace(k,v)
        (ARTICLES/f"{a['slug']}.html").write_text(page,encoding='utf-8')
    visible=[a for a in articles if not a.get('draft')]
    by_slug={a['slug']:a for a in visible}
    series_cards='\n'.join(card(by_slug[slug],step=i) for i,(slug,_) in enumerate(SERIES,1) if slug in by_slug)
    others=[a for a in visible if a['slug'] not in dict(SERIES)]
    other_html='<section class="series-intro"><h2>その他の記事</h2></section><section class="articles-list">'+'\n'.join(card(a) for a in others)+'</section>' if others else ''
    idx=(TEMPLATES/'articles-index.html').read_text(encoding='utf-8').replace('{{ARTICLE_CARDS}}',series_cards).replace('{{OTHER_ARTICLES}}',other_html)
    (ARTICLES/'index.html').write_text(idx,encoding='utf-8')
    home=(TEMPLATES/'home.html').read_text(encoding='utf-8').replace('{{HOME_ARTICLES}}','\n'.join(card(a,True) for a in visible)+'''\n<script>\n(() => { const cards=[...document.querySelectorAll('.home-article-card')]; const now=new Date(); let shown=false; cards.forEach(card=>{ const ok=new Date(card.dataset.publish)<=now; card.style.display=(!shown&&ok)?'':'none'; if(ok&&!shown) shown=true; }); })();\n</script>''')
    (ROOT/'index.html').write_text(home,encoding='utf-8')
    print(f'更新完了: {len(articles)}記事を生成しました。')

if __name__=='__main__': build()
