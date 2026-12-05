"""Build The Magnetic Wife v2 (desire-led) early-access page (Stage 2 smoke test).

Run:  python3 mw/build.py
Edit pixel and webhook settings in mw/config.js.

Served at happyspousehappyhouse.love/magnetic-wife/ (built into docs/magnetic-wife/).
Ads link with ?utm_content=a (His Favorite Person) or ?utm_content=b (Do less, be cherished more);
the page swaps its headline to match.
"""
import hashlib
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent
BASE = "/magnetic-wife"
OUT = ROOT.parent / "docs" / "magnetic-wife"
EMAIL = "slavacreatives@gmail.com"
OFFER = "magnetic-wife-v2"
NAME = "The Magnetic Wife"

CFG = (ROOT / "config.js").read_text()
PID = (re.search(r'pixelId:\s*"(\d*)"', CFG) or [None, ""])[1]

POSTHOG = """<script>
!function(t,e){var o,n,p,r;e.__SV||(window.posthog=e,e._i=[],e.init=function(i,s,a){function g(t,e){var o=e.split(".");2==o.length&&(t=t[o[0]],e=o[1]),t[e]=function(){t.push([e].concat(Array.prototype.slice.call(arguments,0)))}}(p=t.createElement("script")).type="text/javascript",p.crossOrigin="anonymous",p.async=!0,p.src=s.api_host.replace(".i.posthog.com","-assets.i.posthog.com")+"/static/array.js",(r=t.getElementsByTagName("script")[0]).parentNode.insertBefore(p,r);var u=e;for(void 0!==a?u=e[a]=[]:a="posthog",u.people=u.people||[],u.toString=function(t){var e="posthog";return"posthog"!==a&&(e+="."+a),t||(e+=" (stub)"),e},u.people.toString=function(){return u.toString(1)+".people (stub)"},o="init capture register register_once unregister opt_out_capturing has_opted_out_capturing opt_in_capturing reset isFeatureEnabled getFeatureFlag onFeatureFlags identify alias people.set set_config startSessionRecording stopSessionRecording".split(" "),n=0;n<o.length;n++)g(u,o[n]);e._i.push([i,s,a])},e.__SV=1)}(document,window.posthog||[]);
posthog.init('phc_u4yTJdPRtrfErK5gcQgZyzvfGNVhX7j3mkUykJiTHY9i',{api_host:'https://us.i.posthog.com',defaults:'2025-05-24',person_profiles:'identified_only',capture_pageview:true,capture_pageleave:true});
posthog.register({offer:'magnetic-wife-v2'});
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


def page(title, desc, body, scripts=""):
    v = VERSION
    return f"""<!doctype html>
<html lang="en-US"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
{FONTS}
<link rel="stylesheet" href="{BASE}/styles.css?v={v}">
<script src="{BASE}/config.js?v={v}"></script>
{PIXEL}
{POSTHOG}
</head><body>
<div class="brand"><div class="wrap">The Magnetic Wife</div></div>
{body}
<footer class="foot"><div class="wrap">
<a href="{BASE}/privacy/">Privacy</a> · <a href="mailto:{EMAIL}">{EMAIL}</a>
<p>This is a relationship guide, not therapy or counseling. Every marriage is different, and results vary.</p>
</div></footer>
{scripts}
</body></html>"""


CTA = '<button class="btn" type="button" data-ea>Get early access at $27 →</button>'

INDEX = f"""
<header class="hero" id="top"><div class="wrap hero-grid"><div class="hero-copy">
  <div class="kicker">For married women who want to feel pursued again</div>
  <h1 id="hero-h1"><span class="l1">Be his favorite person again.</span> <span class="l2">By doing less, not more.</span></h1>
  <p class="lead" id="hero-lead">{NAME} is a 21-day plan for wives who want to feel cherished and pursued again. It's built on small daily moves, not grand gestures or hard talks.</p>
  <ul class="bullets">
    <li><b>The Receive Shift.</b> Three weeks, three moves: hand back, light up, then ask and receive. About 10 minutes a day.</li>
    <li><b>One small move a day.</b> Nothing he has to read, agree to or even know about.</li>
    <li><b>Words that land.</b> What to say instead of reminding, hinting or correcting, so asking feels like flirting, not managing.</li>
  </ul>
  {CTA}
  <div class="trust">$27, one-time · PDF guide and printables · Launches in about seven days · No payment today</div>
</div>
<aside class="phone" aria-label="Illustration of the kind of messages the plan is about">
  <div class="p-top"><span>9:41</span><span>Messages</span></div>
  <div class="note-card"><div class="n-head"><b>Him ♥</b><i>12:14 PM</i></div><p>Thinking about you. Friday is handled, so don't plan a thing.</p></div>
  <div class="note-card"><div class="n-head"><b>Him ♥</b><i>4:52 PM</i></div><p>Picking up dinner. Sit down when you get home, I've got the kids.</p></div>
  <div class="note-card dim"><div class="n-head"><b>Him ♥</b><i>9:30 PM</i></div><p>Still can't believe you married me.</p></div>
  <div class="p-cap">The small moments the plan is built around</div>
</aside>
</div></header>

<section class="want"><div class="wrap">
  <h2>The marriage you want is made of small moments.</h2>
  <ul class="hearts">
    <li>He texts at lunch, just because.</li>
    <li>He plans Friday night, and all you do is show up.</li>
    <li>A kiss in the kitchen while the pasta boils.</li>
    <li>Coffee on your nightstand that you didn't ask for.</li>
    <li>“I'll handle it.” And he does.</li>
    <li>Laughing in the car like you're 25 again.</li>
  </ul>
  <p class="punch">None of these are grand gestures. <span>They're the moments that decide how a marriage feels.</span></p>
</div></section>

<section class="stat"><div class="wrap">
  <div class="kicker">Small moments aren't small</div>
  <div class="nums"><div><b>86%</b><span>couples who stayed married</span></div><div><b>33%</b><span>couples who divorced</span></div></div>
  <p>In a Gottman Institute study that followed newlyweds for six years, couples who stayed married turned toward each other's small bids for connection (a joke, a “look at this”, a hand on the back) 86% of the time. Couples who divorced did it 33% of the time.</p>
  <p class="src">Source: The Gottman Institute, “Turn Towards Instead of Away”.</p>
</div></section>

<section class="why"><div class="wrap">
  <h2>You didn't stop being magnetic. <em>You got promoted to manager.</em></h2>
  <p>Somewhere between the mortgage, the kids' schedules and the shared calendar, a lot of wives end up running the marriage. They plan the dates, send the reminders and fix how things get done. It comes from love. But nobody feels romantic toward their project manager, and when you carry everything, there's nothing left for him to step up to.</p>
  <p>We call it <b>Manager Mode</b>. It isn't a flaw in you. It's a habit, and habits can be handed back.</p>
  <h3 class="mini">What most wives try first</h3>
  <div class="fails">
    <div class="fail"><b>Plan more date nights</b><p>Lovely evenings, but you're still the one planning them.</p><i>Result: romance becomes one more job on your list.</i></div>
    <div class="fail"><b>Have “the talk”</b><p>It starts as a wish and lands as a list of complaints.</p><i>Result: he hears criticism, not an invitation.</i></div>
    <div class="fail"><b>Drop hints</b><p>Hints feel safe, but most men miss them.</p><i>Result: you feel unseen, and he has no idea why.</i></div>
    <div class="fail"><b>Read the “surrender” books</b><p>Some of it rings true, but the tone feels decades old.</p><i>Result: you put it down halfway through.</i></div>
    <div class="fail"><b>Try harder</b><p>More effort, more planning, more doing.</p><i>Result: more Manager Mode.</i></div>
  </div>
</div></section>

<section class="how" id="how"><div class="wrap">
  <div class="kicker">The method</div>
  <h2>The Receive Shift</h2>
  <p class="sub">Three weeks, three small moves. Each one gives him something to step up to.</p>
  <ol class="phases">
    <li><span>Week 1</span><b>Hand back</b><em>Give back one thing he can own, like the Saturday plan, the car or the grill, and don't correct how he does it. Make space before you ask for more.</em></li>
    <li><span>Week 2</span><b>Light up</b><em>Notice out loud what he gets right, and turn toward his small bids: the joke, the “look at this”, the hand on your back. Men move toward where they're appreciated.</em></li>
    <li><span>Week 3</span><b>Ask and receive</b><em>Say “I'd love…” instead of “Can you remember to…”. Then let him deliver, and say thank you without fixing it.</em></li>
  </ol>
  <div class="ft">
    <div class="ft-row ft-h"><span>From</span><span>To</span></div>
    <div class="ft-row"><span>The house manager</span><span>The woman he pursues</span></div>
    <div class="ft-row"><span>“Did you remember to…?”</span><span>“I'd love it if…”</span></div>
    <div class="ft-row"><span>Planning every date</span><span>Being taken out</span></div>
    <div class="ft-row"><span>Correcting how he does it</span><span>Thanking him for doing it</span></div>
    <div class="ft-row"><span>Running on empty by 9pm</span><span>Lighter, because you carry less</span></div>
  </div>
</div></section>

<section class="inside" id="inside"><div class="wrap">
  <h2>What's inside</h2>
  <div class="items">
    <div class="item"><div class="num">01</div><div><h3>The Magnetic Wife Blueprint <small>PDF guide</small></h3><p>Why the spark goes quiet, how Manager Mode creeps in, and the Receive Shift step by step, including what to do if nothing seems to change in week one.</p></div></div>
    <div class="item"><div class="num">02</div><div><h3>The 21-Day Receive Shift Kit <small>Printables</small></h3><p>One small move for each day, each under 10 minutes, with word-for-word phrases for handing back, appreciating, asking and receiving.</p></div></div>
    <div class="item"><div class="num">03</div><div><h3>The Receiving Journal <small>Printable</small></h3><p>Two minutes each night: what he did, what you let yourself receive, and what you'd love next. It's how you notice the change while it's happening.</p></div></div>
  </div>
</div></section>

<section class="notabout"><div class="wrap">
  <h2>What this is not</h2>
  <ul class="nots">
    <li>Not submission or “obeying”. You keep your voice, your opinions and your career.</li>
    <li>Not manipulation, “triggers” or secret texts. Nothing in it is a trick.</li>
    <li>Not playing hard to get with your own husband.</li>
    <li>Not doing more housework, or trying to be “less”.</li>
    <li>Not about fixing him.</li>
  </ul>
  <p class="punch">It's about making room for him to show up, <span>and letting yourself enjoy it.</span></p>
</div></section>

<section class="offer" id="offer"><div class="wrap">
  <div class="box">
    <div class="kicker">Early access</div>
    <h2 class="bh">{NAME}</h2>
    <ul class="stack">
      <li>The Magnetic Wife Blueprint</li>
      <li>The 21-Day Receive Shift Kit</li>
      <li>The Receiving Journal</li>
    </ul>
    <div class="price-row" id="price"><div class="price">$27 <small>one-time</small></div><div class="note">Launches in about seven days · 30-day refund after you buy</div></div>
    {CTA}
    <div class="trust">No payment today. Leave your email and we'll send it on launch day.</div>
  </div>
</div></section>

<section class="fit"><div class="wrap">
  <div class="cols">
    <div><h3>It's for you if</h3><ul><li>You're married or in a long-term relationship.</li><li>The marriage is good, but it feels more like logistics than romance.</li><li>You'd rather do less than more.</li><li>You can spare about 10 minutes a day for 21 days.</li></ul></div>
    <div><h3>It's not for you if</h3><ul><li>You're in crisis or thinking about separating. A couples counselor is the better first step.</li><li>You feel unsafe or controlled. Please contact the National Domestic Violence Hotline: 1-800-799-7233 or thehotline.org.</li><li>You want something for him to read. This is for you.</li></ul></div>
  </div>
</div></section>

<section class="faq"><div class="wrap">
  <h2>Questions</h2>
  <details><summary>Is this manipulative?</summary><p>No. There are no tricks, triggers or secret phrases. It's about appreciating what's real, asking for what you want, and letting yourself receive it.</p></details>
  <details><summary>Isn't this just “surrender to your husband”?</summary><p>No. You don't give up your voice or your opinions. You stop managing the parts of the marriage he can own, and you ask for more of what you'd love.</p></details>
  <details><summary>Will I have to do more?</summary><p>Less. Most of the daily moves take something off your plate rather than adding to it.</p></details>
  <details><summary>Does he need to do anything or read anything?</summary><p>No. The plan is for you. You're welcome to share it with him, and nothing in it is a secret.</p></details>
  <details><summary>What if he doesn't notice?</summary><p>Some husbands respond within days, while others take a couple of weeks. The Blueprint covers what to do if nothing seems to change by week two. Every marriage is different, and results vary.</p></details>
  <details><summary>Is it religious?</summary><p>No. It works for couples of any faith or none.</p></details>
  <details><summary>Why can't I buy it today?</summary><p>It's being finished and launches in about seven days. Leave your email and we'll send it to you as soon as it's ready, at $27.</p></details>
</div></section>

<section class="last"><div class="wrap">
  <p class="punch">You don't need to try harder. <span>You deserve to be pursued again.</span></p>
  {CTA}
</div></section>

<div class="sticky" id="sticky"><span>The Magnetic Wife · <b>$27</b></span><button class="btn sm" type="button" data-ea>Early access →</button></div>

<div class="modal" id="ea" role="dialog" aria-modal="true" aria-labelledby="ea-t" hidden>
  <div class="sheet">
    <button class="x" type="button" data-close aria-label="Close">×</button>
    <div id="ea-form-wrap">
      <div class="kicker">Early access</div>
      <h3 id="ea-t">{NAME} launches in about seven days.</h3>
      <p>Leave your email and we'll send it to you on launch day, at $27. There's no payment now, and you can unsubscribe at any time.</p>
      <form id="ea-form" novalidate>
        <label for="ea-email">Email address</label>
        <input id="ea-email" name="email" type="email" autocomplete="email" required placeholder="you@example.com">
        <label for="ea-wish">Which would mean the most right now? <small>(optional)</small></label>
        <select id="ea-wish" name="wish">
          <option value="">Choose one</option>
          <option>He plans the dates</option>
          <option>He texts me just because</option>
          <option>He takes things off my plate</option>
          <option>We laugh together like we used to</option>
          <option>He tells me what he loves about me</option>
        </select>
        <p class="err" id="ea-err" hidden>Please enter a valid email address.</p>
        <button class="btn" type="submit">Save my spot →</button>
      </form>
    </div>
    <div id="ea-done" hidden>
      <div class="kicker">You're on the list</div>
      <h3>Thank you. Watch your inbox.</h3>
      <p>We'll email you the day {NAME} launches. Here's a free first move for tonight: tell him one thing he did today that you appreciated, out loud and with no “but” after it. Then just notice what happens.</p>
      <button class="btn ghost" type="button" data-close>Close</button>
    </div>
  </div>
</div>
"""

SITE_JS = """(function(){
  var V = {
    a: ['Be his favorite person again.', 'By doing less, not more.', "The Magnetic Wife is a 21-day plan for wives who want to feel cherished and pursued again. It's built on small daily moves, not grand gestures or hard talks."],
    b: ['Stop running the marriage.', 'Start being romanced in it.', "The Magnetic Wife helps you step out of &ldquo;Manager Mode&rdquo; in 21 days, so he plans, pursues and shows up, and you get to receive."]
  };
  var q = new URLSearchParams(location.search), ac = (q.get("utm_content")||"").toLowerCase().replace(/^ad[-_ ]?/,"").charAt(0);
  try { var v = V[ac], h1 = document.getElementById("hero-h1");
    if (v && h1){ h1.innerHTML = '<span class="l1">'+v[0]+'</span> <span class="l2">'+v[1]+'</span>'; var l = document.getElementById("hero-lead"); if (l) l.innerHTML = v[2]; } } catch(e){}
  var C = window.MW || {}, P = {content_name:"The Magnetic Wife", content_ids:"magnetic-wife-v2", content_type:"product", value:C.value||27, currency:"USD"};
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
    var email = (form.email.value||"").trim(), wish = form.wish.value, err = document.getElementById("ea-err");
    if (!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(email)){ err.hidden = false; form.email.focus(); return; }
    err.hidden = true; sent = true;
    var props = {wish: wish || "(none)", angle: ac || "(none)"};
    if (window.posthog){ try { posthog.identify(email, {email: email, offer: "magnetic-wife-v2", top_wish: wish || null, signup_angle: ac || null}); } catch(x){} }
    track("Lead", Object.assign({}, P, props));
    if (C.ghlWebhook){ try { fetch(C.ghlWebhook, {method:"POST", headers:{"Content-Type":"application/json"}, body: JSON.stringify({email: email, wish: wish, utm_content: q.get("utm_content")||"", offer: "magnetic-wife-v2", tags: ["mw2-early-access"]}), keepalive: true}); } catch(x){} }
    document.getElementById("ea-form-wrap").hidden = true; document.getElementById("ea-done").hidden = false;
  });
})();"""

CSS = """
:root{--bg:#FFF8ED;--ink:#382923;--soft:#F0E1CE;--line:#EAD8C2;--mute:#8A7262;--coral:#E88770;--honey:#E8B65C;--peach:#F4C5A5;--ct:#C25E47}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font-family:Inter,system-ui,sans-serif;color:var(--ink);background:var(--bg);font-size:17px;line-height:1.6}
body.lock{overflow:hidden}
.wrap{max-width:640px;margin:0 auto;padding:0 22px}
.brand{padding:16px 0 0;font-family:"Instrument Serif",Georgia,serif;font-size:21px;letter-spacing:.2px;color:var(--ink)}
.kicker{text-transform:uppercase;letter-spacing:2.5px;font-size:12px;font-weight:600;color:var(--ct)}
h1,h2,h3{font-family:"Instrument Serif",Georgia,serif;font-weight:400;line-height:1.05;margin:0}
.hero{padding:30px 0 48px}
.hero h1{font-size:46px;margin:12px 0 16px}
.hero h1 .l2{font-style:italic;color:var(--ct)}
.lead{font-size:18px;margin:0 0 20px;color:#4d3b33}
.bullets{list-style:none;padding:0;margin:0 0 24px}
.bullets li{position:relative;padding:12px 0 12px 32px;border-top:1px solid var(--line);font-size:16px}
.bullets li:last-child{border-bottom:1px solid var(--line)}
.bullets li:before{content:"\\2665";position:absolute;left:4px;top:11px;color:var(--coral);font-size:16px}
.btn{display:block;width:100%;font:700 18px/1 Inter,sans-serif;background:var(--coral);color:var(--ink);border:0;border-radius:999px;padding:20px 22px;cursor:pointer;text-align:center;text-decoration:none;box-shadow:0 8px 20px rgba(232,135,112,.3)}
.btn:hover{background:#e3765d}.btn:focus-visible{outline:3px solid var(--ink);outline-offset:3px}
.btn.ghost{background:transparent;color:var(--ink);border:2px solid var(--ink);box-shadow:none;margin-top:10px}
.trust{text-align:center;font-size:13px;color:var(--mute);margin-top:10px}
.phone{background:#fff;border:1px solid var(--line);border-radius:30px;padding:16px 14px 18px;box-shadow:0 22px 50px rgba(56,41,35,.12);margin-top:32px;max-width:360px;margin-left:auto;margin-right:auto}
.p-top{display:flex;justify-content:space-between;font-size:12px;font-weight:600;color:var(--mute);padding:0 6px 10px}
.note-card{background:var(--bg);border:1px solid var(--line);border-radius:16px;padding:10px 14px;margin-bottom:8px}
.note-card.dim{opacity:.75}
.n-head{display:flex;justify-content:space-between;font-size:13px}.n-head i{font-style:normal;color:var(--mute)}
.note-card p{margin:2px 0 0;font-size:15px;line-height:1.4}
.p-cap{text-align:center;font-size:12px;color:var(--mute);margin-top:8px;letter-spacing:.3px}
section{padding:52px 0}
h2{font-size:36px;margin:0 0 16px}
h2 em{color:var(--ct)}
.sub{color:var(--mute);margin:-6px 0 22px}
.punch{font-family:"Instrument Serif",Georgia,serif;font-size:28px;line-height:1.15;margin:22px 0 0}
.punch span{font-style:italic;color:var(--ct)}
.want{background:#fff}
.hearts{list-style:none;padding:0;margin:0}
.hearts li{position:relative;padding:10px 0 10px 32px;border-top:1px solid var(--line);font-size:16.5px}
.hearts li:before{content:"\\2665";position:absolute;left:4px;top:9px;color:var(--coral)}
.stat{background:var(--ink);color:#fff}
.stat .kicker{color:var(--peach)}
.nums{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:14px 0 18px}
.nums div{border:1px solid #5a463d;border-radius:14px;padding:16px 12px;text-align:center}
.nums b{display:block;font-family:"Instrument Serif",Georgia,serif;font-weight:400;font-size:52px;line-height:1;color:var(--honey)}
.nums div+div b{color:#cdb9ab}
.nums span{font-size:12px;text-transform:uppercase;letter-spacing:1px;color:#d9c8bb}
.stat p{color:#f1e5da;margin:0 0 10px}
.stat .src{font-size:13px;color:#bba696;margin:0}
.why p{margin:0 0 14px}
.mini{font-family:Inter,sans-serif;font-weight:600;font-size:18px;margin:30px 0 14px}
.fails{display:grid;gap:14px}
.fail{border-left:3px solid var(--coral);padding:2px 0 2px 16px}
.fail b{display:block;font-size:17px}
.fail p{margin:4px 0 0;font-size:15.5px;line-height:1.5}
.fail i{display:block;margin-top:6px;font-size:14.5px;color:var(--mute)}
.how{background:var(--soft)}
.phases{list-style:none;padding:0;margin:22px 0 26px;display:grid;gap:10px}
.phases li{background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px 18px;display:grid;grid-template-columns:86px 1fr;column-gap:12px}
.phases span{grid-row:span 2;font-size:12px;text-transform:uppercase;letter-spacing:1.5px;color:var(--ct);font-weight:700;padding-top:6px}
.phases b{font-family:"Instrument Serif",Georgia,serif;font-weight:400;font-size:28px;line-height:1.1}
.phases em{font-style:normal;font-size:15px;color:#4d3b33}
.ft{background:#fff;border:1px solid var(--line);border-radius:14px;overflow:hidden}
.ft-row{display:grid;grid-template-columns:1fr 1fr;border-top:1px solid var(--line)}
.ft-row:first-child{border-top:0}
.ft-row span{padding:11px 14px;font-size:15px}
.ft-row span:first-child{color:var(--mute);text-decoration:line-through;text-decoration-color:rgba(138,114,98,.5)}
.ft-row span:last-child{font-weight:600;border-left:1px solid var(--line)}
.ft-h span{text-decoration:none!important;font-size:12px;text-transform:uppercase;letter-spacing:1.5px;font-weight:700;color:var(--ct)!important;background:var(--bg)}
.items .item{display:flex;gap:16px;padding:18px 0;border-top:1px solid var(--line)}
.num{font-family:"Instrument Serif",Georgia,serif;font-size:30px;line-height:1;color:var(--ct);min-width:36px}
.item h3{font-family:Inter,sans-serif;font-weight:600;font-size:18px;margin:0 0 4px}
.item h3 small{display:block;font-weight:400;font-size:13px;color:var(--mute);margin-top:2px}
.item p{margin:0;font-size:15.5px}
.notabout{background:#fff}
.nots{list-style:none;padding:0;margin:0}
.nots li{position:relative;padding:10px 0 10px 32px;border-top:1px solid var(--line);font-size:16px}
.nots li:before{content:"\\2715";position:absolute;left:6px;top:10px;color:var(--mute);font-weight:700}
.box{background:#fff;border:2px solid var(--coral);border-radius:20px;padding:26px 22px}
.bh{font-size:34px;margin:6px 0 12px}
.stack{list-style:none;padding:0;margin:0 0 18px}
.stack li{padding:9px 0 9px 28px;border-bottom:1px solid var(--line);position:relative;font-size:15.5px}
.stack li:before{content:"\\2665";position:absolute;left:2px;color:var(--coral)}
.price-row{display:flex;align-items:baseline;gap:14px;flex-wrap:wrap;margin:0 0 16px}
.price{font-family:"Instrument Serif",Georgia,serif;font-size:56px;line-height:1}
.price small{font-family:Inter,sans-serif;font-size:13px;color:var(--mute);text-transform:uppercase;letter-spacing:1px}
.note{font-size:14px;color:var(--mute)}
.fit .cols{display:grid;gap:22px}
.fit h3{font-family:Inter,sans-serif;font-weight:600;font-size:18px;margin:0 0 8px}
.fit ul{margin:0;padding-left:20px}.fit li{margin:4px 0;font-size:15.5px}
details{border-top:1px solid var(--line);padding:14px 0}details:last-of-type{border-bottom:1px solid var(--line)}
summary{cursor:pointer;font-weight:600;list-style:none;font-size:16px}
summary::-webkit-details-marker{display:none}
summary:after{content:"+";float:right;color:var(--coral)}details[open] summary:after{content:"\\2013"}
details p{margin:8px 0 0;font-size:15.5px}
.last{background:var(--soft)}.last .punch{margin:0 0 20px}
.sticky{position:fixed;left:0;right:0;bottom:0;background:var(--ink);color:#fff;display:flex;justify-content:space-between;align-items:center;padding:10px 16px;gap:10px;transform:translateY(110%);transition:transform .25s;z-index:10;font-size:15px}
.sticky.on{transform:none}
.btn.sm{width:auto;font-size:15px;padding:11px 18px;box-shadow:none}
.modal{position:fixed;inset:0;background:rgba(56,41,35,.55);display:flex;align-items:flex-end;justify-content:center;z-index:20}
.modal[hidden]{display:none}
.sheet{position:relative;background:var(--bg);width:100%;max-width:520px;border-radius:20px 20px 0 0;padding:28px 22px 26px;max-height:92vh;overflow:auto}
.sheet h3{font-size:30px;margin:8px 0 10px}
.sheet p{font-size:15px;color:#4d3b33;margin:0 0 16px}
.x{position:absolute;right:12px;top:10px;background:none;border:0;font-size:30px;line-height:1;color:var(--mute);cursor:pointer;padding:6px 10px}
label{display:block;font-size:14px;font-weight:600;margin:12px 0 6px}label small{font-weight:400;color:var(--mute)}
input,select{width:100%;font:16px Inter,sans-serif;padding:14px;border:1.5px solid #d9c6b2;border-radius:12px;background:#fff;color:var(--ink)}
input:focus,select:focus{outline:none;border-color:var(--coral)}
form .btn{margin-top:18px}
.err{color:#9b2c2c;font-size:14px;margin:8px 0 0}
.simple{padding:40px 0}.simple h1{font-size:40px;margin-bottom:12px}.simple h2{font-family:Inter,sans-serif;font-weight:600;font-size:18px;margin:24px 0 6px}
.meta{color:var(--mute);font-size:14px}
.foot{border-top:1px solid var(--line);color:var(--mute);font-size:13px;padding:24px 0 90px}
.foot a{color:var(--ink)}.foot p{margin:6px 0 0}
@media(min-width:700px){.fit .cols{grid-template-columns:1fr 1fr}.fails{grid-template-columns:1fr 1fr}.sticky{display:none}h2{font-size:42px}.hero{padding:48px 0 64px}.hero h1{font-size:64px}.modal{align-items:center}.sheet{border-radius:20px}}
@media(min-width:900px){
 .wrap{max-width:1080px}
 .hero-grid{display:grid;grid-template-columns:1.15fr .85fr;gap:56px;align-items:center}
 .phone{margin-top:0}
 .hero .btn{max-width:420px}.hero .trust{text-align:left}
 .want .wrap,.faq .wrap,.last .wrap,.why .wrap,.notabout .wrap,.stat .wrap{max-width:780px}
 .hearts{display:grid;grid-template-columns:1fr 1fr;column-gap:28px}
 .fails{grid-template-columns:repeat(3,1fr);gap:22px}
 .phases{grid-template-columns:repeat(3,1fr)}
 .phases li{grid-template-columns:1fr}.phases span{grid-row:auto;padding:0 0 6px}
 .items{display:grid;grid-template-columns:repeat(3,1fr);column-gap:32px}
 .items .item{flex-direction:column;gap:8px}
 .offer .wrap{max-width:620px}
 .fit .wrap{max-width:860px}
 .last .btn{max-width:420px}
 .punch{font-size:34px}
}
@media(max-width:380px){.hero h1{font-size:40px}.price{font-size:46px}.nums b{font-size:44px}}
"""

M = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
PRIVACY = f"""<main class="simple"><div class="wrap"><h1>Privacy notice</h1>
<p>What we collect on this page, why, and your choices.</p><p class="meta">Last updated December 5, 2026 · Questions? {M}</p>
<h2>What we collect</h2><p>The email address you enter, your optional answer about what would mean the most to you, and usage information such as pages viewed and which ad brought you here.</p>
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


VERSION = hashlib.md5((CSS + SITE_JS + CFG + INDEX).encode()).hexdigest()[:8]
OUT.mkdir(parents=True, exist_ok=True)
write("styles.css", CSS)
write("site.js", SITE_JS)
write("config.js", CFG)
TITLE = f"{NAME} | Be his favorite person again"
DESC = "A 21-day plan for wives who want to feel cherished and pursued again, by doing less, not more."
write("index.html", page(TITLE, DESC, INDEX, scripts=f'<script src="{BASE}/site.js?v={VERSION}"></script>'))
write("privacy/index.html", page(f"Privacy | {NAME}", "Privacy notice", PRIVACY))
print("built", OUT, "version", VERSION)
