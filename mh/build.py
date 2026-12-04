"""Build The 21-Day Morning Handover early-access page (Stage 2 smoke test).

Run:  python3 mh/build.py
Edit pixel and webhook settings in mh/config.js.

BASE is the path the site is served under:
  "/mornings"  -> happyspousehappyhouse.love/mornings/ (built into docs/mornings/)
  ""           -> its own subdomain (set OUT to that repo's docs/ and DOMAIN to the subdomain)
"""
import hashlib
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent
BASE = "/mornings"
OUT = ROOT.parent / "docs" / "mornings"
DOMAIN = ""  # e.g. "mornings.happyspousehappyhouse.love" once it has its own repo
EMAIL = "slavacreatives@gmail.com"
OFFER = "morning-handover"
NAME = "The 21-Day Morning Handover"

CFG = (ROOT / "config.js").read_text()
PID = (re.search(r'pixelId:\s*"(\d*)"', CFG) or [None, ""])[1]

POSTHOG = """<script>
!function(t,e){var o,n,p,r;e.__SV||(window.posthog=e,e._i=[],e.init=function(i,s,a){function g(t,e){var o=e.split(".");2==o.length&&(t=t[o[0]],e=o[1]),t[e]=function(){t.push([e].concat(Array.prototype.slice.call(arguments,0)))}}(p=t.createElement("script")).type="text/javascript",p.crossOrigin="anonymous",p.async=!0,p.src=s.api_host.replace(".i.posthog.com","-assets.i.posthog.com")+"/static/array.js",(r=t.getElementsByTagName("script")[0]).parentNode.insertBefore(p,r);var u=e;for(void 0!==a?u=e[a]=[]:a="posthog",u.people=u.people||[],u.toString=function(t){var e="posthog";return"posthog"!==a&&(e+="."+a),t||(e+=" (stub)"),e},u.people.toString=function(){return u.toString(1)+".people (stub)"},o="init capture register register_once unregister opt_out_capturing has_opted_out_capturing opt_in_capturing reset isFeatureEnabled getFeatureFlag onFeatureFlags identify alias people.set set_config startSessionRecording stopSessionRecording".split(" "),n=0;n<o.length;n++)g(u,o[n]);e._i.push([i,s,a])},e.__SV=1)}(document,window.posthog||[]);
posthog.init('phc_u4yTJdPRtrfErK5gcQgZyzvfGNVhX7j3mkUykJiTHY9i',{api_host:'https://us.i.posthog.com',defaults:'2025-05-24',person_profiles:'identified_only',capture_pageview:true,capture_pageleave:true});
posthog.register({offer:'morning-handover'});
</script>"""

PIXEL = ("" if not PID else f"""<!-- Meta Pixel Code -->
<script>
!function(f,b,e,v,n,t,s)
{{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?
n.callMethod.apply(n,arguments):n.queue.push(arguments)}};
if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';
n.queue=[];t=b.createElement(e);t.async=!0;
t.src=v;s=b.getElementsByTagName(e)[0];
s.parentNode.insertBefore(t,s)}}(window, document,'script',
'https://connect.facebook.net/en_US/fbevents.js');
fbq('init', '{PID}');
fbq('track', 'PageView');
</script>
<noscript><img height="1" width="1" style="display:none"
src="https://www.facebook.com/tr?id={PID}&ev=PageView&noscript=1"
/></noscript>
<!-- End Meta Pixel Code -->""")

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">'


def page(title, desc, body, scripts="", extra_head=""):
    v = VERSION
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
{FONTS}
<link rel="stylesheet" href="{BASE}/styles.css?v={v}">
<script src="{BASE}/config.js?v={v}"></script>
{PIXEL}
{POSTHOG}
{extra_head}
</head><body>
<div class="brand"><div class="wrap">Parenting Compass</div></div>
{body}
<footer class="foot"><div class="wrap">
<a href="{BASE}/privacy/">Privacy</a> · <a href="mailto:{EMAIL}">{EMAIL}</a>
<p>A parenting guide, not professional advice. Results depend on your family.</p>
</div></footer>
{scripts}
</body></html>"""


CTA = '<button class="btn" type="button" data-ea>Get early access at $27 →</button>'

INDEX = f"""
<header class="hero" id="top"><div class="wrap">
  <div class="kicker">For parents of kids aged 5–10</div>
  <h1 id="hero-h1"><span class="l1">Mornings without repeating yourself.</span> <span class="l2">In 21 days.</span></h1>
  <p class="lead" id="hero-lead">{NAME} hands the morning routine over to your kid, step by step, until they run it on their own.</p>
  <ul class="bullets" id="bullets">
    <li><b>The 21-day handover.</b> Day 1 you do it together, Days 2–5 you coach, Days 6–21 they run it while you watch.</li>
    <li><b>The Picture of Done.</b> One photo of "ready for school" ends the "but I did it" argument.</li>
    <li><b>One graduation prize.</b> No sticker charts and no paying for chores. One reward on Day 21, and the habit stays.</li>
  </ul>
  <div class="price-row" id="price"><div class="price">$27 <small>one time</small></div><div class="note">Printable PDF playbook · launches in about 7 days</div></div>
  {CTA}
  <div class="trust">No payment today · we email you the day it launches</div>
</div></header>

<section class="how"><div class="wrap">
  <h2>Why the chart on the fridge stopped working</h2>
  <p>Most charts work for a week or two. Then the stickers stop, the reminding starts again, and you are back to being the family's memory. A chart shows tasks. It doesn't hand them over.</p>
  <ol class="phases">
    <li><span>Day 1</span><b>I do</b><em>You run the morning together and take the Picture of Done.</em></li>
    <li><span>Days 2–5</span><b>We do</b><em>They lead, you coach. Scripts for the Day-3 pushback.</em></li>
    <li><span>Days 6–21</span><b>You do</b><em>They run it. You check the photo, not the kid.</em></li>
  </ol>
  {CTA}
</div></section>

<div class="modal" id="ea" role="dialog" aria-modal="true" aria-labelledby="ea-t" hidden>
  <div class="sheet">
    <button class="x" type="button" data-close aria-label="Close">×</button>
    <div id="ea-form-wrap">
      <div class="kicker">Early access</div>
      <h3 id="ea-t">{NAME} launches in about 7 days.</h3>
      <p>Leave your email and we'll send it to you the day it's ready, at $27. No payment now, and you can unsubscribe anytime.</p>
      <form id="ea-form" novalidate>
        <label for="ea-email">Email</label>
        <input id="ea-email" name="email" type="email" autocomplete="email" required placeholder="you@example.com">
        <label for="ea-routine">Which part of the day is hardest right now? <small>(optional)</small></label>
        <select id="ea-routine" name="routine">
          <option value="">Choose one</option>
          <option>Getting out the door in the morning</option>
          <option>Bedtime</option>
          <option>Keeping their room tidy</option>
          <option>Homework</option>
          <option>Screens off</option>
        </select>
        <p class="err" id="ea-err" hidden>Please enter a valid email.</p>
        <button class="btn" type="submit">Save my spot →</button>
      </form>
    </div>
    <div id="ea-done" hidden>
      <div class="kicker">You're on the list</div>
      <h3>Thanks. Watch your inbox.</h3>
      <p>We'll email you the day {NAME} launches. Tonight's free step: decide what "ready for school" looks like in your house, so it's ready for the photo.</p>
      <button class="btn ghost" type="button" data-close>Close</button>
    </div>
  </div>
</div>
"""

SITE_JS = """(function(){
  var V = {
    a: ['8:02. Shoes still off.', "You've said it four times.", "The 21-Day Morning Handover gets your kid running the morning on their own, without the reminders."],
    b: ['Every chart we tried died by week 2.', 'This one has an end date.', "The 21-Day Morning Handover hands one routine over to your kid in 21 days, then it's theirs."],
    c: ['&ldquo;It IS clean!&rdquo;', 'One photo ends the argument.', "The 21-Day Morning Handover uses one photo of &ldquo;done&rdquo; so there's nothing left to argue about."]
  };
  var q = new URLSearchParams(location.search), ac = (q.get("utm_content")||"").toLowerCase().replace(/^ad[-_ ]?/,"").charAt(0);
  try { var v = V[ac], h1 = document.getElementById("hero-h1");
    if (v && h1){ h1.innerHTML = '<span class="l1">'+v[0]+'</span> <span class="l2">'+v[1]+'</span>'; var l = document.getElementById("hero-lead"); if (l) l.innerHTML = v[2]; } } catch(e){}
  var C = window.MH || {}, P = {content_name:"The 21-Day Morning Handover", content_ids:"morning-handover", content_type:"product", value:C.value||27, currency:"USD"};
  function track(n, p, custom){ if (typeof fbq === "function") fbq(custom ? "trackCustom" : "track", n, p || {}); if (window.posthog && posthog.capture) posthog.capture(n, p || {}); }
  function once(el, cb){ if (!el) return; if (!("IntersectionObserver" in window)) { cb(); return; } var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if (e.isIntersecting){ cb(); io.disconnect(); } }); }, {threshold:0.5}); io.observe(el); }
  once(document.getElementById("price"), function(){ track("ViewContent", P); });
  var modal = document.getElementById("ea"), clicked = false, last = null;
  function open(btn){ last = btn; modal.hidden = false; document.body.classList.add("lock"); setTimeout(function(){ var i = document.getElementById("ea-email"); if (i) i.focus(); }, 30);
    if (!clicked){ clicked = true; track("ClickedEarlyAccess", P, true); } }
  function close(){ modal.hidden = true; document.body.classList.remove("lock"); if (last) last.focus(); }
  document.querySelectorAll("[data-ea]").forEach(function(b){ b.addEventListener("click", function(){ open(b); }); });
  document.querySelectorAll("[data-close]").forEach(function(b){ b.addEventListener("click", close); });
  modal.addEventListener("click", function(e){ if (e.target === modal) close(); });
  document.addEventListener("keydown", function(e){ if (e.key === "Escape" && !modal.hidden) close(); });
  var form = document.getElementById("ea-form"), sent = false;
  form.addEventListener("submit", function(e){
    e.preventDefault(); if (sent) return;
    var email = (form.email.value||"").trim(), routine = form.routine.value, err = document.getElementById("ea-err");
    if (!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(email)){ err.hidden = false; form.email.focus(); return; }
    err.hidden = true; sent = true;
    var props = {routine: routine || "(none)", angle: ac || "(none)"};
    if (window.posthog){ try { posthog.identify(email, {email: email, offer: "morning-handover", hardest_routine: routine || null, signup_angle: ac || null}); } catch(x){} }
    track("Lead", Object.assign({}, P, props));
    if (C.ghlWebhook){ try { fetch(C.ghlWebhook, {method:"POST", headers:{"Content-Type":"application/json"}, body: JSON.stringify({email: email, routine: routine, utm_content: q.get("utm_content")||"", offer: "morning-handover", tags: ["mh-early-access"]}), keepalive: true}); } catch(x){} }
    document.getElementById("ea-form-wrap").hidden = true; document.getElementById("ea-done").hidden = false;
  });
})();"""

CSS = """
:root{--bg:#FAF8F4;--ink:#1E1C19;--soft:#EFEBE4;--line:#E2DDD4;--mute:#6E675E;--dark:#2B2824}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font-family:Inter,system-ui,sans-serif;color:var(--ink);background:var(--bg);font-size:17px;line-height:1.6}
body.lock{overflow:hidden}
.wrap{max-width:640px;margin:0 auto;padding:0 22px}
.brand{padding:16px 0 0;font-family:"Instrument Serif",Georgia,serif;font-weight:700;font-size:20px;letter-spacing:.2px}
.kicker{text-transform:uppercase;letter-spacing:2.5px;font-size:12px;font-weight:600;color:var(--mute)}
h1,h2,h3{font-family:"Instrument Serif",Georgia,serif;font-weight:400;line-height:1.05;margin:0}
.hero{padding:34px 0 48px}
.hero h1{font-size:46px;margin:12px 0 16px}
.hero h1 .l2{font-style:italic;color:var(--mute)}
.lead{font-size:18px;margin:0 0 20px;color:#3a3631}
.bullets{list-style:none;padding:0;margin:0 0 24px}
.bullets li{position:relative;padding:12px 0 12px 32px;border-top:1px solid var(--line);font-size:16px}
.bullets li:last-child{border-bottom:1px solid var(--line)}
.bullets li:before{content:"";position:absolute;left:4px;top:19px;width:12px;height:12px;border:2px solid var(--ink);border-radius:50%}
.price-row{display:flex;align-items:baseline;gap:14px;flex-wrap:wrap;margin:0 0 16px}
.price{font-family:"Instrument Serif",Georgia,serif;font-size:52px;line-height:1}
.price small{font-family:Inter,sans-serif;font-size:13px;color:var(--mute);text-transform:uppercase;letter-spacing:1px}
.note{font-size:14px;color:var(--mute)}
.btn{display:block;width:100%;font:600 18px/1 Inter,sans-serif;background:var(--ink);color:#fff;border:0;border-radius:10px;padding:19px 22px;cursor:pointer;text-align:center;text-decoration:none}
.btn:hover{background:#000}.btn:focus-visible{outline:3px solid #b9b2a6;outline-offset:3px}
.btn.ghost{background:transparent;color:var(--ink);border:2px solid var(--ink);margin-top:10px}
.trust{text-align:center;font-size:13px;color:var(--mute);margin-top:10px}
.how{background:var(--soft);padding:48px 0}
.how h2{font-size:34px;margin-bottom:14px}
.phases{list-style:none;padding:0;margin:22px 0 26px;display:grid;gap:10px}
.phases li{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px 18px;display:grid;grid-template-columns:96px 1fr;column-gap:12px}
.phases span{grid-row:span 2;font-size:12px;text-transform:uppercase;letter-spacing:1.5px;color:var(--mute);font-weight:600;padding-top:6px}
.phases b{font-family:"Instrument Serif",Georgia,serif;font-weight:400;font-size:26px;line-height:1.1}
.phases em{font-style:normal;font-size:15px;color:#3a3631}
.modal{position:fixed;inset:0;background:rgba(30,28,25,.55);display:flex;align-items:flex-end;justify-content:center;z-index:20}
.modal[hidden]{display:none}
.sheet{position:relative;background:var(--bg);width:100%;max-width:520px;border-radius:18px 18px 0 0;padding:28px 22px 26px;max-height:92vh;overflow:auto}
.sheet h3{font-size:30px;margin:8px 0 10px}
.sheet p{font-size:15px;color:#3a3631;margin:0 0 16px}
.x{position:absolute;right:12px;top:10px;background:none;border:0;font-size:30px;line-height:1;color:var(--mute);cursor:pointer;padding:6px 10px}
label{display:block;font-size:14px;font-weight:600;margin:12px 0 6px}label small{font-weight:400;color:var(--mute)}
input,select{width:100%;font:16px Inter,sans-serif;padding:14px;border:1.5px solid #cfc8bc;border-radius:10px;background:#fff;color:var(--ink)}
input:focus,select:focus{outline:none;border-color:var(--ink)}
form .btn{margin-top:18px}
.err{color:#9b2c2c;font-size:14px;margin:8px 0 0}
.simple{padding:40px 0}.simple h1{font-size:40px;margin-bottom:12px}.simple h2{font-family:Inter,sans-serif;font-weight:600;font-size:18px;margin:24px 0 6px}
.meta{color:var(--mute);font-size:14px}
.foot{border-top:1px solid var(--line);color:var(--mute);font-size:13px;padding:24px 0 40px}
.foot a{color:var(--ink)}.foot p{margin:6px 0 0}
@media(min-width:700px){.hero{padding:48px 0 64px}.hero h1{font-size:64px}.modal{align-items:center}.sheet{border-radius:18px}}
@media(max-width:380px){.hero h1{font-size:40px}.price{font-size:46px}}
"""

M = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
PRIVACY = f"""<main class="simple"><div class="wrap"><h1>Privacy notice</h1>
<p>What we collect on this page, why, and your choices.</p><p class="meta">Last updated December 5, 2026 · Questions? {M}</p>
<h2>What we collect</h2><p>The email address you enter, your optional answer about which routine is hardest, and usage information such as pages viewed and which ad brought you here.</p>
<h2>How we use it</h2><p>To email you when {NAME} launches, to decide what to put in the product, and to measure our ads. We don't sell your information.</p>
<h2>Analytics and advertising</h2><p>We use PostHog to understand how visitors use this page and the Meta Pixel to measure our ads. You can manage cookies in your browser and ad preferences in your Meta account.</p>
<h2>Who we share it with</h2><p>PostHog (analytics), Meta (ad measurement), our email and customer tools, GitHub (hosting), and authorities where the law requires.</p>
<h2>Your rights</h2><p>You can ask us to access, correct or delete your information, or unsubscribe at any time, by emailing {M}.</p>
<h2>Children</h2><p>This page is for adults. If you believe a child has given us information, contact {M} and we'll delete it.</p>
</div></main>"""


def write(path, content):
    p = OUT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content)


VERSION = hashlib.md5((CSS + SITE_JS + CFG).encode()).hexdigest()[:8]
OUT.mkdir(parents=True, exist_ok=True)
write("styles.css", CSS)
write("site.js", SITE_JS)
write("config.js", CFG)
TITLE = f"{NAME} | Parenting Compass"
DESC = "Mornings without repeating yourself. A printable 21-day system that hands the morning routine over to your kid."
write("index.html", page(TITLE, DESC, INDEX, scripts=f'<script src="{BASE}/site.js?v={VERSION}"></script>'))
write("privacy/index.html", page(f"Privacy | {NAME}", "Privacy notice", PRIVACY))
if DOMAIN:
    write("CNAME", DOMAIN)
    write(".nojekyll", "")
print("built", OUT, "version", VERSION)
