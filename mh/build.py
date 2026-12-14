"""Build The 21-Day Morning Handover early-access page (Stage 2 smoke test).

Run:  python3 mh/build.py
Edit pixel and webhook settings in mh/config.js.

BASE is the path the site is served under:
  "/mornings"  -> happyspousehappyhouse.love/mornings/ (built into docs/mornings/)
  ""           -> its own subdomain (set OUT to that repo's docs/ and DOMAIN to the subdomain)
"""
import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parent.parent))
from pinterest_tag import PINTEREST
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
<html lang="en-GB"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
{FONTS}
<link rel="stylesheet" href="{BASE}/styles.css?v={v}">
<script src="{BASE}/config.js?v={v}"></script>
{PIXEL}
{PINTEREST}
{POSTHOG}
{extra_head}
</head><body>
<div class="brand"><div class="wrap">Parenting Compass</div></div>
{body}
<footer class="foot"><div class="wrap">
<a href="{BASE}/privacy/">Privacy</a> · <a href="mailto:{EMAIL}">{EMAIL}</a>
<p>This is a parenting guide, not professional advice. Results will vary from family to family.</p>
</div></footer>
{scripts}
</body></html>"""


CTA = '<button class="btn" type="button" data-ea>Get early access at $27 →</button>'

INDEX = f"""
<header class="hero" id="top"><div class="wrap hero-grid"><div class="hero-copy">
  <div class="kicker">For parents of children aged 5–10</div>
  <h1 id="hero-h1"><span class="l1">Mornings without repeating yourself.</span> <span class="l2">In 21 days.</span></h1>
  <p class="lead" id="hero-lead">{NAME} moves the morning routine from you to your child, step by step, until they can do it on their own.</p>
  <ul class="bullets" id="bullets">
    <li><b>The 21-day handover.</b> On Day 1 you do it together. On Days 2–5 you coach. From Day 6, they run it while you watch.</li>
    <li><b>The Picture of Done.</b> One photo of ‘ready for school’ ends the ‘but I did it!’ argument.</li>
    <li><b>One graduation prize.</b> No sticker charts and no paying for chores. One reward on Day 21, and the habit stays.</li>
  </ul>
  {CTA}
  <div class="trust">$27, one-off · Printable PDF · Launches in about seven days · No payment today</div>
</div>
<aside class="tracker" aria-label="Example 21-day tracker">
  <div class="t-head"><span>My Morning Handover</span><small>21-day tracker</small></div>
  <div class="t-phase"><b>I do</b><i>Day 1</i></div>
  <div class="t-row"><span class="d done">1</span></div>
  <div class="t-phase"><b>We do</b><i>Days 2–5</i></div>
  <div class="t-row"><span class="d done">2</span><span class="d done">3</span><span class="d done">4</span><span class="d done">5</span></div>
  <div class="t-phase"><b>You do</b><i>Days 6–21</i></div>
  <div class="t-row wrapr"><span class="d done">6</span><span class="d done">7</span><span class="d now">8</span><span class="d">9</span><span class="d">10</span><span class="d">11</span><span class="d">12</span><span class="d">13</span><span class="d">14</span><span class="d">15</span><span class="d">16</span><span class="d">17</span><span class="d">18</span><span class="d">19</span><span class="d">20</span><span class="d grad">21</span></div>
  <div class="t-done"><div class="ph">Picture of Done</div><ul><li>Dressed</li><li>Teeth brushed</li><li>Shoes on</li><li>School bag by the door</li></ul></div>
</aside>
</div></header>

<section class="familiar"><div class="wrap">
  <h2>Does any of this sound like your mornings?</h2>
  <ul class="checks">
    <li>Saying ‘shoes on’ four times while the clock ticks past 8am.</li>
    <li>A school bag on the hall floor with last night's homework still inside.</li>
    <li>‘I forgot’, about the same thing as yesterday and the day before.</li>
    <li>Doing it yourself because asking takes longer.</li>
    <li>Snapping in the car, then feeling guilty about it at the school gate.</li>
    <li>A sticker chart still on the fridge, with the last sticker three weeks old.</li>
  </ul>
  <p class="punch">You're not doing it wrong. <span>You're doing it all.</span> You've become the family's memory, and every routine only happens while you're reminding everyone.</p>
</div></section>

<section class="tried"><div class="wrap">
  <h2>What most parents try</h2>
  <p class="sub">Each one makes sense, and each one stops working, usually within two weeks.</p>
  <div class="fails">
    <div class="fail"><b>Sticker and reward charts</b><p>Exciting for a week. Then the stickers fall behind, nobody checks, and the chart becomes part of the wallpaper.</p><i>Result: back to reminding by week two.</i></div>
    <div class="fail"><b>Paying for chores</b><p>It works until the question becomes ‘What will you pay me?’ After that, nothing happens without a price.</p><i>Result: you've taught a deal, not a habit.</i></div>
    <div class="fail"><b>Reminding and nagging</b><p>Each reminder works today, but it teaches them they don't need to remember tomorrow.</p><i>Result: their memory lives in your voice.</i></div>
    <div class="fail"><b>Doing it yourself</b><p>It is faster this morning, and slower every morning after, because they never get the practice.</p><i>Result: you carry the routine for years.</i></div>
    <div class="fail"><b>Chore apps</b><p>Points and games on a screen, another subscription and one more thing for you to manage.</p><i>Result: more screen time, same mornings.</i></div>
  </div>
  <p class="punch">A chart shows the tasks. <span>Nothing hands them over.</span></p>
</div></section>

<section class="how" id="how"><div class="wrap">
  <h2>The 21-Day Morning Handover</h2>
  <p class="sub">Three simple shifts that move the routine from you to them, with a finish line.</p>
  <ol class="phases">
    <li><span>Day 1</span><b>I do</b><em>You run the morning together, step by step, and take the Picture of Done: a photo of what ‘ready for school’ looks like in your house.</em></li>
    <li><span>Days 2–5</span><b>We do</b><em>They lead and you coach from the side. Pushback usually peaks on Day 3, so the playbook gives you the exact words to use.</em></li>
    <li><span>Days 6–21</span><b>You do</b><em>They run it. You stop reminding and simply check the photo, not your child.</em></li>
  </ol>
  <div class="shifts">
    <div><b>Why the photo matters</b><p>Most morning arguments are about what ‘done’ means. A photo settles it before the argument starts, and even a six-year-old can check it on their own.</p></div>
    <div><b>Why one prize, not many</b><p>Ongoing rewards have to keep getting bigger to keep working. One graduation prize on Day 21 marks the finish, and the routine becomes ‘just what we do’.</p></div>
    <div><b>Why 21 days</b><p>It is long enough for the routine to stick and short enough for you both to see the end. Charts fail partly because they never end.</p></div>
  </div>
</div></section>

<section class="inside" id="inside"><div class="wrap">
  <h2>What's inside</h2>
  <div class="items">
    <div class="item"><div class="num">01</div><div><h3>The Morning Handover Playbook <small>Printable PDF</small></h3><p>All 21 days, phase by phase: what to do, what to say and what to watch for. It also shows how to adapt the steps for a five-year-old or a ten-year-old, and for siblings.</p></div></div>
    <div class="item"><div class="num">02</div><div><h3>The Morning Kit <small>Printables</small></h3><p>A Picture of Done card, step-by-step routine strips for the door or fridge, and a one-page 21-day tracker for your child to tick off.</p></div></div>
    <div class="item"><div class="num">03</div><div><h3>Day-3 Pushback Scripts <small>Word for word</small></h3><p>What to say to ‘I don't want to’, ‘You do it’, stalling and tears, without bribes, threats or doing it for them.</p></div></div>
    <div class="item"><div class="num">04</div><div><h3>Graduation Certificate <small>Printable</small></h3><p>For Day 21, with the one prize you choose together on Day 1.</p></div></div>
  </div>
</div></section>

<section class="time"><div class="wrap">
  <h2>What it takes from you</h2>
  <div class="eq">
    <div><b>20 min</b><span>to read tonight</span></div>
    <div><b>~10 min</b><span>extra on Days 1–5</span></div>
    <div><b>1 photo</b><span>to check on Days 6–21</span></div>
  </div>
  <p>Most of the work happens in the first five mornings. After that, your job is to look at the photo and say ‘well done’.</p>
</div></section>

<section class="offer" id="offer"><div class="wrap">
  <div class="box">
    <div class="kicker">Early access</div>
    <h2 class="bh">{NAME}</h2>
    <ul class="stack">
      <li>The Morning Handover Playbook</li>
      <li>The Morning Kit (photo card, routine strips, 21-day tracker)</li>
      <li>Day-3 Pushback Scripts</li>
      <li>Graduation Certificate</li>
    </ul>
    <div class="price-row" id="price"><div class="price">$27 <small>one-off</small></div><div class="note">Launches in about seven days · 30-day refund after you buy</div></div>
    {CTA}
    <div class="trust">No payment today. Leave your email address and we'll send it to you on launch day.</div>
  </div>
</div></section>

<section class="fit"><div class="wrap">
  <div class="cols">
    <div><h3>It's for you if</h3><ul><li>Your child is roughly 5 to 10 years old.</li><li>Your mornings only work if you keep reminding.</li><li>You've tried charts and they fizzled out.</li><li>You can give the first five mornings a little extra time.</li></ul></div>
    <div><h3>It's not for you if</h3><ul><li>You want an app to do it for you.</li><li>You need help with a diagnosed condition. Please speak to your child's doctor or a specialist first.</li><li>You want instant results with no effort on Days 1–5.</li></ul></div>
  </div>
</div></section>

<section class="faq"><div class="wrap">
  <h2>Questions</h2>
  <details><summary>How much time does it take each day?</summary><p>About 10 extra minutes on Days 1–5. From Day 6, just a quick look at the photo.</p></details>
  <details><summary>Does it work for both a five-year-old and a ten-year-old?</summary><p>Yes. The playbook shows you how to simplify the steps for younger children and give older ones more responsibility.</p></details>
  <details><summary>I have more than one child. Does it still work?</summary><p>Yes. Run the handover for each child over the same 21 days, each with their own Picture of Done and tracker.</p></details>
  <details><summary>We've tried everything. Why would this be any different?</summary><p>Most systems add more rewards or more reminders. This one takes you out of the routine step by step, with a clear finish line.</p></details>
  <details><summary>Why can't I buy it today?</summary><p>It's being finalised and launches in about seven days. Leave your email address and we'll send it to you as soon as it's ready.</p></details>
  <details><summary>Is it only for mornings?</summary><p>It starts with mornings because that's where most of the stress is. Once mornings are sorted, the same three steps work for bedtime and tidying up.</p></details>
</div></section>

<section class="last"><div class="wrap">
  <p class="punch">You don't need a better chart. <span>You need a handover.</span></p>
  {CTA}
</div></section>

<div class="sticky" id="sticky"><span>Morning Handover · <b>$27</b></span><button class="btn sm" type="button" data-ea>Early access →</button></div>

<div class="modal" id="ea" role="dialog" aria-modal="true" aria-labelledby="ea-t" hidden>
  <div class="sheet">
    <button class="x" type="button" data-close aria-label="Close">×</button>
    <div id="ea-form-wrap">
      <div class="kicker">Early access</div>
      <h3 id="ea-t">{NAME} launches in about seven days.</h3>
      <p>Leave your email address and we'll send it to you on launch day, at $27. There's no payment now, and you can unsubscribe at any time.</p>
      <form id="ea-form" novalidate>
        <label for="ea-email">Email address</label>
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
        <p class="err" id="ea-err" hidden>Please enter a valid email address.</p>
        <button class="btn" type="submit">Save my spot →</button>
      </form>
    </div>
    <div id="ea-done" hidden>
      <div class="kicker">You're on the list</div>
      <h3>Thank you. Keep an eye on your inbox.</h3>
      <p>We'll email you on the day {NAME} launches. Here's a free first step for tonight: decide what ‘ready for school’ looks like in your house, so you're set for the photo.</p>
      <button class="btn ghost" type="button" data-close>Close</button>
    </div>
  </div>
</div>
"""

SITE_JS = """(function(){
  var V = {
    a: ['8:02. Shoes still off.', "You've said it four times.", "The 21-Day Morning Handover gets your child through the morning routine on their own, without the reminders."],
    b: ['Every chart we tried died by week two.', 'This one has an end date.', "The 21-Day Morning Handover hands one routine over to your child in 21 days. After that, it's theirs."],
    c: ['&lsquo;It IS clean!&rsquo;', 'One photo ends the argument.', "The 21-Day Morning Handover uses one photo of &lsquo;done&rsquo;, so there's nothing left to argue about."]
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
  var sticky = document.getElementById("sticky"), hero = document.getElementById("top"), offer = document.getElementById("offer");
  if (sticky && hero && "IntersectionObserver" in window){ var ho = false, oi = false; function upd(){ sticky.classList.toggle("on", ho && !oi); }
    new IntersectionObserver(function(es){ ho = !es[0].isIntersecting; upd(); }).observe(hero);
    if (offer) new IntersectionObserver(function(es){ oi = es[0].isIntersecting; upd(); }).observe(offer); }
  once(document.getElementById("how"), function(){ if (window.posthog && posthog.capture) posthog.capture("ReachedMechanism", P); });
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
.how{background:var(--soft)}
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

section{padding:52px 0}
h2{font-size:36px;margin:0 0 16px}
.sub{color:var(--mute);margin:-6px 0 22px}
.punch{font-family:"Instrument Serif",Georgia,serif;font-size:28px;line-height:1.15;margin:22px 0 0}
.punch span{font-style:italic;color:var(--mute)}
.familiar{background:#fff}
.checks{list-style:none;padding:0;margin:0}
.checks li{position:relative;padding:10px 0 10px 32px;border-top:1px solid var(--line);font-size:16px}
.checks li:before{content:"\\2713";position:absolute;left:4px;top:9px;font-weight:700}
.fails{display:grid;gap:14px}
.fail{border-left:3px solid var(--ink);padding:2px 0 2px 16px}
.fail b{display:block;font-size:17px}
.fail b:before{content:"\\2715  ";color:var(--mute)}
.fail p{margin:4px 0 0;font-size:15.5px;line-height:1.5}
.fail i{display:block;margin-top:6px;font-size:14.5px;color:var(--mute)}
.shifts{display:grid;gap:12px}
.shifts div{border-top:1px solid #d8d2c7;padding-top:12px}
.shifts b{display:block;font-size:16px}.shifts p{margin:4px 0 0;font-size:15.5px}
.items .item{display:flex;gap:16px;padding:18px 0;border-top:1px solid var(--line)}
.num{font-family:"Instrument Serif",Georgia,serif;font-size:30px;line-height:1;color:var(--mute);min-width:36px}
.item h3{font-family:Inter,sans-serif;font-weight:600;font-size:18px;margin:0 0 4px}
.item h3 small{display:block;font-weight:400;font-size:13px;color:var(--mute);margin-top:2px}
.item p{margin:0;font-size:15.5px}
.time{background:var(--dark);color:#fff}.time h2{color:#fff}
.eq{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:6px 0 18px}
.eq div{border:1px solid #4a463f;border-radius:12px;padding:14px 10px;text-align:center}
.eq b{display:block;font-family:"Instrument Serif",Georgia,serif;font-weight:400;font-size:30px;line-height:1.05}
.eq span{font-size:12px;color:#bdb6aa;text-transform:uppercase;letter-spacing:1px}
.time p{color:#ddd7cd;margin:0}
.box{background:#fff;border:1.5px solid var(--ink);border-radius:16px;padding:26px 22px}
.bh{font-size:32px;margin:6px 0 12px}
.stack{list-style:none;padding:0;margin:0 0 18px}
.stack li{padding:9px 0 9px 28px;border-bottom:1px solid var(--line);position:relative;font-size:15.5px}
.stack li:before{content:"\\2713";position:absolute;left:2px;font-weight:700}
.fit .cols{display:grid;gap:22px}
.fit h3{font-family:Inter,sans-serif;font-weight:600;font-size:18px;margin:0 0 8px}
.fit ul{margin:0;padding-left:20px}.fit li{margin:4px 0;font-size:15.5px}
details{border-top:1px solid var(--line);padding:14px 0}details:last-of-type{border-bottom:1px solid var(--line)}
summary{cursor:pointer;font-weight:600;list-style:none;font-size:16px}
summary::-webkit-details-marker{display:none}
summary:after{content:"+";float:right;color:var(--mute)}details[open] summary:after{content:"\\2013"}
details p{margin:8px 0 0;font-size:15.5px}
.last .punch{margin:0 0 20px}
.sticky{position:fixed;left:0;right:0;bottom:0;background:var(--ink);color:#fff;display:flex;justify-content:space-between;align-items:center;padding:10px 16px;gap:10px;transform:translateY(110%);transition:transform .25s;z-index:10;font-size:15px}
.sticky.on{transform:none}
.btn.sm{width:auto;font-size:15px;padding:11px 16px;background:#fff;color:var(--ink)}
.foot{padding-bottom:90px}
@media(min-width:700px){.shifts,.fit .cols{grid-template-columns:repeat(3,1fr)}.fit .cols{grid-template-columns:1fr 1fr}.fails{grid-template-columns:1fr 1fr}.sticky{display:none}h2{font-size:42px}}

.tracker{background:#fff;border:1px solid var(--line);border-radius:18px;padding:20px 20px 18px;box-shadow:0 18px 40px rgba(30,28,25,.08);margin-top:30px}
.t-head{display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:2px 10px;border-bottom:1px solid var(--line);padding-bottom:10px;margin-bottom:8px}
.t-head span{font-family:"Instrument Serif",Georgia,serif;font-size:24px;line-height:1.1}.t-head small{font-size:12px;color:var(--mute);text-transform:uppercase;letter-spacing:1.2px}
.t-phase{display:flex;gap:8px;align-items:baseline;margin:12px 0 6px}.t-phase b{font-size:14px}.t-phase i{font-style:normal;font-size:12px;color:var(--mute)}
.t-row{display:flex;gap:7px;flex-wrap:wrap}
.d{width:32px;height:32px;border-radius:50%;border:1.5px solid #cfc8bc;display:flex;align-items:center;justify-content:center;font-size:12.5px;font-weight:600;color:var(--mute)}
.d.done{background:var(--ink);border-color:var(--ink);color:#fff}
.d.now{border:2px solid var(--ink);color:var(--ink)}
.d.grad{border-style:dashed;border-color:var(--ink);color:var(--ink)}
.t-done{margin-top:16px;background:var(--soft);border-radius:12px;padding:12px 14px}
.t-done .ph{font-size:12px;text-transform:uppercase;letter-spacing:1.2px;color:var(--mute);font-weight:600;margin-bottom:4px}
.t-done ul{margin:0;padding:0;list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:2px 10px}
.t-done li{font-size:14px;padding-left:20px;position:relative}.t-done li:before{content:"\\2713";position:absolute;left:0;font-weight:700}
@media(min-width:900px){
 .wrap{max-width:1080px}
 .hero-grid{display:grid;grid-template-columns:1.15fr .85fr;gap:56px;align-items:center}
 .tracker{margin-top:0}
 .hero .btn{max-width:420px}.hero .trust{text-align:left}
 .familiar .wrap,.faq .wrap,.last .wrap{max-width:760px}
 .checks{display:grid;grid-template-columns:1fr 1fr;column-gap:28px}
 .fails{grid-template-columns:repeat(3,1fr);gap:22px}
 .phases{grid-template-columns:repeat(3,1fr)}
 .phases li{grid-template-columns:1fr}.phases span{grid-row:auto;padding:0 0 6px}
 .how > .wrap > .btn,.last .btn{max-width:420px}
 .items{display:grid;grid-template-columns:1fr 1fr;column-gap:40px}
 .time .wrap{display:grid;grid-template-columns:1fr 1.3fr;gap:20px 48px;align-items:center}.time h2{grid-row:span 2;margin:0}.time .eq{margin:0}
 .offer .wrap{max-width:620px}
 .fit .wrap{max-width:860px}
 .punch{font-size:34px}
}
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
DESC = "Mornings without repeating yourself. A printable 21-day system that hands the morning routine over to your child."
write("index.html", page(TITLE, DESC, INDEX, scripts=f'<script src="{BASE}/site.js?v={VERSION}"></script>'))
write("privacy/index.html", page(f"Privacy | {NAME}", "Privacy notice", PRIVACY))
if DOMAIN:
    write("CNAME", DOMAIN)
    write(".nojekyll", "")
print("built", OUT, "version", VERSION)
