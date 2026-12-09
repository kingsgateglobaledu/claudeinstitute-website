import sys, html, os
sys.path.insert(0, "/home/claude/build")
from syllabus import DM_MODULES, MONTH_TITLES, DA_MODULES
from p_dm import READY, CERT_STAGES, PROJECTS, TOOLS, SKILLS
from common import TEL_D, EMAIL, MARK
from playwright.sync_api import sync_playwright

e = lambda s: html.escape(s)
OUT = "/home/claude/site/brochures/"
os.makedirs(OUT, exist_ok=True)

CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box}
body{margin:0;font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;color:#1f1f1f;font-size:10.5pt;line-height:1.45}
.pg{width:210mm;height:297mm;overflow:hidden;padding:16mm 15mm;page-break-after:always;position:relative;background:#fff}
.cover{background:#1f7a5b;color:#fff;display:flex;flex-direction:column;justify-content:space-between}
.brand{display:flex;align-items:center;gap:10px;font-weight:700;font-size:16pt}
.brand svg{width:46px;height:46px}
.cover .brand svg{background:#fff;border-radius:50%;padding:2px}
.brand small{display:block;font-weight:400;font-size:8pt;letter-spacing:.4em}
.cover h1{font-size:34pt;line-height:1.05;margin:0 0 10px}
.cover .gold{color:#f4b943}
.cover p{font-size:13pt;color:#e3efe9;max-width:150mm}
.facts{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:18px}
.facts div{background:rgba(255,255,255,.12);border-radius:10px;padding:12px}
.facts b{display:block;font-size:17pt;color:#f4b943}
.cover .foot{font-size:10pt;color:#e3efe9}
h2{font-size:17pt;margin:0 0 8px;color:#1f7a5b}
h3{font-size:11.5pt;margin:0 0 3px}
.sub{color:#555;margin:0 0 12px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:8px 14px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.box{border:1px solid #e4ded2;border-radius:8px;padding:9px 11px;break-inside:avoid}
.box p{margin:0;color:#4a4a4a;font-size:9.5pt}
.mh{background:#faf3e9;border-left:5px solid #f4b943;padding:5px 10px;font-weight:700;margin:10px 0 6px;font-size:10.5pt}
.mod{border:1px solid #e4ded2;border-radius:8px;padding:7px 10px;break-inside:avoid}
.mod b{color:#1f7a5b}
.mod ul{margin:3px 0 0;padding-left:15px;font-size:8.8pt;color:#4a4a4a;columns:2;column-gap:14px}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:8px 0 4px}
.stats div{background:#e7f2ed;border-radius:8px;padding:10px;text-align:center}
.stats b{display:block;font-size:16pt;color:#1f7a5b}
.note{font-size:8pt;color:#666}
.path{display:grid;grid-template-columns:repeat(5,1fr);gap:6px}
.path div{background:#e7f2ed;border-radius:8px;padding:8px;font-size:9pt}
.path div:last-child{background:#1f7a5b;color:#fff}
.path b{display:block;color:#8a6200;font-size:8pt}
.path div:last-child b{color:#f4b943}
.pill{display:inline-block;border:1px solid #e4ded2;border-radius:99px;padding:3px 9px;margin:0 4px 5px 0;font-size:9pt}
.cta{background:#1f7a5b;color:#fff;border-radius:12px;padding:16px;margin-top:12px}
.cta b{color:#f4b943}
.pfoot{position:absolute;bottom:9mm;left:15mm;right:15mm;font-size:8pt;color:#888;display:flex;justify-content:space-between}
"""

brand = f'<div class="brand">{MARK}<div>Claude<small>INSTITUTE</small></div></div>'
pfoot = lambda n: f'<div class="pfoot"><span>Claude Institute · {TEL_D} · {EMAIL}</span><span>{n}</span></div>'


def dm():
    months = []
    i = 0
    for m in range(1, 7):
        mods = []
        for (mm, name, summ, topics) in DM_MODULES:
            pass
        mm_mods = [x for x in DM_MODULES if x[0] == m]
        boxes = []
        for (_, name, summ, topics) in mm_mods:
            i += 1
            boxes.append(f'<div class="mod"><b>{i:02d} · {e(name)}</b><ul>{"".join(f"<li>{e(t)}</li>" for t in topics)}</ul></div>')
        months.append(f'<div class="mh">Month {m}: {e(MONTH_TITLES[m])}</div><div class="grid2">{"".join(boxes)}</div>')
    topics = sum(len(x[3]) for x in DM_MODULES)
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<section class="pg cover">
  {brand}
  <div>
    <p style="font-size:11pt;color:#f4b943;font-weight:700;letter-spacing:.06em">COURSE BROCHURE</p>
    <h1>Advanced Digital Marketing <span class="gold">Course with AI</span></h1>
    <p>A six-month, live, project-based programme that takes you from beginner to job-ready in SEO, AI search, Google Ads, Meta Ads, social media, email, e-commerce and analytics.</p>
    <div class="facts">
      <div><b>6 months</b>Duration</div><div><b>{len(DM_MODULES)} modules</b>{topics}+ topics</div><div><b>6 projects</b>Portfolio + capstone</div>
      <div><b>Live online</b>+ Delhi NCR support</div><div><b>2 batches</b>Weekday or weekend</div><div><b>5 stages</b>Certification path</div>
    </div>
  </div>
  <div class="foot">Call {TEL_D} · {EMAIL} · www.claudeinstitute.in<br>A Kingsgate Global Education company</div>
</section>

<section class="pg">
  {brand}
  <h2 style="margin-top:14px">About the course</h2>
  <p>The Advanced Digital Marketing Course at Claude Institute teaches you to plan, run and measure marketing across search, AI search, paid ads, social media, email and e-commerce. It suits students, graduates, working professionals, business owners and freelancers. No prior experience is needed.</p>
  <h2 style="margin-top:16px">Placement record</h2>
  <div class="stats"><div><b>95%</b>Placement rate</div><div><b>₹25 LPA</b>Highest CTC</div><div><b>100+</b>Recruitment partners</div><div><b>2500+</b>Students trained</div></div>
  <p class="note">Based on Claude Institute placement records. Placement depends on course completion, attendance and the learner's own effort.</p>
  <h2 style="margin-top:16px">Designed for employment: the R.E.A.D.Y. method</h2>
  <div class="grid2">{"".join(f'<div class="box"><h3>{l} · {e(t)}</h3><p>{e(d)}</p></div>' for l, t, d in READY)}</div>
  <h2 style="margin-top:16px">Career support</h2>
  <div class="grid2"><div class="box"><h3>Portfolio review</h3><p>Polish and present your best projects.</p></div><div class="box"><h3>CV and LinkedIn</h3><p>A makeover that highlights your new skills.</p></div><div class="box"><h3>Mock interviews</h3><p>Practise common interview questions with feedback.</p></div><div class="box"><h3>Job-search plan</h3><p>Guidance on roles and companies that fit your goals.</p></div></div>
  {pfoot(2)}
</section>

<section class="pg">
  <h2>Skills you will master</h2>
  <div class="grid3">{"".join(f'<div class="box"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for _, t, _tag, d in SKILLS)}</div>
  <h2 style="margin-top:16px">Tools you will work with</h2>
  <p>{"".join(f'<span class="pill">{e(t)}</span>' for t in TOOLS)}</p>
  <h2 style="margin-top:12px">Live projects for your portfolio</h2>
  <div class="grid3">{"".join(f'<div class="box"><h3>{i:02d} · {e(t)}</h3><p>{e(d)}</p></div>' for i, (_ic, _tn, t, d, _o) in enumerate(PROJECTS, 1))}</div>
  {pfoot(3)}
</section>

<section class="pg">
  <h2>Detailed syllabus: {len(DM_MODULES)} modules in 6 months</h2>
  <p class="sub">Month-by-month modules with the topics covered in each.</p>
  {"".join(months[:2])}
  {pfoot(4)}
</section>
<section class="pg">
  {"".join(months[2:4])}
  {pfoot(5)}
</section>
<section class="pg">
  {"".join(months[4:])}
  {pfoot(6)}
</section>

<section class="pg">
  <h2>5-stage certification path</h2>
  <div class="path">{"".join(f'<div><b>STAGE {i}</b>{e(t)}</div>' for i, (t, d) in enumerate(CERT_STAGES, 1))}</div>
  <p class="note" style="margin-top:6px">Google, HubSpot and Meta certifications are issued by those companies, not by Claude Institute.</p>
  <h2 style="margin-top:14px">Batches and programme options</h2>
  <div class="grid2">
    <div class="box"><h3>Weekday batch</h3><p>Live evening classes on weekdays.</p></div>
    <div class="box"><h3>Weekend batch</h3><p>Live classes on Saturday and Sunday.</p></div>
    <div class="box"><h3>Live Online</h3><p>Live classes you can join from home. Recordings, assignments, projects, certification prep and career support.</p></div>
    <div class="box"><h3>Online + Delhi NCR centre support</h3><p>Everything in Live Online, plus in-person support at our Delhi NCR centre.</p></div>
  </div>
  <p class="note">Fees and exact batch timings are shared by your counsellor. Ask about instalment options.</p>
  <h2 style="margin-top:14px">Admission process</h2>
  <div class="grid2">
    <div class="box"><h3>1 · Free counselling</h3><p>Discuss your goals and questions with a counsellor.</p></div>
    <div class="box"><h3>2 · Choose your batch</h3><p>Weekday or weekend, online or Delhi NCR support.</p></div>
    <div class="box"><h3>3 · Enrol</h3><p>Complete registration and fee payment.</p></div>
    <div class="box"><h3>4 · Start learning</h3><p>Join orientation and begin Module 01.</p></div>
  </div>
  <div class="cta"><b>Talk to a counsellor today</b><br>Call {TEL_D} · Email {EMAIL} · www.claudeinstitute.in<br>Instagram and Facebook: @claude.institute</div>
  {pfoot(7)}
</section>
</body></html>"""


def da():
    mods = "".join(f'<div class="mod"><b>{i:02d} · {e(n)}</b><ul>{"".join(f"<li>{e(t)}</li>" for t in ts)}</ul></div>' for i, (n, ts) in enumerate(DA_MODULES, 1))
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<section class="pg cover">
  {brand}
  <div>
    <p style="font-size:11pt;color:#f4b943;font-weight:700;letter-spacing:.06em">COURSE BROCHURE</p>
    <h1>Data Analytics <span class="gold">Course</span></h1>
    <p>Learn to clean data, find patterns and present clear answers with Excel, SQL, Python and Power BI, through live classes and real datasets.</p>
    <div class="facts"><div><b>{len(DA_MODULES)} modules</b>Live classes</div><div><b>3 projects</b>For your portfolio</div><div><b>Live online</b>+ Delhi NCR support</div></div>
  </div>
  <div class="foot">Call {TEL_D} · {EMAIL} · www.claudeinstitute.in<br>A Kingsgate Global Education company</div>
</section>
<section class="pg">
  {brand}
  <h2 style="margin-top:14px">Syllabus</h2>
  <div class="grid2">{mods}</div>
  <h2 style="margin-top:14px">Tools</h2>
  <p>{"".join(f'<span class="pill">{t}</span>' for t in ["Excel","Google Sheets","SQL","Python (pandas)","Power BI","Looker Studio","AI assistants"])}</p>
  <h2 style="margin-top:10px">Portfolio projects</h2>
  <div class="grid3"><div class="box"><h3>Sales dashboard</h3><p>Interactive Power BI report for a retail business.</p></div><div class="box"><h3>Customer analysis</h3><p>Answer business questions with SQL.</p></div><div class="box"><h3>Campaign analysis</h3><p>Use Python to compare marketing channels.</p></div></div>
  <p class="note" style="margin-top:8px">Duration, batches and fees are shared by your counsellor for each intake.</p>
  <div class="cta"><b>Talk to a counsellor today</b><br>Call {TEL_D} · Email {EMAIL} · www.claudeinstitute.in</div>
  {pfoot(2)}
</section></body></html>"""


with sync_playwright() as p:
    b = p.chromium.launch()
    for name, fn in [("claude-institute-digital-marketing-brochure", dm)]:
        pg = b.new_page()
        pg.set_content(fn(), wait_until="load")
        pg.pdf(path=OUT + name + ".pdf", format="A4", print_background=True, margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
        print(name, os.path.getsize(OUT + name + ".pdf") // 1024, "KB")
    b.close()
