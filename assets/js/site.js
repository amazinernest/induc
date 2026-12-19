/* INDUC Nigeria Limited — interactions & motion
   Vanilla JS, no dependencies. Content stays visible if this file fails. */
(function () {
  "use strict";
  var doc = document.documentElement;
  window.__inducReady = true;
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var cfg = window.INDUC_CONFIG || {};
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var clamp = function (v, a, b) { return Math.min(b, Math.max(a, v)); };

  /* ---------- Page transition curtain ---------- */
  var curtain = $(".curtain");
  if (curtain && reduce) { curtain.remove(); curtain = null; }
  window.addEventListener("pageshow", function (e) { if (e.persisted && curtain) curtain.classList.remove("is-down"); });
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[href]");
    if (!a || !curtain || reduce || e.defaultPrevented) return;
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button !== 0) return;
    if (a.target === "_blank" || a.hasAttribute("download")) return;
    var href = a.getAttribute("href");
    if (!href || href.charAt(0) === "#" || /^(mailto:|tel:|https?:)/i.test(href)) return;
    var url = new URL(a.href, location.href);
    if (url.origin !== location.origin) return;
    if (url.pathname === location.pathname && url.hash) return;
    e.preventDefault();
    curtain.classList.add("is-down");
    setTimeout(function () { location.href = a.href; }, 480);
  });

  /* ---------- Header: hide on scroll down, reveal on scroll up ---------- */
  var header = $(".header"), lastY = window.scrollY, ticking = false;
  function onHeader() {
    var y = window.scrollY;
    if (header) {
      header.classList.toggle("is-scrolled", y > 40);
      if (!document.body.classList.contains("menu-open")) header.classList.toggle("is-hidden", y > lastY && y > 400);
    }
    lastY = y; ticking = false;
  }
  window.addEventListener("scroll", function () { if (!ticking) { ticking = true; requestAnimationFrame(onHeader); } }, { passive: true });
  onHeader();

  /* ---------- Full-screen menu ---------- */
  var menu = $("#site-menu"), openBtn = $(".menu-btn"), closeBtn = $(".menu-close");
  function setMenu(open) {
    if (!menu) return;
    menu.classList.toggle("is-open", open);
    menu.setAttribute("aria-hidden", String(!open));
    if (open) menu.removeAttribute("inert"); else menu.setAttribute("inert", "");
    document.body.classList.toggle("menu-open", open);
    if (openBtn) openBtn.setAttribute("aria-expanded", String(open));
    if (open) { setTimeout(function () { closeBtn && closeBtn.focus(); }, 60); }
    else if (openBtn) openBtn.focus();
  }
  if (menu && openBtn) {
    openBtn.addEventListener("click", function () { setMenu(true); });
    closeBtn && closeBtn.addEventListener("click", function () { setMenu(false); });
    $(".menu__scrim", menu).addEventListener("click", function () { setMenu(false); });
    document.addEventListener("keydown", function (e) {
      if (!menu.classList.contains("is-open")) return;
      if (e.key === "Escape") { e.preventDefault(); setMenu(false); }
      if (e.key === "Tab") {
        var f = $$("a[href],button:not([disabled])", menu).filter(function (el) { return el.offsetParent !== null; });
        if (!f.length) return;
        var first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
  }

  /* ---------- Split headings into lines ---------- */
  function splitLines(el) {
    if (!el.dataset.src) el.dataset.src = el.innerHTML;
    el.innerHTML = el.dataset.src;
    if (!el.getAttribute("aria-label")) el.setAttribute("aria-label", el.textContent.trim().replace(/\s+/g, " "));
    var words = [];
    (function walk(node, wrapTag) {
      Array.prototype.slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var parts = n.textContent.split(/(\s+)/);
          var frag = document.createDocumentFragment();
          parts.forEach(function (p) {
            if (!p) return;
            if (/^\s+$/.test(p)) { frag.appendChild(document.createTextNode(" ")); return; }
            var s = document.createElement("span"); s.className = "w"; s.textContent = p; s.style.display = "inline-block";
            if (wrapTag) s.dataset.wrap = wrapTag;
            frag.appendChild(s); words.push(s);
          });
          node.replaceChild(frag, n);
        } else if (n.nodeType === 1 && n.tagName !== "BR") { walk(n, n.outerHTML.replace(n.innerHTML, "§")); }
      });
    })(el, null);
    var lines = [], top = null;
    words.forEach(function (w) {
      var t = w.offsetTop;
      if (top === null || Math.abs(t - top) > 4) { lines.push([]); top = t; }
      lines[lines.length - 1].push(w);
    });
    var out = lines.map(function (ws, i) {
      var html = ws.map(function (w) {
        return w.dataset.wrap ? w.dataset.wrap.replace("§", w.textContent) : w.textContent;
      }).join(" ");
      return '<span class="line" aria-hidden="true" style="--i:' + i + '"><span>' + html + "</span></span>";
    }).join("");
    el.innerHTML = out;
  }
  var splits = $$("[data-split]");
  // above-the-fold titles on small screens animate with CSS only (faster first paint)
  if (window.innerWidth < 861) splits = splits.filter(function (el) {
    if (el.matches(".hero__title, .page-hero__title")) { el.removeAttribute("data-split"); el.classList.add("anim-in"); return false; }
    return true;
  });
  if (!reduce) {
    splits.forEach(function (el) { el.classList.add("split-lines"); splitLines(el); });
    var rw = window.innerWidth, rt;
    window.addEventListener("resize", function () {
      clearTimeout(rt);
      rt = setTimeout(function () { if (Math.abs(window.innerWidth - rw) > 40) { rw = window.innerWidth; splits.forEach(splitLines); } }, 200);
    });
  }

  /* ---------- Reveal on scroll ---------- */
  var revealEls = $$(".reveal, [data-split], .mask, .rule-grow, .works__bar, [data-count]");
  if (reduce || !("IntersectionObserver" in window)) {
    revealEls.forEach(function (el) { el.classList.add("in"); });
  } else {
    // clipped elements (.mask) report no visible area, so watch their parent instead
    var proxy = new Map();
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var list = (proxy.get(en.target) || []).concat(revealEls.indexOf(en.target) > -1 ? [en.target] : []);
        list.forEach(function (t) {
          t.classList.add("in");
          if (t.hasAttribute("data-count")) runCount(t);
        });
        io.unobserve(en.target);
      });
    }, { threshold: 0.15, rootMargin: "0px 0px -6% 0px" });
    revealEls.forEach(function (el) {
      if (el.classList.contains("mask") && el.parentElement) {
        var par = el.parentElement, l = proxy.get(par) || [];
        l.push(el); proxy.set(par, l); io.observe(par);
      } else { io.observe(el); }
    });
  }

  /* ---------- Rolling digit counters ---------- */
  $$("[data-count]").forEach(function (el) {
    var val = String(el.getAttribute("data-count")), suffix = el.getAttribute("data-suffix") || "";
    var pad = el.getAttribute("data-pad") ? parseInt(el.getAttribute("data-pad"), 10) : 0;
    while (val.length < pad) val = "0" + val;
    var html = '<span class="sr-only">' + val + suffix + "</span>";
    val.split("").forEach(function (d) {
      var n = parseInt(d, 10), strip = "";
      for (var i = 0; i <= n; i++) strip += "<span>" + i + "</span>";
      html += '<span class="col" aria-hidden="true"><span class="strip" data-n="' + n + '">' + strip + "</span></span>";
    });
    if (suffix) html += '<span aria-hidden="true">' + suffix + "</span>";
    el.innerHTML = html;
    if (reduce) runCount(el);
  });
  function runCount(el) {
    $$(".strip", el).forEach(function (s, i) {
      s.style.transitionDelay = (i * 120) + "ms";
      s.style.transform = "translateY(-" + (parseInt(s.dataset.n, 10) * 1.2) + "em)";
    });
  }

  /* ---------- Subtle parallax ---------- */
  var px = $$("[data-parallax]");
  if (px.length && !reduce && window.matchMedia("(min-width: 861px)").matches) {
    var pTick = false;
    var pRun = function () {
      var vh = window.innerHeight;
      px.forEach(function (el) {
        var r = el.getBoundingClientRect();
        if (r.bottom < -100 || r.top > vh + 100) return;
        var p = (r.top + r.height / 2 - vh / 2) / vh;
        var amt = parseFloat(el.getAttribute("data-parallax")) || 40;
        var img = el.querySelector("img");
        if (img) img.style.transform = "translate3d(0," + (p * -amt).toFixed(1) + "px,0) scale(1.1)";
      });
      pTick = false;
    };
    window.addEventListener("scroll", function () { if (!pTick) { pTick = true; requestAnimationFrame(pRun); } }, { passive: true });
    pRun();
  }

  /* ---------- Tabs (core values) ---------- */
  $$("[data-tabs]").forEach(function (root) {
    var tabs = $$('[role="tab"]', root), imgs = $$("[data-tab-img]", root);
    function select(i, focus) {
      tabs.forEach(function (t, j) {
        var on = i === j;
        t.setAttribute("aria-selected", String(on));
        t.tabIndex = on ? 0 : -1;
        var p = document.getElementById(t.getAttribute("aria-controls"));
        if (p) p.hidden = !on;
      });
      imgs.forEach(function (im, j) { im.classList.toggle("is-active", i === j); });
      if (focus) tabs[i].focus();
    }
    tabs.forEach(function (t, i) {
      t.addEventListener("click", function () { select(i); });
      t.addEventListener("keydown", function (e) {
        var k = e.key, n = tabs.length, to = null;
        if (k === "ArrowDown" || k === "ArrowRight") to = (i + 1) % n;
        if (k === "ArrowUp" || k === "ArrowLeft") to = (i - 1 + n) % n;
        if (k === "Home") to = 0;
        if (k === "End") to = n - 1;
        if (to !== null) { e.preventDefault(); select(to, true); }
      });
    });
  });

  /* ---------- Services: sticky image follows active card ---------- */
  var svc = $("[data-svc]");
  if (svc && "IntersectionObserver" in window) {
    var cards = $$(".svc-card", svc), simgs = $$(".svc__media img", svc), bars = $$(".svc__progress i", svc), cap = $(".svc__media-cap b", svc);
    var setSvc = function (i) {
      cards.forEach(function (c, j) { c.classList.toggle("is-active", i === j); });
      simgs.forEach(function (m, j) { m.classList.toggle("is-active", i === j); });
      bars.forEach(function (b, j) { b.classList.toggle("is-done", j <= i); });
      if (cap) cap.textContent = "0" + (i + 1);
    };
    var sio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) setSvc(cards.indexOf(en.target)); });
    }, { rootMargin: "-45% 0px -45% 0px" });
    cards.forEach(function (c) { sio.observe(c); });
    setSvc(0);
  }

  /* ---------- About accordion cards ---------- */
  $$("[data-acc]").forEach(function (root) {
    var items = $$(".acc__item", root);
    items.forEach(function (it) {
      var act = function () { items.forEach(function (o) { o.classList.toggle("is-active", o === it); }); };
      it.addEventListener("mouseenter", act);
      it.addEventListener("focusin", act);
      it.addEventListener("click", act);
    });
  });

  /* ---------- Process: pinned horizontal scroll ---------- */
  var proc = $("[data-process]");
  if (proc) {
    var track = $(".process__track", proc), pin = $(".process__pin", proc), bar = $(".process__bar span", proc);
    var wide = window.matchMedia("(min-width: 1025px)");
    var dist = 0;
    var measure = function () {
      var can = wide.matches && !reduce;
      proc.classList.toggle("is-pinned", can);
      track.style.transform = "";
      if (!can) return;
      var padR = parseFloat(getComputedStyle(track).paddingLeft) || 0;
      dist = Math.max(0, track.scrollWidth + padR - window.innerWidth);
      pin.style.setProperty("--pin-h", (dist + window.innerHeight) + "px");
      onProc();
    };
    var onProc = function () {
      if (proc.classList.contains("is-pinned")) {
        var r = pin.getBoundingClientRect();
        var p = clamp(-r.top / Math.max(1, r.height - window.innerHeight), 0, 1);
        track.style.transform = "translate3d(" + (-p * dist).toFixed(1) + "px,0,0)";
        if (bar) bar.style.transform = "scaleX(" + p + ")";
      } else if (bar) {
        var max = track.scrollWidth - track.clientWidth;
        bar.style.transform = "scaleX(" + (max > 0 ? track.scrollLeft / max : 0) + ")";
      }
    };
    window.addEventListener("scroll", function () { requestAnimationFrame(onProc); }, { passive: true });
    track.addEventListener("scroll", onProc, { passive: true });
    window.addEventListener("resize", measure);
    window.addEventListener("load", measure);
    measure();
    // keyboard users: keep focused card visible when pinned
    track.addEventListener("focusin", function (e) {
      if (!proc.classList.contains("is-pinned")) return;
      var cardsP = $$(".step, .step-cta", track), card = e.target.closest(".step, .step-cta");
      var idx = cardsP.indexOf(card);
      if (idx < 0) return;
      var top = pin.getBoundingClientRect().top + window.scrollY;
      window.scrollTo({ top: top + (idx / Math.max(1, cardsP.length - 1)) * (pin.offsetHeight - window.innerHeight), behavior: "auto" });
    });
  }

  /* ---------- Portfolio filters ---------- */
  var filters = $$("[data-filter]");
  filters.forEach(function (btn) {
    btn.addEventListener("click", function () {
      var f = btn.getAttribute("data-filter"), shown = 0;
      filters.forEach(function (b) { b.setAttribute("aria-pressed", String(b === btn)); });
      $$("[data-category]").forEach(function (it) {
        var on = f === "all" || it.getAttribute("data-category") === f;
        it.hidden = !on; if (on) shown++;
      });
      var live = $("#filter-status"); if (live) live.textContent = shown + " items shown";
    });
  });

  /* ---------- Back to top ---------- */
  $$("[data-top]").forEach(function (a) {
    a.addEventListener("click", function (e) {
      e.preventDefault();
      window.scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" });
      var target = $("#main"); if (target) { target.setAttribute("tabindex", "-1"); target.focus({ preventScroll: true }); }
    });
  });

  /* ---------- Year ---------- */
  $$("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });

  /* ---------- Forms: validation + Web3Forms delivery ---------- */
  var EMAIL = cfg.email || "info@induc.org";
  var key = (cfg.web3formsKey || "").trim();
  var keyOk = key && !/YOUR|REPLACE/i.test(key);

  // preselect service from ?service=slug
  var qsSvc = new URLSearchParams(location.search).get("service");
  if (qsSvc) $$('select[name="service"]').forEach(function (s) {
    Array.prototype.forEach.call(s.options, function (o) { if (o.getAttribute("data-slug") === qsSvc) s.value = o.value; });
  });

  function fieldErr(input, msg) {
    var wrap = input.closest(".field"); if (!wrap) return;
    var out = $(".field__err", wrap);
    wrap.classList.toggle("has-error", !!msg);
    input.setAttribute("aria-invalid", msg ? "true" : "false");
    if (out) out.textContent = msg || "";
  }
  function check(input) {
    var v = (input.value || "").trim(), msg = "";
    if (input.required && !v) msg = "This field is required.";
    else if (v && input.type === "email" && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) msg = "Enter a valid email address.";
    else if (v && input.type === "tel" && !/^[+()\d\s-]{7,20}$/.test(v)) msg = "Enter a valid phone number.";
    else if (v && input.minLength > 0 && v.length < input.minLength) msg = "Please add a little more detail (at least " + input.minLength + " characters).";
    fieldErr(input, msg);
    return !msg;
  }

  $$("form[data-form]").forEach(function (form) {
    var status = $(".form__status", form), btn = $('button[type="submit"]', form);
    var started = Date.now();
    var inputs = $$("input:not([type=hidden]):not(.hp input),select,textarea", form).filter(function (i) { return !i.closest(".hp"); });
    inputs.forEach(function (i) {
      i.addEventListener("blur", function () { if (i.value) check(i); });
      i.addEventListener("input", function () { if (i.getAttribute("aria-invalid") === "true") check(i); });
    });
    function say(msg, kind) { status.className = "form__status is-" + kind; status.innerHTML = msg; }
    function mailtoLink() {
      var get = function (n) { var el = form.querySelector('[name="' + n + '"]'); return el ? el.value.trim() : ""; };
      var lines = inputs.map(function (i) { var l = form.querySelector('label[for="' + i.id + '"]'); return (l ? l.textContent.replace("*", "").trim() : i.name) + ": " + i.value.trim(); });
      return "mailto:" + EMAIL + "?subject=" + encodeURIComponent((form.getAttribute("data-subject") || "Website enquiry") + " — " + (get("name") || "INDUC website")) + "&body=" + encodeURIComponent(lines.join("\n"));
    }
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var ok = inputs.map(check).every(Boolean);
      if (!ok) {
        var firstBad = inputs.filter(function (i) { return i.getAttribute("aria-invalid") === "true"; })[0];
        if (firstBad) firstBad.focus();
        say("Please correct the highlighted fields.", "err");
        return;
      }
      var hp = form.querySelector('[name="botcheck"]');
      if ((hp && hp.checked) || Date.now() - started < 2500) { say("Submission blocked. If you are not a bot, please wait a moment and try again.", "err"); return; }
      if (!keyOk) {
        say('Online delivery is not switched on yet, so nothing was sent. Please <a href="' + mailtoLink() + '">send this request by email</a> or call <a href="tel:+2349134301112">+234 913 430 1112</a>.', "err");
        return;
      }
      var data = new FormData(form);
      data.append("access_key", key);
      data.append("subject", (form.getAttribute("data-subject") || "Website enquiry") + " — INDUC website");
      data.append("from_name", "INDUC website");
      btn.disabled = true; btn.classList.add("is-loading");
      var label = btn.querySelector("span"); var orig = label ? label.textContent : "";
      if (label) label.textContent = "Sending…";
      say("Sending your request…", "info");
      var ctrl = "AbortController" in window ? new AbortController() : null;
      var to = setTimeout(function () { if (ctrl) ctrl.abort(); }, 15000);
      fetch("https://api.web3forms.com/submit", { method: "POST", headers: { Accept: "application/json" }, body: data, signal: ctrl ? ctrl.signal : undefined })
        .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
        .then(function (res) {
          if (res.ok && res.j && res.j.success) {
            say("Thank you — your message has been delivered to our team. We will respond within one business day.", "ok");
            form.reset(); started = Date.now();
          } else { throw new Error((res.j && res.j.message) || "Delivery failed"); }
        })
        .catch(function () {
          say('We could not send your request. Nothing was delivered. Please <a href="' + mailtoLink() + '">email us directly</a> or call <a href="tel:+2349134301112">+234 913 430 1112</a>.', "err");
        })
        .finally(function () { clearTimeout(to); btn.disabled = false; btn.classList.remove("is-loading"); if (label) label.textContent = orig; });
    });
  });
})();
