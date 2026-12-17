"""Build The Magnetic Wife v2 (desire-led) early-access page (Stage 2 smoke test).

Run:  python3 mw/build.py
Edit pixel and webhook settings in mw/config.js.

Served at happyspousehappyhouse.love/magnetic-wife/ (built into docs/magnetic-wife/).
Ads link with ?utm_content=a (His Favorite Person) or ?utm_content=b (Do less, be cherished more);
the page swaps its headline to match.
"""
import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parent.parent))
from pinterest_tag import PINTEREST
import hashlib
import shutil
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent
import os
BASE = os.environ.get("MW_BASE", "/magnetic-wife")
OUT = ROOT.parent / "docs" / BASE.strip("/")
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

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,800;0,900;1,400;1,500;1,800;1,900&family=Albert+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">'


def page(title, desc, body, scripts="", head=""):
    v = VERSION
    return f"""<!doctype html>
<html lang="en-US"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="https://d2ol7oe51mr4n9.cloudfront.net/user_3K3OwW5DBcGOrZNp6RsZUDYn5v5/c79a4609-7928-443b-a8cc-d0af11cc3db3.webp">
{FONTS}
<link rel="stylesheet" href="{BASE}/styles.css?v={v}">
{head}<script src="{BASE}/config.js?v={v}"></script>
{PIXEL}
{PINTEREST}
{POSTHOG}
</head><body>
{body}
<footer class="foot"><div class="wrap">
<div class="f-brand">The Magnetic <i>Wife</i></div>
<p>This is a relationship guide, not therapy or counseling. Every marriage is different, and results vary. Research findings are summarized from the published studies named on this page, which did not test this product. If you feel unsafe or controlled in your relationship, please contact the National Domestic Violence Hotline: 1-800-799-7233 or thehotline.org.</p>
<p><a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="{BASE}/privacy/">Privacy</a> · © 2026</p>
</div></footer>
{scripts}
</body></html>"""


def cta(text="Yes, I want early access"):
    return f'<button class="btn" type="button" data-ea>{text}</button>'


def note(src, text):
    return f'<div class="rn"><span class="rn-k">The research</span><p>{text} <span class="rn-s">{src}</span></p></div>'


MICRO = '<p class="micro">$27 once · no subscription · launching in about 7 days, no payment today</p>'

PRICE = 27
LATER_PRICE = 37  # founding price rises to this after launch week; set to None to hide the line

URGENCY = (f'Founding price for the early-access list: <b>${PRICE}</b>. After launch week it goes to ${LATER_PRICE}.'
           if LATER_PRICE else f'<b>${PRICE}</b> once.')

INDEX = f"""

<header class="hero" id="top"><div class="wrap">
  <figure class="scene">
    <img class="scene-img" src="{BASE}/img/hero-dinner-table.webp" width="720" height="900" fetchpriority="high" decoding="async" alt="A candlelit table for two with a rose, a small gift and a card that says For you">
    <div class="msgs" aria-label="Messages from him">
      <div class="msg"><span class="who">Him ❤️</span>Booked us a table at 8. Wear the blue dress.</div>
      <div class="msg"><span class="who">Him ❤️</span>Saw this and thought of you 🌹</div>
      <div class="msg"><span class="who">Him ❤️</span>Don&rsquo;t plan anything Saturday. I&rsquo;ve got it.</div>
    </div>
  </figure>
  <h1 class="c" id="hero-h1">Be The Wife He <em><span class="ul">Can&rsquo;t</span> <span class="ul ul2">Stop Spoiling</span></em></h1>
  <p class="hero-promise c">He books the table, picks the gift and remembers every date. All you do is say yes.</p>
  <script>(function(){{var h=document.getElementById("hero-h1");if(!h)return;function go(){{h.classList.add("go");window.removeEventListener("scroll",f)}}function f(){{if(h.getBoundingClientRect().top<window.innerHeight*.75)go()}}var sc=document.querySelector(".scene");function g(){{if(window.scrollY>30&&sc){{sc.classList.add("go");window.removeEventListener("scroll",g)}}}}window.addEventListener("scroll",g,{{passive:true}});window.addEventListener("scroll",f,{{passive:true}});var m=document.querySelectorAll(".msg"),last=m[m.length-1];if(last)last.addEventListener("animationend",go);setTimeout(go,2500);}})();</script>
  <div class="scene-cta">{cta()}</div>
  <div class="ve">
    <div><b>The outcome</b><span>He pursues, plans and reaches for you</span></div>
    <div><b>The odds</b><span>Every step built on 7 published studies</span></div>
    <div><b>The time</b><span>First shift in 3 days, full plan in 21</span></div>
    <div><b>The effort</b><span>About 10 minutes, and you do less</span></div>
  </div>
  <div class="hero-grid">
    <img class="hero-img photo" src="https://d2ol7oe51mr4n9.cloudfront.net/user_3K3OwW5DBcGOrZNp6RsZUDYn5v5/c79a4609-7928-443b-a8cc-d0af11cc3db3.webp" width="1168" height="880" fetchpriority="high" alt="The Magnetic Wife book, Day 15 card and phone on a breakfast table with coffee and a rose">
    <div class="hero-copy">
      <p class="lead">The Magnetic Wife is a 21-day plan of small daily moves. They take the managing off your plate and make room for him to step up, so you get to feel cherished again.</p>
      <p class="price-line"><b>$27</b> founding price · 7 pieces · lifetime access</p>
      {cta()}
      <p class="micro">✓ 3-Day Test Drive: if home doesn't feel different, every cent back · no payment today</p>
    </div>
  </div>
</div></header>

<div class="strip"><div class="wrap">
  <div class="strip-k">Built on published research from</div>
  <div class="marks"><span>The Gottman Institute</span><span>Harvard</span><span>UC Berkeley</span><span>Northwestern</span><span>UCLA</span><span>Stony Brook</span></div>
</div></div>

<section class="blush"><div class="wrap">
  <div class="kicker">The dream</div>
  <h2>It isn't the big gestures. It's the <em>small moments.</em></h2>
  <div class="cards">
    <div class="sc"><span>01</span>A text at lunch. Just because.</div>
    <div class="sc"><span>02</span>Friday night planned. By him.</div>
    <div class="sc"><span>03</span>A kiss in the kitchen while the pasta boils.</div>
    <div class="sc"><span>04</span>“I'll handle it.” And he does.</div>
  </div>
  {note("The Gottman Institute, six-year follow-up of newlyweds", "Couples who stayed married turned toward each other's small bids for connection <b>86%</b> of the time. Couples who divorced did it <b>33%</b> of the time.")}
</div></section>

<section class="dark"><div class="wrap">
  <div class="kicker">Why it went quiet</div>
  <h2>You haven't lost him. You got <em>promoted to manager.</em></h2>
  <p class="big">Somewhere between the kids' schedules and the shared calendar, you started running the marriage. You plan the dates, send the reminders and keep track of everything. It comes from love. But nobody feels romantic toward their project manager, and the research says so.</p>
  <div class="facts">
    <div class="fact"><div class="fact-n">26 of 32</div><p>different-sex couples in a Harvard study: the woman did more of the invisible work of running the home, especially <b>anticipating what's needed and keeping track</b> of whether it got done.</p><span>Daminger, American Sociological Review, 2019</span></div>
    <div class="fact"><div class="fact-n">1,073</div><p>mothers partnered with men took part in two studies. Doing a large share of the household labor was linked to <b>significantly lower desire for their partner</b>, partly because he started to feel like a dependent.</p><span>Harris, Gormezano &amp; van Anders, Archives of Sexual Behavior, 2022</span></div>
  </div>
  <p class="big em">It isn't that you stopped trying. It's that you're carrying too much. Hand some of it back, and there's room for desire again.</p>
</div></section>

<section><div class="wrap">
  <div class="kicker">What most wives try</div>
  <h2>The usual fixes all <em>add to your load.</em></h2>
  <div class="xs">
    <div class="x"><b>More date nights.</b> Lovely evenings, but you're still the one booking the sitter.</div>
    <div class="x"><b>Having “the talk”.</b> It starts as a wish and lands as a list of complaints.</div>
    <div class="x"><b>Dropping hints.</b> They feel safe. Most men miss them, and you feel unseen.</div>
    <div class="x"><b>The “surrender” books.</b> Some of it rings true, but the tone feels decades old.</div>
    <div class="x"><b>Trying harder.</b> More planning, more doing. More managing.</div>
  </div>
  <p class="turn">This works the other way round: <em>less managing, more receiving.</em></p>
</div></section>

<section class="blush" id="obstacles"><div class="wrap">
  <div class="kicker">Every objection, answered</div>
  <h2>Every reason it hasn't happened yet, <em>solved</em></h2>
  <div class="obs">
    <div class="ob"><p class="o">“I don't have time for another project.”</p><p class="s"><b>Solved:</b> each move takes about 10 minutes, and most take something off your plate. Hard week? Every day has a 2-minute version.</p></div>
    <div class="ob"><p class="o">“He won't change, and he won't read a book.”</p><p class="s"><b>Solved:</b> he doesn't have to. Every move is yours. Feeling appreciated makes people more appreciative and committed in return <span class="cite">(Gordon et al., UC Berkeley, 2012)</span>.</p></div>
    <div class="ob"><p class="o">“I've already tried date nights and talks.”</p><p class="s"><b>Solved:</b> those add to your load. This plan removes load first, because carrying most of it is linked to lower desire <span class="cite">(Harris et al., 2022)</span>.</p></div>
    <div class="ob"><p class="o">“It sounds like submission.”</p><p class="s"><b>Solved:</b> it's the opposite. You ask for more, out loud, and keep your voice, your opinions and your career. No obeying, and no tricks.</p></div>
    <div class="ob"><p class="o">“I'll start strong and forget by day 4.”</p><p class="s"><b>Solved:</b> a short nudge email lands every morning for 21 days with that day's move, and the tracker shows your streak.</p></div>
    <div class="ob"><p class="o">“What if he doesn't notice?”</p><p class="s"><b>Solved:</b> the If-He-Doesn't-Notice Plan covers week two, and the 3-Day Test Drive covers you either way.</p></div>
  </div>
</div></section>

<section id="how"><div class="wrap">
  <div class="kicker">The method</div>
  <h2>Advice says “appreciate him more”. <em>We tell you what to say.</em></h2>
  <div class="ba">
    <div class="ba-x"><div class="t">What you usually hear</div><p>“Show him more appreciation.”</p></div>
    <div class="ba-y"><div class="t">What the plan gives you</div><p>“I noticed you took the kids out this morning without me asking. Thank you. That felt really good.”</p><i>Then stop. No “but”.</i></div>
  </div>
  <p class="mid">The exact move for each day comes in three steps we call <b>the Receive Shift</b>. Each step is built on a published finding:</p>
  <div class="qs"><b>Days 1–3: the Quick Start.</b> One move from each step, back to back, so you feel the shift in the first 3 days. Then weeks 1–3 take each step deeper.</div>
  <ol class="steps">
    <li><div class="sn">Week 1</div><h3>Hand <em>back</em></h3><p>Give back one thing he can own, like the Saturday plan, the car or the grill, and don't correct how he does it.</p><div class="sr"><b>Why:</b> carrying most of the household load is linked to lower desire for a partner <span>(Harris et al., 2022)</span>.</div></li>
    <li><div class="sn">Week 2</div><h3>Light <em>up</em></h3><p>Notice out loud what he gets right, and respond with real enthusiasm when he shares something good.</p><div class="sr"><b>Why:</b> appreciation travels both ways <span>(Gordon et al., UC Berkeley, 2012)</span>, and enthusiastic responses to good news go with higher daily marital satisfaction <span>(Gable et al., UCLA, 2004)</span>.</div></li>
    <li><div class="sn">Week 3</div><h3>Ask and <em>receive</em></h3><p>Say “I'd love…” instead of “Can you remember to…”, invite him to plan something new, then let him deliver.</p><div class="sr"><b>Why:</b> doing something new together raised couples' relationship quality, even in a 7-minute lab task <span>(Aron et al., Stony Brook, 2000)</span>.</div></li>
  </ol>
</div></section>

<section class="dark"><div class="wrap">
  <div class="kicker">Free sample: try it tonight</div>
  <h2>Ever asked where he wants to go for dinner and heard <em>“I don't mind, wherever you want”?</em></h2>
  <p class="big">So you pick. Again. And date night becomes one more thing you organized. Here's how Day 15 starts. Use it this week, free.</p>
  <div class="sample">
    <div class="kicker">Sample move · Day 15</div>
    <h3>“Surprise <em>me.</em>”</h3>
    <div class="st"><div class="t">1. Say this</div><p class="q">“I'd love it if you took me out on Friday. You pick the place. Surprise me.”</p><p>Then change the subject. Don't offer options.</p></div>
    <p class="why"><b>Why it works:</b> you've asked for the feeling, not the logistics. Picking the place becomes his gift to you, not your task, and a new place is exactly the kind of novelty that research links to a closer relationship.</p>
    <h4>But what if he says “Just tell me where”?</h4>
    <div class="st lock"><div class="t">2. If he hands it back</div><p class="q">The exact line that keeps it his, without a standoff.</p><span class="tag">In the guide</span></div>
    <div class="st lock"><div class="t">3. When Friday comes</div><p class="q">How to receive it, even if the place isn't what you'd have picked.</p><span class="tag">In the guide</span></div>
  </div>
  <p class="covers">That's 1 day of 21. The others cover handing back the plans, the weekend he runs, the compliment you used to deflect, what to say when he gets it “wrong”, asking for affection without hinting, and the evening you stop being the one who remembers.</p>
  {cta("Show me the other 20 days")}
</div></section>

<section id="inside"><div class="wrap">
  <div class="kicker">The offer</div>
  <h2>Here's <em>everything</em> you get</h2>
  <div class="stack">
    <div class="sk"><div class="sk-h"><span class="sk-n">01</span><h3>The Magnetic Wife <em>Blueprint</em></h3><span class="sk-t">Core guide</span></div><p>Why the spark goes quiet, how Manager Mode creeps in, and the Receive Shift step by step.</p><p class="sv"><b>Solves:</b> not knowing what went wrong or where to start.</p></div>
    <div class="sk"><div class="sk-h"><span class="sk-n">02</span><h3>The 21-Day <em>Receive Shift Kit</em></h3><span class="sk-t">Core printables</span></div><p>Starts with the 3-day Quick Start, then one small move for each day, each under 10 minutes, with the exact words for handing back, appreciating, asking and receiving.</p><p class="sv"><b>Solves:</b> “I know what to do, but not what to say.”</p></div>
    <div class="sk"><div class="sk-h"><span class="sk-n">03</span><h3>The Receiving <em>Journal</em></h3><span class="sk-t">Core printable</span></div><p>Two minutes each night: what he did, what you let yourself receive, and what you'd love next, plus a 21-day streak tracker.</p><p class="sv"><b>Solves:</b> missing the change while it's happening.</p></div>
    <div class="sk bonus"><div class="sk-h"><span class="sk-n">Bonus 1</span><h3>The 2-Minute <em>Hard-Week Versions</em></h3><span class="sk-t">Printable</span></div><p>A two-minute version of every daily move, for nights when you have nothing left.</p><p class="sv"><b>Solves:</b> “I don't have the energy this week.”</p></div>
    <div class="sk bonus"><div class="sk-h"><span class="sk-n">Bonus 2</span><h3>The Say-It-Instead <em>Cards</em></h3><span class="sk-t">Printable</span></div><p>30 everyday swaps, like “Did you remember to…?” becoming “I'd love it if…”. Keep them on the fridge or in your phone.</p><p class="sv"><b>Solves:</b> finding the right words in the moment.</p></div>
    <div class="sk bonus"><div class="sk-h"><span class="sk-n">Bonus 3</span><h3>The If-He-Doesn't-Notice <em>Plan</em></h3><span class="sk-t">Guide</span></div><p>What to adjust in week two if nothing seems to be changing, and the signs of progress most wives miss.</p><p class="sv"><b>Solves:</b> the fear that it won't work for you.</p></div>
    <div class="sk bonus"><div class="sk-h"><span class="sk-n">Bonus 4</span><h3>21 Daily <em>Nudge Emails</em></h3><span class="sk-t">Email</span></div><p>One short email each morning with that day's move, so you never have to remember where you are.</p><p class="sv"><b>Solves:</b> starting strong and forgetting by day 4.</p></div>
  </div>
  <div class="total">
    <div class="tl"><span>Everything above</span><b>7 pieces</b></div>
    <div class="tl"><span>One couples counseling session</span><b>often $100–250</b></div>
    <div class="tl"><span>One dinner out for two</span><b>more than $27</b></div>
    <div class="tl me"><span>Your founding price</span><b>$27 once</b></div>
  </div>
  <p class="urg">{URGENCY}</p>
  {cta("Yes, I want all 7 pieces")}
</div></section>

<section class="beige" id="guarantee"><div class="wrap c">
  <div class="seal">The<br><b>3-Day</b><br>Test Drive</div>
  <h2>Feel the difference in 3 days, <em>or every cent back</em></h2>
  <p class="gp">Do the first 3 days. If home doesn't feel different, send one email within 30 days of buying and we'll refund every cent. No forms, no questions, and you keep everything. The risk is all ours.</p>
  {cta()}
</div></section>

<section class="dark" id="research"><div class="wrap">
  <div class="kicker">The research</div>
  <h2>Why the odds are <em>on your side</em></h2>
  <p class="big">Every step of the plan maps to a published study. Here's the evidence, and what we did with it.</p>
  <div class="res">
    <div class="r"><div class="u">The Gottman Institute</div><p class="f">Newlyweds followed for six years: couples who stayed married turned toward each other's small bids <b>86%</b> of the time, versus <b>33%</b> for couples who divorced.</p><p class="w">→ The plan is built on small daily moments, not grand gestures.</p></div>
    <div class="r"><div class="u">Harvard</div><p class="f">Women in 26 of 32 different-sex couples did more of the cognitive work of running a home, especially anticipating needs and monitoring progress <span class="cite">(Daminger, 2019)</span>.</p><p class="w">→ We call it Manager Mode, so you can hand it back.</p></div>
    <div class="r"><div class="u">Archives of Sexual Behavior</div><p class="f">Across 1,073 mothers, a larger share of household labor was linked to lower desire for their partner, partly through seeing him as a dependent <span class="cite">(Harris et al., 2022)</span>.</p><p class="w">→ Week 1, Hand back, starts by lightening your load.</p></div>
    <div class="r"><div class="u">UC Berkeley</div><p class="f">People who felt appreciated grew more appreciative, and appreciative partners were more committed and more likely to stay together <span class="cite">(Gordon et al., 2012)</span>.</p><p class="w">→ Week 2, Light up, starts the appreciation loop.</p></div>
    <div class="r"><div class="u">UCLA</div><p class="f">When partners respond to good news enthusiastically, couples report more intimacy and higher daily marital satisfaction <span class="cite">(Gable et al., 2004)</span>.</p><p class="w">→ Week 2 gives you the exact words.</p></div>
    <div class="r"><div class="u">Stony Brook</div><p class="f">Couples who did a new, mildly exciting task together for 7 minutes rated their relationship higher afterwards than couples given a mundane task <span class="cite">(Aron et al., 2000)</span>.</p><p class="w">→ Week 3 invites him to plan something new.</p></div>
    <div class="r"><div class="u">Northwestern</div><p class="f">Three 7-minute writing exercises, 21 minutes in total over a year, stopped the usual decline in marital satisfaction among 120 couples <span class="cite">(Finkel et al., 2013)</span>.</p><p class="w">→ Small, structured steps work. That's why each move takes about 10 minutes.</p></div>
  </div>
</div></section>

<section class="blush"><div class="wrap">
  <div class="kicker">Compare</div>
  <h2>More value, less time, <em>a fraction of the cost</em></h2>
  <div class="tbl-wrap"><table class="cmp">
    <thead><tr><th></th><th>Marriage books</th><th>Couples counseling</th><th>Free advice online</th><th class="me">The Magnetic Wife</th></tr></thead>
    <tbody>
      <tr><td>Tells you what to say, word for word</td><td>Some</td><td>Some</td><td></td><td class="me">✓</td></tr>
      <tr><td>One small move a day, with an end date</td><td></td><td></td><td></td><td class="me">✓</td></tr>
      <tr><td>Works without him signing up</td><td>✓</td><td></td><td>✓</td><td class="me">✓</td></tr>
      <tr><td>About 10 minutes a day</td><td></td><td></td><td>Some</td><td class="me">✓</td></tr>
      <tr><td>Daily reminders so you don't drop off</td><td></td><td>Some</td><td></td><td class="me">✓</td></tr>
      <tr><td>Each step tied to a published study</td><td>Some</td><td>✓</td><td></td><td class="me">✓</td></tr>
      <tr><td>Money back if it doesn't work</td><td></td><td></td><td></td><td class="me">✓</td></tr>
      <tr><td>Price</td><td>$15–25</td><td>Often $100–250 a session</td><td>Free, but scattered</td><td class="me"><b>$27 once</b></td></tr>
    </tbody>
  </table></div>
  {cta("Get all 7 pieces for $27")}
</div></section>

<section><div class="wrap">
  <div class="kicker">Questions</div>
  <h2>Before you <em>sign up</em></h2>
  <details><summary>Is this manipulative?</summary><p>No. There are no tricks, triggers or secret phrases. It's about appreciating what's real, asking for what you want, and letting yourself receive it.</p></details>
  <details><summary>Isn't this just “surrender to your husband”?</summary><p>No. You keep your voice, your opinions and your career. You stop managing the parts of the marriage he can own, and you ask for more of what you'd love.</p></details>
  <details><summary>Is this based on research or opinion?</summary><p>Each step maps to published research, named on this page, from the Gottman Institute, Harvard, UC Berkeley, UCLA, Stony Brook and Northwestern. Those studies didn't test this product. We built the daily moves on what they found.</p></details>
  <details><summary>Does he need to do anything, or read anything?</summary><p>No. The plan is for you. You're welcome to share it with him, and nothing in it is a secret.</p></details>
  <details><summary>How much time does it take?</summary><p>About 10 minutes a day for 21 days, plus two minutes with the journal at night. On hard days, the 2-minute versions keep you going.</p></details>
  <details><summary>How does the guarantee work?</summary><p>It's called the 3-Day Test Drive. Do the first 3 days. If home doesn't feel different, email us within 30 days of buying and we'll refund every cent, and you keep everything.</p></details>
  <details><summary>Will the price really go up?</summary><p>Yes. The $27 founding price is for the early-access list. After launch week, it goes to $37.</p></details>
  <details><summary>Who is it not for?</summary><p>If you're in crisis or thinking about separating, a couples counselor is the better first step. If you feel unsafe or controlled, please contact the National Domestic Violence Hotline: 1-800-799-7233 or thehotline.org.</p></details>
  <details><summary>Why can't I buy it today?</summary><p>It's being finished and launches in about 7 days. Leave your email and we'll send it to you on launch day at the $27 founding price.</p></details>
</div></section>

<section class="dark final" id="offer"><div class="wrap c">
  <div class="kicker">Founding price · early access</div>
  <h2>Friday can go <em>differently</em></h2>
  <ul class="recap">
    <li>The Magnetic Wife Blueprint</li>
    <li>The 21-Day Receive Shift Kit</li>
    <li>The Receiving Journal</li>
    <li>Bonus: the 2-Minute Hard-Week Versions</li>
    <li>Bonus: the Say-It-Instead Cards</li>
    <li>Bonus: the If-He-Doesn't-Notice Plan</li>
    <li>Bonus: 21 Daily Nudge Emails</li>
  </ul>
  <div class="price" id="price">$27</div>
  <p class="once">One payment · no subscription · 3-Day Test Drive</p>
  {cta()}
  <p class="micro">{URGENCY} Launching in about 7 days, so leave your email and we'll send it on launch day.</p>
</div></section>

<div class="sticky" id="sticky"><span>The Magnetic <i>Wife</i> · <b>$27</b></span><button class="btn sm" type="button" data-ea>Early access</button></div>

<div class="modal" id="ea" role="dialog" aria-modal="true" aria-labelledby="ea-t" hidden>
  <div class="sheet">
    <button class="xbtn" type="button" data-close aria-label="Close">×</button>
    <div id="ea-form-wrap">
      <div class="kicker">Lock in the founding price</div>
      <h3 id="ea-t">{NAME} launches in about <em>7 days</em></h3>
      <p>Leave your email and we'll send it to you on launch day at the $27 founding price, with all 7 pieces. There's no payment now, and you can unsubscribe at any time.</p>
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
        <button class="btn" type="submit">Lock in $27</button>
      </form>
    </div>
    <div id="ea-done" hidden>
      <div class="kicker">You're on the list</div>
      <h3>Your $27 founding price <em>is saved.</em></h3>
      <p>We'll email you the day {NAME} launches. Here's a free first move for tonight: tell him one thing he did today that you appreciated, out loud, with no “but” after it. Then just notice what happens.</p>
      <button class="btn ghost" type="button" data-close>Close</button>
    </div>
  </div>
</div>
"""

EXTRA_CSS = """
.hero-promise{font-family:var(--serif);font-size:23px;line-height:1.4;color:#2a1d18;max-width:620px;margin:-4px auto 22px}
.sub-h{font-size:19px;max-width:640px;margin:0 auto 22px;color:#4d3b33}
.ve{display:grid;grid-template-columns:1fr 1fr;gap:1px;background:var(--line);border:1px solid var(--line);margin:0 0 26px}
.ve div{background:#fff;padding:12px 12px}
.ve b{display:block;font-size:10.5px;letter-spacing:2.5px;text-transform:uppercase;color:var(--gold);margin-bottom:2px}
.ve span{font-family:var(--serif);font-size:16px;line-height:1.3;color:var(--ink)}
.obs{display:grid;gap:12px}
.ob{background:#fff;border:1px solid var(--line);padding:18px 20px}
.ob .o{font-family:var(--serif);font-style:italic;font-size:20px;line-height:1.3;color:var(--ink);margin:0 0 8px}
.ob .s{margin:0;font-size:15.5px}.ob .s b{color:var(--accent)}
.ob .cite{color:var(--mute)}
.stack{border:1px solid var(--line);background:#fff}
.sk{padding:20px;border-bottom:1px solid var(--line)}
.sk.bonus{background:#FBF4EA}
.sk-h{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 12px}
.sk-n{font-size:11px;letter-spacing:2.5px;text-transform:uppercase;font-weight:700;color:var(--gold);min-width:64px}
.sk.bonus .sk-n{color:var(--accent)}
.sk h3{font-size:23px;flex:1;min-width:220px}
.sk-t{font-size:11px;letter-spacing:1.5px;text-transform:uppercase;color:var(--mute)}
.sk p{margin:8px 0 0;font-size:15.5px}.sv{font-size:14.5px!important;color:var(--mute)}.sv b{color:var(--ink)}
.total{background:var(--ink);color:#E9DCCB;padding:6px 20px}
.tl{display:flex;justify-content:space-between;gap:12px;padding:12px 0;border-bottom:1px solid #3d2f29;font-size:15px}
.tl b{font-family:var(--serif);font-weight:400;font-size:19px;color:#FFF8ED;white-space:nowrap}
.tl.me{border-bottom:0}.tl.me span{color:var(--gold);text-transform:uppercase;letter-spacing:2px;font-size:12px;font-weight:700;align-self:center}.tl.me b{font-size:30px;color:var(--coral)}
.urg{text-align:center;margin:20px 0;font-size:15.5px}
#inside>.wrap>.btn{max-width:440px;margin:0 auto}
.seal{width:150px;height:150px}.seal b{font-size:19px}
@media(min-width:700px){.ve{grid-template-columns:repeat(4,1fr)}.obs{grid-template-columns:1fr 1fr}}
"""

SITE_JS = """(function(){
  var V = {
    a: ['Be The Wife He <em><span class="ul">Can&rsquo;t</span> <span class="ul ul2">Stop Spoiling</span></em>', null],
    b: ['Stop running the marriage. <em>Start being romanced.</em>', "Your first shift in 3 days, the full change in 21. Step out of &ldquo;Manager Mode&rdquo; in about 10 minutes a day, so he plans, pursues and shows up. No hard talks, no &ldquo;surrender&rdquo;, and nothing he has to read."]
  };
  var q = new URLSearchParams(location.search), ac = (q.get("utm_content")||"").toLowerCase().replace(/^ad[-_ ]?/,"").charAt(0);
  try { var v = V[ac], h1 = document.getElementById("hero-h1");
    if (v && h1){ h1.innerHTML = v[0]; if (v[1]){ var l = document.getElementById("hero-lead"); if (l) l.innerHTML = v[1]; } } } catch(e){}
  var C = window.MW || {}, P = {content_name:"The Magnetic Wife", content_ids:"magnetic-wife-v2", content_type:"product", value:C.value||27, currency:"USD"};
  function track(n, p, custom){ if (typeof fbq === "function") fbq(custom ? "trackCustom" : "track", n, p || {}); if (window.posthog && posthog.capture) posthog.capture(n, p || {}); }
  function once(el, cb){ if (!el) return; if (!("IntersectionObserver" in window)) { cb(); return; } var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if (e.isIntersecting){ cb(); io.disconnect(); } }); }, {threshold:0.3}); io.observe(el); }
  function ph(n){ return function(){ if (window.posthog && posthog.capture) posthog.capture(n, P); }; }
  once(document.getElementById("inside"), function(){ track("ViewContent", P); });
  once(document.getElementById("how"), ph("ReachedMechanism"));
  once(document.getElementById("research"), ph("ReachedResearch"));
  once(document.getElementById("obstacles"), ph("ReachedObjections"));
  once(document.getElementById("guarantee"), ph("ReachedGuarantee"));
  once(document.getElementById("price"), ph("ReachedFinalOffer"));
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
:root{--ivory:#FFF8ED;--blush:#F6EEE6;--beige:#E6D8C2;--ink:#1C1412;--text:#2B201C;--mute:#7a6253;--line:#E6D8C2;--accent:#D4553F;--accent2:#B8432F;--coral:#E8957F;--gold:#C9974F;
--serif:"Playfair Display",Georgia,"Times New Roman",serif;--sans:"Albert Sans",system-ui,sans-serif}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;font-family:var(--sans);color:var(--text);background:var(--ivory);font-size:17.5px;line-height:1.65}
body.lock{overflow:hidden}
.wrap{max-width:760px;margin:0 auto;padding:0 22px}.c{text-align:center}
h1,h2,h3,h4{font-family:var(--serif);font-weight:400;line-height:1.08;margin:0;color:var(--ink);letter-spacing:-.3px}
em{font-style:italic;color:var(--accent)}
.kicker{text-transform:uppercase;letter-spacing:3.5px;font-size:12px;font-weight:600;color:var(--accent);margin-bottom:14px}
.topbar{display:block;background:var(--ink);color:#F1E6D8;text-align:center;font-size:13px;letter-spacing:1.5px;text-transform:uppercase;padding:11px 14px;text-decoration:none}
.topbar u{text-decoration-color:var(--gold);text-underline-offset:3px}
.hero{padding:18px 0 34px;background:var(--ivory)}
.pre{font-family:var(--serif);font-style:normal;font-size:20px;line-height:1.45;color:#fff;background:#6B4A3C;border-radius:6px;padding:16px 24px;margin:0 auto 22px;max-width:600px}
.hero h1{font-family:var(--serif);font-weight:900;font-size:46px;line-height:1.02;margin:6px auto 14px;max-width:820px;letter-spacing:-1px;margin-bottom:24px}
.hero h1 em{display:block;font-family:var(--serif);font-style:normal;font-weight:900;color:var(--ivory);letter-spacing:-.5px}
.scene{position:relative;margin:0 auto 28px;max-width:560px;border-radius:18px;overflow:hidden;box-shadow:0 26px 60px rgba(28,20,18,.22);background:#3a2620}
.scene-img{display:block;width:100%;height:auto;aspect-ratio:4/5;object-fit:cover}
.msgs{position:absolute;left:14px;right:14px;bottom:16px;display:flex;flex-direction:column;gap:9px;align-items:flex-start}
.msg{max-width:82%;background:rgba(255,255,255,.94);color:#1c1412;font:500 16px/1.35 var(--sans);padding:10px 14px 11px;border-radius:18px 18px 18px 5px;box-shadow:0 8px 22px rgba(0,0,0,.18);opacity:0;transform:translateY(12px) scale(.96);animation:pop .4s cubic-bezier(.2,.8,.2,1.2) forwards;text-align:left}
.msg .who{display:block;font-size:11.5px;font-weight:700;letter-spacing:.4px;color:var(--accent);margin-bottom:2px}
.msg:nth-child(1){animation-delay:.3s}.msg:nth-child(2){animation-delay:.85s}.msg:nth-child(3){animation-delay:1.4s}
@keyframes pop{to{opacity:1;transform:none}}
.scene.go .msg:nth-child(1){animation-delay:0s}.scene.go .msg:nth-child(2){animation-delay:.15s}.scene.go .msg:nth-child(3){animation-delay:.3s}
.hero h1 .ul{position:relative;display:inline-block;z-index:0;padding:0 .12em;margin:.06em .1em}
.hero h1 .ul::before{content:'';position:absolute;z-index:-1;left:-.22em;right:-.22em;top:-.14em;bottom:-.16em;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 100' preserveAspectRatio='none'%3E%3Cpath fill='%23D4553F' d='M8 30 C60 12 140 18 210 14 C280 10 350 8 394 22 C398 40 392 58 396 74 C340 92 260 86 190 90 C120 94 50 92 6 80 C2 62 10 46 8 30 Z'/%3E%3Cpath fill='%23D4553F' opacity='.6' d='M20 14 C120 4 260 2 380 10 L382 16 C260 10 120 12 22 22 Z'/%3E%3Cpath fill='%23D4553F' opacity='.6' d='M14 86 C120 98 280 96 388 84 L386 92 C280 102 120 104 16 94 Z'/%3E%3C/svg%3E") center/100% 100% no-repeat;filter:drop-shadow(0 6px 14px rgba(212,85,63,.3));clip-path:inset(0 100% 0 0)}
.hero h1 .ul2{white-space:nowrap}.hero h1 .ul2::before{bottom:-.3em}.hero h1.go .ul::before{animation:brush .5s cubic-bezier(.6,0,.3,1) forwards}.hero h1.go .ul2::before{animation-delay:.5s}
@keyframes brush{to{clip-path:inset(0 0 0 0)}}
@media (prefers-reduced-motion:reduce){.hero h1 .ul::before{animation:none;clip-path:none}}
.scene-cta{max-width:560px;margin:6px auto 30px}.scene-cta .btn{border-radius:999px;box-shadow:0 12px 26px rgba(212,85,63,.35)}
@media (prefers-reduced-motion:reduce){.msg{animation:none;opacity:1;transform:none}}
.hero-grid{display:grid;gap:18px;align-items:center}
.hero-img{display:block;width:100%;height:auto;max-width:560px;margin:0 auto}
.hero-img.photo{box-shadow:0 24px 50px rgba(28,20,18,.18)}
.lead{font-size:18.5px;margin:0 0 14px}
.trio{font-size:13px;letter-spacing:2px;text-transform:uppercase;font-weight:600;color:var(--mute);margin:0 0 14px}
.price-line{margin:0 0 14px;font-size:15px;color:var(--mute)}.price-line b{font-family:var(--serif);font-size:30px;color:var(--ink);font-weight:500;margin-right:4px}
.btn{display:block;width:100%;font:700 15px/1.2 var(--sans);letter-spacing:2.5px;text-transform:uppercase;background:var(--accent);color:#fff;border:0;border-radius:0;padding:21px 26px;cursor:pointer;text-align:center;text-decoration:none;transition:background .15s}
.btn:hover{background:var(--accent2)}
.btn:focus-visible{outline:3px solid var(--ink);outline-offset:3px}
.btn.ghost{background:transparent;border:1.5px solid var(--ink);color:var(--ink);margin-top:8px}
.micro{font-size:13px;color:var(--mute);margin:12px 0 0}
.strip{background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:22px 0;text-align:center}
.strip-k{font-size:11px;letter-spacing:3px;text-transform:uppercase;color:var(--mute);font-weight:600;margin-bottom:10px}
.marks{display:flex;flex-wrap:wrap;justify-content:center;gap:6px 22px}
.marks span{font-family:var(--serif);font-size:19px;color:#4a3a33;white-space:nowrap}
section{padding:64px 0}
section.blush{background:var(--blush)}section.beige{background:var(--beige)}
h2{font-size:36px;margin:0 0 22px}
.big{font-size:18.5px;margin:0 0 16px}
.cards{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:0 0 24px}
.sc{background:#fff;border:1px solid var(--line);padding:18px 16px;font-family:var(--serif);font-size:19px;line-height:1.3;color:var(--ink)}
.sc span{display:block;font-family:var(--sans);font-size:11px;letter-spacing:2.5px;color:var(--gold);font-weight:700;margin-bottom:8px}
.rn{border-left:3px solid var(--gold);background:#fff;padding:16px 18px}
.rn-k{display:block;font-size:11px;letter-spacing:3px;text-transform:uppercase;font-weight:700;color:var(--gold);margin-bottom:4px}
.rn p{margin:0;font-size:16px}.rn-s{display:block;font-size:13px;color:var(--mute);margin-top:4px}
.dark{background:var(--ink);color:#E9DCCB}
.dark h2,.dark h3{color:#FFF8ED}.dark em{color:var(--coral)}
.dark .kicker{color:var(--gold)}
.facts{display:grid;gap:14px;margin:26px 0}
.fact{border:1px solid #3d2f29;background:#241a17;padding:20px}
.fact-n{font-family:var(--serif);font-size:44px;line-height:1;color:var(--coral);margin-bottom:8px}
.fact p{margin:0 0 10px;font-size:16px}.fact span{font-size:12.5px;color:#a8917f;letter-spacing:.3px}
.big.em{font-family:var(--serif);font-style:italic;font-size:22px;line-height:1.4;color:#FFF8ED;margin:0}
.xs{display:grid;gap:0;margin-top:6px;border-top:1px solid var(--line)}
.x{padding:16px 0 16px 38px;position:relative;font-size:16.5px;border-bottom:1px solid var(--line)}
.x:before{content:"\\2715";position:absolute;left:6px;top:16px;color:var(--accent);font-weight:700}
.turn{font-family:var(--serif);font-size:24px;line-height:1.3;margin:26px 0 0;color:var(--ink)}
.ba{display:grid;gap:12px;margin:0 0 24px}
.ba>div{padding:18px 20px;background:#fff}
.ba-x{border:1px dashed #c9b49e}.ba-x p{color:var(--mute);text-decoration:line-through;text-decoration-color:rgba(122,98,83,.5)}
.ba-y{border:1.5px solid var(--ink)}
.ba .t{font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:2.5px;color:var(--mute)}
.ba p{margin:8px 0 0;font-family:var(--serif);font-size:20px;line-height:1.35;color:var(--ink)}.ba i{display:block;margin-top:8px;font-size:14.5px;color:var(--mute)}
.mid{margin:0 0 18px}
.steps{list-style:none;padding:0;margin:0;display:grid;gap:14px}
.steps li{background:#fff;border:1px solid var(--line);padding:22px 20px}
.sn{font-size:11px;letter-spacing:3px;text-transform:uppercase;font-weight:700;color:var(--gold)}
.steps h3{font-size:30px;margin:4px 0 8px}
.steps p{margin:0 0 12px;font-size:16px}
.sr{font-size:14px;color:var(--mute);border-top:1px solid var(--line);padding-top:10px}.sr b{color:var(--ink)}.sr span{white-space:nowrap}
.sample{background:var(--ivory);color:var(--text);padding:26px 22px;margin:24px 0}
.sample .kicker{color:var(--accent)}
.sample h3{font-size:34px;margin:0 0 16px;color:var(--ink)}.sample em{color:var(--accent)}
.sample h4{font-size:21px;margin:20px 0 12px}
.st{background:#fff;border:1px solid var(--line);padding:16px 18px;margin:0 0 12px;position:relative}
.st .t{font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:2.5px;color:var(--mute)}
.st .q{font-family:var(--serif);font-size:20px;line-height:1.35;margin:8px 0 6px;color:var(--ink)}
.st p{margin:0;font-size:15.5px}
.st.lock .q{color:#a3907f;font-style:italic}
.why{font-size:15.5px;margin:4px 0 0}
.tag{display:inline-block;margin-top:8px;background:var(--ink);color:#F1E6D8;font-size:10px;font-weight:700;padding:5px 9px;text-transform:uppercase;letter-spacing:1.5px}
.covers{font-size:15px;color:#b9a594;margin:0 0 24px}
.items{display:grid;gap:14px;margin-top:4px}
.item{background:#fff;border:1px solid var(--line);padding:24px 22px}
.item>span{display:block;font-family:var(--serif);font-size:30px;color:var(--gold);line-height:1;margin-bottom:10px}
.item h3{font-size:24px;margin:0 0 8px}.item p{margin:0;font-size:15.5px}
.anchor{margin:22px 0 0;font-size:17px}
.seal{width:120px;height:120px;border-radius:50%;border:1.5px solid var(--ink);margin:0 auto 22px;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:11px;letter-spacing:2.5px;text-transform:uppercase;line-height:1.3;outline:1px solid var(--ink);outline-offset:5px}
.seal b{font-family:var(--serif);font-size:22px;letter-spacing:0;text-transform:none;font-weight:400;font-style:italic}
.gp{max-width:560px;margin:0 auto 26px}
.beige .btn{max-width:420px;margin:0 auto}
.res{display:grid;gap:12px;margin-top:22px}
.r{background:#241a17;border:1px solid #3d2f29;padding:20px}
.u{font-family:var(--serif);font-size:22px;color:#FFF8ED}
.r .f{margin:8px 0 10px;font-size:15.5px}.r .w{margin:0;font-size:14.5px;color:var(--gold)}
.cite{color:#a8917f;font-size:13px;white-space:nowrap}
.tbl-wrap{overflow-x:auto;margin:6px -22px 26px;padding:0 22px}
.cmp{border-collapse:collapse;width:100%;min-width:640px;background:#fff;font-size:14.5px;border:1px solid var(--line)}
.cmp th,.cmp td{padding:13px 12px;border-bottom:1px solid var(--line);text-align:center;vertical-align:middle}
.cmp th{font-size:11px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:var(--mute)}
.cmp td:first-child,.cmp th:first-child{text-align:left}.cmp td:first-child{font-weight:600}
.cmp .me{background:var(--ink);color:#FFF8ED}
.cmp th.me{color:var(--gold)}.cmp td.me{font-size:16px;font-weight:700}
.blush>.wrap>.btn{max-width:420px;margin:0 auto}
details{border-top:1px solid var(--line);padding:18px 0}details:last-of-type{border-bottom:1px solid var(--line)}
summary{cursor:pointer;font-family:var(--serif);list-style:none;font-size:20px;color:var(--ink)}
summary::-webkit-details-marker{display:none}
summary:after{content:"+";float:right;color:var(--accent);font-family:var(--sans)}details[open] summary:after{content:"\\2013"}
details p{margin:10px 0 0;font-size:16px}
.final h2{font-size:42px}
.recap{list-style:none;padding:0;margin:22px auto;max-width:360px;text-align:left}
.recap li{padding:10px 0 10px 30px;position:relative;border-bottom:1px solid #3d2f29}
.recap li:before{content:"\\2713";position:absolute;left:4px;color:var(--gold);font-weight:800}
.price{font-family:var(--serif);font-size:76px;line-height:1;color:#FFF8ED;margin:14px 0 6px}
.once{color:#b9a594;font-size:14px;letter-spacing:1px;text-transform:uppercase;margin:0 0 22px}
.final .btn{max-width:440px;margin:0 auto}
.final .micro{color:#a8917f}
.foot{background:var(--ink);color:#a8917f;font-size:13px;padding:30px 0 100px;border-top:1px solid #3d2f29}
.f-brand{font-family:var(--serif);font-size:22px;color:#FFF8ED}.f-brand i{color:var(--coral)}
.foot a{color:#E9DCCB}.foot p{margin:10px 0 0}
.sticky{position:fixed;left:0;right:0;bottom:0;background:var(--ink);color:#FFF8ED;display:flex;justify-content:space-between;align-items:center;padding:10px 14px 10px 18px;gap:10px;transform:translateY(110%);transition:transform .25s;z-index:10;font-family:var(--serif);font-size:17px}
.sticky i{color:var(--coral)}.sticky b{font-weight:500}
.sticky.on{transform:none}
.btn.sm{width:auto;font-size:12px;padding:13px 16px}
.modal{position:fixed;inset:0;background:rgba(28,20,18,.65);display:flex;align-items:flex-end;justify-content:center;z-index:20}
.modal[hidden]{display:none}
.sheet{position:relative;background:var(--ivory);width:100%;max-width:520px;padding:30px 22px 26px;max-height:92vh;overflow:auto}
.sheet h3{font-size:30px;margin:0 0 10px}
.sheet p{font-size:15.5px;margin:0 0 16px}
.xbtn{position:absolute;right:12px;top:10px;background:none;border:0;font-size:30px;line-height:1;color:var(--mute);cursor:pointer;padding:6px 10px}
label{display:block;font-size:13px;font-weight:700;letter-spacing:.5px;margin:14px 0 6px}label small{font-weight:400;color:var(--mute)}
input,select{width:100%;font:16px var(--sans);padding:15px;border:1px solid #c9b49e;border-radius:0;background:#fff;color:var(--ink)}
input:focus,select:focus{outline:none;border-color:var(--ink)}
form .btn{margin-top:20px}
.err{color:#9b2c2c;font-size:14px;margin:8px 0 0}
.simple{padding:40px 0}.simple h1{font-size:38px;margin-bottom:12px}.simple h2{font-family:var(--sans);font-weight:700;font-size:17px;margin:24px 0 6px}
.meta{color:var(--mute);font-size:14px}
@media(min-width:700px){
 .hero{padding:40px 0 46px}.hero h1{font-size:68px}.pre{font-size:22px}
 h2{font-size:46px}
 .cards{grid-template-columns:repeat(4,1fr)}
 .facts,.ba{grid-template-columns:1fr 1fr}
 .res{grid-template-columns:1fr 1fr}
 .items{grid-template-columns:repeat(3,1fr)}
 .modal{align-items:center}
 .sticky{display:none}.foot{padding-bottom:40px}
 .tbl-wrap{margin:6px 0 30px;padding:0}
 .dark>.wrap>.btn{max-width:420px;margin:0 auto}
}
@media(min-width:960px){
 .wrap{max-width:1040px}
 .hero-grid{grid-template-columns:1.1fr .9fr;gap:44px}
 .hero-img{max-width:none}
 .res{grid-template-columns:repeat(3,1fr)}.res .r:last-child{grid-column:span 3}
 .steps{grid-template-columns:repeat(3,1fr)}
 section .wrap>h2{max-width:860px}
 .dark .big,.turn{max-width:820px}
}
@media(max-width:380px){.hero h1{font-size:40px}.cards{grid-template-columns:1fr}.price{font-size:64px}}
"""
CSS += EXTRA_CSS + ".qs{background:var(--ink);color:#F1E6D8;padding:14px 18px;margin:0 0 14px;font-size:15.5px}.qs b{color:var(--gold)}"

# Variant B: the same offer laid out like the Not My Daughter page (MW_VARIANT=b).
if os.environ.get("MW_VARIANT", "b") == "b":
    import sys
    sys.path.insert(0, str(ROOT))
    import variant_b
    _hero = INDEX[INDEX.index('<header class="hero"'):INDEX.index('  <div class="scene-cta">')]
    _tail = INDEX[INDEX.index('<div class="sticky"'):]
    INDEX = variant_b.body(_hero, cta, _tail, BASE)
    CSS += variant_b.CSS
    POSTHOG = POSTHOG.replace("posthog.register({offer:'magnetic-wife-v2'});", "posthog.register({offer:'magnetic-wife-v2',page_variant:'b'});")
# Variant C: the story page rebuilt on the RMBC II structure (MW_VARIANT=c).
if os.environ.get("MW_VARIANT", "b") == "c":
    import sys
    sys.path.insert(0, str(ROOT))
    import variant_b, variant_c
    _hero = INDEX[INDEX.index('<header class="hero"'):INDEX.index('  <div class="scene-cta">')]
    _tail = INDEX[INDEX.index('<div class="sticky"'):]
    INDEX = variant_c.body(_hero, cta, _tail, BASE)
    CSS += variant_b.CSS + variant_c.CSS
    POSTHOG = POSTHOG.replace("posthog.register({offer:'magnetic-wife-v2'});", "posthog.register({offer:'magnetic-wife-v2',page_variant:'c'});")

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
TITLE = f"{NAME} | Be The Wife He Can't Stop Spoiling"
DESC = "Your first shift in 3 days, the full change in 21: small daily moves for wives who want to feel pursued again, by doing less, not more."
if os.environ.get("MW_VARIANT", "b") in ("b", "c"):
    write("index.html", page(TITLE, DESC, INDEX, head=f'<link rel="preload" as="image" href="{BASE}/img/hero-dinner-table.webp" type="image/webp" fetchpriority="high">\n', scripts=f'<script src="https://cdn.whop.com/elements/amber/elements.js" data-whop-elements defer></script>\n<script src="{BASE}/site.js?v={VERSION}"></script>'))
    write("thank-you/index.html", page(f"Payment complete | {NAME}", "Your purchase is confirmed.", variant_b.thanks(BASE, EMAIL), scripts=variant_b.PURCHASE_JS).replace("<head>", '<head><meta name="robots" content="noindex">', 1))
else:
    write("index.html", page(TITLE, DESC, INDEX, scripts=f'<script src="{BASE}/site.js?v={VERSION}"></script>'))
write("privacy/index.html", page(f"Privacy | {NAME}", "Privacy notice", PRIVACY))
print("built", OUT, "version", VERSION)
