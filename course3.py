"""Single course: 3-month Digital Marketing Course with Gen AI (data only)."""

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
  ["Account structure and conversion tracking", "Search campaigns, keywords and negatives", "Performance Max and AI Max for Search", "Shopping and e-commerce campaigns with Merchant Center", "Bidding strategies and budget pacing"],
  ["Google Ads", "Keyword Planner", "Merchant Center", "Tag Manager"], ["A lead campaign plan with tracking"]),
 (2, "share", "Meta Ads with Advantage+", "Run Facebook and Instagram campaigns that bring leads and sales, using Meta's AI tools.",
  ["Campaign, ad set and ad structure", "Advantage+ audience, placements and budget", "Instant forms, website leads and WhatsApp ads", "Catalogue ads for e-commerce and marketplace sellers", "Pixel, Conversions API and lead quality"],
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

FAQ = [
 ("award", "What makes Claude Institute a good choice for a digital marketing course?", "The course is practical from week one: live classes, real tools, three portfolio projects and a capstone. AI is built into every module, from prompts and AI search (GEO) to Google and Meta's AI ad tools and no-code automation, and you get placement assistance through 100+ recruitment partners."),
 ("info", "I don't have a marketing or technical background. Can I still join?", "Yes. The course starts from the basics and every tool is taught step by step. It suits students, graduates, working professionals, business owners and freelancers."),
 ("calendar", "How long is the course and what are the batch timings?", "Three months. Choose a weekday evening batch or a weekend batch; your counsellor shares the exact timings for the next intake."),
 ("laptop", "Is the course online or offline?", "Classes are live online with recordings of every session, and learners in Delhi NCR also get support at our centre."),
 ("spark", "Which AI tools will I learn?", "ChatGPT, Gemini, Claude and Perplexity for research and content, AI features in Google Ads and Meta Ads, AI image and video tools in Canva and CapCut, and no-code automation with Zapier, Make and n8n."),
 ("cap", "Which certificates will I receive?", "The Claude Institute Digital Marketing with Gen AI certificate on completion, plus preparation for free Google, HubSpot and Meta certifications, which those companies issue."),
 ("trend", "What placement support do you provide?", "Portfolio reviews, CV and LinkedIn makeovers, mock interviews and placement assistance through our 100+ recruitment partners. No institute can guarantee a job, and results depend on your effort and attendance."),
 ("gem", "What is the fee? Is EMI available?", "The fee depends on the batch and mode. EMI is available, and you can pay by UPI, card, net banking, wallets or EMI through our secure payment gateway. Call us or download the brochure for the current fee."),
]

