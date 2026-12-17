from common import *

DM = "digital-marketing-course.html"
CITY = {"delhi": ("Delhi", "digital-marketing-course-in-delhi.html"),
        "noida": ("Noida", "digital-marketing-course-in-noida.html"),
        "gurgaon": ("Gurgaon", "digital-marketing-course-in-gurgaon.html")}

AREAS = {
 "connaught-place": dict(city="delhi", name="Connaught Place", region="Central Delhi",
  nearby="Barakhamba Road, Janpath, Kasturba Gandhi Marg, Mandi House, Gole Market and Paharganj",
  lead="For working professionals, students and business owners around Connaught Place and Central Delhi who want a practical, AI-focused digital marketing course.",
  answer="Claude Institute's three-month Digital Marketing Course with Gen AI serves learners around Connaught Place and Central Delhi through live classes with recordings, plus support at our Delhi NCR centre. It covers SEO, AI search (GEO), Google and Meta Ads, social media, content, email, analytics and AI tools through three real projects.",
  local_h="Digital marketing skills for Connaught Place's offices and businesses",
  local="Connaught Place is one of Delhi's main business districts, with corporate offices, startups, agencies, co-working spaces, restaurants and retail brands, and it is easy to reach through the Rajiv Chowk metro interchange. Professionals working here often upskill in performance marketing, analytics and AI tools, while the area's many brands and agencies hire people who can run campaigns and show results.",
  best_h="How to choose the best digital marketing course near Connaught Place",
  best=["Live classes with recordings, so you can learn around office hours", "Real projects on Google Ads, Meta Ads, GA4 and Search Console", "An up-to-date syllabus that covers AI tools and AI search (GEO)", "Weekend batches for working professionals", "Clear placement support and honest figures, not job guarantees", "A free counselling call or demo before you pay"],
  who=["Working professionals in Central Delhi offices", "Agency and startup employees filling skill gaps", "Students and graduates from Central Delhi", "Business owners and retailers in and around CP"],
  faq=[("Which is the best digital marketing course near Connaught Place?", "The best course for you is one with live classes, real projects on real tools, an AI-ready syllabus and honest placement support. Claude Institute's three-month Digital Marketing Course with Gen AI offers all of these, with weekend batches for working professionals."),
       ("Can I study after office hours in Connaught Place?", "Yes. Weekday evening and weekend batches are available, and every class is recorded."),
       ("Is the course online or at a centre?", "Classes are live online with recordings, with support at our Delhi NCR centre. Call +91 78678 48484 for directions and batch dates."),
       ("Do you offer placement assistance?", "Yes, through 100+ recruitment partners, along with CV reviews and mock interviews.")]),
 "laxmi-nagar": dict(city="delhi", name="Laxmi Nagar", region="East Delhi",
  nearby="Preet Vihar, Nirman Vihar, Shakarpur, Mayur Vihar and Patparganj",
  lead="For students, graduates and job-seekers in Laxmi Nagar and East Delhi who want practical, job-ready digital marketing skills with AI.",
  answer="Claude Institute offers a three-month Digital Marketing Course with Gen AI for learners in Laxmi Nagar and East Delhi. Classes are live online with recordings, with support at our Delhi NCR centre, and cover SEO, AI search, Google and Meta Ads, social media, email and analytics through three real projects.",
  local_h="Why digital marketing skills matter in Laxmi Nagar",
  local="Laxmi Nagar is one of East Delhi's best-known education hubs, with many coaching centres, computer institutes and small businesses that depend on enquiries. These businesses increasingly find students and customers through Google search, Google Maps, Instagram and WhatsApp, which creates local demand for people who can run lead-generation campaigns, local SEO and social media.",
  who=["College students and recent graduates from East Delhi", "Coaching and tuition teachers who want more admissions online", "Job-seekers switching from sales, BPO or customer service", "Shop and business owners in Laxmi Nagar, Shakarpur and Preet Vihar"],
  faq=[("Is there a digital marketing course near Laxmi Nagar?", "Yes. Claude Institute's course is taught live online, so you can join from Laxmi Nagar without daily travel, and you can also get support at our Delhi NCR centre. Call +91 78678 48484 for directions and batch details."),
       ("Can coaching institutes in Laxmi Nagar use these skills?", "Yes. The course covers Google Ads lead campaigns, local SEO, Google Business Profile and WhatsApp follow-ups, which are the main ways coaching institutes get admissions online."),
       ("Which batch suits college students?", "Weekday evening and weekend batches are available, so you can study alongside college."),
       ("Do I need a technical background?", "No. The course starts from the basics.")]),
 "rajouri-garden": dict(city="delhi", name="Rajouri Garden", region="West Delhi",
  nearby="Tagore Garden, Subhash Nagar, Tilak Nagar, Ramesh Nagar and Punjabi Bagh",
  lead="For learners and business owners in Rajouri Garden and West Delhi who want to master digital marketing, from Instagram and Reels to Google Ads and AI tools.",
  answer="Claude Institute's three-month Digital Marketing Course with Gen AI is open to learners in Rajouri Garden and West Delhi. You learn live online with recordings, with support at our Delhi NCR centre, and build skills in social media, Meta Ads, Google Ads, SEO, e-commerce and analytics through real projects.",
  local_h="Digital marketing for West Delhi's retail and food businesses",
  local="Rajouri Garden is known for its busy markets, fashion and jewellery stores, and restaurants. Retail and food businesses like these now win customers through Instagram, Reels, Google Maps reviews and Meta Ads, so skills in social media, short-form video, local SEO and e-commerce marketing are directly useful, whether you work in-house, freelance or run your own store.",
  who=["Students and graduates from West Delhi", "Family business owners in retail, fashion and food", "Aspiring social media managers and content creators", "Professionals planning a career switch"],
  faq=[("Can I learn Instagram marketing for my shop?", "Yes. The course covers Instagram strategy, Reels, Meta Ads, Google Business Profile and WhatsApp Business, all of which help retail stores and restaurants."),
       ("Is the course online or at a centre?", "Classes are live online with recordings, and you can also get support at our Delhi NCR centre."),
       ("Is there a weekend batch for working people?", "Yes. Weekday and weekend batches are available."),
       ("Will I get a certificate?", "Yes, the Claude Institute certificate on completion, plus preparation for Google, HubSpot and Meta certifications.")]),
 "karol-bagh": dict(city="delhi", name="Karol Bagh", region="Central Delhi",
  nearby="Rajendra Place, Patel Nagar, Old Rajinder Nagar, Paharganj and Jhandewalan",
  lead="For students, traders and professionals in Karol Bagh and Central Delhi who want job-ready digital marketing skills, including e-commerce and online selling.",
  answer="Claude Institute's three-month Digital Marketing Course with Gen AI is available to learners in Karol Bagh and Central Delhi through live online classes with recordings, plus support at our Delhi NCR centre. It covers SEO, Google and Meta Ads, social media, e-commerce and marketplace marketing, email, analytics and AI tools.",
  local_h="Digital marketing for Karol Bagh's traders and sellers",
  local="Karol Bagh is one of Delhi's largest shopping areas, with well-known markets for clothing, electronics and wholesale trade. Many traders now sell through their own websites, marketplaces and Instagram as well as their shops. That makes e-commerce marketing, Google Shopping, Meta Ads and WhatsApp catalogues valuable skills for traders, their families and the people they hire.",
  who=["Traders and wholesalers moving online", "Students and graduates from Central Delhi", "Civil services aspirants looking for a practical backup career", "Professionals who want a flexible, skill-based career"],
  faq=[("Does the course cover selling on marketplaces?", "Yes. The Google Ads and Meta Ads modules cover Google Shopping with Merchant Center and Meta catalogue ads for e-commerce and marketplace sellers."),
       ("Can I attend from Karol Bagh?", "Yes. Classes are live online, with support at our Delhi NCR centre."),
       ("Is it useful if I'm preparing for other exams?", "Many learners build digital marketing skills as a practical career option alongside other plans. Weekend batches make this easier."),
       ("Is EMI available?", "Yes. Book a free counselling call for the current fee and EMI options.")]),
 "south-delhi": dict(city="delhi", name="South Delhi", region="South Delhi",
  nearby="Saket, Nehru Place, Lajpat Nagar, Hauz Khas, Malviya Nagar, Greater Kailash and Kalkaji",
  lead="For students, working professionals and entrepreneurs in South Delhi who want to build advanced digital marketing and AI skills.",
  answer="Claude Institute's three-month Digital Marketing Course with Gen AI serves learners across South Delhi, including Saket, Nehru Place, Lajpat Nagar and Hauz Khas. Classes are live online with recordings, with support at our Delhi NCR centre, and cover SEO, AI search (GEO), Google and Meta Ads, social media, analytics and AI tools.",
  local_h="Digital marketing careers in South Delhi",
  local="South Delhi brings together busy commercial hubs such as Nehru Place, Saket and Lajpat Nagar with many startups, agencies, clinics, boutiques and cafés. These businesses hire people who can run performance campaigns, manage social media and track results in GA4, and many learners here also freelance for local brands.",
  who=["Working professionals upskilling with AI", "Entrepreneurs and startup founders", "Students from South Delhi colleges", "Freelancers serving local brands, clinics and cafés"],
  faq=[("Which South Delhi areas do you serve?", "Learners join from across South Delhi, including Saket, Nehru Place, Lajpat Nagar, Hauz Khas, Malviya Nagar, Greater Kailash and Kalkaji, through live online classes and support at our Delhi NCR centre."),
       ("Is there a course for working professionals?", "Yes. Weekend and weekday evening batches are available, and every class is recorded."),
       ("Does the course cover AI search?", "Yes. We teach generative engine optimisation (GEO) and AI tools alongside SEO and ads."),
       ("Can I freelance after the course?", "Yes. The course includes a freelancing and client work module.")]),
 "dwarka": dict(city="delhi", name="Dwarka", region="South-west Delhi",
  nearby="Dwarka sectors, Palam, Uttam Nagar, Janakpuri and Najafgarh",
  lead="For students, homemakers, professionals and business owners in Dwarka who want flexible, practical digital marketing training.",
  answer="Claude Institute's three-month Digital Marketing Course with Gen AI is available to learners in Dwarka and South-west Delhi through live online classes with recordings, plus support at our Delhi NCR centre. You learn SEO, Google and Meta Ads, social media, email, analytics and AI tools through three real projects.",
  local_h="Flexible learning for Dwarka's residents",
  local="Dwarka is one of Delhi's largest residential sub-cities, with sector markets, schools, clinics and service businesses that serve a large local population. Live online classes mean Dwarka learners can study without long commutes, and local businesses here benefit from local SEO, Google Business Profile and WhatsApp marketing.",
  who=["Homemakers and career-restarters looking for flexible work", "College students and graduates", "Working professionals near the airport and Dwarka offices", "Local business owners and service providers"],
  faq=[("Can I study from home in Dwarka?", "Yes. Classes are live online with recordings, so you can learn from home, with support at our Delhi NCR centre when you need it."),
       ("Is digital marketing good for homemakers restarting a career?", "Yes. Many roles are flexible or remote, and freelancing is common. The course starts from the basics."),
       ("Which batch timings are available?", "Weekday evening and weekend batches. Your counsellor shares exact timings."),
       ("Do you help with placements?", "Yes. We provide placement assistance through 100+ recruitment partners.")]),
 "rohini": dict(city="delhi", name="Rohini", region="North-west Delhi",
  nearby="Pitampura, Shalimar Bagh, Netaji Subhash Place, Prashant Vihar and Bawana Road",
  lead="For students and professionals in Rohini and North-west Delhi who want a career-focused digital marketing course with AI.",
  answer="Claude Institute's three-month Digital Marketing Course with Gen AI serves learners in Rohini, Pitampura and North-west Delhi through live online classes with recordings, plus support at our Delhi NCR centre. It covers SEO, AI search, Google and Meta Ads, social media, email, analytics and a capstone project.",
  local_h="Digital marketing careers for North-west Delhi",
  local="Rohini and nearby Pitampura have a large student population and busy commercial centres such as Netaji Subhash Place. Learners here often aim for roles at agencies and brands across Delhi NCR, or freelance for local schools, clinics, gyms and shops that want more customers from Google and Instagram.",
  who=["Engineering, commerce and arts students", "Fresh graduates preparing for their first job", "Professionals switching careers", "Local business owners in Rohini and Pitampura"],
  faq=[("Can students from Rohini join while in college?", "Yes. Weekday evening and weekend batches let you study alongside college."),
       ("Is the course practical?", "Yes. You complete three live projects and a capstone using real tools."),
       ("Do I get help with interviews?", "Yes. We offer CV reviews, LinkedIn support and mock interviews."),
       ("How do I join?", "Book a free counselling call, choose your batch and complete enrolment.")]),
 "noida-sector-62": dict(city="noida", name="Noida Sector 62", region="Noida",
  nearby="Sector 63, Sector 59, Indirapuram and Noida Electronic City",
  lead="For IT and corporate professionals around Noida Sector 62 who want to move into, or grow in, digital marketing and AI.",
  answer="Claude Institute's three-month Digital Marketing Course with Gen AI is available to working professionals and students around Noida Sector 62 through live online classes with recordings, plus support at our Delhi NCR centre. It covers performance marketing, SEO, AI search, analytics and AI tools, with weekend batches for working people.",
  local_h="Upskilling for Noida's IT and corporate workforce",
  local="Sector 62 is one of Noida's main IT and office hubs. Professionals here increasingly move into digital marketing, growth and marketing analytics roles, or add marketing and AI skills to technical jobs. Skills like GA4, Looker Studio, performance marketing and AI automation fit especially well with an IT background.",
  who=["IT and ITeS professionals moving into marketing", "Corporate employees upskilling with AI", "Students from nearby colleges", "Startup founders"],
  faq=[("Is there a weekend digital marketing course for working professionals in Noida?", "Yes. Weekend batches are available, every class is recorded, and you get support at our Delhi NCR centre."),
       ("Is digital marketing a good switch from IT?", "Yes, especially roles in performance marketing, analytics and marketing automation, where technical skills help."),
       ("Does the course cover analytics?", "Yes. GA4, Tag Manager and Looker Studio dashboards are covered in Month 3."),
       ("Can I keep my job while studying?", "Yes. Most working learners choose the weekend batch.")]),
 "noida-sector-18": dict(city="noida", name="Noida Sector 18", region="Noida",
  nearby="Sector 15, Sector 16, Sector 27, Sector 50 and Atta Market",
  lead="For students, retail professionals and business owners around Noida Sector 18 who want to grow brands with digital marketing.",
  answer="Claude Institute's three-month Digital Marketing Course with Gen AI serves learners around Noida Sector 18 through live online classes with recordings, plus support at our Delhi NCR centre. You learn social media, Meta Ads, Google Ads, SEO, e-commerce and analytics through real brand projects.",
  local_h="Digital marketing for Noida's retail and consumer brands",
  local="Sector 18 is Noida's main shopping and commercial district, with malls, retail stores, restaurants and the busy Atta Market. Brands and stores here compete for attention online, so skills in Instagram marketing, Reels, Meta Ads, Google Maps and promotions are in steady demand.",
  who=["Retail and brand professionals", "Students and graduates in Noida", "Store owners and franchisees", "Aspiring social media managers"],
  faq=[("Can I learn social media marketing for retail brands?", "Yes. The course covers Instagram, Reels, influencer marketing, Meta Ads and local SEO."),
       ("Is the course online?", "Classes are live online with recordings, with support at our Delhi NCR centre."),
       ("Is there a placement record?", "Our placement record is 95%, based on Claude Institute placement records."),
       ("How long is the course?", "Three months, with weekday and weekend batches.")]),
 "greater-noida": dict(city="noida", name="Greater Noida", region="Noida",
  nearby="Knowledge Park, Pari Chowk, Alpha and Beta sectors, and Greater Noida West",
  lead="For university and college students in Greater Noida who want job-ready digital marketing skills alongside their degree.",
  answer="Claude Institute's three-month Digital Marketing Course with Gen AI is open to students and graduates in Greater Noida through live online classes with recordings, plus support at our Delhi NCR centre. It adds practical SEO, ads, social media, analytics and AI skills, and a portfolio, to any degree.",
  local_h="Career skills for Greater Noida's students",
  local="Greater Noida is home to many universities and colleges, especially around Knowledge Park. Students from engineering, management, mass communication and commerce programmes add digital marketing skills to improve placements, start freelancing during college, or prepare for marketing roles across Delhi NCR.",
  who=["BBA, MBA and B.Com students", "Engineering and mass communication students", "Final-year students preparing for placements", "Recent graduates"],
  faq=[("Can I do this course while studying at university?", "Yes. Weekend and weekday evening batches fit around college, and every class is recorded."),
       ("Will this help in campus placements?", "Practical skills and a portfolio of three projects help in marketing interviews. We also provide placement assistance."),
       ("Do I need a marketing degree?", "No. Students from any stream can join."),
       ("Is EMI available for students?", "Yes. Talk to a counsellor for the current fee and EMI options.")]),
 "gurgaon-cyber-city": dict(city="gurgaon", name="Gurgaon Cyber City", region="Gurgaon",
  nearby="DLF Phase 2 and 3, Udyog Vihar, Golf Course Road, MG Road and Sikanderpur",
  lead="For corporate professionals around Gurgaon's Cyber City who want to add advanced digital marketing and AI skills.",
  answer="Claude Institute's three-month Digital Marketing Course with Gen AI suits professionals around Gurgaon's Cyber City, with live online classes and recordings, weekend batches, and support at our Delhi NCR centre. It covers performance marketing, SEO and GEO, analytics, marketing automation and AI tools.",
  local_h="Digital marketing for Gurgaon's corporate professionals",
  local="Cyber City and the surrounding business districts are home to many multinational companies, startups and agencies. Professionals here use digital marketing skills to move into growth, brand and performance roles, or to lead marketing in their own ventures, and weekend learning fits busy corporate schedules.",
  who=["Corporate professionals moving into marketing or growth", "Managers who want AI and analytics skills", "Startup founders and early employees", "Agency professionals filling skill gaps"],
  faq=[("Is there a weekend digital marketing course in Gurgaon?", "Yes. Weekend batches are available as live online classes with recordings, plus support at our Delhi NCR centre."),
       ("Does the course cover AI tools?", "Yes. AI is used in every module, with a dedicated module on AI tools and automation."),
       ("Can managers join?", "Yes. The course suits anyone who wants hands-on skills, whatever their seniority."),
       ("Do you offer placement assistance?", "Yes, through 100+ recruitment partners.")]),
}


def best_section(a):
    if not a.get("best"):
        return ""
    return f'''<section aria-label="Choosing a course"><div class="wrap prose"><h2>{e(a["best_h"])}</h2>
  <p>Look for these six things before you join any institute:</p><ul>{"".join(f"<li>{e(x)}</li>" for x in a["best"])}</ul>
  <p>Read our full guide: <a href="how-to-choose-a-digital-marketing-institute.html">how to choose a digital marketing institute</a>.</p></div></section>
'''


def area_page(key):
    a = AREAS[key]
    cname, cpath = CITY[a["city"]]
    PATH = f"digital-marketing-course-in-{key}.html"
    name = a["name"]
    title = f"Digital Marketing Course in {name} | Claude Institute"
    if len(title) > 65:
        title = f"Digital Marketing Course in {name}"
    desc = f"Digital marketing course with Gen AI for {name} learners: live classes, Delhi NCR centre support, SEO, Google and Meta Ads, AI tools and real projects."
    if len(desc) > 160:
        desc = f"Digital marketing course with AI for {name}: live classes, Delhi NCR centre support, SEO, ads, AI tools and real projects."
    CR = [("Home", "index.html"), (f"Digital Marketing Course in {cname}", cpath), (name, PATH)]
    siblings = " · ".join(f'<a href="digital-marketing-course-in-{k}.html">{v["name"]}</a>' for k, v in AREAS.items() if v["city"] == a["city"] and k != key)
    body = f'''<section class="art-hero">
  <div class="wrap">
    <span class="eyebrow">{e(a["region"])} · Live online + Delhi NCR centre</span>
    <h1>Digital Marketing Course in {e(name)}</h1>
    <p class="lead">{e(a["lead"])}</p>
    <div class="cta-row"><a class="btn" href="#enquire" data-lead="counselling">Book free counselling</a><a class="btn ghost" href="tel:{TEL}">Call {TEL_D}</a></div>
  </div>
</section>
<section aria-labelledby="ov-h"><div class="wrap">
  <h2 id="ov-h">Digital marketing course for {e(name)} learners</h2>
  <div class="answer"><p><strong>{e(a["answer"])}</strong></p></div>
  <div class="area-facts">
    <div><strong>3 months</strong><span>12 modules</span></div><div><strong>3 + 1</strong><span>Projects + capstone</span></div>
    <div><strong>95%</strong><span>Placement record*</span></div><div><strong>100+</strong><span>Recruitment partners</span></div>
  </div>
  <p class="fine-note">*Based on Claude Institute placement records.</p>
</div></section>
<section class="alt"><div class="wrap grid g2" style="gap:44px;align-items:start">
  <div class="prose"><h2>{e(a["local_h"])}</h2><p>{e(a["local"])}</p>
    <h3>Learners join from</h3><p>{e(name)} and nearby areas including {e(a["nearby"])}.</p></div>
  <div class="prose"><h2>Who this course is for</h2><ul>{"".join(f"<li>{e(w)}</li>" for w in a["who"])}</ul>
    <h3>How you attend</h3><p>Classes are live online with recordings, so you don't lose time commuting, and you can get support at our Delhi NCR centre. Call <a href="tel:{TEL}">{TEL_D}</a> for centre directions and the next batch dates.</p></div>
</div></section>
{best_section(a)}<section><div class="wrap prose">
  <h2>What you will learn</h2>
  <p>12 modules over three months, with AI in every one: AI-first marketing and prompt engineering, websites and landing pages, <a href="seo-course.html">SEO</a> and <a href="ai-search-geo-course.html">AI search (GEO)</a>, <a href="google-ads-course.html">Google Ads, Performance Max and Shopping</a>, Meta Ads with Advantage+, <a href="social-media-marketing-course.html">social media and Reels</a>, <a href="content-marketing-course.html">content and copywriting</a>, email and WhatsApp automation, <a href="ai-tools-for-marketers-course.html">AI agents and no-code automation</a>, GA4 and Looker Studio, and a capstone project. <a href="{DM}#curriculum">See the full syllabus →</a></p>
  <p>The same <a href="{DM}">Digital Marketing Course with Gen AI</a> is offered to learners across Delhi NCR by <a href="/">Claude Institute</a>, a Kingsgate Global Education company.</p>
</div></section>
''' + faq_block(a["faq"], title=f"Questions from {name} learners") + f'''<section aria-label="Nearby areas"><div class="wrap"><p class="fine-note">More in {e(cname)}: <a href="{cpath}">{e(cname)}</a>{(" · " + siblings) if siblings else ""}</p></div></section>
'''
    place = {"@type": "Place", "name": f"{name}, {cname}", "containedInPlace": {"@type": "City", "name": "Delhi" if a["city"] == "delhi" else cname}}
    schema = [{"@type": "WebPage", "url": BASE + PATH, "name": f"Digital Marketing Course in {name}", "description": desc,
               "about": {"@id": BASE + DM + "#course"}, "spatialCoverage": place, "publisher": {"@id": BASE + "#org"}},
              {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in a["faq"]]}]
    return PATH, page(PATH, title, desc, CR, schema, body)


def areas_block(city):
    items = [(k, v) for k, v in AREAS.items() if v["city"] == city]
    if not items:
        return ""
    return '<section class="alt" id="areas" aria-labelledby="areas-h"><div class="wrap"><h2 id="areas-h">Areas we serve</h2><div class="rel-grid">' + "".join(
        f'<a class="rel-card" href="digital-marketing-course-in-{k}.html"><span>{e(v["name"])}</span><span aria-hidden="true">→</span></a>' for k, v in items) + '</div></div></section>\n'


PAGES = [lambda k=k: area_page(k) for k in AREAS]
