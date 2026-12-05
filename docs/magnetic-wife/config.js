/* ============================================================
   THE MAGNETIC WIFE (v2, desire-led): SITE SETTINGS
   Edit this file, then run: python3 mw/build.py
   ============================================================ */
window.MW = {
  /* Planned launch price shown on the early-access page (USD). */
  value: 27,

  /* Meta Pixel: the existing Magnetic Wife pixel, so the wives
     audience keeps building in one place. Leave empty to switch it off. */
  pixelId: "2606152179826950",

  /* Optional: a GoHighLevel inbound-webhook URL. If set, every sign-up is
     also POSTed there (email, wish, utm_content) so it lands in GHL.
     Sign-ups are always stored in PostHog either way. */
  ghlWebhook: ""
};
