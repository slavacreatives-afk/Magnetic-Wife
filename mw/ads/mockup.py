# Renders the hero product mockup for the Magnetic Wife v2 page.
# Setup (in this folder): npm i @fontsource/space-grotesk @fontsource/inter @fontsource/instrument-serif
import asyncio, pathlib, sys
from playwright.async_api import async_playwright

D = pathlib.Path(__file__).parent
F = D / "node_modules/@fontsource"
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else D / "hero.png"

HTML = f"""<html><head><style>
@font-face{{font-family:SG;font-weight:700;src:url(file://{F}/space-grotesk/files/space-grotesk-latin-700-normal.woff2)}}
@font-face{{font-family:SG;font-weight:500;src:url(file://{F}/space-grotesk/files/space-grotesk-latin-500-normal.woff2)}}
@font-face{{font-family:In;font-weight:500;src:url(file://{F}/inter/files/inter-latin-500-normal.woff2)}}
@font-face{{font-family:In;font-weight:600;src:url(file://{F}/inter/files/inter-latin-600-normal.woff2)}}
@font-face{{font-family:In;font-weight:700;src:url(file://{F}/inter/files/inter-latin-700-normal.woff2)}}
@font-face{{font-family:IS;font-style:italic;src:url(file://{F}/instrument-serif/files/instrument-serif-latin-400-italic.woff2)}}
*{{box-sizing:border-box;margin:0}}
body{{width:1320px;height:960px;background:#FFF8ED;position:relative;overflow:hidden;font-family:In;color:#382923}}
.glow{{position:absolute;left:260px;top:120px;width:800px;height:700px;border-radius:50%;background:radial-gradient(#F4C5A5 0%,rgba(244,197,165,0) 70%)}}
.book{{position:absolute;left:150px;top:150px;width:470px;height:640px;border-radius:10px 22px 22px 10px;background:linear-gradient(160deg,#E88770,#c8664f);box-shadow:30px 40px 60px rgba(56,41,35,.25),inset 14px 0 0 rgba(0,0,0,.12);padding:62px 50px;color:#FFF8ED;transform:rotate(-4deg)}}
.book .k{{font:700 20px In;letter-spacing:4px;text-transform:uppercase;color:#FFE3D4}}
.book h1{{font:700 84px/0.95 SG;margin-top:40px;letter-spacing:-2px}}
.book h1 i{{font:italic 92px/0.9 IS;color:#382923;letter-spacing:0}}
.book p{{font:500 24px/1.35 In;margin-top:34px;color:#FFEDE3}}
.book .b{{position:absolute;left:50px;bottom:50px;right:50px;border-top:2px solid rgba(255,248,237,.5);padding-top:18px;font:600 20px In;letter-spacing:2px;text-transform:uppercase}}
.journal{{position:absolute;left:520px;top:520px;width:330px;height:380px;border-radius:14px;background:#F0E1CE;box-shadow:20px 30px 50px rgba(56,41,35,.2);transform:rotate(5deg);padding:34px 30px}}
.journal .k{{font:700 15px In;letter-spacing:3px;text-transform:uppercase;color:#C25E47}}
.journal h2{{font:700 34px/1 SG;margin:10px 0 18px}}
.journal .l{{border-bottom:2px solid #d9c3a8;height:38px;font:italic 24px IS;color:#6b5547;white-space:nowrap;overflow:hidden;padding-top:6px}}
.phone{{position:absolute;left:820px;top:90px;width:360px;height:740px;border-radius:52px;background:#2a1f1b;padding:16px;box-shadow:30px 40px 70px rgba(56,41,35,.3)}}
.scr{{width:100%;height:100%;border-radius:40px;background:#FFF8ED;padding:46px 26px 26px;position:relative}}
.scr .day{{font:700 15px In;letter-spacing:3px;text-transform:uppercase;color:#C25E47}}
.scr h3{{font:700 40px/1 SG;margin:10px 0 6px}}
.scr .sub{{font:500 17px In;color:#8A7262}}
.card{{background:#fff;border:2px solid #EAD8C2;border-radius:20px;padding:18px;margin-top:22px}}
.card .t{{font:700 13px In;letter-spacing:2px;text-transform:uppercase;color:#8A7262}}
.card p{{font:600 21px/1.35 In;margin-top:8px}}
.hl{{background:#E8B65C;border-radius:6px;padding:0 6px}}
.bar{{display:flex;gap:6px;margin-top:24px}}.bar span{{flex:1;height:10px;border-radius:5px;background:#EAD8C2}}.bar span.on{{background:#E88770}}
.btn{{position:absolute;left:26px;right:26px;bottom:30px;background:#E8B65C;border-radius:16px;text-align:center;font:700 20px In;padding:18px}}
</style></head><body>
<div class="glow"></div>
<div class="book"><div class="k">The 21-day plan</div><h1>The<br>Magnetic<br><i>Wife</i></h1><p>Be his favorite person again, by doing less, not more.</p><div class="b">Blueprint · Kit · Journal</div></div>
<div class="journal"><div class="k">Receiving Journal</div><h2>Tonight</h2><div class="l">He took the kids out.</div><div class="l">I said thank you. Just that.</div><div class="l">I'd love: Friday, his pick.</div><div class="l"></div></div>
<div class="phone"><div class="scr">
 <div class="day">Day 15 · Week 3</div><h3>Ask and receive</h3><div class="sub">About 8 minutes</div>
 <div class="card"><div class="t">Say this</div><p>“I'd love it if you took me out on Friday. <span class="hl">You pick.</span> Surprise me.”</p></div>
 <div class="card"><div class="t">Then</div><p>Change the subject. Don't offer options.</p></div>
 <div class="bar"><span class="on"></span><span class="on"></span><span class="on"></span><span></span></div>
 <div class="btn">Done for today ✓</div>
</div></div>
</body></html>"""

async def main():
    (D / "mockup.html").write_text(HTML)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1320, "height": 960})
        await pg.goto(f"file://{D}/mockup.html")
        await pg.wait_for_timeout(400)
        await pg.screenshot(path=str(OUT))
        await b.close()

asyncio.run(main())
print("saved", OUT)
