from common import *

LOCK = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>'


def pay_box(fid="pay-form", compact=False):
    return f'''<div class="pay-box{' compact' if compact else ''}" id="pay-now">
  <div class="pay-head"><p class="pay-t">Pay now</p><p class="pay-s">{LOCK} Secure payment by Razorpay</p></div>
  <form class="pay-form" id="{fid}" action="pay-order.php" method="post" novalidate>
    <input type="text" name="website" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">
    <label>Full name<input name="name" autocomplete="name" required maxlength="80"></label>
    <div class="lf-row"><label>Mobile number<input name="phone" type="tel" inputmode="numeric" autocomplete="tel" placeholder="10-digit mobile" required></label>
    <label>Email<input name="email" type="email" autocomplete="email" required></label></div>
    <div class="lf-row"><label>Payment for<select name="purpose" required><option value="">Choose…</option><option>Registration fee</option><option>Course fee</option><option>EMI / instalment</option><option>Other</option></select></label>
    <label>Amount (₹)<input name="amount" type="number" inputmode="numeric" min="1" max="500000" step="1" placeholder="e.g. 5000" required></label></div>
    <label class="lf-consent"><input type="checkbox" name="consent" value="yes" required><span>I agree to the <a href="terms-and-conditions.html">terms and conditions</a> and <a href="refund-policy.html">refund policy</a>.</span></label>
    <p class="pay-err" role="alert" hidden></p>
    <button class="btn btn-block pay-btn" type="submit">{LOCK} Pay now</button>
    <p class="pay-note">UPI, cards, net banking, wallets and EMI. Not sure of the amount? Call <a href="tel:{TEL}">{TEL_D}</a>.</p>
  </form>
</div>'''


def fees_pay_section():
    return f'''<section class="alt" id="pay" aria-labelledby="payh"><div class="wrap pay-grid">
  <div><span class="eyebrow">Already enrolled or ready to join?</span><h2 id="payh">Pay your fees online</h2>
  <p>Pay your registration fee, course fee or EMI instalment securely with UPI, cards, net banking or wallets. You'll get an email receipt straight away.</p>
  <p class="fine-note">Your counsellor will confirm the amount for your batch. Payments are covered by our <a href="refund-policy.html">refund policy</a>.</p></div>
  {pay_box("pay-form-fees")}
</div></section>
<script src="https://checkout.razorpay.com/v1/checkout.js" defer></script>
<script src="js/pay.js" defer></script>
'''


def pay_page():
    PATH = "pay.html"
    CR = [("Home", "index.html"), ("Pay fees online", PATH)]
    body = f'''<section class="art-hero"><div class="wrap pay-grid">
  <div>
    <span class="eyebrow">Fees and payments</span>
    <h1>Pay Your Fees Online</h1>
    <p class="lead">Pay your registration fee, course fee or EMI instalment securely online. You'll get an email receipt straight away.</p>
    <ul class="enq-list dark">
      <li>Secure checkout by Razorpay</li>
      <li>UPI, debit and credit cards, net banking, wallets and EMI</li>
      <li>Instant email confirmation with your payment ID</li>
      <li>Questions? Call {TEL_D} or email {EMAIL}</li>
    </ul>
    <p class="fine-note">Payments are covered by our <a href="refund-policy.html">refund policy</a> and <a href="terms-and-conditions.html">terms and conditions</a>. Your counsellor will confirm the amount to pay for your batch.</p>
  </div>
  {pay_box()}
</div></section>
<script src="https://checkout.razorpay.com/v1/checkout.js" defer></script>
<script src="js/pay.js" defer></script>
'''
    schema = [{"@type": "WebPage", "url": BASE + PATH, "name": "Pay your fees online", "publisher": {"@id": BASE + "#org"}}]
    return PATH, page(PATH, "Pay Fees Online | Claude Institute Delhi NCR",
                      "Pay your Claude Institute registration fee, course fee or EMI instalment securely online with UPI, cards, net banking or wallets via Razorpay.",
                      CR, schema, body)


def pay_success():
    PATH = "payment-success.html"
    body = f'''<section class="nf"><div class="wrap">
  <span class="eyebrow">Payment received</span>
  <h1>Thank you, your payment was successful</h1>
  <p class="lead">We've emailed you a receipt. Your payment ID is <strong id="pay-ref">shown in your email</strong>. Please keep it for your records.</p>
  <div class="nf-links"><a class="btn" href="/">Back to the homepage</a><a class="btn ghost" href="digital-marketing-course.html">View the course</a><a class="btn ghost" href="contact.html">Contact us</a></div>
</div></section>
<script>window.dataLayer=window.dataLayer||[];(function(){{var r=new URLSearchParams(location.search).get('ref');if(r&&/^pay_[A-Za-z0-9]+$/.test(r)){{document.getElementById('pay-ref').textContent=r;dataLayer.push({{event:'purchase',transaction_id:r,currency:'INR'}});}}}})();</script>
'''
    html_ = page(PATH, "Payment Successful | Claude Institute", "Your payment to Claude Institute was successful. A receipt has been emailed to you with your payment ID.", None, [], body)
    return PATH, html_.replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex, follow">')


PAGES = [pay_page, pay_success]
