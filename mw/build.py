"""Build The Magnetic Wife v2 (desire-led) early-access page (Stage 2 smoke test).

Run:  python3 mw/build.py
Edit pixel and webhook settings in mw/config.js.

Served at happyspousehappyhouse.love/magnetic-wife/ (built into docs/magnetic-wife/).
Ads link with ?utm_content=a (His Favorite Person) or ?utm_content=b (Do less, be cherished more);
the page swaps its headline to match.
"""
import hashlib
import shutil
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

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">'


def page(title, desc, body, scripts=""):
    v = VERSION
    return f"""<!doctype html>
<html lang="en-US"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="https://happyspousehappyhouse.love{BASE}/img/hero.webp">
{FONTS}
<link rel="stylesheet" href="{BASE}/styles.css?v={v}">
<script src="{BASE}/config.js?v={v}"></script>
{PIXEL}
{POSTHOG}
</head><body>
{body}
<footer class="foot"><div class="wrap">
<b>The Magnetic Wife</b>
<p>This is a relationship guide, not therapy or counseling. Every marriage is different, and results vary. If you feel unsafe or controlled in your relationship, please contact the National Domestic Violence Hotline: 1-800-799-7233 or thehotline.org.</p>
<p><a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="{BASE}/privacy/">Privacy</a> · © 2026</p>
</div></footer>
{scripts}
</body></html>"""


def cta(text="Get early access for $27"):
    return f'<button class="btn" type="button" data-ea>{text}</button>'


MICRO = '<p class="micro">$27 once. No subscription. Launching in about 7 days, so no payment today.</p>'

INDEX = f"""
<a class="topbar" href="#guarantee">Early access · <b>$27 once</b> · full refund within 30 days</a>

<header class="hero" id="top"><div class="wrap c">
  <div class="kicker">For wives who miss being pursued</div>
  <p class="pre">You miss the texts at lunch. The Friday he planned.<br>The way he used to reach for you first.</p>
  <h1 id="hero-h1">Be his favorite person <mark>again</mark></h1>
  <p class="lead" id="hero-lead">A simple 21-day plan of small daily moves, built on relationship research from the Gottman Institute, UC Berkeley and Northwestern. About 10 minutes a day.</p>
  <p class="trio"><b>No hard talks. No “surrender”. Nothing he has to read.</b></p>
  {cta()}
  {MICRO}
  <img class="hero-img" src="{BASE}/img/hero.webp" srcset="{BASE}/img/hero-660.webp 660w, {BASE}/img/hero.webp 1320w" sizes="(max-width:700px) 100vw, 660px" width="660" height="480" alt="The Magnetic Wife Blueprint, the Receiving Journal, and a phone showing Day 15 of the plan">
  <p class="cap">A digital guide with printables. Open it on your phone or print it.</p>
</div></header>

<section class="alt"><div class="wrap">
  <div class="kicker">What you want</div>
  <h2>It isn't the big gestures. It's the small moments.</h2>
  <p class="sub">The marriage you want is made of things that take him ten seconds.</p>
  <div class="cards">
    <div class="sc">A text at lunch. Just because.</div>
    <div class="sc">Friday night planned. By him.</div>
    <div class="sc">A kiss in the kitchen while the pasta boils.</div>
    <div class="sc">“I'll handle it.” And he does.</div>
  </div>
  <p class="bold-line"><b>You haven't lost him.</b> You just got promoted to manager. Somewhere between the kids' schedules and the shared calendar, you started running the marriage, and nobody feels romantic toward their project manager.</p>
</div></section>

<section><div class="wrap">
  <div class="kicker">What most wives try</div>
  <h2>The usual fixes feel good for a week. Then you're planning again.</h2>
  <div class="xs">
    <div class="x"><b>More date nights.</b> Lovely evenings, but you're still the one booking the sitter.</div>
    <div class="x"><b>Having “the talk”.</b> It starts as a wish and lands as a list of complaints.</div>
    <div class="x"><b>Dropping hints.</b> They feel safe. Most men miss them, and you feel unseen.</div>
    <div class="x"><b>The “surrender” books.</b> Some of it rings true, but the tone feels decades old.</div>
    <div class="x"><b>Trying harder.</b> More planning, more doing. More Manager Mode.</div>
  </div>
</div></section>

<section class="alt" id="how"><div class="wrap">
  <div class="kicker">Why they stop working</div>
  <h2>Advice says “appreciate him more”. It doesn't tell you what to say.</h2>
  <div class="ba">
    <div class="ba-x"><div class="t">What you usually hear</div><p>“Show him more appreciation.”</p></div>
    <div class="ba-y"><div class="t">What the plan gives you</div><p>“I noticed you took the kids out this morning without me asking. Thank you. That felt really good.” <i>Then stop. No “but”.</i></p></div>
  </div>
  <p class="mid">The Magnetic Wife gives you the exact move for each day, in three steps we call <b>the Receive Shift</b>:</p>
  <ol class="steps">
    <li><span>1</span><div><b>Hand back</b> <em>Week 1</em><p>Give back one thing he can own, like the Saturday plan, the car or the grill, and don't correct how he does it.</p></div></li>
    <li><span>2</span><div><b>Light up</b> <em>Week 2</em><p>Notice out loud what he gets right, and turn toward his small bids: the joke, the “look at this”, the hand on your back.</p></div></li>
    <li><span>3</span><div><b>Ask and receive</b> <em>Week 3</em><p>Say “I'd love…” instead of “Can you remember to…”. Then let him deliver, and say thank you without fixing it.</p></div></li>
  </ol>
</div></section>

<section class="dark"><div class="wrap">
  <div class="kicker">Look inside</div>
  <h2>Ever asked where he wants to go for dinner and heard “I don't mind, wherever you want”?</h2>
  <p>So you pick. Again. And date night becomes one more thing you organized.</p>
  <p><b>There's another way. Here's how Day 15 starts.</b></p>
  <div class="sample">
    <div class="kicker">Sample move · Day 15</div>
    <h3>“Surprise me.”</h3>
    <div class="st"><div class="t">1. Say this</div><p class="q">“I'd love it if you took me out on Friday. You pick the place. Surprise me.”</p><p>Then change the subject. Don't offer options.</p></div>
    <p><b>Why it works:</b> you've asked for the feeling, not the logistics. Picking the place becomes his gift to you, not your task.</p>
    <h4>But what if he says “Just tell me where”?</h4>
    <div class="st lock"><div class="t">2. If he hands it back</div><p class="q">The exact line that keeps it his, without a standoff.</p><span class="tag">In the guide</span></div>
    <div class="st lock"><div class="t">3. When Friday comes</div><p class="q">How to receive it, even if the place isn't what you'd have picked.</p><span class="tag">In the guide</span></div>
  </div>
  <p class="covers">The other 20 days cover: handing back the plans · the weekend he runs · the compliment you used to deflect · what to say when he gets it “wrong” · asking for affection without hinting · the evening you stop being the one who remembers.</p>
  {cta("Show me the other 20 days")}
</div></section>

<section id="inside"><div class="wrap">
  <div class="kicker">What you get</div>
  <h2>Everything you need to be pursued again</h2>
  <div class="items">
    <div class="item"><span>1</span><div><b>The Magnetic Wife Blueprint</b><p>Why the spark goes quiet, how Manager Mode creeps in, and the Receive Shift step by step, including what to do if nothing seems to change by week two.</p></div></div>
    <div class="item"><span>2</span><div><b>The 21-Day Receive Shift Kit</b><p>One small move for each day, each under 10 minutes, with the exact words for handing back, appreciating, asking and receiving.</p></div></div>
    <div class="item"><span>3</span><div><b>The Receiving Journal</b><p>Two minutes each night: what he did, what you let yourself receive, and what you'd love next. It's how you notice the change while it's happening.</p></div></div>
  </div>
  <p class="anchor">All three for <b>$27 once</b>, less than one dinner out.</p>
</div></section>

<section class="gold" id="guarantee"><div class="wrap c">
  <div class="kicker">The guarantee</div>
  <h2>Try it for 30 days, or get every cent back</h2>
  <p>Do the 21 days. If you don't feel more pursued, email us within 30 days of buying and we'll refund you in full. No forms, and no questions.</p>
  {cta("Get early access for $27")}
</div></section>

<section><div class="wrap">
  <div class="kicker">The research</div>
  <h2>Built on what researchers at the Gottman Institute, UC Berkeley and Northwestern found</h2>
  <div class="res">
    <div class="r"><div class="u">The Gottman Institute</div><p class="f">Newlyweds followed for six years: couples who stayed married turned toward each other's small bids for connection <b>86%</b> of the time. Couples who divorced did it <b>33%</b> of the time.</p><p class="why">That's why the plan is built on small daily moments, not grand gestures.</p></div>
    <div class="r"><div class="u">UC Berkeley</div><p class="f">People who felt appreciated by their partner appreciated them more in return, and appreciative partners were more committed and more likely to still be together nine months later <span class="cite">(Gordon et al., 2012)</span>.</p><p class="why">That's Week 2, Light up: appreciation that travels both ways.</p></div>
    <div class="r"><div class="u">Northwestern University</div><p class="f">Three short writing exercises, 21 minutes in total over a year, stopped the usual decline in marital satisfaction among 120 couples <span class="cite">(Finkel et al., 2013)</span>.</p><p class="why">Small, structured steps can protect a marriage. You don't need months of sessions to start.</p></div>
  </div>
</div></section>

<section class="alt"><div class="wrap">
  <div class="kicker">Compare</div>
  <h2>You could spend months on this. Or 10 minutes a day for 21 days.</h2>
  <div class="tbl-wrap"><table class="cmp">
    <thead><tr><th></th><th>Marriage books</th><th>Couples counseling</th><th>Free advice online</th><th class="me">The Magnetic Wife</th></tr></thead>
    <tbody>
      <tr><td>Tells you what to say, word for word</td><td>Some</td><td>Some</td><td></td><td class="me">✓</td></tr>
      <tr><td>One small move a day, with an end date</td><td></td><td></td><td></td><td class="me">✓</td></tr>
      <tr><td>Works without him signing up</td><td>✓</td><td></td><td>✓</td><td class="me">✓</td></tr>
      <tr><td>About 10 minutes a day</td><td></td><td></td><td>Some</td><td class="me">✓</td></tr>
      <tr><td>Desire-led, not submission or tricks</td><td>Some</td><td>✓</td><td>Some</td><td class="me">✓</td></tr>
      <tr><td>Price</td><td>$15–25</td><td>Often $100–250 a session</td><td>Free, but scattered</td><td class="me"><b>$27 once</b></td></tr>
    </tbody>
  </table></div>
  {cta("Get the plan for $27")}
</div></section>

<section><div class="wrap">
  <h2>Before you sign up</h2>
  <details><summary>Is this manipulative?</summary><p>No. There are no tricks, triggers or secret phrases. It's about appreciating what's real, asking for what you want, and letting yourself receive it.</p></details>
  <details><summary>Isn't this just “surrender to your husband”?</summary><p>No. You keep your voice, your opinions and your career. You stop managing the parts of the marriage he can own, and you ask for more of what you'd love.</p></details>
  <details><summary>Does he need to do anything, or read anything?</summary><p>No. The plan is for you. You're welcome to share it with him, and nothing in it is a secret.</p></details>
  <details><summary>How much time does it take?</summary><p>About 10 minutes a day for 21 days, plus two minutes with the journal at night. Most moves take something off your plate rather than adding to it.</p></details>
  <details><summary>What if he doesn't notice?</summary><p>Some husbands respond within days, others take a couple of weeks. The Blueprint covers what to do if nothing seems to change by week two, and the 30-day refund covers you either way.</p></details>
  <details><summary>Who is it not for?</summary><p>If you're in crisis or thinking about separating, a couples counselor is the better first step. If you feel unsafe or controlled, please contact the National Domestic Violence Hotline: 1-800-799-7233 or thehotline.org.</p></details>
  <details><summary>Why can't I buy it today?</summary><p>It's being finished and launches in about 7 days. Leave your email and we'll send it to you on launch day at $27.</p></details>
</div></section>

<section class="dark final" id="offer"><div class="wrap c">
  <h2>Friday can go differently</h2>
  <ul class="recap">
    <li>The Magnetic Wife Blueprint</li>
    <li>The 21-Day Receive Shift Kit</li>
    <li>The Receiving Journal</li>
  </ul>
  <div class="price" id="price">$27</div>
  <p class="once">One payment. No subscription. Full refund within 30 days.</p>
  {cta("Yes, I want early access")}
  <p class="micro">Launching in about 7 days. Leave your email and we'll send it on launch day.</p>
</div></section>

<div class="sticky" id="sticky"><span>The Magnetic Wife · <b>$27</b></span><button class="btn sm" type="button" data-ea>Early access</button></div>

<div class="modal" id="ea" role="dialog" aria-modal="true" aria-labelledby="ea-t" hidden>
  <div class="sheet">
    <button class="xbtn" type="button" data-close aria-label="Close">×</button>
    <div id="ea-form-wrap">
      <div class="kicker">Early access</div>
      <h3 id="ea-t">{NAME} launches in about 7 days.</h3>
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
        <button class="btn" type="submit">Save my spot</button>
      </form>
    </div>
    <div id="ea-done" hidden>
      <div class="kicker">You're on the list</div>
      <h3>Thank you. Watch your inbox.</h3>
      <p>We'll email you the day {NAME} launches. Here's a free first move for tonight: tell him one thing he did today that you appreciated, out loud, with no “but” after it. Then just notice what happens.</p>
      <button class="btn ghost" type="button" data-close>Close</button>
    </div>
  </div>
</div>
"""

SITE_JS = """(function(){
  var V = {
    a: ['Be his favorite person <mark>again</mark>', null],
    b: ['Stop running the marriage. <mark>Start being romanced.</mark>', "A simple 21-day plan to step out of &ldquo;Manager Mode&rdquo;, so he plans, pursues and shows up. Built on research from the Gottman Institute, UC Berkeley and Northwestern. About 10 minutes a day."]
  };
  var q = new URLSearchParams(location.search), ac = (q.get("utm_content")||"").toLowerCase().replace(/^ad[-_ ]?/,"").charAt(0);
  try { var v = V[ac], h1 = document.getElementById("hero-h1");
    if (v && h1){ h1.innerHTML = v[0]; if (v[1]){ var l = document.getElementById("hero-lead"); if (l) l.innerHTML = v[1]; } } } catch(e){}
  var C = window.MW || {}, P = {content_name:"The Magnetic Wife", content_ids:"magnetic-wife-v2", content_type:"product", value:C.value||27, currency:"USD"};
  function track(n, p, custom){ if (typeof fbq === "function") fbq(custom ? "trackCustom" : "track", n, p || {}); if (window.posthog && posthog.capture) posthog.capture(n, p || {}); }
  function once(el, cb){ if (!el) return; if (!("IntersectionObserver" in window)) { cb(); return; } var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if (e.isIntersecting){ cb(); io.disconnect(); } }); }, {threshold:0.5}); io.observe(el); }
  once(document.getElementById("inside"), function(){ track("ViewContent", P); });
  once(document.getElementById("how"), function(){ if (window.posthog && posthog.capture) posthog.capture("ReachedMechanism", P); });
  once(document.getElementById("price"), function(){ if (window.posthog && posthog.capture) posthog.capture("ReachedFinalOffer", P); });
  var modal = document.getElementById("ea"), clicked = false, last = null;
  function open(btn){ last = btn; modal.hidden = false; document.body.classList.add("lock"); setTimeout(function(){ var i = document.getElementById("ea-email"); if (i) i.focus(); }, 30);
    if (!clicked){ clicked = true; track("ClickedEarlyAccess", Object.assign({button: (btn.textContent||"").trim()}, P), true); } }
  function close(){ modal.hidden = true; document.body.classList.remove("lock"); if (last) last.focus(); }
  document.querySelectorAll("[data-ea]").forEach(function(b){ b.addEventListener("click", function(){ open(b); }); });
  document.querySelectorAll("[data-close]").forEach(function(b){ b.addEventListener("click", close); });
  modal.addEventListener("click", function(e){ if (e.target === modal) close(); });
  document.addEventListener("keydown", function(e){ if (e.key === "Escape" && !modal.hidden) close(); });
  var sticky = document.getElementById("sticky"), hero = document.getElementById("top"), offer = document.getElementById("offer");
  if (sticky && hero && "IntersectionObserver" in window){ var ho = false, oi = false; function upd(){ sticky.classList.toggle("on", ho && !oi); }
    new IntersectionObserver(function(es){ ho = !es[0].isIntersecting; upd(); }).observe(hero);
    if (offer) new IntersectionObserver(function(es){ oi = es[0].isIntersecting; upd(); }).observe(offer); }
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
:root{--bg:#FFF8ED;--ink:#382923;--soft:#F7EBDD;--sand:#F0E1CE;--line:#EAD8C2;--mute:#7a6253;--coral:#E88770;--ct:#C25E47;--honey:#E8B65C;--peach:#F4C5A5;--dark:#2E211C}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;font-family:Inter,system-ui,sans-serif;color:var(--ink);background:#fff;font-size:17px;line-height:1.6}
body.lock{overflow:hidden}
.wrap{max-width:720px;margin:0 auto;padding:0 22px}.c{text-align:center}
h1,h2,h3,h4{font-family:"Space Grotesk",Inter,sans-serif;font-weight:700;line-height:1.1;margin:0;letter-spacing:-.5px}
mark{background:var(--honey);color:var(--ink);padding:0 10px;border-radius:8px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.kicker{text-transform:uppercase;letter-spacing:1.6px;font-size:12.5px;font-weight:700;color:var(--ct);margin-bottom:10px}
.topbar{display:block;background:var(--dark);color:#fff;text-align:center;font-size:14px;padding:10px 14px;text-decoration:none}
.topbar b{color:var(--honey)}
.hero{background:var(--bg);padding:34px 0 30px}
.pre{font-family:"Space Grotesk",sans-serif;font-weight:500;font-size:20px;line-height:1.35;color:#5b463c;margin:6px 0 18px}
.hero h1{font-size:44px;margin:0 0 18px}
.lead{font-size:18px;color:#4d3b33;margin:0 auto 14px;max-width:600px}
.trio{font-size:16px;margin:0 0 20px}
.btn{display:inline-block;font:700 18px/1 Inter,sans-serif;background:var(--honey);color:var(--ink);border:0;border-radius:12px;padding:19px 30px;cursor:pointer;text-align:center;text-decoration:none;box-shadow:0 4px 0 #c8963f}
.btn:hover{background:#efc06a}.btn:active{transform:translateY(2px);box-shadow:0 2px 0 #c8963f}
.btn:focus-visible{outline:3px solid var(--ink);outline-offset:3px}
.btn.ghost{background:transparent;border:2px solid var(--ink);box-shadow:none;margin-top:6px}
.micro{font-size:13.5px;color:var(--mute);margin:14px auto 0;max-width:460px}
.hero-img{display:block;width:100%;max-width:660px;height:auto;margin:26px auto 6px}
.cap{font-size:13px;color:var(--mute);margin:0}
section{padding:56px 0}
section.alt{background:var(--soft)}
h2{font-size:32px;margin:0 0 14px}
.sub{color:var(--mute);margin:0 0 22px}
.cards{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:0 0 22px}
.sc{background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px;font-weight:600;font-size:16px;line-height:1.4}
.bold-line{margin:0;font-size:17px}
.xs{display:grid;gap:10px;margin-top:20px}
.x{background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px 16px 14px 46px;position:relative;font-size:16px;line-height:1.45}
.x:before{content:"\\2715";position:absolute;left:16px;top:13px;color:var(--ct);font-weight:800}
.ba{display:grid;gap:12px;margin:18px 0 22px}
.ba>div{border-radius:14px;padding:16px 18px}
.ba-x{background:#fff;border:1px dashed #cdb8a3}.ba-x p{color:var(--mute);text-decoration:line-through;text-decoration-color:rgba(122,98,83,.5)}
.ba-y{background:#fff;border:2px solid var(--honey)}
.ba .t{font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:1.3px;color:var(--mute)}
.ba p{margin:6px 0 0;font-size:17px;font-weight:600}.ba i{font-weight:500;color:var(--mute);font-style:normal;display:block;margin-top:6px;font-size:15px}
.mid{margin:0 0 14px}
.steps{list-style:none;padding:0;margin:0;display:grid;gap:12px}
.steps li{display:flex;gap:14px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px}
.steps li>span{flex:none;width:36px;height:36px;border-radius:50%;background:var(--coral);color:var(--ink);font:700 18px/36px "Space Grotesk",Inter,sans-serif;text-align:center}
.steps b{font-family:"Space Grotesk",Inter,sans-serif;font-size:20px}.steps em{font-style:normal;font-size:13px;color:var(--mute);margin-left:6px}
.steps p{margin:4px 0 0;font-size:15.5px}
.dark{background:var(--dark);color:#f3e7dc}
.dark h2{color:#fff}.dark .kicker{color:var(--peach)}
.dark p{margin:0 0 12px}
.sample{background:var(--bg);color:var(--ink);border-radius:18px;padding:22px 20px;margin:20px 0}
.sample .kicker{color:var(--ct)}
.sample h3{font-size:28px;margin:0 0 14px}
.sample h4{font-size:19px;margin:18px 0 10px}
.st{background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 16px;margin:0 0 12px;position:relative}
.st .t{font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:1.2px;color:var(--mute)}
.st .q{font-weight:700;font-size:17px;margin:6px 0 4px}
.st p{margin:0;font-size:15.5px}
.sample>p{font-size:15.5px;margin:0}
.st.lock .q{filter:blur(0);color:#9c8576;font-weight:600}
.tag{position:absolute;right:12px;top:12px;background:var(--honey);font-size:11.5px;font-weight:700;border-radius:999px;padding:4px 10px;text-transform:uppercase;letter-spacing:.8px}
.covers{font-size:15px;color:#d9c8bb;margin:0 0 20px!important}
.items{display:grid;gap:14px;margin-top:20px}
.item{display:flex;gap:14px;border:1px solid var(--line);border-radius:14px;padding:18px}
.item>span{flex:none;width:40px;height:40px;border-radius:10px;background:var(--sand);font:700 20px/40px "Space Grotesk",Inter,sans-serif;text-align:center;color:var(--ct)}
.item b{font-family:"Space Grotesk",Inter,sans-serif;font-size:20px}.item p{margin:4px 0 0;font-size:15.5px}
.anchor{margin:18px 0 0;font-size:17px}
.gold{background:#FCEFD3}
.gold p{max-width:560px;margin:0 auto 22px}
.res{display:grid;gap:14px;margin-top:20px}
.r{border:1px solid var(--line);border-top:4px solid var(--coral);border-radius:14px;padding:18px}
.u{font:700 19px "Space Grotesk",Inter,sans-serif}
.r .f{margin:8px 0;font-size:15.5px}.r .why{margin:0;font-size:14.5px;color:var(--mute)}
.cite{color:var(--mute);font-size:13.5px}
.tbl-wrap{overflow-x:auto;margin:20px -22px 24px;padding:0 22px}
.cmp{border-collapse:separate;border-spacing:0;width:100%;min-width:620px;background:#fff;border-radius:14px;border:1px solid var(--line);font-size:14.5px}
.cmp th,.cmp td{padding:12px 12px;border-bottom:1px solid var(--line);text-align:center;vertical-align:middle}
.cmp th{font-size:13px;font-weight:700}.cmp td:first-child,.cmp th:first-child{text-align:left;font-weight:600}
.cmp tr:last-child td{border-bottom:0}
.cmp .me{background:#FCEFD3;font-weight:700}
.cmp td.me{color:var(--ink);font-size:16px}
details{border-top:1px solid var(--line);padding:16px 0}details:last-of-type{border-bottom:1px solid var(--line)}
summary{cursor:pointer;font-weight:700;list-style:none;font-size:16.5px}
summary::-webkit-details-marker{display:none}
summary:after{content:"+";float:right;color:var(--ct);font-weight:700}details[open] summary:after{content:"\\2013"}
details p{margin:8px 0 0;font-size:15.5px}
.final h2{font-size:38px}
.recap{list-style:none;padding:0;margin:18px auto;max-width:360px;text-align:left}
.recap li{padding:8px 0 8px 30px;position:relative;border-bottom:1px solid #4a3830}
.recap li:before{content:"\\2713";position:absolute;left:4px;color:var(--honey);font-weight:800}
.price{font:700 64px/1 "Space Grotesk",Inter,sans-serif;color:#fff;margin:10px 0 6px}
.once{color:#d9c8bb}
.final .micro{color:#bba696}
.foot{background:var(--dark);color:#bba696;font-size:13px;padding:26px 0 100px;border-top:1px solid #4a3830}
.foot b{color:#fff;font-family:"Space Grotesk",Inter,sans-serif;font-size:16px}.foot a{color:#f3e7dc}.foot p{margin:8px 0 0}
.sticky{position:fixed;left:0;right:0;bottom:0;background:var(--dark);color:#fff;display:flex;justify-content:space-between;align-items:center;padding:10px 16px;gap:10px;transform:translateY(110%);transition:transform .25s;z-index:10;font-size:15px}
.sticky.on{transform:none}
.btn.sm{font-size:15px;padding:12px 18px;box-shadow:none}
.modal{position:fixed;inset:0;background:rgba(46,33,28,.6);display:flex;align-items:flex-end;justify-content:center;z-index:20}
.modal[hidden]{display:none}
.sheet{position:relative;background:var(--bg);width:100%;max-width:520px;border-radius:20px 20px 0 0;padding:28px 22px 26px;max-height:92vh;overflow:auto}
.sheet h3{font-size:26px;margin:4px 0 10px}
.sheet p{font-size:15px;color:#4d3b33;margin:0 0 16px}
.sheet .btn{width:100%}
.xbtn{position:absolute;right:12px;top:10px;background:none;border:0;font-size:30px;line-height:1;color:var(--mute);cursor:pointer;padding:6px 10px}
label{display:block;font-size:14px;font-weight:600;margin:12px 0 6px}label small{font-weight:400;color:var(--mute)}
input,select{width:100%;font:16px Inter,sans-serif;padding:14px;border:1.5px solid #d9c6b2;border-radius:12px;background:#fff;color:var(--ink)}
input:focus,select:focus{outline:none;border-color:var(--ink)}
form .btn{margin-top:18px}
.err{color:#9b2c2c;font-size:14px;margin:8px 0 0}
.simple{padding:40px 0}.simple h1{font-size:36px;margin-bottom:12px}.simple h2{font-family:Inter,sans-serif;font-weight:600;font-size:18px;margin:24px 0 6px}
.meta{color:var(--mute);font-size:14px}
section>.wrap>.btn{display:block;width:fit-content;margin:0 auto}
.dark>.wrap>.btn{margin:0}
@media(min-width:700px){
 .hero{padding:48px 0 36px}.hero h1{font-size:60px}.pre{font-size:22px}
 h2{font-size:40px}
 .cards{grid-template-columns:repeat(4,1fr)}
 .ba{grid-template-columns:1fr 1fr}
 .res{grid-template-columns:repeat(3,1fr)}
 .items{grid-template-columns:repeat(3,1fr)}.item{flex-direction:column}
 .modal{align-items:center}.sheet{border-radius:20px}
 .sticky{display:none}.foot{padding-bottom:40px}
 .tbl-wrap{margin:20px 0 26px;padding:0}
 .dark>.wrap>.btn{display:block;width:fit-content;margin:0 auto}
}
@media(min-width:1000px){.wrap{max-width:980px}.dark .wrap,.gold .wrap,section:last-of-type .wrap{max-width:780px}.hero .wrap{max-width:860px}}
@media(max-width:380px){.hero h1{font-size:38px}.cards{grid-template-columns:1fr}}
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
(OUT / "img").mkdir(exist_ok=True)
for f in (ROOT / "img").glob("*.webp"):
    shutil.copy(f, OUT / "img" / f.name)
TITLE = f"{NAME} | Be his favorite person again"
DESC = "A 21-day plan for wives who want to feel cherished and pursued again, by doing less, not more."
write("index.html", page(TITLE, DESC, INDEX, scripts=f'<script src="{BASE}/site.js?v={VERSION}"></script>'))
write("privacy/index.html", page(f"Privacy | {NAME}", "Privacy notice", PRIVACY))
print("built", OUT, "version", VERSION)
