{
  const nav = document.getElementById("nav"), menu = document.getElementById("menu");
  menu && menu.addEventListener("click", () => { const o = nav.classList.toggle("open"); menu.setAttribute("aria-expanded", o); });
  // years in business, counted from August 2023
  const now = new Date(), yrs = Math.max(1, Math.floor(((now.getFullYear() - 2023) * 12 + now.getMonth() - 7) / 12));
  document.querySelectorAll("[data-years]").forEach(e => e.textContent = yrs);
  // metric numbers count up from 0 when they scroll into view
  const nums = document.querySelectorAll("[data-count]");
  const run = e => {
    const end = +(e.dataset.years !== undefined ? e.textContent : e.dataset.count), t0 = performance.now(), dur = 1600;
    const tick = t => { const k = Math.min(1, (t - t0) / dur), v = Math.round(end * (1 - Math.pow(1 - k, 3)));
      e.textContent = v.toLocaleString("en-NG"); if (k < 1) requestAnimationFrame(tick); };
    e.textContent = "0"; requestAnimationFrame(tick);
  };
  if (nums.length && "IntersectionObserver" in window && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
    const io = new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) { io.unobserve(x.target); run(x.target); } }), { threshold: .5 });
    nums.forEach(e => io.observe(e));
  }
  const y = document.getElementById("yr"); if (y) y.textContent = now.getFullYear();
  // request-an-invoice toggle on plan pages
  document.querySelectorAll("[data-inv]").forEach(b => b.addEventListener("click", () => {
    const f = document.querySelector(".inv"); f.classList.toggle("on"); if (f.classList.contains("on")) f.querySelector("input[type=email]").focus();
  }));
  // tell Meta about leads and purchase clicks
  document.querySelectorAll("form[data-netlify]").forEach(f => f.addEventListener("submit", () => window.fbq && fbq("track", "Lead")));
  // "How to pay" panel on plan pages (also counts as a checkout start for Meta)
  document.querySelectorAll("[data-pay]").forEach(b => b.addEventListener("click", () => {
    const p = document.getElementById("pay"); p.classList.toggle("on");
    if (p.classList.contains("on")) { p.scrollIntoView({ behavior: "smooth", block: "nearest" }); window.fbq && fbq("track", "InitiateCheckout"); }
  }));
  if (location.hash === "#pay") { const p = document.getElementById("pay"); p && p.classList.add("on"); }
  // copy account numbers
  document.querySelectorAll("[data-copy]").forEach(b => b.addEventListener("click", async () => {
    const t = b.dataset.copy;
    try { await navigator.clipboard.writeText(t); }
    catch { const x = document.createElement("textarea"); x.value = t; document.body.append(x); x.select(); document.execCommand("copy"); x.remove(); }
    b.textContent = "Copied"; setTimeout(() => b.textContent = "Copy", 1800);
  }));
}
