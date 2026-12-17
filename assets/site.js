  /* ===== Placeholders until confirmed ===== */
  const CONFIG = {
    phoneDisplay: "(859) 800-5955",
    phoneTel: "+18598005955",
    email: "busybeaverky@gmail.com",
    liveForm: true,          // Netlify Forms: sends requests to the account email
    // Popup for first-time visitors. enabled: false turns it off
    offer: {
      enabled: true,
      tag: "New customer special",
      amount: "$50 OFF",
      line: "On your first handyman job",
      terms: "For new customers in our service area. Good on repairs, installs and upkeep. We add it to your estimate automatically.",
      summary: "$50 off first job (new customer)",
      delaySeconds: 6
    }
  };

  document.querySelectorAll("[data-phone]").forEach(el => el.textContent = CONFIG.phoneDisplay);
  document.querySelectorAll("[data-email-label]").forEach(el => el.textContent = CONFIG.email);
  document.querySelectorAll("[data-tel]").forEach(a => {
    if (CONFIG.phoneTel) a.href = "tel:" + CONFIG.phoneTel;
    else a.addEventListener("click", e => { e.preventDefault(); toast("Phone number coming soon."); });
  });
  document.querySelectorAll("[data-email]").forEach(a => {
    if (CONFIG.email.includes("@")) a.href = "mailto:" + CONFIG.email;
    else a.addEventListener("click", e => { e.preventDefault(); toast("Email address coming soon."); });
  });
  document.getElementById("year").textContent = new Date().getFullYear();

  // Toast for links to pages that aren't built yet
  const toastEl = document.getElementById("toast");
  let toastTimer;
  function toast(msg) {
    toastEl.textContent = msg; toastEl.hidden = false;
    clearTimeout(toastTimer); toastTimer = setTimeout(() => toastEl.hidden = true, 3000);
  }
  document.querySelectorAll("[data-soon]").forEach(a => a.addEventListener("click", e => { e.preventDefault(); toast("This page is coming soon."); }));

  // Mobile menu
  const menuBtn = document.querySelector(".menu-btn");
  const mobileNav = document.getElementById("mobile-nav");
  const setMenu = open => { mobileNav.hidden = !open; menuBtn.setAttribute("aria-expanded", String(open)); menuBtn.setAttribute("aria-label", open ? "Close menu" : "Open menu"); };
  menuBtn.addEventListener("click", () => setMenu(mobileNav.hidden));
  mobileNav.addEventListener("click", e => { if (e.target.closest("a")) setMenu(false); });
  document.addEventListener("keydown", e => { if (e.key === "Escape" && !mobileNav.hidden) { setMenu(false); menuBtn.focus(); } });

  // New-customer offer popup: once per visitor, add #offer to the address to see it again
  const offer = document.getElementById("offer");
  const offerChip = document.getElementById("offer-chip");
  const store = { get(k) { try { return localStorage.getItem(k); } catch { return null; } }, set(k, v) { try { localStorage.setItem(k, v); } catch {} } };
  // Estimate buttons open the dedicated estimate page (same folder as the logo link)
  const goQuote = (query = "") => {
    const base = (document.querySelector(".logo")?.getAttribute("href") || "index.html").replace(/index\.html$/, "");
    location.href = base + "request-estimate.html" + query;
    setTimeout(() => document.getElementById("q-name").focus({ preventScroll: true }), 550);
  };
  if (!CONFIG.offer.enabled) document.querySelectorAll("[data-offer-only]").forEach(el => el.hidden = true);
  if (CONFIG.offer.enabled) {
    document.querySelectorAll("[data-offer]").forEach(el => el.textContent = CONFIG.offer[el.dataset.offer]);
    document.querySelectorAll("[data-open-offer]").forEach(el => el.addEventListener("click", e => { e.preventDefault(); offer.showModal(); }));
    const openOffer = () => { if (!document.querySelector("dialog[open]") && helper.hidden) offer.showModal(); };
    if (location.hash === "#offer") setTimeout(openOffer, 400);
    else if (!store.get("bb-offer-seen")) setTimeout(openOffer, CONFIG.offer.delaySeconds * 1000);
    offer.addEventListener("close", () => store.set("bb-offer-seen", "1"));
    offer.addEventListener("click", e => { if (e.target === offer || e.target.closest("[data-offer-close]")) offer.close(); });
    offer.querySelector("[data-offer-claim]").addEventListener("click", () => { offer.close(); goQuote("?offer=1"); });
    document.getElementById("offer-remove")?.addEventListener("click", () => { document.getElementById("q-offer").value = ""; offerChip.hidden = true; });
  }

  // Ask Busy Beaver: answers common questions from what's on this page
  const helperBtn = document.getElementById("helper-btn");
  const helper = document.getElementById("helper-panel");
  const log = document.getElementById("helper-log");
  const say = (text, who = "bot", actions = []) => {
    const m = document.createElement("div"); m.className = "msg " + who; m.textContent = text; log.append(m);
    if (actions.length) { const row = document.createElement("div"); row.className = "msg-actions"; actions.forEach(a => row.append(a)); log.append(row); }
    log.scrollTop = log.scrollHeight;
  };
  const act = (label, fn, solid) => { const b = document.createElement("button"); b.type = "button"; b.textContent = label; if (solid) b.className = "solid"; b.addEventListener("click", fn); return b; };
  const toQuote = () => { setHelper(false); goQuote(); };
  const answers = {
    services: () => say("General repairs, drywall, painting, TV mounting, furniture assembly, doors and locks, gutter cleaning, lights and fixtures, and junk removal. Send the whole list and we'll knock out several jobs in one visit.", "bot", [act("Get a free estimate", toQuote, true)]),
    area: () => say("We're based in Lexington and work in Nicholasville, Georgetown, Versailles, Winchester, Richmond and Paris. Close by but not on the list? Ask us, we'll check your address."),
    price: () => say("Every job is different, so we price it after a quick look. Send a few photos and you'll get a clear price before any work starts. The estimate is free.", "bot", [act("Send photos for a quote", toQuote, true)]),
    offer: () => CONFIG.offer.enabled ? say(`New customers get ${CONFIG.offer.amount.toLowerCase()} their first handyman job.`, "bot", [act("Claim offer", () => { setHelper(false); goQuote("?offer=1"); }, true)]) : say("Ask about current specials when you request your estimate."),
    when: () => say("We reply as soon as we can, usually within a business day, then offer you the next open time that fits your schedule."),
    insured: () => say("Good question. Please ask us directly by phone or with the quote form, and we'll answer it for your specific job."),
    book: () => { say("On it! Taking you to the estimate form."); setTimeout(toQuote, 700); },
    human: () => say(CONFIG.phoneTel ? `Call or text us at ${CONFIG.phoneDisplay}.` : "Our phone line is being set up. For now, the quote form is the fastest way to reach us.", "bot", [act("Open the quote form", toQuote, true)])
  };
  const keywords = [
    ["unknown", /roof|plumb|electric|wiring|hvac|furnace|pest|concrete|foundation|pool/i],
    ["offer", /deal|discount|offer|coupon|special|promo|%|percent|off\b/i],
    ["price", /price|cost|how much|quote|estimate|charge|rate|\$/i],
    ["insured", /insur|licen|bond|guarant/i],
    ["when", /soon|when|today|tomorrow|week|available|schedule|time/i],
    ["area", /where|area|come to|town|city|lexington|nicholasville|georgetown|versailles|winchester|richmond|paris|address|zip/i],
    ["human", /call|phone|text|email|person|human|talk|contact|number/i],
    ["services", /tv|mount|drywall|paint|door|lock|gutter|furniture|assembl|light|fixture|fan|faucet|junk|haul|repair|fix|install|shelf|do you/i]
  ];
  const ask = (q, label) => {
    say(label, "me");
    setTimeout(() => (answers[q] || (() => say("Good question, and I don't want to guess. Send it with the quote form and a real person will answer.", "bot", [act("Open the quote form", toQuote, true)])))(), 350);
  };
  // The beaver head stays out of the way at first and shows up after a while or once the visitor has read part of the page
  let helperShown = false;
  const showHelper = () => {
    if (helperShown) return;
    if (document.querySelector("dialog[open]")) { setTimeout(showHelper, 3000); return; }   // never on top of the offer popup
    helperShown = true; helperBtn.classList.remove("is-away"); helperBtn.classList.add("show-label");
    setTimeout(() => helperBtn.classList.remove("show-label"), 5000);
  };
  setTimeout(showHelper, 25000);
  const onHelperScroll = () => {
    const h = document.documentElement.scrollHeight - innerHeight;
    if (h > 0 && scrollY / h > 0.6) { removeEventListener("scroll", onHelperScroll); showHelper(); }
  };
  addEventListener("scroll", onHelperScroll, { passive: true });
  const setHelper = open => {
    if (open) { helperShown = true; helperBtn.classList.remove("is-away"); }
    helper.hidden = !open; helperBtn.setAttribute("aria-expanded", String(open));
    if (open && !log.children.length) say("Hi, I'm Busy Beaver! Ask me about our services, prices, towns or the new customer deal.");
    if (open) document.getElementById("helper-input").focus(); else helperBtn.focus();
  };
  helperBtn.addEventListener("click", () => setHelper(helper.hidden));
  document.querySelectorAll("[data-open-helper]").forEach(a => a.addEventListener("click", e => { e.preventDefault(); setHelper(true); }));
  document.getElementById("helper-close").addEventListener("click", () => setHelper(false));
  document.getElementById("helper-chips").addEventListener("click", e => { const b = e.target.closest("[data-q]"); if (b) ask(b.dataset.q, b.textContent); });
  document.getElementById("helper-form").addEventListener("submit", e => {
    e.preventDefault();
    const input = document.getElementById("helper-input"); const text = input.value.trim(); if (!text) return;
    input.value = ""; const hit = keywords.find(([, re]) => re.test(text)); ask(hit ? hit[0] : null, text);
  });
  document.addEventListener("keydown", e => { if (e.key === "Escape" && !helper.hidden) setHelper(false); });

  // Scrolling reviews: pause button (hover and keyboard focus pause too, in CSS)
  const reviewsToggle = document.querySelector(".marquee-toggle");
  if (reviewsToggle) {
    reviewsToggle.addEventListener("click", () => {
      const paused = reviewsToggle.getAttribute("aria-pressed") !== "true";
      reviewsToggle.setAttribute("aria-pressed", paused);
      reviewsToggle.textContent = paused ? "Play scrolling reviews" : "Pause scrolling reviews";
      document.getElementById("reviews").classList.toggle("is-paused", paused);
    });
  }

  // Before/after viewer with click-to-zoom (only on pages with a gallery)
  const shots = [...document.querySelectorAll(".shot")];
  const lb = document.getElementById("lightbox");
  if (shots.length && lb) {
    const lbImg = lb.querySelector(".lb-stage img");
    const lbCap = document.getElementById("lightbox-caption");
    const lbCount = document.getElementById("lb-count");
    let current = 0;
    const unzoom = () => { lbImg.classList.remove("zoomed"); lbImg.style.transformOrigin = "50% 50%"; };
    const show = i => {
      current = (i + shots.length) % shots.length;
      const s = shots[current];
      unzoom(); lbImg.style.animation = "none"; void lbImg.offsetWidth; lbImg.style.animation = "";
      lbImg.src = s.dataset.full; lbImg.alt = s.querySelector("img").alt;
      lbCap.textContent = s.dataset.title;
      lbCount.textContent = `${current + 1} of ${shots.length} · Tap the photo to zoom`;
    };
    const setOrigin = e => {
      const r = lbImg.getBoundingClientRect();
      lbImg.style.transformOrigin = `${Math.min(100, Math.max(0, (e.clientX - r.left) / r.width * 100))}% ${Math.min(100, Math.max(0, (e.clientY - r.top) / r.height * 100))}%`;
    };
    lbImg.addEventListener("click", e => { e.stopPropagation(); if (lbImg.classList.contains("zoomed")) { unzoom(); return; } setOrigin(e); lbImg.classList.add("zoomed"); });
    lbImg.addEventListener("pointermove", e => { if (lbImg.classList.contains("zoomed") && e.pointerType === "mouse") setOrigin(e); });
    shots.forEach((s, i) => s.addEventListener("click", () => { show(i); lb.showModal(); }));
    lb.addEventListener("click", e => {
      const a = e.target.closest("[data-lb]")?.dataset.lb;
      if (a === "prev") show(current - 1); else if (a === "next") show(current + 1);
      else if (a === "close" || e.target === lb || e.target.classList.contains("lb-stage")) lb.close();
    });
    lb.addEventListener("keydown", e => { if (e.key === "ArrowLeft") show(current - 1); if (e.key === "ArrowRight") show(current + 1); });
    lb.addEventListener("close", () => { unzoom(); shots[current].focus(); });
  }

  // ZIP check: tells visitors if we serve them, then opens the quote form with the town filled in
  const zipForm = document.getElementById("zip-form");
  if (zipForm) {
    const zipMap = {};
    zipForm.dataset.zips.split(";").forEach(row => { const [town, list] = row.split(":"); list.split(",").forEach(z => zipMap[z] = town); });
    const result = document.getElementById("zip-result");
    const input = document.getElementById("zip-input");
    input.addEventListener("input", () => { input.value = input.value.replace(/\D/g, "").slice(0, 5); });
    const toForm = (town, zip) => setTimeout(() => goQuote(`?zip=${zip}` + (town ? `&city=${encodeURIComponent(town)}` : "")), 900);
    zipForm.addEventListener("submit", e => {
      e.preventDefault();
      const zip = input.value.trim();
      result.className = "zip-result";
      if (!/^\d{5}$/.test(zip)) { result.classList.add("bad"); result.textContent = "Enter a 5-digit ZIP code, like 40502."; input.focus(); return; }
      const town = zipMap[zip];
      if (town) { result.classList.add("ok"); result.textContent = `Good news! We work in ${town}. Taking you to the estimate form…`; toForm(town, zip); }
      else if (zip.startsWith("40")) { result.classList.add("maybe"); result.textContent = "You're close to our area. Send your request and we'll confirm your address."; toForm(null, zip); }
      else { result.classList.add("bad"); result.textContent = "That ZIP looks outside Central Kentucky. We work around Lexington, KY."; }
    });
  }

  // Quote form
  const form = document.getElementById("quote-form");
  if (form) {
  const fileInput = document.getElementById("q-photos");
  const thumbs = document.getElementById("thumbs");
  const drop = document.getElementById("drop");
  const status = document.getElementById("form-status");
  const MAX_FILES = 5, MAX_TOTAL = 8 * 1024 * 1024;   // Netlify Forms limit per request
  let photos = [];
  const photoErr = m => document.getElementById("e-photos").textContent = m;
  const addFiles = list => {
    photoErr("");
    for (const f of list) {
      if (!f.type.startsWith("image/")) { photoErr(`"${f.name}" isn't a photo. Add JPG, PNG or HEIC files.`); continue; }
      if (photos.length >= MAX_FILES) { photoErr("You can add up to 5 photos."); break; }
      if (photos.reduce((t, p) => t + p.size, 0) + f.size > MAX_TOTAL) { photoErr("Photos are over 8 MB in total. Remove one or send smaller photos."); break; }
      photos.push(f);
    }
    render(); fileInput.value = "";
  };
  const render = () => {
    thumbs.querySelectorAll("img").forEach(i => URL.revokeObjectURL(i.src));
    thumbs.innerHTML = "";
    photos.forEach((f, i) => {
      const li = document.createElement("li"), img = document.createElement("img"), rm = document.createElement("button");
      img.src = URL.createObjectURL(f); img.alt = f.name;
      rm.type = "button"; rm.setAttribute("aria-label", "Remove " + f.name); rm.innerHTML = '<svg aria-hidden="true"><use href="#i-x"/></svg>';
      rm.addEventListener("click", () => { photos.splice(i, 1); render(); fileInput.focus(); });
      li.append(img, rm); thumbs.append(li);
    });
  };
  fileInput.addEventListener("change", () => addFiles(fileInput.files));
  ["dragenter", "dragover"].forEach(t => drop.addEventListener(t, e => { e.preventDefault(); drop.classList.add("drag"); }));
  ["dragleave", "drop"].forEach(t => drop.addEventListener(t, e => { e.preventDefault(); drop.classList.remove("drag"); }));
  drop.addEventListener("drop", e => addFiles(e.dataTransfer.files));

  const rules = {
    name:  v => v.trim() ? "" : "Enter your name.",
    phone: v => v.replace(/\D/g, "").length >= 10 ? "" : "Enter a 10-digit phone number.",
    email: v => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.trim()) ? "" : "Enter an email like name@example.com.",
    job:   v => v.trim().length >= 10 ? "" : "Tell us a little about the job (a sentence is fine)."
  };
  const check = input => {
    const msg = rules[input.name](input.value);
    input.setAttribute("aria-invalid", msg ? "true" : "false");
    document.getElementById(input.getAttribute("aria-describedby").split(" ").pop()).textContent = msg;
    return !msg;
  };
  Object.keys(rules).forEach(n => {
    const el = form.elements[n];
    el.addEventListener("blur", () => { if (el.value) check(el); });
    el.addEventListener("input", () => { if (el.getAttribute("aria-invalid") === "true") check(el); });
  });
  let sending = false;   // ignores double clicks and repeated Enter while a request is in flight
  form.addEventListener("submit", async e => {
    e.preventDefault();
    if (sending) return;
    status.className = "form-status"; status.textContent = "";
    const bad = Object.keys(rules).map(n => form.elements[n]).filter(el => !check(el));
    if (bad.length) { bad[0].focus(); return; }
    if (!CONFIG.liveForm) { status.classList.add("bad"); status.textContent = "Preview only: the form starts sending once the site is live."; return; }
    const btn = form.querySelector('[type="submit"]');
    const data = new FormData(form); data.delete("photos"); photos.forEach(f => data.append("photos", f));
    sending = true; btn.disabled = true; btn.setAttribute("aria-busy", "true"); btn.textContent = "Sending…";
    const ctrl = new AbortController(), timer = setTimeout(() => ctrl.abort(), 60000);
    try {
      // Netlify records the submission and answers 200 with the thank-you page.
      // Anything else (404, 422, 5xx, network error, timeout) is a failure: nothing was saved.
      const res = await fetch("/thank-you", { method: "POST", body: data, signal: ctrl.signal });
      clearTimeout(timer);
      if (!res.ok) throw new Error("HTTP " + res.status);
      status.classList.add("ok"); status.textContent = "Got it! Taking you to the confirmation page…";
      // One-time flag: /thank-you only stays open (and Google Ads only counts it) right after a confirmed submission
      try { sessionStorage.setItem("bb-lead", String(Date.now())); } catch {}
      location.replace("/thank-you");
    } catch {
      clearTimeout(timer);
      // Nothing is cleared: the customer's answers and photos stay in the form for another try
      sending = false; btn.disabled = false; btn.removeAttribute("aria-busy"); btn.textContent = "Get My Free Estimate";
      status.classList.add("bad");
      status.textContent = "Your message didn't go through. Everything you typed is still here, so please try again. If it keeps happening, call or text us at (859) 800-5955.";
    }
  });

  }

/* Video cover: play on click, show the cover again when the video ends */
document.querySelectorAll(".video-card.has-cover").forEach((card) => {
  const v = card.querySelector("video"), b = card.querySelector(".video-cover");
  if (!v || !b) return;
  b.addEventListener("click", () => {
    card.classList.add("is-playing");
    v.controls = true;
    const p = v.play();
    if (p && p.catch) p.catch(() => {});
  });
  v.addEventListener("ended", () => {
    card.classList.remove("is-playing");
    v.controls = false;
    v.load(); // back to the poster
  });
});


/* Figures count up when they scroll into view; the final value is already in the HTML */
(() => {
  const nums = document.querySelectorAll(".stat-num[data-count]");
  if (!nums.length || !("IntersectionObserver" in window) || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const run = (el) => {
    const end = +el.dataset.count, pre = el.dataset.prefix || "", suf = el.dataset.suffix || "";
    const dur = 1400, t0 = performance.now();
    const step = (t) => {
      const k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3);
      el.textContent = pre + Math.round(end * e) + suf;
      if (k < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };
  const io = new IntersectionObserver((entries) => {
    entries.forEach((en) => { if (en.isIntersecting) { io.unobserve(en.target); run(en.target); } });
  }, { threshold: 0.5 });
  nums.forEach((el) => { el.textContent = (el.dataset.prefix || "") + "0" + (el.dataset.suffix || ""); io.observe(el); });
})();


/* Drag-to-compare: the range input over each card moves the divider */
document.querySelectorAll(".cmp").forEach((box) => {
  const r = box.querySelector(".cmp-range");
  if (!r) return;
  const set = () => box.style.setProperty("--pos", r.value + "%");
  r.addEventListener("input", set);
  set();
});

/* Lightbox swipe: left/right on touch screens moves between photos (skipped while zoomed) */
(() => {
  const lb = document.getElementById("lightbox");
  if (!lb) return;
  const stage = lb.querySelector(".lb-stage");
  let x0 = null, y0 = 0;
  stage.addEventListener("touchstart", (e) => {
    if (e.touches.length !== 1 || stage.querySelector("img.zoomed")) { x0 = null; return; }
    x0 = e.touches[0].clientX; y0 = e.touches[0].clientY;
  }, { passive: true });
  stage.addEventListener("touchend", (e) => {
    if (x0 === null) return;
    const dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0;
    x0 = null;
    if (Math.abs(dx) < 50 || Math.abs(dx) < Math.abs(dy) * 1.3) return;
    lb.querySelector(`[data-lb="${dx < 0 ? "next" : "prev"}"]`).click();
  }, { passive: true });
})();

/* About: approach cards open a modal (native dialog: Esc + focus trap), click outside closes, page scroll locked */
(() => {
  const btns = document.querySelectorAll("[data-modal]");
  if (!btns.length) return;
  const html = document.documentElement;
  btns.forEach((b) => {
    const dlg = document.getElementById(b.dataset.modal);
    if (!dlg) return;
    b.addEventListener("click", () => { dlg.showModal(); html.classList.add("modal-open"); dlg.querySelector("[data-modal-close]").focus(); });
    dlg.addEventListener("click", (e) => {
      if (e.target === dlg) {
        const r = dlg.getBoundingClientRect();
        const inside = e.clientX >= r.left && e.clientX <= r.right && e.clientY >= r.top && e.clientY <= r.bottom;
        if (!inside) dlg.close();
      }
      if (e.target.closest("[data-modal-close]")) dlg.close();
    });
    dlg.addEventListener("close", () => { html.classList.remove("modal-open"); b.focus(); });
  });
})();

/* Scroll entrance for .rv blocks (About page) */
(() => {
  const els = document.querySelectorAll(".rv, .about-cards");
  if (!els.length || !("IntersectionObserver" in window) || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  document.documentElement.classList.add("rv-on");
  const io = new IntersectionObserver((entries) => {
    entries.forEach((en) => { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
  }, { rootMargin: "0px 0px -8% 0px", threshold: 0.12 });
  els.forEach((el) => io.observe(el));
  // A fast jump (anchor, End key) can skip blocks; show anything already scrolled past
  addEventListener("scroll", () => els.forEach((el) => { if (!el.classList.contains("in") && el.getBoundingClientRect().top < innerHeight) { el.classList.add("in"); io.unobserve(el); } }), { passive: true });
})();
