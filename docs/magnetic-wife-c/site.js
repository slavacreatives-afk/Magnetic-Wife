(function(){
  var V = {
    a: ['Be The Wife He <em><span class="ul">Can&rsquo;t</span> <span class="ul ul2">Stop Spoiling</span></em>', null],
    b: ['Stop running the marriage. <em>Start being romanced.</em>', "Your first shift in 3 days, the full change in 21. Step out of &ldquo;Manager Mode&rdquo; in about 10 minutes a day, so he plans, pursues and shows up. No hard talks, no &ldquo;surrender&rdquo;, and nothing he has to read."]
  };
  var q = new URLSearchParams(location.search), ac = (q.get("utm_content")||"").toLowerCase().replace(/^ad[-_ ]?/,"").charAt(0);
  try { var v = V[ac], h1 = document.getElementById("hero-h1");
    if (v && h1){ h1.innerHTML = v[0]; if (v[1]){ var l = document.getElementById("hero-lead"); if (l) l.innerHTML = v[1]; } } } catch(e){}
  var C = window.MW || {}, P = {content_name:"The Magnetic Wife", content_ids:"magnetic-wife-v2", content_type:"product", value:C.value||27, currency:"USD"};
  function track(n, p, custom){ if (typeof fbq === "function") fbq(custom ? "trackCustom" : "track", n, p || {}); if (window.posthog && posthog.capture) posthog.capture(n, p || {}); }
  function once(el, cb){ if (!el) return; if (!("IntersectionObserver" in window)) { cb(); return; } var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if (e.isIntersecting){ cb(); io.disconnect(); } }); }, {threshold:0.3}); io.observe(el); }
  function ph(n){ return function(){ if (window.posthog && posthog.capture) posthog.capture(n, P); }; }
  once(document.getElementById("inside"), function(){ track("ViewContent", P); });
  once(document.getElementById("how"), ph("ReachedMechanism"));
  once(document.getElementById("research"), ph("ReachedResearch"));
  once(document.getElementById("obstacles"), ph("ReachedObjections"));
  once(document.getElementById("guarantee"), ph("ReachedGuarantee"));
  once(document.getElementById("price"), ph("ReachedFinalOffer"));
  var modal = document.getElementById("ea"), clicked = false, last = null;
  function open(btn){ last = btn; modal.hidden = false; document.body.classList.add("lock"); setTimeout(function(){ var i = document.getElementById("ea-email"); if (i) i.focus(); }, 30);
    if (!clicked){ clicked = true; track("ClickedEarlyAccess", Object.assign({button: (btn.textContent||"").trim()}, P), true); } }
  function close(){ modal.hidden = true; document.body.classList.remove("lock"); if (last) last.focus(); }
  document.querySelectorAll("[data-ea]").forEach(function(b){ b.addEventListener("click", function(){ open(b); }); });
  document.querySelectorAll("[data-close]").forEach(function(b){ b.addEventListener("click", close); });
  modal.addEventListener("click", function(e){ if (e.target === modal) close(); });
  document.addEventListener("keydown", function(e){ if (e.key === "Escape" && !modal.hidden) close(); });
  var sticky = document.getElementById("sticky"), hero = document.getElementById("top"), offer = document.getElementById("offer");
  if (sticky && hero && "IntersectionObserver" in window){ var ho = false, oi = false; function upd(){ sticky.classList.toggle("on", ho && !oi); }
    new IntersectionObserver(function(es){ ho = !es[0].isIntersecting; upd(); }).observe(hero);
    if (offer) new IntersectionObserver(function(es){ oi = es[0].isIntersecting; upd(); }).observe(offer); }
  var form = document.getElementById("ea-form"), sent = false;
  form.addEventListener("submit", function(e){
    e.preventDefault(); if (sent) return;
    var email = (form.email.value||"").trim(), wish = form.wish.value, err = document.getElementById("ea-err");
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)){ err.hidden = false; form.email.focus(); return; }
    err.hidden = true; sent = true;
    var props = {wish: wish || "(none)", angle: ac || "(none)"};
    if (window.posthog){ try { posthog.identify(email, {email: email, offer: "magnetic-wife-v2", top_wish: wish || null, signup_angle: ac || null}); } catch(x){} }
    track("Lead", Object.assign({}, P, props));
    if (C.ghlWebhook){ try { fetch(C.ghlWebhook, {method:"POST", headers:{"Content-Type":"application/json"}, body: JSON.stringify({email: email, wish: wish, utm_content: q.get("utm_content")||"", offer: "magnetic-wife-v2", tags: ["mw2-early-access"]}), keepalive: true}); } catch(x){} }
    document.getElementById("ea-form-wrap").hidden = true; document.getElementById("ea-done").hidden = false;
  });
})();