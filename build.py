import sys, re
sys.path.insert(0, "/home/claude/build")
from common import *
import p_dm, p_dm3, p_other, p_city, p_misc, p_legal, p_content, p_pay, p_areas
OUT = "/home/claude/site/"
written = []
open(OUT + p_dm.PATH, "w").write(p_dm.build()); written.append(p_dm.PATH)
for f in p_dm3.PAGES + p_other.PAGES + p_city.PAGES + p_areas.PAGES + p_misc.PAGES + p_content.PAGES + p_pay.PAGES + p_legal.PAGES:
    path, html_ = f(); open(OUT + path, "w").write(html_); written.append(path)

# homepage (Coursera-style layout)
import p_home
_p, _h = p_home.build(); open(OUT + _p, 'w').write(_h)

sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
sm += f'  <url><loc>{BASE}</loc><lastmod>2026-12-09</lastmod></url>\n'
for p in [w for w in written if w not in ('thank-you.html', '404.html', 'payment-success.html')]:
    sm += f'  <url><loc>{BASE}{p}</loc><lastmod>2026-12-09</lastmod></url>\n'
sm += '</urlset>\n'
open(OUT + "sitemap.xml", "w").write(sm)
print("\n".join(written))

# cache-bust CSS/JS so phones and the CDN pick up changes
import hashlib, glob, os, re as _re
_site = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
_v = {f: hashlib.md5(open(os.path.join(_site, f), "rb").read()).hexdigest()[:8] for f in ("css/site.css", "js/site.js", "js/pay.js")}
for _h in glob.glob(os.path.join(_site, "*.html")):
    _s = open(_h, encoding="utf-8").read()
    for f, v in _v.items():
        _s = _re.sub(_re.escape(f) + r'(\?v=[0-9a-f]+)?"', f'{f}?v={v}"', _s)
    open(_h, "w", encoding="utf-8").write(_s)
print("cache-bust", _v)
