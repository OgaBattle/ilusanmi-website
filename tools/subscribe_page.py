# The Subscribe page: one sign-up form for Oil Palm, Cocoa and Self Management.
# Sends to the portal's "signup" function on Supabase; sign-ups appear in the admin app's Sign-ups tab.
SIGNUP_URL = "https://zdareqfoyzdhvchmgaed.supabase.co/functions/v1/signup"

SUB_PLANS = {  # kept in step with PLANS in build.py and PLANS in the signup function
  "palm":  dict(name="Oil Palm", sub="We plant and manage it for you", price=850000, doc=100000, slug="oil-palm-farm"),
  "cocoa": dict(name="Cocoa", sub="We plant and manage it for you", price=750000, doc=150000, slug="cocoa-farm"),
  "self":  dict(name="Self Management", sub="Land only: you farm it yourself", price=450000, doc=100000, slug="self-management"),
}

def subscribe_html(E, WA):
    cards = "".join(
        f'<label class="pl"><input type="radio" name="plan" value="{k}"{" checked" if k=="palm" else ""}><span><b>{p["name"]}</b><small>{p["sub"]}</small>'
        f'<em>₦{p["price"]:,} + ₦{p["doc"]:,} documentation per plot</em></span></label>' for k, p in SUB_PLANS.items())
    titles = "".join(f"<option>{t}</option>" for t in ["Mr","Mrs","Miss","Ms","Dr","Prof","Pastor","Evangelist","Minister","Elder","Deacon","Deaconess","Chief","Mr & Mrs"])
    rels = "".join(f"<option>{t}</option>" for t in ["Spouse","Parent","Child","Sibling","Relative","Friend","Other"])
    plans_js = "{" + ",".join(f'{k}:{{price:{p["price"]},doc:{p["doc"]}}}' for k, p in SUB_PLANS.items()) + "}"
    return """<section class="sub"><style>
.sub{padding-top:64px}.sub .wrap{max-width:860px}
.sub h1{font-size:clamp(34px,5vw,50px)}.sub .lead{font-size:17px;margin:14px 0 30px;max-width:680px}
.sub form{display:grid;gap:22px}
.sub fieldset{border:1px solid var(--line);border-radius:var(--r);padding:22px;margin:0;background:#fff;display:grid;gap:14px}
.sub legend{font:600 19px Outfit,sans-serif;color:var(--ink);padding:0 8px}
.sub label{font-size:14px;color:#5c615e;display:grid;gap:6px}.sub label b.rq{color:var(--red);font-weight:600}
.sub .two{display:grid;grid-template-columns:1fr 1fr;gap:12px}.sub .three{display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px}
.sub input,.sub select,.sub textarea{font:16px "DM Sans",sans-serif;padding:12px 14px;border:1px solid #e3e3e3;border-radius:12px;background:#f7f7f5;color:var(--ink);width:100%}
.sub input[type=radio],.sub input[type=checkbox]{width:auto;accent-color:var(--green-d)}
.sub textarea{min-height:76px;resize:vertical}
.plans3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.pl{position:relative;cursor:pointer;display:block!important}
.pl input{position:absolute;opacity:0;pointer-events:none}
.pl span{display:grid;gap:4px;height:100%;border:2px solid var(--line);border-radius:14px;padding:14px 16px;background:#fafaf7;transition:border-color .15s,background .15s}
.pl b{font:600 18px Outfit,sans-serif;color:var(--ink)}.pl small{font-size:13px;color:#6c716e}.pl em{font-style:normal;font-size:13px;color:var(--green-d);font-weight:600}
.pl input:checked+span{border-color:var(--green-d);background:var(--mint)}
.pl input:focus-visible+span{outline:3px solid #a7d18a;outline-offset:2px}
.radios{display:flex;gap:18px;flex-wrap:wrap;color:var(--ink);font-size:15px}.radios label{display:flex!important;gap:8px;align-items:center;color:var(--ink);font-size:15px}
.tot{background:var(--mint);border:1px solid #dcebc8;border-radius:14px;padding:14px 16px;color:var(--ink);font-size:15px}.tot b{font:600 22px Outfit,sans-serif;display:block}
.ag{display:grid;gap:12px}.ag label{display:flex!important;gap:10px;align-items:flex-start;color:var(--ink);font-size:15px;line-height:1.45}.ag input{margin-top:3px;flex:none;width:18px;height:18px}
.ag a{color:var(--green-d)}.ag label[hidden]{display:none!important}
.fh{font-size:13px;color:#7a7f7c;margin:-6px 0 0}
.err{color:#b3261e;font-weight:600}.sub .btn[disabled]{opacity:.6;cursor:wait}
.done{text-align:center;padding:40px 22px}.done h2{margin-bottom:10px}
@media (max-width:760px){.sub .two,.sub .three,.plans3{grid-template-columns:1fr}}
</style><div class="wrap">
<div class="eyebrow">Subscribe</div>
<h1>Own Your Plot at Ilúsanmí Farms</h1>
<p class="lead">Choose your plan, tell us about you and your next of kin, and we’ll send your invoice. It takes about 5 minutes. Have your means of identification and a passport photograph ready (a clear phone photo is fine).</p>
<form id="subf" novalidate>
<p style="display:none"><label>Leave empty <input name="company" tabindex="-1" autocomplete="off"></label></p>

<fieldset><legend>1. Your plan</legend>
<div class="plans3" role="radiogroup" aria-label="Plan">__CARDS__</div>
<div class="two"><label><span>How many plots? <b class="rq">*</b></span><input type="number" name="plots" id="plots" min="1" max="500" value="1" required inputmode="numeric"></label>
<label><span>How will you pay? <b class="rq">*</b></span><select name="payment" required><option value="one_time">One-time payment</option><option value="instalments">Instalments (up to 3 months)</option></select></label></div>
<div class="tot" id="tot" aria-live="polite"></div>
<p class="fh">All plots are 464 sqm. Prices are subject to periodic review; your invoice confirms the final amount.</p>
<label>Other crops you’re interested in (optional)<input name="other_crops" placeholder="e.g. maize, plantain"></label>
</fieldset>

<fieldset><legend>2. About you</legend>
<div class="three"><label>Title<select name="title"><option value="">Choose…</option>__TITLES__</select></label>
<label><span>Surname <b class="rq">*</b></span><input name="surname" required autocomplete="family-name"></label>
<label><span>First name <b class="rq">*</b></span><input name="first_name" required autocomplete="given-name"></label></div>
<div class="three"><label>Middle name<input name="middle_name" autocomplete="additional-name"></label>
<label>Gender<select name="gender"><option value="">Choose…</option><option>Male</option><option>Female</option></select></label>
<label>Date of birth<input type="date" name="dob" autocomplete="bday"></label></div>
<div class="three"><label>Marital status<select name="marital"><option value="">Choose…</option><option>Single</option><option>Married</option><option>Divorced</option><option>Widowed</option><option>Other</option></select></label>
<label>Nationality<input name="nationality" value="Nigerian"></label>
<label>Occupation<input name="occupation" autocomplete="organization-title"></label></div>
</fieldset>

<fieldset><legend>3. Contact details</legend>
<div class="two"><label><span>Email <b class="rq">*</b></span><input type="email" name="email" required autocomplete="email" placeholder="you@example.com"></label>
<label><span>Phone (WhatsApp if possible) <b class="rq">*</b></span><input type="tel" name="phone" required autocomplete="tel" placeholder="0803 000 0000"></label></div>
<p class="fh">We’ll use this email for your invoice and your client portal login.</p>
<label>Alternate phone (optional)<input type="tel" name="alt_phone"></label>
<label><span>Home address <b class="rq">*</b></span><textarea name="address" required autocomplete="street-address"></textarea></label>
<div class="three"><label>Town / city<input name="town" autocomplete="address-level2"></label><label>State<input name="state" autocomplete="address-level1"></label><label>Country<input name="country" value="Nigeria" autocomplete="country-name"></label></div>
<label>Work / office address (optional)<textarea name="work_address"></textarea></label>
</fieldset>

<fieldset><legend>4. Identification</legend>
<label><span>Means of identification <b class="rq">*</b></span> <span class="fh" style="margin:0">International passport, NIN, voter’s card (PVC) or driver’s licence. Photo or PDF.</span><input type="file" name="id_doc" accept="image/*,application/pdf" required></label>
<label><span>Recent passport photograph <b class="rq">*</b></span><input type="file" name="photo" accept="image/*" required></label>
<p class="fh">Your documents are stored privately and only our staff can see them.</p>
</fieldset>

<fieldset><legend>5. Next of kin</legend>
<div class="two"><label><span>Full name <b class="rq">*</b></span><input name="nok_name" required></label>
<label>Relationship to you<select name="nok_relationship"><option value="">Choose…</option>__RELS__</select></label></div>
<div class="two"><label><span>Phone <b class="rq">*</b></span><input type="tel" name="nok_phone" required></label><label>Email<input type="email" name="nok_email"></label></div>
<label>Address<textarea name="nok_address"></textarea></label>
<label>Next of kin’s means of identification (optional)<input type="file" name="nok_id" accept="image/*,application/pdf"></label>
</fieldset>

<fieldset><legend>6. Please confirm</legend><div class="ag">
<label><input type="checkbox" name="agree_instalments" value="yes" required><span>I can pay in full or in instalments over up to 3 months. If payment isn’t complete after 3 months, a 5% monthly surcharge applies, and if Ilúsanmí’s price has changed, my invoice is no longer valid and the balance is worked out at the current price.</span></label>
<label data-for="managed"><input type="checkbox" name="agree_management" value="yes"><span>Ilúsanmí Farms will manage my land for 30 years. The 30-year cycle starts only when my payment is complete and my documentation is done.</span></label>
<label><input type="checkbox" name="agree_refunds" value="yes" required><span>Refunds are not possible once payment is made and farm development begins. I can transfer my plot to another buyer at the prevailing price.</span></label>
<label><input type="checkbox" name="agree_next_of_kin" value="yes" required><span>In case of death or permanent disability, my property will be handed over to the next of kin named above.</span></label>
<label><input type="checkbox" name="agree_true_info" value="yes" required><span>The information I’ve given is true.</span></label>
<label><input type="checkbox" name="agree_faq" value="yes" required><span>I have read the <a href="index.html#faq" target="_blank">Ilúsanmí Farms FAQ</a>.</span></label>
</div></fieldset>

<div><button class="btn pri" type="submit" id="subbtn" style="width:100%;min-height:54px;font-size:17px">Submit my sign-up</button>
<p id="suberr" class="err" role="alert" style="margin:12px 0 0"></p>
<p class="fh" style="margin-top:10px">Questions? <a href="__WA__" target="_blank" rel="noopener">Chat with us on WhatsApp</a>.</p></div>
</form>
<div id="subdone" class="done card" hidden><h2>Thank you, your sign-up is in!</h2><p>We’ve emailed you a copy. Our team will review your details and contact you shortly to confirm your plots and send your invoice.</p><p><a class="btn pri" href="__WA__" target="_blank" rel="noopener">Chat with us on WhatsApp</a> <a class="btn out" href="index.html">Back to home</a></p></div>
</div></section>
<script>
(()=>{const P=__PLANS__,f=document.getElementById("subf"),$=s=>f.querySelector(s),N=n=>"₦"+Number(n).toLocaleString("en-NG");
const q=new URLSearchParams(location.search).get("plan");if(q&&P[q]){const r=f.querySelector(`input[name=plan][value=${q}]`);if(r)r.checked=true}
function upd(){const k=f.plan.value,p=P[k],n=Math.max(1,Math.floor(Number($("#plots").value)||1));
  document.getElementById("tot").innerHTML=`<span>${n} plot${n>1?"s":""} × (${N(p.price)} + ${N(p.doc)} documentation)</span><b>${N((p.price+p.doc)*n)}</b>`;
  const m=f.querySelector("[data-for=managed]");m.hidden=k==="self";m.querySelector("input").required=k!=="self"}
f.addEventListener("change",upd);$("#plots").addEventListener("input",upd);upd();
// shrink big phone photos before sending, so uploads are quick on mobile data
async function shrink(file){if(!/^image\\/(jpeg|png|webp|heic|heif)/.test(file.type)||file.size<900000)return file;
  try{const bmp=await createImageBitmap(file),s=Math.min(1,1800/Math.max(bmp.width,bmp.height)),c=document.createElement("canvas");
    c.width=Math.round(bmp.width*s);c.height=Math.round(bmp.height*s);c.getContext("2d").drawImage(bmp,0,0,c.width,c.height);
    const b=await new Promise(r=>c.toBlob(r,"image/jpeg",.85));return b&&b.size<file.size?new File([b],file.name.replace(/\\.\\w+$/,"")+".jpg",{type:"image/jpeg"}):file}catch(e){return file}}
f.addEventListener("submit",async e=>{e.preventDefault();const err=document.getElementById("suberr"),btn=document.getElementById("subbtn");err.textContent="";
  if(!f.checkValidity()){const bad=f.querySelector(":invalid");f.reportValidity();bad&&bad.focus();err.textContent="Please fill in the boxes marked * and tick every confirmation.";return}
  btn.disabled=true;btn.textContent="Sending… please keep this page open";
  try{const fd=new FormData(f);for(const k of ["id_doc","photo","nok_id"]){const v=fd.get(k);if(v&&v.size){const s=await shrink(v);if(s.size>6*1024*1024)throw new Error(v.name+" is too big. Please use a smaller photo (under 6 MB).");fd.set(k,s,s.name)}}
    const r=await fetch("__URL__",{method:"POST",body:fd});const o=await r.json().catch(()=>({}));
    if(!r.ok||!o.ok)throw new Error(o.message||"Sorry, something went wrong. Please try again, or chat with us on WhatsApp.");
    f.hidden=true;const d=document.getElementById("subdone");d.hidden=false;d.scrollIntoView({behavior:"smooth",block:"center"});
    window.fbq&&fbq("track","CompleteRegistration",{value:o.total,currency:"NGN"})}
  catch(x){err.textContent=x.message||String(x);btn.disabled=false;btn.textContent="Submit my sign-up"}});
})();
</script>""".replace("__CARDS__", cards).replace("__TITLES__", titles).replace("__RELS__", rels).replace("__PLANS__", plans_js).replace("__URL__", SIGNUP_URL).replace("__WA__", WA)
