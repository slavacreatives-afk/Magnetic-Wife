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
"P3_say_this_instead": f"""
<div class="c" style="background:#FFF8ED;text-align:center">
 <div class="k">Save this for tonight</div>
 <h1 style="font:800 132px/1.02 PF;margin-top:50px;letter-spacing:-1px">Say this<br><i style="color:#C25E47">instead.</i></h1>
 <div style="margin-top:90px;display:grid;gap:40px;text-align:left">
  <div style="background:#fff;border-radius:28px;padding:36px 36px;box-shadow:0 14px 34px rgba(56,41,35,.10)"><div style="font:500 32px/1.3 AS;color:#9a8478;text-decoration:line-through;text-decoration-color:rgba(194,94,71,.6)">&ldquo;Did you remember to book it?&rdquo;</div><div style="font:800 italic 44px/1.25 PF;color:#382923;margin-top:10px">&ldquo;I&rsquo;d love it if you surprised me.&rdquo;</div></div>
  <div style="background:#fff;border-radius:28px;padding:36px 36px;box-shadow:0 14px 34px rgba(56,41,35,.10)"><div style="font:500 32px/1.3 AS;color:#9a8478;text-decoration:line-through;text-decoration-color:rgba(194,94,71,.6)">&ldquo;You did it wrong again.&rdquo;</div><div style="font:800 italic 44px/1.25 PF;color:#382923;margin-top:10px">&ldquo;Thank you for handling that.&rdquo;</div></div>
  <div style="background:#fff;border-radius:28px;padding:36px 36px;box-shadow:0 14px 34px rgba(56,41,35,.10)"><div style="font:500 32px/1.3 AS;color:#9a8478;text-decoration:line-through;text-decoration-color:rgba(194,94,71,.6)">&ldquo;Don&rsquo;t forget Saturday.&rdquo;</div><div style="font:800 italic 44px/1.25 PF;color:#382923;margin-top:10px">&ldquo;Can&rsquo;t wait for Saturday with you.&rdquo;</div></div>
 </div>
 <p style="font:500 32px/1.4 AS;margin:70px auto 0;color:#C25E47">3 of the 30 swaps in the 21-day guide for wives</p>
 <div class="brand">The Magnetic <i>Wife</i></div>
</div>""",
"P2_not_bad_at_romance": f"""
<div class="c" style="background:#2A1D19;padding:0;color:#FFF8ED;text-align:center">
 <div style="position:relative;height:560px;overflow:hidden"><img src="file://{IMG}/desk-late-night.webp" style="width:100%;height:100%;object-fit:cover;object-position:50% 55%;filter:saturate(.85) brightness(.8)">
  <div style="position:absolute;left:40px;top:40px;background:rgba(42,29,25,.82);color:#F4C5A5;font:700 22px AS;letter-spacing:5px;text-transform:uppercase;padding:14px 22px;border-radius:999px">Who plans it now</div></div>
 <div style="position:relative;height:560px;overflow:hidden;border-top:6px solid #E8B65C"><img src="file://{IMG}/hero-dinner-table.webp" style="width:100%;height:100%;object-fit:cover;object-position:50% 60%">
  <div style="position:absolute;left:40px;top:40px;background:rgba(255,248,237,.9);color:#C25E47;font:700 22px AS;letter-spacing:5px;text-transform:uppercase;padding:14px 22px;border-radius:999px">When he plans it</div></div>
 <div style="position:absolute;left:0;right:0;top:1120px;bottom:0;background:#2A1D19;padding:46px 70px 0">
  <h1 style="font:800 74px/1.05 PF;letter-spacing:-.5px">He&rsquo;s not bad at romance.</h1>
  <p style="font:500 italic 50px/1.2 PF;color:#F4C5A5;margin-top:14px">He&rsquo;s just not the one planning it.</p>
 </div>
 <div class="brand" style="bottom:46px;font-size:34px;color:#FFF8ED">The Magnetic <i style="color:#F4C5A5">Wife</i></div>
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
