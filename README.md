# happyspousehappyhouse.love

The site now serves **Protect Your Daughter Online: The Father's Playbook** ($27).

- Source: `nmd/build.py` (page copy, styles, tracking) and `nmd/config.js` (Whop checkout link, price, Meta pixel)
- Build: `python3 nmd/build.py` writes the site to `docs/`, which GitHub Pages serves
- Analytics: PostHog (events tagged `offer: not-my-daughter`)

## The Magnetic Wife (archived)

The previous offer's source is in `archive/magnetic-wife/`. The last live version is kept on the `magnetic-wife-archive` branch. To restore it, check out `docs/` from that branch.
