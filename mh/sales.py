"""Sales page for The 21-Day Morning & Chore Ownership Playbook ($27).

Same structure, components and checkout as the live Magnetic Wife page (variant C:
hero with message bubbles and brush headline, story sections, mechanism, free sample,
research, the stack, cost, the checkout card, FAQ and close), in the Parenting Compass
neutral palette. Styles are read from the Magnetic Wife build files so the two pages
stay in step.

Run:  python3 mh/sales.py                       (preview at /mornings-v2/, noindex)
      MH_BASE=/mornings MH_LIVE=1 python3 mh/sales.py   (live at /mornings/)
Settings (Whop plan, pixel) live in mh/config.js.
"""
import ast
import hashlib
import os
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
REPO = ROOT.parent
sys.path.insert(0, str(REPO))
from pinterest_tag import PINTEREST  # noqa: E402

BASE = os.environ.get("MH_BASE", "/mornings-v2")
LIVE = os.environ.get("MH_LIVE") == "1"
OUT = REPO / "docs" / BASE.strip("/")
EMAIL = "slavacreatives@gmail.com"
OFFER = "morning-chore-playbook"
NAME = "The 21-Day Morning &amp; Chore Ownership Playbook"
NAME_TXT = "The 21-Day Morning & Chore Ownership Playbook"
PRICE = 27

CFG = (ROOT / "config.js").read_text()
PID = (re.search(r'pixelId:\s*"(\d*)"', CFG) or [None, ""])[1]

CDN = "https://d2ol7oe51mr4n9.cloudfront.net/user_3K3OwW5DBcGOrZNp6RsZUDYn5v5/"
IMG = {
    "hero": CDN + "b8431b54-5dc2-429c-92e1-720a4e7e1456.webp",
    "bed": CDN + "45951001-63cb-422f-9301-dc8efba8837c.webp",
    "hallway": CDN + "73ed165b-8b32-441c-90a3-1f1e64fe2fc4.webp",
    "fridge": CDN + "fde24250-51af-4795-b986-75bd7295f5e4.webp",
    "mockup": CDN + "3595c860-8643-41ac-a272-243222b95b4e.webp",
    "after": CDN + "1db94793-f3df-4933-9ad6-b7c5aeb57a14.webp",
    "pod": CDN + "2f3e30af-9510-49af-b420-a7ea133e1f72.webp",
    "school": CDN + "23277ada-7205-47d5-8969-086548eabc80.webp",
}


# ---------- styles: taken from the Magnetic Wife build, recoloured ----------
def _strings(path, names):
    tree = ast.parse(path.read_text())
    out = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            n = node.targets[0].id
            if n in names and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
                out[n] = node.value.value
    return out


MW = REPO / "mw"
_b = _strings(MW / "build.py", {"CSS", "EXTRA_CSS"})
CSS_MW = (_b["CSS"] + _b["EXTRA_CSS"] + _strings(MW / "variant_b.py", {"CSS"})["CSS"]
          + _strings(MW / "variant_c.py", {"CSS"})["CSS"])

# Magnetic Wife colour -> Parenting Compass neutral colour
PALETTE = [
    ("%23D4553F", "%23F2B57E"),
    ("#FFF8ED", "#FBF7EF"), ("#F6EEE6", "#F3EEE3"), ("#E6D8C2", "#E4DCCB"), ("#1C1412", "#1F2A2E"),
    ("#2B201C", "#2C3438"), ("#7a6253", "#69726F"), ("#D4553F", "#3F6B52"), ("#B8432F", "#2F5640"),
    ("#E8957F", "#F2B57E"), ("#C9974F", "#B06F2E"), ("#F4C5A5", "#F2C79A"), ("#F6E3D6", "#F6EBDD"),
    ("#F1E6D8", "#EDEFEA"), ("#4d3b33", "#3B4447"), ("#5b463c", "#4A5356"), ("#3a2620", "#2A3538"),
    ("#E9DCCB", "#E3E7E3"), ("#3d2f29", "#3A4649"), ("#241a17", "#263236"), ("#a8917f", "#9AA5A3"),
    ("#b9a594", "#AEB7B4"), ("#c9b49e", "#C9C3B5"), ("#a3907f", "#9AA5A3"), ("#2a1d18", "#26302F"),
    ("#FBF4EA", "#F7F3EA"), ("#4a3a33", "#43494A"), ("#6B4A3C", "#4F5B5A"), ("#1c1412", "#1F2A2E"),
    ("rgba(212,85,63", "rgba(63,107,82"), ("rgba(28,20,18", "rgba(31,42,46"), ("rgba(56,41,35", "rgba(31,42,46"),
    ("rgba(122,98,83", "rgba(105,114,111"), ("rgba(241,230,216", "rgba(237,239,234"),
    ('"Playfair Display"', '"Fraunces"'), ('"Albert Sans"', '"Nunito Sans"'),
]
CSS = CSS_MW
for a, b in PALETTE:
    CSS = re.sub(re.escape(a), b, CSS, flags=re.I)

CSS += """
/* Morning playbook additions: Morning Light palette, Fraunces + Nunito Sans */
body{font-family:var(--sans)}
.hero h1{font-weight:800;letter-spacing:-1.2px}
.hero h1 em{color:var(--ink);font-weight:800}
.hero h1 .ul::before{filter:drop-shadow(0 6px 14px rgba(242,181,126,.45))}
.b-big,.b-pic figcaption,.b-pay-t,.b-seal b,.b-price{font-weight:700}
.b-big em,.b-pic figcaption em{font-weight:500}
.pc-brand{font-family:"Instrument Serif",Georgia,serif;font-weight:700;font-size:20px;letter-spacing:.2px;color:var(--ink);text-align:center;padding:14px 0 0}
.pc-brand:before{content:"";display:inline-block;width:10px;height:10px;border-radius:50%;background:#F2B57E;margin-right:8px;vertical-align:1px;box-shadow:0 0 0 4px rgba(242,181,126,.25)}
.f-brand{font-family:"Instrument Serif",Georgia,serif;font-weight:700}
.b-pay-get li:before{content:"\\2713";font-size:14px;top:5px;font-weight:700}
#checkout-fallback .soon{font-size:14px;color:var(--mute);text-align:center;margin:10px 0 0}
/* desktop: two-column hero (school vs home left, pitch right) */
@media (min-width:960px){
 .hero2{padding:24px 0 48px}
 .hero2 .wrap{display:grid;grid-template-columns:minmax(0,520px) minmax(0,1fr);column-gap:64px;align-items:center;max-width:1120px;text-align:left;grid-auto-flow:dense}
 .hero2 .dip{grid-column:1;grid-row:1/span 5;margin:0;max-width:none}
 .hero2 .h-kick,.hero2 h1,.hero2 .hero-promise,.hero2 .b-cta,.hero2 .b-trust{grid-column:2;margin-left:0;margin-right:0;text-align:left}
 .hero2 h1{font-size:clamp(48px,4.6vw,68px)}
 .hero2 h1 em{display:block}
 .hero2 .hero-promise{font-size:21px;max-width:30em}
 .hero2 .b-cta{width:100%;max-width:420px;justify-self:start;margin:0!important}.hero2 .b-cta .btn{width:100%}
 .hw .wrap{max-width:1040px;display:grid;grid-template-columns:minmax(0,480px) minmax(0,1fr);column-gap:56px;align-items:center}
 .hw .c-k,.hw .hw-steps{grid-column:1/-1}
 .hw .hw-steps{max-width:760px}
 .hw .ba-slide{grid-column:1;grid-row:3/span 2;margin:0}
 .hw .ba-cap{grid-column:1;grid-row:5}
 .hw .ve{grid-column:2;grid-row:3/span 2;align-self:center;margin:0;grid-template-columns:1fr 1fr}
 .hero2 .dip{gap:14px}
}
/* hero overlay: their checklist ticking itself (not messages) */
.msgs.tick .msg{border-radius:12px;font-weight:700;padding:8px 14px 9px}
.msgs.tick .msg .who{font-weight:700;letter-spacing:1px;text-transform:uppercase;font-size:10.5px;color:#B06F2E}
/* new hero: kicker, headline, slider as the hero visual, value boxes */
.hero2{padding-top:10px}
.hero2 .wrap{text-align:center}
.h-kick{font:700 12.5px/1.45 var(--sans);letter-spacing:1.6px;text-transform:uppercase;color:#B06F2E;max-width:28em;margin:6px auto 10px;text-wrap:balance}
.hero2 h1{margin:0 auto 12px}
.hero2 .hero-promise{margin:0 auto 18px;text-wrap:balance}
.hero-ba{width:min(100%,calc(52svh*.8),560px);margin:0 auto 8px}
.hero2 .ba-cap{margin:0 0 16px}
.hero2 .b-cta{margin:0 auto}
.hero2 .ve{margin:22px 0 0;text-align:left}
.c-proof-dark{background:#263236;border-color:#F2B57E;color:#E3E7E3}.c-proof-dark b{color:#fff}.c-proof-dark small{color:#9AA5A3}
/* hero diptych: school vs home */
.dip{display:grid;grid-template-columns:1fr 1fr;gap:10px;max-width:560px;margin:4px auto 18px}
.dip figure{margin:0;position:relative;border-radius:14px;overflow:hidden;box-shadow:0 16px 36px rgba(31,42,46,.18);aspect-ratio:4/5;background:#2A3538}
.dip img{display:block;width:100%;height:100%;object-fit:cover}
.dip figcaption{position:absolute;left:0;right:0;bottom:0;padding:34px 10px 10px;background:linear-gradient(transparent,rgba(31,42,46,.88));color:#EDEFEA;font:500 12.5px/1.3 var(--sans);text-align:left}
.dip figcaption b{display:block;font:700 15px/1.2 var(--serif);color:#fff;margin-bottom:2px}
.dip figure:first-child figcaption b{color:#F2B57E}
.hw{padding-top:clamp(20px,6vw,40px)!important}
.hw-steps{list-style:none;padding:0;margin:0 auto 22px;display:grid;grid-template-columns:repeat(3,1fr);gap:8px;max-width:560px}
.hw-steps li{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 8px;text-align:center;font-size:13px;line-height:1.35;color:var(--mute)}
.hw-steps span{display:grid;place-content:center;width:26px;height:26px;margin:0 auto 6px;border-radius:50%;background:#F2B57E;color:#1F2A2E;font:800 13px/1 var(--sans)}
.hw-steps b{display:block;font:700 16px/1.2 var(--serif);color:var(--ink);margin-bottom:2px}
.hw .ve{text-align:left;max-width:560px;margin:18px auto 0}
/* before / after slider */
.ba-slide{position:relative;max-width:min(100%,560px);margin:8px auto 12px;border-radius:18px;overflow:hidden;box-shadow:0 26px 60px rgba(31,42,46,.22);aspect-ratio:4/5;background:#2A3538;touch-action:pan-y}
.ba-slide img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
.ba-slide .ba-top{clip-path:inset(0 calc(100% - var(--x,50%)) 0 0)}
.ba-slide .ba-line{position:absolute;top:0;bottom:0;left:var(--x,50%);width:3px;margin-left:-1.5px;background:#FBF7EF;box-shadow:0 0 12px rgba(0,0,0,.35);pointer-events:none}
.ba-slide .ba-knob{position:absolute;top:50%;left:var(--x,50%);width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;background:#FBF7EF;box-shadow:0 6px 18px rgba(0,0,0,.3);display:grid;place-content:center;font:700 16px/1 var(--sans);color:var(--ink);pointer-events:none}
.ba-slide input{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:ew-resize;margin:0}
.ba-tag{position:absolute;top:14px;padding:7px 12px;border-radius:999px;font:700 12px/1 var(--sans);letter-spacing:1.5px;text-transform:uppercase;pointer-events:none}
.ba-tag.l{left:14px;background:rgba(31,42,46,.82);color:#EDEFEA}
.ba-tag.r{right:14px;background:#F2B57E;color:#1F2A2E}
.hero-promise em{font-style:italic;color:var(--accent)}
.ba-cap{text-align:center;font-size:14px;color:var(--mute);margin:0 0 26px}
/* Picture of Done photo inside the free sample */
.c-sample img{display:block;width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;border-radius:12px;margin:0 0 16px}
/* checklist reaction */
.c-count{text-align:center;font:700 13px/1.4 var(--sans);letter-spacing:2px;text-transform:uppercase;color:#F2B57E;min-height:1.4em;margin:14px 0 0}
.c-hit{transition:color .3s}.c-hit.on em{color:#F2B57E;text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:6px}
"""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400..900;1,9..144,400..900'
         '&family=Nunito+Sans:opsz,wght@6..12,400..800&family=Instrument+Serif&display=swap" rel="stylesheet">')

POSTHOG = """<script>
!function(t,e){var o,n,p,r;e.__SV||(window.posthog=e,e._i=[],e.init=function(i,s,a){function g(t,e){var o=e.split(".");2==o.length&&(t=t[o[0]],e=o[1]),t[e]=function(){t.push([e].concat(Array.prototype.slice.call(arguments,0)))}}(p=t.createElement("script")).type="text/javascript",p.crossOrigin="anonymous",p.async=!0,p.src=s.api_host.replace(".i.posthog.com","-assets.i.posthog.com")+"/static/array.js",(r=t.getElementsByTagName("script")[0]).parentNode.insertBefore(p,r);var u=e;for(void 0!==a?u=e[a]=[]:a="posthog",u.people=u.people||[],u.toString=function(t){var e="posthog";return"posthog"!==a&&(e+="."+a),t||(e+=" (stub)"),e},u.people.toString=function(){return u.toString(1)+".people (stub)"},o="init capture register register_once unregister opt_out_capturing has_opted_out_capturing opt_in_capturing reset isFeatureEnabled getFeatureFlag onFeatureFlags identify alias people.set set_config startSessionRecording stopSessionRecording".split(" "),n=0;n<o.length;n++)g(u,o[n]);e._i.push([i,s,a])},e.__SV=1)}(document,window.posthog||[]);
posthog.init('phc_u4yTJdPRtrfErK5gcQgZyzvfGNVhX7j3mkUykJiTHY9i',{api_host:'https://us.i.posthog.com',defaults:'2025-05-24',person_profiles:'identified_only',capture_pageview:true,capture_pageleave:true});
posthog.register({offer:'morning-chore-playbook',page_variant:'sales'});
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


def page(title, desc, body, scripts="", head=""):
    robots = "" if LIVE else '<meta name="robots" content="noindex">\n'
    return f"""<!doctype html>
<html lang="en-GB"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
{robots}<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="{IMG['mockup']}">
{FONTS}
<link rel="stylesheet" href="{BASE}/styles.css?v={VERSION}">
{head}<script src="{BASE}/config.js?v={VERSION}"></script>
{PIXEL}
{PINTEREST}
{POSTHOG}
</head><body>
{body}
<footer class="foot"><div class="wrap">
<div class="f-brand">Parenting Compass</div>
<p>This is a parenting guide, not medical, psychological or professional advice. Every child is different, and results vary. Research findings are summarised from the published studies named on this page, which did not test this product. If your child has a diagnosed condition, or you're worried about their development or wellbeing, please speak to their doctor.</p>
<p><a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="{BASE}/privacy/">Privacy</a> · © 2026</p>
</div></footer>
{scripts}
</body></html>"""


def C(text="Get the playbook: $27"):
    return f'<div class="c-cta b-r"><a class="btn" data-buy href="#checkout">{text}</a></div>'


def pic(key, alt, line, dark=False):
    cls = "b-pic dark" if dark else "b-pic"
    return (f'<figure class="{cls} b-r"><img src="{IMG[key]}" alt="{alt}" loading="lazy" decoding="async" '
            f'width="720" height="900"><figcaption>{line}</figcaption></figure>')


HERO = f"""
<div class="pc-brand">Parenting Compass</div>
<header class="hero hero2" id="top"><div class="wrap">
  <p class="h-kick">For mums of 5&ndash;10 year olds</p>
  <h1 id="hero-h1">They Do It At School. <em><span class="ul">Now They&rsquo;ll</span> <span class="ul ul2">Do It At Home.</span></em></h1>
  <p class="hero-promise">The 21-day handover that teaches your child the morning routine the way their teacher taught the cloakroom one.</p>
  <div class="dip">
    <figure><img src="{IMG['school']}" alt="A school cloakroom: coats and bags neatly on pegs under a picture routine" fetchpriority="high" decoding="async" width="720" height="900"><figcaption><b>At school</b>Taught, practised, done alone</figcaption></figure>
    <figure><img src="{IMG['hallway']}" alt="A hallway at 8:02: uniform jumper and one shoe on the floor, cereal bowl on the stairs" decoding="async" width="720" height="900"><figcaption><b>At home, 8:02</b>Only ever asked for</figcaption></figure>
  </div>
  <script>(function(){{var h=document.getElementById("hero-h1");if(h)setTimeout(function(){{h.classList.add("go")}},450)}})();</script>
  <div class="b-cta"><a class="btn" data-buy href="#checkout">Get the playbook: $27</a></div>
  <div class="b-trust">Instant access · Print or tablet · 30-day money-back promise</div>
</div></header>

<section class="b-story hw"><div class="wrap">
  <p class="c-k">How it works</p>
  <ol class="hw-steps">
    <li><span>1</span><b>Show it</b>Day 1, together</li>
    <li><span>2</span><b>Practise it</b>Days 2&ndash;5, you coach</li>
    <li><span>3</span><b>Hand it over</b>Days 6&ndash;21, they run it</li>
  </ol>
  <div class="ba-slide" id="ba" style="--x:50%">
    <img src="{IMG['after']}" alt="Day 21 at 7:50: shoes by the door, bag packed with lunchbox and water bottle, front door open to the morning" loading="lazy" decoding="async" width="720" height="900">
    <img class="ba-top" src="{IMG['hallway']}" alt="Today at 8:02: uniform jumper on the floor, one shoe, cereal bowl on the stairs, empty lunchbox" loading="lazy" decoding="async" width="720" height="900">
    <span class="ba-line"></span><span class="ba-knob" aria-hidden="true">&#8596;</span>
    <span class="ba-tag l">8:02 · Today</span><span class="ba-tag r">7:50 · Day 21</span>
    <input type="range" min="0" max="100" value="50" aria-label="Drag to compare the hallway today and on Day 21">
  </div>
  <p class="ba-cap">Drag it. Same hallway, same child, 21 days apart.</p>
  <div class="ve">
    <div><b>The outcome</b><span>Dressed, teeth, shoes and bag, by themselves</span></div>
    <div><b>The method</b><span>Show it, practise it together, hand it over</span></div>
    <div><b>The time</b><span>About 10 minutes a day for the first 5 days</span></div>
    <div><b>The proof</b><span>It&rsquo;s how they already learn routines at school</span></div>
  </div>
</div></section>
"""

MID = f"""
<section class="b-story"><div class="wrap">
  <p class="c-k b-r">Here&rsquo;s what nobody tells you</p>
  <p class="b-big b-r">You&rsquo;re not a shouty mum.<em class="b-2">You&rsquo;re the only one holding the morning.</em></p>
  <p class="b-line b-r">Every &ldquo;shoes on&rdquo;, every &ldquo;teeth!&rdquo;, every &ldquo;where&rsquo;s your bag?&rdquo; is you remembering the morning for everyone. By the fourth time, nobody&rsquo;s voice stays calm.</p>
  <p class="b-line b-r">Yet at school, it already works. Coat on the peg. Bag on the hook. Reading book in the tray. Line up. A whole class does it every morning, and nobody says it five times.</p>
  <p class="b-big b-r">They already can.<em class="b-2">Nobody&rsquo;s taught them at home.</em></p>
  <p class="b-line b-r">Teachers don&rsquo;t just ask for a routine. They show it, practise it together, then step back, with pictures on the wall to do the remembering. At home, we&rsquo;ve only ever asked.</p>
</div></section>

<section class="b-story b-night"><div class="wrap">
  {pic("hallway", "A hallway at 8:02 on a school morning: a uniform jumper and one school shoe on the floor, an empty lunchbox and a cereal bowl on the stairs", "At home,<br><em>it all runs through you.</em>", dark=True)}
  <p class="b-line b-r">You love them. They love you. But somewhere between the alarm and the school gate, getting everyone out of the door became one more thing only you can do.</p>
  <div class="c-proof c-proof-dark b-r"><b>You&rsquo;re far from the only one.</b> In a survey of 2,000 American parents, 58% said school-day mornings are the most stressful part of their day.<small>OnePoll for Amazon Devices, 2021</small></div>
  <p class="b-line b-r">&ldquo;Shoes on.&rdquo; &ldquo;Shoes on, please.&rdquo; &ldquo;SHOES. ON.&rdquo; Then the quiet drive. The goodbye that didn&rsquo;t feel like a goodbye. The guilt that sits with you until pick-up.</p>
  <p class="c-k c-k-light b-r">Tick the ones that sound like your mornings</p>
  <ul class="c-check b-r" id="check">
    <li><label><input type="checkbox"><span>You&rsquo;ve said &ldquo;shoes on&rdquo; more than twice before 8am.</span></label></li>
    <li><label><input type="checkbox"><span>You packed the school bag. Again.</span></label></li>
    <li><label><input type="checkbox"><span>&ldquo;I forgot&rdquo;, about the same thing as yesterday.</span></label></li>
    <li><label><input type="checkbox"><span>You did it yourself because asking takes longer.</span></label></li>
    <li><label><input type="checkbox"><span>You&rsquo;ve said sorry in the car for shouting.</span></label></li>
    <li><label><input type="checkbox"><span>You&rsquo;ve felt like a bad mum before 9am.</span></label></li>
    <li><label><input type="checkbox"><span>There&rsquo;s a sticker chart on the fridge that stopped in week two.</span></label></li>
  </ul>
  <p class="c-count" id="count" aria-live="polite"></p>
  <p class="b-big b-r c-hit" id="hit">Three or more?<em class="b-2">Then this was never about discipline.</em></p>
</div></section>

<section class="b-story"><div class="wrap">
  <p class="b-whisper b-r">&ldquo;I don&rsquo;t need a perfect morning.<br>I just want to stop becoming<br>the mum I hear myself turning into.&rdquo;</p>
  <div class="c-proof b-r"><b>Almost half of parents feel it too.</b> In one survey, 77% of parents found school mornings stressful, and almost half said the rush left them feeling like &ldquo;bad parents&rdquo;.<small>My Name Tags survey, reported by GoodTo</small></div>
  <p class="c-k b-r">So you tried</p>
  <div class="c-tried">
    <div class="b-r"><b>The sticker chart.</b><span>Exciting for a week. Then the stickers fell behind, nobody checked, and it became part of the wallpaper.</span></div>
    <div class="b-r"><b>Rewards and pocket money.</b><span>It worked until the question became &ldquo;What do I get?&rdquo; After that, nothing happened without a price.</span></div>
    <div class="b-r"><b>Reminding.</b><span>Calmly at first, then less calmly. It works for today, and never for tomorrow.</span></div>
    <div class="b-r"><b>Doing it yourself.</b><span>Faster this morning. Slower every morning after, because they never get the practice.</span></div>
    <div class="b-r"><b>Getting it all ready the night before.</b><span>It helps. But at 8:02 the morning still runs on your voice.</span></div>
  </div>
  <p class="b-line b-r">Each of these asks for the routine. None of them teaches it. That&rsquo;s why they don&rsquo;t stick, and it&rsquo;s why you&rsquo;re still the one remembering.</p>
</div></section>

<section class="b-story b-blush" id="how"><div class="wrap">
  <p class="c-k b-r">The real reason</p>
  <p class="b-big b-r">It has a name:<em class="b-2">the Borrowed Memory.</em></p>
  <p class="b-line b-r">At school, the routine is taught, and the pictures on the wall do the reminding. At home, it&rsquo;s only asked for, and your voice does the reminding.</p>
  <p class="b-line b-r">A routine sticks when the same steps happen in the same order, at the same moment, until the moment itself is the reminder.</p>
  <p class="b-line b-r">But when you remind, you do the remembering for them. Their brain never has to store &ldquo;shoes after breakfast&rdquo;, because your voice will deliver it at 8:02. Every morning.</p>
  <p class="b-line b-r">So the routine never moves into their head. It stays in yours.</p>
  <div class="c-proof b-r"><b>Habits are built by the setting, not the speech.</b> Researchers at University College London found that habits form when people repeat the same action in the same situation, so that something in the setting starts to trigger it.<small>Lally et al., European Journal of Social Psychology, 2010</small></div>
  <p class="b-big b-r">They aren&rsquo;t unwilling.<em class="b-2">They&rsquo;ve never had to remember.</em></p>
  <p class="b-line b-r">And every reminder you give raises your voice a little more. That&rsquo;s where the shouting comes from. Not from a bad mum, but from the only memory in the house.</p>
</div></section>

<section class="b-story"><div class="wrap">
  <p class="c-k b-r">The way out</p>
  <p class="b-big b-r">You don&rsquo;t need to remind better.<em class="b-2">You need to hand it over.</em></p>
  <p class="b-line b-r">We call it <b>the Handover Method</b>: 21 days, three phases, about 10 minutes a day for the first five mornings. A photo takes the place of your voice, and the routine moves from your head into theirs.</p>
  <ol class="c-steps">
    <li class="b-r"><span>Day 1</span><b>I Do</b>The night before, walk through the routine together and take the <strong>Picture of Done</strong>: a photo of what &ldquo;ready&rdquo; looks like in your house. In the morning, you do it side by side, step by step.</li>
    <li class="b-r"><span>Days 2&ndash;5</span><b>We Do</b>They lead and you coach. When they get stuck, you don&rsquo;t say the step. You say &ldquo;Check your picture.&rdquo; Day 3 is when the pushback usually peaks, so you get the exact words for it.</li>
    <li class="b-r"><span>Days 6&ndash;21</span><b>You Do</b>They run it. You check the photo, not the child. On Day 21 they earn the one prize you chose together on Day 1, with no daily rewards to keep topping up.</li>
  </ol>
  <div class="c-grid b-r">
    <div class="c-grid-h"><span>Reminder mode</span><span>After the handover</span></div>
    <div><span>&ldquo;Shoes on!&rdquo;</span><span>&ldquo;Check your picture.&rdquo;</span></div>
    <div><span>&ldquo;Did you brush your teeth?&rdquo;</span><span>&ldquo;Show me your picture.&rdquo;</span></div>
    <div><span>Packing the bag yourself</span><span>Bag by the door, packed by them</span></div>
    <div><span>A sticker for every task</span><span>One prize on Day 21</span></div>
    <div><span>You remember the morning</span><span>They remember the morning</span></div>
  </div>
  {C()}
</div></section>

<section class="b-story b-night" id="try"><div class="wrap">
  <p class="c-k c-k-light b-r">Don&rsquo;t take our word for it. Try Day 1 tonight, free.</p>
  <div class="c-sample b-r">
    <img src="{IMG['pod']}" alt="A printed photo of the hallway ready for school taped beside the front door, with a child's picture checklist underneath" loading="lazy" decoding="async" width="720" height="900">
    <div class="c-sample-k">Sample step · Day 1</div>
    <p class="c-sample-t">&ldquo;Take the picture.&rdquo;</p>
    <p><b>1. The night before Day 1:</b> walk through tomorrow morning together: dressed, teeth, shoes, bag by the door. When it&rsquo;s all done, let them take a photo of themselves &ldquo;ready&rdquo;, or of the hallway. Print it, or keep it on a tablet by the door. In the morning, do it side by side.</p>
    <p class="c-why"><b>Why it works:</b> &ldquo;done&rdquo; stops being an argument. It&rsquo;s a picture they made, so checking it becomes their job, not yours.</p>
    <p class="c-lock"><b>2. When they say &ldquo;I don&rsquo;t want to&rdquo; on Day 3</b> The exact words that keep it theirs, without a fight. <i>In the playbook</i></p>
    <p class="c-lock"><b>3. The morning you say nothing</b> How to step back on Day 6, and what to do if they stall. <i>In the playbook</i></p>
  </div>
  <p class="b-line b-r">That&rsquo;s 1 day of 21. The others cover the first coached mornings, the Day 3 pushback, siblings who copy each other (or don&rsquo;t), the morning you stay quiet, choosing the prize, and what to do after a sick day or a holiday.</p>
</div></section>

<section class="b-story" id="research"><div class="wrap">
  <p class="c-k b-r">Why it works</p>
  <p class="b-big b-r">It isn&rsquo;t willpower.<em class="b-2">It&rsquo;s how routines are learned.</em></p>
  <div class="c-cards">
    <div class="b-r"><b>I do, we do, you do</b><span>It&rsquo;s how teachers hand over any new skill: show it, practise it together, then let the learner do it alone. Researchers call it the &ldquo;gradual release of responsibility&rdquo;.</span><small>Pearson &amp; Gallagher, Educational Leadership, 1983</small></div>
    <div class="b-r"><b>Same place, same cue</b><span>New habits formed when people repeated an action in the same situation every day. Missing a single day didn&rsquo;t materially affect the process.</span><small>Lally et al., University College London, 2010</small></div>
    <div class="b-r"><b>Rewards can backfire</b><span>Preschoolers who expected a reward for drawing later chose to draw less in their free time than children who didn&rsquo;t expect one.</span><small>Lepper, Greene &amp; Nisbett, Stanford, 1973</small></div>
    <div class="b-r"><b>Praise beats prizes</b><span>Across 128 studies, expected tangible rewards tended to lower children&rsquo;s own motivation, while positive feedback raised it.</span><small>Deci, Koestner &amp; Ryan, Psychological Bulletin, 1999</small></div>
  </div>
  <p class="c-note b-r">These studies didn&rsquo;t test this playbook. They&rsquo;re the reason each step is built the way it is: the photo is the cue, &ldquo;well done&rdquo; replaces the stickers, and 21 days is the handover, not a promise that the habit is finished.</p>
</div></section>

<section class="b-story"><div class="wrap">
  <p class="c-k b-r">Starting from zero?</p>
  <p class="b-big b-r">Never done it on their own?<em class="b-2">Good. That&rsquo;s who it&rsquo;s for.</em></p>
  <p class="b-line b-r">This isn&rsquo;t a test of whether your child can already run the morning. It assumes they can&rsquo;t yet.</p>
  <p class="b-line b-r">That&rsquo;s why Day 1 is done together, Days 2&ndash;5 are coached, and they only take over on Day 6, after practising it five times with you beside them.</p>
  <p class="b-line b-r">Nothing is expected of them that hasn&rsquo;t been shown first. Just like at school.</p>
</div></section>

<section class="b-story b-blush" id="inside"><div class="wrap">
  <p class="c-k b-r">Here&rsquo;s everything you get</p>
  <figure class="c-mock b-r"><img src="{IMG['mockup']}" width="1100" height="829" loading="lazy" decoding="async" alt="The playbook, the 21-day tracker, routine cards and the graduation certificate on a table"></figure>
  <ul class="c-stack">
    <li class="b-r"><span>01</span><div><b>The Handover Playbook</b>Why reminders keep the routine in your head, and the 21 days step by step: what to do, what to say and what to look out for, with versions for ages 5&ndash;7 and 8&ndash;10.<i>Solves: not knowing where to start.</i></div></li>
    <li class="b-r"><span>02</span><div><b>The 21-Day Morning Kit</b>Picture of Done cards, step-by-step routine strips for the door or fridge, the 21-day tracker and a graduation certificate.<i>Solves: &ldquo;Charts never stick in our house.&rdquo;</i></div></li>
    <li class="b-r"><span>03</span><div><b>The Chore Ownership Pack</b>The same handover for six everyday jobs: bed, bedroom, school bag, dishes, laundry and the pet. Use it once mornings run themselves.<i>Solves: &ldquo;What about everything else?&rdquo;</i></div></li>
    <li class="b-r"><span>+</span><div><b>Bonus: Day-3 Pushback Scripts</b>The exact words for &ldquo;I don&rsquo;t want to&rdquo;, &ldquo;You do it&rdquo;, stalling and tears, without bribes, threats or doing it for them.<i>Solves: giving up on Day 3.</i></div></li>
    <li class="b-r"><span>+</span><div><b>Bonus: Say-This-Instead Cards</b>30 everyday swaps, like &ldquo;Shoes on!&rdquo; becoming &ldquo;Check your picture.&rdquo;<i>Solves: slipping back into reminding.</i></div></li>
    <li class="b-r"><span>+</span><div><b>Bonus: The When-It-Slips Plan</b>How to get back on track after a sick day, a holiday or a chaotic weekend.<i>Solves: &ldquo;It worked until it didn&rsquo;t.&rdquo;</i></div></li>
    <li class="b-r"><span>+</span><div><b>Bonus: 2-Minute Rough-Morning Version</b>The shortest version of the routine, for the days when you&rsquo;re all running late.<i>Solves: &ldquo;We don&rsquo;t have time today.&rdquo;</i></div></li>
  </ul>
  <!-- [PLACEHOLDER: real buyer testimonials go here once they arrive. Never invented ones.] -->
</div></section>

<section class="b-story"><div class="wrap">
  {pic("fridge", "A 21-day tracker on the fridge with every day ticked and a gold star on day 21, next to a photo of a tidy hallway", "What three weeks<br><em>can look like.</em>")}
  <div class="b-days">
    <p class="b-r"><span>Day 3</span>The first wobble: &ldquo;I don&rsquo;t want to.&rdquo; You use the script instead of raising your voice, and it passes in a minute.</p>
    <p class="b-r"><span>Day 9</span>You realise you haven&rsquo;t said &ldquo;shoes on&rdquo; all week.</p>
    <p class="b-r"><span>Day 15</span>They point out the lunchbox you forgot.</p>
    <p class="b-r"><span>Day 21</span>Graduation. They choose the prize. At the gate there&rsquo;s a hug, a wave, and nothing to feel guilty about.<br><em>All you said was &ldquo;well done&rdquo;.</em></p>
  </div>
  <p class="c-note b-r">Every child moves at their own pace. These are examples of the moments the method makes room for, not promises about your child.</p>
</div></section>

<section class="b-story b-blush"><div class="wrap">
  <p class="c-k b-r">What else would it cost?</p>
  <div class="c-value b-r">
    <div><span>A session with a parenting coach</span><b>often $75+</b></div>
    <div><span>Another school year as the family alarm clock</span><b>you know the cost</b></div>
    <div class="c-value-us"><span>The playbook, all 7 pieces</span><b>$27 once</b></div>
  </div>
  <p class="b-line b-r">That&rsquo;s about $1.29 a day for the 21 days. Less than the coffee that went cold while you looked for the other shoe.</p>
  <div class="c-not b-r">
    <b>What this is not</b>
    <span>Not a sticker chart. There&rsquo;s one prize, on Day 21, and that&rsquo;s it.</span>
    <span>Not punishment. No taking things away, no shouting, no consequences chart.</span>
    <span>Not about changing your child. It changes who remembers the routine.</span>
    <span>Not a replacement for professional help. If your child has a diagnosed condition, please talk to their doctor or a specialist first.</span>
  </div>
</div></section>
"""

OFFER_HTML = f"""
<section class="b-story b-close" id="offer"><div class="wrap">
  <p class="b-big b-r">Tomorrow can be<em class="b-2">the first calm one.</em></p>
  <p class="b-line b-r">Let this be the last school year you&rsquo;re the family alarm clock.</p>
  <div class="b-price b-r">$27 <small>one-off · instant access · all 7 pieces</small></div>
  <div class="b-pay" id="checkout">
    <div class="b-pay-h">Secure checkout</div>
    <p class="b-pay-t">Tonight could be <em>Day 1.</em></p>
    <ul class="b-pay-get">
      <li>Every step for 21 days, word for word</li>
      <li>Scripts for the Day-3 pushback</li>
      <li>A plan for when it slips</li>
    </ul>
    <div class="b-seal b-seal-top" id="guarantee"><span class="b-shield" aria-hidden="true">🛡</span><b>The Calmer-Mornings Promise</b><span>Try it for 30 days. If your mornings aren&rsquo;t calmer, reply to your receipt email and get every cent back. No questions, no forms, and you keep everything.</span></div>
    <div id="whop-checkout"></div>
    <div id="checkout-fallback"><a class="btn" data-checkout-link href="#checkout">Get the playbook: $27</a></div>
    <p class="b-protect">Protected by our 30-day Calmer-Mornings Promise.</p>
    <ul class="b-assure">
      <li><b>Print at home or use a tablet.</b> Every piece is a PDF. Print the kit on any home printer, or keep it on a screen by the door.</li>
      <li><b>Instant access</b> to all 7 pieces. One payment, no subscription.</li>
      <li><b>Secure checkout by Whop.</b> Apple Pay, Google Pay, card or PayPal.</li>
    </ul>
  </div>
  <p class="b-soft-q b-r">Too young or too old? It&rsquo;s built for ages 5 to 10, with versions for both ends.<br>Too busy? About 10 minutes on the first five mornings, then a glance at a photo.<br>Tried everything? This is the first thing that takes <em>you</em> out of the routine.</p>
</div></section>

<section class="b-story" id="obstacles"><div class="wrap">
  <p class="c-k b-r">Questions parents ask</p>
  <div class="c-faq">
    <details class="b-r"><summary>My child has never done any of this alone. Will it work?</summary><p>That&rsquo;s exactly who it&rsquo;s built for. Nothing is handed over until it&rsquo;s been shown (Day 1) and practised together (Days 2&ndash;5). It&rsquo;s the same way they learned the cloakroom routine at school.</p></details>
    <details class="b-r"><summary>How much time does it take?</summary><p>About 10 extra minutes on each of the first five mornings, plus 20 minutes to read the playbook. From Day 6, it&rsquo;s a quick look at the photo.</p></details>
    <details class="b-r"><summary>Does it work for a five-year-old and a ten-year-old?</summary><p>Yes. The playbook has a version for ages 5&ndash;7, with picture-only routine strips, and one for ages 8&ndash;10, with more ownership and their own checklist.</p></details>
    <details class="b-r"><summary>I have more than one child.</summary><p>Run the handover for each child over the same 21 days, each with their own Picture of Done and tracker. The playbook covers siblings who copy each other, and siblings who don&rsquo;t.</p></details>
    <details class="b-r"><summary>What if my child just refuses?</summary><p>Most children push back around Day 3. That&rsquo;s expected, and it&rsquo;s why the Day-3 Pushback Scripts are included. And if it&rsquo;s still not for you, the 30-day promise covers you.</p></details>
    <details class="b-r"><summary>Do I need a printer?</summary><p>It helps, but you don&rsquo;t need one. Every piece works on a phone or tablet, and the Picture of Done can simply be a photo on a screen by the door.</p></details>
    <details class="b-r"><summary>Is it only for mornings?</summary><p>It starts with mornings, because that&rsquo;s where most of the stress is. The Chore Ownership Pack then uses the same three phases for six everyday jobs.</p></details>
    <details class="b-r"><summary>How do I get it?</summary><p>Straight after payment, Whop emails you a link to all 7 pieces as downloads. One payment of $27, no subscription.</p></details>
    <details class="b-r"><summary>What if it&rsquo;s not for us?</summary><p>Try it for 30 days. If your mornings aren&rsquo;t calmer, reply to your receipt email and get every cent back. No questions, no forms, and you keep everything.</p></details>
  </div>
</div></section>

<section class="b-story b-close" id="price"><div class="wrap">
  <p class="b-big b-r">You have two choices tonight.</p>
  <p class="b-line b-r">Keep being the morning alarm, and hope it gets easier next year.</p>
  <p class="b-line b-r">Or hand it over, starting tonight, and see what they do with the job.</p>
  <div class="c-cta b-r"><a class="btn" data-buy href="#checkout">Start Day 1 tonight: $27</a></div>
  <p class="c-ps b-r"><b>P.S.</b> You&rsquo;re not a shouty mum. You&rsquo;re an overloaded one. Hand the remembering over, and the calm comes back. It starts with one photo tonight, and it&rsquo;s covered by the 30-day promise.</p>
</div></section>

<div class="sticky" id="sticky"><span class="st-t"><b>Calmer school mornings</b><small>$27 · instant access</small></span><a class="btn sm" data-buy href="#checkout">Get it</a></div>
"""

PAGE_JS = f"""<script>(function(){{var els=document.querySelectorAll(".b-r");if(!("IntersectionObserver" in window)||matchMedia("(prefers-reduced-motion: reduce)").matches){{els.forEach(function(e){{e.classList.add("in")}});return}}var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add("in");io.unobserve(e.target)}}}})}},{{rootMargin:"0px 0px -4% 0px"}});els.forEach(function(e){{io.observe(e)}})}})();</script>
<script>(function(){{var C=window.MH||{{}},P={{content_name:"{NAME_TXT}",content_ids:"{OFFER}",content_type:"product",value:C.value||{PRICE},currency:"USD",num_items:1}},started=false;
function ph(n,p){{if(window.posthog&&posthog.capture)posthog.capture(n,p||P)}}
function once(el,cb){{if(!el)return;if(!("IntersectionObserver" in window)){{cb();return}}var io=new IntersectionObserver(function(es){{if(es[0].isIntersecting){{cb();io.disconnect()}}}},{{threshold:.3}});io.observe(el)}}
once(document.getElementById("how"),function(){{ph("ReachedMechanism")}});
var ba=document.getElementById("ba");if(ba){{var r=ba.querySelector("input"),used=false;r.addEventListener("input",function(){{ba.style.setProperty("--x",r.value+"%");if(!used){{used=true;ph("UsedSlider")}}}})}}
var boxes=document.querySelectorAll("#check input"),cnt=document.getElementById("count"),hit=document.getElementById("hit");
boxes.forEach(function(b){{b.addEventListener("change",function(){{var n=0;boxes.forEach(function(x){{if(x.checked)n++}});cnt.textContent=n?("You ticked "+n+" of 7"):"";if(hit)hit.classList.toggle("on",n>=3);if(n===3)ph("Ticked3")}})}});
once(document.getElementById("try"),function(){{ph("ReachedSample")}});
once(document.getElementById("research"),function(){{ph("ReachedResearch")}});
once(document.getElementById("inside"),function(){{ph("ReachedStack")}});
once(document.getElementById("obstacles"),function(){{ph("ReachedFAQ")}});
var ck=document.getElementById("checkout");once(ck,function(){{ph("ReachedCheckout");if(typeof fbq==="function")fbq("track","ViewContent",P)}});
var sticky=document.getElementById("sticky"),hero=document.getElementById("top");
if(sticky&&hero&&"IntersectionObserver" in window){{var ho=false,oi=false;function upd(){{sticky.classList.toggle("on",ho&&!oi)}}
new IntersectionObserver(function(es){{ho=!es[0].isIntersecting;upd()}}).observe(hero);
var off=document.getElementById("offer");if(off)new IntersectionObserver(function(es){{oi=es[0].isIntersecting;upd()}}).observe(off)}}
function start(src){{if(started)return;started=true;var p=Object.assign({{checkout:src}},P);if(typeof fbq==="function")fbq("track","InitiateCheckout",p);ph("InitiateCheckout",p);if(typeof pintrk==="function")pintrk("track","addtocart",{{value:P.value,currency:"USD",order_quantity:1,product_id:"{OFFER}",product_name:"{NAME_TXT}"}})}}
function withUtm(url){{try{{var q=new URLSearchParams(location.search),u=new URL(url);["utm_source","utm_medium","utm_campaign","utm_content","utm_term","fbclid"].forEach(function(k){{var v=q.get(k);if(v)u.searchParams.set(k,v)}});return u.toString()}}catch(e){{return url}}}}
document.querySelectorAll("a[data-buy]").forEach(function(a){{a.addEventListener("click",function(){{ph("ClickedBuy")}})}});
var fb=document.getElementById("checkout-fallback"),box=document.getElementById("whop-checkout"),tries=0;
document.querySelectorAll("a[data-checkout-link]").forEach(function(a){{if(C.checkoutUrl){{a.href=withUtm(C.checkoutUrl)}}else{{a.removeAttribute("href");a.setAttribute("aria-disabled","true");a.textContent="Checkout opens soon";var s=document.createElement("p");s.className="soon";s.textContent="We're putting the finishing touches to the playbook. Checkout opens here very soon.";a.parentNode.appendChild(s)}}a.addEventListener("click",function(){{if(C.checkoutUrl)start("whop-page")}})}});
function mount(){{if(!box||!C.plan)return;if(typeof window.WhopElements!=="function"){{if(++tries<250)setTimeout(mount,tries<50?100:200);else if(fb)fb.style.display="";return}}var q=new URLSearchParams(location.search);try{{
var co=window.WhopElements().checkout.create({{plan:C.plan,metadata:{{offer:"{OFFER}",utm_content:q.get("utm_content")||"",utm_campaign:q.get("utm_campaign")||""}},returnUrl:location.origin+"{BASE}/thank-you/",
onComplete:function(c){{if(!c||c.result!=="payment")return;location.href="{BASE}/thank-you/?status=succeeded"}}}});
co.create("checkout",{{onReady:function(){{box.classList.add("on");if(fb)fb.hidden=true;ph("CheckoutLoaded")}},onError:function(e){{box.classList.remove("on");if(fb)fb.hidden=false;ph("CheckoutError",{{message:e&&e.message}})}}}}).mount(box);
window.addEventListener("blur",function(){{setTimeout(function(){{var a=document.activeElement;if(a&&a.tagName==="IFRAME"&&box.contains(a))start("embedded")}},0)}});
}}catch(e){{}}}}
mount();
}})();</script>"""

THANKS = f"""<main class="simple"><div class="wrap c">
<div class="kicker">Payment complete</div>
<h1>Welcome. <em>Day 1 starts tonight.</em></h1>
<p>Whop has emailed you a receipt and a link to your purchase. Open it to download all 7 pieces of {NAME}. Start with the Handover Playbook, then take the Picture of Done with your child this evening.</p>
<p>Can&rsquo;t find the email? Check your spam folder, or log in at whop.com with the email address you paid with. Any problem at all, write to <a href="mailto:{EMAIL}">{EMAIL}</a> and we&rsquo;ll sort it out.</p>
</div></main>"""

PURCHASE_JS = f"""<script>(function(){{var C=window.MH||{{}},q=new URLSearchParams(location.search),K="mh:purchase-tracked";
if(q.get("status")&&q.get("status")!=="succeeded")return;try{{if(sessionStorage.getItem(K))return;sessionStorage.setItem(K,"1")}}catch(e){{}}
var p={{content_name:"{NAME_TXT}",content_ids:"{OFFER}",content_type:"product",value:C.value||{PRICE},currency:"USD",num_items:1}};
if(typeof fbq==="function")fbq("track","Purchase",p);if(window.posthog&&posthog.capture)posthog.capture("Purchase",p);
if(typeof pintrk==="function")pintrk("track","checkout",{{value:p.value,currency:"USD",order_quantity:1,product_id:"{OFFER}",product_name:"{NAME_TXT}"}});}})();</script>"""

M = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
PRIVACY = f"""<main class="simple"><div class="wrap"><h1>Privacy notice</h1>
<p>What we collect on this page, why, and your choices.</p><p class="meta">Last updated 18 December 2026 · Questions? {M}</p>
<h2>What we collect</h2><p>Your name, email address and payment details when you buy (handled by Whop, our payment provider), and usage information such as pages viewed and which ad brought you here.</p>
<h2>How we use it</h2><p>To deliver your purchase, to help you if something goes wrong, and to measure our ads. We don't sell your information.</p>
<h2>Analytics and advertising</h2><p>We use PostHog to understand how visitors use this page, and the Meta Pixel and Pinterest Tag to measure our ads. You can manage cookies in your browser and ad preferences in your Meta and Pinterest accounts.</p>
<h2>Who we share it with</h2><p>Whop (payments and delivery), PostHog (analytics), Meta and Pinterest (ad measurement), GitHub (hosting), and authorities where the law requires.</p>
<h2>Your rights</h2><p>You can ask us to access, correct or delete your information at any time by emailing {M}.</p>
<h2>Children</h2><p>This page is for adults. If you believe a child has given us information, contact {M} and we'll delete it.</p>
</div></main>"""

BODY = HERO + MID + OFFER_HTML
VERSION = hashlib.md5((CSS + BODY + CFG + PAGE_JS).encode()).hexdigest()[:8]


def write(path, content):
    p = OUT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content)


OUT.mkdir(parents=True, exist_ok=True)
write("styles.css", CSS)
write("config.js", CFG)
TITLE = "Be The Calm Mum At The School Gate | The 21-Day Morning &amp; Chore Ownership Playbook"
DESC = "No more shouty school mornings. A 21-day handover that turns your reminders into their routine, about 10 minutes a day for the first five mornings."
write("index.html", page(TITLE, DESC, BODY,
                         head=f'<link rel="preload" as="image" href="{IMG["after"]}" type="image/webp" fetchpriority="high">\n',
                         scripts='<script src="https://cdn.whop.com/elements/amber/elements.js" data-whop-elements defer></script>\n' + PAGE_JS))
write("thank-you/index.html", page(f"Payment complete | {NAME}", "Your purchase is confirmed.", THANKS, scripts=PURCHASE_JS)
      .replace("<head>", '<head><meta name="robots" content="noindex">', 1))
write("privacy/index.html", page(f"Privacy | {NAME}", "Privacy notice", PRIVACY))
print("built", OUT, "version", VERSION, "live" if LIVE else "preview")
