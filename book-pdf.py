"""Print book.html to book.pdf with Google Chrome, so the PDF has the tables, figures and maps of the website.

Run by render.sh. The code panels are opened first, because a closed panel would print without its code.
"""
import base64, io, pathlib, re, shutil, subprocess, sys, tempfile
from PIL import Image
here = pathlib.Path(__file__).resolve().parent
names = ['google-chrome', 'chromium', 'chromium-browser', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', r'C:\Program Files\Google\Chrome\Application\chrome.exe']
chrome = next((p for p in map(shutil.which, names) if p), None)
if not chrome: sys.exit('book.pdf was not built. Install Google Chrome and render again.')
add = '''<style>
.quarto-layout-row { display: block !important; }   /* maps side by side on a screen stand one above the other on a page */
.quarto-layout-cell { width: 100% !important; max-width: 100% !important; flex-basis: auto !important; }
@page { size: letter; margin: 20mm 18mm; }
@media print {
  body, main, main *:not(code):not(pre):not(code *):not(.math *):not(mjx-container *) { font-family: Arial, sans-serif !important; }
  html, body { font-size: 10.5pt !important; }
  #quarto-sidebar, #quarto-margin-sidebar, #quarto-header, .sidebar, .code-copy-button, .quarto-title-meta, #quarto-embedded-source-code-modal, .modal, .code-tools-button, .leaflet-control-zoom, .leaflet-control-layers-toggle { display: none !important; }
  #quarto-content, main, .page-columns { display: block !important; max-width: none !important; width: 100% !important; margin: 0 !important; padding: 0 !important; }
  details > summary { display: none !important; }
  pre, code, pre code { white-space: pre-wrap !important; overflow-wrap: anywhere; font-size: 8pt !important; }
  figure, img, table, .leaflet, .quarto-float { break-inside: avoid; }
  h1, h2, h3, h4 { break-after: avoid; }
}
</style>
<script>addEventListener('load', () => document.querySelectorAll('details').forEach(d => d.open = true));</script></head>'''
t = (here / 'book.html').read_text(encoding='utf-8')
# Pictures go in at 1,100 pixels wide, about 150 dots an inch, which keeps the file under GitHub's 100 MB limit
def shrink(m):
    im = Image.open(io.BytesIO(base64.b64decode(m[2])))
    if im.width <= 1100: return m[0]
    im = im.convert('RGBA'); flat = Image.new('RGB', im.size, 'white'); flat.paste(im, mask=im.getchannel('A'))
    out = io.BytesIO(); flat.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS).save(out, 'JPEG', quality=90)
    return 'data:image/jpeg;base64,' + base64.b64encode(out.getvalue()).decode()
t = re.sub(r'data:image/(png|webp|jpeg);base64,([A-Za-z0-9+/=]+)', shrink, t)
with tempfile.TemporaryDirectory() as tmp:
    page = pathlib.Path(tmp) / 'book.html'; page.write_text(t.replace('</head>', add, 1), encoding='utf-8')
    subprocess.run([chrome, '--headless=new', '--disable-gpu', '--no-sandbox', f'--user-data-dir={tmp}/profile', '--window-size=680,900', '--no-pdf-header-footer', '--generate-pdf-document-outline',
                    '--virtual-time-budget=40000', '--timeout=120000', f'--print-to-pdf={here / "book.pdf"}', page.as_uri()], check=True, capture_output=True, timeout=400)
print('book.pdf', round((here / 'book.pdf').stat().st_size / 1e6, 1), 'MB')
