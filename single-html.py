"""Join the rendered chapters of _book into one HTML file, with every style, script, font and image inside it.

Quarto runs this after each full render, through post-render in _quarto.yml, so _book holds the whole book
twice, as a Word file for co-authors and as one HTML file that shows the code and its output.
It needs beautifulsoup4 and pillow. The equation library and the text font are downloaded at each run.
"""
import sys, os, re, base64, io, mimetypes, posixpath, subprocess
book = os.environ.get('QUARTO_PROJECT_OUTPUT_DIR', '_book')
# A render of one chapter, or of the chapter Word files, leaves the single file alone
if os.path.basename(os.path.normpath(book)) != '_book' or ('QUARTO_PROJECT_OUTPUT_DIR' in os.environ and os.environ.get('QUARTO_PROJECT_RENDER_ALL') != '1'): sys.exit(0)
if not os.path.exists(os.path.join(book, 'index.html')): sys.exit(0)
try:
    import bs4, PIL
except ImportError:
    sys.exit('The single HTML file was not built. Run python3 -m pip install -r requirements.txt and render again.')
from concurrent.futures import ThreadPoolExecutor
from bs4 import BeautifulSoup
from PIL import Image
out = os.path.join(book, 'Remote-Sensing-of-Forest-Carbon-Accounting.html')
def get(u): return subprocess.run(['curl', '-sSfL', '--max-time', '60', '-A', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36', u], capture_output=True, check=True).stdout
Image.MAX_IMAGE_PIXELS = None
_nav = BeautifulSoup(open(os.path.join(book, 'index.html'), encoding='utf-8').read(), 'html.parser')
order = ['index.html'] + [p for p in dict.fromkeys(posixpath.normpath(a['href']) for a in _nav.select('#quarto-sidebar a[href]') if '.html' in a['href']) if p != 'index.html']
key = {p: f'p{i:02d}' for i, p in enumerate(order)}
def rd(p): return open(os.path.join(book, p), encoding='utf-8').read()
def isurl(u): return re.match(r'[a-z][a-z0-9+.-]*:|//', u, re.I)
def resolve(page, u): return posixpath.normpath(posixpath.join(posixpath.dirname(page), u))
def data(path, shrink=True):
    b = open(os.path.join(book, path), 'rb').read(); mt = mimetypes.guess_type(path)[0] or 'application/octet-stream'
    if path.lower().endswith('.woff'): mt = 'font/woff'
    if shrink and path.lower().endswith('.png') and len(b) > 300_000:
        im = Image.open(io.BytesIO(b)); im = im.convert('RGBA' if im.mode in ('RGBA','LA','P') else 'RGB')
        if max(im.size) < 16000:
            f = io.BytesIO(); im.save(f, 'WEBP', quality=90, method=2)
            if f.tell() < len(b): b, mt = f.getvalue(), 'image/webp'
    return f'data:{mt};base64,' + base64.b64encode(b).decode()
missing = []
def css(path):
    def u(m):
        x = m.group(1).strip('\'"')
        if isurl(x) or x.startswith('#'): return m.group(0)
        q = resolve(path, re.split('[?#]', x)[0])
        if not os.path.exists(os.path.join(book, q)): missing.append((path, x)); return m.group(0)
        return f'url("{data(q, False)}")'
    return re.sub(r'url\(([^)]+)\)', u, rd(path)).replace('</style', '<\\/style')
def pid(page, i): return i if i.startswith(('htmlwidget', 'ref-')) else f'{key[page]}-{i}'
soups = {p: BeautifulSoup(rd(p), 'html.parser') for p in order}
base = soups[order[1]]
# head: union of styles and scripts, in first-seen order
head, seen, remote = [], set(), []
for p in order:
    for t in soups[p].head.find_all(['link', 'script', 'style']):
        if t.name == 'link':
            if 'stylesheet' not in (t.get('rel') or []): continue
            k = t['href'] if isurl(t['href']) else resolve(p, t['href'])
            if k in seen: continue
            seen.add(k)
            if isurl(k): remote.append(k); continue
            a = f' id="{t["id"]}" data-mode="light"' if t.get('id') else ''
            head.append(f'<style{a}>{css(k)}</style>')
        elif t.name == 'script' and t.get('src'):
            k = t['src'] if isurl(t['src']) else resolve(p, t['src'])
            if k in seen or 'quarto-search' in k or 'polyfill' in k: continue
            seen.add(k)
            if 'mathjax' in k: head.append(('MJ',)); continue
            if isurl(k): remote.append(k); continue
            if k.endswith('tabsets.js'): continue
            js = rd(k)
            if k.endswith('quarto-html/quarto.js'):
                tab = re.sub(r'^export function init', 'function init', rd('site_libs/quarto-html/tabsets/tabsets.js'), flags=re.M)
                js = 'const tabsets=(()=>{' + tab + '\nreturn {init};})();\n' + re.sub(r'^import \* as tabsets.*$', '', js, flags=re.M)
            ty = ' type="module"' if t.get('type') == 'module' else ''
            head.append(f'<script{ty}>' + js.replace('</script', '<\\/script') + '</script>')
        else:
            if t.get('id') == 'quarto-search-options': continue
            s = str(t)
            if s not in seen: seen.add(s); head.append(s)
mjs = '<script>' + get('https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg-full.js').decode().replace('</script', '<\\/script') + '</script>'
head = [mjs if isinstance(h, tuple) else h for h in head]
# chapters
def link(page, u):
    if u.startswith('#'): return u if u == '#' else '#' + pid(page, u[1:])
    if isurl(u) or not u: return u
    f, _, h = u.partition('#'); q = resolve(page, f)
    if q in key: return '#' + (pid(q, h) if h else key[q])
    return None
imgs, body, toc, dead = [], [], [], []
for p in order:
    m = soups[p].find('main')
    for t in m.select('.code-tools-button, .dropdown-menu, #quarto-embedded-source-code-modal'): t.decompose()
    for r in m.select('#refs'):
        if p != order[-1]: r.decompose()
    for t in m.find_all(True):
        a = t.attrs
        if 'id' in a: a['id'] = pid(p, a['id'])
        for n in ('aria-controls', 'aria-labelledby', 'aria-describedby', 'for'):
            if n in a and isinstance(a[n], str) and a[n]: a[n] = ' '.join(pid(p, x) for x in a[n].split())
        for n in ('data-bs-target', 'data-scroll-target'):
            if a.get(n, '').startswith('#'): a[n] = '#' + pid(p, a[n][1:])
        if 'data-anchor-id' in a: a['data-anchor-id'] = pid(p, a['data-anchor-id'])
        if t.name == 'a' and 'href' in a:
            v = link(p, a['href'])
            if v is None: dead.append((p, a['href'])); v = '#' if not a.get('href') else None
            if v is None: del a['href']
            else: a['href'] = v
        if t.name in ('img', 'source') and a.get('src') and not isurl(a['src']): imgs.append((t, resolve(p, a['src'])))
    title = m.find('h1'); name = title.get_text(' ', strip=True) if title else 'Preface'
    name = re.sub(r'\s+', ' ', name)
    if p == 'index.html': name = 'Preface'
    subs = ''.join(f'<li><a class="nav-link" href="#{s["id"]}" data-scroll-target="#{s["id"]}">{re.sub(chr(10)," ",s.find("h2").get_text(" ",strip=True))}</a></li>' for s in m.select('section.level2') if s.get('id') and s.find('h2'))
    toc.append(f'<li><a class="nav-link" href="#{key[p]}" data-scroll-target="#{key[p]}">{name}</a>' + (f'<ul class="collapse">{subs}</ul>' if subs else '') + '</li>')
    m.name = 'section'; m['id'] = key[p]; m['class'] = 'book-chapter'
    body.append(m)
lost = [q for _, q in imgs if not os.path.exists(os.path.join(book, q))]
paths = sorted({q for _, q in imgs} - set(lost))
with ThreadPoolExecutor(3) as ex: uri = dict(zip(paths, ex.map(data, paths)))
for t, q in imgs:
    if q in uri: t['src'] = uri[q]
# left sidebar
side = base.find(id='quarto-sidebar')
for t in side.select('.sidebar-search, #quarto-search, [role=search]'): t.decompose()
for a in side.find_all('a', href=True): a['href'] = link(order[1], a['href']) or '#'
for t in side.select('.active'): t['class'] = [c for c in t['class'] if c != 'active']
after = [str(s) for s in base.find_all('script', id='quarto-html-after-body')]
title = soups['index.html'].title.get_text()
html = ['<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">', f'<title>{title}</title>', *head,
 '<style>.book-chapter{padding-bottom:3rem;margin-bottom:3rem;border-bottom:1px solid #dee2e6}</style></head>',
 '<body class="nav-sidebar floating quarto-light"><div id="quarto-content" class="quarto-container page-columns page-rows-contents page-layout-article">',
 str(side), '<div id="quarto-sidebar-glass" class="quarto-sidebar-collapse-item"></div>',
 '<div id="quarto-margin-sidebar" class="sidebar margin-sidebar"><nav id="TOC" role="doc-toc" class="toc-active"><h2 id="toc-title">Table of contents</h2><ul>', *toc, '</ul></nav></div>',
 '<main class="content" id="quarto-document-content">', *[str(b) for b in body], '</main>', *after, '</div></body></html>']
h = '\n'.join(html)
# the text font
def imp(m):
    c=get(m.group(1).replace('&amp;','&')).decode()
    blocks=re.findall(r'/\* ([\w-]+) \*/\s*(@font-face \{.*?\})',c,re.S)
    keep=[b for n,b in blocks if n in('latin','latin-ext')]
    return ''.join(re.sub(r'url\((https:[^)]+)\)',lambda u:'url(data:font/woff2;base64,'+base64.b64encode(get(u.group(1))).decode()+')',b) for b in keep)
pat=r'@import\s*(?:url\()?["\']?(https://fonts\.googleapis\.com/[^"\')]+)["\']?\)?;'
fonts=[]; h=re.sub(pat,lambda m:(fonts.append(imp(m)),'')[1],h)
h=h.replace('</title>','</title><style>'+''.join(fonts)+'</style>',1)
lost += [x for _, x in missing]
open(out, 'w', encoding='utf-8').write(h)
print('Single HTML file', out, round(len(h.encode()) / 1e6, 1), 'MB,', len(order), 'pages.', f'Missing {lost}' if lost or dead else 'Nothing missing.', dead[:5] or '')
