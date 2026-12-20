/* ============================================================
   THE 21-DAY MORNING & CHORE OWNERSHIP PLAYBOOK: SITE SETTINGS
   Edit this file, then run: python3 mh/sales.py
   ============================================================ */
window.MH = {
  /* Price used for tracking events (USD). */
  value: 27,

  /* Whop price (plan) the embedded checkout sells: $27 one-off.
     Leave empty until the product exists; the checkout then shows "opens soon". */
  plan: "plan_OOD1fKLEEKfkb",

  /* Whop's own checkout page for the same plan, used if the embedded checkout fails to load. */
  checkoutUrl: "https://whop.com/checkout/plan_OOD1fKLEEKfkb/",

  /* Meta Pixel for this offer. Leave empty to switch it off. */
  pixelId: "",

  /* Optional GoHighLevel inbound-webhook URL (used by the old early-access page). */
  ghlWebhook: ""
};
