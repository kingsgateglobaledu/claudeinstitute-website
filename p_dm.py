from common import *
from syllabus import DM_MODULES, DM_EXTRA

PATH = "digital-marketing-course.html"
CR = [("Home", "index.html"), ("Digital Marketing Course", PATH)]

def svg(p):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'

IC = {
 "monitor": svg('<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>'),
 "layout": svg('<rect x="3" y="3" width="18" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>'),
 "palette": svg('<path d="M12 3a9 9 0 1 0 0 18c1.1 0 1.6-.9 1.2-1.8-.5-1 .1-2.2 1.3-2.2H17a4 4 0 0 0 4-4c0-5-4-10-9-10z"/><circle cx="7.5" cy="11" r="1"/><circle cx="10" cy="7" r="1"/><circle cx="15" cy="7.5" r="1"/>'),
 "pen": svg('<path d="M12 19l7-7 3 3-7 7zM18 13l-1.5-7.5L2 2l3.5 14.5L13 18zM2 2l7.6 7.6"/><circle cx="11" cy="11" r="2"/>'),
 "search": svg('<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/>'),
 "spark": svg('<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 3v4M17 5h4"/>'),
 "doc": svg('<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h5"/>'),
 "pin": svg('<path d="M12 21s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="9" r="2.5"/>'),
 "mega": svg('<path d="M3 11v2a1 1 0 0 0 1 1h2l5 4V6L6 10H4a1 1 0 0 0-1 1zM15 9a3 3 0 0 1 0 6M18 6a7 7 0 0 1 0 12"/>'),
 "play": svg('<rect x="2" y="5" width="20" height="14" rx="3"/><path d="M10 9l5 3-5 3z"/>'),
 "share": svg('<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/>'),
 "target": svg('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>'),
 "users": svg('<circle cx="9" cy="8" r="3.5"/><path d="M2 20c0-3.5 3-6 7-6s7 2.5 7 6M16 4a3.5 3.5 0 0 1 0 7M22 20c0-2.8-1.8-5-4.5-5.7"/>'),
 "film": svg('<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M7 3v18M17 3v18M3 8h4M3 16h4M17 8h4M17 16h4"/>'),
 "userplus": svg('<circle cx="9" cy="8" r="4"/><path d="M2 21c0-4 3-7 7-7s7 3 7 7M19 8v6M16 11h6"/>'),
 "mail": svg('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>'),
 "funnel": svg('<path d="M3 4h18l-7 8v6l-4 2v-8z"/>'),
 "cursor": svg('<path d="M4 4l7 17 2.5-7.5L21 11z"/>'),
 "cart": svg('<path d="M6 6h15l-1.5 9h-12z"/><path d="M6 6L5 3H2"/><circle cx="9" cy="20" r="1.5"/><circle cx="18" cy="20" r="1.5"/>'),
 "chart": svg('<path d="M3 3v18h18"/><path d="M7 15l4-4 3 3 5-6"/>'),
 "cpu": svg('<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>'),
 "shield": svg('<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>'),
 "laptop": svg('<rect x="4" y="4" width="16" height="11" rx="2"/><path d="M2 19h20"/>'),
 "cap": svg('<path d="M22 9L12 4 2 9l10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>'),
 "trend": svg('<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>'),
 "award": svg('<circle cx="12" cy="9" r="6"/><path d="M8.5 14L7 22l5-3 5 3-1.5-8"/>'),
 "calendar": svg('<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/>'),
 "check": svg('<path d="M20 6L9 17l-5-5"/>'),
 "x": svg('<path d="M18 6L6 18M6 6l12 12"/>'),
 "download": svg('<path d="M12 3v12M7 10l5 5 5-5M4 21h16"/>'),
 "arrow": svg('<path d="M5 12h14M13 6l6 6-6 6"/>'),
 "phone": svg('<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>'),
 "chat": svg('<path d="M21 12a8 8 0 0 1-11.6 7.1L3 21l1.9-6.4A8 8 0 1 1 21 12z"/>'),
 "star": svg('<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>'),
 "gem": svg('<path d="M6 3h12l4 6-10 12L2 9z"/><path d="M2 9h20M12 21L8 9l4-6 4 6z"/>'),
 "info": svg('<circle cx="12" cy="12" r="9"/><path d="M12 8h.01M11 12h1v5h1"/>'),
}
WA_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.5-.3z"/></svg>'
WA = "https://wa.me/917867848484?text=Hi%20Claude%20Institute%2C%20I%27d%20like%20details%20about%20the%20Digital%20Marketing%20course."

MOD_ICONS = ["monitor","layout","palette","pen","search","spark","doc","pin","mega","play","share","target",
             "users","film","userplus","mail","funnel","cursor","cart","chart","cpu","shield","laptop","cap"]
TINTS = ["t-teal","t-gold","t-rose","t-violet","t-sky","t-mint"]

SKILLS = [
 ("spark","AI and automation","AI","Use AI assistants and no-code automations to work faster and smarter."),
 ("trend","Performance marketing","Ads","Plan and scale paid campaigns that bring measurable returns."),
 ("search","Search engine optimisation","Organic","Grow organic traffic with on-page, technical and off-page SEO."),
 ("funnel","Lead generation","Strategy","Design funnels that turn visitors into qualified enquiries."),
 ("cursor","Conversion optimisation","Strategy","Improve landing pages so more visitors take action."),
 ("mega","Search engine marketing","Ads","Run Google Search and Performance Max campaigns with control."),
 ("doc","Content marketing","Content","Plan and create content people search for and share."),
 ("pen","Copywriting","Content","Write headlines, ads and pages that persuade."),
 ("share","Social media marketing","Social","Build an engaged community across the right platforms."),
 ("cpu","Generative engine optimisation","AI","Get your brand cited in AI Overviews and AI assistants."),
 ("shield","Brand marketing","Strategy","Build a consistent brand voice, look and reputation."),
 ("chart","Analytics and data","Data","Turn GA4 and campaign data into clear decisions."),
 ("mail","Email and WhatsApp marketing","Retention","Automate follow-ups that convert leads into customers."),
 ("palette","Graphic design","Design","Create on-brand creatives, ads and carousels in Canva."),
 ("cap","CV and interview prep","Career","Present your skills with confidence to recruiters."),
 ("users","Professional skills","Professional","Communication, client handling and teamwork for the workplace."),
]

PROJECTS = [
 ("share","t-mint","Social Media Strategy","Plan a festive social campaign for a D2C fashion brand",
  ["Audit the brand's current Instagram and Facebook presence.", "Build a 30-day content calendar around a festive season.",
   "Design carousels and Reels covers in Canva with AI support.", "Set weekly reach and engagement targets, then report results."]),
 ("mega","t-rose","Google Ads Search Campaign","Launch a lead campaign for a coaching institute",
  ["Research high-intent keywords and build negative keyword lists.", "Structure campaigns and ad groups around search intent.",
   "Write responsive search ads and match them to landing pages.", "Track enquiries as conversions and optimise cost per lead."]),
 ("mail","t-gold","Email and WhatsApp Automation","Nurture leads for a local healthcare clinic",
  ["Segment contacts by interest and past actions.", "Write a five-step welcome sequence and broadcast messages.",
   "Automate follow-ups with an email platform and WhatsApp Business.", "Analyse open and click rates to improve the next send."]),
 ("chart","t-sky","Analytics Dashboard","Measure campaign performance for an online store",
  ["Set up GA4 events and conversions with Tag Manager.", "Connect GA4 and ad data to Looker Studio.",
   "Build a live dashboard for traffic, leads and sales.", "Present three data-backed recommendations to the client."]),
 ("film","t-violet","Reels and Video Campaign","Promote a new product launch with short video",
  ["Research what the target audience watches and shares.", "Script and storyboard three short videos with strong hooks.",
   "Edit Reels and Shorts in CapCut for each platform.", "Optimise titles and captions, then review retention data."]),
 ("search","t-teal","SEO and AI Search Audit","Improve visibility for a real estate website",
  ["Run a technical audit with Search Console and crawl tools.", "Map keywords to pages and fix on-page issues.",
   "Add schema and answer-first content for AI Overviews.", "Deliver a prioritised 90-day SEO action plan."]),
]

READY = [("R","Real projects","Six portfolio projects and a capstone"),("E","Expert classes","Live, practitioner-led sessions"),
         ("A","Applied AI","AI tools used in every module"),("D","Digital portfolio","Proof of skill for recruiters"),
         ("Y","Your career launch","100+ recruitment partners")]

COMPARE = [("Training style","Live, practical and tool-driven from week one","Mostly recorded videos and theory"),
           ("Projects","6 portfolio projects + 24 module assignments","One or two sample projects"),
           ("Class recordings","Every live class recorded","Limited or no recordings"),
           ("AI coverage","GEO and AI tools built into the syllabus","AI as a short add-on, if at all"),
           ("Career support","Placement assistance with 100+ recruitment partners","Job alerts and interview tips only")]

CERTS = [("Module assessments","Quick checks after every module"),("Project submissions","Six graded portfolio projects"),
         ("Platform certification prep","Google, HubSpot and Meta"),("Capstone review","Present a full marketing plan"),
         ("Claude Institute certificate","Advanced Digital Marketing")]

TOOLSTACK = [("Google Ads","mega"),("Meta Ads Manager","share"),("Google Analytics 4","chart"),("Search Console","search"),
             ("Looker Studio","layout"),("Tag Manager","target"),("WordPress","monitor"),("Canva","palette"),
             ("Semrush","trend"),("CapCut","film"),("Brevo / Mailchimp","mail"),("ChatGPT, Gemini, Claude","spark")]

FAQ = [
 ("award","What makes Claude Institute a good choice for a digital marketing course?","The course is practical from week one: live classes, real tools, six portfolio projects and a capstone. It covers AI search and AI tools alongside SEO, ads and social media, and includes placement assistance through 100+ recruitment partners."),
 ("info","I don't have a technical background. Can I still join?","Yes. The course starts from the basics, and every tool is taught step by step. If you can use a laptop and the internet, you can follow along."),
 ("calendar","How long is the course and what are the batch timings?","Six months. Choose a weekday evening batch or a weekend batch; your counsellor shares the exact timings for the next intake."),
 ("laptop","Is the course online or offline?","Classes are live online with recordings, and learners in Delhi NCR also get support at our centre."),
 ("cap","Which certificates will I receive?","The Claude Institute Advanced Digital Marketing certificate on completion, plus preparation for free Google, HubSpot and Meta certifications, which those companies issue."),
 ("trend","What placement support do you provide?","Portfolio reviews, CV and LinkedIn makeovers, mock interviews and placement assistance through our 100+ recruitment partners."),
 ("gem","What is the fee? Is EMI available?","Fees depend on the batch and mode. Yes, EMI is available. You can pay by UPI, debit or credit card, net banking, wallets or EMI through our secure payment gateway. Download the brochure or call us for the current fee."),
]

# kept for brochure.py compatibility
CERT_STAGES = CERTS
TOOLS = [t for t, _ in TOOLSTACK]


def h2(pre, hi, post=""):
    return f'{e(pre)} <span class="hl">{e(hi)}</span>{(" " + e(post)) if post else ""}'


def build():
    total = len(DM_MODULES)
    tabs = [("placements","Placements"),("why","Why Us"),("curriculum","Curriculum"),("skills","Skills"),("projects","Projects"),
            ("certification","Certification"),("batch","Batch"),("fees","Fees"),("admission","Admission"),("faq","FAQ")]
    tabbar = '<nav class="tabbar" aria-label="On this page"><div class="wrap tabbar-in">' + "".join(f'<a href="#{i}">{t}</a>' for i, t in tabs) + '</div></nav>'

    mods = []
    for i, ((_, name, summ, topics), (tools, outs)) in enumerate(zip(DM_MODULES, DM_EXTRA)):
        tint = TINTS[i % len(TINTS)]
        mods.append(f'''      <details class="mcard"{' open' if i == 0 else ''}>
        <summary><span class="mc-ic {tint}">{IC[MOD_ICONS[i]]}</span><span class="mc-tx"><span class="mc-t">Module {i+1:02d}: {e(name)}</span><span class="mc-s">{len(topics)} topics · Tools · Outcomes</span></span><span class="mc-tog" aria-hidden="true"></span></summary>
        <div class="mc-body">
          <h3 class="mc-h">What you'll learn</h3><p>{e(summ)}</p>
          <ul class="mc-topics">{"".join(f"<li>{e(t)}</li>" for t in topics)}</ul>
          <div class="mc-row"><span class="mc-lab">Tools</span>{"".join(f'<span class="chip">{e(t)}</span>' for t in tools)}</div>
          <div class="mc-row"><span class="mc-lab">Key outcomes</span>{"".join(f'<span class="chip chip-ok">{IC["check"]}{e(o)}</span>' for o in outs)}</div>
        </div>
      </details>''')

    skills = "".join(f'''<div class="sk {TINTS[i % len(TINTS)]}"><span class="sk-ic">{IC[ic]}</span><h3>{e(t)}</h3><span class="sk-tag">{e(tag)}</span><p>{e(d)}</p></div>''' for i, (ic, t, tag, d) in enumerate(SKILLS))

    projects = "".join(f'''<article class="pj {tint}">
        <header><div><span class="pj-pill">{IC[ic]}Live Project {i}</span><h3>{e(t)}</h3><p class="pj-sub">{e(sub)}</p></div><span class="pj-logo">{IC[ic]}</span></header>
        <div class="pj-body"><p class="pj-lab">Key objectives</p><ul>{"".join(f"<li>{IC['check']}<span>{e(o)}</span></li>" for o in objs)}</ul>
        <div class="pj-foot"><span>Industry-standard deliverable</span><a class="btn pj-btn" href="#lead-hero" data-lead="syllabus" data-course="dm">{IC['download']}Project brief</a></div></div>
      </article>''' for i, (ic, tint, t, sub, objs) in enumerate(PROJECTS, 1))

    body = f'''{tabbar}
<section class="c-hero">
  <div class="wrap c-hero-grid">
    <div>
      <span class="badge">{IC["shield"]}Live online · Delhi NCR centre</span>
      <h1><span class="hl">Digital Marketing Course</span> with Gen AI</h1>
      <p class="c-lead">Become a job-ready digital marketer with Claude Institute's six-month, live, project-based course and a <strong class="hl">95% placement record</strong>.</p>
      <div class="hero-stats">
        <div class="hs"><span class="hs-ic gold">{IC["star"]}</span><strong>95%</strong><span>Placement rate</span></div>
        <div class="hs"><span class="hs-ic green">{IC["check"]}</span><strong>100+</strong><span>Recruitment partners</span></div>
      </div>
      <ul class="hero-checks">
        <li>{IC["check"]}Master SEO, Google and Meta Ads, GEO and AI tools</li>
        <li>{IC["check"]}6 portfolio projects and a capstone</li>
        <li>{IC["check"]}Interview preparation with expert mentors</li>
        <li>{IC["check"]}Prep for Google, HubSpot and Meta certifications</li>
      </ul>
    </div>
    <div class="form-card" id="lead-hero">
      <div class="fc-head"><p class="fc-t">Get complete details</p><p class="fc-s"><span class="dot"></span>About the course, fees and batches</p><span class="fc-badge">{IC["award"]}</span></div>
      <div class="fc-body">
{lead_form(course="dm", kind="brochure", fid="lf-hero", title="Download brochure", inline=True)}
        <a class="wa-link" href="{WA}" rel="noopener">{WA_SVG}Get updates on WhatsApp</a>
      </div>
    </div>
  </div>
</section>

<section id="placements" class="sec">
  <div class="wrap">
    <div class="sec-head"><h2>{h2("Placement Record at", "Claude Institute")}</h2>
      <p>With a 95% placement record, Claude Institute's learners have moved into roles at agencies, startups and in-house marketing teams.</p></div>
    <div class="place-stack">
      <div class="ps ps1"><strong>95%</strong><span>Placement rate</span></div>
      <div class="ps ps2"><strong>₹25 LPA</strong><span>Highest CTC</span></div>
      <div class="ps ps3"><strong>100+</strong><span>Recruitment partners</span></div>
      <div class="ps ps4"><strong>2500+</strong><span>Students trained</span></div>
    </div>
    <p class="note-c">Based on Claude Institute placement records.</p>
    <div class="roles"><p class="eyebrow-o">Roles our learners move into</p>
      <div class="role-chips">{"".join(f"<span>{r}</span>" for r in ["SEO Executive","Performance Marketer","Social Media Manager","Content Strategist","Email Marketing Executive","Digital Marketing Manager","Marketing Analyst","Freelance Consultant"])}</div></div>
  </div>
</section>

<section id="why" class="sec sec-alt">
  <div class="wrap">
    <div class="sec-head"><span class="badge">{IC["star"]}The R.E.A.D.Y. method</span>
      <h2>Designed for <span class="hl ul">Employment</span></h2>
      <p>Why Claude Institute's digital marketing course stands apart: every part of it is built to get you hired.</p></div>
    <div class="letter-grid">{"".join(f'<div class="lt"><span class="lt-l">{l}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>' for l, t, d in READY)}</div>
    <div class="cmp">
      <div class="cmp-h"><span>Features</span><span class="me">Claude Institute</span><span>Typical courses</span></div>
      {"".join(f'<div class="cmp-r"><span class="cmp-f">{e(f)}</span><span class="cmp-y">{IC["check"]}{e(y)}</span><span class="cmp-n">{IC["x"]}{e(n)}</span></div>' for f, y, n in COMPARE)}
      <div class="cmp-cta"><p class="cmp-ct">Get job-ready in 6 months</p><p>Join 2500+ students trained at Claude Institute.</p><a class="btn btn-white" href="#lead-hero" data-lead="brochure" data-course="dm">Apply now {IC["arrow"]}</a></div>
    </div>
  </div>
</section>

<section id="curriculum" class="sec">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow-o">Detailed syllabus</p><h2>{h2("The Digital Marketing", "Master Curriculum")}</h2>
      <p>{total} modules across six months. Open any module to see topics, tools and outcomes.</p></div>
    <div class="mlist">
{chr(10).join(mods)}
    </div>
    <div class="dash-box"><h3>Want the full module-by-module curriculum?</h3><p>Download the brochure for every topic, tool, project and batch detail in one place.</p>
      <a class="btn btn-grad" href="#lead-hero" data-lead="syllabus" data-course="dm">{IC["download"]}Download full curriculum</a></div>
  </div>
</section>

<section id="skills" class="sec sec-alt">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow-o">Industry-relevant skills</p><h2>{h2("Skills You Will", "Master")}</h2>
      <p>An all-round programme covering {total} core modules and the skills employers hire for.</p></div>
    <div class="sk-wrap"><h3 class="sk-wrap-t">Core modules and competencies</h3>
      <div class="sk-grid">{skills}</div>
      <div class="grad-cta"><h3>Want to know more?</h3><p>Get the detailed module-wise curriculum, tool list and placement report in our brochure.</p>
        <a class="btn btn-white" href="#lead-hero" data-lead="syllabus" data-course="dm">{IC["download"]}Download complete syllabus</a></div>
    </div>
  </div>
</section>

<section id="projects" class="sec">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow-o">Industry-relevant projects</p><h2>Digital Marketing Certification <span class="hl">Taught Through Live Projects</span></h2>
      <p>Theory alone isn't enough. You'll complete six real-world projects and {total} module assignments for practical, portfolio-ready learning.</p></div>
    <div class="pj-list">{projects}</div>
    <div class="grad-cta big"><span class="gc-ic">{IC["download"]}</span><h3>Get the complete project list</h3><p>Download the brochure to see every project, assignment and deliverable in the course.</p>
      <a class="btn btn-white" href="#lead-hero" data-lead="brochure" data-course="dm">Start learning {IC["arrow"]}</a></div>
    <div class="sec-head" style="margin-top:70px"><h2>Build a <span class="hl">Standout Portfolio</span></h2>
      <p>Show employers what you can do with a portfolio of <strong>6 projects and {total} assignments</strong> across SEO, ads, content, video and analytics.</p></div>
    <div class="port-card"><span class="badge sm">Claude Institute Advanced Programme</span><h3 class="port-t">Master the Art of <span class="hl">Digital Marketing</span></h3><p class="muted">Practical training for digital marketing careers in India and abroad.</p>
      <div class="port-rows">
        <div class="pr"><span class="pr-ic t-sky">{IC["trend"]}</span><div><h4>Showcase your skillset</h4><p>Present social media calendars, <strong>Google Ads plans</strong> and SEO audit reports as proof of skill.</p></div></div>
        <div class="pr"><span class="pr-ic t-mint">{IC["calendar"]}</span><div><h4>Master design tools</h4><p>Get confident with <strong>Canva and AI image tools</strong>, and turn projects into case studies recruiters remember.</p></div></div>
        <div class="pr"><span class="pr-ic t-gold">{IC["award"]}</span><div><h4>Pitch clients with confidence</h4><p>Turn your assignments into a <strong>"service deck"</strong> you can send to freelance clients.</p></div></div>
      </div>
      <a class="btn btn-block" href="#lead-hero" data-lead="brochure" data-course="dm">{IC["cap"]}Start my certification</a></div>
  </div>
</section>

<section id="certification" class="sec sec-alt">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow-o">Recognised proof of skill</p><h2>{h2("5-Stage", "Certification Path")}</h2></div>
    <ol class="cpath">{"".join(f'<li><span class="cp-n">0{i}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>' for i, (t, d) in enumerate(CERTS, 1))}</ol>
    <p class="note-c">Google, HubSpot and Meta certifications are issued by those companies.</p>
  </div>
</section>

<section id="batch" class="sec">
  <div class="wrap">
    <div class="sec-head"><h2>{h2("Schedule and", "Benefits")}</h2></div>
    <div class="batch-grid">
      <div class="bt"><span class="bt-ic t-sky">{IC["calendar"]}</span><h3>Weekday batch</h3><p>Live evening classes on weekdays.</p></div>
      <div class="bt"><span class="bt-ic t-gold">{IC["calendar"]}</span><h3>Weekend batch</h3><p>Live classes on Saturday and Sunday.</p></div>
      <div class="bt"><span class="bt-ic t-mint">{IC["play"]}</span><h3>Recordings</h3><p>Every class recorded so you never fall behind.</p></div>
      <div class="bt"><span class="bt-ic t-rose">{IC["users"]}</span><h3>Mentor support</h3><p>Doubt-clearing and feedback on every assignment.</p></div>
    </div>
  </div>
</section>

<section id="fees" class="sec sec-alt">
  <div class="wrap fee-grid">
    <div class="fee-card"><p class="fee-name">Advanced Digital Marketing Programme</p><p class="fee-price">Fee on request</p>
      <ul>{"".join(f"<li>{IC['check']}{e(x)}</li>" for x in ["Claude Institute Advanced Digital Marketing certificate","6 months of live training","Recordings of every class","Google, HubSpot and Meta certification prep","AI-integrated curriculum: GEO and AI tools","Placement assistance with 100+ recruitment partners","Mock interviews and LinkedIn profile optimisation","Portfolio building on 6 projects with mentor feedback"])}</ul>
      <a class="btn btn-white btn-block" href="#lead-hero" data-lead="brochure" data-course="dm">Get fee details {IC["arrow"]}</a><a class="btn btn-gold btn-block" style="margin-top:10px" href="pay.html">Pay now {IC["arrow"]}</a></div>
    <div class="specs"><div class="specs-h"><h3>Programme specs</h3><span>{IC["gem"]}</span></div>
      <dl><dt>Format</dt><dd>Live classes + recordings + live projects</dd><dt>Duration</dt><dd>6 months</dd>
      <dt>Tools taught</dt><dd>SEO, Google Ads, Meta Ads, analytics, content and AI</dd><dt>Career support</dt><dd>Expert mentorship and placement assistance</dd>
      <dt>Mode</dt><dd>Live online, with Delhi NCR centre support</dd></dl>
      <a class="btn btn-gold btn-block" href="#lead-hero" data-lead="brochure" data-course="dm">Download brochure {IC["arrow"]}</a></div>
  </div>
  <div class="wrap">
    <div class="stack-card"><h3>Modern toolstack</h3><div class="stack-grid">{"".join(f'<div><span>{IC[ic]}</span><strong>{e(t)}</strong></div>' for t, ic in TOOLSTACK)}</div></div>
  </div>
</section>

<section id="admission" class="sec">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow-o">Your path to success</p><h2>{h2("Admission", "Process")}</h2>
      <p>Joining Claude Institute is simple. Complete these steps and you're in.</p></div>
    <div class="adm-grid">
      <div class="ad c1"><span class="ad-big" aria-hidden="true">01</span><span class="ad-n">01</span><h3>Apply on the website</h3><p>Fill in the short form to get the brochure and start your application.</p><span class="ad-ic">{IC["laptop"]}</span></div>
      <div class="ad c2"><span class="ad-big" aria-hidden="true">02</span><span class="ad-n">02</span><h3>Talk to a counsellor</h3><p>A detailed call to match your career goals with the programme outcomes.</p><span class="ad-ic">{IC["chat"]}</span></div>
      <div class="ad c3"><span class="ad-big" aria-hidden="true">03</span><span class="ad-n">03</span><h3>Select your batch</h3><p>Choose a weekday or weekend batch that fits your schedule.</p><span class="ad-ic">{IC["doc"]}</span></div>
      <div class="ad c4"><span class="ad-big" aria-hidden="true">04</span><span class="ad-n">04</span><h3>Enrol and begin</h3><p>Complete the fee payment, join orientation and start Module 01.</p><span class="ad-ic">{IC["cap"]}</span></div>
    </div>
  </div>
</section>

<section class="sec sec-alt" aria-labelledby="ov-h">
  <div class="wrap ov">
    <div class="ov-top"><p class="eyebrow-w">Claude Institute</p><h2 id="ov-h">Digital Marketing Course in Delhi NCR and Online</h2>
      <a class="btn" href="#lead-hero" data-lead="brochure" data-course="dm">Download brochure {IC["arrow"]}</a></div>
    <div class="ov-body">
      <details open><summary>{IC["info"]}What is this course?</summary><p>The Advanced Digital Marketing Course at Claude Institute is a six-month, live, project-based programme that teaches you to plan, run and measure marketing across search, AI search, paid ads, social media, email and e-commerce.</p></details>
      <details><summary>{IC["target"]}Benefits</summary><p>Practical skills on real tools, a portfolio of six projects, certification prep and placement assistance through 100+ recruitment partners.</p></details>
      <details><summary>{IC["cap"]}Eligibility</summary><p>Open to students, graduates, working professionals, business owners and freelancers. No prior marketing or technical background is needed.</p></details>
      <details><summary>{IC["award"]}Why choose us</summary><p>Live classes, an AI-integrated syllabus, mentor feedback on every assignment and a 95% placement record.</p></details>
      <details><summary>{IC["users"]}Job roles</summary><p>SEO executive, performance marketer, social media manager, content strategist, email marketing executive, marketing analyst and freelance consultant.</p></details>
    </div>
  </div>
</section>

<section class="sec sec-alt" aria-labelledby="hub-h">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow-o">Go deeper</p><h2 id="hub-h">{h2("Explore Each Skill", "in Depth")}</h2>
      <p>Every skill in this digital marketing course has its own guide. Start with the one you're most curious about.</p></div>
    <div class="rel-grid">{"".join(f'<a class="rel-card" href="{h}"><span>{t}</span><span aria-hidden="true">→</span></a>' for h, t in [("seo-course.html","SEO course"),("ai-search-geo-course.html","AI search (GEO) course"),("google-ads-course.html","Google Ads and performance marketing"),("social-media-marketing-course.html","Social media marketing course"),("content-marketing-course.html","Content marketing and copywriting"),("ai-tools-for-marketers-course.html","AI tools for marketers"),("digital-marketing-course-syllabus.html","Full syllabus explained"),("become-a-digital-marketer.html","How to become a digital marketer"),("is-digital-marketing-a-good-career.html","Is digital marketing a good career?"),("digital-marketing-interview-questions.html","Interview questions and answers"),("how-to-choose-a-digital-marketing-institute.html","How to choose an institute"),("blog.html","All guides and articles")])}</div>
    <p class="note-c">Course content last updated: December 2026.</p>
  </div>
</section>

<section id="faq" class="sec">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow-o">Have questions?</p><h2>{h2("Frequently Asked", "Questions")}</h2><p>Clear your doubts about the curriculum, placements and certifications.</p></div>
    <div class="faq2">{"".join(f'<details{" open" if i == 0 else ""}><summary><span class="fq-ic">{IC[ic]}</span><span class="fq-q">{e(q)}</span><span class="fq-t" aria-hidden="true"></span></summary><p>{e(a)}</p></details>' for i, (ic, q, a) in enumerate(FAQ))}</div>
    <p class="region-links" style="margin-top:30px"><a href="digital-marketing-course-in-delhi.html">Delhi</a><a href="digital-marketing-course-in-noida.html">Noida</a><a href="digital-marketing-course-in-gurgaon.html">Gurgaon</a></p>
  </div>
</section>
<div class="fab-bar" aria-label="Quick contact"><a class="fab call" href="tel:{TEL}" aria-label="Call">{IC["phone"]}<span>Call</span></a><a class="fab wa" href="{WA}" rel="noopener" aria-label="WhatsApp">{WA_SVG}<span>WhatsApp</span></a><a class="fab chat" href="#lead-hero" data-lead="brochure" data-course="dm" aria-label="Enquire">{IC["chat"]}<span>Enquire</span></a></div>
'''
    course = {"@type": "Course", "@id": BASE + PATH + "#course", "name": "Digital Marketing Course with Gen AI",
              "alternateName": ["Advanced Digital Marketing Course", "Digital Marketing Course in Delhi NCR"],
              "educationalCredentialAwarded": "Claude Institute Advanced Digital Marketing Certificate",
              "coursePrerequisites": "No prior marketing or technical experience needed",
              "teaches": ["Search engine optimisation (SEO)", "Generative engine optimisation (GEO)", "Google Ads", "Meta Ads", "Social media marketing",
                          "Content marketing and copywriting", "Email and WhatsApp marketing", "E-commerce marketing", "Google Analytics 4", "AI tools for marketing"],
              "dateModified": "2026-12-10",
              "offers": [{"@type": "Offer", "category": "Paid", "priceCurrency": "INR", "url": BASE + "fees-and-admissions.html", "availability": "https://schema.org/InStock"}],
              "description": "A six-month live, project-based digital marketing course covering SEO, GEO, Google Ads, Meta Ads, social media, email, e-commerce, analytics and AI tools.",
              "url": BASE + PATH, "inLanguage": "en", "educationalLevel": "Beginner", "timeRequired": "P6M",
              "provider": {"@type": "EducationalOrganization", "@id": BASE + "#org", "name": "Claude Institute", "url": BASE},
              "hasCourseInstance": [{"@type": "CourseInstance", "name": "Weekday batch", "courseMode": "Online", "courseWorkload": "P6M", "instructor": {"@id": BASE + "#org"},
                                     "courseSchedule": {"@type": "Schedule", "repeatFrequency": "P1W", "duration": "P6M"}},
                                    {"@type": "CourseInstance", "name": "Weekend batch", "courseMode": "Online", "courseWorkload": "P6M", "instructor": {"@id": BASE + "#org"},
                                     "courseSchedule": {"@type": "Schedule", "repeatFrequency": "P1W", "duration": "P6M", "byDay": ["https://schema.org/Saturday", "https://schema.org/Sunday"]}},
                                    {"@type": "CourseInstance", "name": "Delhi NCR centre support", "courseMode": "Blended", "location": {"@type": "Place", "name": "Claude Institute, Delhi NCR"}}],
              "syllabusSections": [{"@type": "Syllabus", "name": x[1], "description": x[2]} for x in DM_MODULES]}
    return page(PATH, "Digital Marketing Course with Gen AI (6 Months) | Delhi NCR",
                f"Six-month digital marketing course with Gen AI: {total} modules, 6 live projects, 95% placement record and 100+ recruitment partners.",
                CR, [course], body, current=PATH)
