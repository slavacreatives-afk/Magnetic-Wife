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
    "hallway": "/img/mornings/hallway-802.webp",
    "fridge": CDN + "fde24250-51af-4795-b986-75bd7295f5e4.webp",
    "mockup": CDN + "3595c860-8643-41ac-a272-243222b95b4e.webp",
    "after": "/img/mornings/hallway-750.webp",
    "pod": "/img/mornings/pod.webp",
    "school": "/img/mornings/school.webp",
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
.bru{position:relative;display:inline-block;z-index:0;padding:0 .12em;margin:0 .04em;color:#1F2A2E;white-space:nowrap}
.bru::before{content:'';position:absolute;z-index:-1;left:-.18em;right:-.18em;top:-.1em;bottom:-.14em;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 100' preserveAspectRatio='none'%3E%3Cpath fill='%23F2B57E' d='M8 30 C60 12 140 18 210 14 C280 10 350 8 394 22 C398 40 392 58 396 74 C340 92 260 86 190 90 C120 94 50 92 6 80 C2 62 10 46 8 30 Z'/%3E%3Cpath fill='%23F2B57E' opacity='.6' d='M20 14 C120 4 260 2 380 10 L382 16 C260 10 120 12 22 22 Z'/%3E%3Cpath fill='%23F2B57E' opacity='.6' d='M14 86 C120 98 280 96 388 84 L386 92 C280 102 120 104 16 94 Z'/%3E%3C/svg%3E") center/100% 100% no-repeat;clip-path:inset(0 100% 0 0)}
.b-r.in .bru::before{animation:brush .55s cubic-bezier(.6,0,.3,1) .45s forwards}
@media (prefers-reduced-motion:reduce){.bru::before{animation:none!important;clip-path:none}}
.season{background:#1F2A2E;color:#fff;text-align:center;font-size:15px;line-height:1.4;padding:10px 16px}.season b{color:#FFB27A}
.season-note{font-weight:700}
[data-nyp][hidden]{display:none!important}
.was{opacity:.7;text-decoration-thickness:2px;margin-right:2px}
.cd{display:inline-block;font-variant-numeric:tabular-nums;margin-left:6px;padding:2px 10px;border-radius:999px;background:#E8692F;color:#fff;font-weight:800;white-space:nowrap}
.nyp{margin:0 auto 6px;padding:12px 16px;border-radius:14px;background:#FFE1C2;color:#7A3300;text-align:center;max-width:560px}
.nyny{margin:20px auto 8px;font:800 26px/1.15 var(--serif);font-style:italic;color:#D9481C!important;text-align:center}.b-trust.nyny{font-size:26px!important;font-weight:800!important;color:#D9481C!important;margin-top:20px!important;margin-bottom:8px!important}
.hero-nyp{margin-top:0;padding:12px 14px;border-radius:14px;background:#FFE1C2;color:#7A3300;font-size:15px}.hn2{margin-top:12px;font-size:16px;font-weight:800;color:var(--ink)}
.nyp-plan{list-style:none;padding:0;margin:8px auto 18px;max-width:560px;text-align:left}.nyp-plan li{padding:8px 0;border-top:1px solid rgba(31,42,46,.12);font-size:14.5px;line-height:1.4;font-weight:700;color:var(--ink)}.nyp-plan span{display:block;font-size:13px;font-weight:800;letter-spacing:1px;text-transform:uppercase;color:#B84A00}
.h-kick{display:table;margin:18px auto 12px;padding:9px 20px;border-radius:999px;background:#E8692F;color:#fff!important;font-weight:900;letter-spacing:1.6px;box-shadow:0 6px 16px rgba(232,105,47,.35);transform:rotate(-1.5deg)}
@media (min-width:900px){.hero2 .h-kick{margin-left:0}}
@media (max-width:899px){.hero2{padding-bottom:6px!important}.b-story.school{padding-top:22px!important}}
:root{--purple:#5E3E9E;--purple-soft:#EEE7F8;--purple-light:#C3AEEC}
.c-k.c-contra{color:var(--purple);font-weight:900;font-size:clamp(16px,4.4vw,20px);letter-spacing:2px;display:table;margin:0 auto 18px;padding:9px 18px;border-radius:999px;background:var(--purple-soft)}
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
.alt-pay{font-size:14px;text-align:center;margin:12px 0 0}.alt-pay a{color:inherit;text-decoration:underline}
#checkout-fallback .soon{font-size:14px;color:var(--mute);text-align:center;margin:10px 0 0}
/* desktop: two-column hero (school vs home left, pitch right) */
@media (min-width:960px){
 .hero2{padding:24px 0 48px}
 .hero2 .wrap{display:grid;grid-template-columns:minmax(0,520px) minmax(0,1fr);column-gap:64px;align-items:center;max-width:1120px;text-align:left;grid-auto-flow:dense}
 .hero2 .dip{grid-column:1;grid-row:1/span 5;margin:0;max-width:none}
 .hero2 .h-kick,.hero2 h1,.hero2 .hero-promise,.hero2 .b-cta,.hero2 .b-trust{grid-column:2;margin-left:0;margin-right:0;text-align:left}
 .hero2 h1{font-size:clamp(40px,3.5vw,52px)}
 .hero2 h1 em{display:block}
 .hero2 .hero-promise{font-size:21px;max-width:30em}
 .hero2 .b-cta{width:100%;max-width:420px;justify-self:start;margin:0!important}.hero2 .b-cta .btn{width:100%}
 .hw .wrap{max-width:1040px;display:grid;grid-template-columns:minmax(0,480px) minmax(0,1fr);column-gap:56px;align-items:center}
 .hw .c-k,.hw .hw-steps{grid-column:1/-1}
 .hw .hw-steps{max-width:760px}
 .hw .ba-slide{grid-column:1;grid-row:3/span 2;margin:0}
 .hw .ba-cap{grid-column:1;grid-row:5}
 .hw .ba-slide,.hw .ba-cap{grid-column:1/-1;justify-self:center;width:100%;max-width:480px}
 #inside .ba-slide{max-width:480px;margin:40px auto 0}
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
.dip.one{grid-template-columns:1fr;max-width:560px}.dip.one figure{aspect-ratio:1/1}.dip.one img{object-position:50% 85%}
@media(min-width:900px){.dip.one figure{aspect-ratio:1/1}}
.school .dip{margin:22px auto 26px}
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
#inside .ba-slide{margin-top:32px}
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
/* ===== Visual system v2 (Dec 20): calmer, roomier, 2 fonts, 3 colours =====
   Fonts: Fraunces for headlines only, Nunito Sans for all reading text.
   Colours: ivory + sand backgrounds, ink, one sage accent, apricot only as highlight. */
:root{--ivory:#FBF7EF;--sand:#F3EDE2;--ink:#1F2A2E;--text:#3A4447;--mute:#6E7774;--line:#E6DFD1;--accent:#3F6B52;--accent2:#2F5640;--hl:#F2B57E;--hl-soft:#F6D3AE}
body{font:400 18px/1.7 var(--sans);color:var(--text);-webkit-font-smoothing:antialiased}
/* rhythm */
.b-story{padding:clamp(68px,17vw,120px) 0!important}
.b-story.school{padding-top:clamp(56px,14vw,96px)!important}
.b-story .wrap{max-width:640px}
.b-blush{background:var(--sand)}
.b-close{background:var(--sand)}
.b-night{background:var(--ink)}
/* kickers: one quiet style everywhere */
.c-k,.c-k.c-contra,.h-kick{display:block;background:none!important;padding:0!important;border-radius:0;font:700 12px/1.5 var(--sans)!important;letter-spacing:2.6px!important;text-transform:uppercase;color:var(--accent)!important;margin:0 auto 22px!important;max-width:30em;text-wrap:balance}
.c-k-light{color:var(--hl)!important;margin-top:48px!important}
.h-kick{margin:18px auto 14px!important}
.hero2 p.h-kick{display:table!important;width:auto;max-width:none;background:#E8692F!important;color:#fff!important;padding:9px 20px!important;border-radius:999px!important;font:900 13.5px/1.2 var(--sans)!important;letter-spacing:1.8px!important;box-shadow:0 6px 16px rgba(232,105,47,.35);transform:rotate(-1.5deg)}
.b-trust.hn2{color:var(--ink)!important;font-weight:800!important;font-size:16px!important}
@media (min-width:900px){.hero2 p.h-kick{margin-left:0!important}}
/* headlines */
.hero h1,.hero2 h1{font-weight:700!important;letter-spacing:-.8px!important;line-height:1.08;font-size:clamp(34px,9.6vw,44px)}
.hero h1 em{font-weight:700!important}
.b-big{font-weight:600!important;font-size:clamp(27px,7.4vw,40px);line-height:1.18;letter-spacing:-.4px;max-width:17em;margin:0 auto 26px!important}
.b-big em,.b-big em.b-2{font-weight:400!important;margin-top:.3em}
.b-line+.b-big,.dip+.b-big,.c-check+.c-count+.b-big,.c-count+.b-big{margin-top:64px!important}
.b-pic+.b-big{margin-top:44px!important}
/* reading text: sans, comfortable, left-ish rhythm kept centred but narrow */
.b-line,.hero-promise{font:400 clamp(17.5px,4.7vw,19.5px)/1.7 var(--sans)!important;color:var(--text);max-width:31em;margin:0 auto 20px!important;text-wrap:pretty!important}
.b-night .b-line{color:#D9DFDB}
.b-line b{color:var(--ink);font-weight:700}.b-night .b-line b{color:#fff}
.hero-promise{color:var(--text);margin:0 auto 28px!important}
.b-trust{font-size:13.5px;color:var(--mute);margin-top:16px}
/* hero */
.pc-brand{font:600 19px/1 var(--serif)!important;padding:22px 0 0;letter-spacing:0}
.pc-brand:before{background:var(--hl);box-shadow:0 0 0 4px rgba(242,181,126,.22)}
.hero2{padding-bottom:clamp(56px,14vw,88px)!important}
.dip.one{margin:0 auto 32px}
.dip figure{border-radius:20px;box-shadow:0 18px 44px rgba(31,42,46,.14)}
.dip figcaption b{font-weight:600}
.school .dip{margin:40px auto 44px}
/* images */
.b-pic{border-radius:20px;box-shadow:0 18px 44px rgba(31,42,46,.16);margin-bottom:0!important}
.b-pic figcaption{font-weight:600!important}
/* buttons: one style */
.btn{font:700 14.5px/1.2 var(--sans)!important;letter-spacing:1.4px!important;padding:20px 26px;min-height:58px;box-shadow:0 10px 24px rgba(63,107,82,.28)!important}
.c-cta{margin:44px auto 0}
.btn.sm{font-size:12.5px!important;min-height:0;padding:12px 20px}
/* cards: same radius, padding and border everywhere */
.c-steps{gap:16px;margin:40px auto}
.c-steps li,.c-stack li,.c-sample,.c-proof{border-radius:18px!important;padding:24px 22px!important;font-size:16.5px!important;line-height:1.65!important;color:var(--text)}
.c-steps li{background:#fff;border:1px solid var(--line)}
.c-steps b{font-weight:600;font-size:23px;margin:4px 0 8px}
.c-steps span,.c-sample-k{letter-spacing:2.4px;font-size:11.5px}
.c-stack{gap:14px;margin-top:36px}
.c-stack li{box-shadow:none;border:1px solid var(--line);gap:16px}
.c-stack b{font-weight:600;font-size:19px;margin-bottom:4px}
.c-stack li>span{background:var(--sand);color:var(--accent);font-weight:800}
.c-proof{background:rgba(255,255,255,.04)!important;border:1px solid rgba(242,181,126,.35)!important;border-left:3px solid var(--hl)!important;margin:36px auto!important;color:#D9DFDB!important}
.c-proof b{color:#fff!important}
.c-sample{padding:22px!important}
.c-sample-t{font-weight:600}
.c-mock{margin:0 auto 8px}
.c-value{margin:40px auto 20px;border-radius:18px;box-shadow:none;border:1px solid var(--line)}
.c-value div{padding:16px 20px}
.c-value .c-value-us b{color:var(--hl)}
.c-note{margin:20px auto 0;font-size:13.5px}
#inside .ba-slide{margin-top:56px}
.ba-slide{border-radius:20px}
.ba-cap{margin-top:16px}
/* checklist */
.c-check label{font-size:17.5px;padding:16px 4px}
.c-check input{border-color:var(--hl)}
.c-count{color:var(--hl);margin-top:20px}
/* offer + faq */
.b-price{margin:8px 0 32px}
.b-pay{border-radius:22px}
.b-seal b,.b-pay-t{font-weight:600!important}
.c-faq summary{font-weight:600;font-size:19px;padding:20px 34px 20px 0}
.c-faq summary:after{top:17px}
.c-faq p{font-size:16.5px;line-height:1.7;margin-bottom:20px}
.c-ps{font:400 16.5px/1.7 var(--sans);margin-top:40px}
.f-brand{font-family:var(--serif)!important;font-weight:600!important}
@media (min-width:960px){
 .hero2 h1{font-size:clamp(44px,3.8vw,56px)!important}
 .hero2 .hero-promise{font-size:20px!important}
 .b-big{font-size:42px}
}
"""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400..900;1,9..144,400..900'
         '&family=Nunito+Sans:opsz,wght@6..12,400..800&display=swap" rel="stylesheet">')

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
<html lang="en-US"><head>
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
<div class="f-brand">Life Compass</div>
<p>This is a parenting guide, not medical, psychological or professional advice. Every child is different, and results vary. Research findings are summarised from the published studies named on this page, which did not test this product. If your child has a diagnosed condition, or you're worried about their development or wellbeing, please speak to their doctor.</p>
<p><a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="{BASE}/privacy/">Privacy</a> · © 2026</p>
</div></footer>
{scripts}
</body></html>"""


def C(text='Get the playbook: <s class="was" data-nyp>$54</s> $27'):
    return f'<div class="c-cta b-r"><a class="btn" data-buy href="#checkout">{text}</a></div>'


def pic(key, alt, line, dark=False):
    cls = "b-pic dark" if dark else "b-pic"
    return (f'<figure class="{cls} b-r"><img src="{IMG[key]}" alt="{alt}" loading="lazy" decoding="async" '
            f'width="720" height="900"><figcaption>{line}</figcaption></figure>')


HERO = f"""
<div class="season" data-nyp><b>New Year, New Mornings:</b> half price this weekend. $27 until Sunday midnight (Pacific), $54 from Monday. <span class="cd" data-cd></span></div>
<header class="hero hero2" id="top"><div class="wrap">
  <p class="h-kick">For moms of 5&ndash;10 year olds</p>
  <h1 id="hero-h1">In 21 Days, They&rsquo;ll Get Ready For School <em><span class="ul">All By</span> <span class="ul ul2">Themselves.</span></em></h1>
  <p class="hero-promise">Dressed, teeth brushed, shoes on and bag by the door, without you reminding them.</p>
  <div class="dip one">
    <figure><img src="/img/mornings/hero-day21.webp" alt="7:50 on a school morning, seen from Mom's side with a mug of coffee in her hand: her son sits on the bottom stair putting on his own school shoes, bag packed beside him" fetchpriority="high" decoding="async" width="900" height="1125"><figcaption><b>Day 21, 7:50</b>Shoes on. Bag packed. Coffee still hot.</figcaption></figure>
  </div>
  <script>(function(){{var h=document.getElementById("hero-h1");if(h)setTimeout(function(){{h.classList.add("go")}},450)}})();</script>
  <script>(function(){{var end=Date.parse("2026-12-28T08:00:00Z");function t(){{var ms=end-Date.now(),els=document.querySelectorAll("[data-nyp]");if(ms<=0){{for(var i=0;i<els.length;i++)els[i].hidden=true;return}}var d=Math.floor(ms/864e5),h=Math.floor(ms%864e5/36e5),m=Math.floor(ms%36e5/6e4),sec=Math.floor(ms%6e4/1e3),txt="Ends in "+(d?d+"d ":"")+h+"h "+m+"m "+(sec<10?"0":"")+sec+"s",c=document.querySelectorAll("[data-cd]");for(var j=0;j<c.length;j++)c[j].textContent=txt;setTimeout(t,1000)}}if(document.readyState!="loading")t();else document.addEventListener("DOMContentLoaded",t)}})();</script>
  <div class="b-cta"><a class="btn" data-buy href="#checkout">Get the playbook: <s class="was" data-nyp>$54</s> $27</a></div>
  <div class="b-trust">Instant access · Print or tablet · 30-day money-back promise</div>
  <p class="b-trust nyny" data-nyp>New Year, New Mornings</p>
  <div class="b-trust hero-nyp" data-nyp><b>Half price this weekend:</b> $27, then $54 from Monday. <span class="cd" data-cd></span></div>
  <p class="b-trust hn2" data-nyp>Start small this weekend, and they&rsquo;re ready before school starts.</p>
</div></header>

<section class="b-story school"><div class="wrap">
  <p class="c-k c-contra b-r">Think they&rsquo;re not ready for that?</p>
  <p class="b-big b-r">They follow a routine at school.<em class="b-2">Why can&rsquo;t they do it at home?</em></p>
  <p class="b-line b-r">Coat on the hook, backpack in the cubby, folder in the bin, line up. Every morning, a whole class does it without being told five times.</p>
  <div class="dip">
    <figure><img src="{IMG['school']}" alt="A primary school cloakroom: coats and book bags on numbered hooks under a picture routine strip" loading="lazy" decoding="async" width="720" height="900"><figcaption><b>At school</b>Taught, practiced, done alone</figcaption></figure>
    <figure><img src="{IMG['hallway']}" alt="The hallway at 8:02: bag open on the floor, sweater and shoes dropped, cereal bowl on the stairs, socks and a hairbrush on the carpet" loading="lazy" decoding="async" width="720" height="900"><figcaption><b>At home, 8:02</b>Only ever asked for</figcaption></figure>
  </div>
  <p class="b-line b-r">At school, the job is theirs: their own hook, their own cubby, their own part of the morning. Children love being given real responsibility and being treated as older than their age. Trust them with the job, and they take the lead.</p>
  <p class="b-big b-r">So what&rsquo;s really stopping them<em class="b-2">taking on more at home?</em></p>
  <p class="b-line b-r">It isn&rsquo;t ability, and it isn&rsquo;t effort. It comes down to two questions: what do they get for doing the job, and what happens if they don&rsquo;t?</p>
</div></section>
"""

MID = f"""
<section class="b-story b-night"><div class="wrap">
  <figure class="b-pic dark b-r"><img src="/img/mornings/my-famly.webp" alt="A child's crayon drawing titled 'My famly', unfolded on a kitchen counter after a school morning: daddy, me and Amy smiling, and mommy drawn biggest with angry eyebrows and a zigzag mouth" loading="lazy" decoding="async" width="900" height="1125"></figure>
  <p class="b-big b-r">You&rsquo;re not a <span class="bru">shouty mom</span>!<em class="b-2">You&rsquo;re the only one who remembers.</em></p>
  <p class="b-line b-r">Ask once. Ask again. By the hundredth &ldquo;shoes on!&rdquo;, nobody&rsquo;s voice stays calm. Then comes the quiet car, the guilt, and the worry that they&rsquo;re learning the shouting from you.</p>
  <div class="c-proof c-proof-dark b-r"><b>You&rsquo;re far from the only one.</b> In a survey of 2,000 American parents, 58% said school-day mornings are the most stressful part of their day.<small>OnePoll for Amazon Devices, 2021</small></div>
  <p class="c-k c-k-light b-r">Tick the ones that sound like your mornings</p>
  <ul class="c-check b-r" id="check">
    <li><label><input type="checkbox"><span>&ldquo;Shoes on&rdquo;, more than twice before 8am.</span></label></li>
    <li><label><input type="checkbox"><span>You tied their shoelaces. Even though they can.</span></label></li>
    <li><label><input type="checkbox"><span>You packed the school bag. Again.</span></label></li>
    <li><label><input type="checkbox"><span>Breakfast got eaten in the car.</span></label></li>
    <li><label><input type="checkbox"><span>You got to school after the bell.</span></label></li>
    <li><label><input type="checkbox"><span>A sticker chart on the fridge stopped in week two.</span></label></li>
  </ul>
  <p class="c-count" id="count" aria-live="polite"></p>
  <p class="b-big b-r c-hit" id="hit">Three or more?<em class="b-2">Then this was never about discipline.</em></p>
</div></section>

<section class="b-story b-blush" id="how"><div class="wrap">
  <p class="c-k b-r">The real reason</p>
  <p class="b-big b-r">Most homes run on half a system.<em class="b-2">A reward that misses. A consequence that isn&rsquo;t one.</em></p>
  <p class="b-line b-r">They&rsquo;ll remember a promised park trip all week. But not their shoes. Kids remember what matters <em>to them</em>.</p>
  <p class="b-line b-r">Most of us reward with what we <em>think</em> they want. There are over 30 ways: praise, extra TV, planning the family outing (you&rsquo;d be surprised what they can plan!). The right mix for <em>your</em> child makes the job matter.</p>
  <p class="b-line b-r">Shouting or no TV just takes the reward away, and they know it comes back. A real consequence needs no shouting: forget the gym clothes, no rescue trip to school.</p>
  <p class="b-line b-r">Get both right, then hand them the job like the big kid they want to be. Now you have a system, not your voice.</p>
</div></section>

<section class="b-story"><div class="wrap">
  <p class="c-k b-r">The way out</p>
  <p class="b-big b-r">Don&rsquo;t remind better.<em class="b-2">Hand it over.</em></p>
  <p class="b-line b-r"><b>The Handover Method</b> is how teachers hand over any routine (researchers call it the &ldquo;gradual release of responsibility&rdquo;). A photo takes the place of your voice.</p>
  <ol class="c-steps">
    <li class="b-r"><span>Day 1</span><b>I Do</b>Walk through it together, take the <strong>Picture of Done</strong> (a photo of what &ldquo;ready&rdquo; looks like in your house) and set their reward and consequence.</li>
    <li class="b-r"><span>Days 2&ndash;5</span><b>We Do</b>They lead, you coach. Stuck? You don&rsquo;t say the step, you say &ldquo;Check your picture.&rdquo;</li>
    <li class="b-r"><span>Days 6&ndash;21</span><b>You Do</b>They run it. You check the photo, not the child, and the reward or consequence does the rest.</li>
  </ol>
  <p class="b-line b-r season-note">Starting over the break? Even better: the practice days are easiest with no school run.</p>
  {C()}
</div></section>

<section class="b-story b-night" id="try"><div class="wrap">
  <p class="c-k c-k-light b-r">Try Day 1 tonight, free</p>
  <div class="c-sample b-r">
    <img src="{IMG['pod']}" alt="A printed photo of the hallway ready for school taped beside the front door, with a child's picture checklist underneath" loading="lazy" decoding="async" width="720" height="900">
    <div class="c-sample-k">Sample step · Day 1</div>
    <p class="c-sample-t">&ldquo;Take the picture.&rdquo;</p>
    <p>The night before, walk through tomorrow together: dressed, teeth, shoes, bag by the door. Then let them photograph themselves &ldquo;ready&rdquo;. Print it or keep it on a tablet by the door.</p>
    <p class="c-why"><b>Why it works:</b> &ldquo;done&rdquo; stops being an argument. It&rsquo;s their picture, so checking it is their job.</p>
  </div>
</div></section>

<section class="b-story b-blush" id="inside"><div class="wrap">
  <p class="c-k b-r">Everything you get</p>
  <figure class="c-mock b-r"><img src="/img/mornings/bundle.webp" width="1100" height="900" loading="lazy" decoding="async" alt="The covers of all 7 pieces, with the morning routine strip, the 21-day tracker and the graduation certificate"></figure>
  <ul class="c-stack">
    <li class="b-r"><img class="c-cover" src="/img/mornings/piece-1.webp" width="264" height="342" loading="lazy" decoding="async" alt="Cover of The Handover Playbook"><div><b>The Handover Playbook</b>The 21 days step by step, including the Reward &amp; Consequence Finder: 30+ rewards, real consequences, and how to find your child&rsquo;s right combination. Versions for ages 5&ndash;7 and 8&ndash;10.</div></li>
    <li class="b-r"><img class="c-cover" src="/img/mornings/piece-2.webp" width="264" height="342" loading="lazy" decoding="async" alt="Cover of The 21-Day Morning Kit"><div><b>The 21-Day Morning Kit</b>Picture of Done cards, routine strips, tracker and graduation certificate.</div></li>
    <li class="b-r"><img class="c-cover" src="/img/mornings/piece-3.webp" width="264" height="342" loading="lazy" decoding="async" alt="Cover of The Chore Ownership Pack"><div><b>The Chore Ownership Pack</b>The same handover for six everyday jobs.</div></li>
    <li class="b-r"><img class="c-cover" src="/img/mornings/piece-4.webp" width="264" height="342" loading="lazy" decoding="async" alt="Cover of Day-3 Pushback Scripts"><div><b>Bonus: Day-3 Pushback Scripts</b>For &ldquo;I don&rsquo;t want to&rdquo;, stalling and tears.</div></li>
    <li class="b-r"><img class="c-cover" src="/img/mornings/piece-5.webp" width="264" height="342" loading="lazy" decoding="async" alt="Cover of Say-This-Instead Cards"><div><b>Bonus: Say-This-Instead Cards</b>30 swaps, like &ldquo;Shoes on!&rdquo; to &ldquo;Check your picture.&rdquo;</div></li>
    <li class="b-r"><img class="c-cover" src="/img/mornings/piece-6.webp" width="264" height="342" loading="lazy" decoding="async" alt="Cover of The When-It-Slips Plan"><div><b>Bonus: The When-It-Slips Plan</b>Back on track after a sick day or vacation.</div></li>
    <li class="b-r"><img class="c-cover" src="/img/mornings/piece-7.webp" width="264" height="342" loading="lazy" decoding="async" alt="Cover of 2-Minute Rough-Morning Version"><div><b>Bonus: 2-Minute Rough-Morning Version</b>For the days you&rsquo;re all running late.</div></li>
  </ul>
  <p class="c-k b-r c-look-k">Look inside the Morning Kit</p>
  <div class="c-look b-r">
    <figure><img src="/img/mornings/page-routine.webp" width="571" height="739" loading="lazy" decoding="async" alt='The "My morning" routine strip with ten picture steps and boxes to check'><figcaption>Morning routine strip</figcaption></figure>
    <figure><img src="/img/mornings/page-cards.webp" width="571" height="739" loading="lazy" decoding="async" alt='Cut-out picture step cards such as Get dressed, Shoes on and Brush teeth'><figcaption>Step cards</figcaption></figure>
    <figure><img src="/img/mornings/page-tracker.webp" width="571" height="739" loading="lazy" decoding="async" alt='The "My 21 days" tracker page'><figcaption>21-day tracker</figcaption></figure>
    <figure><img src="/img/mornings/page-certificate.webp" width="571" height="739" loading="lazy" decoding="async" alt='The Morning Graduate certificate'><figcaption>Graduation certificate</figcaption></figure>
  </div>
  <!-- [PLACEHOLDER: real buyer testimonials go here once they arrive. Never invented ones.] -->
  <div class="c-value b-r">
    <div><span>A session with a parenting coach</span><b>often $75+</b></div>
    <div class="c-value-us"><span>The playbook, all 7 pieces</span><b>$27 once</b></div>
    <div data-nyp><span>The same playbook from Monday 28 Dec</span><b>$54</b></div>
  </div>
  <p class="c-note b-r">Every child moves at their own pace. Not a replacement for professional help: if your child has a diagnosed condition, please talk to their doctor or a specialist first.</p>
  <div class="ba-slide b-r" id="ba" style="--x:50%">
    <img src="{IMG['after']}" alt="Day 21 at 7:50: shoes by the door, bag packed with lunchbox and water bottle, front door open to the morning" loading="lazy" decoding="async" width="720" height="900">
    <img class="ba-top" src="{IMG['hallway']}" alt="Today at 8:02: school sweater on the floor, one shoe, cereal bowl on the stairs, empty lunchbox" loading="lazy" decoding="async" width="720" height="900">
    <span class="ba-line"></span><span class="ba-knob" aria-hidden="true">&#8596;</span>
    <span class="ba-tag l">8:02 · Today</span><span class="ba-tag r">7:50 · Day 21</span>
    <input type="range" min="0" max="100" value="50" aria-label="Drag to compare the hallway today and on Day 21">
  </div>
  <p class="ba-cap">Drag it. Same hallway, same child, 21 days from now.</p>
</div></section>
"""

OFFER_HTML = f"""
<section class="b-story b-close" id="offer"><div class="wrap">
  <p class="b-big b-r">Make the first morning back<em class="b-2">the calm one.</em></p>
  <div class="b-price b-r">$27 <small>one-off · instant access · all 7 pieces</small></div>
  <div class="b-pay" id="checkout">
    <div class="b-pay-h">Secure checkout</div>
    <p class="b-pay-t">Start small this weekend. <em>Day 1 is one photo.</em></p>
  <p class="nyny" data-nyp>New Year, New Mornings</p>
  <p class="nyp" data-nyp><b>Half price this weekend.</b> $27 until Sunday midnight (Pacific), $54 from Monday. <span class="cd" data-cd></span></p>
  <ol class="nyp-plan" data-nyp>
    <li><span>This weekend</span>Day 1: take the Picture of Done together.</li>
    <li><span>Mon 28 &ndash; Thu 31 Dec</span>Days 2&ndash;5: practice over the break, no school run.</li>
    <li><span>First morning back</span>They lead the routine. You hold the coffee.</li>
  </ol>
    <div class="b-seal b-seal-top" id="guarantee"><span class="b-shield" aria-hidden="true">🛡</span><b>100% Money-Back Guarantee</b><span>Don&rsquo;t see results within 30 days? Get every cent back. No questions asked.</span></div>
    <div id="whop-checkout"></div>
    <div id="checkout-fallback"><a class="btn" data-checkout-link href="#checkout">Get the playbook: <s class="was" data-nyp>$54</s> $27</a></div>
    <p class="alt-pay"><a data-checkout-link href="https://whop.com/checkout/plan_OOD1fKLEEKfkb/">Checkout not loading? Pay on Whop&rsquo;s secure page &rarr;</a></p>
    <ul class="b-assure">
      <li><b>Print at home or use a tablet.</b> Every piece is a PDF.</li>
      <li><b>Instant access</b> to all 7 pieces. One payment, no subscription.</li>
      <li><b>Secure checkout by Whop.</b> Apple Pay, Google Pay, card or PayPal.</li>
    </ul>
  </div>
</div></section>

<section class="b-story c-goals" id="goals"><div class="wrap">
  <p class="c-k b-r">What you&rsquo;re working toward</p>
  <p class="b-big b-r">Picture the morning<em class="b-2">they run themselves.</em></p>
  <div class="c-swipe b-r" tabindex="0" aria-label="Five pictures of the goal. Swipe to see more.">
    <figure><img src="/img/mornings/goal-1.webp" width="720" height="900" loading="lazy" decoding="async" alt="A girl ties her own sneakers on the entry bench while her mom holds a mug of coffee"><figcaption><b>Laces, done</b>You just hold the coffee.</figcaption></figure>
    <figure><img src="/img/mornings/goal-2.webp" width="720" height="900" loading="lazy" decoding="async" alt="A boy with his backpack on opens the front door, a school bus down the street"><figcaption><b>Out the door</b>Backpack on, door open, bus coming.</figcaption></figure>
    <figure><img src="/img/mornings/goal-3.webp" width="720" height="900" loading="lazy" decoding="async" alt="Two children put on their own boots in the mudroom"><figcaption><b>Both of them</b>Boots on by themselves.</figcaption></figure>
    <figure><img src="/img/mornings/goal-4.webp" width="720" height="900" loading="lazy" decoding="async" alt="A boy packs his own school bag at the kitchen island"><figcaption><b>Bag packed</b>Their job now, not yours.</figcaption></figure>
    <figure><img src="/img/mornings/goal-5.webp" width="720" height="900" loading="lazy" decoding="async" alt="A girl walks down the porch steps to school, seen from the doorway"><figcaption><b>Off they go</b>No shouting on the way out.</figcaption></figure>
  </div>
  <p class="c-swipe-note b-r">Swipe &rarr; These pictures show the goal; they aren&rsquo;t customer photos. Every child moves at their own pace.</p>
</div></section>

<section class="b-story" id="obstacles"><div class="wrap">
  <p class="c-k b-r">Questions parents ask</p>
  <div class="c-faq">
    <details class="b-r"><summary>Should I wait until school starts again?</summary><p>No. Days 1&ndash;5 are practice together, and they&rsquo;re much easier on a slow holiday morning. Start this week, and by the first morning back they&rsquo;ll already know the routine.</p></details>
    <details class="b-r"><summary>My child has never done any of this alone.</summary><p>That&rsquo;s who it&rsquo;s for. Nothing is handed over until it&rsquo;s been shown (Day 1) and practiced together (Days 2&ndash;5), just like at school.</p></details>
    <details class="b-r"><summary>How much time does it take?</summary><p>About 10 extra minutes on each of the first five mornings, plus 20 minutes to read the playbook. From Day 6, a quick look at the photo.</p></details>
    <details class="b-r"><summary>What if it&rsquo;s not for us?</summary><p>Try it for 30 days. If your mornings aren&rsquo;t calmer, reply to your receipt email and get every cent back. No questions, no forms, and you keep everything.</p></details>
  </div>
</div></section>

<section class="b-story b-close" id="price"><div class="wrap">
  <p class="b-line b-r">Keep being the morning alarm, or hand it over tonight and see what they do with the job.</p>
  <div class="c-cta b-r"><a class="btn" data-buy href="#checkout">Start Day 1 tonight: <s class="was" data-nyp>$54</s> $27</a></div>
  <p class="c-ps b-r"><b>P.S.</b> You&rsquo;re not a shouty mom. You&rsquo;re an overloaded one. It starts with one photo tonight, covered by the 30-day promise.</p>
</div></section>

<div class="sticky" id="sticky"><span class="st-t"><b>Calmer school mornings</b><small><s class="was" data-nyp>$54</s> $27 · instant access</small></span><a class="btn sm" data-buy href="#checkout">Get it</a></div>
"""

PAGE_JS = f"""<script>(function(){{var els=document.querySelectorAll(".b-r");if(!("IntersectionObserver" in window)||matchMedia("(prefers-reduced-motion: reduce)").matches){{els.forEach(function(e){{e.classList.add("in")}});return}}var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add("in");io.unobserve(e.target)}}}})}},{{rootMargin:"0px 0px -4% 0px"}});els.forEach(function(e){{io.observe(e)}})}})();</script>
<script>(function(){{var C=window.MH||{{}},P={{content_name:"{NAME_TXT}",content_ids:"{OFFER}",content_type:"product",value:C.value||{PRICE},currency:"USD",num_items:1}},started=false;
function ph(n,p){{if(window.posthog&&posthog.capture)posthog.capture(n,p||P)}}
function once(el,cb){{if(!el)return;if(!("IntersectionObserver" in window)){{cb();return}}var io=new IntersectionObserver(function(es){{if(es[0].isIntersecting){{cb();io.disconnect()}}}},{{threshold:.3}});io.observe(el)}}
once(document.getElementById("how"),function(){{ph("ReachedMechanism")}});
var ba=document.getElementById("ba");if(ba){{var r=ba.querySelector("input"),used=false;r.addEventListener("input",function(){{ba.style.setProperty("--x",r.value+"%");if(!used){{used=true;ph("UsedSlider")}}}})}}
var boxes=document.querySelectorAll("#check input"),cnt=document.getElementById("count"),hit=document.getElementById("hit");
boxes.forEach(function(b){{b.addEventListener("change",function(){{var n=0;boxes.forEach(function(x){{if(x.checked)n++}});cnt.textContent=n?("You ticked "+n+" of 6"):"";if(hit)hit.classList.toggle("on",n>=3);if(n===3)ph("Ticked3")}})}});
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
var atc=false;document.querySelectorAll("a[data-buy]").forEach(function(a){{a.addEventListener("click",function(){{ph("ClickedBuy");if(!atc&&typeof pintrk==="function"){{atc=true;pintrk("track","addtocart",{{value:P.value,currency:"USD",order_quantity:1,product_id:"{OFFER}",product_name:"{NAME_TXT}"}})}}}})}});
var fb=document.getElementById("checkout-fallback"),box=document.getElementById("whop-checkout"),tries=0;
document.querySelectorAll("a[data-checkout-link]").forEach(function(a){{if(C.checkoutUrl){{a.href=withUtm(C.checkoutUrl)}}else{{a.removeAttribute("href");a.setAttribute("aria-disabled","true");a.textContent="Checkout opens soon";var s=document.createElement("p");s.className="soon";s.textContent="We're putting the finishing touches to the playbook. Checkout opens here very soon.";a.parentNode.appendChild(s)}}a.addEventListener("click",function(){{if(C.checkoutUrl)start("whop-page")}})}});
var retried=false;
function mount(){{if(!box||!C.plan)return;if(typeof window.WhopElements!=="function"){{if(++tries<250)setTimeout(mount,tries<50?100:200);else if(fb)fb.style.display="";return}}var q=new URLSearchParams(location.search);try{{
var co=window.WhopElements().checkout.create({{plan:C.plan,metadata:{{offer:"{OFFER}",utm_content:q.get("utm_content")||"",utm_campaign:q.get("utm_campaign")||""}},returnUrl:location.origin+"{BASE}/thank-you/",
onComplete:function(c){{if(!c||c.result!=="payment")return;location.href="{BASE}/thank-you/?status=succeeded"}}}});
co.create("checkout",{{onReady:function(){{box.classList.add("on");if(fb)fb.hidden=true;ph("CheckoutLoaded",Object.assign({{retry:retried}},P))}},onError:function(e){{box.classList.remove("on");if(fb)fb.hidden=false;ph("CheckoutError",{{message:e&&e.message,retry:retried}});
if(!retried){{retried=true;setTimeout(function(){{try{{co.destroy()}}catch(x){{}}box.innerHTML="";mount()}},0)}}}}}}).mount(box);
}}catch(e){{}}}}
if(box)window.addEventListener("blur",function(){{setTimeout(function(){{var a=document.activeElement;if(a&&a.tagName==="IFRAME"&&box.contains(a))start("embedded")}},0)}});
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

CSS += """
.c-stack li{align-items:flex-start}.c-stack img.c-cover{width:64px;height:auto;flex:0 0 64px;border-radius:6px;border:1px solid var(--line);box-shadow:0 8px 18px rgba(31,42,46,.14)}
.c-look-k{margin-top:40px}.c-look{display:grid;grid-template-columns:1fr 1fr;gap:12px;max-width:520px;margin:14px auto 30px}
.c-look figure{margin:0}.c-look img{display:block;width:100%;height:auto;border-radius:10px;border:1px solid var(--line);box-shadow:0 10px 24px rgba(31,42,46,.12);background:#fff}
.c-look figcaption{font:700 13px/1.3 var(--sans);margin-top:8px;text-align:center}
.c-swipe{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;margin:26px -22px 0;padding:6px 22px 22px;scroll-padding:0 22px;-webkit-overflow-scrolling:touch}
.c-swipe figure{flex:0 0 min(80%,360px);margin:0;position:relative;scroll-snap-align:start;border-radius:20px;overflow:hidden;box-shadow:0 14px 30px rgba(31,42,46,.16);aspect-ratio:4/5;background:#2A3538}
.c-swipe img{display:block;width:100%;height:100%;object-fit:cover}
.c-swipe figcaption{position:absolute;left:0;right:0;bottom:0;padding:44px 14px 14px;background:linear-gradient(transparent,rgba(31,42,46,.9));color:#EDEFEA;font:500 13.5px/1.35 var(--sans);text-align:left}
.c-swipe figcaption b{display:block;font:600 17px/1.2 var(--serif);color:#fff;margin-bottom:2px}
.c-swipe-note{font-size:13px;color:var(--mute);margin:0}
"""

BODY = HERO + MID + OFFER_HTML


def _bust(html):
    """Add ?v=<file hash> to local images so phones never keep an old copy."""
    def rep(m):
        f = REPO / "docs" / m.group(1).lstrip("/")
        return m.group(1) + ("?v=" + hashlib.md5(f.read_bytes()).hexdigest()[:8] if f.exists() else "")
    return re.sub(r'(/img/[\w./-]+\.webp)(?!\?)', rep, html)


BODY = _bust(BODY)
VERSION = hashlib.md5((CSS + BODY + CFG + PAGE_JS).encode()).hexdigest()[:8]


def write(path, content):
    p = OUT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content)


OUT.mkdir(parents=True, exist_ok=True)
write("styles.css", CSS)
write("config.js", CFG)
TITLE = "Be The Calm Mom At School Drop-Off | The 21-Day Morning &amp; Chore Ownership Playbook"
DESC = "No more shouty school mornings. A 21-day handover that turns your reminders into their routine, about 10 minutes a day for the first five mornings."
write("index.html", page(TITLE, DESC, BODY,
                         head=_bust('<link rel="preload" as="image" href="/img/mornings/hero-day21.webp" type="image/webp" fetchpriority="high">\n'),
                         scripts='<script src="https://cdn.whop.com/elements/amber/elements.js" data-whop-elements defer></script>\n' + PAGE_JS))
write("thank-you/index.html", page(f"Payment complete | {NAME}", "Your purchase is confirmed.", THANKS, scripts=PURCHASE_JS)
      .replace("<head>", '<head><meta name="robots" content="noindex">', 1))
write("privacy/index.html", page(f"Privacy | {NAME}", "Privacy notice", PRIVACY))
print("built", OUT, "version", VERSION, "live" if LIVE else "preview")
