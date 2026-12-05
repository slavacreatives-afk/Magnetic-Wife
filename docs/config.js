/* ============================================================
   NOT MY DAUGHTER: SITE SETTINGS
   Edit this file for checkout and tracking changes, then rebuild.
   ============================================================ */
window.NMD = {
  /* Whop price (variant) the embedded checkout sells. Price test from Dec 5 2026:
       $37 test price: plan_y7EUS8qc198SV
       $67 price:      plan_X9jrUkuZhgkbR
     To switch back, change plan, checkoutUrl and value together, and the $ amounts in build.py. */
  plan: "plan_y7EUS8qc198SV",

  /* Whop's own checkout page for the same price. Used if the embed fails to load,
     and for Apple Pay or PayPal until this domain is verified for Apple Pay. */
  checkoutUrl: "https://whop.com/checkout/plan_y7EUS8qc198SV/",

  /* Set to true once happyspousehappyhouse.love is verified for Apple Pay in Whop:
     hides the "Pay on Whop's page" link under the embedded checkout. */
  applePayOnPage: false,

  /* Price used for tracking events (USD). */
  value: 37,

  /* Meta Pixel for this offer. Use a separate pixel from The Magnetic Wife
     so the two audiences don't mix. Leave empty to switch the pixel off. */
  pixelId: "1771040215025448"
};
