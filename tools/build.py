import html, json, re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from subscribe_page import subscribe_html, SUB_PLANS
from terms_page import terms_html
from urllib.parse import quote
E = html.escape
WA = "https://wa.me/2348131381592"
PORTAL = "https://portal.ilusanmifarms.com"
ACCTS = {
  "palm":  ("Oil palm & self management plots", "ZIONSTONES HOMESPHERE PROPERTIES LTD", "2008023330", "FCMB"),
  "cocoa": ("Cocoa plots", "ILUSANMI FARMS & AGRO-ALLIED LTD", "0040229735", "Premium Trust Bank"),
  "docs":  ("Documentation fees (all plans)", "ZIONSTONES Media", "4131086253", "Ecobank"),
}
PAY_FOR = {"oil-palm-farm": ["palm","docs"], "cocoa-farm": ["cocoa","docs"], "self-management": ["palm","docs"]}
PIXEL = "2572131429952381"

PLANS = [
  dict(slug="oil-palm-farm", name="Oil Palm Farm", img="palm-fruits.jpg", alt="Ripe oil palm fruits", flagship=True, price="850,000",
       short="Our flagship plan. You own the land, and our team plants, manages and harvests oil palm on it for you. No farming experience needed.",
       facts=[("Plot size","464 sqm"),("Documentation fee","₦100,000/plot"),("Profit sharing","55% owner / 45% management"),("Profit maturity","Begins from Year 5"),("Farm duration","25 harvest years + continued land appreciation")],
       body="""<p>When you buy a 464 sqm plot from us at ₦850,000, you gain the benefits of a fully managed oil palm farm. After completing your payment (including a ₦100,000 per plot documentation fee), you’ll receive your invoice, receipt, and land sale agreement.</p><p>From there, we take care of everything: land clearing, cultivation, maintenance, harvesting, and sales, while you relax and watch your investment grow.</p><p>This plan is ideal for clients and owners who may not have the time or expertise to manage their own farmland. Managing just one or two plots independently can be costly and inefficient; however, through our shared management system, we leverage economies of scale across several farmlands to reduce costs and maximise profitability for every owner.</p><p>Your oil palm trees begin to yield in the fourth year, reaching full maturity by year five, when you start receiving annual profits. Returns are distributed transparently, with 55% allocated to you (the owner) and 45% retained by us for management and operational expenses.</p><p>Each hectare (approximately 2.5 acres) is expected to produce around 4 metric tons of red palm oil per year, generating steady income for up to 25 years of harvest. After this period, the farm estate transitions into a residential estate, and you’re free to develop, sell, or retain your land as you wish. By that time, we project the land’s value could have appreciated by over 1000%.</p><p>Early withdrawals and refunds are not permitted (since funds are committed to active farm operations and management costs); owners may transfer their plots or allocations to other interested buyers at the prevailing market rate.</p>"""),
  dict(slug="cocoa-farm", name="Cocoa Farm", img="cocoa-pods.jpg", alt="Ripe cocoa pods on the tree", flagship=True, price="750,000",
       short="Own a cocoa farm without working it yourself. We plant, tend and harvest cocoa on your plot under a long-term management agreement. First harvest in Year 4.",
       facts=[("Plot size","464 sqm"),("Documentation fee","₦150,000/plot"),("Profit sharing","60% owner / 40% management"),("Profit maturity","Begins from Year 4"),("Farm duration","30 years + continued land appreciation")],
       body="""<p>When you buy a 464 sqm plot from us at ₦750,000 (plus a ₦150,000 per plot documentation fee), you own a fully managed cocoa farm. Our cocoa is a hybrid, high-yield TC series variety certified by the Cocoa Research Institute of Nigeria (CRIN).</p><p>Our team prepares the soil, plants, maintains, harvests and sells the produce for you. You receive your invoice, receipt, land sale agreement, letter of allocation, survey sketch and deed of assignment.</p><p>The first harvest comes in year 4. The plan runs 30 years: 4 years of establishment, then 26 harvest years. At every harvest the profit is shared 60% to you and 40% to Ilúsanmí Farms, covering operations, labour and long-term maintenance.</p><p>You can pay in instalments for up to 3 months. Refunds aren’t possible once work on your plot begins, but you can transfer your plot to another buyer at the prevailing price.</p>"""),
  dict(slug="self-management", name="Self Management", img="plan-self.jpg", alt="Woman planting seedlings", price="450,000",
       short="Own Land. Manage Your Farm. Harvest Directly.",
       facts=[("Plot size","464 sqm"),("Documentation fee","₦100,000/plot"),("Management","Fully handled by the investor"),("Goal","Own land that appreciates while you decide how to farm it")],
       body="""<p>The Self-Management Method empowers you to be in full control of your farmland. After purchasing a 464 sqm plot for ₦450,000 (plus a ₦100,000 documentation fee per plot), you are responsible for clearing, cultivating, harvesting, and selling the products yourself.</p><p>This approach is ideal for owners who want hands-on involvement and prefer to directly manage their farmland, while still benefiting from the land’s passive income potential during the ‘incubation period’ before property appreciation.</p>"""),
  dict(slug="lease-package", name="Lease Package", img="plan-lease.jpg", alt="Aerial view of farmland", price="",
       short="The Lease Package is designed for owners who have the time and expertise to manage their own farmland but require land for a fixed, short-term period.",
       facts=[("Lease duration","5 years (minimum & maximum)"),("Rate","₦20,000 per acre per annum"),("Management","Handled entirely by the lessee"),("Goal","Short-term cultivation and income generation")],
       body="""<p>We offer acres of fertile land for lease at ₦20,000 per acre (2,787 sqm) per year, with a minimum and maximum lease period of 5 years. This plan provides a cost-effective way to access productive farmland without long-term commitment, allowing owners to maximise returns within a single growth cycle.</p>"""),
  dict(slug="ttl-package", name="TTL Package", img="plan-ttl.jpg", alt="Group of friends", price="",
       short="The ILUSANMI TTL (Thrift-to-Land) Scheme offers a simple, structured path to land ownership through collective effort and disciplined thrift. It’s designed for owners who want to own land without paying the full amount upfront.",
       facts=[],
       body="""<h3>How it works</h3><ol><li><b>Group formation.</b> Ten individuals come together to form a thrift group.</li><li><b>Initial payment.</b> Each member contributes 10% of the total land cost: ₦45,000 for Self Management, or ₦85,000 for Oil Palm Farm.</li><li><b>Monthly contributions.</b> Members continue to contribute monthly over the next ten months. Contributions follow a thrift pattern, directly funding the purchase of a plot in the name of one beneficiary per month, selected by ballot.</li><li><b>Provisional receipt.</b> The land is purchased in the beneficiary’s name, and they receive an invoice and provisional receipt, confirming their stake in the land.</li><li><b>Protection from price hikes.</b> Your investment is shielded from market fluctuations, ensuring no additional costs or upward price reviews during the cycle.</li><li><b>End of cycle.</b> At the end of the ten-month cycle, all members who have completed their contributions become landowners, receiving permanent receipts and land documents (after documentation fees), solidifying their ownership.</li></ol>"""),
  dict(slug="student-plan", name="Student Plan", img="plan-student.jpg", alt="Two students in a greenhouse", price="",
       short="The Student Plan is designed to encourage students in higher institutions to secure land as a meaningful investment or even a convocation gift. It offers affordable payment plans tailored for students at different stages of their studies.",
       facts=[], body="""<p>The Student Plan is designed to encourage students in higher institutions to secure land as a meaningful investment or even a convocation gift. It offers affordable payment plans tailored for students at different stages of their studies.</p><p>Chat with us on WhatsApp to get the payment plan that fits your year of study.</p>"""),
]

FAQ = [
 ("Where is the farm?","At Orile Oko, near Isara-Remo, in Remo North LGA, Ogun State."),
 ("What do you grow?","Oil palm and cocoa. Our cocoa is a hybrid, high-yield TC series variety certified by the Cocoa Research Institute of Nigeria (CRIN)."),
 ("What plans do you offer?","Oil Palm Farm and Cocoa Farm, where we manage your plot for you, and Self Management, where you own the land and farm it yourself. We also offer a Lease Package, TTL Package and Student Plan."),
 ("How much does a plot cost?","All plots are 464 sqm. Oil Palm Farm: ₦850,000 + ₦100,000 documentation fee (₦950,000 total). Cocoa Farm: ₦750,000 + ₦150,000 documentation fee (₦900,000 total). Self Management: ₦450,000 + ₦100,000 documentation fee (₦550,000 total). Fees are subject to periodic review."),
 ("Are there other or recurring charges?","No. The one-time documentation fee is the only extra payment. It covers documentation, survey sketch, royalties, security and allocation. Development levies apply only if the farmland is later converted to a residential estate."),
 ("How do I pay?","By bank transfer. Oil palm and self management plots: FCMB 2008023330 (Zionstones Homesphere Properties Ltd). Cocoa plots: Premium Trust Bank 0040229735 (Ilusanmi Farms & Agro-Allied Ltd). Documentation fees: Ecobank 4131086253 (Zionstones Media). Send your transfer receipt on WhatsApp and we’ll issue your invoice and receipt."),
 ("Can I pay in instalments?","Yes, for up to 3 months."),
 ("Where can I see my plots, payments and documents?","In your client portal at portal.ilusanmifarms.com. Log in with the email you gave us; no password needed."),
 ("How does a managed plan work?","After payment, our team prepares the soil, plants, maintains, harvests and sells the produce for you. At every harvest the profit is shared: oil palm 55% to you and 45% to Ilúsanmí Farms; cocoa 60% to you and 40% to Ilúsanmí Farms, covering operations, labour and long-term maintenance."),
 ("When is the first harvest?","Oil palm: full production from year 5, with harvests continuing for about 25 years. Cocoa: the first harvest is in year 4. The whole plan runs 30 years: 4 years of establishment, then 26 harvest years."),
 ("What is Self Management?","You own the land and arrange the clearing, planting, harvesting and sale of your produce yourself."),
 ("What documents do I get?","Receipt(s), invoice(s), a land sale agreement, letter of allocation, survey sketch and a deed of assignment."),
 ("Can I visit my land?","Yes, at any time. Just let us know in advance."),
 ("What is the refund policy?","Your payment goes straight into preparing and planting your plot, so refunds aren’t possible once work begins. You can transfer your plot to another buyer at the prevailing price."),
 ("What happens to the land after the harvest years?","The land is yours. You are free to develop it, sell it or keep it."),
 ("Who is behind Ilúsanmí Farms?","Aare Evang. (Dr) Kolade Segun-Okeowo (KSO), Chairman of Ilúsanmí Farms & Agro Allied Ltd and MD/CEO of Zionstones Homesphere Properties Ltd. He initiated the 44-acre Zionstones Film Village behind Redemption Camp, Simawa, is a traditional Chief of Simawa Kingdom (the Aare Asoludero of Simawa), and is Executive Director of Goldmind Schools."),
 ("How do I reach you?","WhatsApp or call 0813 138 1592 or 0803 933 4463. Email ilusanmifarms@gmail.com or info@ilusanmifarms.com. Office: Ilúsanmí Farms Project Office, Suite 2, The New Abba Father Complex, Redemption City, KM 46 Lagos–Ibadan Expressway, Ogun State."),
]

GALLERY = [("farm-clearing.jpg","Land clearing at the farm"),("farm-seedling-1.jpg","Young oil palm seedling"),("farm-tractor-2.jpg","Tractor on cleared land"),
           ("farm-site-visit.jpg","Site visit at the farm"),("farm-ploughing.jpg","Ploughing the field"),("farm-seedling-2.jpg","Oil palm seedling in the field"),
           ("farm-planted-field.jpg","Newly planted field"),("farm-cleared-land.jpg","Cleared farmland")]

WA_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3Z"/></svg>'

def page(name, title, desc, body, active):
    nav = [("index.html","Home","home"),("plans.html","Plans","plans"),("subscribe.html","Subscribe","subscribe"),("contact.html","Contact","contact"),("about.html","About us","about")]
    links = "".join(f'<a href="{h}"{" class=on" if k==active else ""}>{t}</a>' for h,t,k in nav) + f'<a class="mob" href="{PORTAL}">Client portal</a>'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="The Ilúsanmí Farms website: a farmland company page with green and white sections, photos of oil palm and cocoa, plan cards, an FAQ and a contact form. A business website for farmland investment in Nigeria.">
<meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:image" content="images/palm-plantation.jpg">
<link rel="icon" href="images/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700&family=DM+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">
<script>!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init','{PIXEL}');fbq('track','PageView');</script>
</head>
<body>
<header class="nav" id="nav"><div class="wrap">
  <a class="logo" href="index.html" aria-label="Ilúsanmí Farms home"><img src="images/logo-mark.png" alt="" width="38" height="40"><span><b>ILÚSANMÍ</b><small>FARMS &amp; AGRO ALLIED LTD</small></span></a>
  <nav class="links" aria-label="Main">{links}</nav>
  <div class="sp"></div>
  <a class="btn out" href="{PORTAL}">Client portal</a>
  <a class="btn pri" href="{WA}" target="_blank" rel="noopener">Chat on WhatsApp</a>
  <button class="menu" id="menu" aria-label="Open menu" aria-expanded="false"><span></span><span></span><span></span></button>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
  <div class="top">
    <div>
      <a class="logo" href="index.html"><img src="images/logo-mark.png" alt="" width="38" height="40"><span><b>ILÚSANMÍ</b><small>FARMS &amp; AGRO ALLIED LTD</small></span></a>
      <p>Oil Palm &amp; Cocoa, One Plot at a Time</p>
      <p><a href="tel:+2348039334463">0803 933 4463</a> · <a href="tel:+2348131381592">0813 138 1592</a><br><a href="mailto:ilusanmifarms@gmail.com">ilusanmifarms@gmail.com</a> · <a href="mailto:info@ilusanmifarms.com">info@ilusanmifarms.com</a></p>
    </div>
    <div><h4>Pages</h4><nav aria-label="Footer">{''.join(f'<a href="{h}">{t if t!="Contact" else "Contact us"}</a>' for h,t,k in nav)}</nav>
      <h4 style="margin-top:26px">Clients</h4><nav><a href="{PORTAL}">Client portal</a><a href="https://calculator.ilusanmifarms.com">ROI calculator</a><a href="terms.html">Terms and Conditions</a></nav></div>
  </div>
  <div class="bot">© <span id="yr">2026</span> Ilúsanmí Farms &amp; Agro Allied Ltd. All rights reserved.</div>
</div></footer>
<a class="wa" href="{WA}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{WA_SVG}<span>Chat with us</span></a>
<script src="assets/site.js"></script>
</body>
</html>
"""

def plan_card(p, big=False):
    return f'''<a class="pc card" href="plan-{p["slug"]}.html"><img src="images/{p["img"]}" alt="{E(p["alt"])}" loading="lazy"><div class="pb"><h3>{p["name"]}</h3><p>{E(p["short"])}</p><span class="btn out sm">Learn more</span></div></a>'''

PC_CSS = """<style>
.pgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}
.pgrid.three{grid-template-columns:repeat(3,minmax(0,1fr))}
.pc{display:flex;flex-direction:column;text-decoration:none;overflow:hidden;padding:8px;transition:transform .2s}
.pc:hover{transform:translateY(-3px)}
.pc img{width:100%;aspect-ratio:16/10;object-fit:cover;border-radius:12px}
.pc .pb{padding:18px 12px 12px;display:flex;flex-direction:column;flex:1}
.pc p{font-size:15px;flex:1}
.btn.sm{min-height:36px;padding:6px 16px;font-size:14px;align-self:flex-start}
@media (max-width:860px){.pgrid,.pgrid.three{grid-template-columns:1fr}}
</style>"""

FAQ_HTML = """<section class="faq" id="faq"><style>
.faq{background:var(--soft)}.faq .wrap{max-width:820px}
.faq h2{text-align:center;margin-bottom:36px}.faq .eyebrow{text-align:center}
.faq details{border-bottom:1px solid #e4e4e4}
.faq summary{list-style:none;cursor:pointer;display:flex;gap:14px;align-items:center;padding:20px 4px;font:500 18px Outfit,sans-serif;color:var(--ink)}
.faq summary::-webkit-details-marker{display:none}
.faq summary::before{content:"+";flex:none;width:28px;height:28px;border-radius:50%;background:#fff;border:1px solid var(--line);display:grid;place-items:center;font-size:18px;color:var(--green-d);transition:transform .2s}
.faq details[open] summary::before{content:"–"}
.faq details p{padding:0 4px 20px 46px;margin:0}
</style><div class="wrap"><div class="eyebrow">FAQ · Ask us a question</div><h2>Can’t find the answer you’re looking for? Please chat to our friendly team.</h2>""" + "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q,a in FAQ) + "</div></section>"

# ---------------- HOME ----------------
flag=[p for p in PLANS if p.get("flagship")]
home = f"""<section class="hero"><style>
.hero{{padding:84px 0 0;background:radial-gradient(1200px 520px at 50% 0,#e6f3d6 0,#f4f9ee 55%,#fff 100%);text-align:center;overflow:hidden}}
.hero h1 span{{color:var(--green)}}
.hero p{{max-width:560px;margin:22px auto 30px;font-size:18px}}
.hero .cta{{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}}
.strip{{display:grid;grid-template-columns:1fr 1.2fr 1.5fr 1.2fr 1fr;gap:14px;align-items:end;margin:64px auto 0;max-width:1280px;padding:0 16px}}
.strip img{{width:100%;object-fit:cover;border-radius:18px 18px 0 0}}
.strip img:nth-child(1),.strip img:nth-child(5){{height:200px}}.strip img:nth-child(2),.strip img:nth-child(4){{height:270px}}.strip img:nth-child(3){{height:340px}}
@media (max-width:700px){{.strip{{grid-template-columns:1fr 1.4fr 1fr}}.strip img:nth-child(1),.strip img:nth-child(5){{display:none}}.strip img:nth-child(2),.strip img:nth-child(4){{height:170px}}.strip img:nth-child(3){{height:220px}}}}
</style><div class="wrap">
<h1>Own <span>Farmland</span> That Works For You</h1>
<p>Own a plot of fertile farmland in Ogun State. We plant, manage and harvest oil palm and cocoa on it for you, with full documentation in your name.</p>
<div class="cta"><a class="btn pri" href="plans.html">Explore plans</a><a class="btn out" href="about.html">About us</a></div></div>
<div class="strip"><img src="images/palm-aerial-1.jpg" alt="Oil palms from above"><img src="images/cocoa-branch.jpg" alt="Cocoa pods on a branch"><img src="images/palm-plantation.jpg" alt="Rows of young palms"><img src="images/cocoa-pods.jpg" alt="Cocoa pods"><img src="images/palm-crown.jpg" alt="Palm crown"></div>
</section>

<section class="metrics"><style>
.metrics{{background:var(--soft)}}
.metrics .wrap{{display:grid;grid-template-columns:1fr 1.2fr;gap:48px;align-items:center}}
.mgrid{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}}
.m{{border-radius:var(--r);padding:26px 16px;text-align:center;border:1px solid}}
.m b{{display:block;font:600 clamp(26px,2.6vw,36px)/1.1 Outfit,sans-serif;letter-spacing:-.03em;white-space:nowrap}}.m em{{font-style:normal}}
.m span{{display:inline-block;margin-top:12px;background:#fff;border-radius:99px;padding:4px 12px;font-size:13px;color:var(--ink)}}
.m1{{background:#fbfde9;border-color:#eef3c5}}.m1 b{{color:#5c6610}}
.m2{{background:#fff3ec;border-color:#fbdccb}}.m2 b{{color:#8a3a12}}
.m3{{background:#edf4fe;border-color:#d4e4fb}}.m3 b{{color:#16305c}}
@media (max-width:860px){{.metrics .wrap{{grid-template-columns:1fr}}}}
@media (max-width:520px){{.mgrid{{grid-template-columns:1fr}}}}
</style><div class="wrap">
<div><div class="eyebrow">Our metrics</div><h2>Proof in the Progress</h2><p style="margin-top:16px">Every number reflects real farms, real owners and trust earned since 2023.</p></div>
<div class="mgrid"><div class="m m1"><b><em data-years data-count="3">3</em> Years</b><span>Years in Business</span></div><div class="m m2"><b><em data-count="1000">1,000</em>+</b><span>Plots Sold</span></div><div class="m m3"><b><em data-count="300">300</em>+</b><span>Landowners</span></div></div>
</div></section>

<section>{PC_CSS}<div class="wrap">
<div class="head2"><div><div class="eyebrow">Our plans</div><h2>Choose How You Want to Farm</h2></div><div><p>Let us manage your oil palm or cocoa farm for you, farm it yourself, or choose a lease or student-friendly option. There’s a plan for you.</p><a class="btn pri" href="plans.html">See all plans</a></div></div>
<div class="pgrid">{''.join(plan_card(p) for p in flag)}</div>
</div></section>

<section class="proc"><style>
.proc{{text-align:center}}.proc .lead{{max-width:560px;margin:16px auto 48px}}
.pwrap{{display:grid;grid-template-columns:1fr 1.15fr;gap:0;align-items:center;max-width:1000px;margin:0 auto;text-align:left}}
.pimgs{{display:grid;gap:12px}}.pimgs img{{width:100%;height:230px;object-fit:cover;border-radius:var(--r)}}
.steps{{margin-left:-48px;padding:30px;position:relative;z-index:1}}
.step{{display:flex;gap:14px;margin-bottom:22px}}
.step i{{flex:none;width:28px;height:28px;border-radius:50%;background:var(--green);color:#fff;display:grid;place-items:center;font:700 14px "DM Sans";font-style:normal}}
.step h3{{font-size:18px;margin-bottom:4px}}.step p{{font-size:15px;margin:0}}
@media (max-width:860px){{.pwrap{{grid-template-columns:1fr}}.steps{{margin:-40px 12px 0}}.pimgs img{{height:190px}}}}
</style><div class="wrap">
<div class="eyebrow">Our process</div><h2>Owning a Farm, Simplified</h2>
<p class="lead">Getting started is easy. Whether you want to farm hands-on or prefer expert management, our simple process takes you from signup to harvest.</p>
<div class="pwrap"><div class="pimgs"><img src="images/palm-fruits.jpg" alt="Oil palm fruits" loading="lazy" style="object-position:center 30%"><img src="images/palm-crown.jpg" alt="Oil palm crown" loading="lazy"></div>
<div class="steps card">
<div class="step"><i>1</i><div><h3>Select Your Plan</h3><p>Choose the plan that fits you: a managed Oil Palm or Cocoa Farm, a hands-on approach with Self Management, or an educational start with our Student Plan.</p></div></div>
<div class="step"><i>2</i><div><h3>Pay &amp; Get Your Documents</h3><p>Pay in full or in instalments. You receive your receipt, land agreement and deed of assignment, and an agent guides you through every step.</p></div></div>
<div class="step"><i>3</i><div><h3>Watch Your Farm Grow</h3><p>We nurture your plot from planting to harvest, with regular updates in your client portal and dedicated support along the way.</p></div></div>
<a class="btn pri" href="plans.html">See all plans</a></div></div>
</div></section>

<section class="ab"><style>
.ab{{padding-bottom:40px}}
.gal{{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding:8px 24px 24px;max-width:1300px;margin:24px auto 0}}
.gal img{{flex:none;width:260px;height:320px;object-fit:cover;border-radius:var(--r);scroll-snap-align:start}}
</style><div class="wrap">
<div class="head2"><div><div class="eyebrow">About us</div><h2>Growing oil palm and cocoa, one plot at a time.</h2></div><div><p>Ilúsanmí Farms &amp; Agro Allied Ltd helps Nigerians at home and abroad own productive farmland at Orile Oko, near Ishara, Remo North LGA, Ogun State, with managed farming and full documentation.</p><a class="btn out" href="about.html">Learn more</a></div></div></div>
<div class="gal" aria-label="Photos from the farm">{''.join(f'<img src="images/{f}" alt="{E(a)}" loading="lazy">' for f,a in GALLERY)}</div>
</section>
<section class="cp"><style>
.cp{{padding:0 0 96px}}
.cp .box{{display:grid;grid-template-columns:1.3fr .7fr;gap:32px;align-items:center;background:var(--mint);border:1px solid #dcebc8;border-radius:24px;padding:40px 44px}}
.cp ul{{margin:14px 0 0;padding:0;list-style:none;display:grid;gap:8px}}.cp li{{display:flex;gap:10px}}.cp li::before{{content:"✓";color:var(--green-d);font-weight:700}}
.cp .go{{display:grid;gap:10px;justify-items:start}}.cp .go small{{color:var(--muted)}}
@media (max-width:860px){{.cp{{padding-bottom:64px}}.cp .box{{grid-template-columns:1fr;padding:28px 24px}}}}
</style><div class="wrap"><div class="box">
<div><div class="eyebrow">Already a client?</div><h2 style="font-size:clamp(28px,3.4vw,40px)">Your farm, in your pocket.</h2>
<ul><li>See your plots on the farm map and where they sit in the planting season</li><li>Check your payments and any balance</li><li>Download your invoice, receipt and documents as they’re ready</li><li>Get farm updates straight from the field</li></ul></div>
<div class="go"><a class="btn pri" href="{PORTAL}">Open client portal</a><small>Log in with the email you gave us. We’ll send you a link, no password needed.</small></div>
</div></div></section>
{FAQ_HTML}"""

# ---------------- PLANS LIST ----------------
plans_page = f"""<section style="padding-top:72px">{PC_CSS}<div class="wrap">
<div class="eyebrow">Our plans</div><h1 style="font-size:clamp(36px,5vw,56px)">Choose How You Want to Farm</h1>
<p style="max-width:640px;margin:18px 0 44px;font-size:17px">Own fertile farmland in Ogun State and choose how it’s farmed. Let us manage your oil palm or cocoa farm for you, farm it yourself, or pick a lease, thrift or student-friendly option.</p>
<div class="pgrid three">{''.join(plan_card(p) for p in PLANS)}</div></div></section>{FAQ_HTML}"""

# ---------------- PLAN DETAIL ----------------
DET_CSS = """<style>
.det{padding-top:56px}
.det .wrap{display:grid;grid-template-columns:.85fr 1.15fr;gap:40px;align-items:start}
.det .img{position:sticky;top:96px}.det .img img{width:100%;aspect-ratio:4/4.6;object-fit:cover;border-radius:24px}
.det h1{font-size:clamp(36px,4.6vw,52px)}
.price{font:600 26px Outfit,sans-serif;color:var(--green);margin:14px 0 10px}
.price small{font:400 14px "DM Sans";color:var(--muted)}
.acts{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:22px 0}
.facts{padding:6px 14px;margin-bottom:28px}
.facts div{display:flex;justify-content:space-between;gap:16px;padding:10px 0;border-bottom:1px solid var(--line)}
.facts div:last-child{border:0}.facts dt{color:var(--muted)}.facts dd{margin:0;color:var(--ink);text-align:right;font-weight:500}
.body ol{padding-left:20px}.body li{margin-bottom:10px}.body h3{margin:6px 0 12px}
.inv{display:none;padding:20px;margin-bottom:24px}.inv.on{display:block}
.inv label{display:block;font-size:14px;margin-bottom:6px}
.inv .row{display:flex;gap:10px;flex-wrap:wrap}.inv input{flex:1;min-width:200px}
.payp{display:none;padding:22px;margin-bottom:24px}.payp.on{display:block}
.payp h3{margin-bottom:6px}.payp>p{font-size:15px}
.acct{display:flex;align-items:center;gap:14px;justify-content:space-between;padding:14px 16px;border:1px solid var(--line);border-radius:12px;margin-top:10px;background:#fcfdfb}
.acct small{display:block;color:var(--muted);font-size:13px}.acct b{display:block;font:600 22px Outfit,sans-serif;color:var(--ink);letter-spacing:.02em}.acct span{font-size:14px}
.acct button{flex:none;min-height:38px;padding:6px 16px;font-size:14px}
.payp ol{margin:16px 0 0;padding-left:20px;font-size:15px}.payp li{margin-bottom:6px}
.payp .end{display:flex;gap:10px;flex-wrap:wrap;margin-top:16px}
.next{display:flex;justify-content:space-between;margin-top:36px;gap:12px;flex-wrap:wrap}.next a{text-decoration:none;color:var(--muted)}.next a:hover{color:var(--green-d)}
input,select,textarea{font:16px "DM Sans",sans-serif;padding:12px 14px;border:1px solid #e6e6e6;border-radius:12px;background:#f6f6f6;color:var(--ink);width:100%}
@media (max-width:860px){.det .wrap{grid-template-columns:1fr}.det .img{position:static}.det .img img{aspect-ratio:16/11}.acts{grid-template-columns:1fr}}
</style>"""
def acct_html(k):
    lab, name, no, bank = ACCTS[k]
    return f'<div class="acct"><div><small>{E(lab)}</small><b>{no}</b><span>{E(bank)} · {E(name)}</span></div><button class="btn out" type="button" data-copy="{no}">Copy</button></div>'
def pay_panel(p):
    keys = PAY_FOR.get(p["slug"], ["palm","cocoa","docs"])
    note = "Pay by bank transfer into the accounts below." if p["slug"] in PAY_FOR else "Talk to us first so we can set up your plan, then pay by bank transfer into the right account below."
    return f"""<div class="payp card" id="pay"><h3>How to pay</h3><p>{note}</p>{''.join(acct_html(k) for k in keys)}
<ol><li>Transfer the plot price{' and the documentation fee into their accounts' if 'docs' in keys else ''}. Use your full name as the narration.</li><li>Send your transfer receipt to us on WhatsApp, with your full name and email address.</li><li>We’ll send your invoice and receipt, and you can follow your plots, payments and documents in your client portal.</li></ol>
<div class="end"><a class="btn pri" href="{WA}?text={quote('Hello, I have made a payment for the '+p['name']+' plan. Here is my receipt:')}" target="_blank" rel="noopener">Send receipt on WhatsApp</a><a class="btn out" href="{PORTAL}">Open client portal</a></div></div>"""
def sub_btn(p):
    k = next((k for k,v in SUB_PLANS.items() if v["slug"]==p["slug"]), None)
    return f'<a class="btn pri" href="subscribe.html?plan={k}">Subscribe</a>' if k else ''
def detail(i,p):
    prev=PLANS[i-1]; nxt=PLANS[(i+1)%len(PLANS)]
    facts="".join(f"<div><dt>{E(k)}:</dt><dd>{E(v)}</dd></div>" for k,v in p["facts"])
    price=f'<div class="price">₦{p["price"]} <small>per plot</small></div>' if p["price"] else '<div class="price" style="font-size:18px;color:var(--green-d)">Contact us for pricing</div>'
    return f"""<section class="det">{DET_CSS}<div class="wrap">
<div class="img"><img src="images/{p['img']}" alt="{E(p['alt'])}"></div>
<div><h1>{p['name']}</h1>{price}<p style="font-size:17px">{E(p['short'])}</p>
<div class="acts">{sub_btn(p)}<button class="btn out" type="button" data-inv>Request an invoice</button><button class="btn {'out' if sub_btn(p) else 'pri'}" type="button" data-pay>How to pay</button></div>
{pay_panel(p)}
<form class="inv card" name="invoice-request" method="POST" action="thanks.html" data-netlify="true" netlify-honeypot="company">
<input type="hidden" name="form-name" value="invoice-request"><input type="hidden" name="plan" value="{E(p['name'])}">
<p style="display:none"><label>Leave empty <input name="company"></label></p>
<label for="ie">An invoice will be sent to the email address you provide.</label>
<div class="row"><input id="ie" type="email" name="email" placeholder="you@example.com" required><input type="number" name="plots" min="1" value="1" aria-label="Number of plots" style="max-width:120px;min-width:90px"><button class="btn pri" type="submit">Send</button></div></form>
{f'<dl class="facts card">{facts}</dl>' if facts else ''}
<div class="body">{p['body']}</div>
<div class="next"><a href="plan-{prev['slug']}.html">‹ {prev['name']}</a><a href="plan-{nxt['slug']}.html">{nxt['name']} ›</a></div>
</div></div></section>"""

# ---------------- ABOUT ----------------
about = f"""<section style="padding-top:72px"><style>
.mv{{display:grid;grid-template-columns:1fr 1fr;gap:0;padding:8px;margin-top:40px;overflow:hidden}}
.mv img{{width:100%;height:100%;min-height:300px;object-fit:cover;border-radius:12px}}
.mv .t{{padding:28px 32px;display:grid;gap:24px;align-content:center}}
@media (max-width:860px){{.mv{{grid-template-columns:1fr}}}}
</style><div class="wrap">
<h1 style="font-size:clamp(36px,5vw,56px);max-width:760px">Your Partner in Agricultural Investments</h1>
<p style="max-width:680px;margin-top:18px;font-size:17px">We transform land into a dual-earning asset, generating income through managed oil palm and cocoa farming while your property value increases. With expertise, transparency, and a commitment to sustainable growth, we help investors cultivate both wealth and opportunity.</p>
<div class="mv card"><img src="images/farm-tractor.jpg" alt="Tractor ploughing at the farm"><div class="t"><div><h3>Mission</h3><p style="margin-top:8px">To maximise land value through sustainable oil palm and cocoa cultivation, delivering consistent returns for investors while supporting food and industrial supply chains.</p></div><div><h3>Vision</h3><p style="margin-top:8px">To be a leading land banking and agribusiness enterprise, creating wealth through strategic landholding and productive agricultural use.</p></div></div></div>
</div></section>

<section style="background:var(--soft)"><style>.cols2{{display:grid;grid-template-columns:1fr 1fr;gap:40px}}@media (max-width:860px){{.cols2{{grid-template-columns:1fr}}}}
.gal{{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding:36px 0 8px}}.gal img{{flex:none;width:230px;height:280px;object-fit:cover;border-radius:var(--r);scroll-snap-align:start}}</style><div class="wrap">
<div class="head2"><div><div class="eyebrow">About us</div><h2>Cultivating Wealth via Land Banking</h2></div><p>Founded in August 2023 by Chief (Dr) Kolade Segun-Okeowo, Ilúsanmí Farms is revolutionising agribusiness by combining strategic land banking with sustainable oil palm and cocoa cultivation. We create opportunities for investors to generate dual income, from farm yields and long-term land appreciation, turning idle land into a productive, wealth-building asset.</p></div>
<div class="cols2"><p>Strategically located in Ishara, Ogun State, our farm leverages prime market access through the new Agro Cargo Airport, ensuring efficient distribution of palm oil, cocoa and by-products to both local and international markets. This location strengthens operational efficiency while contributing to Nigeria’s growing agricultural economy.</p><p>At Ilúsanmí, we go beyond farming; we cultivate innovation and responsible investment. Our mission is to build a sustainable industry where investors enjoy steady returns, land values grow over time, and prosperity is created in harmony with environmental stewardship.</p></div>
<div class="gal" aria-label="Photos from the farm">{''.join(f'<img src="images/{f}" alt="{E(a)}" loading="lazy">' for f,a in GALLERY)}</div>
</div></section>

<section><style>.adv{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;padding:12px}}.adv div{{padding:24px}}.adv h3{{margin-bottom:10px}}.adv p{{font-size:15px;margin:0}}
.adv svg{{width:26px;height:26px;color:var(--green);margin-bottom:12px}}@media (max-width:860px){{.adv{{grid-template-columns:1fr}}}}
.quote{{max-width:780px;margin:56px auto 0;text-align:center;font:400 clamp(20px,2.4vw,26px)/1.45 "DM Sans";color:#6c716e}}</style><div class="wrap">
<div class="head2"><div><div class="eyebrow">Why choose us</div><h2>The Ilúsanmí Advantage: Sustainable Wealth.</h2></div><div><p>At Ilúsanmí, we allow investors to earn from both farming and land appreciation, creating a dual-income stream that maximises the value of every plot. Our team of experts manages cultivation, harvesting, and sales, ensuring that each investment is handled efficiently and profitably.</p><a class="btn out" href="contact.html">Contact us</a></div></div>
<div class="adv card">
<div><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22V12M12 12c0-5 4-8 9-8-1 5-4 8-9 8ZM12 14c0-4-3-7-8-7 0 4 3 7 8 7Z"/></svg><h3>Land Banking</h3><p>We turn land into a long-term wealth-building asset. By strategically acquiring and holding fertile plots, investors benefit from property value appreciation while also generating income from managed farming, combining real estate security with agribusiness returns.</p></div>
<div><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 21h18M5 21V10l7-5 7 5v11M9 21v-6h6v6"/></svg><h3>Real Estate Incubation</h3><p>Your land doesn’t just sit idle; it works for you while it appreciates. Through our model, investors earn from managed farming during the land’s incubation period, generating steady returns while the property grows into a high-value asset.</p></div>
<div><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12Z"/><circle cx="12" cy="10" r="2.5"/></svg><h3>Strategic Location</h3><p>Our farms are in Ishara, Ogun State, with access via the new Agro Cargo Airport. This prime location ensures efficient distribution of farm products to both local and international markets, enhancing profitability.</p></div>
</div>
<p class="quote">By choosing Ilúsanmí, you’re partnering with a company that transforms land into long-term wealth, blends agribusiness with strategic land banking, and builds a future where growth, profitability, and sustainability go hand in hand.</p>
</div></section>

<section style="padding-top:24px"><style>.fac{{display:grid;grid-template-columns:1.1fr .9fr;gap:56px;align-items:center}}.fac img{{width:100%;border-radius:24px;aspect-ratio:4/5;object-fit:cover}}@media (max-width:860px){{.fac{{grid-template-columns:1fr}}}}</style><div class="wrap fac">
<div><div class="eyebrow">Our facilitator</div><h2>Meet Dr. Chief Segun-Okeowo</h2><div style="margin-top:22px">
<p>Aare Evang. (Dr) Kolade Segun-Okeowo KSO is the visionary Chairman of Ilúsanmí Farms &amp; Agro Allied Ltd and MD &amp; CEO of Zionstones Homesphere Properties Ltd. He is also the initiator of the Zionstones Film Village, an estate for film production and related activities behind Redemption Camp in Simawa, Ogun State.</p>
<p>A respected traditional Chief, Dr Kolade Segun-Okeowo holds the titles ‘The Aare Asoludero of Simawa’ and ‘Babalaje of Oyankan in Ishara, Remo’, the community where Ilúsanmí Farm is located. He has extensive experience and interests in real estate development, farming, and education management, and serves as the Executive Director of Goldmind Schools in Simawa, Ogun State.</p>
<p>With a proven track record across agriculture, property, and media, Dr Segun-Okeowo brings vision, leadership, and expertise to Ilúsanmí, driving innovation, sustainable growth, and profitable opportunities for investors.</p></div></div>
<img src="images/chairman.jpg" alt="Aare Evang. (Dr) Kolade Segun-Okeowo" loading="lazy"></div></section>"""

# ---------------- CONTACT ----------------
opts="".join(f"<option>{p['name']}</option>" for p in PLANS)
contact = f"""<section style="padding-top:80px"><style>
.ct{{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:start}}
.ct img{{width:100%;border-radius:20px;margin-top:24px;aspect-ratio:16/10;object-fit:cover}}
.ct form{{display:grid;gap:14px}}.ct label{{font-size:14px;color:#6c716e;display:grid;gap:6px}}
.ct .two{{display:grid;grid-template-columns:1fr 1fr;gap:12px}}
input,select,textarea{{font:16px "DM Sans",sans-serif;padding:12px 14px;border:1px solid #e6e6e6;border-radius:12px;background:#f6f6f6;color:var(--ink);width:100%}}
textarea{{min-height:120px;resize:vertical}}
.ic{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:48px}}
.ic div{{background:var(--mint);border:1px solid #dcebc8;border-radius:var(--r);padding:22px}}
.ic h3{{margin:12px 0 4px}}.ic p{{margin:0 0 10px}}.ic a{{color:var(--green-d);font-weight:600;text-decoration:none;display:block}}
.ic svg{{width:40px;height:40px;padding:9px;border-radius:50%;background:#fff;color:var(--green-d)}}
@media (max-width:860px){{.ct,.ic{{grid-template-columns:1fr}}.ct .two{{grid-template-columns:1fr}}}}
</style><div class="wrap">
<div class="ct"><div><h1 style="font-size:clamp(36px,5vw,52px)">Let’s Start a Conversation</h1><p style="margin-top:18px;font-size:17px">Curious about our oil palm and cocoa plans, or ready to own a plot of farmland? We’re here to guide you. Whether you’re taking the first step or need more details, reach out and we’ll be happy to help.</p><img src="images/contact.jpg" alt="Customer support agent on a call"></div>
<form name="contact" method="POST" action="thanks.html" data-netlify="true" netlify-honeypot="company">
<input type="hidden" name="form-name" value="contact"><p style="display:none"><label>Leave empty <input name="company"></label></p>
<label>Name<input name="name" required placeholder="Jane Smith" autocomplete="name"></label>
<div class="two"><label>Email<input type="email" name="email" required placeholder="jane@mail.com" autocomplete="email"></label><label>Phone number<input type="tel" name="phone" placeholder="0703 200 0000" autocomplete="tel"></label></div>
<label>Plans<select name="plan"><option value="">Select…</option>{opts}</select></label>
<label>Message<textarea name="message" placeholder="Describe your need…"></textarea></label>
<button class="btn pri" type="submit">Submit</button></form></div>
<div class="ic">
<div><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12Z"/><circle cx="12" cy="10" r="2.5"/></svg><h3>Visit us</h3><p>Visit our office HQ.</p><a>Ilúsanmí Farms Project Office, Suite 2, The New Abba Father Complex, Redemption City, KM 46 Lagos–Ibadan Expressway, Ogun State</a></div>
<div><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2Z"/></svg><h3>Call us</h3><p>Call or WhatsApp.</p><a href="tel:+2348131381592">+234 813 138 1592</a><a href="tel:+2348039334463">+234 803 933 4463</a></div>
<div><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></svg><h3>Email address</h3><p>We reply within a day.</p><a href="mailto:ilusanmifarms@gmail.com">ilusanmifarms@gmail.com</a><a href="mailto:info@ilusanmifarms.com">info@ilusanmifarms.com</a></div>
</div></div></section>{FAQ_HTML}"""

thanks = """<section style="padding:120px 0;text-align:center"><div class="wrap" style="max-width:640px"><h1 style="font-size:clamp(34px,5vw,52px)">Thank you!</h1><p style="margin:18px 0 28px;font-size:17px">We’ve received your message and will get back to you shortly. For a faster reply, chat with us on WhatsApp.</p><a class="btn pri" href="https://wa.me/2348131381592" target="_blank" rel="noopener">Chat on WhatsApp</a> <a class="btn out" href="index.html">Back to home</a></div></section><script>window.fbq&&fbq('track','Lead')</script>"""
notfound = """<section style="padding:120px 0;text-align:center"><div class="wrap"><h1>Page not found</h1><p style="margin:18px 0 28px">The page you’re looking for doesn’t exist.</p><a class="btn pri" href="index.html">Back to home</a></div></section>"""

D = "Own a 464 sqm plot of oil palm or cocoa farmland at Orile Oko, Ogun State. We plant, manage and harvest it for you, with full documentation in your name."
out = {
 "index.html": page("index","Ilúsanmí Farms | Own Oil Palm & Cocoa Farmland in Ogun State",D,home,"home"),
 "plans.html": page("plans","Plans | Ilúsanmí Farms","Oil Palm Farm, Cocoa Farm, Self Management, Lease, TTL and Student plans at Ilúsanmí Farms.",plans_page,"plans"),
 "about.html": page("about","About us | Ilúsanmí Farms","Ilúsanmí Farms & Agro Allied Ltd combines land banking with managed oil palm and cocoa farming in Ishara, Ogun State.",about,"about"),
 "contact.html": page("contact","Contact | Ilúsanmí Farms","Talk to Ilúsanmí Farms about owning oil palm or cocoa farmland. Call or WhatsApp 0813 138 1592.",contact,"contact"),
 "thanks.html": page("thanks","Thank you | Ilúsanmí Farms",D,thanks,""),
 "subscribe.html": page("subscribe","Subscribe | Ilúsanmí Farms","Sign up for an Oil Palm, Cocoa or Self Management plot at Ilúsanmí Farms. One form, no account needed.",subscribe_html(E, WA),"subscribe"),
 "terms.html": page("terms","Terms and Conditions | Ilúsanmí Farms","The terms that apply to buying an oil palm, cocoa or self management plot at Ilúsanmí Farms.",terms_html(),""),
 "404.html": page("404","Page not found | Ilúsanmí Farms",D,notfound,""),
}
for i,p in enumerate(PLANS):
    out[f"plan-{p['slug']}.html"] = page(p["slug"], f"{p['name']} | Ilúsanmí Farms", re.sub('<[^>]+>','',p['short'])[:160], detail(i,p), "plans")
for f,c in out.items(): open(f,"w").write(c)
print(len(out),"pages")
