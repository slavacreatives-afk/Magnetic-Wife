# Renders the two Pinterest pins for page C (/magnetic-wife-c/), 1000x1500.
# Setup: npm i @fontsource/playfair-display @fontsource/albert-sans (in this folder), then python3 make_pins_c.py
import asyncio, pathlib
from playwright.async_api import async_playwright

D = pathlib.Path(__file__).parent
F = D / "node_modules/@fontsource"
IMG = D.parent / "img"
OUT = D / "pins"
PF, AS = F / "playfair-display/files", F / "albert-sans/files"
FONTS = f"""
@font-face{{font-family:PF;font-weight:800;src:url(file://{PF}/playfair-display-latin-800-normal.woff2)}}
@font-face{{font-family:PF;font-weight:800;font-style:italic;src:url(file://{PF}/playfair-display-latin-800-italic.woff2)}}
@font-face{{font-family:PF;font-weight:500;font-style:italic;src:url(file://{PF}/playfair-display-latin-500-italic.woff2)}}
@font-face{{font-family:AS;font-weight:500;src:url(file://{AS}/albert-sans-latin-500-normal.woff2)}}
@font-face{{font-family:AS;font-weight:700;src:url(file://{AS}/albert-sans-latin-700-normal.woff2)}}
"""
BASE = FONTS + """
*{box-sizing:border-box;margin:0}
body{width:1000px;height:1500px;overflow:hidden;font-family:AS;color:#382923}
.c{width:1000px;height:1500px;position:relative;padding:84px 80px}
.k{font:700 24px AS;letter-spacing:6px;text-transform:uppercase;color:#C25E47}
.photo{border-radius:34px;overflow:hidden;box-shadow:0 34px 70px rgba(28,20,18,.28)}
.photo img{display:block;width:100%;height:100%;object-fit:cover}
.brand{position:absolute;left:0;right:0;bottom:70px;text-align:center;font:800 40px PF}
.brand i{font-weight:500;color:#C25E47}
"""

PINS = {
"C1_wife_he_spoils": f"""
<div class="c" style="background:#FFF8ED;text-align:center">
 <div class="k">For wives</div>
 <h1 style="font:800 112px/1.02 PF;margin-top:34px;letter-spacing:-1px">Be the wife<br>he <i style="color:#C25E47">spoils.</i></h1>
 <div class="photo" style="width:600px;height:690px;margin:52px auto 0"><img src="file://{IMG}/phone-coffee.webp"></div>
 <p style="font:500 38px/1.4 AS;margin:50px auto 0;max-width:820px;color:#4d3b33">He remembers the small stuff,<br>without you reminding him.</p>
 <div class="brand">The Magnetic <i>Wife</i></div>
</div>""",
"C2_surprise_me": f"""
<div class="c" style="background:#2A1D19;color:#F1E6D8;text-align:center">
 <div class="k" style="color:#F4C5A5">Try this tonight</div>
 <h1 style="font:800 italic 150px/1 PF;margin-top:44px;color:#FFF8ED">&ldquo;Surprise<br>me.&rdquo;</h1>
 <p style="font:500 40px/1.4 AS;margin:46px auto 0;max-width:800px">Ask him to take you out Friday.<br>Let him pick the place.<br>Then change the subject.</p>
 <div class="photo" style="width:520px;height:520px;margin:56px auto 0"><img src="file://{IMG}/roses-box.webp" style="object-position:50% 70%"></div>
 <p style="font:500 30px/1.4 AS;margin:42px auto 0;color:#F4C5A5">One of 21 tiny moves that hand the planning back.</p>
 <div class="brand" style="color:#FFF8ED">The Magnetic <i style="color:#F4C5A5">Wife</i></div>
</div>""",
}


async def main():
    OUT.mkdir(exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1000, "height": 1500})
        for name, html in PINS.items():
            f = D / f"_{name}.html"
            f.write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{BASE}</style></head><body>{html}</body></html>")
            await pg.goto(f"file://{f}")
            await pg.evaluate("document.fonts.ready")
            await pg.wait_for_timeout(400)
            await pg.screenshot(path=str(OUT / f"{name}.png"))
            f.unlink()
        await b.close()

asyncio.run(main())
