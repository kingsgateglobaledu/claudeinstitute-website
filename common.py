import json, html

BASE = "https://www.claudeinstitute.in/"
TEL = "+917867848484"
TEL_D = "+91 78678 48484"
EMAIL = "info@claudeinstitute.in"
IG = "https://www.instagram.com/claude.institute/"
FB = "https://www.facebook.com/claude.institute"
ORG = {"@id": BASE + "#org"}

MARK = ('<svg viewBox="0 0 40 40" width="40" height="40" aria-hidden="true"><circle cx="20" cy="20" r="20" fill="#1f7a5b"/>'
        '<path d="M27.42 13.77A9.69 9.69 0 1 0 27.42 26.23" fill="none" stroke="#faf3e9" stroke-width="4.7" stroke-linecap="round"/>'
        '<path d="M17.04 22.96L19.79 20.21 22.27 22.41 26.9 16.7" fill="none" stroke="#f4b943" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
        '<path d="M28.9 13.9L24.3 16 28.4 19.1z" fill="#f4b943"/></svg>')
WORD = '<span class="wm"><span class="wm-1">Claude</span><span class="wm-2">Institute</span></span>'

NAV = [
    ("digital-marketing-course.html", "Digital Marketing"),
    ("fees-and-admissions.html", "Fees"),
    ("blog.html", "Blog"),
    ("about.html", "About"),
    ("contact.html", "Contact"),
    ("pay.html", "Pay Now"),
]


def e(s):
    return html.escape(s, quote=True)


def head(title, desc, path, schema_graph):
    url = BASE + path
    graph = {"@context": "https://schema.org", "@graph": schema_graph}
    return f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':
new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
}})(window,document,'script','dataLayer','GTM-NJ5LHKSQ');</script>
<!-- End Google Tag Manager -->
<!-- Meta Pixel Code -->
<script>
!function(f,b,e,v,n,t,s)
{{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?
n.callMethod.apply(n,arguments):n.queue.push(arguments)}};
if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';
n.queue=[];t=b.createElement(e);t.async=!0;
t.src=v;s=b.getElementsByTagName(e)[0];
s.parentNode.insertBefore(t,s)}}(window, document,'script',
'https://connect.facebook.net/en_US/fbevents.js');
fbq('init', '1714905080296109');
fbq('track', 'PageView');
</script>
<!-- End Meta Pixel Code -->
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#1f7a5b">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="stylesheet" href="css/site.css">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Claude Institute">
<meta property="og:locale" content="en_IN">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Claude Institute: digital marketing and upskilling courses">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{BASE}og-image.png">
<script type="application/ld+json">
{json.dumps(graph, indent=2, ensure_ascii=False)}
</script>
</head>
'''


def header(current=""):
    items = "\n".join(
        f'      <li><a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a></li>' for h, t in NAV)
    mitems = "\n".join(f'        <li><a href="{h}">{t}</a></li>' for h, t in NAV)
    return f'''<body>
<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-NJ5LHKSQ"
height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->
<noscript><img height="1" width="1" style="display:none" alt=""
src="https://www.facebook.com/tr?id=1714905080296109&amp;ev=PageView&amp;noscript=1"
/></noscript>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <nav class="wrap nav" aria-label="Main">
    <a class="brand" href="/" aria-label="Claude Institute home">{MARK}{WORD}</a>
    <ul>
{items}
    </ul>
    <div class="nav-right">
      <details class="allc">
        <summary>All Courses</summary>
        <div class="allc-menu">
          <a href="digital-marketing-course.html"><strong>Digital Marketing Course</strong><span>3 months · Gen AI · Live projects</span></a>
          <a href="seo-course.html"><strong>SEO and AI Search</strong><span>SEO, GEO and AEO</span></a>
          <a href="google-ads-course.html"><strong>Google Ads and Performance</strong><span>Google, YouTube and Meta Ads</span></a>
          <a href="social-media-marketing-course.html"><strong>Social Media Marketing</strong><span>Instagram, Reels and Meta Ads</span></a>
          <a href="fees-and-admissions.html"><strong>Fees and Admissions</strong><span>Fees, EMI and how to join</span></a>
        </div>
      </details>
      <a class="btn small" href="contact.html#enquire" data-lead="counselling">Free counselling</a>
      <details class="mnav">
        <summary aria-label="Menu">Menu</summary>
        <ul>
{mitems}
        </ul>
      </details>
    </div>
  </nav>
</header>
'''


def crumbs(items):
    lis = []
    for i, (name, href) in enumerate(items):
        if i == len(items) - 1:
            lis.append(f'<li aria-current="page">{e(name)}</li>')
        else:
            lis.append(f'<li><a href="{"/" if href == "index.html" else href}">{e(name)}</a></li>')
    return f'<nav class="wrap crumbs" aria-label="Breadcrumb"><ol>{"".join(lis)}</ol></nav>'


def breadcrumb_schema(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + (h if h != "index.html" else "")}
        for i, (n, h) in enumerate(items)]}


def cta(title="Not sure which course is right for you?",
        text="Talk to a counsellor for free. We'll look at your background and goals and suggest the right course, batch and fee plan."):
    return f'''<section id="contact-cta" aria-labelledby="cta-h">
  <div class="wrap">
    <div class="contact-box">
      <div>
        <h2 id="cta-h">{e(title)}</h2>
        <p>{e(text)}</p>
      </div>
      <div class="cta-stack">
        <a class="btn btn-gold" href="#enquire" data-lead="counselling">Book free counselling</a>
        <a class="btn" href="tel:{TEL}">Call {TEL_D}</a>
        <a class="btn ghost-light" href="mailto:{EMAIL}?subject=Course%20enquiry">Email us</a>
        <p style="margin:4px 0 0">Email <a href="mailto:{EMAIL}">{EMAIL}</a></p>
      </div>
    </div>
  </div>
</section>
'''


def footer():
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid foot-4">
      <div>
        <a class="brand" href="/" aria-label="Claude Institute home">{MARK}{WORD}</a>
        <p>Live, project-based courses in digital marketing and career upskilling, online and at our Delhi NCR centre.</p>
        <p>A <a href="https://kgate.co/">Kingsgate Global Education</a> company.</p>
      </div>
      <div>
        <h3>Courses</h3>
        <ul>
          <li><a href="digital-marketing-course.html">Digital Marketing Course in Delhi NCR</a></li>
          <li><a href="fees-and-admissions.html">Fees and admissions</a></li>
          <li><a href="pay.html">Pay fees online</a></li>
          <li><a href="seo-course.html">SEO course</a></li>
          <li><a href="ai-search-geo-course.html">AI search (GEO)</a></li>
          <li><a href="google-ads-course.html">Google Ads course</a></li>
          <li><a href="social-media-marketing-course.html">Social media marketing</a></li>
          <li><a href="content-marketing-course.html">Content marketing</a></li>
          <li><a href="ai-tools-for-marketers-course.html">AI tools for marketers</a></li>
        </ul>
      </div>
      <div>
        <h3>Locations</h3>
        <ul>
          <li><a href="digital-marketing-course-in-delhi.html">Delhi</a></li>
          <li><a href="digital-marketing-course-in-noida.html">Noida</a></li>
          <li><a href="digital-marketing-course-in-gurgaon.html">Gurgaon</a></li>
          <li><a href="digital-marketing-course-in-delhi.html#areas">All areas we serve</a></li>
        </ul>
      </div>
      <div>
        <h3>Institute</h3>
        <ul>
          <li><a href="about.html">About us</a></li>
          <li><a href="blog.html">Blog and career guides</a></li>
          <li><a href="hire-from-us.html">Hire from us</a></li>
          <li><a href="contact.html">Contact</a></li>
          <li><a href="tel:{TEL}">{TEL_D}</a></li>
          <li><a href="{IG}" rel="noopener">Instagram</a> · <a href="{FB}" rel="noopener">Facebook</a></li>
        </ul>
      </div>
    </div>
    <div class="pay-strip">
      <img src="payment-methods.webp" width="1071" height="522" loading="lazy" decoding="async" alt="100% secure payment: Mastercard, Google Pay, bank transfer, Visa, Razorpay, Paytm, PayPal and Bajaj Finserv. Secure system: 256-bit SSL encryption.">
    </div>
    <nav class="legal-links" aria-label="Legal"><a href="privacy.html">Privacy policy</a><a href="terms-and-conditions.html">Terms and conditions</a><a href="refund-policy.html">Refund policy</a><a href="disclaimer.html">Disclaimer</a><a href="sitemap.html">Sitemap</a></nav>
    <p class="fine">© 2026 Claude Institute, a Kingsgate Global Education company. Claude Institute is not affiliated with, or endorsed by, Anthropic or any other company whose tools are taught in our courses. Product names are trademarks of their respective owners.</p>
  </div>
</footer>
</body>
</html>
'''


def faq_block(qas, hid="faq-h", title="Frequently asked questions"):
    items = "\n".join(f'    <details><summary>{e(q)}</summary><p>{a}</p></details>' for q, a in qas)
    return f'''<section id="faq" class="faq" aria-labelledby="{hid}">
  <div class="wrap prose">
    <h2 id="{hid}">{e(title)}</h2>
{items}
  </div>
</section>
'''


def page(path, title, desc, crumb_items, schema_extra, body, current=""):
    graph = [breadcrumb_schema(crumb_items)] + schema_extra if crumb_items else schema_extra
    enq = "" if path in ("thank-you.html",) else lead_section("dm")
    return (head(title, desc, path, graph) + header(current) + '<main id="main">\n'
            + (crumbs(crumb_items) + "\n" if crumb_items else "") + body + enq + "</main>\n" + lead_modal() + footer())


LF_TEXT = {
    "brochure": ("Download the course brochure", "Fill in your details to get the brochure with the full syllabus. A counsellor may call you to help with your questions.", "Download now"),
    "syllabus": ("Download the detailed syllabus", "Fill in your details to get the brochure with the full syllabus. A counsellor may call you to help with your questions.", "Download now"),
    "counselling": ("Book a free counselling call", "Share your details and a counsellor will call you to discuss the right course, batch timings and fees. It's free, with no obligation.", "Book free counselling"),
}


def lead_form(course="dm", kind="brochure", fid="lf", title=None, inline=False):
    t_def, sub, btn = LF_TEXT.get(kind, LF_TEXT["brochure"])
    title = title or t_def
    sel_dm = " selected" if course == "dm" else ""
    sel_da = " selected" if course == "da" else ""
    return f'''<form class="lead-form{' lead-inline' if inline else ''}" action="brochure.php" method="post" id="{fid}" novalidate>
  <p class="lf-title">{e(title)}</p>
  <p class="lf-sub">{e(sub)}</p>
  <input type="hidden" name="kind" value="{kind}">
  <input type="hidden" name="ts" value="">
  <input type="hidden" name="utm_source" value=""><input type="hidden" name="utm_medium" value=""><input type="hidden" name="utm_campaign" value=""><input type="hidden" name="utm_content" value=""><input type="hidden" name="utm_term" value=""><input type="hidden" name="gclid" value=""><input type="hidden" name="fbclid" value=""><input type="hidden" name="landing_page" value=""><input type="hidden" name="first_touch" value="">
  <div class="hp" aria-hidden="true"><label>Leave this empty<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
  <label>Full name<input type="text" name="name" required maxlength="80" autocomplete="name"></label>
  <label>Mobile number<input type="tel" name="phone" required inputmode="tel" maxlength="16" placeholder="10-digit mobile" autocomplete="tel"></label>
  <label>Email<input type="email" name="email" required maxlength="120" autocomplete="email"></label>
  <label>City<input type="text" name="city" required maxlength="60" autocomplete="address-level2"></label>
  <input type="hidden" name="course" value="{course}">
  <label class="lf-consent"><input type="checkbox" name="consent" value="yes" required><span>I agree that Claude Institute may contact me about courses by call, SMS, WhatsApp or email, as described in the <a href="privacy.html">privacy policy</a>.</span></label>
  <p class="lf-err" role="alert" hidden></p>
  <button class="btn" type="submit">{e(btn)}</button>
</form>
'''


def lead_section(course="dm"):
    return f'''<section class="enq" id="enquire" aria-labelledby="enq-h">
  <div class="wrap enq-grid">
    <div class="enq-copy">
      <span class="eyebrow">Free counselling</span>
      <h2 id="enq-h">Talk to a counsellor before you choose</h2>
      <p>Tell us about your background and goals. A counsellor will call you to recommend the right course, batch and fee plan.</p>
      <ul class="enq-list">
        <li>Personalised course recommendation</li>
        <li>Syllabus walkthrough and next batch dates</li>
        <li>Fee details and payment options, including EMI</li>
        <li>Placement support explained</li>
      </ul>
      <p class="enq-call">Prefer to call? <a href="tel:{TEL}">{TEL_D}</a></p>
    </div>
    <div class="enq-card">
{lead_form(course=course, kind="counselling", fid="lf-enq")}
    </div>
  </div>
</section>
'''


def lead_modal():
    return f'''<dialog class="lead-dlg" id="lead-dlg" aria-label="Download brochure">
  <button type="button" class="dlg-close" aria-label="Close">×</button>
  {lead_form(fid="lf-modal")}
</dialog>
<script src="js/site.js" defer></script>
'''


# ---------------------------------------------------------------- founder
FOUNDER_QUOTE = ("I led US businesses that lived on leads, campaigns and results. "
                 "Claude Institute teaches exactly those skills, so our learners can do the work from day one.")

def founder_section(full=False, alt=False):
    """Founder story block. full=True is the longer About-page version."""
    paras_short = [
        "Vedanshu Sharma built his career in IT support, BPO operations and business leadership, managing US-based ventures in mortgage, "
        "solar, lead generation and travel. He saw first-hand that lead generation, paid ads and data decide which businesses grow.",
        "As Founder of Kingsgate Global Education, he works to make education accessible, flexible and professionally rewarding. "
        "Claude Institute brings that mission to digital marketing: a 3-month course with 24 practical modules, six portfolio projects "
        "and AI built into the syllabus, taught live by practising marketers.",
    ]
    paras_full = [
        "Vedanshu Sharma is passionate about making education more accessible, flexible and professionally rewarding. As Founder of "
        "Kingsgate Global Education, he leads initiatives that deliver internationally recognised academic programmes with accredited "
        "universities and institutions worldwide, helping professionals, business leaders, educators and researchers advance their careers.",
        "Before entering EdTech, he built his career in IT support, BPO operations and business leadership. He held leadership roles managing "
        "US-based ventures across mortgage, solar, lead generation and travel, with hands-on experience in operations, client relations, "
        "business development and team management.",
        "Those years showed him how much modern business depends on digital marketing. Lead generation, paid ads, websites and data decided "
        "which ventures grew. They also showed him a gap: companies struggled to find people who could plan, run and measure campaigns from "
        "day one, while many talented young people never got the practical training to do it.",
        "Claude Institute is his answer to that gap. Built on Kingsgate's learner-first approach, it offers a 3-month Digital Marketing Course "
        "with Gen AI: 24 practical modules, six portfolio projects and a capstone, live classes with practising marketers, and AI built into "
        "the syllabus. No institute can hand anyone a job, but every learner gets the skills, the portfolio and the placement support to earn one.",
    ]
    paras = paras_full if full else paras_short
    sid = ' id="founder"' if full else ''
    more = '' if full else '<a class="fd-more" href="about.html#founder">Read the founder\'s story →</a>'
    return f'''<section class="founder-sec{' alt' if alt else ''}"{sid} aria-labelledby="fd-h{'-f' if full else ''}">
  <div class="wrap founder">
    <figure class="fd-photo">
      <span class="fd-ring" aria-hidden="true"></span>
      <img src="founder-portrait.webp" width="540" height="801" loading="lazy" decoding="async" alt="Vedanshu Sharma, Founder and CEO of Claude Institute">
      <figcaption><strong>Vedanshu Sharma</strong><span>Founder &amp; CEO, Claude Institute</span></figcaption>
    </figure>
    <div class="fd-text">
      <p class="fd-eyebrow">{'Founder\'s story' if full else 'Meet our founder, Vedanshu Sharma'}</p>
      <h2 id="fd-h{'-f' if full else ''}">{'From leading US businesses to building job-ready marketers' if full else 'Built by a business leader, for future marketers'}</h2>
      {''.join(f'<p>{e(p)}</p>' for p in paras)}
      <blockquote class="fd-quote"><p>“{e(FOUNDER_QUOTE)}”</p><cite>Vedanshu Sharma, Founder &amp; CEO</cite></blockquote>
      <div class="fd-cta"><a class="btn" href="#enquire" data-lead="counselling">Talk to our team</a>{more}</div>
    </div>
  </div>
</section>
'''
