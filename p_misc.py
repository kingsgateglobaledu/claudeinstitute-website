from common import *


def thank_you():
    PATH = "thank-you.html"
    body = f'''<section class="hero" style="padding:60px 0">
  <div class="wrap" style="max-width:760px">
    <span class="eyebrow">Thank you</span>
    <h1 style="margin-top:14px" id="ty-h">Your download is ready</h1>
    <p class="lead" id="ty-p">Thanks for your interest in Claude Institute. Your brochure should start downloading automatically. If it doesn't, use the button below.</p>
    <p class="cta-row"><a class="btn" id="dl-link" href="brochures/claude-institute-digital-marketing-brochure.pdf" download>Download the brochure (PDF)</a></p>
    <div class="card" style="margin-top:24px">
      <h2 style="font-size:1.3rem">What happens next?</h2>
      <p>A counsellor will call you shortly to answer your questions about the syllabus, batches and fees. Want to talk now? Call <a href="tel:{TEL}">{TEL_D}</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
    </div>
    <p style="margin-top:24px"><a href="digital-marketing-course.html">← Back to the Digital Marketing course</a></p>
  </div>
</section>
<script>window.dataLayer=window.dataLayer||[];(function(){{var q=new URLSearchParams(location.search);var L={{}};try{{L=JSON.parse(localStorage.getItem('ci_last')||'{{}}')||{{}};}}catch(e){{}}dataLayer.push({{event:'generate_lead',lead_type:q.get('k')||'brochure',course:q.get('c')||'dm',lead_source:L.utm_source||'(direct)',lead_medium:L.utm_medium||'(none)',lead_campaign:L.utm_campaign||'',lead_content:L.utm_content||'',landing_page:L.landing_page||''}});if(window.fbq)fbq('track','Lead',{{content_name:q.get('k')||'brochure'}});}})();</script>
<script>
(function(){{
  var files={{dm:'brochures/claude-institute-digital-marketing-brochure.pdf'}};
  var q=new URLSearchParams(location.search),c=q.get('c');
  var a=document.getElementById('dl-link');
  if(files[c]){{a.href=files[c];}}
  if(q.get('k')==='syllabus'){{a.textContent=a.textContent.replace('brochure','brochure and syllabus');}}
  if(q.get('k')==='counselling'){{
    document.getElementById('ty-h').textContent='Your counselling call is booked';
    document.getElementById('ty-p').textContent='Thanks for reaching out. A Claude Institute counsellor will call you shortly. Meanwhile, you can download the course brochure below.';
    document.title='Thank You: Counselling Call Booked | Claude Institute';
  }} else if(files[c]){{setTimeout(function(){{a.click();}},800);}}
}})();
</script>
'''
    html_ = page(PATH, "Thank You: Your Brochure Is Ready | Claude Institute",
                 "Thanks for downloading the Claude Institute course brochure. A counsellor will contact you shortly with batch and fee details.",
                 None, [], body)
    return PATH, html_.replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex, follow">')


def privacy():
    PATH = "privacy.html"
    CR = [("Home", "index.html"), ("Privacy notice", PATH)]
    body = f'''<section style="padding-top:28px">
  <div class="wrap prose">
    <h1>Privacy notice</h1>
    <p><em>Last updated: 9 December 2026</em></p>
    <p>This notice explains how Claude Institute, a Kingsgate Global Education company, uses the details you share on claudeinstitute.in.</p>
    <h2>What we collect</h2>
    <p>When you download a brochure or syllabus, or contact us, we collect your name, mobile number, email address, city, the course you're interested in and your preferred learning mode.</p>
    <h2>Why we use it</h2>
    <p>We use your details to send you the information you asked for, and to contact you by call, SMS, WhatsApp or email about our courses, batches and fees. We do not sell your details.</p>
    <h2>How long we keep it</h2>
    <p>We keep enquiry details for as long as needed to help with your admission questions, and then delete them.</p>
    <h2>Your choices</h2>
    <p>You can ask us to stop contacting you, or to correct or delete your details, at any time by emailing <a href="mailto:{EMAIL}">{EMAIL}</a> or calling <a href="tel:{TEL}">{TEL_D}</a>.</p>
  </div>
</section>
'''
    return PATH, page(PATH, "Privacy Notice | Claude Institute",
                      "How Claude Institute uses the details you share when you download a brochure or contact us, and how to ask us to update or delete them.",
                      CR, [], body)


def not_found():
    PATH = "404.html"
    body = """<section class="nf"><div class="wrap">
  <span class="eyebrow">Error 404</span>
  <h1>Sorry, we couldn't find that page</h1>
  <p class="lead">The page may have moved or been removed. These links will help you find what you need.</p>
  <div class="nf-links">
    <a class="btn" href="/">Go to the homepage</a>
    <a class="btn ghost" href="digital-marketing-course.html">Digital Marketing Course</a>
    <a class="btn ghost" href="blog.html">Blog and guides</a>
    <a class="btn ghost" href="contact.html">Contact us</a>
  </div>
</div></section>
"""
    html_ = page(PATH, "Page Not Found | Claude Institute", "The page you were looking for could not be found. Visit the Claude Institute homepage, course page or blog.", None, [], body)
    html_ = html_.replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex, follow">')
    html_ = html_.replace('action="brochure.php"', 'action="/brochure.php"').replace('href="css/', 'href="/css/').replace('src="js/', 'src="/js/').replace('href="favicon', 'href="/favicon').replace('href="apple-touch', 'href="/apple-touch').replace('src="payment-methods', 'src="/payment-methods')
    html_ = __import__("re").sub(r'href="(?!/|https?:|#|tel:|mailto:)([^"]+)"', r'href="/\1"', html_)
    return PATH, html_


PAGES = [thank_you, not_found]
