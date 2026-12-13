"""Variant B of The Magnetic Wife: same offer and sign-up, laid out like the
Not My Daughter page (stats, mistakes, logic, system, math, offer box, FAQ).
Imported by mw/build.py when MW_VARIANT=b."""


def body(hero, cta, tail, base):
    C = cta
    return f"""
{hero}
  <div class="b-cta">{C()}</div>
  <div class="b-trust">Early access · 7 pieces · 3-Day Test Drive</div>
</div></header>

<section class="b-sec"><div class="wrap">
  <h2 class="b-h">Remember how it <span>used to feel?</span></h2>
  <div class="b-moments">
    <div class="b-mo">Your phone lighting up at lunch. Just him, just because.</div>
    <div class="b-mo">Getting ready on a Friday with no idea where he's taking you, and loving that you don't know.</div>
    <div class="b-mo">Him reaching for your hand across the table. Looking at you like you were the only one in the room.</div>
    <div class="b-mo">Not having to ask. Not having to hint. Just being <em>chosen.</em></div>
  </div>
  <p class="b-punch">That woman didn't disappear.<br><span>She just got buried under the to-do list.</span></p>
</div></section>

<section class="b-sec b-tried"><div class="wrap">
  <h2 class="b-h">And now <span>it's you</span></h2>
  <p class="b-big">You plan the dates. You buy the gifts, including the ones from him. You remember the birthdays, the appointments, the anniversary. You're the one who keeps it all running.</p>
  <p class="b-big">And somewhere in all of that, you stopped feeling like his wife and started feeling like <b>his manager.</b></p>
  <p class="b-big">You love him. He loves you. But lying next to him some nights, you wonder when you last felt <em>wanted.</em></p>
  <div class="b-quote">“I don't need a grand gesture. I just want him to think of me without being reminded.”</div>
</div></section>

<section class="b-sec"><div class="wrap">
  <h2 class="b-h">You've tried <span>so hard</span></h2>
  <p class="b-sub">And every time, it ended up feeling the same.</p>
  <div class="b-fails">
    <div class="b-fail"><b>You planned the date night</b><p>It was lovely. But you booked it, you arranged the sitter, you reminded him.</p><i>You still felt like the organizer, not the woman being taken out.</i></div>
    <div class="b-fail"><b>You had “the talk”</b><p>You meant it as a wish. It came out as a complaint. He went quiet.</p><i>You felt more alone than before.</i></div>
    <div class="b-fail"><b>You dropped hints</b><p>The jewelry ad. The restaurant you mentioned twice. He missed every one.</p><i>You felt invisible.</i></div>
    <div class="b-fail"><b>You tried harder</b><p>More effort, more planning, more doing it all yourself.</p><i>And the more you did, the less room he had to step up.</i></div>
  </div>
  <p class="b-punch">It was never about trying harder.<br><span>It's about letting him back in.</span></p>
</div></section>

<section class="b-sec b-soft"><div class="wrap">
  <h2 class="b-h">Now imagine <span>three weeks from now</span></h2>
  <ol class="b-future">
    <li><span class="b-day">Day 3</span><p>He offers to handle Saturday. You let him. And you notice how light you feel.</p></li>
    <li><span class="b-day">Day 9</span><p>A text in the middle of the afternoon: “Thinking about you.” You read it twice.</p></li>
    <li><span class="b-day">Day 15</span><p>“Don't plan anything Friday.” You don't. And you spend the whole week wondering where he's taking you.</p></li>
    <li><span class="b-day">Day 21</span><p>He remembers something you mentioned once, weeks ago. You never reminded him. <b>You just said yes.</b></p></li>
  </ol>
  <p class="b-punch">This isn't about changing him.<br><span>It's about giving him room to be the man who chose you.</span></p>
</div></section>

<section class="b-sec"><div class="wrap">
  <h2 class="b-h">How it <span>works</span></h2>
  <p class="b-sub">Small moves, about 10 minutes a day, for 21 days. He doesn't have to read anything or know anything.</p>
  <div class="b-items">
    <div class="b-item"><div class="b-num">01</div><div>
      <h3>Hand it back <small>Week 1</small></h3>
      <p>Give him back one thing he can own, and let him do it his way. Feel the weight lift off your shoulders.</p></div></div>
    <div class="b-item"><div class="b-num">02</div><div>
      <h3>Light him up <small>Week 2</small></h3>
      <p>Notice what he gets right, out loud. Watch him stand a little taller, and come back for more.</p></div></div>
    <div class="b-item"><div class="b-num">03</div><div>
      <h3>Ask and receive <small>Week 3</small></h3>
      <p>Say “I'd love…” instead of “Can you remember to…”. Then let yourself be spoiled, without saying “you didn't have to”.</p></div></div>
    <div class="b-item b-bonus"><div class="b-num">+4</div><div>
      <h3>Everything you need <small>Included</small></h3>
      <p>The exact words for every day, a 2-minute version for hard days, a plan if he doesn't notice at first, and a short nudge in your inbox every morning.</p></div></div>
  </div>
  <p class="b-proof">Every step is built on published research from the Gottman Institute, Harvard, UC Berkeley, UCLA, Stony Brook and Northwestern.</p>
</div></section>

<section class="b-sec" id="b-offer"><div class="wrap">
  <div class="b-box">
    <div class="b-kick">The Magnetic Wife · founding price</div>
    <p class="b-boxh">Feel chosen again. For less than a dinner out.</p>
    <img class="b-mock" src="{base}/img/mockup-v2-660.webp" srcset="{base}/img/mockup-v2-660.webp 660w, {base}/img/mockup-v2.webp 1320w" sizes="(max-width:700px) 100vw, 480px" alt="The Magnetic Wife bundle" width="660" height="480" loading="lazy">
    <ul class="b-stack">
      <li><span>The Magnetic Wife Blueprint</span><span>✓</span></li>
      <li><span>The 21-Day Receive Shift Kit</span><span>✓</span></li>
      <li><span>The Receiving Journal</span><span>✓</span></li>
      <li><span>4 bonuses</span><span>✓</span></li>
      <li class="b-total"><span>After launch week</span><span><s>$37</s></span></li>
    </ul>
    <div class="b-price">$27 <small>one time · founding price</small></div>
    <div class="b-guar"><b>The 3-Day Test Drive.</b> Do the first 3 days. If home doesn't feel different, email us within 30 days and you get every cent back. No questions, no forms, and you keep everything.</div>
    {C("Lock in $27: get early access")}
    <ul class="b-assure">
      <li><b>No payment today.</b> Leave your email and lock in the founding price.</li>
      <li><b>Launching in about 7 days.</b> We'll email it to you on launch day.</li>
      <li><b>Unsubscribe any time.</b> One click.</li>
    </ul>
  </div>
</div></section>

<section class="b-sec"><div class="wrap">
  <h2 class="b-h">What you might be <span>wondering</span></h2>
  <details><summary>“What if it's too late for us?”</summary><p>If there's still love there, it isn't too late. The plan is built so you feel the first shift within 3 days, and if you don't, you get every cent back.</p></details>
  <details><summary>“Does this mean I have to shrink myself?”</summary><p>No. You keep your voice, your opinions and your career. You simply stop carrying the parts he can carry, and you ask for what you'd love.</p></details>
  <details><summary>“He won't read a book. Will this still work?”</summary><p>He doesn't need to. Every move is yours, and none of it is a secret or a trick.</p></details>
  <details><summary>“I'm already exhausted. I can't take on another project.”</summary><p>That's exactly why it's built this way. About 10 minutes a day, and most moves take something off your plate. Hard week? Every day has a 2-minute version.</p></details>
  <details><summary>“Why can't I buy it today?”</summary><p>It launches in about 7 days. Leave your email and it's yours on launch day at the $27 founding price.</p></details>
</div></section>

<section class="b-sec b-last"><div class="wrap">
  <p class="b-punch">You deserve to be the one who's taken care of.<br><span>Let this be the last year you plan your own romance.</span></p>
  {C()}
  <div class="b-help"><div class="b-help-l">If you feel unsafe</div><p>This guide isn't for relationships with control or abuse. Please contact the National Domestic Violence Hotline: 1-800-799-7233 or <a href="https://www.thehotline.org">thehotline.org</a>.</p></div>
</div></section>

{tail}
"""


CSS = """
.b-cta{max-width:560px;margin:6px auto 0}.b-cta .btn{border-radius:999px;box-shadow:0 12px 26px rgba(212,85,63,.35)}
.b-trust{text-align:center;font-size:14px;color:var(--mute);margin-top:12px;letter-spacing:.3px}
.b-cred{max-width:560px;margin:14px auto 0;font-size:14px;color:var(--mute);padding-left:12px;border-left:3px solid var(--accent)}
.b-sec{padding:56px 0}
.b-h{font-size:32px;font-weight:800;margin:0 0 24px;padding-top:14px;border-top:5px solid var(--accent);display:inline-block}
.b-h span{color:var(--accent)}
.b-sub{margin:-8px 0 24px;color:var(--mute)}
.b-stats{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.b-stat{background:#fff;border:2px solid var(--ink);border-radius:10px;padding:18px 18px 14px}
.b-stat b{display:block;font-family:var(--serif);font-weight:900;font-size:40px;line-height:1;color:var(--accent)}
.b-stat p{margin:8px 0 10px;font-size:15.5px;line-height:1.45}
.b-stat cite{font-style:normal;font-size:11.5px;color:var(--mute);letter-spacing:.6px;text-transform:uppercase;font-weight:600}
.b-tried{background:var(--blush)}
.b-fails{display:grid;gap:14px;margin-bottom:24px}
.b-fail{border-left:5px solid var(--accent);background:#fff;border-radius:0 10px 10px 0;padding:12px 16px}
.b-fail b{font-family:var(--serif);font-weight:800;font-size:20px;display:block}
.b-fail b:before{content:"\\2715  ";color:var(--accent)}
.b-fail p{margin:4px 0 0;font-size:16px;line-height:1.45}
.b-fail i{display:block;margin-top:6px;font-size:15px;color:var(--accent);font-weight:700}
@media(min-width:760px){.b-fails{grid-template-columns:1fr 1fr}}
.b-punch{font-family:var(--serif);font-weight:900;font-size:27px;line-height:1.18;margin:16px 0 0;color:var(--ink)}
.b-punch span{color:var(--accent)}
.b-soft{background:#F0E1CE}
.b-steps{counter-reset:s;list-style:none;padding:0;margin:0}
.b-steps li{counter-increment:s;position:relative;padding:0 0 18px 54px}
.b-steps li:before{content:counter(s);position:absolute;left:0;top:0;width:38px;height:38px;border-radius:50%;background:var(--accent);color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center}
.b-hl{background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='140' height='10' viewBox='0 0 140 10'%3E%3Cpath d='M0 5.3 C 30 4.7, 55 5.9, 80 5.2 S 120 4.8, 140 5.3' fill='none' stroke='%23D4553F' stroke-width='3' stroke-linecap='round'/%3E%3C/svg%3E") repeat-x left bottom/140px 10px;padding-bottom:5px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.b-items{border-top:1px solid var(--line)}
.b-moments{display:grid;gap:12px;margin-bottom:22px}
.b-mo{background:#fff;border-radius:14px;padding:18px 20px;font-family:var(--serif);font-size:20px;line-height:1.35;color:var(--ink);box-shadow:0 8px 24px rgba(56,41,35,.08);border-left:5px solid var(--coral)}
.b-big{font-family:var(--serif);font-size:21px;line-height:1.5;color:var(--ink);margin:0 0 16px}
.b-big b{color:var(--accent)}
.b-quote{margin:26px 0 0;background:var(--ink);color:#FFF8ED;border-radius:14px;padding:22px 22px;font-family:var(--serif);font-style:italic;font-size:22px;line-height:1.4}
.b-future{list-style:none;padding:0;margin:0 0 8px;border-left:3px solid var(--accent);margin-left:8px}
.b-future li{position:relative;padding:0 0 22px 24px}
.b-future li:before{content:"";position:absolute;left:-10px;top:4px;width:17px;height:17px;border-radius:50%;background:var(--accent);box-shadow:0 0 0 4px #F0E1CE}
.b-day{display:block;font-size:12.5px;letter-spacing:2.5px;text-transform:uppercase;font-weight:700;color:var(--accent);margin-bottom:4px}
.b-future p{margin:0;font-family:var(--serif);font-size:20px;line-height:1.4;color:var(--ink)}
.b-proof{margin:18px 0 0;font-size:14px;color:var(--mute);padding-left:12px;border-left:3px solid var(--gold)}
.b-boxh{font-family:var(--serif);font-weight:800;font-size:26px;line-height:1.2;margin:8px 0 0;color:var(--ink)}
.b-item{display:flex;gap:18px;padding:20px 0;border-bottom:1px solid var(--line)}
.b-num{flex:none;width:52px;height:52px;border-radius:12px;background:var(--ink);color:#fff;font-family:var(--serif);font-weight:900;font-size:20px;display:flex;align-items:center;justify-content:center}
.b-bonus .b-num{background:var(--gold)}
.b-item h3{margin:0 0 6px;font-size:22px;font-weight:800}
.b-item h3 small{display:block;font-family:var(--sans);font-size:12px;color:var(--mute);letter-spacing:1.5px;text-transform:uppercase;font-weight:600;margin-top:4px}
.b-item p{margin:0;font-size:16.5px}
.b-math{background:var(--ink);color:#F1E6D8}
.b-math .b-h{color:#fff}
.b-eq{display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin-bottom:18px}
.b-eq div{text-align:center}.b-eq b{display:block;font-family:var(--serif);font-weight:900;font-size:40px;line-height:1;color:#fff}.b-eq span{font-size:12.5px;color:#bfae9f;text-transform:uppercase;letter-spacing:1px}
.b-eq i{font-style:normal;font-family:var(--serif);font-size:30px;color:var(--coral)}
.b-math p{margin:0}.b-math strong{color:#fff}
.b-box{background:#fff;border:3px solid var(--ink);border-radius:14px;padding:28px 24px;box-shadow:10px 10px 0 var(--accent)}
.b-kick{color:var(--accent);text-transform:uppercase;letter-spacing:3px;font-size:12.5px;font-weight:700}
.b-mock{display:block;width:100%;max-width:420px;height:auto;margin:10px auto 16px}
.b-stack{list-style:none;padding:0;margin:14px 0}
.b-stack li{display:flex;justify-content:space-between;gap:12px;padding:10px 0;border-bottom:1px solid var(--line);font-size:17px}
.b-stack li span:last-child{color:var(--accent);font-weight:700}
.b-stack .b-total{border:0;font-weight:700}.b-stack s{color:var(--mute)}
.b-price{font-family:var(--serif);font-weight:900;font-size:64px;line-height:1;margin:8px 0 18px}
.b-price small{display:block;margin-top:8px;font-family:var(--sans);font-size:14px;color:var(--mute);font-weight:600;text-transform:uppercase;letter-spacing:1px}
.b-guar{border:2px dashed var(--gold);border-radius:10px;padding:14px 16px;margin:0 0 18px;font-size:16px;line-height:1.5;background:#FFF8ED}
.b-box .btn{border-radius:999px}
.b-assure{list-style:none;padding:0;margin:18px 0 0;font-size:15px;color:#4d3b33}
.b-assure li{padding:8px 0 8px 26px;border-top:1px solid var(--line);position:relative}
.b-assure li:before{content:"✓";position:absolute;left:4px;color:var(--accent);font-weight:700}
.b-last{padding-bottom:40px}.b-last .btn{margin-top:24px;border-radius:999px}
.b-help{margin-top:36px;border:2px solid var(--accent);border-radius:10px;padding:16px 18px;font-size:15px;line-height:1.5}
.b-help-l{color:var(--accent);text-transform:uppercase;letter-spacing:2px;font-size:12.5px;font-weight:700;margin-bottom:6px}
.b-help p{margin:0}.b-help a{color:var(--ink)}
@media(max-width:420px){.b-stats{grid-template-columns:1fr}.b-eq{gap:8px}.b-eq b{font-size:30px}.b-eq i{font-size:22px}.b-price{font-size:54px}.b-h{font-size:28px}.b-punch{font-size:24px}}
"""
