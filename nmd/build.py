"""Build the Protect Your Daughter Online site into docs/ (served by GitHub Pages).

Run:  python3 build.py
Edit checkout and pixel settings in config.js.
"""
import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parent.parent))
from pinterest_tag import PINTEREST
import hashlib
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
DOCS = ROOT.parent / "docs"
EMAIL = "slavacreatives@gmail.com"
DOMAIN = "happyspousehappyhouse.love"

POSTHOG = """<script>
!function(t,e){var o,n,p,r;e.__SV||(window.posthog=e,e._i=[],e.init=function(i,s,a){function g(t,e){var o=e.split(".");2==o.length&&(t=t[o[0]],e=o[1]),t[e]=function(){t.push([e].concat(Array.prototype.slice.call(arguments,0)))}}(p=t.createElement("script")).type="text/javascript",p.crossOrigin="anonymous",p.async=!0,p.src=s.api_host.replace(".i.posthog.com","-assets.i.posthog.com")+"/static/array.js",(r=t.getElementsByTagName("script")[0]).parentNode.insertBefore(p,r);var u=e;for(void 0!==a?u=e[a]=[]:a="posthog",u.people=u.people||[],u.toString=function(t){var e="posthog";return"posthog"!==a&&(e+="."+a),t||(e+=" (stub)"),e},u.people.toString=function(){return u.toString(1)+".people (stub)"},o="init capture register register_once unregister opt_out_capturing has_opted_out_capturing opt_in_capturing reset isFeatureEnabled getFeatureFlag onFeatureFlags identify alias people.set set_config startSessionRecording stopSessionRecording".split(" "),n=0;n<o.length;n++)g(u,o[n]);e._i.push([i,s,a])},e.__SV=1)}(document,window.posthog||[]);
posthog.init('phc_u4yTJdPRtrfErK5gcQgZyzvfGNVhX7j3mkUykJiTHY9i',{api_host:'https://us.i.posthog.com',defaults:'2025-05-24',person_profiles:'identified_only',capture_pageview:true,capture_pageleave:true});
posthog.register({offer:'not-my-daughter'});
</script>"""

import re as _re
_PID = (_re.search(r'pixelId:\s*"(\d*)"', (ROOT / "config.js").read_text()) or [None, ""])[1]
PIXEL = ("" if not _PID else f"""<!-- Meta Pixel Code -->
<script>
!function(f,b,e,v,n,t,s)
{{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?
n.callMethod.apply(n,arguments):n.queue.push(arguments)}};
if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';
n.queue=[];t=b.createElement(e);t.async=!0;
t.src=v;s=b.getElementsByTagName(e)[0];
s.parentNode.insertBefore(t,s)}}(window, document,'script',
'https://connect.facebook.net/en_US/fbevents.js');
fbq('init', '{_PID}');
fbq('track', 'PageView');
</script>
<noscript><img height="1" width="1" style="display:none"
src="https://www.facebook.com/tr?id={_PID}&ev=PageView&noscript=1"
/></noscript>
<!-- End Meta Pixel Code -->""")

_xm = _re.search(r'xPixelIds?:\s*(\[[^\]]*\]|"[^"]*")', (ROOT / "config.js").read_text())
_XIDS = _re.findall(r'"([A-Za-z0-9]+)"', _xm.group(1)) if _xm else []
_XID = _XIDS[0] if _XIDS else ""
XPIXEL = ("" if not _XID else f"""<!-- X conversion tracking base code -->
<script>
!function(e,t,n,s,u,a){{e.twq||(s=e.twq=function(){{s.exe?s.exe.apply(s,arguments):s.queue.push(arguments);
}},s.version='1.1',s.queue=[],u=t.createElement(n),u.async=!0,u.src='https://static.ads-twitter.com/uwt.js',
a=t.getElementsByTagName(n)[0],a.parentNode.insertBefore(u,a))}}(window,document,'script');
{''.join(f"twq('config','{i}');" for i in _XIDS)}
(function(){{ var x = (window.NMD && window.NMD.xEvents) || {{}}; [].concat(x.PageView || []).forEach(function(id){{ if (id) twq('event', id, {{}}); }}); }})();
</script>
<!-- End X conversion tracking base code -->""")

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;700&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,700;1,8..60,400&display=swap" rel="stylesheet">'


def page(title, desc, body, extra_head="", scripts=""):
    v = VERSION
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
{FONTS}
<link rel="stylesheet" href="/styles.css?v={v}">
<script src="/config.js?v={v}"></script>
{PIXEL}
{XPIXEL}
{PINTEREST}
{POSTHOG}
{extra_head}
</head><body>
{body}
<footer class="foot"><div class="wrap">
<a href="/privacy/">Privacy</a> · <a href="/terms/">Terms</a> · <a href="/refunds/">Refunds</a> · <a href="mailto:{EMAIL}">{EMAIL}</a>
<p>This is a parenting guide, not professional advice. Results depend on you and your family.</p>
</div></footer>
{scripts}
</body></html>"""


HELP = """<div class="help"><div class="help-l">If she is in danger</div>
<p><strong>If your daughter is being pressured, threatened or exploited online, contact the police now.</strong>
In the US, also report to the NCMEC CyberTipline (<a href="https://report.cybertip.org">report.cybertip.org</a>, 1-800-843-5678).
In the UK, report to CEOP (<a href="https://www.ceop.police.uk">ceop.police.uk</a>). Elsewhere, contact your national child-protection hotline.</p></div>"""

BUY = '<a class="btn" data-buy href="#offer">Get the Father\'s Playbook: $67 →</a>'

INDEX = f"""
<header class="hero" id="top"><div class="wrap">
  <div class="kicker">For fathers of daughters aged 8–17</div>
  <h1 id="hero-h1"><span class="lead-line">Here's what actually protects your <b class="ol ol-w">daughter</b> from <b class="ol ol-b">predators</b>.</span><br><span class="sub-line">Without needing to watch her 24/7.</span></h1>
  <p class="lead" id="hero-lead">15 minutes a week to become the one she tells first, before a stranger online does.</p>
  {BUY}
  <div class="trust">Instant download · 3 PDFs · 30-day refund</div>
  <div class="cred">Built on University of Utah research and NCMEC and Thorn child-safety data</div>
</div></header>

<section class="numbers" id="numbers"><div class="wrap">
  <h2>Here are the stats from leading experts</h2>
  <div class="stats">
    <div class="stat"><b>1.4M</b><p>reports of online enticement of children made to NCMEC's CyberTipline in 2025.</p><cite>NCMEC, 2025 CyberTipline data</cite></div>
    <div class="stat"><b>1 in 4</b><p>kids aged 9–17 say they've had a sexual interaction online.</p><cite>Thorn, Youth Perspectives on Online Safety, 2025</cite></div>
    <div class="stat"><b>22%</b><p>of minors have had a sexual interaction online with someone they believed was an adult.</p><cite>Thorn, 2025</cite></div>
    <div class="stat"><b>1 in 5</b><p>kids who had a sexual interaction online told no one at all.</p><cite>Thorn, 2025</cite></div>
  </div>
</div></section>

<section class="tried"><div class="wrap">
  <h2>What most fathers try</h2>
  <p class="sub">Each one makes sense. Each one fails, and most leave the relationship worse than before.</p>
  <div class="fails">
    <div class="fail"><b>Parental control apps</b><p>They cover the phone you know about. Not the second account, the friend's phone, or the school laptop.</p><i>Result: she sees you as surveillance, not support.</i></div>
    <div class="fail"><b>Taking her phone away</b><p>She learns that telling you something costs her the phone. Next time, she doesn't tell you.</p><i>Result: the one thing that protects her, telling you, stops.</i></div>
    <div class="fail"><b>Reading her messages</b><p>She finds out. The conversations move somewhere you can't see, and you become the person she hides from.</p><i>Result: trust breaks, and it rebuilds slowly.</i></div>
    <div class="fail"><b>The one big talk</b><p>One talk doesn't survive months of silence. Kids open up in small, regular moments, not lectures.</p><i>Result: she braces for the next lecture and tunes out.</i></div>
    <div class="fail"><b>Leaving it to school</b><p>School can explain the danger. It can't make you the person she comes to when it happens.</p><i>Result: the distance at home stays exactly where it was.</i></div>
  </div>
  <p class="punch">All five work from the outside, and push her further away.<br><span>This builds the one thing that protects her: a daughter who tells you.</span></p>
</div></section>

<section class="logic"><div class="wrap">
  <h2>The logic</h2>
  <ol class="steps">
    <li><strong>Sooner or later, something gets through.</strong> No rule or app covers <span class="hl">every account, device and message</span>.</li>
    <li><strong>So when something goes wrong online, one thing protects her:</strong> whether she comes and <span class="hl">tells you</b>.</li>
    <li><strong>Whether she tells you is decided long before that moment.</strong> It depends on <span class="hl">the relationship you've built</span>, not the rules you've set.</li>
    <li><strong>The research agrees.</strong> A University of Utah study of sisters, published in <em>Developmental Psychology</em>, found that what shaped daughters' risk-taking was <span class="hl">the quality of their father's involvement</span>, not just whether he lived at home.</li>
  </ol>
  <p class="punch">Being in the house isn't enough. <span>Connection is the protection.</span></p>
</div></section>

<section class="system"><div class="wrap">
  <h2>The system</h2>
  <p class="sub">Three pieces. One habit: 15 minutes a week.</p>
  <div class="items">
    <div class="item"><img class="cover" src="/img/cover-1.jpg" alt="" width="80" height="120" loading="lazy"><div><div class="num">01</div>
      <h3>The Father's Blueprint <small>E-book · 31 pages</small></h3>
      <p>The 4 pillars (attention, affirmation, presence, boundaries). 14 early warning signs and what each one usually means. A 7-day repair plan if she's already drifting. Readable in one evening.</p></div></div>
    <div class="item"><img class="cover" src="/img/cover-2.jpg" alt="" width="80" height="120" loading="lazy"><div><div class="num">02</div>
      <h3>The 15-Minute Connection Kit <small>38 pages</small></h3>
      <p>52 weekly rituals sorted by age (8–10, 11–13, 14–17), each with an opening line and one question. Plus 6 word-for-word scripts for the hard talks: social media, strangers online, phone rules, and what to say when she shuts down.</p></div></div>
    <div class="item"><img class="cover" src="/img/cover-3.jpg?v=2" alt="" width="80" height="120" loading="lazy"><div><div class="num">03</div>
      <h3>The Daughter's Self-Worth Journal <small>64 printable pages</small></h3>
      <p>52 weekly prompts she answers in her own words, with a line for you to answer back. A year-long written record of who she is and why she matters.</p></div></div>
  </div>
</div></section>

<section class="math"><div class="wrap">
  <h2>The math</h2>
  <div class="eq">
    <div><b>15 min</b><span>a week</span></div><i>×</i>
    <div><b>52</b><span>weeks</span></div><i>=</i>
    <div><b>13 hrs</b><span>a year</span></div>
  </div>
  <p>$67 once works out to about <strong>$1.29 a week</strong> for the first year. No subscription.</p>
</div></section>

<section class="offer" id="offer"><div class="wrap">
  <div class="box">
    <div class="kicker">Protect Your Daughter Online · The Father's Playbook</div>
    <img class="mock" src="/img/bundle.jpg?v=2" alt="The Father's Blueprint, the 15-Minute Connection Kit and the Daughter's Self-Worth Journal" width="800" height="1000" loading="lazy">
    <ul class="stack">
      <li><span>The Father's Blueprint</span><span>$37</span></li>
      <li><span>The 15-Minute Connection Kit</span><span>$37</span></li>
      <li><span>The Daughter's Self-Worth Journal</span><span>$23</span></li>
      <li class="total"><span>Total value</span><span><s>$97</s></span></li>
    </ul>
    <div class="price">$67 <small>one time · tax included</small></div>
    <div class="guarantee"><b>30-day money-back guarantee.</b> Read the Blueprint and try the first week. If it's not for you, email us within 30 days and you get every cent back. No questions, no forms.</div>
    <div id="checkout">
      <div id="whop-checkout"></div>
      <div id="checkout-fallback"><a class="btn" data-checkout-link id="buy-main" href="#offer">Get the Father's Playbook: $67 →</a></div>
      <p class="alt-pay" id="alt-pay" hidden><a data-checkout-link href="#offer">Prefer Apple Pay or PayPal? Pay on Whop's secure page →</a></p>
    </div>
    <ul class="assure">
      <li><b>Secure checkout by Whop.</b> Your card details go to Whop, never to us.</li>
      <li><b>Card, Apple Pay, Google Pay or PayPal</b>, where your device supports them.</li>
      <li><b>Instant download.</b> 3 PDFs, one payment, no subscription.</li>
    </ul>
  </div>
</div></section>

<section class="faq"><div class="wrap">
  <h2>Straight answers</h2>
  <details><summary>She's 9. Isn't this too early?</summary><p>No. The earlier the habits start, the more normal they feel when she's 13. The kit has a full section for ages 8–10.</p></details>
  <details><summary>She's 16 and barely talks to me. Is it too late?</summary><p>The 7-day repair plan is built for exactly this. Things move slower at 16 than at 9, but they move.</p></details>
  <details><summary>Is this about monitoring her phone?</summary><p>No. Controls have their place, but this is about being the person she tells. The phone rules in the Blueprint are ones you write together, so she actually keeps them.</p></details>
  <details><summary>How much time does it take?</summary><p>One evening to read the Blueprint, then 15 minutes a week.</p></details>
  <details><summary>Why should I listen to you?</summary><p>You don't have to take my word for it. The playbook distills three things into one system: university research on fathers and daughters, child-safety data from NCMEC and Thorn, and the experiences of many fathers who wish they'd had this sooner. Every number on this page has its source next to it. Dan Hartman is a pen name, used for privacy. It's a practical guide, not therapy.</p></details>
</div></section>

<section class="last"><div class="wrap">
  <p class="punch">You can't control the internet.<br><span>You can raise a daughter it can't buy.</span></p>
  {BUY}
  {HELP}
</div></section>

<div class="sticky" id="sticky"><span>The Father's Playbook · <b>$67</b></span><a class="btn sm" data-buy href="#offer">Get it →</a></div>
"""

SITE_JS = """(function(){
  var V = {
    h: ['The best <b class="ol ol-b">predator</b> protection costs nothing.', "It's called <b class='ol ol-you'>Dad</b>!", "15 minutes a week to become the one she tells first, before a stranger online does."],
    d: ['It arrives at 1:34am. Who does your <b class="ol ol-w">daughter</b> tell?', "Make sure the answer is <b class='ol ol-you'>you</b>.", "15 minutes a week to become the one she tells first, before a predator gets the chance."],
  };
  try { var ac = (new URLSearchParams(location.search).get("utm_content")||"").toLowerCase().replace(/^ad[-_ ]?/,"").charAt(0), v = V[ac], h1 = document.getElementById("hero-h1");
    if (v && h1){ h1.innerHTML = '<span class="lead-line">'+v[0]+'</span><br><span class="sub-line">'+v[1]+'</span>'; var l=document.getElementById("hero-lead"); if (l) l.innerHTML = v[2]; } } catch(e){}
  var C = window.NMD || {}, initiated = false, KEY = "nmd:checkout-started";
  function track(n, p){ if (typeof fbq === "function") fbq("track", n, p || {}); if (window.posthog && posthog.capture) posthog.capture(n, p || {});
    var x = C.xEvents || {}; if (typeof twq === "function") [].concat(x[n] || []).forEach(function(id){ if (id) twq("event", id, n === "Purchase" ? {value: (p || {}).value, currency: (p || {}).currency} : {}); }); }
  function params(){ return {content_name:"Protect Your Daughter Online", content_ids:"not-my-daughter", content_type:"product", value:C.value||67, currency:"USD", num_items:1}; }
  function withUtm(url){ try { var q = new URLSearchParams(location.search), u = new URL(url);
    ["utm_source","utm_medium","utm_campaign","utm_content","utm_term","fbclid"].forEach(function(k){ var v=q.get(k); if (v) u.searchParams.set(k,v); });
    return u.toString(); } catch(e){ return url; } }
  function startCheckout(src){
    if (initiated) return; initiated = true;
    try { localStorage.setItem(KEY, String(Date.now())); } catch(e){}
    var p = params(); p.checkout = src; track("InitiateCheckout", p);
  }
  /* Buy buttons scroll down to the checkout on this page. */
  document.querySelectorAll("a[data-buy]").forEach(function(a){
    a.addEventListener("click", function(){ if (window.posthog && posthog.capture) posthog.capture("ClickedBuy", params()); });
  });
  /* Links that open Whop's own checkout page (fallback, and Apple Pay or PayPal until this domain is verified). */
  document.querySelectorAll("a[data-checkout-link]").forEach(function(a){
    if (C.checkoutUrl) a.href = withUtm(C.checkoutUrl);
    a.addEventListener("click", function(){ if (C.checkoutUrl) startCheckout("whop-page"); });
  });
  /* Whop's checkout, embedded in the offer box. The fallback button stays until it has loaded. */
  (function(){
    var box = document.getElementById("whop-checkout"), fb = document.getElementById("checkout-fallback"), alt = document.getElementById("alt-pay");
    if (!box || !C.plan || typeof window.WhopElements !== "function") return;
    var q = new URLSearchParams(location.search);
    try {
      var co = window.WhopElements().checkout.create({
        plan: C.plan,
        metadata: {offer: "not-my-daughter", utm_content: q.get("utm_content") || "", utm_campaign: q.get("utm_campaign") || ""},
        returnUrl: location.origin + "/thank-you/",
        onComplete: function(c){
          if (!c || c.result !== "payment") return;
          try { localStorage.setItem(KEY, String(Date.now())); } catch(e){}
          location.href = "/thank-you/?status=succeeded";
        }
      });
      co.create("checkout", {
        onReady: function(){ box.classList.add("on"); if (fb) fb.hidden = true; if (alt && !C.applePayOnPage) alt.hidden = false; if (window.posthog && posthog.capture) posthog.capture("CheckoutLoaded", params()); },
        onError: function(e){ box.classList.remove("on"); if (fb) fb.hidden = false; if (alt) alt.hidden = true; if (window.posthog && posthog.capture) posthog.capture("CheckoutError", {message: e && e.message, code: e && e.code}); }
      }).mount(box);
      /* A tap inside the embedded checkout moves focus into its frame: count that as starting checkout. */
      window.addEventListener("blur", function(){ setTimeout(function(){ var a = document.activeElement; if (a && a.tagName === "IFRAME" && box.contains(a)) startCheckout("embedded"); }, 0); });
    } catch(e){}
  })();
  function once(el, name, cb){ if (!el || !("IntersectionObserver" in window)) return; var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if (e.isIntersecting){ cb(); io.disconnect(); } }); }, {threshold:0.3}); io.observe(el); }
  once(document.getElementById("numbers"), "v", function(){ track("ViewContent", params()); });
  once(document.getElementById("offer"), "o", function(){ if (window.posthog && posthog.capture) posthog.capture("ReachedOffer", params()); });
  var sticky = document.getElementById("sticky"), hero = document.getElementById("top"), offer = document.getElementById("offer");
  if (sticky && hero && "IntersectionObserver" in window){
    var heroOut = false, offerIn = false;
    function upd(){ sticky.classList.toggle("on", heroOut && !offerIn); }
    new IntersectionObserver(function(es){ heroOut = !es[0].isIntersecting; upd(); }).observe(hero);
    if (offer) new IntersectionObserver(function(es){ offerIn = es[0].isIntersecting; upd(); }).observe(offer);
  }
})();"""

CSS = """
:root{--ink:#0B0B0B;--red:#D62828;--grey:#6b6b6b;--line:#e6e6e6}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font-family:"Source Serif 4",Georgia,serif;color:var(--ink);background:#fff;font-size:18px;line-height:1.6}
.wrap{max-width:720px;margin:0 auto;padding:0 22px}
h1,h2,h3,.kicker,.btn,.stat b,.eq b,.price,.num,.punch,summary,.sticky{font-family:Oswald,Impact,sans-serif}
h2{font-size:30px;text-transform:uppercase;margin:0 0 22px;padding-top:14px;border-top:5px solid var(--red);display:inline-block}
section{padding:56px 0}
.kicker{color:var(--red);text-transform:uppercase;letter-spacing:3px;font-size:13px;font-weight:500}
.hero{background:var(--ink);color:#fff;padding:64px 0 56px}
.hero h1{font-size:42px;line-height:1.14;text-transform:uppercase;margin:14px 0 18px}
.hero h1 span{color:var(--red)}
.hero h1 .ol{font:inherit;letter-spacing:inherit;text-transform:inherit;display:inline-block;line-height:.95;padding:.1em .12em .07em;margin:.08em .03em}
.hero h1 .ol-w{color:#0B0B0B;background:#fff}
.hero h1 .ol-b{color:#0B0B0B;background:var(--red)}
.hero h1 .lead-line{color:#fff}
.hero h1 .sub-line{color:#fff;font-size:.92em;line-height:1.1;display:inline-block;margin-top:14px;padding-bottom:6px;border-bottom:6px solid var(--red)}
.hero h1 .ol-you{color:var(--red);background:#fff}
.hero .cred{margin-top:10px;font-size:14px;color:#bdbdbd;padding-left:10px;border-left:3px solid var(--red)}
.items .item .cover{width:80px;height:auto;flex:none;box-shadow:0 4px 14px rgba(0,0,0,.25);align-self:flex-start}
.offer .mock{display:block;mix-blend-mode:multiply;width:100%;max-width:420px;height:auto;margin:6px auto 18px}
.lead{font-size:20px;color:#ddd;margin:0 0 28px;max-width:560px}
.btn{display:inline-block;background:var(--red);color:#fff;text-decoration:none;text-transform:uppercase;letter-spacing:1px;font-weight:700;font-size:19px;padding:17px 26px;border-radius:3px;text-align:center}
.btn:hover{background:#b81f1f}
.btn.sm{font-size:15px;padding:10px 16px;white-space:nowrap;flex-shrink:0}
.trust{font-size:14px;color:#999;margin-top:12px;letter-spacing:.3px}
.stats{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.stat{border:2px solid var(--ink);padding:18px 18px 14px}
.stat b{display:block;font-size:44px;line-height:1;color:var(--red)}
.stat p{margin:8px 0 10px;font-size:16px;line-height:1.4}
.stat cite{font-style:normal;font-size:12px;color:var(--grey);font-family:Oswald,sans-serif;letter-spacing:.5px;text-transform:uppercase}
.logic{background:#f5f5f4}
.fails{display:grid;gap:12px;margin-bottom:22px}
.fail{border-left:5px solid var(--red);padding:4px 0 4px 16px}
.fail b{font-family:Oswald,Impact,sans-serif;text-transform:uppercase;font-size:19px;letter-spacing:.3px;display:block}
.fail b:before{content:"\\2715  ";color:var(--red)}
.fail p{margin:4px 0 0;font-size:16px;line-height:1.45}
.fail i{display:block;margin-top:6px;font-size:15px;color:var(--red);font-style:italic;font-weight:700}
.tried .punch{font-size:24px}
@media(min-width:760px){.fails{grid-template-columns:1fr 1fr}}
.steps{counter-reset:s;list-style:none;padding:0;margin:0}
.steps li{counter-increment:s;position:relative;padding:0 0 18px 52px}
.steps li:before{content:counter(s);position:absolute;left:0;top:0;width:36px;height:36px;background:var(--ink);color:#fff;font-family:Oswald,sans-serif;font-weight:700;display:flex;align-items:center;justify-content:center}
.hl{background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='140' height='10' viewBox='0 0 140 10'%3E%3Cpath d='M0 5.3 C 30 4.7, 55 5.9, 80 5.2 S 120 4.8, 140 5.3' fill='none' stroke='%23D62828' stroke-width='3' stroke-linecap='round'/%3E%3C/svg%3E") repeat-x left bottom/140px 10px;padding-bottom:5px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.punch{font-size:28px;line-height:1.15;text-transform:uppercase;font-weight:700;margin:14px 0 0}
.punch span{color:var(--red)}
.sub{margin:-8px 0 24px;color:var(--grey)}
.item{display:flex;gap:18px;padding:20px 0;border-top:1px solid var(--line)}
.num{font-size:22px;font-weight:700;color:var(--red);line-height:1;margin-bottom:6px}
.item h3{margin:0 0 6px;font-size:22px;text-transform:uppercase}
.item h3 small{display:block;font-size:13px;color:var(--grey);letter-spacing:1px;font-weight:500}
.item p{margin:0;font-size:17px}
.math{background:var(--ink);color:#fff}
.math h2{color:#fff}
.eq{display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin-bottom:18px}
.eq div{text-align:center}.eq b{display:block;font-size:40px;line-height:1}.eq span{font-size:13px;color:#aaa;text-transform:uppercase;letter-spacing:1px}
.eq i{font-style:normal;font-family:Oswald;font-size:30px;color:var(--red)}
.math p{color:#ddd;margin:0}.math strong{color:#fff}
.box{border:3px solid var(--ink);padding:28px 24px;box-shadow:8px 8px 0 var(--red)}
.stack{list-style:none;padding:0;margin:16px 0}
.stack li{display:flex;justify-content:space-between;gap:12px;padding:10px 0;border-bottom:1px solid var(--line);font-size:17px}
.stack li.total{border:0;font-weight:700}.stack s{color:var(--grey)}
.price{font-size:64px;font-weight:700;line-height:1;margin:8px 0 18px}.price small{font-size:18px;color:var(--grey);font-weight:500;text-transform:uppercase;letter-spacing:1px}
.offer .price small{display:block;margin-top:8px;font-size:16px}
#checkout .btn{display:block;width:100%}
.offer .trust{color:var(--grey)}
.guarantee{border:2px solid var(--ink);padding:14px 16px;margin:0 0 18px;font-size:16px;line-height:1.5;text-align:left}
#whop-checkout{display:none;text-align:left}#whop-checkout.on{display:block;min-height:420px}
.alt-pay{font-size:15px;margin:12px 0 0}.alt-pay a{color:var(--ink)}
.assure{list-style:none;padding:0;margin:18px 0 0;text-align:left;font-size:15px;color:#444}
.assure li{padding:8px 0 8px 26px;border-top:1px solid var(--line);position:relative}
.assure li:before{content:"✓";position:absolute;left:4px;color:var(--red);font-weight:700}
details{border-top:1px solid var(--line);padding:14px 0}details:last-child{border-bottom:1px solid var(--line)}
summary{cursor:pointer;font-size:20px;text-transform:uppercase;list-style:none}
summary::-webkit-details-marker{display:none}
summary:after{content:"+";float:right;color:var(--red)}details[open] summary:after{content:"–"}
details p{margin:10px 0 0;font-size:17px}
.last{text-align:left;padding-bottom:40px}
.last .btn{margin:24px 0 0}
.help{margin-top:36px;border:2px solid var(--red);padding:16px 18px;font-size:15px;line-height:1.5}
.help-l{font-family:Oswald,sans-serif;color:var(--red);text-transform:uppercase;letter-spacing:2px;font-size:13px;margin-bottom:6px}
.help p{margin:0}.help a{color:var(--ink)}
.foot{background:var(--ink);color:#999;font-size:13px;padding:28px 0 90px}
.foot a{color:#ccc}.foot p{margin:8px 0 0}
.sticky{position:fixed;left:0;right:0;bottom:0;background:var(--ink);color:#fff;display:flex;justify-content:space-between;align-items:center;padding:10px 16px;gap:10px;transform:translateY(110%);transition:transform .25s;z-index:10;font-size:15px;text-transform:uppercase;letter-spacing:.5px}
.sticky.on{transform:none}.sticky b{color:var(--red)}
.simple{padding:56px 0}.simple h1{font-size:34px;text-transform:uppercase}.simple h2{font-size:20px;border:0;padding:0;margin:26px 0 8px}
.meta{color:var(--grey);font-size:14px}
@media(min-width:760px){.hero h1{font-size:58px}.sticky{display:none}}
@media(max-width:420px){.eq{gap:8px}.eq b{font-size:30px}.eq i{font-size:22px}body{font-size:17px}.hero h1{font-size:34px}.stats{grid-template-columns:1fr}.stat b{font-size:40px}.price{font-size:54px}}
"""

PURCHASE_JS = """<script>
(function(){
  var C = window.NMD || {}, q = new URLSearchParams(location.search);
  var confirmed = q.get("status") === "succeeded" || q.get("payment") === "success" || q.has("receipt_id"), started = 0, done = false;
  try { started = Number(localStorage.getItem("nmd:checkout-started")) || 0; done = sessionStorage.getItem("nmd:purchase") === "1"; } catch(e){}
  var recent = started && (Date.now() - started) < 2*60*60*1000;
  if (done || !(confirmed || recent)) return;
  var p = {content_name:"Protect Your Daughter Online", content_ids:"not-my-daughter", content_type:"product", value:C.value||67, currency:"USD", num_items:1};
  if (typeof fbq === "function") fbq("track", "Purchase", p);
  if (window.posthog && posthog.capture) posthog.capture("Purchase", p);
  var x = C.xEvents || {}, rid = q.get("receipt_id") || q.get("payment") || "";
  if (typeof twq === "function") [].concat(x.Purchase || []).forEach(function(id){ if (id) twq("event", id, {value: p.value, currency: p.currency, conversion_id: rid && rid !== "success" ? rid : undefined}); });
  try { sessionStorage.setItem("nmd:purchase","1"); localStorage.removeItem("nmd:checkout-started"); } catch(e){}
})();
</script>"""

M = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'

THANKS = f"""<main class="simple"><div class="wrap">
<div class="kicker">Payment complete</div>
<h1>You're in. Your playbook is ready.</h1>
<p>Sign in to <a href="https://whop.com/hub/">Whop</a> and open <strong>Protect Your Daughter Online</strong>. Your 3 PDFs are in <strong>Your Playbook Files</strong>:</p>
<ul><li>The Father's Blueprint</li><li>The 15-Minute Connection Kit</li><li>The Daughter's Self-Worth Journal</li></ul>
<p><strong>Start here:</strong> read the Blueprint tonight, then do Day 1 of the 7-day repair plan tomorrow.</p>
<p class="meta">Can't find it? Email {M}.</p>
<p><a class="btn" href="https://whop.com/hub/">Open Whop →</a></p>
</div></main>"""


def legal(title, intro, sections):
    b = f'<main class="simple"><div class="wrap"><h1>{title}</h1><p>{intro}</p><p class="meta">Last updated December 2, 2026 · Questions? {M}</p>'
    for h, ps in sections:
        b += f"<h2>{h}</h2>" + "".join(f"<p>{p}</p>" for p in ps)
    return b + '<p class="meta">This page is meant to make the agreement easier to understand. It is not legal advice.</p></div></main>'


TERMS = legal("Terms & Conditions", "The ground rules for using Protect Your Daughter Online and placing an order.", [
    ("Using Protect Your Daughter Online", [f"These Terms govern your use of the Protect Your Daughter Online website and digital guides (the \"Services\"). By using the Services or placing an order, you agree to these Terms. You can reach us at {M}. The Services are intended for adults."]),
    ("Orders and payment", ["Prices are shown in <strong>USD</strong>. Payments are processed through <strong>Whop</strong>. Prices include any sales tax or VAT."]),
    ("Refunds", [f"Our <a href=\"/refunds/\">Refund Policy</a> applies. You can request a full refund within 30 days of purchase by emailing {M}."]),
    ("Not professional advice", ["The Services are an educational parenting guide. They are not therapy, counselling, medical, legal or law-enforcement advice. If a child is in danger or being exploited, contact the police and the relevant child-protection organization immediately."]),
    ("Intellectual property", ["The guides are licensed to you for personal, non-commercial use. Please don't resell, share or republish them."]),
    ("Liability", ["We can't promise any particular result in your family. To the maximum extent permitted by law, we are not liable for indirect or consequential loss. Nothing here limits rights you have under consumer law."]),
    ("Changes", ["We may update these Terms. The updated version will be posted here with a new date."]),
])
PRIVACY = legal("Privacy Notice", "What we collect, why, and the choices you have.", [
    ("What we collect", ["Your name, email, order and payment status when you buy (through Whop), and device and usage information such as pages viewed and scrolling."]),
    ("How we use it", ["To deliver your purchase, provide support, prevent fraud, measure our ads and improve the site."]),
    ("Analytics and advertising", ["We use PostHog to understand how visitors use this site, including anonymized session recordings, and the Meta Pixel to measure our ads. You can manage cookies in your browser and ad preferences in your Meta account."]),
    ("Who we share it with", ["Whop (payments and delivery), GitHub (hosting), PostHog (analytics) and Meta (ad measurement), and authorities where required by law."]),
    ("Your rights", [f"Depending on where you live, you can ask to access, correct or delete your information, or object to its use. Contact {M}."]),
    ("Children", [f"The Services are for adults and are not directed to anyone under 18. If you believe a child has given us information, contact {M} so we can delete it."]),
])
REFUNDS = legal("Refund Policy", "A plain 30-day refund policy.", [
    ("30 days, no questions", [f"Email {M} from the address you used at checkout within 30 days of purchase, and we'll refund you in full."]),
    ("Access problems", [f"If you paid but can't access your files, check your email (including spam), then contact {M}."]),
    ("Your legal rights", ["This policy doesn't limit any right you have under the law where you live."]),
])


def write(path, content):
    p = DOCS / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content)


DOCS.mkdir(exist_ok=True)
cfg = (ROOT / "config.js").read_text()
VERSION = hashlib.md5((CSS + SITE_JS + cfg).encode()).hexdigest()[:8]
write("styles.css", CSS)
write("site.js", SITE_JS)
write("config.js", cfg)
TITLE = "Protect Your Daughter Online: The Father's Playbook"
DESC = "A 15-minute-a-week system that makes you the person she tells first, before a stranger online gets the chance."
write("index.html", page(TITLE, DESC, INDEX, scripts=f'<script src="https://cdn.whop.com/elements/amber/elements.js" data-whop-elements></script>\n<script src="/site.js?v={VERSION}"></script>'))
write("thank-you/index.html", page("Purchase confirmed | Protect Your Daughter Online", "Your purchase is confirmed.", THANKS, extra_head='<meta name="robots" content="noindex">', scripts=PURCHASE_JS))
write("terms/index.html", page("Terms | Protect Your Daughter Online", "Terms & Conditions", TERMS))
write("privacy/index.html", page("Privacy | Protect Your Daughter Online", "Privacy Notice", PRIVACY))
write("refunds/index.html", page("Refunds | Protect Your Daughter Online", "Refund Policy", REFUNDS))
write(".nojekyll", "")
if DOMAIN:
    write("CNAME", DOMAIN)
print("built docs/ version", VERSION)
