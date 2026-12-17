"""Variant C of The Magnetic Wife: the story page rebuilt on the RMBC II structure
(lead, recognition, failed fixes, Manager Mode (UMP), the Receive Shift (UMS),
a free move to try, research, the product, value, offer, FAQ, close).
Same hero, checkout, images and tracking as variant B.
Build: MW_VARIANT=c MW_BASE=/magnetic-wife-c python3 mw/build.py
"""
import variant_b

HERO_PROMISE_B = '<p class="hero-promise c">He books the table, picks the gift and remembers every date. All you do is say yes.</p>'
HERO_PROMISE_C = ('<p class="hero-promise c">There&rsquo;s a reason the romance ended up on your to-do list. '
                  'Here&rsquo;s the 21-day way to hand it back, about 10 minutes a day, so he has room to plan, pursue and spoil you again.</p>')


def body(hero, cta, tail, base):
    b = variant_b.body(hero.replace(HERO_PROMISE_B, HERO_PROMISE_C), cta, tail, base)
    head = b[:b.index('<section class="b-story">')]
    offer_start = b.index('<section class="b-story b-close" id="offer">')
    offer = b[offer_start:]
    offer = offer.replace('class="b-seal b-seal-top"', 'class="b-seal b-seal-top" id="guarantee"', 1)
    # FAQ and final close go straight after the offer section.
    cut = offer.index('</div></section>') + len('</div></section>')
    offer = offer[:cut] + AFTER_OFFER + offer[cut:]

    def C(text="Get The Magnetic Wife: $27"):
        return f'<div class="c-cta b-r"><a class="btn" data-buy href="#checkout">{text}</a></div>'

    def pic(key, alt, line, dark=False):
        cls = "b-pic dark" if dark else "b-pic"
        return f'<figure class="{cls} b-r"><img src="{base}{variant_b.IMG[key]}" alt="{alt}" loading="lazy" decoding="async" width="720" height="900"><figcaption>{line}</figcaption></figure>'

    mid = f"""
<section class="b-story"><div class="wrap">
  <p class="c-k b-r">Here&rsquo;s what nobody tells you</p>
  <p class="b-big b-r">He didn&rsquo;t stop caring.<em class="b-2">Someone quietly took his job.</em></p>
  <p class="b-line b-r">That someone was you. Not because you did anything wrong. Because you&rsquo;re good at it, and somebody had to.</p>
  <p class="b-line b-r">There&rsquo;s a name for what happened, and a simple three-week way back. No hard talks. No &ldquo;surrender&rdquo;. Nothing he has to read.</p>
  <p class="b-line b-r">First, a memory.</p>
</div></section>

<section class="b-story"><div class="wrap">
  {pic("phone", "A phone on a cafe table with a message that says Thinking about you", "Remember when he did this<br><em>without being asked?</em>")}
  <p class="b-line b-r">The texts at lunch. The Friday he planned.</p>
  <p class="b-line b-r">The way he looked at you across the table, like you were the only one in the room.</p>
  <p class="b-big b-r">You didn&rsquo;t have to ask.<em class="b-2">You were simply chosen.</em></p>
</div></section>

<section class="b-story b-night"><div class="wrap">
  {pic("table", "A kitchen table late at night covered in a planner, lists and reminders", "And now<br><em>it&rsquo;s all you.</em>", dark=True)}
  <p class="b-line b-r">You love him. He loves you. But somewhere between the school runs and the shared calendar, the romance became one more thing you run.</p>
  <p class="c-k c-k-light b-r">Tick the ones that sound like your week</p>
  <ul class="c-check b-r" id="check">
    <li><label><input type="checkbox"><span>You booked the last date night. And the sitter.</span></label></li>
    <li><label><input type="checkbox"><span>You bought the gift for his mother&rsquo;s birthday.</span></label></li>
    <li><label><input type="checkbox"><span>You already know the anniversary is coming. He might not.</span></label></li>
    <li><label><input type="checkbox"><span>You&rsquo;ve said &ldquo;Did you remember to&hellip;?&rdquo; at least once this week.</span></label></li>
    <li><label><input type="checkbox"><span>You redid something he did &ldquo;the wrong way&rdquo;.</span></label></li>
    <li><label><input type="checkbox"><span>&ldquo;Where do you want to eat?&rdquo; &ldquo;I don&rsquo;t mind.&rdquo; So you pick. Again.</span></label></li>
  </ul>
  <p class="b-big b-r">Three or more?<em class="b-2">Then this was never about love.</em></p>
</div></section>

<section class="b-story"><div class="wrap">
  <p class="b-whisper b-r">&ldquo;I don&rsquo;t need a grand gesture.<br>I just want him to think of me<br>without being reminded.&rdquo;</p>
  <p class="c-k b-r">So you tried</p>
  <div class="c-tried">
    <div class="b-r"><b>The talk.</b><span>It came out as a list of what&rsquo;s missing. He went quiet or defensive, and you felt more alone than before.</span></div>
    <div class="b-r"><b>The hints.</b><span>He missed every one. Then you felt silly for hinting.</span></div>
    <div class="b-r"><b>Planning it yourself.</b><span>Date night happened. You were still the organizer, so it still didn&rsquo;t feel like being chosen.</span></div>
    <div class="b-r"><b>The books.</b><span>Some told you to &ldquo;surrender&rdquo;. Others sold you tricks to &ldquo;make him obsessed&rdquo;. Neither felt like you.</span></div>
  </div>
  <p class="b-line b-r">Each of these asks you to do <em>more</em>. That&rsquo;s why they don&rsquo;t stick. The real cause is something you&rsquo;re already doing too much of.</p>
</div></section>

<section class="b-story b-blush" id="how"><div class="wrap">
  <p class="c-k b-r">The real reason</p>
  <p class="b-big b-r">It has a name:<em class="b-2">Manager Mode.</em></p>
  <p class="b-line b-r">Early on, there was room for him to give. To plan the evening, pick the place, surprise you. Every time he did, he got to feel like the man who makes you happy.</p>
  <p class="b-line b-r">Then life got full. Someone had to run the house, the calendar, the kids. You stepped up, because you&rsquo;re capable and you care.</p>
  <p class="b-line b-r">But every plan you make is one less opening for him. Every reminder turns his gesture into a task. Slowly, he stops reaching. Not because he doesn&rsquo;t love you. Because the job is already done.</p>
  <div class="c-proof b-r"><b>You&rsquo;re far from alone.</b> Harvard sociologist Allison Daminger interviewed couples about the invisible work of running a home: anticipating, planning, keeping track. In 26 of the 32 different-sex couples, the woman did more of it.<small>Daminger, American Sociological Review, 2019</small></div>
  <p class="b-big b-r">He isn&rsquo;t unwilling.<em class="b-2">He&rsquo;s out of a job.</em></p>
  <p class="b-line b-r">And it&rsquo;s hard to feel desired while you&rsquo;re the one holding the clipboard.</p>
</div></section>

<section class="b-story"><div class="wrap">
  <p class="c-k b-r">The way back</p>
  <p class="b-big b-r">You don&rsquo;t need to do more.<em class="b-2">You need to hand back the openings.</em></p>
  <p class="b-line b-r">We call it <b>the Receive Shift</b>: three weeks, one small move a day, about 10 minutes. You give him back room to give, and you let yourself receive it.</p>
  <ol class="c-steps">
    <li class="b-r"><span>Week 1</span><b>Hand Back</b>Give back one thing he can own, with no instructions attached. The first time you don&rsquo;t step in, you&rsquo;ll feel lighter.</li>
    <li class="b-r"><span>Week 2</span><b>Light Up</b>Notice what he does, out loud, with no &ldquo;but&rdquo;. Turn toward his small moments. Appreciation is catching: in a UC Berkeley study, people who felt appreciated by their partner appreciated them more in return, and appreciative partners were more responsive to each other&rsquo;s needs.</li>
    <li class="b-r"><span>Week 3</span><b>Ask and Receive</b>Ask for the feeling, not the logistics: &ldquo;Surprise me&rdquo;, not &ldquo;Book the Italian place at 7&rdquo;. Then let him deliver, even if it isn&rsquo;t what you&rsquo;d have picked.</li>
  </ol>
  <div class="c-grid b-r">
    <div class="c-grid-h"><span>Manager Mode</span><span>After the Shift</span></div>
    <div><span>&ldquo;Did you remember to book it?&rdquo;</span><span>&ldquo;I&rsquo;d love it if you surprised me.&rdquo;</span></div>
    <div><span>Planning Friday</span><span>Being taken out on Friday</span></div>
    <div><span>Redoing it your way</span><span>Thanking him for doing it his way</span></div>
    <div><span>Hinting</span><span>Asking with desire</span></div>
    <div><span>Carrying it all</span><span>Being carried, a little</span></div>
  </div>
  {C()}
</div></section>

<section class="b-story b-night" id="try"><div class="wrap">
  <p class="c-k c-k-light b-r">Don&rsquo;t take our word for it. Try one move this week, free.</p>
  <div class="c-sample b-r">
    <div class="c-sample-k">Sample move · Day 15</div>
    <p class="c-sample-t">&ldquo;Surprise me.&rdquo;</p>
    <p><b>1. Say this:</b> &ldquo;I&rsquo;d love it if you took me out on Friday. You pick the place. Surprise me.&rdquo; Then change the subject. Don&rsquo;t offer options.</p>
    <p class="c-why"><b>Why it works:</b> you&rsquo;ve asked for the feeling, not the logistics. Picking the place becomes his gift to you, not your task.</p>
    <p class="c-lock"><b>2. If he says &ldquo;Just tell me where&rdquo;</b> The exact line that keeps it his, without a standoff. <i>In the guide</i></p>
    <p class="c-lock"><b>3. When Friday comes</b> How to receive it, even if the place isn&rsquo;t what you&rsquo;d have picked. <i>In the guide</i></p>
  </div>
  <p class="b-line b-r">That&rsquo;s 1 day of 21. The others cover handing back the plans, the weekend he runs, the compliment you used to deflect, what to say when he gets it &ldquo;wrong&rdquo;, and the evening you stop being the one who remembers.</p>
</div></section>

<section class="b-story" id="research"><div class="wrap">
  <p class="c-k b-r">Why small moves work</p>
  <p class="b-big b-r">It isn&rsquo;t the grand gestures.<em class="b-2">It&rsquo;s the small moments.</em></p>
  <div class="c-cards">
    <div class="b-r"><b>86% vs 33%</b><span>John Gottman followed newlyweds for six years. Couples who stayed married had turned toward each other&rsquo;s small bids for connection 86% of the time. Couples who divorced: 33%.</span><small>The Gottman Institute, newlywed study</small></div>
    <div class="b-r"><b>Appreciation is catching</b><span>Feeling appreciated made people more appreciative of their partner, and appreciative partners were more responsive and more committed.</span><small>Gordon et al., UC Berkeley, 2012</small></div>
    <div class="b-r"><b>New beats routine</b><span>Couples who did something new and exciting together reported higher relationship quality than couples who did something routine.</span><small>Aron et al., Stony Brook, 2000</small></div>
    <div class="b-r"><b>Small and regular counts</b><span>In a two-year study of 120 couples, a writing exercise taking about 21 minutes a year stopped the usual decline in marital satisfaction.</span><small>Finkel et al., Northwestern, 2013</small></div>
  </div>
  <p class="c-note b-r">These studies didn&rsquo;t test The Magnetic Wife. They&rsquo;re the reason each move is built the way it is.</p>
</div></section>

<section class="b-story b-blush" id="inside"><div class="wrap">
  <p class="c-k b-r">Here&rsquo;s everything you get</p>
  <figure class="c-mock b-r"><img src="{base}/img/mockup-v2-660.webp" width="660" height="480" loading="lazy" decoding="async" alt="The Magnetic Wife guide, daily cards and journal"></figure>
  <ul class="c-stack">
    <li class="b-r"><span>01</span><div><b>The Magnetic Wife Blueprint</b>Why the spark goes quiet, how Manager Mode creeps in, and the Receive Shift step by step.<i>Solves: not knowing what went wrong or where to start.</i></div></li>
    <li class="b-r"><span>02</span><div><b>The 21-Day Receive Shift Kit</b>Starts with a 3-day Quick Start, then one small move a day, each under 10 minutes, with the exact words for handing back, appreciating, asking and receiving.<i>Solves: &ldquo;I know what to do, but not what to say.&rdquo;</i></div></li>
    <li class="b-r"><span>03</span><div><b>The Receiving Journal</b>Two minutes each night: what he did, what you let yourself receive, what you&rsquo;d love next, plus a 21-day streak tracker.<i>Solves: missing the change while it&rsquo;s happening.</i></div></li>
    <li class="b-r"><span>+</span><div><b>Bonus: 2-Minute Hard-Week Versions</b>A two-minute version of every daily move, for nights when you have nothing left.<i>Solves: &ldquo;I don&rsquo;t have the energy this week.&rdquo;</i></div></li>
    <li class="b-r"><span>+</span><div><b>Bonus: Say-It-Instead Cards</b>30 everyday swaps, like &ldquo;Did you remember to&hellip;?&rdquo; becoming &ldquo;I&rsquo;d love it if&hellip;&rdquo;.<i>Solves: finding the right words in the moment.</i></div></li>
    <li class="b-r"><span>+</span><div><b>Bonus: The If-He-Doesn&rsquo;t-Notice Plan</b>What to adjust in week two if nothing seems to change, and the signs of progress most wives miss.<i>Solves: the fear that it won&rsquo;t work for you.</i></div></li>
    <li class="b-r"><span>+</span><div><b>Bonus: 21 Daily Nudge Emails</b>One short email each morning with that day&rsquo;s move.<i>Solves: starting strong and forgetting by day 4.</i></div></li>
  </ul>
  <!-- [PLACEHOLDER: real buyer testimonials go here once they arrive. Never invented ones.] -->
</div></section>

<section class="b-story"><div class="wrap">
  {pic("roses", "Roses on a kitchen counter with a card that says Just because", "What three weeks<br><em>can look like.</em>")}
  <div class="b-days">
    <p class="b-r"><span>Day 3</span>He offers to handle Saturday. You let him. You feel lighter than you have in months.</p>
    <p class="b-r"><span>Day 9</span>A text in the middle of the afternoon: &ldquo;Thinking about you.&rdquo; You read it twice.</p>
    <p class="b-r"><span>Day 15</span>&ldquo;Don&rsquo;t plan anything Friday.&rdquo; You don&rsquo;t. You spend the week wondering where he&rsquo;s taking you.</p>
    <p class="b-r"><span>Day 21</span>He remembers something you mentioned once, weeks ago. You never reminded him.<br><em>You just said yes.</em></p>
  </div>
  <p class="c-note b-r">Every marriage moves at its own pace. These are examples of the moments the moves make room for, not promises about your husband.</p>
</div></section>

<section class="b-story b-blush"><div class="wrap">
  <p class="c-k b-r">What else would it cost?</p>
  <div class="c-value b-r">
    <div><span>One couples counseling session</span><b>often $100&ndash;250</b></div>
    <div><span>One dinner out for two</span><b>more than $27</b></div>
    <div><span>Another year of planning your own romance</span><b>you know the cost</b></div>
    <div class="c-value-us"><span>The Magnetic Wife, all 7 pieces</span><b>$27 once</b></div>
  </div>
  <p class="b-line b-r">That&rsquo;s about $1.29 a day for the 21 days. Less than the coffee you&rsquo;d buy yourself, because he forgot.</p>
  <div class="c-not b-r">
    <b>What this is not</b>
    <span>Not submission. You keep your voice and your opinions.</span>
    <span>Not manipulation. No tricks, no games, nothing hidden from him.</span>
    <span>Not about changing him. It changes the room he has to show up.</span>
    <span>Not for a marriage in crisis or an unsafe one. If you feel unsafe, please reach out to the hotline below.</span>
  </div>
</div></section>
"""
    return head + mid + offer


AFTER_OFFER = """

<section class="b-story" id="obstacles"><div class="wrap">
  <p class="c-k b-r">Questions wives ask</p>
  <div class="c-faq">
    <details class="b-r"><summary>Is this manipulation?</summary><p>No. Nothing is hidden and nothing is a trick. You stop doing some of what you shouldn&rsquo;t have to do alone, you say what you appreciate, and you ask for what you&rsquo;d love. He could read every page and it would still work.</p></details>
    <details class="b-r"><summary>Is this about being a submissive wife?</summary><p>No. You keep your voice, your opinions and your say. The Receive Shift is about putting down the clipboard, not about shrinking.</p></details>
    <details class="b-r"><summary>What if he doesn&rsquo;t notice?</summary><p>Some husbands take a little longer. That&rsquo;s why the If-He-Doesn&rsquo;t-Notice Plan is included: what to adjust in week two and the early signs most wives miss. And if it&rsquo;s still not for you, the 30-day promise covers you.</p></details>
    <details class="b-r"><summary>I have no time. Is this one more thing?</summary><p>Most moves take something <em>off</em> your plate. Each one is about 10 minutes, and every day has a 2-minute version for the hard weeks.</p></details>
    <details class="b-r"><summary>Does he need to know or read anything?</summary><p>No. It&rsquo;s just for you. It arrives in your inbox and he never has to see it.</p></details>
    <details class="b-r"><summary>Is it too late for us?</summary><p>If there&rsquo;s still love there, it isn&rsquo;t. This is made for marriages that are fine but feel like roommates. It isn&rsquo;t therapy, and it isn&rsquo;t for a marriage in crisis.</p></details>
    <details class="b-r"><summary>How do I get it?</summary><p>Straight after payment, Whop emails you a link to all 7 pieces as downloads, and the daily nudge emails start. One payment of $27, no subscription.</p></details>
    <details class="b-r"><summary>What if it&rsquo;s not for me?</summary><p>Try it for 30 days. If it&rsquo;s not for you, reply to your receipt email and get every cent back. No questions, no forms, and you keep everything.</p></details>
  </div>
</div></section>

<section class="b-story b-close" id="price"><div class="wrap">
  <p class="b-big b-r">You have two choices tonight.</p>
  <p class="b-line b-r">Keep running the romance, and hope he notices someday.</p>
  <p class="b-line b-r">Or hand a little back, starting tonight, and find out what he does with the room.</p>
  <div class="c-cta b-r"><a class="btn" data-buy href="#checkout">Start Day 1 tonight: $27</a></div>
  <p class="c-ps b-r"><b>P.S.</b> You don&rsquo;t need a grand gesture. You need him to think of you without being reminded. That starts with one small thing you stop doing, and one you let yourself receive. It&rsquo;s all in the guide, and it&rsquo;s covered by the 30-day promise.</p>
</div></section>
"""


CSS = """
.c-k{font-family:var(--sans);font-size:12.5px;letter-spacing:3px;text-transform:uppercase;font-weight:700;color:var(--accent);margin:0 0 14px}
.c-k-light{color:#F4C5A5;margin-top:26px}
.c-cta{max-width:560px;margin:30px auto 0}.c-cta .btn{border-radius:999px;box-shadow:0 12px 26px rgba(212,85,63,.35);display:block;width:100%;letter-spacing:1.6px;text-wrap:balance}
.c-check{list-style:none;padding:0;margin:0 auto;max-width:30em;text-align:left}
.c-check li{border-top:1px solid rgba(241,230,216,.18)}
.c-check label{font-weight:500;display:flex;gap:14px;align-items:flex-start;padding:14px 4px;cursor:pointer;color:#F1E6D8;font-size:clamp(16.5px,4.4vw,19px);line-height:1.4}
.c-check input{appearance:none;-webkit-appearance:none;flex:0 0 24px;width:24px;height:24px;margin:2px 0 0;border:2px solid #F4C5A5;border-radius:6px;display:grid;place-content:center;cursor:pointer}
.c-check input:checked{background:var(--accent);border-color:var(--accent)}
.c-check input:checked:after{content:"✓";color:#fff;font-size:15px;font-weight:700}
.c-tried{display:grid;gap:14px;max-width:34em;margin:0 auto 26px;text-align:left}
.c-tried div{background:#fff;border-radius:14px;padding:16px 18px;box-shadow:0 10px 26px rgba(56,41,35,.08)}
.c-tried b{display:block;font-family:var(--serif);font-size:20px;color:var(--ink);margin-bottom:4px}
.c-tried span{font-size:16px;line-height:1.5;color:#4d3b33}
.c-proof{background:#fff;border-left:4px solid var(--gold);border-radius:10px;padding:16px 18px;margin:8px auto 6px;max-width:34em;text-align:left;font-size:16px;line-height:1.55;color:#4d3b33}
.c-proof b{color:var(--ink)}.c-proof small,.c-cards small{display:block;margin-top:8px;font-size:12.5px;color:var(--mute);letter-spacing:.3px}
.c-steps{list-style:none;padding:0;margin:26px auto;max-width:34em;text-align:left;display:grid;gap:14px}
.c-steps li{background:#FFF8ED;border:1px solid var(--line);border-radius:16px;padding:18px;font-size:16px;line-height:1.55;color:#4d3b33}
.c-steps span{display:block;font-size:12px;letter-spacing:3px;text-transform:uppercase;font-weight:700;color:var(--accent)}
.c-steps b{display:block;font-family:var(--serif);font-size:24px;color:var(--ink);margin:2px 0 6px}
.c-grid{max-width:34em;margin:10px auto 0;border-radius:16px;overflow:hidden;box-shadow:0 14px 34px rgba(56,41,35,.10);text-align:left;background:#fff}
.c-grid div{display:grid;grid-template-columns:1fr 1fr}
.c-grid div span{padding:12px 14px;font-size:15px;line-height:1.4;border-top:1px solid var(--line)}
.c-grid div span:first-child{color:var(--mute);text-decoration:line-through;text-decoration-color:rgba(212,85,63,.5)}
.c-grid div span:last-child{color:var(--ink);font-weight:600;background:#FFF8ED}
.c-grid .c-grid-h span{border-top:0;font-size:12px;letter-spacing:2px;text-transform:uppercase;font-weight:700;text-decoration:none!important;background:var(--ink)!important;color:#F4C5A5!important}
.c-sample{background:#FFF8ED;color:var(--ink);border-radius:18px;padding:22px 20px;max-width:34em;margin:0 auto 24px;text-align:left;font-size:16px;line-height:1.55}
.c-sample-k{font-size:12px;letter-spacing:3px;text-transform:uppercase;font-weight:700;color:var(--accent)}
.c-sample-t{font-family:var(--serif);font-style:italic;font-weight:800;font-size:34px;margin:6px 0 12px}
.c-why{background:#F6E3D6;border-radius:10px;padding:12px 14px}
.c-lock{opacity:.55;border-top:1px dashed var(--line);padding-top:10px}.c-lock i{display:block;font-size:13px;color:var(--accent);font-style:normal;font-weight:700}
.c-cards{display:grid;gap:14px;max-width:34em;margin:0 auto;text-align:left}
.c-cards div{background:#fff;border-radius:14px;padding:18px;box-shadow:0 10px 26px rgba(56,41,35,.08);font-size:16px;line-height:1.5;color:#4d3b33}
.c-cards b{display:block;font-family:var(--serif);font-size:24px;color:var(--accent);margin-bottom:4px}
.c-note{font-size:14px;color:var(--mute);font-style:italic;max-width:32em;margin:18px auto 0}
.c-mock{margin:0 auto 22px;max-width:520px}.c-mock img{width:100%;height:auto;display:block;border-radius:14px}
.c-stack{list-style:none;padding:0;margin:0 auto;max-width:34em;text-align:left;display:grid;gap:12px}
.c-stack li{display:flex;gap:14px;background:#fff;border-radius:14px;padding:16px;box-shadow:0 8px 22px rgba(56,41,35,.07);font-size:15.5px;line-height:1.5;color:#4d3b33}
.c-stack li>span{flex:0 0 34px;height:34px;border-radius:50%;background:var(--ink);color:#F4C5A5;display:grid;place-content:center;font-weight:700;font-size:14px}
.c-stack b{display:block;font-family:var(--serif);font-size:19px;color:var(--ink);margin-bottom:2px}
.c-stack i{display:block;margin-top:6px;font-style:normal;font-size:14px;color:var(--accent);font-weight:600}
.c-value{max-width:34em;margin:0 auto 18px;background:#fff;border-radius:16px;overflow:hidden;box-shadow:0 14px 34px rgba(56,41,35,.10);text-align:left}
.c-value div{display:flex;justify-content:space-between;gap:12px;padding:14px 16px;border-top:1px solid var(--line);font-size:15.5px;color:#4d3b33}
.c-value div:first-child{border-top:0}.c-value b{color:var(--ink);white-space:nowrap}
.c-value .c-value-us{background:var(--ink);color:#F1E6D8}.c-value .c-value-us b{color:#F4C5A5;font-family:var(--serif);font-size:20px}
.c-not{max-width:34em;margin:26px auto 0;text-align:left;border:2px dashed var(--gold);border-radius:14px;padding:16px 18px;display:grid;gap:8px;font-size:15.5px;line-height:1.45;color:#4d3b33}
.c-not b{font-family:var(--serif);font-size:20px;color:var(--ink)}
.c-faq{max-width:34em;margin:0 auto;text-align:left}
.c-faq details{border-top:1px solid var(--line);padding:4px 0}
.c-faq summary{cursor:pointer;list-style:none;padding:14px 30px 14px 0;position:relative;font-family:var(--serif);font-weight:800;font-size:19px;color:var(--ink)}
.c-faq summary::-webkit-details-marker{display:none}
.c-faq summary:after{content:"+";position:absolute;right:4px;top:12px;font-size:24px;color:var(--accent);font-family:var(--sans)}
.c-faq details[open] summary:after{content:"–"}
.c-faq p{margin:0 0 14px;font-size:16px;line-height:1.55;color:#4d3b33}
.c-ps{font-family:var(--serif);font-size:17px;line-height:1.55;color:#4d3b33;max-width:32em;margin:28px auto 0;text-align:left}
"""
