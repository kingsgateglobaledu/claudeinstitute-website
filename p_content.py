from common import *
from content_data import TOPICS, CAREERS, BLOG, DM

PUBLISHED = "2026-12-09"
ALL = {p["path"]: p for p in TOPICS + CAREERS + BLOG}
LABEL = {DM: "Digital Marketing Course with Gen AI", "fees-and-admissions.html": "Fees and admissions",
         "refund-policy.html": "Refund policy",
         "digital-marketing-course-in-noida.html": "Digital marketing course in Noida", "digital-marketing-course-in-delhi.html": "Digital marketing course in Delhi"}


def label(path):
    return ALL[path]["nav"] if path in ALL else LABEL.get(path, path)


def toc(sections):
    return '<nav class="toc" aria-label="On this page"><p>On this page</p><ol>' + "".join(
        f'<li><a href="#s{i}">{e(h)}</a></li>' for i, (h, _) in enumerate(sections, 1)) + '</ol></nav>'


def related(paths):
    return '<section class="rel" aria-labelledby="rel-h"><div class="wrap"><h2 id="rel-h">Keep exploring</h2><div class="rel-grid">' + "".join(
        f'<a class="rel-card" href="{p}"><span>{e(label(p))}</span><span aria-hidden="true">→</span></a>' for p in paths) + '</div></div></section>'


def render(d, kind):
    PATH = d["path"]
    parent = {"topic": ("Digital Marketing Course", DM), "career": ("Career guides", "blog.html"), "blog": ("Blog and guides", "blog.html")}[kind]
    CR = [("Home", "index.html"), parent, (d["h1"], PATH)]
    kicker = d.get("kicker") or ("Career guide" if kind == "career" else "Guide") + " · Updated December 2026"
    secs = "\n".join(f'<h2 id="s{i}">{e(h)}</h2>\n{body}' for i, (h, body) in enumerate(d["sections"], 1))
    course_box = f'''<aside class="side-card">
      <p class="side-k">Learn this live</p>
      <p class="side-t">Digital Marketing Course with Gen AI</p>
      <ul><li>3 months · 12 modules</li><li>3 live projects</li><li>95% placement record</li><li>Online and Delhi NCR</li></ul>
      <a class="btn btn-block" href="{DM}">View the digital marketing course</a>
      <a class="btn btn-gold btn-block" href="#enquire" data-lead="counselling">Book free counselling</a>
    </aside>'''
    body = f'''<section class="art-hero">
  <div class="wrap">
    <span class="eyebrow">{e(kicker)}</span>
    <h1>{e(d["h1"])}</h1>
    <div class="answer"><p>{e(d["answer"])}</p></div>
    <div class="cta-row"><a class="btn" href="#enquire" data-lead="counselling">Book free counselling</a><a class="btn ghost" href="{DM}#lead-hero" data-lead="brochure" data-course="dm">Download brochure</a></div>
  </div>
</section>
<section class="art-body">
  <div class="wrap art-grid">
    <article class="prose">
      {toc(d["sections"])}
      {secs}
      <div class="learn-box"><p><strong>Learn this hands-on.</strong> These skills are taught live in our <a href="{DM}">Digital Marketing Course with Gen AI</a>, a three-month programme with 12 modules and three real projects. <a href="/">Claude Institute</a> trains learners in Delhi, Noida and Gurgaon through live online classes and our Delhi NCR centre.</p></div>
    </article>
    {course_box}
  </div>
</section>
''' + faq_block([(q, e(a)) for q, a in d["faq"]]) + related(d["related"])
    schema = [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]}]
    if kind == "topic":
        schema.append({"@type": "WebPage", "url": BASE + PATH, "name": d["h1"], "description": d["desc"],
                       "about": {"@id": BASE + DM + "#course"}, "publisher": {"@id": BASE + "#org"}})
    else:
        schema.append({"@type": "Article", "headline": d["h1"], "description": d["desc"], "url": BASE + PATH,
                       "datePublished": PUBLISHED, "dateModified": PUBLISHED, "inLanguage": "en-IN",
                       "author": {"@type": "Organization", "@id": BASE + "#org", "name": "Claude Institute"},
                       "publisher": {"@type": "Organization", "@id": BASE + "#org", "name": "Claude Institute", "logo": {"@type": "ImageObject", "url": BASE + "logo.png"}},
                       "image": BASE + "og-image.png", "mainEntityOfPage": BASE + PATH})
    return PATH, page(PATH, d["title"], d["desc"], CR, schema, body)


def blog_index():
    PATH = "blog.html"
    CR = [("Home", "index.html"), ("Blog and guides", PATH)]

    def cards(items, tag):
        return '<div class="bl-grid">' + "".join(
            f'<a class="bl-card" href="{d["path"]}"><span class="bl-tag">{tag}</span><strong>{e(d["h1"])}</strong><span>{e(d["desc"])}</span><span class="bl-more">Read more →</span></a>' for d in items) + '</div>'
    body = f'''<section class="art-hero">
  <div class="wrap">
    <span class="eyebrow">Free resources</span>
    <h1>Digital Marketing Blog and Career Guides</h1>
    <p class="lead">Practical guides to digital marketing skills, tools and careers in India, from the trainers at Claude Institute.</p>
  </div>
</section>
<section><div class="wrap">
  <h2>Articles</h2>{cards(BLOG[::-1], "Article")}
  <h2 style="margin-top:40px">Career guides</h2>{cards(CAREERS, "Career guide")}
  <h2 style="margin-top:40px">Skills you can learn with us</h2>{cards(TOPICS, "Skill")}
</div></section>
'''
    schema = [{"@type": "CollectionPage", "url": BASE + PATH, "name": "Digital Marketing Blog and Career Guides",
               "publisher": {"@id": BASE + "#org"}}]
    return PATH, page(PATH, "Digital Marketing Blog and Career Guides | Claude Institute",
                      "Free guides from Claude Institute on digital marketing careers, skills and tools: SEO, GEO, Google Ads, social media, analytics and AI.", CR, schema, body, current="blog.html")


PAGES = [lambda d=d: render(d, "topic") for d in TOPICS] + [lambda d=d: render(d, "career") for d in CAREERS] + \
        [lambda d=d: render(d, "blog") for d in BLOG] + [blog_index]
