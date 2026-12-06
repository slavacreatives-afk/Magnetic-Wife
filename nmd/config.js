/* ============================================================
   NOT MY DAUGHTER: SITE SETTINGS
   Edit this file for checkout and tracking changes, then rebuild.
   ============================================================ */
window.NMD = {
  /* Whop price (variant) the embedded checkout sells: $67, tax included.
     To change the price, change plan, checkoutUrl and value together, and the $ amounts in build.py. */
  plan: "plan_X9jrUkuZhgkbR",

  /* Whop's own checkout page for the same price. Used if the embed fails to load,
     and for Apple Pay or PayPal until this domain is verified for Apple Pay. */
  checkoutUrl: "https://whop.com/checkout/plan_X9jrUkuZhgkbR/",

  /* Set to true once happyspousehappyhouse.love is verified for Apple Pay in Whop:
     hides the "Pay on Whop's page" link under the embedded checkout. */
  applePayOnPage: true,

  /* Price used for tracking events (USD). */
  value: 67,

  /* Meta Pixel for this offer. Use a separate pixel from The Magnetic Wife
     so the two audiences don't mix. Leave empty to switch the pixel off. */
  pixelId: "1771040215025448",

  /* X (Twitter) pixels for this offer, from X Ads Manager > Events manager.
     One per ad account: rm49g = Parentingcompass. Add Farahaconsulting's next to it.
     Empty list switches X tracking off. */
  xPixelIds: ["rm49g"],

  /* X event IDs (tw-<pixel>-xxxxx), one per pixel for each event.
     Add Farahaconsulting's IDs into the same lists. Empty lists aren't sent. */
  xEvents: {
    PageView: [],
    InitiateCheckout: ["tw-rm49g-rm4a2"],
    Purchase: ["tw-rm49g-rm49z"]
  }
};
