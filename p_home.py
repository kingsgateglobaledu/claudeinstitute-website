from common import *
from p_dm import IC, WA_SVG, WA, TINTS

DM = "digital-marketing-course.html"

ORG = {
    "@type": "EducationalOrganization", "@id": BASE + "#org", "name": "Claude Institute", "url": BASE,
    "logo": BASE + "logo.png",
    "description": "Claude Institute is a digital marketing training institute in India with live online classes and a Delhi NCR centre. Its six-month Digital Marketing Course with Gen AI covers SEO, AI search optimisation, Google and Meta Ads, social media, content, email, analytics and AI tools.",
    "email": EMAIL, "telephone": "+917867848484", "slogan": "Building careers through practical digital skills",
    "contactPoint": {"@type": "ContactPoint", "contactType": "admissions", "telephone": "+917867848484", "email": EMAIL,
                     "areaServed": "IN", "availableLanguage": ["English"]},
    "sameAs": ["https://www.instagram.com/claude.institute/", "https://www.facebook.com/claude.institute"],
    "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Digital marketing courses",
                        "itemListElement": [{"@type": "Offer", "itemOffered": {"@id": BASE + DM + "#course"}}]},
    "alternateName": ["Claude Institute Delhi", "Claude Institute of Digital Marketing"],
    "parentOrganization": {"@type": "Organization", "@id": "https://kgate.co/#org", "name": "Kingsgate Global Education", "url": "https://kgate.co/"},
    "areaServed": [{"@type": "AdministrativeArea", "name": "Delhi NCR"}, {"@type": "City", "name": "New Delhi"},
                   {"@type": "City", "name": "Noida"}, {"@type": "City", "name": "Greater Noida"}, {"@type": "City", "name": "Gurugram", "alternateName": "Gurgaon"}],
    "knowsAbout": ["Digital marketing", "Search engine optimisation", "Generative engine optimisation", "Google Ads", "Meta Ads",
                   "Social media marketing", "Content marketing", "Email marketing", "Google Analytics 4", "AI tools for marketing"],
}
SITE = {"@type": "WebSite", "@id": BASE + "#website", "url": BASE, "name": "Claude Institute", "inLanguage": "en-IN",
        "publisher": {"@id": BASE + "#org"}}
COURSE = {"@type": "Course", "@id": BASE + DM + "#course", "name": "Digital Marketing Course with Gen AI", "url": BASE + DM,
          "educationalCredentialAwarded": "Claude Institute Advanced Digital Marketing Certificate",
          "offers": [{"@type": "Offer", "category": "Paid", "priceCurrency": "INR", "url": BASE + "fees-and-admissions.html"}],
          "hasCourseInstance": [{"@type": "CourseInstance", "courseMode": "Online", "courseWorkload": "P6M"}],
          "description": "A six-month, live, project-based digital marketing course covering SEO, GEO, Google Ads, Meta Ads, social media, content, email, e-commerce, analytics and AI tools.",
          "provider": {"@id": BASE + "#org"}}

FAQ = [
    ("Which is the best digital marketing course for beginners?",
     "A course that starts from the basics, is taught live, and has you work on real projects with real tools. Claude Institute's six-month Digital Marketing Course with Gen AI is built for beginners: no prior marketing or technical background is needed."),
    ("How long does it take to learn digital marketing?",
     "Most learners become job-ready in about six months of structured, practical learning. Our course covers 24 modules over six months, with weekday and weekend batch options."),
    ("Are the classes online or offline?",
     "Classes are live online, and every session is recorded. Learners in Delhi NCR also get support at our centre."),
    ("Will I get a certificate?",
     "Yes. You receive the Claude Institute Advanced Digital Marketing certificate after completing the course, and we prepare you for Google, HubSpot and Meta certifications, which those companies issue."),
    ("Do you help with placements?",
     "Yes. We provide placement assistance through 100+ recruitment partners, along with portfolio reviews, CV and LinkedIn support and mock interviews. Our placement record is 95%."),
    ("Is digital marketing a good career in India?",
     "Digital marketing skills are needed by agencies, startups, brands and local businesses, and they also let you freelance or grow your own business. Roles include SEO executive, performance marketer, social media manager and content strategist."),
    ("What is the fee? Is EMI available?",
     "Fees depend on the batch and mode, and EMI is available. Book a free counselling call or download the brochure for the current fee."),
]


TOOL_LOGOS = {"Meta Ads Manager": ("logos/meta.webp", 96, 64), "Google Analytics 4": ("logos/google-analytics.webp", 83, 96), "Looker Studio": ("logos/looker-studio.webp", 62, 96), "Canva": ("logos/canva.webp", 95, 96), "Semrush": ("logos/semrush.webp", 96, 58), "WordPress": ("logos/wordpress.webp", 96, 96), "Search Console": ("logos/search-console.webp", 96, 95), "Tag Manager": ("logos/tag-manager.webp", 96, 96), "CapCut": ("logos/capcut.webp", 96, 71), "ChatGPT": ("logos/chatgpt.webp", 96, 96), "Gemini": ("logos/gemini.webp", 96, 95), "Claude": ("logos/claude.webp", 96, 96), "Mailchimp": ("logos/mailchimp.webp", 96, 96), "Google Ads": ("logos/google-ads.webp", 96, 87)}


def logo_or_dot(t, c):
    if t in TOOL_LOGOS:
        src, w, h = TOOL_LOGOS[t]
        return f'<img class="tool-logo" src="{src}" width="{w}" height="{h}" alt="" loading="lazy">'
    return f'<i style="background:{c}"></i>'


def chip_link(t, h):
    return f'<a class="hp-chip" href="{h}">{t}</a>'


def build():
    # 1. hero carousel ------------------------------------------------------
    hero = f'''<section class="hp-hero" aria-label="Highlights">
  <div class="hp-rail hp-hero-rail marquee" data-speed="9" data-speed-m="5">
    <article class="hc hc-green">
      <h1>Start, switch or grow your career in <span>digital marketing</span></h1>
      <p>Live, project-based training with Gen AI. Live online classes and our Delhi NCR centre.</p>
      <a class="btn btn-white" href="#enquire" data-lead="counselling">Book free counselling {IC["arrow"]}</a>
      <svg class="hc-art" viewBox="0 0 300 220" aria-hidden="true"><path d="M60 220a120 120 0 1 1 210-80h-70a50 50 0 1 0-70 46z" fill="#f4b943" opacity=".9"/><path d="M150 220a90 90 0 0 1 150-67v67z" fill="#faf3e9" opacity=".25"/><circle cx="168" cy="132" r="34" fill="#faf3e9"/><path d="M152 132l11 11 22-24" stroke="#1f7a5b" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
    </article>
    <article class="hc hc-light">
      <p class="hc-kicker">Flagship programme</p>
      <h2>Digital Marketing Course with Gen AI</h2>
      <p>6 months · 24 modules · 6 live projects</p>
      <a class="btn" href="{DM}">View the course {IC["arrow"]}</a>
      <div class="hc-stats">
        <div><strong>95%</strong><span>Placement record</span></div>
        <div><strong>₹25 LPA</strong><span>Highest CTC</span></div>
        <div><strong>100+</strong><span>Recruitment partners</span></div>
        <div><strong>2500+</strong><span>Students trained</span></div>
      </div>
    </article>
    <article class="hc hc-dark">
      <h2>AI is reshaping marketing</h2>
      <a class="btn btn-ghost-w" href="#ai-series">Explore the AI series {IC["arrow"]}</a>
      <div class="hc-ai"><span class="hc-ai-pill">{IC["spark"]}Claude Institute</span><strong>AI Marketing Series</strong><span class="hc-ai-dots"><i>SEO</i><i>Ads</i><i>Content</i></span></div>
    </article>
  </div>
</section>'''

    # 2. new and popular -----------------------------------------------------
    panels = [
        ("Our programmes", [("cap", "t-teal", "Digital Marketing Course with Gen AI", "6 months · 24 modules", DM),
                            ("spark", "t-violet", "Advanced Digital Marketing with AI", "New · 3 months · 12 modules", "advanced-digital-marketing-ai-course.html"),
                            ("gem", "t-gold", "Fees, EMI and admissions", "Compare programmes", "fees-and-admissions.html")]),
        ("Most popular modules", [("search", "t-teal", "Search Engine Optimisation (SEO)", "Module 05 · Month 2"),
                                  ("mega", "t-rose", "Google Ads: Search and Performance Max", "Module 09 · Month 3"),
                                  ("share", "t-sky", "Meta Ads: Facebook and Instagram", "Module 11 · Month 3")]),
        ("New for 2026", [("cpu", "t-violet", "AI Search Optimisation (GEO and AEO)", "Module 06 · Month 2"),
                          ("spark", "t-gold", "AI Tools for Marketers", "Module 21 · Month 6"),
                          ("film", "t-mint", "Short-form Video and Reels", "Module 14 · Month 4")]),
    ]
    np = "".join(f'''<div class="np-panel"><h3><a href="{items[0][4] if len(items[0]) > 4 else DM + '#curriculum'}">{e(t)} {IC["arrow"]}</a></h3>
      {"".join(f'<a class="np-item" href="{it[4] if len(it) > 4 else DM + "#curriculum"}"><span class="np-thumb {tint}">{IC[ic]}</span><span class="np-tx"><span class="np-src"><span class="np-logo">{MARK}</span>Claude Institute</span><strong>{e(it[2])}</strong><span class="np-meta">{e(it[3])}</span></span></a>' for it in items for ic, tint in [it[:2]])}
    </div>''' for t, items in panels)
    newpop = f'''<section class="hp-sec" aria-labelledby="np-h">
  <div class="wrap"><h2 id="np-h" class="hp-h">New and popular</h2></div>
  <div class="hp-rail np-rail">{np}</div>
</section>'''

    # 3. tools chips ---------------------------------------------------------
    tools = [("Google Ads", "#4285f4"), ("Meta Ads Manager", "#0866ff"), ("Google Analytics 4", "#e37400"), ("Search Console", "#34a853"),
             ("Tag Manager", "#246fdb"), ("Looker Studio", "#669df6"), ("Semrush", "#ff642d"), ("WordPress", "#21759b"),
             ("Canva", "#00c4cc"), ("CapCut", "#111111"), ("ChatGPT", "#10a37f"), ("Gemini", "#8e75ff"), ("Claude", "#d97757"), ("Mailchimp", "#ffe01b")]
    toolrow = f'''<section class="hp-sec hp-tight" aria-labelledby="tl-h">
  <div class="wrap"><h2 id="tl-h" class="hp-h">Master 30+ tools that marketers use every day</h2></div>
  <div class="hp-rail chip-rail marquee" data-speed="15" data-speed-m="8">{"".join(f'<span class="tool-chip">{logo_or_dot(t, c)}{e(t)}</span>' for t, c in tools)}</div>
  <div class="wrap"><p class="hp-note">Tool names are trademarks of their owners. Claude Institute is not affiliated with these companies.</p></div>
</section>'''

    # 4. AI series -----------------------------------------------------------
    ai = [("AI for SEO and GEO", "Rank on Google and get cited by AI assistants.", ["SEO", "GEO", "AEO"], "ai-search-geo-course.html"),
          ("AI for Performance Ads", "Write, test and optimise ads faster.", ["Google", "Meta", "PMax"], "google-ads-course.html"),
          ("AI for Content and Copy", "Plan, draft and edit content with AI.", ["Blogs", "Ads", "Emails"], "content-marketing-course.html"),
          ("AI for Social and Video", "Ideas, scripts and edits for Reels and Shorts.", ["Reels", "Shorts", "Canva"], "social-media-marketing-course.html"),
          ("AI for Marketing Analytics", "Turn GA4 data into clear insights.", ["GA4", "Sheets", "Looker"], "ga4-beginners-guide.html"),
          ("AI Automation for Marketers", "Automate follow-ups and reports.", ["Email", "WhatsApp", "CRM"], "ai-tools-for-marketers-course.html")]
    aicards = "".join(f'''<a class="ai-card" href="{h}"><span class="ai-top"><span class="ai-pill">{IC["spark"]}AI Series</span><span class="ai-t">{e(t)}</span><span class="ai-tags">{"".join(f"<i>{x}</i>" for x in tags)}</span></span>
      <span class="ai-body"><strong>{e(t)}</strong><span>{e(d)}</span><span class="ai-meta">Part of the 6-month course</span></span></a>''' for t, d, tags, h in ai)
    aiser = f'''<section class="hp-dark" id="ai-series" aria-labelledby="ai-h">
  <div class="wrap"><h2 id="ai-h" class="hp-h"><a href="{DM}#curriculum">Introducing the AI Marketing Series {IC["arrow"]}</a></h2><p class="hp-sub">Build the AI skills every marketing role now needs.</p></div>
  <div class="hp-rail ai-rail marquee" data-speed="12" data-speed-m="6">{aicards}</div>
</section>'''

    # 5. two tiles + topics --------------------------------------------------
    tiles = f'''<section class="hp-sec" aria-label="Get started">
  <div class="wrap">
    <div class="tile-row">
      <a class="tile" href="{DM}"><span>Launch a new career</span><span class="tile-ic">{IC["award"]}</span></a>
      <a class="tile" href="hire-from-us.html"><span>Hire our trained marketers</span><span class="tile-ic">{IC["users"]}</span></a>
    </div>
    <h2 class="hp-h" style="margin-top:34px">Explore topics</h2>
  </div>
  <div class="hp-rail chip-rail topic-rail">{"".join(f'<a class="topic-chip" href="{h}">{IC[ic]}{t}</a>' for ic, t, h in [("search","SEO","seo-course.html"),("cpu","AI search (GEO)","ai-search-geo-course.html"),("trend","Performance marketing","google-ads-course.html"),("share","Social media","social-media-marketing-course.html"),("doc","Content marketing","content-marketing-course.html"),("mail","Email and WhatsApp","email-and-whatsapp-marketing-guide.html"),("cart","E-commerce",DM + "#curriculum"),("chart","Analytics","ga4-beginners-guide.html"),("spark","AI tools","ai-tools-for-marketers-course.html")])}</div>
</section>'''

    # 6. what brings you ----------------------------------------------------
    goals = [("cursor", "Start my career"), ("trend", "Change my career"), ("chart", "Grow in my current role"), ("cart", "Grow my business or freelance")]
    brings = f'''<section class="hp-sec" aria-labelledby="gb-h">
  <div class="wrap">
    <div class="goal-box"><h2 id="gb-h">What brings you to Claude Institute today?</h2>
      {"".join(f'<a class="goal" href="#enquire" data-lead="counselling"><span class="goal-ic">{IC[ic]}</span>{t}</a>' for ic, t in goals)}
    </div>
  </div>
</section>'''

    # 7. job-ready tabs ------------------------------------------------------
    tracks = {
        "SEO and AI search": [("search", "t-teal", "SEO Executive", "SEO, Search Console, Semrush", "Months 1–2"),
                              ("cpu", "t-violet", "AI Search (GEO) Specialist", "GEO, AEO, schema, content", "Month 2"),
                              ("pin", "t-gold", "Local SEO Specialist", "Google Business Profile, reviews", "Month 2")],
        "Performance marketing": [("mega", "t-rose", "Google Ads Specialist", "Search, PMax, YouTube", "Month 3"),
                                  ("share", "t-sky", "Meta Ads Specialist", "Facebook, Instagram ads", "Month 3"),
                                  ("funnel", "t-mint", "Performance Marketer", "Funnels, CRO, tracking", "Months 3–5")],
        "Social and content": [("share", "t-sky", "Social Media Manager", "Strategy, community, Reels", "Month 4"),
                               ("doc", "t-gold", "Content Strategist", "Content plans, copy, SEO", "Months 1–2"),
                               ("film", "t-violet", "Video Marketer", "Reels, Shorts, CapCut", "Month 4")],
        "Analytics and growth": [("chart", "t-teal", "Marketing Analyst", "GA4, Looker Studio, reports", "Month 5"),
                                 ("mail", "t-rose", "Email and CRM Marketer", "Email, WhatsApp, automation", "Month 4"),
                                 ("cart", "t-mint", "E-commerce Marketer", "Marketplaces, D2C, ads", "Month 5")],
    }
    tabs = "".join(f'<button type="button" role="tab" class="jt-tab" aria-selected="{"true" if i == 0 else "false"}" data-tab="jt{i}">{e(k)}</button>' for i, k in enumerate(tracks))
    pans = "".join(f'''<div class="jt-panel" id="jt{i}" role="tabpanel"{"" if i == 0 else " hidden"}>{"".join(f'<a class="jt-card" href="{DM}#curriculum"><span class="jt-art {tint}">{IC[ic]}</span><span class="np-src"><span class="np-logo">{MARK}</span>Claude Institute</span><strong>{e(r)}</strong><span class="jt-meta">{e(s)}<br>Covered in {e(m)}</span></a>' for ic, tint, r, s, m in items)}</div>''' for i, items in enumerate(tracks.values()))
    jobready = f'''<section class="hp-grad" aria-labelledby="jr-h">
  <div class="wrap"><h2 id="jr-h" class="hp-h"><a href="{DM}">Get job-ready for an in-demand career {IC["arrow"]}</a></h2><p class="hp-sub">No prior experience needed to get started.</p>
    <div class="jt-tabs" role="tablist" aria-label="Career tracks">{tabs}</div></div>
  <div class="hp-rail jt-rail">{pans}</div>
</section>'''

    # 8. explore careers ----------------------------------------------------
    careers = [("search", "#f4b943", "SEO Specialist", "Grows organic traffic from Google and AI search.", "seo-executive-career.html"),
               ("trend", "#1f7a5b", "Performance Marketer", "Runs paid ads that bring leads and sales.", "performance-marketer-career.html"),
               ("share", "#1f6fae", "Social Media Manager", "Builds brands and communities on social.", "social-media-marketing-course.html"),
               ("doc", "#c2415d", "Content Strategist", "Plans content people search for and share.", "content-marketing-course.html"),
               ("chart", "#6b4fbb", "Marketing Analyst", "Turns campaign data into decisions.", "ga4-beginners-guide.html"),
               ("laptop", "#178a73", "Freelance Marketer", "Serves clients on their own terms.", "start-freelancing-in-digital-marketing.html")]
    car = f'''<section class="hp-sec" aria-labelledby="ec-h">
  <div class="wrap"><div class="hp-hrow"><h2 id="ec-h" class="hp-h">Explore careers</h2><a class="hp-arrow" href="{DM}#placements" aria-label="See placements">{IC["arrow"]}</a></div></div>
  <div class="hp-rail car-rail marquee" data-speed="12" data-speed-m="6">{"".join(f'<a class="car" href="{h}"><span class="car-art" style="--c:{c}"><span class="car-arc"></span><span class="car-ic">{IC[ic]}</span></span><strong>{e(t)}</strong><span>{e(d)}</span></a>' for ic, c, t, d, h in careers)}</div>
</section>'''

    # 9. outcome stat -------------------------------------------------------
    r = 120; circ = 2 * 3.14159 * r
    stat = f'''<section class="hp-sec" aria-labelledby="pr-h">
  <div class="wrap">
    <div class="out-card">
      <div class="out-tx"><h2 id="pr-h">95% placement record</h2><p>Our learners have moved into roles at agencies, startups and in-house marketing teams, with a highest CTC of ₹25 LPA and 100+ recruitment partners.</p>
        <a href="{DM}#placements">Learn more {IC["arrow"]}</a><p class="out-note">Based on Claude Institute placement records.</p></div>
      <svg class="out-ring" viewBox="0 0 300 300" role="img" aria-label="95 percent placement record"><defs><linearGradient id="og" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#4a9fd8"/><stop offset="1" stop-color="#5fd39a"/></linearGradient></defs>
        <circle cx="150" cy="150" r="{r}" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="44"/>
        <circle cx="150" cy="150" r="{r}" fill="none" stroke="url(#og)" stroke-width="44" stroke-dasharray="{circ*0.95:.1f} {circ:.1f}" transform="rotate(-90 150 150)"/>
        <text x="150" y="168" text-anchor="middle" font-size="58" font-weight="800" fill="#fff">95%</text></svg>
    </div>
  </div>
</section>'''

    # 10. why choose + reviews ----------------------------------------------
    why = [("users", "Live classes, not just videos", "Learn live from practitioners, with every class recorded."),
           ("layers", "Real projects", "Six portfolio projects and a capstone on real tools."),
           ("spark", "AI in every module", "GEO and AI tools built into the whole syllabus."),
           ("award", "Career support", "Mock interviews, CV help and 100+ recruitment partners.")]
    IC.setdefault("layers", '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 2l10 5-10 5L2 7z"/><path d="M2 12l10 5 10-5M2 17l10 5 10-5"/></svg>')
    reviews = [("Rahul Sharma", "Research Scholar, New Delhi", "Kingsgate Global Education helped me find the right academic pathway based on my goals."),
               ("Arjun Mehta", "Working Professional, Bengaluru", "The guidance I received for my higher education journey was excellent."),
               ("Sneha Kapoor", "PhD Scholar, Pune", "What impressed me most was the personalized approach."),
               ("Vikram Singh", "UG Student, Hyderabad", "Kingsgate Global Education made the admission process simple and stress-free."),
               ("Ananya Gupta", "Research Professional, Jaipur", "Whether it's admissions, academic guidance, or research support, Kingsgate Global Education provides reliable assistance.")]
    whysec = f'''<section class="hp-sec" aria-labelledby="wc-h">
  <div class="wrap"><h2 id="wc-h" class="hp-h">Why people choose Claude Institute</h2>
    <div class="why-grid">{"".join(f'<div class="why"><span class="why-ic">{IC[ic]}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>' for ic, t, d in why)}</div>
    <h3 class="hp-h3">What learners say about our parent company, Kingsgate Global Education</h3>
  </div>
  <div class="hp-rail rv-rail marquee" data-speed="10" data-speed-m="5">{"".join(f'<figure class="rv"><figcaption><span class="rv-av">{n[0]}</span><span><strong>{e(n)}</strong><span>{e(w)}</span></span></figcaption><blockquote>“{e(q)}”</blockquote></figure>' for n, w, q in reviews)}</div>
  <div class="wrap"><p class="hp-note">Reviews and ratings are for Kingsgate Global Education, as published on <a href="https://kgate.co/">kgate.co</a>: 4.6 on Google, 4.9 on Facebook and 4.7 on Trustpilot.</p></div>
</section>'''

    # 11. explainer (answer-first, for search and AI) -----------------------
    explain = f'''<section class="hp-sec hp-explain" aria-labelledby="ex-h">
  <div class="wrap prose">
    <h2 id="ex-h">What is Claude Institute?</h2>
    <p><strong>Claude Institute is a digital marketing training institute in India, with live online classes and a centre in Delhi NCR.</strong> Its six-month <a href="{DM}">Digital Marketing Course with Gen AI</a> teaches SEO, AI search optimisation, Google and Meta Ads, social media, content, email, e-commerce, analytics and AI tools through live classes and real projects. Claude Institute is part of <a href="https://kgate.co/">Kingsgate Global Education</a>.</p>
    <details class="ex-more"><summary>What is digital marketing, and why learn it now?</summary>
      <p><strong>Digital marketing is promoting a business, product or person through online channels such as search engines, social media, email, websites and paid ads.</strong> Almost every activity can be measured, so marketers see what brings visitors, leads and sales, and improve quickly.</p>
      <p>Search is changing too. People now get answers from Google's AI Overviews and AI assistants, so our course teaches classic SEO together with AI search optimisation.</p></details>
    <details class="ex-more"><summary>SEO, AEO and GEO: what's the difference?</summary>
      <p><strong>SEO</strong> helps your website rank in Google. <strong>AEO</strong> shapes content into clear answers for featured snippets and AI Overviews. <strong>GEO</strong> makes your brand easy for AI assistants like ChatGPT, Gemini and Perplexity to understand and cite. In short: SEO gets you found, AEO makes you the answer, and GEO gets you mentioned by AI.</p></details>
  </div>
</section>'''

    faq = f'''<section class="hp-sec" id="faq" aria-labelledby="hfaq-h">
  <div class="wrap"><h2 id="hfaq-h" class="hp-h">Frequently asked questions</h2>
    <div class="faq2">{"".join(f'<details{" open" if i == 0 else ""}><summary><span class="fq-q">{e(q)}</span><span class="fq-t" aria-hidden="true"></span></summary><p>{e(a)}</p></details>' for i, (q, a) in enumerate(FAQ))}</div>
  </div>
</section>
<div class="fab-bar" aria-label="Quick contact"><a class="fab call" href="tel:{TEL}" aria-label="Call">{IC["phone"]}<span>Call</span></a><a class="fab wa" href="{WA}" rel="noopener" aria-label="WhatsApp">{WA_SVG}<span>WhatsApp</span></a><a class="fab chat" href="#enquire" data-lead="counselling" aria-label="Enquire">{IC["chat"]}<span>Enquire</span></a></div>
'''
    from content_data import BLOG as _BLOG
    latest = _BLOG[::-1][:3]
    blogsec = f'''<section class="hp-sec" aria-labelledby="hb-h">
  <div class="wrap"><div class="hp-hrow"><h2 id="hb-h" class="hp-h">From the blog</h2><a class="hp-arrow" href="blog.html" aria-label="All articles">{IC["arrow"]}</a></div>
    <div class="bl-grid">{"".join(f'<a class="bl-card" href="{d["path"]}"><span class="bl-tag">Guide</span><strong>{e(d["h1"])}</strong><span>{e(d["desc"])}</span><span class="bl-more">Read more →</span></a>' for d in latest)}</div>
  </div>
</section>'''
    body = hero + newpop + toolrow + aiser + tiles + brings + jobready + car + stat + whysec + explain + blogsec + faq
    faq_schema = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    html = page("", "Digital Marketing Course in Delhi NCR with AI | Claude Institute",
                "Join Claude Institute's 6-month digital marketing course with Gen AI in Delhi NCR: live classes, 24 modules, 6 projects and a 95% placement record.",
                None, [ORG, SITE, COURSE, faq_schema], body, current="index.html")
    return "index.html", html
