from common import *


# ---------------- DATA ANALYTICS ----------------
def data_analytics():
    PATH = "data-analytics-course.html"
    CR = [("Home", "index.html"), ("Data Analytics Course", PATH)]
    mods = [
        ("Thinking like an analyst", "Turn a vague business question into something data can answer."),
        ("Excel and Google Sheets for analysis", "Clean data, use lookups and pivot tables, and build quick summaries."),
        ("Statistics for decisions", "Averages, spread, sampling and testing, explained with business examples."),
        ("SQL for data analysis", "Query databases, join tables and aggregate results with confidence."),
        ("Python for data analysis", "Use pandas to clean, combine and explore larger datasets."),
        ("Data visualisation principles", "Choose the right chart, and design dashboards people actually read."),
        ("Power BI dashboards", "Model data, write basic DAX measures and publish interactive reports."),
        ("Looker Studio reporting", "Connect Google data sources and build shareable live reports."),
        ("Marketing and business analytics", "Analyse campaigns, funnels, customers and sales with real case studies."),
        ("AI tools for analysts", "Use AI assistants to speed up formulas, queries and summaries, and verify the results."),
        ("Storytelling with data", "Present findings so managers understand them and act on them."),
        ("Capstone project and career preparation", "Solve an end-to-end business problem, then prepare your CV and interviews."),
    ]
    rows = "".join(f'<li><span class="mod-n">{i:02d}</span><div><h3>{e(n)}</h3><p>{e(t)}</p></div></li>' for i, (n, t) in enumerate(mods, 1))
    faq = [
        ("Do I need to know coding to join the Data Analytics course?", "No. You start with Excel and Google Sheets, then learn SQL and Python step by step, with plenty of guided practice."),
        ("Which tools are covered?", "Excel, Google Sheets, SQL, Python with pandas, Power BI, Looker Studio and AI assistants for analysis."),
        ("How long is the Data Analytics course?", "Duration and batch options depend on the upcoming intake. Ask a counsellor for the current schedule."),
        ("Is it different from the Digital Marketing course?", "Yes. The Digital Marketing course teaches you to run marketing. This course teaches you to analyse data for any team, including marketing, sales, finance and operations."),
        ("Is the course online?", "Yes, classes are live and online with recordings, and learners in Delhi NCR can also get support at our centre."),
    ]
    body = f'''<section class="hero" style="padding-top:28px">
  <div class="wrap">
    <span class="eyebrow">Live online · Project-based · Beginner-friendly</span>
    <h1>Data Analytics Course with Excel, SQL, Python and Power BI</h1>
    <p class="lead">Learn to clean data, find patterns and present clear answers that businesses act on. You'll practise on real datasets and finish with a portfolio of analysis projects.</p>
    <div class="cta-row"><a class="btn" href="thank-you.html?c=da" data-lead="brochure" data-course="da">Download brochure</a><a class="btn ghost" href="#syllabus">See the syllabus</a></div>
  </div>
</section>
<section class="alt" aria-labelledby="ov-h">
  <div class="wrap">
    <h2 id="ov-h">What is the Data Analytics course?</h2>
    <div class="answer"><p><strong>The Data Analytics course at Claude Institute is a live, project-based programme that teaches you to analyse data with Excel, SQL, Python and Power BI and to explain what it means for a business.</strong> It is designed for graduates, career switchers and working professionals who want an analytical role or want to make better decisions in their current job.</p></div>
  </div>
</section>
<section id="syllabus" aria-labelledby="syl-h">
  <div class="wrap">
    <div class="section-head"><h2 id="syl-h">Data analytics course syllabus</h2><p>{len(mods)} modules, each with a hands-on assignment.</p></div>
    <article class="phase phase-wide"><ol class="mods mods-2">{rows}</ol></article>
  </div>
</section>
<section class="alt" aria-labelledby="proj-h">
  <div class="wrap">
    <div class="section-head"><h2 id="proj-h">Portfolio projects</h2></div>
    <div class="grid g3">
      <div class="card"><h3>Sales performance dashboard</h3><p>Build an interactive Power BI report for a retail business.</p></div>
      <div class="card"><h3>Customer analysis with SQL</h3><p>Answer business questions about customers and orders from a real database.</p></div>
      <div class="card"><h3>Marketing campaign analysis</h3><p>Use Python to find which channels bring the best customers.</p></div>
    </div>
  </div>
</section>
<section aria-labelledby="roles-h">
  <div class="wrap prose">
    <h2 id="roles-h">Roles this course prepares you for</h2>
    <p>Data analyst, business analyst, MIS executive, marketing analyst and reporting analyst roles all use the skills in this course. If you already work in sales, operations, finance or marketing, the same skills help you make faster, better-supported decisions.</p>
  </div>
</section>
''' + faq_block(faq, title="Data analytics course FAQ") + cta()
    course = {"@type": "Course", "@id": BASE + PATH + "#course", "name": "Data Analytics Course",
              "description": "Live, project-based data analytics course covering Excel, statistics, SQL, Python, Power BI, Looker Studio and AI tools for analysts.",
              "url": BASE + PATH, "inLanguage": "en", "educationalLevel": "Beginner",
              "provider": {"@type": "EducationalOrganization", "@id": BASE + "#org", "name": "Claude Institute", "url": BASE},
              "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online"},
              "syllabusSections": [{"@type": "Syllabus", "name": n} for n, _ in mods]}
    return PATH, page(PATH, "Data Analytics Course: SQL, Python, Power BI | Claude Institute",
                      "Live, project-based data analytics course: Excel, statistics, SQL, Python, Power BI and Looker Studio, with real datasets and a portfolio.",
                      CR, [course], body, current=PATH)


# ---------------- FEES ----------------
def fees():
    PATH = "fees-and-admissions.html"
    CR = [("Home", "index.html"), ("Fees and admissions", PATH)]
    faq = [
        ("What is the fee for the digital marketing course?", "The fee depends on the batch and learning mode you choose. Call or email us and a counsellor will share the current fee and any offers."),
        ("Can I pay in instalments?", "Instalment options may be available for some batches. Ask your counsellor before you enrol."),
        ("Is there an entrance test?", "No. A short counselling call is enough to check that the course suits your goals."),
        ("What do I need to enrol?", "Basic personal details, a government ID and your fee payment. Your counsellor will guide you through each step."),
    ]
    body = f'''<section class="hero" style="padding-top:28px">
  <div class="wrap">
    <h1>Course Fees and Admissions</h1>
    <p class="lead">Choose a programme, talk to a counsellor and start your next batch. Fees vary by course, batch and learning mode, so we share the exact amount and any instalment options on a free call.</p>
    <div class="cta-row"><a class="btn" href="tel:{TEL}">Call {TEL_D}</a><a class="btn ghost" href="mailto:{EMAIL}?subject=Fee%20enquiry">Email for fee details</a></div>
  </div>
</section>
<section class="alt" aria-labelledby="prog-h">
  <div class="wrap">
    <h2 id="prog-h">Programme options</h2>
    <div class="table-scroll">
    <table class="modules">
      <thead><tr><th scope="col">Programme</th><th scope="col">Duration</th><th scope="col">Mode</th><th scope="col">Batches</th><th scope="col">Fee</th></tr></thead>
      <tbody>
        <tr><td><a href="digital-marketing-course.html">Digital Marketing Course with Gen AI</a></td><td>3 months</td><td>Live online, support at Delhi NCR centre</td><td>Weekday or weekend</td><td>On request</td></tr>
      </tbody>
    </table>
    </div>
  </div>
</section>
<section aria-labelledby="adm-h">
  <div class="wrap">
    <div class="section-head"><h2 id="adm-h">Admission process</h2><p>Joining takes four simple steps.</p></div>
    <ol class="steps steps-row">
      <li><h3>Free counselling</h3><p>Share your background and goals on a short call.</p></li>
      <li><h3>Get your plan</h3><p>Receive the recommended course, batch, fee and payment options.</p></li>
      <li><h3>Enrol</h3><p>Complete registration and payment to reserve your seat.</p></li>
      <li><h3>Orientation</h3><p>Meet your mentors, set up your tools and start learning.</p></li>
    </ol>
  </div>
</section>
<section class="alt" aria-labelledby="inc-h">
  <div class="wrap prose">
    <h2 id="inc-h">What your fee includes</h2>
    <ul class="ticks ticks-col">
      <li>Live classes and recordings of every session</li>
      <li>Assignments with mentor feedback</li>
      <li>Portfolio projects and a capstone</li>
      <li>Claude Institute certificate on completion</li>
      <li>Career preparation: CV, LinkedIn and mock interviews</li>
    </ul>
  </div>
</section>
''' + __import__("p_pay").fees_pay_section() + faq_block(faq, title="Fees and admissions FAQ") + cta("Get the fee details for your batch", "Call or email us and we'll share the current fee, any instalment options and upcoming batch dates.")
    return PATH, page(PATH, "Course Fees and Admission Process | Claude Institute",
                      "Fees, programme options and admission steps for Claude Institute's digital marketing courses. Talk to a counsellor for current fees.",
                      CR, [], body, current=PATH)


# ---------------- ABOUT ----------------
def about():
    PATH = "about.html"
    CR = [("Home", "index.html"), ("About us", PATH)]
    body = f'''<section class="hero" style="padding-top:28px">
  <div class="wrap">
    <h1>About Claude Institute</h1>
    <p class="lead">We help students, professionals and business owners build practical digital skills that lead to real work: in a job, as a freelancer or in their own business.</p>
  </div>
</section>
<section class="alt" aria-labelledby="who-h">
  <div class="wrap">
    <h2 id="who-h">Who we are</h2>
    <div class="answer"><p><strong>Claude Institute is a training institute for digital marketing and career upskilling, based in Delhi NCR, with live online classes and support at its Delhi NCR centre.</strong> It is part of <a href="https://kgate.co/">Kingsgate Global Education</a>, an education group that helps people with admissions guidance, academic programmes, research support and job-ready skills.</p></div>
  </div>
</section>
<section aria-labelledby="story-h">
  <div class="wrap grid g2" style="gap:44px;align-items:start">
    <div class="prose">
      <h2 id="story-h">Our story</h2>
      <p>Kingsgate Global Education began with one idea: good education should be available to everyone, wherever they come from. Claude Institute brings that idea to the skills today's employers ask for.</p>
      <p>Choosing what to learn is hard. There are endless courses and tools, and it is difficult to know which skills actually lead to work. We make that choice simpler with honest advice, support that fits each learner, and a teaching style built around doing real work rather than memorising theory.</p>
    </div>
    <div class="grid" style="gap:16px">
      <div class="card"><h3>Practical first</h3><p>Every concept is practised in real tools the same week it is taught.</p></div>
      <div class="card"><h3>Honest guidance</h3><p>We recommend the course that fits you, and tell you clearly what each one includes.</p></div>
      <div class="card"><h3>Proof of skill</h3><p>Learners finish with portfolios that show what they can do, not just a certificate.</p></div>
    </div>
  </div>
</section>
{founder_section(full=True, alt=True)}
<section aria-labelledby="kg-h">
  <div class="wrap prose">
    <h2 id="kg-h">Part of Kingsgate Global Education</h2>
    <p>Through Kingsgate Global Education, learners can also get guidance on UG and PG admissions, management and law programmes, doctoral admissions and research support. Visit <a href="https://kgate.co/">kgate.co</a> to learn more about the group.</p>
  </div>
</section>
''' + cta()
    return PATH, page(PATH, "About Us: Practical Digital Skills Training | Claude Institute",
                      "Claude Institute teaches digital marketing and career skills, live online and in Delhi NCR. Part of Kingsgate Global Education.",
                      CR, [{"@type": "AboutPage", "url": BASE + PATH, "name": "About Claude Institute", "about": ORG},
                          {"@type": "Person", "@id": BASE + "about.html#founder-person", "name": "Vedanshu Sharma", "jobTitle": "Founder & CEO", "image": BASE + "founder-portrait.webp", "worksFor": {"@type": "EducationalOrganization", "@id": BASE + "#org", "name": "Claude Institute", "url": BASE}}], body, current=PATH)


# ---------------- CONTACT ----------------
def contact():
    PATH = "contact.html"
    CR = [("Home", "index.html"), ("Contact", PATH)]
    body = f'''<section class="hero" style="padding-top:28px">
  <div class="wrap">
    <h1>Contact Claude Institute</h1>
    <p class="lead">Call, email or message us to book a free counselling call, ask about fees or plan training for your team.</p>
  </div>
</section>
<section class="alt" aria-labelledby="ways-h">
  <div class="wrap">
    <h2 id="ways-h" class="sr-only">Ways to reach us</h2>
    <div class="grid g3">
      <div class="card"><h3>Phone</h3><p>Talk to a counsellor about courses, batches and fees.</p><a class="btn" href="tel:{TEL}">{TEL_D}</a></div>
      <div class="card"><h3>Email</h3><p>Send your questions and we'll reply with details.</p><a class="btn ghost" href="mailto:{EMAIL}">{EMAIL}</a></div>
      <div class="card"><h3>Social media</h3><p>Follow us for free marketing tips and batch updates.</p><p><a href="{IG}" rel="noopener">Instagram @claude.institute</a><br><a href="{FB}" rel="noopener">Facebook @claude.institute</a></p></div>
    </div>
  </div>
</section>
<section aria-labelledby="visit-h">
  <div class="wrap prose">
    <h2 id="visit-h">Delhi NCR centre</h2>
    <p>Learners in Delhi, Noida and Gurgaon can get in-person support at our Delhi NCR centre. Call us for the address, opening hours and directions before you visit.</p>
  </div>
</section>
'''
    return PATH, page(PATH, "Contact Us: Free Course Counselling | Claude Institute",
                      f"Call {TEL_D} or email {EMAIL} to book a free counselling call about digital marketing courses at Claude Institute.",
                      CR, [{"@type": "ContactPage", "url": BASE + PATH, "name": "Contact Claude Institute", "about": ORG}], body, current=PATH)


# ---------------- CORPORATE ----------------
def corporate():
    PATH = "corporate-training.html"
    CR = [("Home", "index.html"), ("Corporate training", PATH)]
    faq = [
        ("Can the training be customised for our team?", "Yes. We plan topics, examples and exercises around your industry, your tools and your team's current level."),
        ("Do you train on-site?", "We can run sessions online for teams anywhere, or at your office in Delhi NCR."),
        ("How is pricing decided?", "Pricing depends on the number of participants, the length of the programme and the format. Contact us for a custom quote."),
    ]
    body = f'''<section class="hero" style="padding-top:28px">
  <div class="wrap">
    <h1>Corporate Training in Digital Marketing, Data and AI</h1>
    <p class="lead">Upskill your marketing, sales and operations teams with practical training built around your goals, your tools and your industry.</p>
    <div class="cta-row"><a class="btn" href="mailto:{EMAIL}?subject=Corporate%20training%20enquiry">Request a proposal</a><a class="btn ghost" href="tel:{TEL}">Call {TEL_D}</a></div>
  </div>
</section>
<section class="alt" aria-labelledby="top-h">
  <div class="wrap">
    <div class="section-head"><h2 id="top-h">Training topics</h2></div>
    <div class="grid g3">
      <div class="card"><h3>Performance marketing</h3><p>Google Ads, Meta Ads, budgets, tracking and reporting.</p></div>
      <div class="card"><h3>SEO and AI search</h3><p>Ranking in Google and being cited by AI assistants.</p></div>
      <div class="card"><h3>Social media and content</h3><p>Content planning, short video and community management.</p></div>
      <div class="card"><h3>Data and dashboards</h3><p>Excel, Power BI, Looker Studio and data-driven decisions.</p></div>
      <div class="card"><h3>AI at work</h3><p>Using AI assistants safely and productively in everyday tasks.</p></div>
      <div class="card"><h3>Custom topics</h3><p>Tell us your goals and we'll design a programme around them.</p></div>
    </div>
  </div>
</section>
<section aria-labelledby="proc-h">
  <div class="wrap">
    <div class="section-head"><h2 id="proc-h">How it works</h2></div>
    <ol class="steps steps-row">
      <li><h3>Understand your needs</h3><p>We talk to your team leads about goals, tools and skill gaps.</p></li>
      <li><h3>Design the programme</h3><p>You receive an outline with topics, format, schedule and price.</p></li>
      <li><h3>Deliver</h3><p>Live workshops online or at your Delhi NCR office, with hands-on exercises.</p></li>
      <li><h3>Follow up</h3><p>Practical assignments and a review session help the skills stick.</p></li>
    </ol>
  </div>
</section>
''' + faq_block(faq, title="Corporate training FAQ") + cta("Plan training for your team", "Tell us about your team and goals and we'll send a tailored proposal.")
    return PATH, page(PATH, "Corporate Training: Marketing, Data and AI | Claude Institute",
                      "Custom corporate training in digital marketing, SEO, ads, analytics and AI tools, delivered online or at your Delhi NCR office.",
                      CR, [{"@type": "Service", "name": "Corporate training", "serviceType": "Corporate training in digital marketing, analytics and AI", "provider": ORG, "areaServed": {"@type": "Country", "name": "India"}}], body, current=PATH)


# ---------------- HIRE ----------------
def hire():
    PATH = "hire-from-us.html"
    CR = [("Home", "index.html"), ("Hire from us", PATH)]
    body = f'''<section class="hero" style="padding-top:28px">
  <div class="wrap">
    <h1>Hire Digital Marketing and Data Talent</h1>
    <p class="lead">Looking for people who can do the work from day one? Share your openings and we'll introduce learners whose skills and portfolios match your role.</p>
    <div class="cta-row"><a class="btn" href="mailto:{EMAIL}?subject=Hiring%20enquiry">Share a job opening</a></div>
  </div>
</section>
<section class="alt" aria-labelledby="why-h">
  <div class="wrap">
    <div class="section-head"><h2 id="why-h">Why hire Claude Institute learners</h2></div>
    <div class="grid g3">
      <div class="card"><h3>Portfolio-ready</h3><p>Every learner completes real projects you can review before an interview.</p></div>
      <div class="card"><h3>Trained on real tools</h3><p>Google Ads, Meta Ads, GA4, Search Console, Power BI, SQL and more.</p></div>
      <div class="card"><h3>Matched to your role</h3><p>We only share profiles whose skills fit the job you describe.</p></div>
    </div>
  </div>
</section>
<section aria-labelledby="roles-h">
  <div class="wrap prose">
    <h2 id="roles-h">Roles we can help you fill</h2>
    <ul class="pill-list"><li>SEO executive</li><li>Performance marketing executive</li><li>Social media executive</li><li>Content marketer</li><li>Email marketing executive</li><li>Digital marketing intern</li><li>Data analyst</li><li>MIS and reporting executive</li></ul>
    <h2 style="margin-top:40px">How it works</h2>
    <p>Email us the role, location, experience level and salary range. We share profiles and portfolios of learners who fit, and you interview the people you like.</p>
  </div>
</section>
''' + cta("Have an opening?", "Email us your job description and we'll get back to you with matching learner profiles.")
    return PATH, page(PATH, "Hire Digital Marketing and Data Talent | Claude Institute",
                      "Hire trained digital marketing talent from Claude Institute. Share your openings and review learner portfolios before you interview.",
                      CR, [], body, current=PATH)


PAGES = [fees, about, contact, hire]  # data_analytics and corporate paused
