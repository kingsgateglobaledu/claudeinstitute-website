"""Single course: 3-month Digital Marketing Course with Gen AI (data only)."""

from syllabus import DM_MODULES, DM_EXTRA

MONTHS = {1: "Foundations, websites and search", 2: "Paid ads, social and retention", 3: "Growth, AI, career and capstone"}

MOD_ICONS = ["monitor","layout","palette","pen","search","spark","doc","pin","mega","play","share","target",
             "users","film","userplus","mail","funnel","cursor","cart","chart","cpu","shield","laptop","cap"]

# (month, icon, name, summary, topics, tools, outcomes): all 24 modules, 8 per month
MODULES = [((old_m + 1) // 2, MOD_ICONS[i], name, summ, topics, tools, outs)
           for i, ((old_m, name, summ, topics), (tools, outs)) in enumerate(zip(DM_MODULES, DM_EXTRA))]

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

FAQ = [
 ("award", "What makes Claude Institute a good choice for a digital marketing course?", "The course is practical from week one: live classes, real tools, six portfolio projects and a capstone. It covers 24 modules in three months, with AI search (GEO) and AI tools built into the syllabus, and you get placement assistance through 100+ recruitment partners."),
 ("info", "I don't have a marketing or technical background. Can I still join?", "Yes. The course starts from the basics and every tool is taught step by step. It suits students, graduates, working professionals, business owners and freelancers."),
 ("calendar", "How long is the course and what are the batch timings?", "Three months. Choose a weekday evening batch or a weekend batch; your counsellor shares the exact timings for the next intake."),
 ("laptop", "Is the course online or offline?", "Classes are live online with recordings of every session, and learners in Delhi NCR also get support at our centre."),
 ("spark", "How can 24 modules fit into three months?", "Classes run every week on a fixed schedule, about eight modules a month, with recordings of every class and assignments between sessions. Projects run alongside the modules, so you practise as you learn."),
 ("cap", "Which certificates will I receive?", "The Claude Institute Digital Marketing with Gen AI certificate on completion, plus preparation for free Google, HubSpot and Meta certifications, which those companies issue."),
 ("trend", "What placement support do you provide?", "Portfolio reviews, CV and LinkedIn makeovers, mock interviews and placement assistance through our 100+ recruitment partners. No institute can guarantee a job, and results depend on your effort and attendance."),
 ("gem", "What is the fee? Is EMI available?", "The fee depends on the batch and mode. EMI is available, and you can pay by UPI, card, net banking, wallets or EMI through our secure payment gateway. Call us or download the brochure for the current fee."),
]

