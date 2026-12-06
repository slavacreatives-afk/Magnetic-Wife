(function(){
  var V = {
    h: ['The best <b class="ol ol-b">predator</b> protection costs nothing.', "It's called <b class='ol ol-you'>Dad</b>!", "15 minutes a week to become the one she tells first, before a stranger online does."],
    d: ['It arrives at 1:34am. Who does your <b class="ol ol-w">daughter</b> tell?', "Make sure the answer is <b class='ol ol-you'>you</b>.", "15 minutes a week to become the one she tells first, before a predator gets the chance."],
  };
  try { var ac = (new URLSearchParams(location.search).get("utm_content")||"").toLowerCase().replace(/^ad[-_ ]?/,"").charAt(0), v = V[ac], h1 = document.getElementById("hero-h1");
    if (v && h1){ h1.innerHTML = '<span class="lead-line">'+v[0]+'</span><br><span class="sub-line">'+v[1]+'</span>'; var l=document.getElementById("hero-lead"); if (l) l.innerHTML = v[2]; } } catch(e){}
  var C = window.NMD || {}, initiated = false, KEY = "nmd:checkout-started";
  function track(n, p){ if (typeof fbq === "function") fbq("track", n, p || {}); if (window.posthog && posthog.capture) posthog.capture(n, p || {});
    var x = C.xEvents || {}; if (typeof twq === "function") [].concat(x[n] || []).forEach(function(id){ if (id) twq("event", id, n === "Purchase" ? {value: (p || {}).value, currency: (p || {}).currency} : {}); }); }
  function params(){ return {content_name:"Protect Your Daughter Online", content_ids:"not-my-daughter", content_type:"product", value:C.value||67, currency:"USD", num_items:1}; }
  function withUtm(url){ try { var q = new URLSearchParams(location.search), u = new URL(url);
    ["utm_source","utm_medium","utm_campaign","utm_content","utm_term","fbclid"].forEach(function(k){ var v=q.get(k); if (v) u.searchParams.set(k,v); });
    return u.toString(); } catch(e){ return url; } }
  function startCheckout(src){
    if (initiated) return; initiated = true;
    try { localStorage.setItem(KEY, String(Date.now())); } catch(e){}
    var p = params(); p.checkout = src; track("InitiateCheckout", p);
  }
  /* Buy buttons scroll down to the checkout on this page. */
  document.querySelectorAll("a[data-buy]").forEach(function(a){
    a.addEventListener("click", function(){ if (window.posthog && posthog.capture) posthog.capture("ClickedBuy", params()); });
  });
  /* Links that open Whop's own checkout page (fallback, and Apple Pay or PayPal until this domain is verified). */
  document.querySelectorAll("a[data-checkout-link]").forEach(function(a){
    if (C.checkoutUrl) a.href = withUtm(C.checkoutUrl);
    a.addEventListener("click", function(){ if (C.checkoutUrl) startCheckout("whop-page"); });
  });
  /* Whop's checkout, embedded in the offer box. The fallback button stays until it has loaded. */
  (function(){
    var box = document.getElementById("whop-checkout"), fb = document.getElementById("checkout-fallback"), alt = document.getElementById("alt-pay");
    if (!box || !C.plan || typeof window.WhopElements !== "function") return;
    var q = new URLSearchParams(location.search);
    try {
      var co = window.WhopElements().checkout.create({
        plan: C.plan,
        metadata: {offer: "not-my-daughter", utm_content: q.get("utm_content") || "", utm_campaign: q.get("utm_campaign") || ""},
        returnUrl: location.origin + "/thank-you/",
        onComplete: function(c){
          if (!c || c.result !== "payment") return;
          try { localStorage.setItem(KEY, String(Date.now())); } catch(e){}
          location.href = "/thank-you/?status=succeeded";
        }
      });
      co.create("checkout", {
        onReady: function(){ box.classList.add("on"); if (fb) fb.hidden = true; if (alt && !C.applePayOnPage) alt.hidden = false; if (window.posthog && posthog.capture) posthog.capture("CheckoutLoaded", params()); },
        onError: function(e){ box.classList.remove("on"); if (fb) fb.hidden = false; if (alt) alt.hidden = true; if (window.posthog && posthog.capture) posthog.capture("CheckoutError", {message: e && e.message, code: e && e.code}); }
      }).mount(box);
      /* A tap inside the embedded checkout moves focus into its frame: count that as starting checkout. */
      window.addEventListener("blur", function(){ setTimeout(function(){ var a = document.activeElement; if (a && a.tagName === "IFRAME" && box.contains(a)) startCheckout("embedded"); }, 0); });
    } catch(e){}
  })();
  function once(el, name, cb){ if (!el || !("IntersectionObserver" in window)) return; var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if (e.isIntersecting){ cb(); io.disconnect(); } }); }, {threshold:0.3}); io.observe(el); }
  once(document.getElementById("numbers"), "v", function(){ track("ViewContent", params()); });
  once(document.getElementById("offer"), "o", function(){ if (window.posthog && posthog.capture) posthog.capture("ReachedOffer", params()); });
  var sticky = document.getElementById("sticky"), hero = document.getElementById("top"), offer = document.getElementById("offer");
  if (sticky && hero && "IntersectionObserver" in window){
    var heroOut = false, offerIn = false;
    function upd(){ sticky.classList.toggle("on", heroOut && !offerIn); }
    new IntersectionObserver(function(es){ heroOut = !es[0].isIntersecting; upd(); }).observe(hero);
    if (offer) new IntersectionObserver(function(es){ offerIn = es[0].isIntersecting; upd(); }).observe(offer);
  }
})();