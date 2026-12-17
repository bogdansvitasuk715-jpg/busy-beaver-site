/* Busy Beaver: three-step estimate request (/request-estimate).
   Posts to the Netlify form "estimate" and only moves to /thank-you after Netlify confirms it. */
(() => {
  const form = document.getElementById("est-form");
  if (!form) return;

  const $ = id => document.getElementById(id);
  const steps = [...form.querySelectorAll(".est-step")];
  const tiles = [...form.querySelectorAll(".est-tile input")];
  const nextBtn = $("est-next"), backBtn = $("est-back"), submitBtn = $("est-submit");
  const status = $("est-status");
  const KEY = "bb-estimate";
  const reduceMotion = matchMedia("(prefers-reduced-motion: reduce)").matches;
  let step = 1, sending = false;

  // ---------- saved progress (text only, this tab only) ----------
  const store = {
    get() { try { return JSON.parse(sessionStorage.getItem(KEY)) || {}; } catch { return {}; } },
    set(v) { try { sessionStorage.setItem(KEY, JSON.stringify(v)); } catch {} },
    clear() { try { sessionStorage.removeItem(KEY); } catch {} }
  };
  const textFields = ["street", "unit", "city", "state", "zip", "details", "name", "phone", "email"];
  const save = () => {
    const v = { services: tiles.filter(t => t.checked).map(t => t.dataset.key), offer: $("f-offer").value };
    textFields.forEach(n => v[n] = form.elements[n].value);
    store.set(v);
  };

  // ---------- service tiles ----------
  // Service-page slugs (and older links) mapped to tiles
  const ALIAS = {
    "tv-mounting": "tv-mounting", "furniture-assembly": "furniture-assembly",
    "drywall-repair": "drywall-painting", "painting": "drywall-painting", "drywall-painting": "drywall-painting",
    "doors-and-locks": "door-repair", "door-repair": "door-repair", "shelving": "shelving",
    "general-repairs": "general-repairs", "lights-and-fixtures": "general-repairs", "gutter-cleaning": "general-repairs",
    "junk-removal": "other", "faucets-and-toilets": "general-repairs", "garage-doors": "door-repair", "property-maintenance": "property-maintenance", "standard-tv-mounting": "tv-mounting", "fireplace-tv-mounting": "tv-mounting", "shelf-installation": "shelving", "other": "other"
  };
  const SERVICE_NAMES = { "lights-and-fixtures": "Lights & fixtures", "gutter-cleaning": "Gutter cleaning", "junk-removal": "Junk removal", "faucets-and-toilets": "Faucets & toilets", "garage-doors": "Garage doors" };
  // One tile per request ("Other / Multiple Jobs" covers several); picking a tile moves on to step 2
  const selectTile = key => { const t = tiles.find(x => x.dataset.key === key); if (t) tiles.forEach(x => x.checked = x === t); };
  tiles.forEach(t => t.addEventListener("change", () => {
    tiles.forEach(x => x.checked = x === t);   // tapping the tile already chosen keeps it chosen
    $("e-services").textContent = "";
    save();
    if (step === 1) setTimeout(() => show(2, true), 150);   // short beat so the yellow check is seen
  }));

  // ---------- restore + URL parameters ----------
  const saved = store.get();
  textFields.forEach(n => { if (saved[n]) form.elements[n].value = saved[n]; });
  if (saved.services && saved.services.length) selectTile(saved.services[0]);
  const params = new URLSearchParams(location.search);
  const from = (params.get("service") || "").toLowerCase().replace(/[^a-z-]/g, "");
  if (from && ALIAS[from]) {
    selectTile(ALIAS[from]);
    $("f-page").value = `Request estimate page (from ${from})`;
    if (SERVICE_NAMES[from] && !form.elements.details.value) form.elements.details.value = SERVICE_NAMES[from] + ": ";
  }
  const city = (params.get("city") || "").replace(/[^A-Za-z .'-]/g, "").slice(0, 40);
  if (city && !form.elements.city.value) form.elements.city.value = city;
  const zip = (params.get("zip") || "").replace(/\D/g, "").slice(0, 5);
  if (zip && !form.elements.zip.value) form.elements.zip.value = zip;

  // New-customer offer claimed in the site popup
  const offerBox = $("est-offer");
  const setOffer = on => { $("f-offer").value = on ? "$50 off first job (new customer)" : ""; offerBox.hidden = !on; save(); };
  if (params.get("offer") === "1" || saved.offer) setOffer(true);
  $("est-offer-remove").addEventListener("click", () => setOffer(false));

  // Optional fields behind links; open them if they already hold a value
  form.querySelectorAll("[data-reveal]").forEach(btn => {
    const box = $(btn.dataset.reveal);
    const open = focus => { box.hidden = false; btn.hidden = true; btn.setAttribute("aria-expanded", "true"); if (focus) box.querySelector("input").focus(); };
    btn.addEventListener("click", () => open(true));
    if (box.querySelector("input").value) open(false);
  });

  // ---------- validation ----------
  const digits = v => v.replace(/\D/g, "");
  const phoneDigits = v => { const d = digits(v); return d.length === 11 && d[0] === "1" ? d.slice(1) : d; };
  const rules = {
    street: v => v.trim().length >= 3 ? "" : "Enter the street address.",
    city: v => v.trim() ? "" : "Enter the city.",
    zip: v => /^\d{5}(-?\d{4})?$/.test(v.trim()) ? "" : "Enter a 5-digit ZIP code.",
    name: v => v.trim().length >= 2 ? "" : "Enter your name.",
    phone: v => phoneDigits(v).length === 10 ? "" : "Enter a 10-digit phone number.",
    email: v => !v.trim() || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.trim()) ? "" : "Check the email address, or leave it blank."
  };
  const check = el => {
    const msg = rules[el.name](el.value);
    el.setAttribute("aria-invalid", msg ? "true" : "false");
    $("e-" + el.name).textContent = msg;
    return !msg;
  };
  Object.keys(rules).forEach(n => {
    const el = form.elements[n];
    el.addEventListener("blur", () => { if (el.value) check(el); });
    el.addEventListener("input", () => { if (el.getAttribute("aria-invalid") === "true") check(el); save(); });
  });
  ["unit", "state", "details"].forEach(n => form.elements[n].addEventListener("input", save));

  // Friendly US phone format, applied when the field is left (typing and pasting stay free)
  const phone = form.elements.phone;
  phone.addEventListener("blur", () => {
    const d = phoneDigits(phone.value);
    if (d.length === 10) phone.value = `(${d.slice(0, 3)}) ${d.slice(3, 6)}-${d.slice(6)}`;
    save();
  });

  const validate = n => {
    if (n === 1) {
      const ok = tiles.some(t => t.checked);
      $("e-services").textContent = ok ? "" : "Choose at least one service.";
      if (!ok) tiles[0].focus();
      return ok;
    }
    const names = n === 2 ? ["street", "city", "zip"] : ["name", "phone", "email"];
    const bad = names.map(x => form.elements[x]).filter(el => !check(el));
    if (bad.length) bad[0].focus();
    return !bad.length;
  };

  // ---------- photos ----------
  const MAX_FILES = 5;
  const MAX_TOTAL = 7.5 * 1024 * 1024;   // Netlify accepts up to 8 MB per submission, text included
  const MAX_SIDE = 1800;                  // photos are resized in the browser before upload
  let photos = [];                        // { blob, name, url }
  const thumbs = $("est-thumbs");
  const photoErr = m => $("e-photos").textContent = m;
  const total = () => photos.reduce((t, p) => t + p.blob.size, 0);

  const shrink = async file => {
    try {
      const bmp = await createImageBitmap(file, { imageOrientation: "from-image" });
      const scale = Math.min(1, MAX_SIDE / Math.max(bmp.width, bmp.height));
      const c = document.createElement("canvas");
      c.width = Math.round(bmp.width * scale); c.height = Math.round(bmp.height * scale);
      c.getContext("2d").drawImage(bmp, 0, 0, c.width, c.height);
      bmp.close && bmp.close();
      const blob = await new Promise(r => c.toBlob(r, "image/jpeg", 0.82));
      if (blob && blob.size < file.size) return { blob, name: file.name.replace(/\.[^.]+$/, "") + ".jpg" };
    } catch { /* format the browser can't draw (some HEIC): send the original */ }
    return { blob: file, name: file.name };
  };

  const renderThumbs = () => {
    thumbs.innerHTML = "";
    photos.forEach((p, i) => {
      const li = document.createElement("li"), img = document.createElement("img"), rm = document.createElement("button");
      img.src = p.url; img.alt = `Photo ${i + 1}`;
      rm.type = "button"; rm.className = "est-thumb-rm"; rm.setAttribute("aria-label", `Remove photo ${i + 1}`);
      rm.innerHTML = '<svg aria-hidden="true"><use href="#i-x"/></svg>';
      rm.addEventListener("click", () => {
        URL.revokeObjectURL(p.url); photos.splice(i, 1); photoErr(""); renderThumbs();
        (thumbs.querySelector(".est-thumb-rm") || $("f-upload")).focus();
      });
      li.append(img, rm); thumbs.append(li);
    });
  };

  const addFiles = async (list, input) => {
    photoErr("");
    const files = [...list];
    input.value = "";
    for (const f of files) {
      if (photos.length >= MAX_FILES) { photoErr(`You can add up to ${MAX_FILES} photos.`); break; }
      if (f.type && !f.type.startsWith("image/")) { photoErr(`"${f.name}" isn't a photo. Add JPG, PNG or HEIC images.`); continue; }
      const p = await shrink(f);
      if (total() + p.blob.size > MAX_TOTAL) {
        photoErr(`"${f.name}" is too large to send with the others (8 MB total). Remove a photo or choose a smaller one.`);
        continue;
      }
      p.url = URL.createObjectURL(p.blob);
      photos.push(p);
    }
    renderThumbs();
  };
  ["f-camera", "f-upload"].forEach(id => { const el = $(id); el.addEventListener("change", () => addFiles(el.files, el)); });

  // ---------- summary ----------
  const fullAddress = () => {
    const f = form.elements;
    const line1 = [f.street.value.trim(), f.unit.value.trim()].filter(Boolean).join(", ");
    const line2 = [f.city.value.trim(), [f.state.value, f.zip.value.trim()].filter(Boolean).join(" ")].filter(Boolean).join(", ");
    return [line1, line2].filter(Boolean).join(", ");
  };
  const selected = () => tiles.filter(t => t.checked).map(t => t.value);
  const fillSummary = () => {
    $("s-services").textContent = selected().join(", ");
    $("s-address").textContent = fullAddress();
    $("s-photos-row").hidden = !photos.length;
    $("s-photos").textContent = photos.length === 1 ? "1 photo attached" : `${photos.length} photos attached`;
  };

  // ---------- step navigation ----------
  const show = (n, push) => {
    step = n;
    steps.forEach(s => s.hidden = Number(s.dataset.step) !== n);
    $("est-step-no").textContent = `Step ${n} of 3`;
    $("est-step-name").textContent = steps[n - 1].dataset.name;
    form.querySelectorAll(".est-bar li").forEach((li, i) => li.classList.toggle("on", i < n));
    backBtn.hidden = n === 1;
    nextBtn.hidden = n !== 2;
    form.querySelector(".est-actions").hidden = n === 1;
    submitBtn.hidden = n !== 3;
    $("est-note").hidden = n !== 3;
    status.textContent = "";
    if (n === 3) fillSummary();
    if (push) history.pushState({ estStep: n }, "", location.pathname + location.search);
    form.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "start" });
    steps[n - 1].querySelector("h1").focus({ preventScroll: true });
  };
  nextBtn.addEventListener("click", () => { if (validate(step)) { save(); show(step + 1, true); } });
  backBtn.addEventListener("click", () => { show(step - 1, false); history.replaceState({ estStep: step }, "", location.pathname + location.search); });
  form.querySelectorAll("[data-goto]").forEach(b => b.addEventListener("click", () => show(Number(b.dataset.goto), true)));
  window.addEventListener("popstate", e => show((e.state && e.state.estStep) || 1, false));
  history.replaceState({ estStep: 1 }, "", location.pathname + location.search);

  // Enter in a text field moves forward instead of submitting early
  form.addEventListener("keydown", e => {
    if (e.key === "Enter" && e.target.tagName === "INPUT" && step < 3) { e.preventDefault(); nextBtn.click(); }
  });

  // ---------- submit ----------
  form.addEventListener("submit", async e => {
    e.preventDefault();
    if (sending) return;
    for (const n of [1, 2]) if (!validate(n)) { show(n, true); return; }
    if (!validate(3)) return;

    $("f-services").value = selected().join(", ");
    $("f-address").value = fullAddress();
    phone.dispatchEvent(new Event("blur"));
    const data = new FormData(form);
    for (let i = 1; i <= 5; i++) data.delete("photo" + i);
    photos.forEach((p, i) => data.append("photo" + (i + 1), p.blob, p.name));

    sending = true;
    submitBtn.disabled = true; backBtn.disabled = true;
    submitBtn.setAttribute("aria-busy", "true");
    submitBtn.textContent = photos.length ? "Sending your request and photos…" : "Sending your request…";
    status.className = "est-status"; status.textContent = "";
    // Give up after 60 s so a stalled upload doesn't leave the button spinning forever
    const ctrl = new AbortController(), timer = setTimeout(() => ctrl.abort(), 60000);
    try {
      // Netlify records the submission and answers 200 with the thank-you page.
      // Anything else (404, 422, 5xx, network error, timeout) is a failure: nothing was saved.
      const res = await fetch("/thank-you", { method: "POST", body: data, signal: ctrl.signal });
      clearTimeout(timer);
      if (!res.ok) throw new Error("HTTP " + res.status);
      store.clear();
      // One-time flag: /thank-you only stays open (and Google Ads only counts it) right after a confirmed submission
      try { sessionStorage.setItem("bb-lead", String(Date.now())); } catch {}
      location.replace("/thank-you");
    } catch (err) {
      clearTimeout(timer);
      sending = false;
      submitBtn.disabled = false; backBtn.disabled = false;
      submitBtn.removeAttribute("aria-busy");
      submitBtn.textContent = "Request My Free Estimate";
      status.className = "est-status bad";
      status.textContent = "Your request didn't go through. Your answers are still here, so please try again. If it keeps happening, call or text us at (859) 800-5955.";
    }
  });
})();
