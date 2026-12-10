from common import *

UPDATED = "9 December 2026"
WHO = "Claude Institute, a Kingsgate Global Education company"
ADDR = "Kingsgate Global Education, C-1 803 Ivy County, Sector 75, Noida 201301, Uttar Pradesh, India"


def contact_block():
    return f'''<h2>Contact us</h2>
    <p>For any question about this policy, contact us:</p>
    <ul>
      <li>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li>Phone and WhatsApp: <a href="tel:{TEL}">{TEL_D}</a></li>
      <li>Registered office of our parent company: {ADDR}</li>
    </ul>'''


def legal_nav(current):
    items = [("privacy.html", "Privacy policy"), ("terms-and-conditions.html", "Terms and conditions"),
             ("refund-policy.html", "Refund policy"), ("disclaimer.html", "Disclaimer")]
    return '<nav class="legal-nav" aria-label="Policies">' + "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a>' for h, t in items) + '</nav>'


def wrap(path, h1, intro, inner):
    return f'''<section style="padding-top:28px">
  <div class="wrap prose legal">
    {legal_nav(path)}
    <h1>{h1}</h1>
    <p class="legal-date"><em>Last updated: {UPDATED}</em></p>
    <p>{intro}</p>
{inner}
    {contact_block()}
  </div>
</section>
'''


def privacy():
    PATH = "privacy.html"
    CR = [("Home", "index.html"), ("Privacy policy", PATH)]
    inner = f'''
    <h2>1. Information we collect</h2>
    <p><strong>Information you give us.</strong> When you download a brochure or syllabus, book a free counselling call, enrol on a course or contact us, we collect your name, mobile number, email address and city, the course you are interested in, your preferred learning mode, and any details about your education, work experience or career goals that you choose to share.</p>
    <p><strong>Information collected automatically.</strong> Like most websites, our hosting provider records non-personal technical data such as your browser type, device type, IP address and the pages you visit. This helps us keep the website secure and working properly.</p>
    <h2>2. How we use your information</h2>
    <ul>
      <li>To send you the brochure, syllabus or information you asked for.</li>
      <li>To contact you by call, SMS, WhatsApp or email about our courses, batches, fees and admissions.</li>
      <li>To process your enrolment and payments, and to deliver classes, assignments, certificates and career support.</li>
      <li>To answer your questions and provide counselling.</li>
      <li>To improve our courses, website and services.</li>
    </ul>
    <p>We do not sell or rent your personal information to anyone.</p>
    <h2>3. When we share information</h2>
    <p>We share your information only:</p>
    <ul>
      <li>with our parent company, Kingsgate Global Education, to support your learning and career journey;</li>
      <li>with trusted service providers who help us run our business, such as website hosting, email, messaging and payment gateway providers, who may use it only to provide their service to us;</li>
      <li>with recruitment partners, but only with your permission, when you take part in placement assistance;</li>
      <li>when you ask us to; or</li>
      <li>when the law requires it, or to protect the rights, property or safety of Claude Institute, our learners or others.</li>
    </ul>
    <h2>4. Success stories and testimonials</h2>
    <p>We may feature learner success stories, reviews or project work in our marketing only with the learner's permission.</p>
    <h2>5. Payments</h2>
    <p>Online payments are processed by our payment gateway partner. We do not store your full card or bank account details on our website.</p>
    <h2>6. Where your data is stored and how it is protected</h2>
    <p>Your information is stored and processed in India. We use reasonable technical and organisational measures to protect it, including a 256-bit SSL-secured website and restricted access to enquiry records. Our staff and contractors must keep learner information confidential. However, no method of sending or storing data over the internet is completely secure, so we cannot guarantee absolute security.</p>
    <h2>7. How long we keep your information</h2>
    <p>We keep enquiry details for as long as needed to help with your admission questions. We keep learner records, such as enrolment, payment and certificate details, for as long as needed to provide our services and meet legal and accounting requirements. After that, we delete or anonymise them.</p>
    <h2>8. Cookies</h2>
    <p>Our website may use cookies and similar technologies to remember your preferences and understand how visitors use the site. You can block or delete cookies in your browser settings, although some parts of the site may then not work as intended.</p>
    <h2>9. Third-party links</h2>
    <p>Our website may link to other websites, such as social media pages or tool providers. We are not responsible for their content or privacy practices, so please read their policies.</p>
    <h2>10. Your rights and choices</h2>
    <p>You can ask us at any time to:</p>
    <ul>
      <li>tell you what personal information we hold about you;</li>
      <li>correct or update your information;</li>
      <li>delete your information, unless we must keep it by law; or</li>
      <li>stop contacting you about our courses.</li>
    </ul>
    <p>To make a request, email <a href="mailto:{EMAIL}">{EMAIL}</a> or call <a href="tel:{TEL}">{TEL_D}</a>.</p>
    <h2>11. Children's privacy</h2>
    <p>Our courses are meant for adults and older students. We do not knowingly collect personal information from children under 18 without the consent of a parent or guardian. If you believe a child has shared information with us without consent, contact us and we will delete it.</p>
    <h2>12. Legal requests</h2>
    <p>We may share your information with law enforcement or government authorities when required by law or a valid legal order, or when needed to protect someone's safety.</p>
    <h2>13. Changes to this policy</h2>
    <p>We may update this policy from time to time. The latest version will always be on this page, with the date it was last updated.</p>'''
    body = wrap(PATH, "Privacy policy", f"This privacy policy explains how {WHO} (\"Claude Institute\", \"we\", \"us\"), collects, uses and protects the information you share with us through claudeinstitute.in, by phone, on WhatsApp or at our centre. By using our website or services, you agree to this policy.", inner)
    return PATH, page(PATH, "Privacy Policy | Claude Institute",
                      "How Claude Institute collects, uses and protects your personal information, and how to access, correct or delete it.",
                      CR, [], body)


def terms():
    PATH = "terms-and-conditions.html"
    CR = [("Home", "index.html"), ("Terms and conditions", PATH)]
    inner = f'''
    <h2>1. Acceptance of these terms</h2>
    <p>By using claudeinstitute.in or enrolling on any Claude Institute course, you confirm that you have read and agree to these terms, our <a href="privacy.html">privacy policy</a> and our <a href="refund-policy.html">refund policy</a>. If you do not agree with any part of them, please do not use our website or services.</p>
    <h2>2. Our services</h2>
    <p>Claude Institute provides training in digital marketing and career upskilling, delivered as live online classes with recordings and with support at our Delhi NCR centre. Our services include classes, assignments, projects, mentor feedback, certification preparation, counselling and placement assistance, as described on our website and in our brochures.</p>
    <h2>3. Enrolment and your responsibilities</h2>
    <ul>
      <li>Give complete and accurate information when you enquire or enrol.</li>
      <li>Keep your login details for any learning platform or class link private. Your access is for you alone: sharing it, or recording and distributing classes, can lead to your access being removed without a refund.</li>
      <li>Attend classes, complete assignments and follow the instructions of your trainers and mentors.</li>
      <li>Behave respectfully towards trainers, staff and other learners, online and at our centre.</li>
      <li>Follow the law, and do not use our website or services for any unlawful purpose.</li>
    </ul>
    <p>We may suspend or cancel the enrolment of a learner who breaks these terms, without a refund.</p>
    <h2>4. Batches, schedules and course changes</h2>
    <p>We may change batch timings, trainers, tools covered or the order of modules to keep the course up to date or for operational reasons. If we cancel a batch before it starts, we will offer you a place in another batch or a refund under our <a href="refund-policy.html">refund policy</a>.</p>
    <h2>5. Fees and payments</h2>
    <p>You must pay the agreed course fee, or each instalment, on time to continue your course. Fees and services may change without notice, but any change will not affect fees you have already paid. Payments can be made through our secure payment gateway by UPI, debit or credit card, net banking, wallets or EMI. Refunds are covered by our <a href="refund-policy.html">refund policy</a>.</p>
    <h2>6. Certificates and third-party certifications</h2>
    <p>The Claude Institute certificate is issued on successful completion of the course requirements, including assessments and projects. Certifications from Google, HubSpot, Meta or other companies are issued by those companies under their own rules; we help you prepare for them but do not issue them.</p>
    <h2>7. Placement assistance</h2>
    <p>We provide placement assistance, including portfolio reviews, CV and LinkedIn support, mock interviews and introductions through our recruitment partners. Hiring decisions are made by employers, so we do not guarantee a job, a specific role or a specific salary. Placement figures shown on our website are based on Claude Institute's placement records and are not a promise of future results.</p>
    <h2>8. Intellectual property</h2>
    <p>All course materials, recordings, brochures, website content, logos and designs belong to Claude Institute or its licensors unless stated otherwise. They are for your personal learning only. You may not copy, record, share, sell or publish them without our written permission. Projects you create during the course belong to you, and you may use them in your portfolio.</p>
    <h2>9. Third-party tools and links</h2>
    <p>Our courses teach tools made by other companies, and our website may link to other websites. We are not responsible for third-party tools, websites, their availability or their terms. Product names are trademarks of their owners, and Claude Institute is not affiliated with or endorsed by them.</p>
    <h2>10. Limitation of liability</h2>
    <p>You use our website and services at your own risk. To the extent allowed by law, Claude Institute is not liable for any indirect or consequential loss arising from your use of our services, from decisions made by employers or certification bodies, or from website or class interruptions beyond our reasonable control. Our total liability for any claim will not exceed the fees you paid for the course concerned.</p>
    <h2>11. Changes to these terms</h2>
    <p>We may update these terms at any time. The latest version will always be on this page. If you keep using our website or services after a change, you accept the updated terms.</p>
    <h2>12. Governing law and jurisdiction</h2>
    <p>These terms are governed by the laws of India. The courts in New Delhi, India have exclusive jurisdiction over any dispute arising from them.</p>'''
    body = wrap(PATH, "Terms and conditions", f"These terms and conditions apply to your use of claudeinstitute.in and to all courses and services provided by {WHO} (\"Claude Institute\", \"we\", \"us\").", inner)
    return PATH, page(PATH, "Terms and Conditions | Claude Institute",
                      "The terms that apply when you use the Claude Institute website or enrol on a course: enrolment, fees, certificates, placement assistance and more.",
                      CR, [], body)


def refund():
    PATH = "refund-policy.html"
    CR = [("Home", "index.html"), ("Refund policy", PATH)]
    inner = f'''
    <h2>1. Scope</h2>
    <p>This policy applies to Claude Institute's live, instructor-led courses, including the Advanced Digital Marketing Course. Workshops, seminars and any recorded or self-paced programmes are not eligible for refunds.</p>
    <h2>2. Refund window: 24 hours after your first class</h2>
    <p>You can ask for a refund only within <strong>24 hours of the end of your first live class</strong>. Requests made after this window cannot be accepted.</p>
    <h2>3. Conditions you must meet</h2>
    <p>All of the following are required:</p>
    <ul>
      <li>You attended the first class (Session 1) live.</li>
      <li>You shared your feedback on the first class with us straight after it.</li>
      <li>You emailed your refund request to <a href="mailto:{EMAIL}">{EMAIL}</a> within the 24-hour window.</li>
    </ul>
    <h2>4. When your right to a refund ends</h2>
    <ul>
      <li>If you access, view or download class recordings, study materials or other course content.</li>
      <li>If you miss the first class. Attending a later class without attending Session 1 also ends your eligibility.</li>
    </ul>
    <h2>5. Cases that are not refunded</h2>
    <ul>
      <li>Withdrawal for personal reasons, a change of career plans or lack of time.</li>
      <li>Not taking an external certification exam you registered for. Fees paid to other companies for their exams or certifications are not refundable by us.</li>
      <li>Health, family or work reasons that arise after the 24-hour window.</li>
      <li>Cancellation of your enrolment because you broke our <a href="terms-and-conditions.html">terms and conditions</a>.</li>
      <li>Not getting a particular job, salary or result. We provide placement assistance but do not guarantee placement.</li>
      <li>Any situation not described in this policy.</li>
    </ul>
    <h2>6. When we refund in full</h2>
    <ul>
      <li><strong>Duplicate payment:</strong> if you were charged twice for the same fee, the extra payment is refunded in full.</li>
      <li><strong>Batch cancelled by us:</strong> if we cancel your batch before it starts and you do not want a place in another batch, we refund the fees you paid.</li>
    </ul>
    <h2>7. EMI, loans and other financing</h2>
    <p>If you paid through a loan, no-cost EMI or other financing partner, a deduction of up to 15% may apply to an approved refund, depending on the loan tenure and the partner's terms. The remaining amount is paid as a full and final settlement.</p>
    <h2>8. Seat transfer and batch change</h2>
    <ul>
      <li>Before your course starts, you can transfer your seat to a friend or family member at no extra cost.</li>
      <li>If you cannot continue with your batch, you can ask to move to a later batch instead. Batch changes depend on seat availability.</li>
    </ul>
    <h2>9. How to request a refund</h2>
    <p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> within the refund window with your full name, registered mobile number, course and batch, payment date and payment reference, and the reason for your request. You can also call <a href="tel:{TEL}">{TEL_D}</a> for help.</p>
    <h2>10. How refunds are paid</h2>
    <p>Approved refunds are paid back to the original payment method. Banks usually take about 10 working days to show the refund in your account.</p>
    <h2>11. Disputes</h2>
    <p>Any dispute about this policy is subject to the exclusive jurisdiction of the courts in New Delhi, India.</p>'''
    body = wrap(PATH, "Refund policy", f"This refund policy explains when and how {WHO} (\"Claude Institute\", \"we\", \"us\"), refunds course fees. Please read it carefully before you pay. By enrolling, you agree to this policy.", inner)
    return PATH, page(PATH, "Refund Policy | Claude Institute",
                      "When Claude Institute refunds course fees, when refunds are not given, how to request a refund and how long it takes.",
                      CR, [], body)


def disclaimer():
    PATH = "disclaimer.html"
    CR = [("Home", "index.html"), ("Disclaimer", PATH)]
    inner = f'''
    <h2>1. Information for educational purposes</h2>
    <p>The information on this website is for general educational and information purposes only. We try to keep it accurate and up to date, but we do not guarantee that it is complete, accurate or current at all times.</p>
    <h2>2. Results and placements</h2>
    <p>Placement figures, salaries and learner outcomes shown on this website are based on Claude Institute's placement records. They are not a promise or guarantee of any job, salary or result for any individual. Your results depend on your attendance, effort, skills, background and the job market.</p>
    <h2>3. Third-party companies, tools and certifications</h2>
    <p>Our courses teach tools and platforms made by other companies, such as Google, Meta, HubSpot and AI tool providers. Their names and trademarks belong to them. Claude Institute is not affiliated with, endorsed by or sponsored by Anthropic or any company whose tools are taught in our courses. Third-party certifications are issued by those companies under their own rules, and their requirements, fees and policies should be checked directly with them.</p>
    <h2>4. Your responsibility</h2>
    <p>You are responsible for how you use the knowledge, tools and techniques taught in our courses, including in your own work, clients' campaigns and advertising accounts, and for following the policies of each platform you use.</p>
    <h2>5. Limitation of liability</h2>
    <p>You use the information on this website at your own risk. Claude Institute is not responsible for any loss or damage arising from your use of, or reliance on, this website or its content.</p>
    <h2>6. Not professional advice</h2>
    <p>Nothing on this website is legal, financial or other professional advice. For such matters, please consult a qualified professional.</p>
    <h2>7. Reviews and testimonials</h2>
    <p>Reviews and ratings shown on this website for Kingsgate Global Education are as published on kgate.co and describe learners' own experiences with Kingsgate Global Education.</p>
    <h2>8. External links</h2>
    <p>Links to other websites are provided for convenience. We do not control and are not responsible for their content.</p>
    <h2>9. Changes</h2>
    <p>We may change or remove any content, course, service or policy on this website at any time without notice.</p>'''
    body = wrap(PATH, "Disclaimer", f"Please read this disclaimer carefully before using claudeinstitute.in, the website of {WHO}.", inner)
    return PATH, page(PATH, "Disclaimer | Claude Institute Delhi NCR",
                      "Important information about the content on the Claude Institute website, placement figures, third-party tools and certifications.",
                      CR, [], body)


def sitemap_page():
    PATH = "sitemap.html"
    CR = [("Home", "index.html"), ("Sitemap", PATH)]
    groups = [
        ("Main pages", [("/", "Home"), ("about.html", "About Claude Institute"), ("contact.html", "Contact us"), ("hire-from-us.html", "Hire from us")]),
        ("Course", [("digital-marketing-course.html", "Digital Marketing Course with Gen AI"), ("fees-and-admissions.html", "Fees and admissions")]),
        ("Locations", [("digital-marketing-course-in-delhi.html", "Digital marketing course in Delhi"),
                       ("digital-marketing-course-in-noida.html", "Digital marketing course in Noida"), ("digital-marketing-course-in-gurgaon.html", "Digital marketing course in Gurgaon")]),
        ("Areas we serve", [(f"digital-marketing-course-in-{k}.html", f"Digital marketing course in {v['name']}") for k, v in __import__("p_areas").AREAS.items()]),
        ("Skills", [(d["path"], d["h1"]) for d in __import__("content_data").TOPICS]),
        ("Blog and career guides", [("blog.html", "All articles and guides")] + [(d["path"], d["h1"]) for d in __import__("content_data").CAREERS + __import__("content_data").BLOG]),
        ("Policies", [("privacy.html", "Privacy policy"), ("terms-and-conditions.html", "Terms and conditions"), ("refund-policy.html", "Refund policy"), ("disclaimer.html", "Disclaimer")]),
    ]
    cols = "".join(f'<div class="card"><h2>{e(g)}</h2><ul>' + "".join(f'<li><a href="{h}">{e(t)}</a></li>' for h, t in items) + '</ul></div>' for g, items in groups)
    body = f'''<section style="padding-top:28px">
  <div class="wrap">
    <h1>Sitemap</h1>
    <p class="lead">Every page on the Claude Institute website in one place. Search engines can use our <a href="sitemap.xml">XML sitemap</a>.</p>
    <div class="grid g2 sitemap-grid">{cols}</div>
  </div>
</section>
'''
    return PATH, page(PATH, "Sitemap: All Pages | Claude Institute", "A list of every page on the Claude Institute website: the digital marketing course, skills, guides, fees, Delhi NCR locations, contact and policies.", CR, [], body)


PAGES = [privacy, terms, refund, disclaimer, sitemap_page]
