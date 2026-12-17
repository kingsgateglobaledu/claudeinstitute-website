"""3-month Advanced Digital Marketing with AI course page."""
from common import *
from p_dm import IC, WA_SVG, TINTS, h2

PATH = "advanced-digital-marketing-ai-course.html"
CR = [("Home", "index.html"), ("Advanced Digital Marketing with AI (3 Months)", PATH)]
WA = "https://wa.me/917867848484?text=Hi%20Claude%20Institute%2C%20I%27d%20like%20details%20about%20the%203-month%20Advanced%20Digital%20Marketing%20with%20AI%20course."
COURSE = "ai3"

MONTHS = {1: "AI-first foundations and search", 2: "Paid ads, social and content with AI", 3: "Automation, analytics and career"}

# (month, icon, name, summary, topics, tools, outcomes)
MODULES = [
 (1, "spark", "AI-First Marketing and Prompt Engineering", "Use AI assistants as a daily marketing co-worker, with prompts that give reliable, on-brand output.",
  ["How AI is changing search, ads and content", "Prompt frameworks for research, copy and planning", "Building reusable prompt libraries and custom GPTs", "Fact-checking, brand safety and responsible AI use"],
  ["ChatGPT", "Gemini", "Claude", "Perplexity"], ["Personal prompt library", "AI-assisted market research brief"]),
 (1, "layout", "Websites and Landing Pages with AI", "Build fast, mobile-friendly landing pages that turn ad clicks into enquiries.",
  ["Domains, hosting and site structure", "WordPress and page builders", "AI for page copy, images and layout ideas", "Landing page conversion basics"],
  ["WordPress", "Elementor", "Canva"], ["A live lead-generation landing page"]),
 (1, "search", "SEO with AI", "Research, optimise and fix websites so they rank on Google, with AI speeding up every step.",
  ["AI-assisted keyword and competitor research", "On-page SEO and content briefs", "Technical SEO: speed, indexing, structured data", "Link building and digital PR basics"],
  ["Search Console", "Semrush", "Keyword Planner", "PageSpeed Insights"], ["SEO audit with a 90-day action plan"]),
 (1, "cpu", "AI Search Optimisation (GEO and AEO) and Local SEO", "Get your brand cited in AI Overviews, ChatGPT and Perplexity, and found on Google Maps.",
  ["How AI Overviews and AI assistants pick sources", "Answer-first content and entity optimisation", "Schema markup for AI search", "Google Business Profile and local reviews"],
  ["Google Business Profile", "Schema tools", "ChatGPT", "Perplexity"], ["GEO visibility check for a real brand"]),
 (2, "mega", "Google Ads with AI: Search, Performance Max and AI Max", "Plan, launch and optimise Google campaigns using Google's AI features with human control.",
  ["Account structure and conversion tracking", "Search campaigns, keywords and negatives", "Performance Max and AI Max for Search", "Bidding strategies and budget pacing"],
  ["Google Ads", "Keyword Planner", "Tag Manager"], ["A lead campaign plan with tracking"]),
 (2, "share", "Meta Ads with Advantage+", "Run Facebook and Instagram campaigns that bring leads and sales, using Meta's AI tools.",
  ["Campaign, ad set and ad structure", "Advantage+ audience, placements and budget", "Instant forms, website leads and WhatsApp ads", "Pixel, Conversions API and lead quality"],
  ["Meta Ads Manager", "Events Manager", "WhatsApp Business"], ["A full-funnel Meta Ads campaign"]),
 (2, "film", "Social Media, Reels and AI Creative", "Create scroll-stopping posts, carousels and short videos faster with AI tools.",
  ["Platform strategy for Instagram, LinkedIn and YouTube", "Hooks, scripts and storyboards with AI", "AI image and video creation and editing", "Content calendars and community management"],
  ["Canva", "CapCut", "AI image and video tools"], ["30-day content calendar", "Three edited Reels"]),
 (2, "pen", "Content Marketing and Copywriting with Generative AI", "Write ads, blogs, emails and scripts that persuade, using AI for speed and humans for judgement.",
  ["Copywriting frameworks: AIDA, PAS and more", "AI-assisted blogs, ad copy and emails", "Editing AI drafts for voice, accuracy and E-E-A-T", "Repurposing one idea across channels"],
  ["ChatGPT", "Claude", "Gemini", "Grammar tools"], ["Ad copy and blog portfolio pieces"]),
 (3, "mail", "Email, WhatsApp and CRM Automation", "Nurture leads automatically with personalised email and WhatsApp journeys.",
  ["List building and segmentation", "Welcome, nurture and re-engagement journeys", "WhatsApp Business broadcasts and templates", "CRM pipelines and lead scoring"],
  ["Mailchimp", "WhatsApp Business", "HubSpot CRM"], ["An automated five-step nurture journey"]),
 (3, "funnel", "Marketing Automation and AI Agents", "Build no-code workflows and AI agents that handle repetitive marketing tasks.",
  ["No-code automation basics: triggers and actions", "Connecting forms, sheets, CRM and email", "AI agents for research, content and reporting", "Testing, monitoring and data privacy"],
  ["Zapier", "Make", "n8n", "ChatGPT"], ["A working lead-to-CRM automation"]),
 (3, "chart", "Analytics with GA4, Tag Manager and AI Insights", "Measure what works across channels and turn data into clear decisions.",
  ["GA4 events, conversions and reports", "Tag Manager setup without code", "Looker Studio dashboards", "Using AI to analyse data and write insights"],
  ["Google Analytics 4", "Tag Manager", "Looker Studio", "Google Sheets"], ["A live marketing dashboard"]),
 (3, "cap", "Capstone, Freelancing and Interview Preparation", "Bring every skill together and prepare for jobs or client work.",
  ["Capstone: full AI-powered marketing plan for a real business", "Freelancing: pricing, proposals and client handling", "CV, LinkedIn and portfolio reviews", "Mock interviews with feedback"],
  ["Canva", "LinkedIn", "Google Slides"], ["Capstone presentation", "Interview-ready portfolio"]),
]

PROJECTS = [
 ("search", "t-teal", "AI Search and SEO Audit", "Improve Google and AI-search visibility for a local business",
  ["Audit the site with Search Console and crawl tools.", "Check how AI assistants describe the brand today.", "Fix on-page issues and add schema and answer-first content.", "Deliver a 90-day SEO and GEO action plan."]),
 ("mega", "t-rose", "Google and Meta Lead Campaign", "Plan a lead campaign for an education or healthcare brand",
  ["Set up conversion tracking with Tag Manager and the Meta Pixel.", "Build Google Search and Meta Advantage+ campaign structures.", "Write ad copy and creatives with AI, then human-edit them.", "Forecast budget, leads and cost per lead."]),
 ("funnel", "t-gold", "Automation and Reporting System", "Automate lead follow-up and reporting for a growing business",
  ["Send form leads to a CRM and Google Sheets automatically.", "Trigger a welcome email and WhatsApp message.", "Build a Looker Studio dashboard for leads and spend.", "Use AI to write a weekly performance summary."]),
]

COMPARE = [("Duration", "3 months", "6 months"),
           ("Modules", "12 AI-focused modules", "24 modules"),
           ("Pace", "Fast-track, intensive", "Step by step, more practice time"),
           ("Projects", "3 projects + capstone", "6 projects + capstone"),
           ("Best for", "Upskilling quickly, working marketers, business owners", "Beginners building a full career foundation"),
           ("AI coverage", "AI in every module, plus automation and AI agents", "AI tools and GEO built into the syllabus")]

FAQ = [
 ("info", "Who is the 3-month Advanced Digital Marketing with AI course for?", "Working marketers who want AI skills, graduates who want a fast-track route into digital marketing, business owners and freelancers. No prior marketing experience is required, but the pace is faster than our six-month course."),
 ("calendar", "How is this different from the 6-month course?", "The 3-month course covers 12 AI-focused modules at a faster pace with three projects and a capstone. The 6-month course covers 24 modules with more practice time and six projects. Your counsellor can help you choose."),
 ("laptop", "Is the course online or offline?", "Classes are live online with recordings of every session, and learners in Delhi NCR also get support at our centre."),
 ("spark", "Which AI tools will I learn?", "ChatGPT, Gemini, Claude and Perplexity for research and content, AI features in Google Ads and Meta Ads, AI image and video tools in Canva and CapCut, and no-code automation with Zapier, Make and n8n."),
 ("cap", "Will I get a certificate?", "Yes. You receive the Claude Institute Advanced Digital Marketing with AI certificate on completion, and preparation for free Google and Meta certifications, which those companies issue."),
 ("trend", "Do you provide placement support?", "Yes. You get CV and LinkedIn reviews, mock interviews and placement assistance through our 100+ recruitment partners. No institute can guarantee a job, and results depend on your effort and attendance."),
 ("gem", "What is the fee? Is EMI available?", "The fee depends on the batch and mode. EMI is available, and you can pay by UPI, card, net banking, wallets or EMI through our secure payment gateway. Call us or download the brochure for the current fee."),
]


def build():
    total = len(MODULES)
    tabs = [("overview", "Overview"), ("curriculum", "Curriculum"), ("projects", "Projects"), ("compare", "3 vs 6 months"),
            ("certification", "Certification"), ("fees", "Fees"), ("faq", "FAQ")]
    tabbar = '<nav class="tabbar" aria-label="On this page"><div class="wrap tabbar-in">' + "".join(f'<a href="#{i}">{t}</a>' for i, t in tabs) + '</div></nav>'

    mods = []
    for i, (mo, ic, name, summ, topics, tools, outs) in enumerate(MODULES):
        tint = TINTS[i % len(TINTS)]
        head = f'<h3 class="mo3-h">Month {mo}: {e(MONTHS[mo])}</h3>' if i == 0 or MODULES[i - 1][0] != mo else ""
        mods.append(f'''{head}      <details class="mcard"{' open' if i == 0 else ''}>
        <summary><span class="mc-ic {tint}">{IC[ic]}</span><span class="mc-tx"><span class="mc-t">Module {i+1:02d}: {e(name)}</span><span class="mc-s">Month {mo} · {len(topics)} topics · Tools · Outcomes</span></span><span class="mc-tog" aria-hidden="true"></span></summary>
        <div class="mc-body">
          <h4 class="mc-h">What you'll learn</h4><p>{e(summ)}</p>
          <ul class="mc-topics">{"".join(f"<li>{e(t)}</li>" for t in topics)}</ul>
          <div class="mc-row"><span class="mc-lab">Tools</span>{"".join(f'<span class="chip">{e(t)}</span>' for t in tools)}</div>
          <div class="mc-row"><span class="mc-lab">Key outcomes</span>{"".join(f'<span class="chip chip-ok">{IC["check"]}{e(o)}</span>' for o in outs)}</div>
        </div>
      </details>''')

    projects = "".join(f'''<article class="pj {tint}">
        <header><div><span class="pj-pill">{IC[ic]}Live Project {i}</span><h3>{e(t)}</h3><p class="pj-sub">{e(sub)}</p></div><span class="pj-logo">{IC[ic]}</span></header>
        <div class="pj-body"><p class="pj-lab">Key objectives</p><ul>{"".join(f"<li>{IC['check']}<span>{e(o)}</span></li>" for o in objs)}</ul>
        <div class="pj-foot"><span>Portfolio-ready deliverable</span><a class="btn pj-btn" href="#lead-hero" data-lead="syllabus" data-course="{COURSE}">{IC['download']}Project brief</a></div></div>
      </article>''' for i, (ic, tint, t, sub, objs) in enumerate(PROJECTS, 1))

    who = [("users", "Working marketers", "Add AI, automation and AI search to the skills you already use."),
           ("cap", "Graduates in a hurry", "A fast-track route into digital marketing jobs in three months."),
           ("trend", "Business owners", "Run your own Google, Meta and AI-powered marketing with confidence."),
           ("laptop", "Freelancers", "Offer higher-value AI marketing and automation services to clients.")]

    body = f'''{tabbar}
<section class="c-hero">
  <div class="wrap c-hero-grid">
    <div>
      <span class="badge">{IC["spark"]}New · 3-month fast-track · Live online</span>
      <h1><span class="hl">Advanced Digital Marketing</span> with AI (3 Months)</h1>
      <p class="c-lead">A fast-track, live course in Delhi NCR and online that teaches AI-powered SEO, AI search (GEO), Google and Meta Ads, content, automation and analytics in <strong class="hl">12 practical modules</strong>.</p>
      <div class="hero-stats">
        <div class="hs"><span class="hs-ic gold">{IC["calendar"]}</span><strong>3 months</strong><span>Fast-track</span></div>
        <div class="hs"><span class="hs-ic green">{IC["check"]}</span><strong>100+</strong><span>Recruitment partners</span></div>
      </div>
      <ul class="hero-checks">
        <li>{IC["check"]}AI in every module: prompts, creative, ads and agents</li>
        <li>{IC["check"]}3 live projects and a capstone</li>
        <li>{IC["check"]}No-code automation with Zapier, Make and n8n</li>
        <li>{IC["check"]}Placement assistance and interview preparation</li>
      </ul>
    </div>
    <div class="form-card" id="lead-hero">
      <div class="fc-head"><p class="fc-t">Get complete details</p><p class="fc-s"><span class="dot"></span>Syllabus, fees and next batch</p><span class="fc-badge">{IC["award"]}</span></div>
      <div class="fc-body">
{lead_form(course=COURSE, kind="brochure", fid="lf-hero", title="Download brochure", inline=True)}
        <a class="wa-link" href="{WA}" rel="noopener">{WA_SVG}Get updates on WhatsApp</a>
      </div>
    </div>
  </div>
</section>

<section id="overview" class="sec">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow-o">Course overview</p><h2>{h2("Who This", "AI Course", "Is For")}</h2>
      <p>The Advanced Digital Marketing with AI course is a three-month, live, project-based programme from Claude Institute. It is built for people who want job-ready AI marketing skills quickly.</p></div>
    <div class="batch-grid">{"".join(f'<div class="bt"><span class="bt-ic {TINTS[i]}">{IC[ic]}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, (ic, t, d) in enumerate(who))}</div>
    <div class="place-stack" style="margin-top:40px">
      <div class="ps ps1"><strong>95%</strong><span>Placement record</span></div>
      <div class="ps ps2"><strong>₹25 LPA</strong><span>Highest CTC</span></div>
      <div class="ps ps3"><strong>100+</strong><span>Recruitment partners</span></div>
      <div class="ps ps4"><strong>2500+</strong><span>Students trained</span></div>
    </div>
    <p class="note-c">Claude Institute figures, based on Claude Institute placement records.</p>
  </div>
</section>

<section id="curriculum" class="sec sec-alt">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow-o">Detailed syllabus</p><h2>{h2("The 3-Month", "AI Marketing Curriculum")}</h2>
      <p>{total} modules across three months. Open any module to see topics, tools and outcomes.</p></div>
    <div class="mlist">
{chr(10).join(mods)}
    </div>
    <div class="dash-box"><h3>Want the full curriculum?</h3><p>Download the brochure for every topic, tool, project and batch detail.</p>
      <a class="btn btn-grad" href="#lead-hero" data-lead="syllabus" data-course="{COURSE}">{IC["download"]}Download full curriculum</a></div>
  </div>
</section>

<section id="projects" class="sec">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow-o">Learn by doing</p><h2>Three Live Projects <span class="hl">Plus a Capstone</span></h2>
      <p>Every month ends with a real-world project, so you finish with a portfolio that shows employers and clients what you can do.</p></div>
    <div class="pj-list">{projects}</div>
  </div>
</section>

<section id="compare" class="sec sec-alt">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow-o">Choose the right course</p><h2>{h2("3-Month vs 6-Month", "Course")}</h2>
      <p>Both courses are live, practical and include placement assistance. Pick the pace that suits you.</p></div>
    <div class="table-scroll"><table class="modules cmp3">
      <thead><tr><th scope="col">Feature</th><th scope="col">Advanced Digital Marketing with AI</th><th scope="col"><a href="digital-marketing-course.html">Digital Marketing Course with Gen AI</a></th></tr></thead>
      <tbody>{"".join(f"<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td></tr>" for a, b, c in COMPARE)}</tbody>
    </table></div>
    <p class="note-c" style="margin-top:18px">Not sure which one fits? <a href="#lead-hero" data-lead="counselling" data-course="{COURSE}">Book a free counselling call</a>.</p>
  </div>
</section>

<section id="certification" class="sec">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow-o">Proof of skill</p><h2>{h2("Certification", "Path")}</h2></div>
    <ol class="cpath">{"".join(f'<li><span class="cp-n">0{i}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>' for i, (t, d) in enumerate([("Module assessments", "Quick checks after every module"), ("Three projects", "Graded with mentor feedback"), ("Platform certification prep", "Google and Meta"), ("Capstone review", "Present an AI-powered marketing plan"), ("Claude Institute certificate", "Advanced Digital Marketing with AI")], 1))}</ol>
    <p class="note-c">Google and Meta certifications are issued by those companies.</p>
  </div>
</section>

<section id="fees" class="sec sec-alt">
  <div class="wrap fee-grid">
    <div class="fee-card"><p class="fee-name">Advanced Digital Marketing with AI (3 Months)</p><p class="fee-price">Fee on request</p>
      <ul>{"".join(f"<li>{IC['check']}{e(x)}</li>" for x in ["3 months of live training", "Recordings of every class", "12 AI-focused modules", "3 projects and a capstone with mentor feedback", "Google and Meta certification prep", "Claude Institute certificate", "CV, LinkedIn and mock interview support", "Placement assistance with 100+ recruitment partners"])}</ul>
      <a class="btn btn-white btn-block" href="#lead-hero" data-lead="brochure" data-course="{COURSE}">Get fee details {IC["arrow"]}</a><a class="btn btn-gold btn-block" style="margin-top:10px" href="pay.html">Pay now {IC["arrow"]}</a></div>
    <div class="specs"><div class="specs-h"><h3>Programme specs</h3><span>{IC["gem"]}</span></div>
      <dl><dt>Format</dt><dd>Live classes + recordings + live projects</dd><dt>Duration</dt><dd>3 months</dd>
      <dt>Batches</dt><dd>Weekday or weekend</dd><dt>Prerequisites</dt><dd>None, but the pace is fast</dd>
      <dt>Mode</dt><dd>Live online, with Delhi NCR centre support</dd><dt>EMI</dt><dd>Available</dd></dl>
      <a class="btn btn-gold btn-block" href="#lead-hero" data-lead="brochure" data-course="{COURSE}">Download brochure {IC["arrow"]}</a></div>
  </div>
</section>

<section id="faq" class="sec">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow-o">Have questions?</p><h2>{h2("Frequently Asked", "Questions")}</h2></div>
    <div class="faq2">{"".join(f'<details{" open" if i == 0 else ""}><summary><span class="fq-ic">{IC[ic]}</span><span class="fq-q">{e(q)}</span><span class="fq-t" aria-hidden="true"></span></summary><p>{e(a)}</p></details>' for i, (ic, q, a) in enumerate(FAQ))}</div>
    <p class="region-links" style="margin-top:30px"><a href="digital-marketing-course.html">6-month Digital Marketing Course</a><a href="ai-tools-for-marketers-course.html">AI tools for marketers</a><a href="ai-search-geo-course.html">AI search (GEO)</a><a href="fees-and-admissions.html">Fees and admissions</a></p>
    <p class="note-c">Course content last updated: December 2026.</p>
  </div>
</section>
<div class="fab-bar" aria-label="Quick contact"><a class="fab call" href="tel:{TEL}" aria-label="Call">{IC["phone"]}<span>Call</span></a><a class="fab wa" href="{WA}" rel="noopener" aria-label="WhatsApp">{WA_SVG}<span>WhatsApp</span></a><a class="fab chat" href="#lead-hero" data-lead="brochure" data-course="{COURSE}" aria-label="Enquire">{IC["chat"]}<span>Enquire</span></a></div>
'''
    course = {"@type": "Course", "@id": BASE + PATH + "#course", "name": "Advanced Digital Marketing with AI (3 Months)",
              "alternateName": ["3-month digital marketing course with AI", "AI digital marketing course in Delhi NCR"],
              "educationalCredentialAwarded": "Claude Institute Advanced Digital Marketing with AI Certificate",
              "coursePrerequisites": "No prior marketing experience required",
              "teaches": ["Prompt engineering for marketing", "SEO with AI", "Generative engine optimisation (GEO)", "Google Ads Performance Max and AI Max",
                          "Meta Ads Advantage+", "AI content and creative", "Marketing automation and AI agents", "Google Analytics 4"],
              "dateModified": "2026-12-18",
              "offers": [{"@type": "Offer", "category": "Paid", "priceCurrency": "INR", "url": BASE + "fees-and-admissions.html", "availability": "https://schema.org/InStock"}],
              "description": "A three-month live, project-based course in AI-powered digital marketing: SEO, GEO, Google and Meta Ads, content, automation and analytics.",
              "url": BASE + PATH, "inLanguage": "en", "educationalLevel": "Intermediate", "timeRequired": "P3M",
              "provider": {"@type": "EducationalOrganization", "@id": BASE + "#org", "name": "Claude Institute", "url": BASE},
              "hasCourseInstance": [{"@type": "CourseInstance", "name": "Weekday batch", "courseMode": "Online", "courseWorkload": "P3M", "instructor": {"@id": BASE + "#org"},
                                     "courseSchedule": {"@type": "Schedule", "repeatFrequency": "P1W", "duration": "P3M"}},
                                    {"@type": "CourseInstance", "name": "Weekend batch", "courseMode": "Online", "courseWorkload": "P3M", "instructor": {"@id": BASE + "#org"},
                                     "courseSchedule": {"@type": "Schedule", "repeatFrequency": "P1W", "duration": "P3M", "byDay": ["https://schema.org/Saturday", "https://schema.org/Sunday"]}}],
              "syllabusSections": [{"@type": "Syllabus", "name": m[2], "description": m[3]} for m in MODULES]}
    faqld = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for _, q, a in FAQ]}
    return PATH, page(PATH, "Advanced Digital Marketing Course with AI (3 Months) | Delhi NCR",
                      "3-month live course in AI digital marketing: SEO, GEO, Google and Meta Ads, automation and analytics. 3 projects, capstone and placement help.",
                      CR, [course, faqld], body, current=PATH)

PAGES = [build]
