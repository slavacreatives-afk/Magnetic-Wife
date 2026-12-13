"""Variant B of The Magnetic Wife: same offer and sign-up, laid out like the
Not My Daughter page (stats, mistakes, logic, system, math, offer box, FAQ).
Imported by mw/build.py when MW_VARIANT=b."""


def body(hero, cta, tail, base):
    C = cta
    return f"""
{hero}
  <div class="b-cta">{C()}</div>
  <div class="b-trust">Early access · 7 pieces · 3-Day Test Drive</div>
  <div class="b-cred">Built on published research from the Gottman Institute, Harvard, UC Berkeley, UCLA, Stony Brook and Northwestern</div>
</div></header>

<section class="b-sec"><div class="wrap">
  <h2 class="b-h">What the research says about <span>the spark</span></h2>
  <div class="b-stats">
    <div class="b-stat"><b>86%</b><p>of the time, couples who stayed married turned toward each other's small bids for connection. Couples who divorced: 33%.</p><cite>The Gottman Institute, six-year study of newlyweds</cite></div>
    <div class="b-stat"><b>26 of 32</b><p>couples: the woman carried more of the invisible work of running the home, anticipating needs and keeping track.</p><cite>Daminger, Harvard, 2019</cite></div>
    <div class="b-stat"><b>1,073</b><p>mothers studied: carrying most of the household load was linked to lower desire for their partner.</p><cite>Harris et al., Archives of Sexual Behavior, 2022</cite></div>
    <div class="b-stat"><b>21 min</b><p>of small exercises over a year stopped the usual decline in marital satisfaction in 120 couples.</p><cite>Finkel et al., Northwestern, 2013</cite></div>
  </div>
</div></section>

<section class="b-sec b-tried"><div class="wrap">
  <h2 class="b-h">What most wives <span>try</span></h2>
  <p class="b-sub">Each one makes sense. Each one adds to your load, and none of them gets him planning again.</p>
  <div class="b-fails">
    <div class="b-fail"><b>More date nights</b><p>Lovely evenings, but you're still the one booking the table and the sitter.</p><i>Result: one more thing on your list.</i></div>
    <div class="b-fail"><b>Having “the talk”</b><p>It starts as a wish and lands as a list of complaints. He gets defensive, you feel unheard.</p><i>Result: you both brace for the next one.</i></div>
    <div class="b-fail"><b>Dropping hints</b><p>They feel safe. Most men miss them completely.</p><i>Result: you feel invisible, he has no idea.</i></div>
    <div class="b-fail"><b>The “surrender” books</b><p>Some of it rings true, but the tone feels decades old and asks you to shrink.</p><i>Result: you close the book halfway.</i></div>
    <div class="b-fail"><b>Trying harder</b><p>More planning, more organizing, more reminding. More managing.</p><i>Result: the less room he has to step up.</i></div>
  </div>
  <p class="b-punch">All five ask you to do more.<br><span>This works the other way round: less managing, more receiving.</span></p>
</div></section>

<section class="b-sec b-soft"><div class="wrap">
  <h2 class="b-h">The <span>logic</span></h2>
  <ol class="b-steps">
    <li><strong>He didn't stop caring.</strong> Somewhere along the way, you started <span class="b-hl">running the marriage</span>: the plans, the reminders, the calendar.</li>
    <li><strong>Nobody feels romantic toward their project manager.</strong> Carrying most of the load is linked to <span class="b-hl">lower desire</span>, on both sides.</li>
    <li><strong>When you hand some of it back and receive what he does,</strong> he gets <span class="b-hl">room to lead and to court you</span> again.</li>
    <li><strong>Small daily moments beat grand gestures.</strong> Couples who last turn toward each other's small bids <span class="b-hl">86% of the time</span>.</li>
  </ol>
  <p class="b-punch">You don't need to try harder. <span>You need to manage less.</span></p>
</div></section>

<section class="b-sec"><div class="wrap">
  <h2 class="b-h">The <span>system</span></h2>
  <p class="b-sub">Three core pieces, four bonuses. One habit: about 10 minutes a day for 21 days.</p>
  <div class="b-items">
    <div class="b-item"><div class="b-num">01</div><div>
      <h3>The Magnetic Wife Blueprint <small>Core guide</small></h3>
      <p>Why the spark goes quiet, how Manager Mode creeps in, and the 3-step Receive Shift: Hand back, Light up, Ask and receive.</p></div></div>
    <div class="b-item"><div class="b-num">02</div><div>
      <h3>The 21-Day Receive Shift Kit <small>Printables</small></h3>
      <p>A 3-day Quick Start, then one move a day, each under 10 minutes, with the exact words for handing back, appreciating, asking and receiving.</p></div></div>
    <div class="b-item"><div class="b-num">03</div><div>
      <h3>The Receiving Journal <small>Printable</small></h3>
      <p>Two minutes a night: what he did, what you let yourself receive, and what you'd love next, plus a 21-day streak tracker.</p></div></div>
    <div class="b-item b-bonus"><div class="b-num">+4</div><div>
      <h3>Bonuses <small>Included</small></h3>
      <p>2-Minute Hard-Week Versions · Say-It-Instead Cards · the If-He-Doesn't-Notice Plan · 21 Daily Nudge Emails.</p></div></div>
  </div>
</div></section>

<section class="b-sec b-math"><div class="wrap">
  <h2 class="b-h">The <span>math</span></h2>
  <div class="b-eq">
    <div><b>10 min</b><span>a day</span></div><i>×</i>
    <div><b>21</b><span>days</span></div><i>=</i>
    <div><b>3.5 hrs</b><span>in total</span></div>
  </div>
  <p>$27 once works out to about <strong>$1.29 a day</strong> for the 21 days. Less than one dinner out. No subscription.</p>
</div></section>

<section class="b-sec" id="b-offer"><div class="wrap">
  <div class="b-box">
    <div class="b-kick">The Magnetic Wife · founding price</div>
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
  <h2 class="b-h">Straight <span>answers</span></h2>
  <details><summary>Is this manipulative?</summary><p>No. There are no tricks or secret phrases. It's about appreciating what's real, asking for what you want, and letting yourself receive it.</p></details>
  <details><summary>Isn't this just “surrender to your husband”?</summary><p>No. You keep your voice, your opinions and your career. You stop managing the parts he can own, and you ask for more of what you'd love.</p></details>
  <details><summary>Does he need to read or do anything?</summary><p>No. Every move is yours. Feeling appreciated makes people more appreciative and committed in return (Gordon et al., UC Berkeley, 2012).</p></details>
  <details><summary>How much time does it take?</summary><p>About 10 minutes a day for 21 days, plus two minutes with the journal at night. Hard day? Every move has a 2-minute version.</p></details>
  <details><summary>Why can't I buy it today?</summary><p>It launches in about 7 days. Leave your email and we'll send it on launch day at the $27 founding price. After launch week it goes to $37.</p></details>
</div></section>

<section class="b-sec b-last"><div class="wrap">
  <p class="b-punch">You can't nag him into romance.<br><span>You can make room for him to spoil you.</span></p>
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
