from common import *

CITIES = {
 "delhi": dict(
  name="Delhi", title="Digital Marketing Course & Institute in Delhi | Claude Institute",
  desc="Digital marketing course for Delhi learners: live classes, support at our Delhi NCR centre, 12 modules, real projects and weekday or weekend batches.",
  h1="Digital Marketing Course in Delhi",
  lead="For college students, graduates, professionals and business owners in Delhi who want practical, job-ready digital marketing skills, with live classes and support close to home.",
  answer="Claude Institute is a digital marketing institute in Delhi NCR. Its digital marketing course for Delhi learners combines live classes with support at our Delhi NCR centre. In three months you learn SEO, AI search, Google and Meta Ads, social media, email and analytics through real projects.",
  why_h="Why Delhi learners choose Claude Institute",
  why=[("For students and graduates", "Fit classes around college with weekend or weekday evening batches, and graduate with a portfolio."),
       ("For local businesses", "Learn to bring in customers through Google, Instagram and WhatsApp without depending fully on an agency."),
       ("Support nearby", "Meet mentors and get help in person at our Delhi NCR centre when you need it."),
       ("Career-ready", "Prepare for roles at Delhi's agencies, startups, D2C brands and in-house marketing teams.")],
  extra_h="Digital marketing careers in Delhi",
  extra="Delhi is home to a large number of colleges, startups, agencies, retailers and service businesses that all need people who can run search, social and performance marketing. Common entry roles include SEO executive, social media executive, performance marketing executive and content marketer, and many local businesses also hire freelancers for ads and social media.",
  faq=[("Where is the Delhi NCR centre?", "Call us on " + TEL_D + " for the centre address, timings and directions before you visit."),
       ("Are classes held in person in Delhi?", "Classes are live online so you can join from home, and Delhi learners can get in-person support at our Delhi NCR centre."),
       ("Can I join while studying in college?", "Yes. Many students choose the weekend batch so the course fits around their college timetable.")]),
 "noida": dict(
  name="Noida", title="Digital Marketing Course in Noida | Claude Institute",
  desc="Digital marketing course for Noida and Greater Noida learners: live classes, Delhi NCR centre support, Google and Meta Ads, SEO, AI and real projects.",
  h1="Digital Marketing Course in Noida",
  lead="A practical course for learners in Noida and Greater Noida who want to work in digital marketing, grow a business online or add in-demand skills to their current role.",
  answer="Claude Institute's digital marketing course for Noida learners is a three-month, live, project-based programme with support at our Delhi NCR centre. It covers SEO, AI search, Google Ads, Meta Ads, social media, email and analytics.",
  why_h="Why Noida learners choose Claude Institute",
  why=[("Made for working professionals", "Weekend and weekday evening batches let you learn without leaving your job."),
       ("Skills tech and media teams use", "Noida's IT companies, media houses and startups need people who understand data-driven marketing."),
       ("Hands-on from week one", "Practise in Google Ads, Meta Ads Manager, GA4 and Search Console, not just slides."),
       ("Delhi NCR support", "Get in-person help from mentors at our Delhi NCR centre.")],
  extra_h="Digital marketing careers in Noida",
  extra="Noida has a large concentration of IT parks, media and broadcasting companies, e-commerce and education businesses. Their marketing teams look for people who can run campaigns, read analytics and work with content and design teams. The course also prepares you for remote roles, so your options aren't limited to one area.",
  faq=[("Is the course suitable for IT professionals in Noida?", "Yes. Many IT professionals move into growth, performance marketing or analytics roles, and the course's tracking and analytics modules suit that move well."),
       ("Do I need to travel to attend classes?", "No. Classes are live online. You can visit our Delhi NCR centre for support whenever it's convenient."),
       ("Is there a weekend batch?", "Yes. Weekend batches are available. Ask a counsellor for the next start date.")]),
 "gurgaon": dict(
  name="Gurgaon", title="Digital Marketing Course in Gurgaon (Gurugram) | Claude Institute",
  desc="Digital marketing course for Gurgaon (Gurugram) professionals: weekend or weekday live batches, Delhi NCR centre support, SEO, ads, AI and real projects.",
  h1="Digital Marketing Course in Gurgaon (Gurugram)",
  lead="For professionals, graduates and founders in Gurgaon who want to plan and run digital marketing that delivers measurable results, with live classes that fit around a busy work week.",
  answer="Claude Institute's digital marketing course for Gurgaon (Gurugram) learners is a three-month, live, project-based programme with weekday or weekend batches and support at our Delhi NCR centre. You learn SEO, AI search, Google and Meta Ads, social, email and analytics.",
  why_h="Why Gurgaon learners choose Claude Institute",
  why=[("Built around a work week", "Weekend batches and recordings let you learn without missing work."),
       ("Corporate-ready skills", "Learn the performance marketing, analytics and reporting skills that corporate and startup teams expect."),
       ("Founders and marketers", "Plan campaigns for your own product or brand as your course projects."),
       ("Delhi NCR support", "Meet mentors in person at our Delhi NCR centre.")],
  extra_h="Digital marketing careers in Gurgaon",
  extra="Gurugram is one of India's biggest corporate hubs, with company headquarters, startups, agencies and consumer brands that hire for growth, brand, performance and content roles. Recruiters there often look for people who understand both the creative and the data side of marketing, which is how this course is designed.",
  faq=[("Is the course too basic for working professionals?", "No. It starts from the foundations but goes on to campaign strategy, tracking, analytics and AI, and your projects can use your own industry."),
       ("Can my company sponsor the course?", 'Yes. Ask us for an invoice for individual sponsorship.'),
       ("Are there weekend batches?", "Yes. Weekend batches are available. Ask a counsellor for upcoming dates.")]),
}


def city_page(key):
    c = CITIES[key]
    PATH = f"digital-marketing-course-in-{key}.html"
    CR = [("Home", "index.html"), ("Digital Marketing Course", "digital-marketing-course.html"), (f"In {c['name']}", PATH)]
    why = "\n".join(f'      <div class="card"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in c["why"])
    others = " · ".join(f'<a href="digital-marketing-course-in-{k}.html">{"Online, all India" if k == "india" else v["name"]}</a>' for k, v in CITIES.items() if k != key)
    body = f'''<section class="hero" style="padding-top:28px">
  <div class="wrap">
    <span class="eyebrow">3 months · Live classes · Weekday or weekend</span>
    <h1>{e(c["h1"])}</h1>
    <p class="lead">{e(c["lead"])}</p>
    <div class="cta-row"><a class="btn" href="tel:{TEL}">Call {TEL_D}</a><a class="btn ghost" href="digital-marketing-course.html#lead-hero" data-lead="brochure" data-course="dm">Download brochure</a></div>
  </div>
</section>
<section class="alt" aria-labelledby="ov-h">
  <div class="wrap">
    <h2 id="ov-h">About this course{"" if key == "india" else " in " + e(c["name"])}</h2>
    <div class="answer"><p><strong>{e(c["answer"])}</strong></p></div>
  </div>
</section>
<section aria-labelledby="why-h">
  <div class="wrap">
    <div class="section-head"><h2 id="why-h">{e(c["why_h"])}</h2></div>
    <div class="grid g4">
{why}
    </div>
  </div>
</section>
<section class="alt" aria-labelledby="learn-h">
  <div class="wrap grid g2" style="gap:44px;align-items:start">
    <div class="prose">
      <h2 id="learn-h">What you will learn</h2>
      <p>The course covers 12 modules across three months, with AI in every one: prompt engineering, websites and landing pages, SEO and AI search, Google Ads and Shopping, Meta Ads, social media and Reels, content, email and WhatsApp automation, AI agents, GA4 and Looker Studio, and a final capstone project.</p>
      <p><a href="digital-marketing-course.html#curriculum">View the month-by-month syllabus →</a></p>
      <p>Read the full details of the <a href="digital-marketing-course.html">Digital Marketing Course with Gen AI</a>, or learn more about <a href="/">Claude Institute</a>.</p>
    </div>
    <div class="prose">
      <h2>{e(c["extra_h"])}</h2>
      <p>{e(c["extra"])}</p>
    </div>
  </div>
</section>
''' + __import__('p_areas').areas_block(key) + faq_block(c["faq"], title=f"FAQ for {'online learners' if key == 'india' else c['name'] + ' learners'}") + f'''<section aria-label="Other locations"><div class="wrap"><p class="fine-note">Also see: {others}</p></div></section>
''' + cta(f"Start your digital marketing course{'' if key == 'india' else ' in ' + c['name']}", "Book a free counselling call for the syllabus walkthrough, fees and the next batch dates.")
    schema = [{"@type": "WebPage", "url": BASE + PATH, "name": c["h1"],
               "about": {"@id": BASE + "digital-marketing-course.html#course"}, "publisher": ORG}]
    return PATH, page(PATH, c["title"], c["desc"], CR, schema, body)


PAGES = [lambda k=k: city_page(k) for k in CITIES]
