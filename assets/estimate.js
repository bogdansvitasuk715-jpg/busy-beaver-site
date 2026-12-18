/* Busy Beaver: one-step estimate request (/request-estimate).
   Posts to the Netlify form "estimate" and only moves to /thank-you after Netlify confirms it. */
(() => {
  const form = document.getElementById("est-form");
  if (!form) return;

  const $ = id => document.getElementById(id);
  const submitBtn = $("est-submit");
  const status = $("est-status");
  const KEY = "bb-estimate";
  let sending = false;

  // ---------- saved answers (text only, this tab only) ----------
  const store = {
    get() { try { return JSON.parse(sessionStorage.getItem(KEY)) || {}; } catch { return {}; } },
    set(v) { try { sessionStorage.setItem(KEY, JSON.stringify(v)); } catch {} },
    clear() { try { sessionStorage.removeItem(KEY); } catch {} }
  };
  const textFields = ["first_name", "last_name", "phone", "address", "email"];
  const save = () => {
    const v = { offer: $("f-offer").value };
    textFields.forEach(n => v[n] = form.elements[n].value);
    store.set(v);
  };

  // ---------- service from the link (?service=...) ----------
  const SERVICE_NAMES = {
    "tv-mounting": "TV Mounting", "standard-tv-mounting": "TV Mounting", "fireplace-tv-mounting": "TV Mounting",
    "furniture-assembly": "Furniture Assembly",
    "drywall-repair": "Drywall Repair", "painting": "Painting", "drywall-painting": "Drywall & Painting",
    "doors-and-locks": "Doors & Locks", "door-repair": "Door Repair", "garage-doors": "Garage Doors",
    "shelving": "Shelving & Wall Hanging", "shelf-installation": "Shelf Installation",
    "general-repairs": "General Home Repairs", "lights-and-fixtures": "Lights & Fixtures",
    "faucets-and-toilets": "Faucets & Toilets", "gutter-cleaning": "Gutter Cleaning", "junk-removal": "Junk Removal",
    "property-maintenance": "Property Maintenance", "other": "Other / Multiple Jobs"
  };
  const params = new URLSearchParams(location.search);
  const from = (params.get("service") || "").toLowerCase().replace(/[^a-z-]/g, "");
  if (from && SERVICE_NAMES[from]) {
    $("f-services").value = SERVICE_NAMES[from];
    $("f-page").value = `Request estimate page (from ${from})`;
    if (from !== "other") { $("est-for-name").textContent = SERVICE_NAMES[from]; $("est-for").hidden = false; }
  }

  // ---------- restore ----------
  const saved = store.get();
  textFields.forEach(n => { if (saved[n]) form.elements[n].value = saved[n]; });
  // Town or ZIP from the ZIP checker start the address
  const city = (params.get("city") || "").replace(/[^A-Za-z .'-]/g, "").slice(0, 40);
  const zip = (params.get("zip") || "").replace(/\D/g, "").slice(0, 5);
  if (!form.elements.address.value && (city || zip)) form.elements.address.value = [city && city + ", KY", zip].filter(Boolean).join(" ");

  // New-customer offer claimed in the site popup
  const offerBox = $("est-offer");
  const setOffer = on => { $("f-offer").value = on ? "$50 off first job (new customer)" : ""; offerBox.hidden = !on; save(); };
  if (params.get("offer") === "1" || saved.offer) setOffer(true);
  $("est-offer-remove").addEventListener("click", () => setOffer(false));

  // ---------- validation ----------
  const digits = v => v.replace(/\D/g, "");
  const phoneDigits = v => { const d = digits(v); return d.length === 11 && d[0] === "1" ? d.slice(1) : d; };
  const rules = {
    first_name: v => v.trim() ? "" : "Enter your first name.",
    last_name: v => v.trim() ? "" : "Enter your last name.",
    phone: v => phoneDigits(v).length === 10 ? "" : "Enter a 10-digit phone number.",
    address: v => v.trim().length >= 5 ? "" : "Enter the address where you need the work done.",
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

  // Friendly US phone format, applied when the field is left (typing and pasting stay free)
  const phone = form.elements.phone;
  phone.addEventListener("blur", () => {
    const d = phoneDigits(phone.value);
    if (d.length === 10) phone.value = `(${d.slice(0, 3)}) ${d.slice(3, 6)}-${d.slice(6)}`;
    save();
  });

  // ---------- submit ----------
  form.addEventListener("submit", async e => {
    e.preventDefault();
    if (sending) return;
    const bad = Object.keys(rules).map(n => form.elements[n]).filter(el => !check(el));
    if (bad.length) { bad[0].focus(); return; }

    phone.dispatchEvent(new Event("blur"));
    $("f-name").value = `${form.elements.first_name.value.trim()} ${form.elements.last_name.value.trim()}`;
    const data = new URLSearchParams(new FormData(form));

    sending = true;
    submitBtn.disabled = true;
    submitBtn.setAttribute("aria-busy", "true");
    submitBtn.textContent = "Sending your request…";
    status.className = "est-status"; status.textContent = "";
    // Give up after 30 s so a stalled request doesn't leave the button spinning forever
    const ctrl = new AbortController(), timer = setTimeout(() => ctrl.abort(), 30000);
    try {
      // Netlify records the submission and answers 200 with the thank-you page.
      // Anything else (404, 422, 5xx, network error, timeout) is a failure: nothing was saved.
      const res = await fetch("/thank-you", {
        method: "POST", body: data, signal: ctrl.signal,
        headers: { "Content-Type": "application/x-www-form-urlencoded" }
      });
      clearTimeout(timer);
      if (!res.ok) throw new Error("HTTP " + res.status);
      store.clear();
      // One-time flag: /thank-you only stays open (and Google Ads only counts it) right after a confirmed submission
      try { sessionStorage.setItem("bb-lead", String(Date.now())); } catch {}
      location.replace("/thank-you");
    } catch (err) {
      clearTimeout(timer);
      sending = false;
      submitBtn.disabled = false;
      submitBtn.removeAttribute("aria-busy");
      submitBtn.textContent = "Get My Free Estimate";
      status.className = "est-status bad";
      status.textContent = "Your request didn't go through. Your answers are still here, so please try again. If it keeps happening, call or text us at (859) 800-5955.";
    }
  });
})();
