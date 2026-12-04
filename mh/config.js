/* ============================================================
   THE 21-DAY MORNING HANDOVER: SITE SETTINGS
   Edit this file, then run: python3 mh/build.py
   ============================================================ */
window.MH = {
  /* Planned launch price shown on the early-access page (USD). */
  value: 27,

  /* Meta Pixel for this offer only. Create a NEW pixel in Events Manager
     so this audience doesn't mix with the other offers, then paste its ID.
     Leave empty to switch the pixel off. */
  pixelId: "",

  /* Optional: a GoHighLevel inbound-webhook URL. If set, every sign-up is
     also POSTed there (email, routine, utm_content) so it lands in GHL.
     Sign-ups are always stored in PostHog either way. */
  ghlWebhook: ""
};
