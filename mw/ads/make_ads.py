# Renders the smoke-test ads. Setup: npm i @fontsource/instrument-serif @fontsource/inter (in this folder), then python3 make_ads.py
import asyncio, pathlib
from playwright.async_api import async_playwright

D = pathlib.Path(__file__).parent
F = D / "node_modules/@fontsource"
FONTS = f"""
@font-face{{font-family:IS;src:url(file://{F}/instrument-serif/files/instrument-serif-latin-400-normal.woff2)}}
@font-face{{font-family:IS;font-style:italic;src:url(file://{F}/instrument-serif/files/instrument-serif-latin-400-italic.woff2)}}
@font-face{{font-family:In;font-weight:500;src:url(file://{F}/inter/files/inter-latin-500-normal.woff2)}}
@font-face{{font-family:In;font-weight:600;src:url(file://{F}/inter/files/inter-latin-600-normal.woff2)}}
@font-face{{font-family:In;font-weight:700;src:url(file://{F}/inter/files/inter-latin-700-normal.woff2)}}
"""
BASE = FONTS + """
*{box-sizing:border-box;margin:0}
body{width:1080px;height:1350px;font-family:In;color:#382923;overflow:hidden}
.c{width:1080px;height:1350px;position:relative;padding:90px 86px}
.k{font:700 26px In;letter-spacing:6px;text-transform:uppercase;color:#C25E47}
.foot{position:absolute;left:86px;right:86px;bottom:80px;display:flex;justify-content:space-between;align-items:center;font:600 28px In}
.pill{background:#E88770;color:#382923;border-radius:999px;padding:20px 36px;font:700 30px In}
.brand{font:400 40px IS}
"""

ADS = {
"A1_favorite_person_type": """
<div class="c" style="background:#FFF8ED">
 <div class="k">For wives</div>
 <h1 style="font:400 150px/0.98 IS;margin-top:120px;letter-spacing:-1px">Be his<br>favorite<br>person<br><i style="color:#C25E47">again.</i></h1>
 <p style="font:500 44px/1.35 In;margin-top:56px;color:#4d3b33;max-width:820px">By doing less, not more.<br>A 21-day plan of small daily moves.</p>
 <div class="foot"><span class="brand">The Magnetic Wife</span><span class="pill">Early access · $27</span></div>
</div>""",
"A2_favorite_person_phone": """
<div class="c" style="background:linear-gradient(180deg,#3a2a24 0%,#5b3f33 55%,#E88770 140%);color:#fff">
 <div class="k" style="color:#F4C5A5">A Tuesday, 12:14 pm</div>
 <div style="text-align:center;margin-top:70px;font:300 150px/1 In;letter-spacing:-2px;color:#fff">12:14</div>
 <div style="text-align:center;font:500 34px In;color:#f1e1d4;margin-top:10px">Tuesday</div>
 <div style="margin:70px 10px 0;background:rgba(255,248,237,.93);color:#382923;border-radius:40px;padding:34px 38px;box-shadow:0 30px 60px rgba(0,0,0,.25)">
  <div style="display:flex;justify-content:space-between;font:600 30px In"><span>Him ♥</span><span style="color:#8A7262;font-weight:500">now</span></div>
  <div style="font:500 40px/1.35 In;margin-top:10px">Thinking about you. Friday's handled, so don't plan a thing.</div>
 </div>
 <div style="font:400 64px/1.1 IS;margin-top:90px;text-align:center">Small moments like this<br><i style="color:#FFD9C7">decide how a marriage feels.</i></div>
 <div class="foot" style="color:#fff"><span class="brand">The Magnetic Wife</span><span class="pill">Early access · $27</span></div>
</div>""",
"B1_stop_running_type": """
<div class="c" style="background:#F0E1CE">
 <div class="k">21 days · about 10 minutes a day</div>
 <h1 style="font:400 136px/1 IS;margin-top:110px;letter-spacing:-1px">Stop running<br>the marriage.</h1>
 <h1 style="font:400 136px/1 IS;margin-top:40px;color:#C25E47;font-style:italic;letter-spacing:-1px">Start being<br>romanced in it.</h1>
 <p style="font:500 40px/1.4 In;margin-top:60px;color:#4d3b33">Hand back. Light up. Ask and receive.</p>
 <div class="foot"><span class="brand">The Magnetic Wife</span><span class="pill">Early access · $27</span></div>
</div>""",
"B2_stop_running_list": """
<div class="c" style="background:#FFF8ED">
 <div style="background:#fff;border:2px solid #EAD8C2;border-radius:28px;padding:50px 56px;margin-top:10px;box-shadow:0 24px 50px rgba(56,41,35,.10);transform:rotate(-1.5deg)">
  <div style="font:600 30px In;color:#8A7262;letter-spacing:2px;text-transform:uppercase">Her list this week</div>
  <ul style="list-style:none;padding:0;margin-top:26px;font:500 46px/1.25 In">
   <li style="padding:18px 0;border-top:2px solid #f0e3d3;text-decoration:line-through;text-decoration-color:#E88770;text-decoration-thickness:5px;color:#8A7262">Book the babysitter</li>
   <li style="padding:18px 0;border-top:2px solid #f0e3d3;text-decoration:line-through;text-decoration-color:#E88770;text-decoration-thickness:5px;color:#8A7262">Plan Friday night</li>
   <li style="padding:18px 0;border-top:2px solid #f0e3d3;text-decoration:line-through;text-decoration-color:#E88770;text-decoration-thickness:5px;color:#8A7262">Remind him about Saturday</li>
   <li style="padding:18px 0;border-top:2px solid #f0e3d3;color:#382923">Say yes when he asks <span style="color:#C25E47">♥</span></li>
  </ul>
 </div>
 <h2 style="font:400 84px/1.04 IS;margin-top:90px">The most romantic thing on her list?<br><i style="color:#C25E47">Handing it back.</i></h2>
 <div class="foot"><span class="brand">The Magnetic Wife</span><span class="pill">Early access · $27</span></div>
</div>""",
}

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        for name, html in ADS.items():
            (D / f"{name}.html").write_text(f"<html><head><style>{BASE}</style></head><body>{html}</body></html>")
            await pg.goto(f"file://{D}/{name}.html")
            await pg.wait_for_timeout(400)
            await pg.screenshot(path=str(D / f"{name}.png"))
        await b.close()

asyncio.run(main())
print("done")
