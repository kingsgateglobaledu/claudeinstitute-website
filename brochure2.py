"""Claude Institute vertical brochure (A4, multi-page), rendered to PDF with Playwright."""
import os, shutil, html
from syllabus import DM_MODULES, DM_EXTRA
from course3 import MONTHS as MONTH_TITLES
from p_dm import PROJECTS
from common import MARK

OUT_DIR = "/tmp/brochure2"
PDF = "/home/claude/out/Claude Institute Digital Marketing Brochure.pdf"
os.makedirs(OUT_DIR, exist_ok=True); os.makedirs(os.path.dirname(PDF), exist_ok=True)
for f in os.listdir("/home/claude/site/logos"):
    shutil.copy(f"/home/claude/site/logos/{f}", f"{OUT_DIR}/{f}")
shutil.copy("/home/claude/site/logo.png", f"{OUT_DIR}/logo.png")

def e(s): return html.escape(str(s))

TEL = "+91 78678 48484"; WEB = "www.claudeinstitute.in"; MAIL = "info@claudeinstitute.in"

def svg(p, size=26):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'
I = {
 "book": svg('<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5z"/><path d="M8 7h8M8 11h6"/>'),
 "user": svg('<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-7 8-7s8 3 8 7"/>'),
 "layers": svg('<path d="M12 2l10 5-10 5L2 7z"/><path d="M2 12l10 5 10-5M2 17l10 5 10-5"/>'),
 "wifi": svg('<path d="M5 12.5a10 10 0 0 1 14 0M8.5 16a5 5 0 0 1 7 0M2 9a15 15 0 0 1 20 0"/><circle cx="12" cy="19.5" r="1"/>'),
 "tool": svg('<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18v3h3l6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.5-.6-.6-2.5z"/>'),
 "brief": svg('<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>'),
 "spark": svg('<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 3v4M17 5h4"/>'),
 "check": svg('<path d="M20 6L9 17l-5-5"/>', 16),
 "phone": svg('<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>', 18),
 "case": svg('<path d="M9 5h6M9 3h6v4H9z"/><rect x="4" y="5" width="16" height="16" rx="2"/><path d="M8 12h8M8 16h5"/>'),
 "hands": svg('<path d="M7 11V6a2 2 0 0 1 4 0v5M11 10V4a2 2 0 0 1 4 0v6M15 10V6a2 2 0 0 1 4 0v8a7 7 0 0 1-7 7h-1a7 7 0 0 1-6-3.5L3 14a2 2 0 0 1 3.4-2L7 13"/>'),
 "task": svg('<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8l1.5 1.5L13 7M9 14h6M9 17h4"/>'),
 "flag": svg('<path d="M4 21V4M4 4h12l-2 4 2 4H4"/>'),
 "chat": svg('<path d="M21 12a8 8 0 0 1-11.6 7.1L3 21l1.9-6.4A8 8 0 1 1 21 12z"/>'),
 "star": svg('<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>'),
 "cal": svg('<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/>'),
 "play": svg('<rect x="2" y="5" width="20" height="14" rx="3"/><path d="M10 9l5 3-5 3z"/>'),
 "home": svg('<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>'),
 "search": svg('<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/>'),
 "mega": svg('<path d="M3 11v2a1 1 0 0 0 1 1h2l5 4V6L6 10H4a1 1 0 0 0-1 1zM15 9a3 3 0 0 1 0 6"/>'),
 "share": svg('<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/>'),
 "mail": svg('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>'),
 "chart": svg('<path d="M3 3v18h18"/><path d="M7 15l4-4 3 3 5-6"/>'),
 "cart": svg('<path d="M6 6h15l-1.5 9h-12z"/><path d="M6 6L5 3H2"/><circle cx="9" cy="20" r="1.5"/><circle cx="18" cy="20" r="1.5"/>'),
 "cpu": svg('<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>'),
 "film": svg('<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M7 3v18M17 3v18M3 8h4M3 16h4M17 8h4M17 16h4"/>'),
 "rupee": svg('<path d="M6 4h12M6 9h12M14 20L6 13h3a4 4 0 0 0 0-9"/>'),
 "award": svg('<circle cx="12" cy="9" r="6"/><path d="M8.5 14L7 22l5-3 5 3-1.5-8"/>'),
}

LOGOS = {"Google Ads": "google-ads.webp", "Meta Ads Manager": "meta.webp", "Google Analytics 4": "google-analytics.webp",
         "Search Console": "search-console.webp", "Tag Manager": "tag-manager.webp", "Looker Studio": "looker-studio.webp",
         "Semrush": "semrush.webp", "WordPress": "wordpress.webp", "Canva": "canva.webp", "CapCut": "capcut.webp",
         "ChatGPT": "chatgpt.webp", "Gemini": "gemini.webp", "Claude": "claude.webp", "Mailchimp": "mailchimp.webp"}

def head(dark=False):
    return f'''<div class="ph"><div class="brand"><img src="logo.png" alt=""><div><b>CLAUDE INSTITUTE</b><span>Delhi NCR · Live online + centre</span></div></div>
    <div class="tag">Digital Marketing with Gen AI</div></div>'''

def foot():
    return f'<div class="pf"><span>{I["phone"]} {TEL}</span><span>{WEB}</span></div>'

def page(body, cls="light"):
    return f'<section class="pg {cls}">{head(cls != "light")}<div class="pc">{body}</div>{foot()}</section>'

pages = []

# 1 cover
pages.append(f'''<section class="pg cover">
  <div class="cv-top"><img src="logo.png" alt=""><div><b>CLAUDE INSTITUTE</b><span>A Kingsgate Global Education company</span></div></div>
  <p class="cv-kick">Practical digital skills for real careers</p>
  <div class="cv-art">
    <svg viewBox="0 0 400 400"><circle cx="200" cy="200" r="180" fill="none" stroke="#f4b943" stroke-width="6" stroke-dasharray="8 14"/>
    <circle cx="200" cy="200" r="150" fill="#2a9d78"/><path d="M120 250l50-50 40 30 70-80" stroke="#faf3e9" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
    <circle cx="280" cy="150" r="18" fill="#f4b943"/>
    <g fill="#faf3e9" opacity=".9"><rect x="110" y="275" width="30" height="40" rx="6"/><rect x="155" y="255" width="30" height="60" rx="6"/><rect x="200" y="235" width="30" height="80" rx="6"/><rect x="245" y="210" width="30" height="105" rx="6"/></g></svg>
    <div class="cv-chip c1">{I["search"]} SEO + GEO</div><div class="cv-chip c2">{I["mega"]} Google & Meta Ads</div><div class="cv-chip c3">{I["spark"]} AI tools</div>
  </div>
  <div class="cv-card"><p>3-MONTH CAREER PROGRAMME IN</p><h1>DIGITAL MARKETING<br>WITH GEN AI</h1></div>
  <p class="cv-line">Live online classes &nbsp;·&nbsp; Delhi NCR centre support &nbsp;·&nbsp; Weekday and weekend batches</p><div class="cv-bot"><div class="cv-stats"><div><b>95%</b>placement record*</div><div><b>100+</b>recruitment partners</div><div><b>2500+</b>students trained</div></div>
  <div class="cv-contact"><span>{I["phone"]} {TEL}</span><span>{WEB}</span></div></div>
  <p class="cv-note">*Based on Claude Institute placement records.</p>
</section>''')

# 2 about
pages.append(page(f'''<h2 class="big">Claude Institute: practical skills,<br><span>real careers.</span></h2>
<div class="about-hero"><div class="ah-ic">{I["layers"]}</div><div><b>Who we are</b><p>Claude Institute is a digital marketing training institute in Delhi NCR and part of Kingsgate Global Education. We teach the skills employers and clients pay for (SEO, AI search, paid ads, social media, content, email, analytics and AI tools) through live classes and real projects.</p></div></div>
<p class="lede">Our learners include college students, fresh graduates, working professionals, career-switchers, homemakers restarting their careers, freelancers and business owners. Most join with no marketing background. Three months later they have a portfolio of real work, platform certifications and the confidence to start a job, take on clients or grow their own business.</p>
<div class="g3">
 <div class="box">{I["user"]}<b>Taught live</b><p>Live classes led by practising marketers, with every session recorded.</p></div>
 <div class="box">{I["hands"]}<b>Learn by doing</b><p>Six portfolio projects and a capstone on the tools used at work.</p></div>
 <div class="box">{I["spark"]}<b>AI in every module</b><p>Generative AI and AI search (GEO) built into the whole syllabus.</p></div>
</div>
<h3 style="margin-top:2mm">Programme at a glance</h3>
<div class="glance">{"".join(f'<div><b>{a}</b><span>{b}</span></div>' for a,b in [("3 months","Duration"),("24","Modules"),("6 + 1","Projects + capstone"),("Live online","With Delhi NCR centre support"),("Weekday / weekend","Batches"),("EMI","Available")])}</div>
<div class="kg"><b>Part of Kingsgate Global Education</b><p>Kingsgate Global Education guides learners through higher education and career pathways. Claude Institute brings that same learner-first approach to digital skills training in Delhi NCR.</p></div>'''))

# 3 numbers
pages.append(page(f'''<h2 class="big w">Building marketers who<br><span>get results</span></h2>
<div class="stats6">
 <div><b>95%</b><span>Placement record*</span></div><div><b>₹25 LPA</b><span>Highest CTC*</span></div><div><b>100+</b><span>Recruitment partners</span></div>
 <div><b>2500+</b><span>Students trained</span></div><div><b>24</b><span>Modules in 3 months</span></div><div><b>6</b><span>Live projects + capstone</span></div>
</div>
<p class="fine w">*Based on Claude Institute placement records. Placement depends on course completion, attendance and the learner's own effort.</p>
<h3 class="w" style="margin-top:14mm">Who this programme is for</h3>
<div class="who">{"".join(f'<div>{I["check"]}<span>{x}</span></div>' for x in ["Students and fresh graduates from any stream","Working professionals switching to marketing","Business owners growing online","Freelancers adding services","Homemakers restarting a career","Content creators turning skills into income"])}</div>
<div class="pre">Prerequisite knowledge: <b>none</b> &nbsp;|&nbsp; Education background: <b>any</b></div>''', "dark"))

# 4 highlights
hl = [("book","#e2574c","Up-to-date curriculum","24 modules refreshed for AI search, Gen AI tools and current ad platforms."),
      ("user","#e8912e","Learn from practitioners","Trainers who run campaigns, not just teach them."),
      ("layers","#d8b02b","Start from zero","No marketing or coding background needed. Every tool is taught step by step."),
      ("wifi","#5aa53c","Live online + centre support","Join live from anywhere, with recordings and support at our Delhi NCR centre."),
      ("hands","#1f9a87","Hands-on training","Practise on Google Ads, Meta Ads, GA4, Search Console, Canva and more."),
      ("brief","#2f6fb3","Portfolio-ready projects","Six real-world projects and a capstone you can show employers."),
      ("award","#3aa0c9","Career support","CV and LinkedIn reviews, mock interviews and placement assistance through 100+ recruitment partners.")]
pages.append(page(f'''<h2 class="big w">Key highlights</h2>
<div class="hl">{"".join(f'<div class="hl-i"><div class="hl-ic" style="background:{c}">{I[ic]}</div><div><b style="color:{c}">{e(t).upper()}</b><p>{e(d)}</p></div></div>' for ic,c,t,d in hl)}</div>''', "dark photo"))

# 5 learning path
steps = [("book","#f4b943","Learn through live classes and case studies"),("hands","#e8912e","Practise hands-on on real tools"),("task","#d0456b","Complete module assignments"),
         ("case","#7b4bbf","Build six portfolio projects"),("chat","#3b4fbf","Get mentor feedback on every submission"),("flag","#1f6fae","Present your capstone project"),("brief","#1f9a87","Interview prep and placement assistance")]
lp = "".join(f'<div class="lp-row {"r" if i%2 else "l"}"><div class="lp-n" style="background:{c}">0{i+1}</div><div class="lp-c"><div class="lp-ic" style="border-color:{c};color:{c}">{I[ic]}</div><b>{e(t).upper()}</b></div></div>' for i,(ic,c,t) in enumerate(steps))
pages.append(page(f'<h2 class="big">Learning path</h2><div class="lp"><div class="lp-line"></div>{lp}</div>'))

# 6 mode of learning
pages.append(page(f'''<h2 class="big w">Mode of learning</h2>
<div class="mode"><div class="m-card">{I["wifi"]}<b>LIVE ONLINE CLASSES</b><p>Interactive live sessions with your trainer and batchmates. Ask questions, share your screen and get help in real time.</p></div>
<div class="m-plus">+</div>
<div class="m-card">{I["home"]}<b>DELHI NCR CENTRE SUPPORT</b><p>Get support at our Delhi NCR centre when you want face-to-face help with doubts, projects or career guidance.</p></div></div>
<div class="m-more"><div>{I["play"]}<b>Every class recorded</b><span>Revise anytime and never fall behind.</span></div><div>{I["chat"]}<b>Doubt-clearing</b><span>Mentor support between classes.</span></div><div>{I["task"]}<b>Feedback on every assignment</b><span>Know exactly how to improve.</span></div></div>
<p class="lede w" style="margin-top:10mm">Our model gives you the flexibility of online learning with the reassurance of a local centre, so working professionals, students and business owners across Delhi, Noida and Gurgaon can learn without long daily commutes.</p>''', "dark"))

# 7 certification
pages.append(page(f'''<h2 class="big">Certification</h2>
<div class="cert"><div class="cert-in"><img src="logo.png" alt=""><p class="c-t">CERTIFICATE OF COMPLETION</p><p class="c-s">This certificate is awarded to</p><p class="c-n">Your Name Here</p>
<p class="c-d">for successfully completing the<br><b>Digital Marketing Course with Gen AI (3 Months)</b></p><p class="c-f">Claude Institute · Delhi NCR</p></div></div>
<div class="g2" style="margin-top:9mm">
 <div class="box">{I["award"]}<b>Claude Institute certificate</b><p>Awarded when you complete the assessments, six projects and the capstone.</p></div>
 <div class="box">{I["star"]}<b>Platform certification prep</b><p>We prepare you for free Google Ads, Google Analytics, Meta and HubSpot certifications, which those companies issue.</p></div>
</div>
<h3 style="margin-top:8mm">5-stage certification path</h3>
<div class="cp">{"".join(f'<div><span>0{i}</span><b>{t}</b></div>' for i,t in enumerate(["Module assessments","Project submissions","Platform certification prep","Capstone review","Claude Institute certificate"],1))}</div>'''))

# 8 job roles
roles = ["Digital Marketing Executive","SEO Executive","AI Search (GEO) Specialist","Performance Marketing Executive","Google Ads Specialist","Meta Ads Specialist",
         "Social Media Manager","Content Strategist","Copywriter","Email and CRM Marketer","Marketing Analyst","E-commerce Marketer",
         "Video and Reels Marketer","Marketing Automation Executive","Freelance Digital Marketer"]
pages.append(page(f'''<h2 class="big w">Know your future as a<br><span>digital marketing professional</span></h2>
<p class="sub w">Job roles you can apply for</p>
<div class="roles">{"".join(f"<div>{e(r).upper()}</div>" for r in roles)}</div>
<h3 class="w" style="margin-top:10mm">Career support you get</h3>
<div class="who">{"".join(f'<div>{I["check"]}<span>{x}</span></div>' for x in ["CV and LinkedIn profile reviews","Mock interviews with feedback","Portfolio of six real projects","Placement assistance through 100+ recruitment partners","Freelancing and client-pitching module","Guidance on job applications"])}</div>''', "dark"))

# 9 skills + tools
skills = [("cpu","Generative AI and prompting"),("search","SEO, AEO and GEO"),("mega","Google Ads and YouTube Ads"),("share","Meta Ads and social media"),
          ("film","Reels, Shorts and video"),("mail","Email and WhatsApp automation"),("cart","E-commerce and marketplaces"),("chart","Analytics with GA4 and Looker Studio")]
logo_cells = "".join(f'<div class="tl"><img src="{f}" alt=""><span>{e(t)}</span></div>' for t,f in LOGOS.items())
extra_tools = ["Google Keyword Planner","Google Business Profile","YouTube Studio","Perplexity","HubSpot","WhatsApp Business","Elementor","Screaming Frog","PageSpeed Insights","Google Trends"]
pages.append(page(f'''<h2 class="big">Skills you will master</h2>
<div class="sk">{"".join(f'<div>{I[ic]}<b>{e(t).upper()}</b></div>' for ic,t in skills)}</div>
<h2 class="big" style="margin-top:9mm">Tools you will learn</h2>
<div class="tools">{logo_cells}</div>
<div class="tools2">{"".join(f"<span>{e(t)}</span>" for t in extra_tools)}<span>and more</span></div>
<p class="fine" style="margin-top:4mm">Tool names and logos are trademarks of their owners. Claude Institute is not affiliated with these companies.</p>'''))

# 10 schedule
pages.append(page(f'''<h2 class="big">Batch schedule</h2>
<p class="lede">Choose the batch that fits your life. Your counsellor confirms exact timings for the next intake.</p>
<div class="sched">
 <div class="sr"><div class="sd blue">Weekday batch</div><div class="sa">→</div><div class="st"><b>Live evening classes</b><span>Ideal for students and job-seekers</span></div></div>
 <div class="sr"><div class="sd blue">Weekend batch</div><div class="sa">→</div><div class="st"><b>Live Saturday and Sunday classes</b><span>Ideal for working professionals</span></div></div>
 <div class="sr"><div class="sd grey">Anytime</div><div class="sa">→</div><div class="st"><b>Class recordings and assignments</b><span>Revise and practise at your own pace</span></div></div>
 <div class="sr"><div class="sd grey">Between classes</div><div class="sa">→</div><div class="st"><b>Mentor support and doubt-clearing</b><span>Feedback on every assignment</span></div></div>
</div>
<div class="box" style="margin-top:10mm">{I["cal"]}<b>Programme duration: 3 months</b><p>24 modules in three monthly blocks of eight, with projects running alongside, ending in a capstone project and career preparation.</p></div>'''))

# 11 fees
inc = ["Live online classes for 3 months","Recordings of every class","24 modules and study material","Six portfolio projects and a capstone","Mentor feedback on every assignment",
       "Google, HubSpot and Meta certification prep","Claude Institute certificate","CV, LinkedIn and mock interview support","Placement assistance through 100+ recruitment partners","Support at our Delhi NCR centre"]
pages.append(page(f'''<h2 class="big">Programme fee and <span>what's included</span></h2>
<div class="fee"><div class="fee-h"><b>Digital Marketing Course with Gen AI</b><span>3 months · 24 modules · Weekday or weekend batch</span></div>
<div class="fee-l">{"".join(f'<div>{I["check"]}<span>{x}</span></div>' for x in inc)}</div>
<div class="fee-p"><span>Programme fee</span><b>Shared on your free counselling call</b><small>EMI available · Pay securely online by UPI, cards, net banking, wallets or EMI</small></div></div>
<div class="g2" style="margin-top:8mm"><div class="box">{I["phone"]}<b>Book free counselling</b><p>Call {TEL} to get the current fee, batch dates and EMI options for you.</p></div>
<div class="box">{I["rupee"]}<b>Pay online</b><p>Pay your registration fee, course fee or EMI instalment at {WEB}/pay.html.</p></div></div>
<p class="fine" style="margin-top:4mm">Payments are covered by our refund policy, available at {WEB}/refund-policy.html.</p>'''))

# 12-14 curriculum (two months per page)
def mod_html(idx, m, ex):
    month, name, summ, topics = m; tools, outs = ex
    return f'''<div class="mod"><div class="mod-h">MODULE {idx:02d} · {e(name).upper()}</div>
    <p class="mod-s">{e(summ)}</p><ul>{"".join(f"<li>{e(t)}</li>" for t in topics[:4])}</ul>
    <div class="mod-t">{"".join(f"<span>{e(t)}</span>" for t in tools[:5])}</div></div>'''
mods = list(enumerate(zip(DM_MODULES, DM_EXTRA), 1))
for pair in [(1,), (2,), (3,)]:
    blocks = ""
    for mo in pair:
        items = [mod_html(i, m, ex) for i, (m, ex) in mods if (m[0] + 1) // 2 == mo]
        blocks += f'<div class="mo"><div class="mo-h">MONTH {mo} · {e(MONTH_TITLES[mo]).upper()}</div><div class="mo-g">{"".join(items)}</div></div>'
    intro = '<div class="cur-intro">A complete, practical syllabus that combines core digital marketing with generative AI and AI search. Every module includes hands-on practice, and projects run alongside the classes.<div class="ci-s"><div><b>24</b> modules</div><div><b>6</b> live projects</div><div><b>30+</b> tools</div></div></div>' if pair == (1,) else ""
    pages.append(page(f'<h2 class="big w">Course curriculum <span>Month {pair[0]} · Modules {(pair[0]-1)*8+1}–{pair[0]*8}</span></h2>{intro}<div class="cur">{blocks}</div>', "dark"))

# 15 projects
pages.append(page(f'''<h2 class="big">Six live projects <span>for your portfolio</span></h2>
<div class="pj">{"".join(f'<div class="pj-c"><span class="pj-n">PROJECT {i}</span><b>{e(t)}</b><p class="pj-s">{e(sub)}</p><ul>{"".join(f"<li>{e(o)}</li>" for o in objs[:3])}</ul></div>' for i,(ic,tint,t,sub,objs) in enumerate(PROJECTS,1))}</div>
<div class="box" style="margin-top:6mm">{I["flag"]}<b>Plus a capstone project</b><p>Plan a complete digital marketing strategy for a real business, from research to channels, budget and measurement, and present it for review.</p></div>'''))

# 16 admission
adm = [("Apply online or call us","Fill in the enquiry form at claudeinstitute.in or call +91 78678 48484."),("Free counselling call","Talk through your goals, background and the right batch for you."),
       ("Choose your batch","Pick a weekday or weekend batch and confirm your start date."),("Enrol and begin","Complete the fee payment or first EMI, join orientation and start Module 01.")]
pages.append(page(f'''<h2 class="big w">Admission process</h2>
<div class="adm">{"".join(f'<div class="ad"><span class="ad-n">0{i}</span><b>{e(t)}</b><p>{e(d)}</p></div>' for i,(t,d) in enumerate(adm,1))}</div>
<div class="faq">{"".join(f'<div><b>{q}</b><p>{a}</p></div>' for q,a in [("Do I need any experience?","No. The programme starts from the basics and suits any education background."),("Is the course online or offline?","Classes are live online with recordings, with support at our Delhi NCR centre."),("Is EMI available?","Yes. Your counsellor will share the current EMI options."),("Do you guarantee a job?","No institute can promise a job. We provide placement assistance through 100+ recruitment partners, CV support and mock interviews.")])}</div>''', "dark"))

# 17 back cover
pages.append(f'''<section class="pg back">
<div class="bk-logo"><img src="logo.png" alt=""><div><b>CLAUDE INSTITUTE</b><span>A Kingsgate Global Education company</span></div></div>
<div class="bk-band g">DELHI &nbsp;|&nbsp; NOIDA &nbsp;|&nbsp; GURGAON &nbsp;|&nbsp; LIVE ONLINE</div>
<p class="bk-q">For admissions and queries, contact us</p>
<div class="bk-box"><b>Claude Institute, Delhi NCR</b><p>Live online classes with support at our Delhi NCR centre.<br>Call us for centre directions and batch dates.</p></div>
<div class="bk-c"><span>{I["phone"]} {TEL}</span><span>{I["mail"]} {MAIL}</span></div>
<p class="bk-w">{WEB}</p>
<p class="bk-s">Instagram and Facebook: @claude.institute</p>
<p class="bk-f">Figures are based on Claude Institute placement records. Google, Meta, HubSpot and other tool names are trademarks of their owners; Claude Institute is not affiliated with them. Course details may be updated.</p>
</section>''')

CSS = r"""
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI','Helvetica Neue',Arial,sans-serif;color:#1f1f1f;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;padding:14mm 14mm 22mm}
.light{background:#fff}
.dark{background:#123a2d;color:#fff}
.photo{background:radial-gradient(500px 400px at 85% 20%,rgba(244,185,67,.18),transparent 60%),linear-gradient(160deg,#0f2a20,#16463a)}
.ph{display:flex;justify-content:space-between;align-items:center;margin-bottom:9mm}
.brand{display:flex;align-items:center;gap:3mm}.brand img{width:13mm;height:13mm}
.brand b{display:block;font-size:12pt;letter-spacing:.06em;color:#1f7a5b}.dark .brand b{color:#fff}
.brand span{display:block;font-size:7.5pt;background:#1f7a5b;color:#fff;padding:1mm 2mm;margin-top:1mm;font-weight:700}
.dark .brand span{background:#faf3e9;color:#1f7a5b}
.tag{font-size:8pt;font-weight:700;color:#b7791f;border:1.5px solid #f4b943;border-radius:20px;padding:1.5mm 4mm}
.dark .tag{color:#f4b943}
.pf{position:absolute;left:14mm;right:14mm;bottom:8mm;border-top:1px solid #ccd;padding-top:3mm;display:flex;justify-content:space-between;font-size:9.5pt;font-weight:700}
.pf span:first-child{display:flex;gap:2mm;align-items:center}
.pf span:last-child{color:#1f9a6b}.dark .pf{border-color:rgba(255,255,255,.25)}.dark .pf span:last-child{color:#f4b943}
h2.big{font-size:23pt;line-height:1.15;font-weight:800;margin-bottom:6mm}
h2.big span{color:#1f9a6b}.dark h2.big span,h2.big.w span{color:#f4b943}
h2.w,h3.w,.w{color:#fff}
h3{font-size:13pt;margin-bottom:4mm}
.lede{font-size:10.5pt;line-height:1.55;margin-bottom:6mm;color:#333}.dark .lede{color:#e3efe9}
.sub{font-size:12pt;color:#f4b943!important;margin:-2mm 0 5mm}
.fine{font-size:7.5pt;color:#667}.dark .fine{color:#a8c4b8}
.box{border:1.5px solid #dfe8e3;border-radius:4mm;padding:5mm;display:grid;grid-template-columns:9mm 1fr;column-gap:3mm;align-items:start;background:#fff}
.box svg{color:#1f7a5b;grid-row:span 2}.box b{font-size:10.5pt}.box p{font-size:9pt;color:#444;line-height:1.45;margin-top:1mm}
.dark .box{background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.2)}.dark .box p{color:#dfe9e4}.dark .box svg{color:#f4b943}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:5mm}.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:4mm;margin-bottom:6mm}
.g3 .box{grid-template-columns:1fr;text-align:center;justify-items:center}.g3 .box svg{grid-row:auto;margin-bottom:2mm}
/* cover */
.cover{background:linear-gradient(180deg,#faf3e9 0 52%,#123a2d 52%);padding:14mm}
.cv-top{display:flex;justify-content:center;align-items:center;gap:4mm}.cv-top img{width:20mm;height:20mm}
.cv-top b{display:block;font-size:22pt;letter-spacing:.08em;color:#1f7a5b}.cv-top span{display:block;font-size:9pt;color:#555;font-weight:600}
.cv-kick{text-align:center;color:#1f9a6b;font-weight:800;font-size:12pt;margin:4mm 0 2mm;letter-spacing:.04em;text-transform:uppercase}
.cv-art{position:relative;width:125mm;height:125mm;margin:0 auto}.cv-art svg{width:100%;height:100%}
.cv-chip{position:absolute;background:#fff;border-radius:20px;padding:2mm 4mm;font-weight:800;font-size:9.5pt;color:#1f7a5b;display:flex;gap:2mm;align-items:center;box-shadow:0 2mm 6mm rgba(0,0,0,.15)}
.cv-chip svg{width:5mm;height:5mm}.c1{left:-6mm;top:22mm}.c2{right:-12mm;top:48mm}.c3{left:2mm;bottom:20mm}
.cv-card{background:#fff;border-radius:6mm;text-align:center;padding:7mm 6mm;margin:4mm 4mm 0}
.cv-card p{font-weight:800;color:#1f1f1f;font-size:12pt}.cv-card h1{color:#1f9a6b;font-size:27pt;line-height:1.1;margin-top:2mm}
.cv-bot{display:flex;justify-content:space-between;align-items:flex-end;margin-top:16mm;color:#fff}
.cv-stats{display:flex;gap:6mm}.cv-stats div{font-size:8pt;font-weight:600;color:#d9e8e1}.cv-stats b{display:block;font-size:18pt;color:#f4b943}
.cv-contact{text-align:right;font-weight:800;font-size:10.5pt;display:grid;gap:2mm}.cv-contact span{display:flex;gap:2mm;justify-content:flex-end;align-items:center}
.cv-contact span:last-child{color:#f4b943}
.cv-line{text-align:center;color:#faf3e9;font-weight:700;font-size:10.5pt;margin-top:9mm;letter-spacing:.02em}
.cv-note{position:absolute;left:14mm;bottom:6mm;font-size:7pt;color:#a8c4b8}
/* about */
.about-hero{display:grid;grid-template-columns:16mm 1fr;gap:4mm;background:#eef6f1;border-radius:5mm;padding:6mm;margin-bottom:6mm}
.ah-ic{width:16mm;height:16mm;border-radius:4mm;background:#1f7a5b;color:#fff;display:grid;place-items:center}
.about-hero b{font-size:12pt}.about-hero p{font-size:10.5pt;line-height:1.55;margin-top:1mm}
.glance{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin-bottom:6mm}.glance div{background:#123a2d;color:#fff;border-radius:3mm;padding:4mm}.glance b{display:block;color:#f4b943;font-size:13pt}.glance span{font-size:8.5pt}
.kg{border-left:2mm solid #f4b943;background:#fdf5e3;padding:5mm 6mm;border-radius:0 4mm 4mm 0}.kg b{font-size:11pt}.kg p{font-size:9.5pt;line-height:1.5;margin-top:1mm}
/* stats */
.stats6{display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid rgba(255,255,255,.2)}
.stats6 div{text-align:center;padding:8mm 2mm;border-bottom:1px solid rgba(255,255,255,.2);border-right:1px solid rgba(255,255,255,.2)}
.stats6 div:nth-child(3n){border-right:0}.stats6 b{display:block;font-size:24pt;color:#f4b943}.stats6 span{font-weight:800;font-size:10.5pt;text-transform:uppercase}
.who{display:grid;grid-template-columns:1fr 1fr;gap:3mm}.who div{display:flex;gap:2mm;align-items:center;background:rgba(255,255,255,.07);border-radius:3mm;padding:3mm 4mm;font-size:10pt}
.who svg{color:#f4b943;flex:0 0 auto}
.pre{margin-top:9mm;background:#5aa53c;color:#fff;border-radius:3mm;text-align:center;padding:4mm;font-size:11.5pt;font-weight:600}
/* highlights */
.hl{display:grid;gap:5mm}.hl-i{display:grid;grid-template-columns:18mm 1fr;gap:5mm;align-items:center}
.hl-ic{width:18mm;height:18mm;border-radius:50%;display:grid;place-items:center;color:#fff;box-shadow:0 0 0 2.5mm rgba(255,255,255,.12)}
.hl-i b{font-size:12.5pt;letter-spacing:.02em}.hl-i p{font-size:10.5pt;color:#e7efeb;margin-top:1mm}
/* learning path */
.lp{position:relative;height:200mm;margin-top:4mm}.lp-line{position:absolute;left:50%;top:6mm;bottom:6mm;width:3mm;background:#6b7280;transform:translateX(-50%);border-radius:2mm}
.lp-row{position:absolute;left:0;right:0;height:26mm}.lp-row:nth-child(2){top:0}.lp-row:nth-child(3){top:28mm}.lp-row:nth-child(4){top:56mm}.lp-row:nth-child(5){top:84mm}.lp-row:nth-child(6){top:112mm}.lp-row:nth-child(7){top:140mm}.lp-row:nth-child(8){top:168mm}
.lp-n{position:absolute;left:50%;top:8mm;transform:translateX(-50%);width:10mm;height:10mm;border-radius:50%;color:#fff;font-size:8.5pt;font-weight:700;display:grid;place-items:center;z-index:2}
.lp-c{position:absolute;top:0;width:82mm;display:flex;align-items:center;gap:4mm}
.lp-row.l .lp-c{right:calc(50% + 9mm);flex-direction:row-reverse;text-align:right}.lp-row.r .lp-c{left:calc(50% + 9mm)}
.lp-ic{flex:0 0 22mm;height:22mm;border-radius:50%;border:3mm solid;display:grid;place-items:center;background:#fff;box-shadow:0 1.5mm 4mm rgba(0,0,0,.15)}
.lp-c b{font-size:11pt;line-height:1.25}
/* mode */
.mode{display:grid;grid-template-columns:1fr 12mm 1fr;align-items:stretch;margin-top:4mm}
.m-card{background:#fff;color:#1f1f1f;border-radius:5mm;padding:8mm 6mm;text-align:center}
.m-card svg{width:16mm;height:16mm;color:#1f7a5b;margin-bottom:3mm}.m-card b{display:block;color:#1f9a6b;font-size:13pt;margin-bottom:2mm}.m-card p{font-size:10pt;line-height:1.5}
.m-plus{display:grid;place-items:center;font-size:30pt;font-weight:800;color:#f4b943}
.m-more{display:grid;grid-template-columns:repeat(3,1fr);gap:4mm;margin-top:8mm}
.m-more div{background:rgba(255,255,255,.07);border-radius:4mm;padding:5mm;display:grid;gap:1.5mm}.m-more svg{color:#f4b943}.m-more b{font-size:10.5pt}.m-more span{font-size:9pt;color:#d9e8e1}
/* cert */
.cert{background:linear-gradient(135deg,#f4b943,#1f7a5b);padding:4mm;border-radius:3mm;width:150mm;margin:0 auto;box-shadow:0 3mm 8mm rgba(0,0,0,.15)}
.cert-in{background:#fffdf8;border:1px solid #e5d6a8;text-align:center;padding:8mm 10mm}
.cert-in img{width:14mm}.c-t{font-weight:800;letter-spacing:.18em;color:#1f7a5b;font-size:12pt;margin-top:2mm}.c-s{font-size:8.5pt;color:#666;margin-top:2mm}
.c-n{font-family:Georgia,serif;font-size:22pt;color:#1f1f1f;border-bottom:1px solid #ccc;display:inline-block;padding:0 10mm 1mm;margin:3mm 0}
.c-d{font-size:9pt;line-height:1.5}.c-f{font-size:8pt;color:#1f7a5b;font-weight:700;margin-top:3mm}
.cp{display:grid;grid-template-columns:repeat(5,1fr);gap:3mm}.cp div{background:#eef6f1;border-radius:3mm;padding:4mm 3mm;text-align:center}
.cp span{display:inline-grid;place-items:center;width:9mm;height:9mm;border-radius:50%;background:#f4b943;font-weight:800;font-size:9pt}.cp b{display:block;font-size:8.5pt;margin-top:2mm}
.cp div:last-child{background:#1f7a5b;color:#fff}
/* roles */
.roles{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm}.roles div{border:1.5px solid rgba(255,255,255,.85);border-radius:3mm;padding:4mm 2mm;text-align:center;font-weight:800;font-size:9pt;display:grid;place-items:center;min-height:15mm}
/* skills/tools */
.sk{display:grid;grid-template-columns:repeat(4,1fr);gap:0;border:1px solid #dfe8e3;border-radius:4mm;overflow:hidden}
.sk div{padding:5mm 2mm;text-align:center;border-right:1px solid #dfe8e3;border-bottom:1px solid #dfe8e3;display:grid;gap:2mm;justify-items:center}
.sk div:nth-child(4n){border-right:0}.sk svg{color:#1f7a5b;width:8mm;height:8mm}.sk b{font-size:8.5pt}
.tools{display:grid;grid-template-columns:repeat(4,1fr);border:1px solid #dfe8e3;border-radius:4mm;overflow:hidden}
.tl{display:flex;align-items:center;gap:3mm;padding:4mm;border-right:1px solid #dfe8e3;border-bottom:1px solid #dfe8e3;font-weight:700;font-size:9.5pt}
.tl:nth-child(4n){border-right:0}.tl img{height:7mm;width:auto;max-width:12mm}
.tools2{display:flex;flex-wrap:wrap;gap:2mm;margin-top:4mm}.tools2 span{background:#eef6f1;border-radius:20px;padding:1.5mm 4mm;font-size:8.5pt;font-weight:600}
/* schedule */
.sched{display:grid;gap:5mm;margin-top:4mm}.sr{display:grid;grid-template-columns:58mm 12mm 1fr;align-items:center}
.sd{border-radius:4mm;padding:6mm;text-align:center;font-size:15pt;font-weight:700;color:#fff}.sd.blue{background:#1f9a6b}.sd.grey{background:#9ca3af}
.sa{text-align:center;font-size:18pt;font-weight:800}.st b{display:block;font-size:14pt;color:#123a2d}.st span{font-size:10pt;color:#555}
/* fee */
.fee{border:1.5px solid #dfe8e3;border-radius:5mm;overflow:hidden}
.fee-h{background:#1f7a5b;color:#fff;padding:5mm 6mm}.fee-h b{display:block;font-size:13pt}.fee-h span{font-size:9.5pt;opacity:.9}
.fee-l{display:grid;grid-template-columns:1fr 1fr;gap:3mm 6mm;padding:6mm}.fee-l div{display:flex;gap:2mm;align-items:flex-start;font-size:10pt}.fee-l svg{color:#1f7a5b;flex:0 0 auto;margin-top:.5mm}
.fee-p{background:#fdf5e3;padding:5mm 6mm;border-top:1px solid #efe2bf}.fee-p span{font-size:9pt;color:#7a5b16;font-weight:700;text-transform:uppercase}
.fee-p b{display:block;font-size:15pt;color:#123a2d;margin:1mm 0}.fee-p small{font-size:9pt;color:#555}
/* curriculum */
.cur-intro{background:#1f9a6b;border-radius:4mm;padding:5mm 6mm;font-size:10pt;line-height:1.5;margin-bottom:5mm}
.ci-s{display:flex;gap:10mm;margin-top:3mm}.ci-s b{font-size:14pt;color:#f4b943}
.mo{margin-bottom:4mm}.mo-h{display:inline-block;background:#f4b943;color:#123a2d;font-weight:800;font-size:10pt;padding:1.5mm 4mm;border-radius:2mm;margin-bottom:3mm}
.mo-g{display:grid;grid-template-columns:1fr 1fr;gap:3mm}
.mod{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.18);border-radius:3mm;padding:3mm 4mm}
.mod-h{font-weight:800;font-size:8.6pt;color:#fff}.mod-s{font-size:8pt;color:#cfe3d9;margin:1mm 0}
.mod ul{padding-left:4mm;font-size:7.8pt;line-height:1.28;color:#eef5f1}.mod-t{display:flex;flex-wrap:wrap;gap:1.2mm;margin-top:1.8mm}
.mod-t span{background:#fff;color:#123a2d;border-radius:1.5mm;padding:.6mm 2mm;font-size:7pt;font-weight:700}
/* projects */
.pj{display:grid;grid-template-columns:1fr 1fr;gap:4mm}.pj-c{border:1.5px solid #dfe8e3;border-radius:4mm;padding:4.5mm}
.pj-n{display:inline-block;background:#1f7a5b;color:#fff;font-size:7.5pt;font-weight:800;padding:.8mm 2.5mm;border-radius:10px}
.pj-c b{display:block;font-size:11pt;margin-top:2mm}.pj-s{font-size:8.8pt;color:#1f7a5b;font-weight:600;margin:1mm 0 2mm}
.pj-c ul{padding-left:4mm;font-size:8.5pt;line-height:1.4;color:#333}
/* admission */
.adm{display:grid;grid-template-columns:1fr 1fr;gap:4mm}.ad{background:#fff;color:#1f1f1f;border-radius:4mm;padding:5mm;position:relative}
.ad-n{display:inline-grid;place-items:center;width:10mm;height:10mm;border-radius:50%;background:#f4b943;font-weight:800}
.ad b{display:block;font-size:11.5pt;margin-top:2mm}.ad p{font-size:9.5pt;color:#444;margin-top:1mm;line-height:1.45}
.faq{display:grid;gap:3mm;margin-top:8mm}.faq div{border-left:1.5mm solid #f4b943;background:rgba(255,255,255,.06);padding:3mm 4mm;border-radius:0 3mm 3mm 0}
.faq b{font-size:10.5pt}.faq p{font-size:9.5pt;color:#dfe9e4;margin-top:1mm}
/* back */
.back{background:#faf3e9;text-align:center;padding:34mm 18mm}
.bk-logo{display:flex;justify-content:center;align-items:center;gap:4mm}.bk-logo img{width:24mm}
.bk-logo b{display:block;font-size:24pt;color:#1f7a5b;letter-spacing:.08em}.bk-logo span{font-size:9.5pt;color:#555;font-weight:600}
.bk-band{margin:12mm 0 0;padding:5mm;font-weight:800;color:#fff;font-size:11pt;letter-spacing:.04em}.bk-band.g{background:#1f7a5b}
.bk-q{margin-top:12mm;color:#555;font-size:12pt}
.bk-box{margin:6mm auto 0;border:1.5px solid #1f9a6b;border-radius:5mm;padding:6mm;width:130mm;background:#fff}.bk-box b{font-size:12pt}.bk-box p{font-size:10pt;margin-top:2mm;line-height:1.5}
.bk-c{display:flex;justify-content:center;gap:10mm;margin-top:10mm;font-size:13pt;font-weight:800}.bk-c span{display:flex;gap:2mm;align-items:center}
.bk-w{color:#1f9a6b;font-weight:800;font-size:15pt;margin-top:5mm}.bk-s{margin-top:3mm;font-size:10pt;color:#555}
.bk-f{position:absolute;left:18mm;right:18mm;bottom:12mm;font-size:7pt;color:#777;line-height:1.5}
"""

doc = f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'
open(f"{OUT_DIR}/brochure.html", "w").write(doc)

if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        pg.goto(f"file://{OUT_DIR}/brochure.html"); pg.wait_for_timeout(600)
        over = pg.evaluate("""()=>[...document.querySelectorAll('.pg')].map((s,i)=>{const c=s.querySelector('.pc')||s;const f=s.querySelector('.pf');
            const last=[...c.querySelectorAll('*')].reduce((m,x)=>Math.max(m,x.getBoundingClientRect().bottom),0);
            return [i+1, Math.round(last - (f?f.getBoundingClientRect().top:s.getBoundingClientRect().bottom))]}).filter(x=>x[1]>0)""")
        print("pages:", pg.evaluate("document.querySelectorAll('.pg').length"), "| content running into footer (page, px):", over)
        pg.pdf(path=PDF, format="A4", print_background=True, margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
        b.close()
    print(PDF, os.path.getsize(PDF) // 1024, "KB")
