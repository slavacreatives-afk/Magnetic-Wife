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

  /* X (Twitter) pixel for this offer, from X Ads Manager > Events manager.
     Leave empty to switch it off. */
  xPixelId: "rm49g",

  /* X event IDs (tw-rm49g-xxxxx) from Events manager, one per event.
     An empty one isn't sent to X. */
  xEvents: {
    PageView: "",
    InitiateCheckout: "tw-rm49g-rm4a2",
    Purchase: "tw-rm49g-rm49z"
  }
};
