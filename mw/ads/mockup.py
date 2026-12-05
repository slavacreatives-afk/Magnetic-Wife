# Renders the hero product mockup for the Magnetic Wife v2 page.
# Setup (in this folder): npm i @fontsource/playfair-display @fontsource/albert-sans
import asyncio, pathlib, sys
from playwright.async_api import async_playwright

D = pathlib.Path(__file__).parent
F = D / "node_modules/@fontsource"
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else D / "hero.png"

HTML = f"""<html><head><style>
@font-face{{font-family:PF;font-weight:400;src:url(file://{F}/playfair-display/files/playfair-display-latin-400-normal.woff2)}}
@font-face{{font-family:PF;font-weight:400;font-style:italic;src:url(file://{F}/playfair-display/files/playfair-display-latin-400-italic.woff2)}}
@font-face{{font-family:PF;font-weight:600;src:url(file://{F}/playfair-display/files/playfair-display-latin-600-normal.woff2)}}
@font-face{{font-family:AS;font-weight:500;src:url(file://{F}/albert-sans/files/albert-sans-latin-500-normal.woff2)}}
@font-face{{font-family:AS;font-weight:600;src:url(file://{F}/albert-sans/files/albert-sans-latin-600-normal.woff2)}}
@font-face{{font-family:AS;font-weight:700;src:url(file://{F}/albert-sans/files/albert-sans-latin-700-normal.woff2)}}
*{{box-sizing:border-box;margin:0}}
body{{width:1320px;height:960px;background:#F6EEE6;position:relative;overflow:hidden;font-family:AS;color:#1C1412}}
.glow{{position:absolute;left:300px;top:100px;width:760px;height:760px;border-radius:50%;background:radial-gradient(#EBCFC0 0%,rgba(235,207,192,0) 70%)}}
.book{{position:absolute;left:140px;top:140px;width:480px;height:660px;border-radius:6px 16px 16px 6px;background:#1C1412;box-shadow:30px 40px 70px rgba(28,20,18,.35),inset 14px 0 0 rgba(255,255,255,.06);padding:66px 52px;color:#F6EEE6;transform:rotate(-3deg)}}
.book .k{{font:600 17px AS;letter-spacing:5px;text-transform:uppercase;color:#C9974F}}
.book .rule{{width:70px;height:2px;background:#C9974F;margin:34px 0}}
.book h1{{font:400 96px/0.98 PF;letter-spacing:-1px}}
.book h1 i{{font-style:italic;color:#E8957F}}
.book p{{font:italic 400 27px/1.4 PF;margin-top:36px;color:#E9DCCB}}
.book .b{{position:absolute;left:52px;bottom:52px;right:52px;border-top:1px solid rgba(201,151,79,.6);padding-top:18px;font:600 16px AS;letter-spacing:4px;text-transform:uppercase;color:#C9974F}}
.journal{{position:absolute;left:530px;top:530px;width:330px;height:370px;border-radius:8px;background:#FFFBF5;box-shadow:20px 30px 50px rgba(28,20,18,.2);transform:rotate(4deg);padding:34px 30px;border-top:6px solid #D4553F}}
.journal .k{{font:600 14px AS;letter-spacing:4px;text-transform:uppercase;color:#D4553F}}
.journal h2{{font:400 38px/1 PF;margin:12px 0 18px}}
.journal .l{{border-bottom:1px solid #d9c6b2;height:40px;font:italic 400 22px PF;color:#6b5547;padding-top:8px;white-space:nowrap;overflow:hidden}}
.phone{{position:absolute;left:830px;top:80px;width:360px;height:750px;border-radius:52px;background:#1C1412;padding:15px;box-shadow:30px 40px 70px rgba(28,20,18,.35)}}
.scr{{width:100%;height:100%;border-radius:40px;background:#FFF8ED;padding:50px 26px 26px;position:relative}}
.scr .day{{font:600 14px AS;letter-spacing:4px;text-transform:uppercase;color:#D4553F}}
.scr h3{{font:400 46px/1 PF;margin:12px 0 6px}}.scr h3 i{{font-style:italic}}
.scr .sub{{font:500 17px AS;color:#7a6253}}
.card{{background:#fff;border:1px solid #E6D8C2;border-radius:14px;padding:18px;margin-top:22px}}
.card .t{{font:700 12px AS;letter-spacing:3px;text-transform:uppercase;color:#7a6253}}
.card p{{font:italic 400 23px/1.35 PF;margin-top:8px}}
.card p.n{{font:600 19px/1.4 AS}}
.bar{{display:flex;gap:6px;margin-top:24px}}.bar span{{flex:1;height:6px;background:#E6D8C2}}.bar span.on{{background:#D4553F}}
.btn{{position:absolute;left:26px;right:26px;bottom:30px;background:#D4553F;color:#fff;text-align:center;font:700 15px AS;letter-spacing:3px;text-transform:uppercase;padding:20px}}
</style></head><body>
<div class="glow"></div>
<div class="book"><div class="k">The 21-day plan</div><div class="rule"></div><h1>The<br>Magnetic<br><i>Wife</i></h1><p>Be his favorite<br>person again.</p><div class="b">Blueprint · Kit · Journal</div></div>
<div class="journal"><div class="k">Receiving Journal</div><h2>Tonight</h2><div class="l">He took the kids out.</div><div class="l">I said thank you. Just that.</div><div class="l">I'd love: Friday, his pick.</div><div class="l"></div></div>
<div class="phone"><div class="scr">
 <div class="day">Day 15 · Week 3</div><h3>Ask and <i>receive</i></h3><div class="sub">About 8 minutes</div>
 <div class="card"><div class="t">Say this</div><p>“I'd love it if you took me out on Friday. You pick. Surprise me.”</p></div>
 <div class="card"><div class="t">Then</div><p class="n">Change the subject. Don't offer options.</p></div>
 <div class="bar"><span class="on"></span><span class="on"></span><span class="on"></span><span></span></div>
 <div class="btn">Done for today</div>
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
