(function () {
  "use strict";
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---- Image fallback: swap to a real asset if a source fails ---------- */
  document.addEventListener(
    "error",
    function (e) {
      var img = e.target;
      if (img.tagName !== "IMG" || img.dataset.fbDone) return;
      var fb = img.getAttribute("data-fallback");
      img.dataset.fbDone = "1";
      if (fb) { img.src = fb; }
      else { img.style.background = "linear-gradient(135deg,#141B29,#0A0E17)"; img.style.opacity = "1"; }
    },
    true
  );

  /* ---- Mobile drawer -------------------------------------------------- */
  var burger = document.querySelector(".burger");
  var body = document.body;
  if (burger) {
    burger.addEventListener("click", function () {
      body.classList.toggle("menu-open");
      var open = body.classList.contains("menu-open");
      burger.setAttribute("aria-expanded", open ? "true" : "false");
      body.style.overflow = open ? "hidden" : "";
    });
    document.querySelectorAll(".drawer a").forEach(function (a) {
      a.addEventListener("click", function () {
        body.classList.remove("menu-open");
        burger.setAttribute("aria-expanded", "false");
        body.style.overflow = "";
      });
    });
  }

  /* ---- Header solid on scroll ----------------------------------------- */
  var header = document.querySelector(".header");
  var bar = document.querySelector(".progress__bar");
  function onScroll() {
    var y = window.scrollY || window.pageYOffset;
    if (header) header.classList.toggle("is-solid", y > 40);
    if (bar) {
      var h = document.documentElement;
      var max = h.scrollHeight - h.clientHeight;
      bar.style.transform = "scaleX(" + (max > 0 ? y / max : 0) + ")";
    }
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---- Reveal on scroll ----------------------------------------------- */
  var reveals = document.querySelectorAll(".reveal");
  if (reduce || !("IntersectionObserver" in window)) {
    reveals.forEach(function (el) { el.classList.add("in"); });
  } else {
    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -8% 0px" }
    );
    reveals.forEach(function (el) { io.observe(el); });
  }

  /* ---- Count-up readouts ---------------------------------------------- */
  function countUp(el) {
    var target = parseFloat(el.getAttribute("data-count"));
    var dur = 1500, start = null;
    function step(ts) {
      if (!start) start = ts;
      var p = Math.min((ts - start) / dur, 1);
      var eased = 1 - Math.pow(1 - p, 3);
      var val = Math.floor(eased * target);
      el.firstChild.nodeValue = val.toString();
      if (p < 1) requestAnimationFrame(step);
      else el.firstChild.nodeValue = target.toString();
    }
    requestAnimationFrame(step);
  }
  var nums = document.querySelectorAll("[data-count]");
  if (nums.length) {
    if (reduce || !("IntersectionObserver" in window)) {
      nums.forEach(function (n) { n.firstChild.nodeValue = n.getAttribute("data-count"); });
    } else {
      var io2 = new IntersectionObserver(
        function (entries) {
          entries.forEach(function (en) {
            if (en.isIntersecting) { countUp(en.target); io2.unobserve(en.target); }
          });
        },
        { threshold: 0.6 }
      );
      nums.forEach(function (n) { io2.observe(n); });
    }
  }

  /* ---- Footer year ---------------------------------------------------- */
  var yr = document.getElementById("yr");
  if (yr) yr.textContent = new Date().getFullYear();

  /* ---- Contact form → real email (Web3Forms) with mailto fallback ----- */
  var form = document.getElementById("quote-form");
  if (form) {
    var note = form.querySelector(".form__note");
    var btn = form.querySelector('button[type="submit"]');
    function say(msg, color) { if (note) { note.innerHTML = msg; note.style.color = color || "var(--muted)"; } }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var keyEl = form.querySelector('input[name="access_key"]');
      var key = keyEl ? keyEl.value.trim() : "";
      var get = function (n) { var el = form.querySelector('[name="' + n + '"]'); return el ? el.value.trim() : ""; };

      // Honeypot: silently drop bots
      var bot = form.querySelector('[name="botcheck"]');
      if (bot && bot.checked) return;

      // Fallback: no key configured yet → open the visitor's mail app
      if (!key || key.indexOf("YOUR_WEB3FORMS") !== -1) {
        var body =
          "Name: " + get("name") + "\nCompany: " + get("company") +
          "\nEmail: " + get("email") + "\nPhone: " + get("phone") +
          "\nService: " + get("service") + "\n\n" + get("msg");
        var href = "mailto:info@induc.org?subject=" +
          encodeURIComponent("Quote request — " + (get("name") || "Website")) +
          "&body=" + encodeURIComponent(body);
        window.location.href = href;
        say('Opening your email app to send to <a href="mailto:info@induc.org">info@induc.org</a>…', "var(--muted)");
        return;
      }

      var original = btn ? btn.innerHTML : "";
      if (btn) { btn.disabled = true; btn.textContent = "Sending…"; }
      say("Sending your request…", "var(--muted)");

      fetch("https://api.web3forms.com/submit", {
        method: "POST",
        headers: { Accept: "application/json" },
        body: new FormData(form)
      })
        .then(function (r) { return r.json(); })
        .then(function (j) {
          if (j.success) {
            say("Thanks — your request has been sent. Our team will reach out within one business day.", "var(--accent-d)");
            form.reset();
          } else {
            throw new Error(j.message || "Submission failed");
          }
        })
        .catch(function () {
          say('Something went wrong. Please email us directly at <a href="mailto:info@induc.org">info@induc.org</a>.', "#ff6b57");
        })
        .finally(function () {
          if (btn) { btn.disabled = false; btn.innerHTML = original; }
        });
    });
  }
})();

/* 2026 redesign: keyboard-friendly drawer, gallery filters and service enquiries. */
(function(){
 const menu=document.querySelector('.burger'),drawer=document.querySelector('.drawer');
 if(menu&&drawer){
  const sync=()=>{const open=document.body.classList.contains('menu-open');drawer.inert=!open;drawer.setAttribute('aria-hidden',String(!open));};
  new MutationObserver(sync).observe(document.body,{attributes:true,attributeFilter:['class']});sync();
  document.addEventListener('keydown',e=>{if(!document.body.classList.contains('menu-open'))return;if(e.key==='Escape'){menu.click();menu.focus();}if(e.key==='Tab'){const focusables=[menu,...drawer.querySelectorAll('a[href]')];const i=focusables.indexOf(document.activeElement);if(!e.shiftKey&&i===focusables.length-1){e.preventDefault();menu.focus();}if(e.shiftKey&&i===0){e.preventDefault();focusables.at(-1).focus();}}});
  window.addEventListener('resize',()=>{if(window.innerWidth>1080&&document.body.classList.contains('menu-open'))menu.click();});
 }
 const filters=document.querySelectorAll('[data-filter]');filters.forEach(btn=>btn.addEventListener('click',()=>{filters.forEach(b=>b.setAttribute('aria-pressed',String(b===btn)));document.querySelectorAll('[data-category]').forEach(item=>item.hidden=btn.dataset.filter!=='all'&&item.dataset.category!==btn.dataset.filter);}));
 const select=document.querySelector('#service');if(select){const slug=t=>t.toLowerCase().replace(/&/g,'').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');const service=new URLSearchParams(location.search).get('service');for(const option of select.options){if(slug(option.textContent.trim())===service)select.value=option.value;}}
})();
