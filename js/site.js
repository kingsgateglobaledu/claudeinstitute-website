/* Lead source tracking: UTM / gclid / fbclid / referrer, first and last touch (30 days) */
window.ciAttr = (function () {
  var K = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'gclid', 'fbclid'];
  var get = function (k) { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch (e) { return null; } };
  var put = function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
  var q = new URLSearchParams(location.search), cur = {}, found = false;
  K.forEach(function (k) { var v = q.get(k); if (v) { cur[k] = v.slice(0, 120); found = true; } });
  if (found && !cur.utm_source) {
    if (cur.gclid) { cur.utm_source = 'google'; cur.utm_medium = 'cpc'; }
    else if (cur.fbclid) { cur.utm_source = 'facebook'; cur.utm_medium = 'social'; }
  }
  if (!found && document.referrer) {
    try {
      var h = new URL(document.referrer).hostname.replace(/^www\./, '');
      if (h && h.indexOf('claudeinstitute.in') === -1) {
        var m = 'referral', src = h;
        if (/(^|\.)google\./.test(h)) { src = 'google'; m = 'organic'; }
        else if (/(^|\.)(bing|yahoo|duckduckgo)\./.test(h)) { src = h.split('.')[0]; m = 'organic'; }
        else if (/facebook\.com|fb\.com|instagram\.com|linkedin\.com|youtube\.com|t\.co$/.test(h)) m = 'social';
        else if (/chatgpt\.com|openai\.com|perplexity\.ai|gemini\.google|claude\.ai|copilot/.test(h)) m = 'ai_assistant';
        cur = { utm_source: src, utm_medium: m }; found = true;
      }
    } catch (e) {}
  }
  var now = Date.now(), last = get('ci_last');
  if (found) {
    cur.landing_page = location.pathname; cur.t = now;
    last = cur; put('ci_last', cur);
    if (!get('ci_first')) put('ci_first', cur);
  } else if (!last || now - (last.t || 0) > 30 * 864e5) {
    last = { utm_source: '(direct)', utm_medium: '(none)', landing_page: location.pathname, t: now };
    put('ci_last', last);
    if (!get('ci_first')) put('ci_first', last);
  }
  var first = get('ci_first') || last;
  return { last: last, first: first, firstText: (first.utm_source || '') + ' / ' + (first.utm_medium || '') + (first.utm_campaign ? ' / ' + first.utm_campaign : '') };
})();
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
  // Automatic lead popup: opens on the first scroll (or 3 seconds after the page opens),
  // once per visit, never after the visitor has submitted a form, and not on
  // thank-you, payment or legal pages.
  (function () {
    if (!dlg || !dlg.showModal) return;
    if (/thank-you|payment-success|pay\.html|privacy|terms-and-conditions|refund-policy|disclaimer|404/.test(location.pathname)) return;
    var ss = function (k, v) { try { if (v === undefined) return sessionStorage.getItem(k); sessionStorage.setItem(k, v); } catch (e) { return null; } };
    var ls = function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } };
    if (ls('ci_lead_done') || ss('ci_auto_shown')) return;
    var fired = false, timer;
    function show() {
      if (fired) return; fired = true;
      window.removeEventListener('scroll', onScroll); clearTimeout(timer);
      if (dlg.open || document.querySelector('dialog[open]')) return;
      var a = document.activeElement;
      if (a && a.closest && a.closest('form')) return; // visitor is already typing in a form
      var f = dlg.querySelector('form');
      f.kind.value = 'brochure';
      dlg.querySelector('.lf-title').textContent = 'Get the course brochure and fees';
      dlg.querySelector('.lf-sub').textContent = 'Share your details to get the full syllabus, fees and next batch dates. A counsellor will call you for free career guidance.';
      f.querySelector('button[type=submit]').textContent = 'Get details now';
      dlg.setAttribute('aria-label', 'Get the course brochure and fees');
      ss('ci_auto_shown', '1');
      dlg.showModal();
      window.dataLayer = window.dataLayer || []; dataLayer.push({ event: 'auto_popup_shown', page: location.pathname });
    }
    function onScroll() { if ((window.scrollY || document.documentElement.scrollTop) > 30) show(); }
    window.addEventListener('scroll', onScroll, { passive: true });
    timer = setTimeout(show, 3000);
  })();
  // validation + timestamp
  // "Preferred mode" was removed from the form; drop it from any older cached page too.
  document.querySelectorAll('.lead-form select[name=mode]').forEach(function (el) {
    var row = el.closest('.lf-row') || el.closest('label'); if (row) row.remove();
  });
  document.querySelectorAll('.lead-form').forEach(function (f) {
    f.ts.value = String(Date.now());
    var A = window.ciAttr || { last: {} };
    ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'gclid', 'fbclid', 'landing_page'].forEach(function (k) { if (f[k]) f[k].value = A.last[k] || ''; });
    if (f.first_touch) f.first_touch.value = A.firstText || '';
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
      try { localStorage.setItem('ci_lead_done', '1'); } catch (e2) {}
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
// moving rows: glide left-to-right; press, hold and slide to browse (phone and mouse)
(function () {
  var rails = document.querySelectorAll('.marquee');
  if (!rails.length) return;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function hideClone(n) {
    n.setAttribute('aria-hidden', 'true');
    n.querySelectorAll('a,button,[tabindex]').forEach(function (x) { x.setAttribute('tabindex', '-1'); });
    if (n.matches('a')) n.setAttribute('tabindex', '-1');
    n.querySelectorAll('h1,h2,h3').forEach(function (h) {
      var d = document.createElement('div'); d.className = h.className + ' mq-h ' + h.tagName.toLowerCase(); d.innerHTML = h.innerHTML; h.replaceWith(d);
    });
    n.querySelectorAll('[id]').forEach(function (x) { x.removeAttribute('id'); });
  }
  rails.forEach(function (rail) {
    var items = Array.prototype.slice.call(rail.children);
    var track = document.createElement('div');
    track.className = 'mq-track mq-js';
    items.forEach(function (it) { track.appendChild(it); });
    rail.appendChild(track);
    rail.classList.add('mq-on');
    var setW = track.scrollWidth, vw = window.innerWidth, reps = Math.max(1, Math.ceil(vw / Math.max(setW, 1)));
    var base = Array.prototype.slice.call(track.children);
    for (var r = 1; r < reps * 2; r++) {
      base.forEach(function (it) { var c = it.cloneNode(true); hideClone(c); track.appendChild(c); });
    }
    var half = track.scrollWidth / 2;
    var phone = window.matchMedia('(max-width: 899px)').matches;
    var speed = parseFloat((phone && rail.getAttribute('data-speed-m')) || rail.getAttribute('data-speed') || '40');
    var x = -half, last = null, held = false, hover = false, resumeAt = 0;
    var startX = 0, startPos = 0, moved = 0, pid = null;
    function wrap() { while (x > 0) x -= half; while (x <= -half) x += half; }
    function draw() { track.style.transform = 'translate3d(' + x + 'px,0,0)'; }
    function tick(t) {
      if (last !== null && !held && !hover && !reduce && t >= resumeAt) { x += speed * Math.min(t - last, 100) / 1000; wrap(); draw(); }
      last = t; requestAnimationFrame(tick);
    }
    draw(); requestAnimationFrame(tick);
    rail.addEventListener('mouseenter', function () { hover = true; });
    rail.addEventListener('mouseleave', function () { hover = false; });
    rail.addEventListener('focusin', function () { hover = true; });
    rail.addEventListener('focusout', function () { hover = false; });
    rail.addEventListener('pointerdown', function (ev) {
      if (ev.pointerType === 'mouse' && ev.button !== 0) return;
      held = true; pid = ev.pointerId; startX = ev.clientX; startPos = x; moved = 0;
      rail.classList.add('mq-grab');
    });
    rail.addEventListener('pointermove', function (ev) {
      if (!held || ev.pointerId !== pid) return;
      var dx = ev.clientX - startX;
      moved = Math.max(moved, Math.abs(dx));
      if (moved > 6 && !rail.hasPointerCapture(pid)) { try { rail.setPointerCapture(pid); } catch (e) {} }
      x = startPos + dx; wrap(); draw();
    });
    function release() {
      if (!held) return;
      held = false; pid = null; rail.classList.remove('mq-grab');
      resumeAt = 0;
    }
    rail.addEventListener('pointerup', release);
    rail.addEventListener('pointercancel', release);
    // a drag should not count as a tap on a card
    rail.addEventListener('click', function (ev) { if (moved > 6) { ev.preventDefault(); ev.stopPropagation(); moved = 0; } }, true);
    rail.addEventListener('dragstart', function (ev) { ev.preventDefault(); });
  });
})();
// Tag Manager events: call and WhatsApp clicks
(function () {
  window.dataLayer = window.dataLayer || [];
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest && ev.target.closest('a[href]');
    if (!a) return;
    var h = a.getAttribute('href') || '';
    if (h.indexOf('tel:') === 0) dataLayer.push({ event: 'click_call', link_url: h, page_path: location.pathname });
    else if (h.indexOf('wa.me') > -1 || h.indexOf('whatsapp') > -1) dataLayer.push({ event: 'click_whatsapp', link_url: h, page_path: location.pathname });
    else if (a.hasAttribute('data-lead')) dataLayer.push({ event: 'open_enquiry_form', form_type: a.getAttribute('data-lead'), page_path: location.pathname });
  }, true);
})();
