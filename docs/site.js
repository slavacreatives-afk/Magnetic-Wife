(function(){
  var V = {
    h: ['The best protection from <b class="ol ol-b">predators</b> costs nothing.', "It's called Dad. Here's how to use it.", "15 minutes a week to become the one she tells first, before a stranger online does."],
    d: ['A stranger messages your <b class="ol ol-w">daughter</b> at 1:34am.', "Who does she tell? Make sure it's you.", "15 minutes a week to become the one she tells first, before a predator gets the chance."],
    i: ['Try the 10-second rule with your <b class="ol ol-w">daughter</b> tonight.', "Then 15 minutes a week, so she tells you first.", "The full system: 52 rituals, the words for every hard talk, and a journal she writes back in."]
  };
  try { var ac = (new URLSearchParams(location.search).get("utm_content")||"").toLowerCase().replace(/^ad[-_ ]?/,"").charAt(0), v = V[ac], h1 = document.getElementById("hero-h1");
    if (v && h1){ h1.innerHTML = '<span class="lead-line">'+v[0]+'</span><br><span class="sub-line">'+v[1]+'</span>'; var l=document.getElementById("hero-lead"); if (l) l.innerHTML = v[2]; } } catch(e){}
  var C = window.NMD || {}, initiated = false, KEY = "nmd:checkout-started";
  function track(n, p){ if (typeof fbq === "function") fbq("track", n, p || {}); if (window.posthog && posthog.capture) posthog.capture(n, p || {}); }
  function params(){ return {content_name:"Protect Your Daughter Online", content_ids:"not-my-daughter", content_type:"product", value:C.value||37, currency:"USD", num_items:1}; }
  function withUtm(url){ try { var q = new URLSearchParams(location.search), u = new URL(url);
    ["utm_source","utm_medium","utm_campaign","utm_content","utm_term","fbclid"].forEach(function(k){ var v=q.get(k); if (v) u.searchParams.set(k,v); });
    return u.toString(); } catch(e){ return url; } }
  document.querySelectorAll("a[data-buy]").forEach(function(a){
    if (C.checkoutUrl) a.href = withUtm(C.checkoutUrl);
    a.addEventListener("click", function(){
      if (!C.checkoutUrl || initiated) return; initiated = true;
      try { localStorage.setItem(KEY, String(Date.now())); } catch(e){}
      track("InitiateCheckout", params());
    });
  });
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