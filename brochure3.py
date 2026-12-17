"""Brochure for the 3-month Advanced Digital Marketing with AI course (reuses brochure2 design)."""
import os
import brochure2 as B
from course3 import MODULES, MONTHS, PROJECTS

e, I, page = B.e, B.I, B.page
PDF = "/home/claude/out/Claude Institute Digital Marketing Brochure (3 months).pdf"
SITE_PDF = "/home/claude/site/brochures/claude-institute-digital-marketing-brochure.pdf"
TEL, WEB = B.TEL, B.WEB

pages = []
cover = B.pages[0].replace("SIX-MONTH CAREER PROGRAMME IN", "3-MONTH CAREER PROGRAMME IN").replace(
    "DIGITAL MARKETING<br>WITH GEN AI", "DIGITAL MARKETING<br>WITH GEN AI")
pages.append(cover)

who = [("user", "Working marketers", "Add AI, automation and AI search to your current skills."),
       ("award", "Students and graduates", "Start a digital marketing career from scratch."),
       ("chart", "Business owners", "Run your own Google, Meta and AI marketing."),
       ("brief", "Freelancers", "Offer higher-value AI and automation services.")]
pages.append(page(f'''<h2 class="big">Digital Marketing with Gen AI<br><span>in 3 months</span></h2>
<div class="about-hero"><div class="ah-ic">{I["spark"]}</div><div><b>About the programme</b><p>Claude Institute is a digital marketing training institute in Delhi NCR and part of Kingsgate Global Education. This live, project-based course starts from the basics. In 12 practical modules you learn AI-powered SEO, AI search (GEO), Google and Meta Ads, AI content and creative, no-code automation, AI agents and analytics.</p></div></div>
<h3>Who it is for</h3>
<div class="g2" style="margin-bottom:6mm">{"".join(f'<div class="box">{I[ic]}<b>{t}</b><p>{d}</p></div>' for ic, t, d in who)}</div>
<h3>Programme at a glance</h3>
<div class="glance">{"".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in [("3 months", "Duration"), ("12", "AI-focused modules"), ("3 + 1", "Projects + capstone"), ("Live online", "With Delhi NCR centre support"), ("Weekday / weekend", "Batches"), ("EMI", "Available")])}</div>
<div class="kg"><b>Part of Kingsgate Global Education</b><p>No prior marketing or technical experience is required. Every tool is taught step by step, with recordings of every class and mentor support between sessions.</p></div>'''))

pages.append(B.pages[2].replace('<b>24</b><span>Modules in 6 months</span>','<b>12</b><span>Modules in 3 months</span>').replace('<b>6</b><span>Live projects + capstone</span>','<b>3 + 1</b><span>Projects + capstone</span>'))  # institute numbers

def mod(i, m):
    mo, ic, name, summ, topics, tools, outs = m
    return f'''<div class="mod"><div class="mod-h">MODULE {i:02d} · {e(name).upper()}</div><p class="mod-s">{e(summ)}</p>
    <ul>{"".join(f"<li>{e(t)}</li>" for t in topics)}</ul><div class="mod-t">{"".join(f"<span>{e(t)}</span>" for t in tools)}</div></div>'''

for group in [(1, 2), (3,)]:
    blocks = ""
    for mo in group:
        items = [mod(i, m) for i, m in enumerate(MODULES, 1) if m[0] == mo]
        blocks += f'<div class="mo"><div class="mo-h">MONTH {mo} · {e(MONTHS[mo]).upper()}</div><div class="mo-g">{"".join(items)}</div></div>'
    title = "Months 1–2" if group == (1, 2) else "Month 3"
    extra = ""
    if group == (3,):
        extra = f'''<h3 class="w" style="margin-top:6mm">Tools you will use</h3><div class="tools2">{"".join(f'<span style="background:#fff;color:#123a2d">{t}</span>' for t in ["ChatGPT","Gemini","Claude","Perplexity","Google Ads","Meta Ads Manager","GA4","Tag Manager","Looker Studio","Search Console","Semrush","WordPress","Canva","CapCut","Mailchimp","HubSpot CRM","WhatsApp Business","Zapier","Make","n8n"])}</div>'''
    pages.append(page(f'<h2 class="big w">Course curriculum <span>{title}</span></h2><div class="cur">{blocks}</div>{extra}', "dark"))

pages.append(page(f'''<h2 class="big">Three live projects <span>plus a capstone</span></h2>
<div class="pj" style="grid-template-columns:1fr">{"".join(f'<div class="pj-c"><span class="pj-n">PROJECT {i}</span><b>{e(t)}</b><p class="pj-s">{e(sub)}</p><ul>{"".join(f"<li>{e(o)}</li>" for o in objs)}</ul></div>' for i, (ic, tint, t, sub, objs) in enumerate(PROJECTS, 1))}</div>
<div class="box" style="margin-top:5mm">{I["flag"]}<b>Capstone project</b><p>Build a complete AI-powered marketing plan for a real business, from research to channels, automation, budget and measurement, and present it for review.</p></div>'''))

inc = ["3 months of live online classes", "Recordings of every class", "12 AI-focused modules", "3 projects and a capstone",
       "Mentor feedback on every assignment", "Google and Meta certification prep", "Claude Institute certificate",
       "CV, LinkedIn and mock interview support", "Placement assistance through 100+ recruitment partners", "Support at our Delhi NCR centre"]
pages.append(page(f'''<h2 class="big">Programme fee and <span>what's included</span></h2>
<div class="fee"><div class="fee-h"><b>Digital Marketing Course with Gen AI</b><span>3 months · Weekday or weekend batch</span></div>
<div class="fee-l">{"".join(f'<div>{I["check"]}<span>{x}</span></div>' for x in inc)}</div>
<div class="fee-p"><span>Programme fee</span><b>Shared on your free counselling call</b><small>EMI available · Pay securely online by UPI, cards, net banking, wallets or EMI</small></div></div>
<div class="g2" style="margin-top:7mm"><div class="box">{I["cal"]}<b>Weekday or weekend batch</b><p>Live evening classes on weekdays, or Saturday and Sunday classes. Every class is recorded.</p></div>
<div class="box">{I["phone"]}<b>Book free counselling</b><p>Call {TEL} for the current fee, batch dates and EMI options.</p></div></div>'''))

pages.append(B.pages[-2])  # admission
pages.append(B.pages[-1])  # back cover

CSS = B.CSS + """
.ctab{width:100%;border-collapse:collapse;font-size:10pt}.ctab th,.ctab td{border-bottom:1px solid #dfe8e3;padding:3mm;text-align:left;vertical-align:top}
.ctab th{background:#123a2d;color:#fff}.ctab th.me{background:#1f9a6b}.ctab td.me{background:#eef6f1;font-weight:700}.ctab td:first-child{font-weight:700;color:#1f7a5b;width:30mm}
"""
pages = [p.replace('<div class="tag">Digital Marketing with Gen AI</div>', '<div class="tag">Digital Marketing with Gen AI · 3 months</div>') for p in pages]
doc = f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'
open(f"{B.OUT_DIR}/brochure3.html", "w").write(doc)

if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    import shutil
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        pg.goto(f"file://{B.OUT_DIR}/brochure3.html"); pg.wait_for_timeout(600)
        over = pg.evaluate("""()=>[...document.querySelectorAll('.pg')].map((s,i)=>{const c=s.querySelector('.pc')||s;const f=s.querySelector('.pf');
            const last=[...c.querySelectorAll('*')].reduce((m,x)=>Math.max(m,x.getBoundingClientRect().bottom),0);
            return [i+1, Math.round(last - (f?f.getBoundingClientRect().top:s.getBoundingClientRect().bottom))]}).filter(x=>x[1]>0)""")
        print("pages:", len(pages), "overflow:", over)
        pg.pdf(path=PDF, format="A4", print_background=True)
        b.close()
    shutil.copy(PDF, SITE_PDF)
    print(PDF, os.path.getsize(PDF) // 1024, "KB")
