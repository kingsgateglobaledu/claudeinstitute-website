// Claude Institute: Razorpay "Pay now" box
(function () {
  document.querySelectorAll('.pay-form').forEach(function (form) {
    var err = form.querySelector('.pay-err'), btn = form.querySelector('.pay-btn'), label = btn.innerHTML;
    function show(m) { err.textContent = m; err.hidden = false; btn.disabled = false; btn.innerHTML = label; }
    form.addEventListener('submit', function (ev) {
      ev.preventDefault(); err.hidden = true;
      var f = form.elements;
      var phone = (f.phone.value || '').replace(/[\s\-()]/g, '');
      var amt = parseInt(f.amount.value, 10);
      if ((f.name.value || '').trim().length < 2) return show('Please enter your full name.');
      if (!/^(\+?91)?[6-9]\d{9}$/.test(phone)) return show('Please enter a valid 10-digit Indian mobile number.');
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.email.value || '')) return show('Please enter a valid email address.');
      if (!f.purpose.value) return show('Please choose what the payment is for.');
      if (!(amt >= 1 && amt <= 500000)) return show('Please enter an amount between ₹1 and ₹5,00,000.');
      if (!f.consent.checked) return show('Please accept the terms and refund policy.');
      if (typeof Razorpay === 'undefined') return show('The payment window could not load. Please check your internet connection and try again.');
      btn.disabled = true; btn.textContent = 'Opening secure payment…';
      fetch(form.getAttribute('action'), { method: 'POST', body: new FormData(form) })
        .then(function (r) { return r.json(); })
        .then(function (d) {
          if (!d.ok) return show(d.error || 'Something went wrong. Please try again.');
          var rz = new Razorpay({
            key: d.key, order_id: d.order_id, amount: d.amount, currency: 'INR',
            name: 'Claude Institute', description: d.purpose, image: location.origin + '/logo.png',
            prefill: { name: d.name, email: d.email, contact: d.phone },
            notes: { purpose: d.purpose },
            theme: { color: '#1f7a5b' },
            handler: function (resp) {
              var p = document.createElement('form'); p.method = 'post'; p.action = 'pay-verify.php';
              ['razorpay_order_id', 'razorpay_payment_id', 'razorpay_signature'].forEach(function (k) {
                var i = document.createElement('input'); i.type = 'hidden'; i.name = k; i.value = resp[k]; p.appendChild(i);
              });
              document.body.appendChild(p); p.submit();
            },
            modal: { ondismiss: function () { show('Payment was cancelled. You can try again whenever you are ready.'); } }
          });
          rz.on('payment.failed', function (e) { show('Payment failed: ' + ((e.error && e.error.description) || 'please try again or use another method.')); });
          rz.open();
        })
        .catch(function () { show('We could not reach the payment server. Please try again.'); });
    });
  });
  if (/status=error/.test(location.search)) {
    var e = document.querySelector('.pay-err');
    if (e) { e.textContent = 'We could not confirm your payment. If money was deducted, please call +91 78678 48484 with your payment ID.'; e.hidden = false; }
  }
})();
