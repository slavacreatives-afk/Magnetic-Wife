"""Variant B of The Magnetic Wife: an emotional, story-led page (images and
feelings, no stats or boxes). Same hero, sign-up and tracking as the main page.
Imported by mw/build.py when MW_VARIANT=b. Images are set in IMG below."""

IMG = {
    "phone": "https://d8j0ntlcm91z4.cloudfront.net/user_3K3OwW5DBcGOrZNp6RsZUDYn5v5/hf_20261213_230804_e5d8111d-614a-4aaa-98d2-332aa92c73c9.png",
    "roses": "https://d8j0ntlcm91z4.cloudfront.net/user_3K3OwW5DBcGOrZNp6RsZUDYn5v5/hf_20261213_230803_8fb4d000-fb06-430f-891d-69feea82316a.png",
    "table": "https://d8j0ntlcm91z4.cloudfront.net/user_3K3OwW5DBcGOrZNp6RsZUDYn5v5/hf_20261213_230803_8e8ed190-d73e-4afa-8003-a82e8bfc4ba9.png",
    "gift": "https://d8j0ntlcm91z4.cloudfront.net/user_3K3OwW5DBcGOrZNp6RsZUDYn5v5/hf_20261213_230803_c1ef05e0-b152-4e22-95cf-52948a33cd6b.png",
}


def body(hero, cta, tail, base):
    def C(text="Get The Magnetic Wife: $27"):
        return f'<a class="btn" data-buy href="#checkout">{text}</a>'
    tail = tail.replace('<div class="sticky" id="sticky"><span>The Magnetic <i>Wife</i> · <b>$27</b></span><button class="btn sm" type="button" data-ea>Early access</button></div>', '<div class="sticky" id="sticky"><span class="st-t"><b>Be the one he spoils</b><small>$27 · instant access</small></span><a class="btn sm" data-buy href="#checkout">Get it</a></div>')
    I = IMG

    def pic(key, alt, line, dark=False):
        cls = "b-pic dark" if dark else "b-pic"
        return f'''<figure class="{cls} b-r"><img src="{I[key]}" alt="{alt}" loading="lazy" decoding="async" width="896" height="1120"><figcaption>{line}</figcaption></figure>'''

    return f"""
{hero}
  <div class="b-cta">{C()}</div>
  <div class="b-trust">Instant access · Apple Pay &amp; Google Pay · 30-day money-back promise</div>
</div></header>

<section class="b-story"><div class="wrap">
  {pic("phone", "A phone on a cafe table with a message that says Thinking about you", "Remember when he did this<br><em>without being asked?</em>")}
  <p class="b-line b-r">The texts at lunch.</p>
  <p class="b-line b-r">The Friday he planned.</p>
  <p class="b-line b-r">The way he looked at you across the table, like you were the only one in the room.</p>
  <p class="b-big b-r">You didn't have to ask.<em class="b-2">You were simply chosen.</em></p>
</div></section>

<section class="b-story b-night"><div class="wrap">
  {pic("table", "A kitchen table late at night covered in a planner, lists and reminders", "And now<br><em>it's all you.</em>", dark=True)}
  <p class="b-line b-r">You plan the dates.</p>
  <p class="b-line b-r">You buy the gifts. Even the ones from him.</p>
  <p class="b-line b-r">You remember the birthdays, the appointments, the anniversary.</p>
  <p class="b-line b-r">You love him. He loves you.</p>
  <p class="b-big b-r">But some nights, lying next to him,<br>you wonder when you last felt <em>wanted.</em></p>
</div></section>

<section class="b-story"><div class="wrap">
  <p class="b-whisper b-r">“I don't need a grand gesture.<br>I just want him to think of me<br>without being reminded.”</p>
  <p class="b-line b-r">So you tried.</p>
  <p class="b-line b-r">You planned the date night, and still felt like the organizer.</p>
  <p class="b-line b-r">You had the talk, and felt more alone than before.</p>
  <p class="b-line b-r">You dropped the hints, and he missed every one.</p>
  <p class="b-big b-r">It was never about trying harder.<em class="b-2">It's about letting him back in.</em></p>
</div></section>

<section class="b-story b-blush"><div class="wrap">
  {pic("roses", "Roses on a kitchen counter with a card that says Just because", "Now imagine<br><em>three weeks from now.</em>")}
  <div class="b-days">
    <p class="b-r"><span>Day 3</span>He offers to handle Saturday. You let him. And you feel lighter than you have in months.</p>
    <p class="b-r"><span>Day 9</span>A text in the middle of the afternoon: “Thinking about you.” You read it twice.</p>
    <p class="b-r"><span>Day 15</span>“Don't plan anything Friday.” You don't. You spend the whole week wondering where he's taking you.</p>
    <p class="b-r"><span>Day 21</span>He remembers something you mentioned once, weeks ago. You never reminded him.<br><em>You just said yes.</em></p>
  </div>
</div></section>

<section class="b-story"><div class="wrap">
  {pic("gift", "A wrapped gift on a bed with a note that says For my favorite person", "This could be you.<br><em>On an ordinary Tuesday.</em>")}
  <p class="b-line b-r">The Magnetic Wife is 21 days of tiny moves, about 10 minutes each.</p>
  <p class="b-line b-r">You hand a little back. You let him in. You let yourself receive.</p>
  <p class="b-line b-r">He doesn't need to read a thing. He'll just feel it.</p>
  <p class="b-big b-r">This isn't about changing him.<em class="b-2">It's about giving him room to be the man who chose you.</em></p>
</div></section>

<section class="b-story b-close" id="offer"><div class="wrap">
  <p class="b-big b-r">You deserve to be the one<em class="b-2">who's taken care of.</em></p>
  <p class="b-line b-r">Let this be the last year you plan your own romance.</p>
  <div class="b-price b-r">$27 <small>one time · founding price · instant access</small></div>
  <div class="b-pay" id="checkout">
    <div class="b-pay-h">Secure checkout</div>
    <p class="b-pay-t">Tonight could be <em>Day 1.</em></p>
    <ul class="b-pay-get">
      <li>Every move for 21 days, word for word</li>
      <li>A 2-minute version for the hard days</li>
      <li>A plan if he doesn't notice at first</li>
    </ul>
    <div class="b-seal b-seal-top"><span class="b-shield" aria-hidden="true">🛡</span><b>The Love-It-or-It's-Free Promise</b><span>Try it for 30 days. If it's not for you, reply to your receipt email and get every cent back. No questions, no forms, and you keep everything.</span></div>
    <div id="whop-checkout"></div>
    <div id="checkout-fallback"><a class="btn" data-checkout-link href="#checkout">Get The Magnetic Wife: $27</a></div>
    <p class="b-protect">Protected by our 30-day Love-It-or-It's-Free Promise.</p>
    <ul class="b-assure">
      <li><b>Just for you.</b> It arrives in your inbox. He never has to see it or know.</li>
      <li><b>Instant access</b> to all 7 pieces. One payment, no subscription.</li>
      <li><b>Secure checkout by Whop.</b> Apple Pay, Google Pay, card or PayPal.</li>
    </ul>
  </div>
  <p class="b-soft-q b-r">Too late for you two? If there's still love there, it isn't.<br>Too tired for one more thing? Most moves take something <em>off</em> your plate.<br>Worried you'll have to shrink yourself? You keep your voice. You just stop carrying it all.</p>
</div></section>

<script>(function(){{var els=document.querySelectorAll(".b-r");if(!("IntersectionObserver" in window)||matchMedia("(prefers-reduced-motion: reduce)").matches){{els.forEach(function(e){{e.classList.add("in")}});return}}var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add("in");io.unobserve(e.target)}}}})}},{{rootMargin:"0px 0px -4% 0px"}});els.forEach(function(e){{io.observe(e)}});var off=document.getElementById("b-offer");if(off){{new IntersectionObserver(function(es){{document.body.classList.toggle("at-offer",es[0].isIntersecting)}}).observe(off)}}}})();</script>

{tail}
<script>(function(){{var C=window.MW||{{}},P={{content_name:"The Magnetic Wife",content_ids:"magnetic-wife-v2",content_type:"product",value:C.value||27,currency:"USD",num_items:1}},started=false;
function ph(n,p){{if(window.posthog&&posthog.capture)posthog.capture(n,p||P)}}
function start(src){{if(started)return;started=true;var p=Object.assign({{checkout:src}},P);if(typeof fbq==="function")fbq("track","InitiateCheckout",p);ph("InitiateCheckout",p);if(typeof pintrk==="function")pintrk("track","addtocart",{{value:P.value,currency:"USD",order_quantity:1,product_id:"magnetic-wife",product_name:"The Magnetic Wife"}})}}
function withUtm(url){{try{{var q=new URLSearchParams(location.search),u=new URL(url);["utm_source","utm_medium","utm_campaign","utm_content","utm_term","fbclid"].forEach(function(k){{var v=q.get(k);if(v)u.searchParams.set(k,v)}});return u.toString()}}catch(e){{return url}}}}
document.querySelectorAll("a[data-buy]").forEach(function(a){{a.addEventListener("click",function(){{ph("ClickedBuy")}})}});
document.querySelectorAll("a[data-checkout-link]").forEach(function(a){{if(C.checkoutUrl)a.href=withUtm(C.checkoutUrl);a.addEventListener("click",function(){{start("whop-page")}})}});
var box=document.getElementById("whop-checkout"),fb=document.getElementById("checkout-fallback"),tries=0;
function mount(){{if(!box||!C.plan)return;if(typeof window.WhopElements!=="function"){{if(++tries<250)setTimeout(mount,tries<50?100:200);else if(fb)fb.style.display="";return}}var q=new URLSearchParams(location.search);try{{
var co=window.WhopElements().checkout.create({{plan:C.plan,metadata:{{offer:"magnetic-wife",utm_content:q.get("utm_content")||"",utm_campaign:q.get("utm_campaign")||""}},returnUrl:location.origin+"{base}/thank-you/",
onComplete:function(c){{if(!c||c.result!=="payment")return;try{{sessionStorage.setItem("mw:paid","1")}}catch(e){{}}location.href="{base}/thank-you/?status=succeeded"}}}});
co.create("checkout",{{onReady:function(){{box.classList.add("on");if(fb)fb.hidden=true;ph("CheckoutLoaded")}},onError:function(e){{box.classList.remove("on");if(fb)fb.hidden=false;ph("CheckoutError",{{message:e&&e.message}})}}}}).mount(box);
window.addEventListener("blur",function(){{setTimeout(function(){{var a=document.activeElement;if(a&&a.tagName==="IFRAME"&&box.contains(a))start("embedded")}},0)}});
}}catch(e){{}}}}
mount();
var ck=document.getElementById("checkout");if(ck&&"IntersectionObserver" in window){{var io=new IntersectionObserver(function(es){{if(es[0].isIntersecting){{ph("ReachedCheckout");if(typeof fbq==="function")fbq("track","ViewContent",P);io.disconnect()}}}},{{threshold:.2}});io.observe(ck)}}
}})();</script>
"""


CSS = """
.b-cta{max-width:560px;margin:6px auto 0}.b-cta .btn{border-radius:999px;box-shadow:0 12px 26px rgba(212,85,63,.35)}
.b-trust{text-align:center;font-size:14px;color:var(--mute);margin-top:12px;letter-spacing:.3px}
.b-story{padding:46px 0 52px}
.b-story .wrap{max-width:620px}
.b-pic{position:relative;margin:0 0 34px;border-radius:18px;overflow:hidden;box-shadow:0 26px 60px rgba(28,20,18,.22);background:#3a2620}
.b-pic img{display:block;width:100%;height:auto;aspect-ratio:4/5;object-fit:cover}
.b-pic figcaption{position:absolute;left:0;right:0;bottom:0;padding:90px 24px 26px;background:linear-gradient(transparent,rgba(28,20,18,.82));color:#FFF8ED;font-family:var(--serif);font-weight:800;font-size:30px;line-height:1.15}
.b-pic figcaption em{font-style:italic;font-weight:500;color:#F4C5A5}
.b-line{font-family:var(--serif);font-size:23px;line-height:1.45;color:var(--ink);margin:0 0 18px}
.b-big{font-family:var(--serif);font-weight:800;font-size:31px;line-height:1.22;color:var(--ink);margin:30px 0 0}
.b-big em{font-style:italic;font-weight:600;color:var(--accent)}.b-big em.b-2{display:block;margin-top:.45em}
.b-night{background:var(--ink)}
.b-night .b-line,.b-night .b-big{color:#F1E6D8}
.b-night .b-big em{color:#F4C5A5}
.b-blush{background:#F6E3D6}
.b-whisper{font-family:var(--serif);font-style:italic;font-size:28px;line-height:1.35;color:var(--accent);text-align:center;margin:10px 0 40px}
.b-days p{font-family:var(--serif);font-size:23px;line-height:1.45;color:var(--ink);margin:0 0 26px}
.b-days span{display:block;font-family:var(--sans);font-size:12.5px;letter-spacing:3px;text-transform:uppercase;font-weight:700;color:var(--accent);margin-bottom:4px}
.b-days em{font-style:italic;color:var(--accent)}
.b-close{text-align:center;background:linear-gradient(#FFF8ED,#F6E3D6)}
.b-close .b-big{margin-top:0}
.b-price{font-family:var(--serif);font-weight:900;font-size:64px;line-height:1;margin:34px 0 18px;color:var(--ink)}
.b-price small{display:block;margin-top:10px;font-family:var(--sans);font-size:13px;color:var(--mute);font-weight:600;text-transform:uppercase;letter-spacing:1px}
.b-close .btn{border-radius:999px;box-shadow:0 12px 26px rgba(212,85,63,.35);display:block;width:100%}
.b-pay{background:#fff;border-radius:18px;padding:22px 18px 16px;box-shadow:0 20px 50px rgba(56,41,35,.12);text-align:left;margin:6px auto 0;max-width:560px}
.b-pay-h{font-size:12.5px;letter-spacing:3px;text-transform:uppercase;font-weight:700;color:var(--accent);text-align:center;margin-bottom:12px}
#whop-checkout{display:none}#whop-checkout.on{display:block;min-height:420px}
.b-pay-t{font-family:var(--serif);font-weight:800;font-size:clamp(24px,6.6vw,30px);line-height:1.15;text-align:center;margin:0 0 12px;color:var(--ink)}
.b-pay-t em{font-style:italic;font-weight:600;color:var(--accent)}
.b-pay-get{list-style:none;padding:0;margin:0 auto 18px;max-width:22em;font-family:var(--serif);font-size:17px;line-height:1.4;color:var(--ink)}
.b-pay-get li{padding:4px 0 4px 26px;position:relative}
.b-pay-get li:before{content:"♥";position:absolute;left:2px;color:var(--accent);font-size:14px;top:6px}
.b-seal{margin:18px 0 0;background:#FFF8ED;border:2px dashed var(--gold);border-radius:14px;padding:14px 16px;text-align:center}
.b-seal-top{margin:0 0 18px}.b-shield{display:block;font-size:26px;line-height:1;margin-bottom:6px}
.b-protect{text-align:center;font-family:var(--serif);font-style:italic;font-size:15px;color:#5b463c;margin:12px 0 0}
.b-seal b{display:block;font-family:var(--serif);font-weight:800;font-size:19px;color:var(--ink);margin-bottom:4px}
.b-seal span{font-size:14.5px;line-height:1.45;color:#4d3b33}
.b-assure b{color:var(--ink)}
.b-assure{list-style:none;padding:0;margin:16px 0 0;font-size:14.5px;color:#4d3b33}
.b-assure li{padding:8px 0 8px 26px;border-top:1px solid var(--line);position:relative}
.b-assure li:before{content:"✓";position:absolute;left:4px;color:var(--accent);font-weight:700}
.b-promise{font-family:var(--serif);font-style:italic;font-size:19px;color:#4d3b33;margin:16px 0 0}
.b-soft-q{font-family:var(--serif);font-size:18px;line-height:1.7;color:#5b463c;margin:40px 0 0}
.b-soft-q em{color:var(--accent)}
.b-r{opacity:0;transform:translateY(10px);transition:opacity .45s ease-out,transform .45s ease-out}
.b-r.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){.b-r{opacity:1;transform:none;transition:none}}

/* Responsive: fluid sizes between small phones and desktop, same look at the usual sizes */
.wrap{padding-left:clamp(16px,5vw,28px);padding-right:clamp(16px,5vw,28px)}
.hero h1{font-size:clamp(36px,11.8vw,72px)}
.hero-promise{font-size:clamp(18px,5vw,23px);max-width:34em;text-wrap:pretty}
.scene,.b-pic{max-width:min(100%,560px);margin-left:auto;margin-right:auto}
.scene-img,.b-pic img{max-height:min(82svh,700px)}
.msg{font-size:clamp(14.5px,3.9vw,16px)}
.b-pic figcaption{font-size:clamp(25px,7.7vw,38px);padding:clamp(60px,18vw,90px) clamp(18px,5vw,24px) clamp(18px,5vw,26px)}
.b-line,.b-days p{font-size:clamp(19px,5.9vw,26px);max-width:30em;text-wrap:pretty}
.b-big{font-size:clamp(25px,7.95vw,38px);text-wrap:balance}
.b-whisper{font-size:clamp(22px,7.2vw,30px);text-wrap:balance}
.b-price{font-size:clamp(50px,15vw,64px)}
.b-promise,.b-soft-q{font-size:clamp(16.5px,4.4vw,19px);max-width:32em;margin-left:auto;margin-right:auto}
.b-story{padding:clamp(34px,10vw,64px) 0 clamp(40px,11vw,70px)}
.b-pic{margin-bottom:clamp(24px,7vw,40px)}
.btn{min-height:52px}
.sticky{left:12px;right:12px;bottom:calc(12px + env(safe-area-inset-bottom));padding:8px 8px 8px 20px;border-radius:999px;background:rgba(255,248,237,.94);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);border:1px solid rgba(212,85,63,.18);box-shadow:0 14px 34px rgba(56,41,35,.22);color:var(--ink);transform:translateY(calc(100% + 30px))}
.sticky.on{transform:none}
.st-t{display:flex;flex-direction:column;line-height:1.15}
.st-t b{font-family:var(--serif);font-weight:800;font-size:17px;color:var(--ink)}
.st-t small{font-family:var(--sans);font-size:12.5px;color:var(--mute);margin-top:3px;letter-spacing:.2px}
.sticky .btn.sm{border-radius:999px;min-height:0;padding:13px 22px;font-size:13px;letter-spacing:2px;box-shadow:0 8px 18px rgba(212,85,63,.35)}

/* Smoother rhythm */
.b-story{padding:clamp(30px,8vw,56px) 0 clamp(34px,9vw,60px)}
.b-big{margin-top:clamp(20px,5vw,28px)}
.b-close .b-big+.b-line{margin-top:16px}
.b-price{margin-top:clamp(24px,6vw,34px)}
.b-price small{text-wrap:balance;line-height:1.5}
.b-close .btn,.b-cta .btn{letter-spacing:1.6px;text-wrap:balance}
body.at-offer .sticky{transform:translateY(110%)!important}
html{scroll-behavior:auto}
@media (max-width:700px) and (orientation:portrait){.scene{max-width:min(84vw,380px);margin-bottom:14px}.scene-img{max-height:44svh}.msgs{left:10px;right:10px;bottom:10px;gap:6px}.msg{font-size:13.5px;padding:7px 11px 8px}.msg .who{font-size:10.5px}.hero{padding-top:12px}.hero h1{font-size:clamp(32px,10vw,40px);margin:2px auto 12px}.hero-promise{font-size:17px;margin-bottom:12px}.scene-cta{margin-top:0}}
@media (orientation:landscape) and (max-height:560px){.scene-img,.b-pic img{max-height:88svh}.b-pic figcaption{font-size:28px}}
@media (min-width:1100px){.b-story .wrap{max-width:680px}}

/* One alignment throughout: centered, like the hero */
.b-story{text-align:center}
.b-line,.b-days p,.b-promise,.b-soft-q{margin-left:auto;margin-right:auto}
.b-big{margin-left:auto;margin-right:auto;max-width:18em}
.b-close .b-big{margin-bottom:18px}
.b-price small{text-wrap:balance}
.b-soft-q,.b-promise,.b-line,.b-days p{text-wrap:balance}
"""


def thanks(base, email):
    return f"""<main class="simple"><div class="wrap c">
<div class="kicker">Payment complete</div>
<h1>Welcome. <em>Your 21 days start tonight.</em></h1>
<p>Whop has emailed you a receipt and a link to your purchase. Open it to download all 7 pieces of The Magnetic Wife. Start with the Blueprint, then do Day 1 of the Quick Start this evening.</p>
<p>Can't find the email? Check your spam folder, or log in at whop.com with the email you paid with. Any problem at all, write to <a href="mailto:{email}">{email}</a> and we'll sort it out.</p>
</div></main>"""


PURCHASE_JS = """<script>(function(){var C=window.MW||{},q=new URLSearchParams(location.search),K="mw:purchase-tracked";
if(q.get("status")&&q.get("status")!=="succeeded")return;try{if(sessionStorage.getItem(K))return;sessionStorage.setItem(K,"1")}catch(e){}
var p={content_name:"The Magnetic Wife",content_ids:"magnetic-wife-v2",content_type:"product",value:C.value||27,currency:"USD",num_items:1};
if(typeof fbq==="function")fbq("track","Purchase",p);if(window.posthog&&posthog.capture)posthog.capture("Purchase",p);
if(typeof pintrk==="function")pintrk("track","checkout",{value:p.value,currency:"USD",order_quantity:1,product_id:"magnetic-wife",product_name:"The Magnetic Wife"});})();</script>"""
