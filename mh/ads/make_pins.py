# Two Pinterest pins for the Morning & Chore Ownership Playbook, 1000x1500. Fonts from /home/claude/pb/node_modules.
import asyncio, pathlib, base64
from playwright.async_api import async_playwright
D=pathlib.Path(__file__).parent; IMG=D.parent.parent/"docs/img/mornings"; F=pathlib.Path("/home/claude/pb/node_modules/@fontsource-variable")
def b(p): return base64.b64encode(p.read_bytes()).decode()
FONTS=f"""@font-face{{font-family:Fr;font-weight:100 900;src:url(data:font/woff2;base64,{b(F/'fraunces/files/fraunces-latin-wght-normal.woff2')})}}
@font-face{{font-family:Fr;font-style:italic;font-weight:100 900;src:url(data:font/woff2;base64,{b(F/'fraunces/files/fraunces-latin-wght-italic.woff2')})}}
@font-face{{font-family:Nu;font-weight:200 1000;src:url(data:font/woff2;base64,{b(F/'nunito-sans/files/nunito-sans-latin-wght-normal.woff2')})}}"""
CSS=FONTS+"""*{box-sizing:border-box;margin:0}body{width:1000px;height:1500px;overflow:hidden;font-family:Nu;color:#1F2A2E}
.c{width:1000px;height:1500px;position:relative;padding:80px 76px;text-align:center}
.k{font:800 23px Nu;letter-spacing:5px;text-transform:uppercase;color:#3F6B52}
h1{font:600 92px/1.04 Fr;letter-spacing:-1.5px;margin-top:28px}h1 em{font-style:italic;font-weight:400;color:#3F6B52}
.ph{border-radius:32px;overflow:hidden;box-shadow:0 30px 64px rgba(31,42,46,.22);margin:46px auto 0}.ph img{display:block;width:100%;height:100%;object-fit:cover}
.sub{text-wrap:balance;font:500 36px/1.42 Nu;color:#3A4447;margin:42px auto 0;max-width:820px}
.brand{position:absolute;left:0;right:0;bottom:62px;font:600 34px Fr}.brand:before{content:"";display:inline-block;width:16px;height:16px;border-radius:50%;background:#F2B57E;margin-right:14px;vertical-align:3px;box-shadow:0 0 0 6px rgba(242,181,126,.3)}"""
def img(n): return "data:image/webp;base64,"+b(IMG/n)
PINS={
"M1_coffee_still_hot":f"""<div class="c" style="background:#FBF7EF"><div class="k">Day 21 · 7:50 am</div>
<h1>Shoes on.<br>Bag packed.<br><em>Coffee still hot.</em></h1>
<div class="ph" style="width:600px;height:640px"><img src="{img('hero-day21.webp')}"></div>
<p class="sub">The calm school morning, where they get ready all by themselves.</p>
<div class="brand">Parenting Compass</div></div>""",
"M2_ready_by_themselves":f"""<div class="c" style="background:#F3EDE2"><div class="k">For moms of 5–10 year olds</div>
<h1>Ready by 7:50.<br><em>All by themselves.</em></h1>
<div class="ph" style="width:640px;height:720px"><img src="{img('hallway-750.webp')}" style="object-position:50% 60%"></div>
<p class="sub">21 days to calm school mornings they run on their own.</p>
<div class="brand">Parenting Compass</div></div>""",
}
async def main():
    async with async_playwright() as pw:
        br=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]); p=await br.new_page(viewport={"width":1000,"height":1500})
        (D/"pins").mkdir(exist_ok=True)
        for n,h in PINS.items():
            await p.set_content(f"<style>{CSS}</style>{h}"); await p.evaluate("document.fonts.ready"); await p.wait_for_timeout(300)
            await p.screenshot(path=str(D/"pins"/f"{n}.png"))
        await br.close()
asyncio.run(main())
