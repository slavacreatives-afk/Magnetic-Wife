# happyspousehappyhouse.love

The site now serves **Protect Your Daughter Online: The Father's Playbook** ($67 one time, tax included).

Checkout is Whop's Checkout element embedded in the offer box (`#whop-checkout`), with a link to Whop's own checkout page as the fallback.

- Source: `nmd/build.py` (page copy, styles, tracking) and `nmd/config.js` (Whop checkout link, price, Meta pixel)
- Build: `python3 nmd/build.py` writes the site to `docs/`, which GitHub Pages serves
- Analytics: PostHog (events tagged `offer: not-my-daughter`)

## The Magnetic Wife (archived)

The previous offer's source is in `archive/magnetic-wife/`. The last live version is kept on the `magnetic-wife-archive` branch. To restore it, check out `docs/` from that branch.

## The 21-Day Morning Handover (smoke test)

Early-access page for the Parenting Compass morning-routine offer, live at `/mornings/`.

- Source: `mh/build.py` (copy, styles, tracking) and `mh/config.js` (Meta pixel, optional GoHighLevel webhook)
- Build: `python3 mh/build.py` writes to `docs/mornings/`
- Analytics: PostHog events tagged `offer: morning-handover` (ViewContent, ClickedEarlyAccess, Lead). Sign-up emails are stored as PostHog persons.
- Ads link with `?utm_content=a|b|c`; the page swaps its headline to match.
- To move it to its own subdomain: set `BASE=""`, `OUT` to the new repo's `docs/` and `DOMAIN` in `mh/build.py`.

## The Magnetic Wife v2 (desire-led smoke test)

Early-access page for the desire-led relaunch of The Magnetic Wife, live at `/magnetic-wife/`.

- Source: `mw/build.py` (copy, styles, tracking) and `mw/config.js` (Meta pixel, optional GoHighLevel webhook)
- Build: `python3 mw/build.py` writes to `docs/magnetic-wife/`
- Analytics: PostHog events tagged `offer: magnetic-wife-v2` (ViewContent, ClickedEarlyAccess, ReachedMechanism, Lead). Sign-ups are stored as PostHog persons with `top_wish` and `signup_angle`.
- Ads link with `?utm_content=a` (His Favorite Person) or `?utm_content=b` (Do less, be cherished more); the page swaps its headline to match.

## Apple Pay

`docs/.well-known/apple-developer-merchantid-domain-association` is Whop's Apple Pay domain file (copied unchanged from whop.com). Keep it: Apple checks it to show Apple Pay in the embedded checkout. The build scripts don't touch it.

## The Magnetic Wife, variant B (Not My Daughter layout)

Same offer, sign-up and hero as `/magnetic-wife/`, laid out like the Not My Daughter page (stats, mistakes, logic, system, math, offer box, FAQ). Live at `/magnetic-wife-b/`.

- Source: `mw/variant_b.py` (body and styles), hooked into `mw/build.py`
- Build: `MW_VARIANT=b MW_BASE=/magnetic-wife-b python3 mw/build.py`
- Analytics: same PostHog events, plus `page_variant: b`

**Update (Dec 14):** the story-led variant B is now the main page at `/magnetic-wife/` (and still at `/magnetic-wife-b/`). `python3 mw/build.py` builds B by default. The previous layout is kept at `/magnetic-wife-a/`; rebuild it with `MW_VARIANT=a MW_BASE=/magnetic-wife-a python3 mw/build.py`.

**Checkout (Dec 14):** the story page sells The Magnetic Wife at $27 with Whop's embedded checkout (plan `plan_WF1A3HvacAifX`, set in `mw/config.js`), with Apple Pay and Google Pay. After payment buyers land on `/magnetic-wife/thank-you/`, which sends the Purchase event to Meta and PostHog.

## The Magnetic Wife, variant C (RMBC II structure)

The story page rebuilt on the RMBC II sales structure: lead, recognition checklist, what she's tried, Manager Mode (the cause), the Receive Shift (the fix), a free Day 15 move to try, research, the 7 pieces, value, offer, FAQ and close. Same hero, images, Whop checkout and promise as `/magnetic-wife/`. Live at `/magnetic-wife-c/` once pushed.

- Source: `mw/variant_c.py`, hooked into `mw/build.py`
- Build: `MW_VARIANT=c MW_BASE=/magnetic-wife-c python3 mw/build.py`
- Analytics: same PostHog events plus `page_variant: c` (ReachedMechanism, ReachedResearch, ReachedObjections, ReachedGuarantee, ReachedFinalOffer fire on this page)
- Pins: `mw/ads/make_pins_c.py` renders `mw/ads/pins/C1_wife_he_spoils.png` and `C2_surprise_me.png` (1000x1500). Link with `utm_content=c1` / `c2`.

**Update (Dec 17):** variant C is now the main page at `/magnetic-wife/` (and still at `/magnetic-wife-c/`). `python3 mw/build.py` builds C by default. The story page (B) stays at `/magnetic-wife-b/`; rebuild it with `MW_VARIANT=b MW_BASE=/magnetic-wife-b python3 mw/build.py`.
