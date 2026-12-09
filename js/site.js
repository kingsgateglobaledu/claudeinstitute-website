(function () {
  var dlg = document.getElementById('lead-dlg');
  // open modal from any [data-lead] button
  document.querySelectorAll('[data-lead]').forEach(function (b) {
    b.addEventListener('click', function (ev) {
      if (!dlg || !dlg.showModal) return; // fall back to link target
      ev.preventDefault();
      var f = dlg.querySelector('form');
      var kind = b.getAttribute('data-lead') || 'brochure';
      f.kind.value = kind;
      if (b.getAttribute('data-course')) f.course.value = b.getAttribute('data-course');
      var T = {
        brochure: ['Download the course brochure', 'Fill in your details to get the brochure with the full syllabus. A counsellor may call you to help with your questions.', 'Download now'],
        syllabus: ['Download the detailed syllabus', 'Fill in your details to get the brochure with the full syllabus. A counsellor may call you to help with your questions.', 'Download now'],
        counselling: ['Book a free counselling call', "Share your details and a counsellor will call you to discuss the right course, batch timings and fees. It's free, with no obligation.", 'Book free counselling']
      }[kind] || [];
      if (T[0]) {
        dlg.querySelector('.lf-title').textContent = T[0];
        dlg.querySelector('.lf-sub').textContent = T[1];
        f.querySelector('button[type=submit]').textContent = T[2];
        dlg.setAttribute('aria-label', T[0]);
      }
      dlg.showModal();
      f.name.focus();
    });
  });
  if (dlg) {
    dlg.querySelector('.dlg-close').addEventListener('click', function () { dlg.close(); });
    dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
  }
  // validation + timestamp
  document.querySelectorAll('.lead-form').forEach(function (f) {
    f.ts.value = String(Date.now());
    f.addEventListener('submit', function (e) {
      var err = f.querySelector('.lf-err'), msg = '';
      var phone = f.phone.value.replace(/[\s-]/g, '');
      if (f.name.value.trim().length < 2) msg = 'Please enter your name.';
      else if (!/^(\+?91)?[6-9]\d{9}$/.test(phone)) msg = 'Please enter a valid 10-digit Indian mobile number.';
      else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.email.value.trim())) msg = 'Please enter a valid email address.';
      else if (f.city.value.trim().length < 2) msg = 'Please enter your city.';
      else if (!f.consent.checked) msg = 'Please tick the box to agree to be contacted.';
      if (msg) { e.preventDefault(); err.textContent = msg; err.hidden = false; return; }
      err.hidden = true;
      f.querySelector('button[type=submit]').disabled = true;
    });
  });
})();
window.addEventListener('pageshow', function () {
  document.querySelectorAll('.lead-form button[type=submit]').forEach(function (b) { b.disabled = false; });
});
// tab bar scroll-spy
(function () {
  var links = document.querySelectorAll('.tabbar a');
  if (!links.length || !('IntersectionObserver' in window)) return;
  var map = {};
  links.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
  var io = new IntersectionObserver(function (ents) {
    ents.forEach(function (en) {
      if (en.isIntersecting) {
        links.forEach(function (a) { a.classList.remove('on'); });
        var a = map[en.target.id];
        if (a) { a.classList.add('on'); var bar = a.parentNode; bar.scrollLeft = a.offsetLeft - bar.clientWidth / 2 + a.offsetWidth / 2; }
      }
    });
  }, { rootMargin: '-45% 0px -50% 0px' });
  Object.keys(map).forEach(function (id) { var s = document.getElementById(id); if (s) io.observe(s); });
})();
// homepage career-track tabs
(function () {
  var tabs = document.querySelectorAll('.jt-tab');
  tabs.forEach(function (t) {
    t.addEventListener('click', function () {
      tabs.forEach(function (x) {
        var on = x === t;
        x.setAttribute('aria-selected', on ? 'true' : 'false');
        var p = document.getElementById(x.getAttribute('data-tab'));
        if (p) p.hidden = !on;
      });
    });
  });
})();
