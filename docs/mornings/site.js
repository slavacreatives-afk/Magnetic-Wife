(function(){
  var V = {
    a: ['8:02. Shoes still off.', "You've said it four times.", "The 21-Day Morning Handover gets your child through the morning routine on their own, without the reminders."],
    b: ['Every chart we tried died by week two.', 'This one has an end date.', "The 21-Day Morning Handover hands one routine over to your child in 21 days. After that, it's theirs."],
    c: ['&lsquo;It IS clean!&rsquo;', 'One photo ends the argument.', "The 21-Day Morning Handover uses one photo of &lsquo;done&rsquo;, so there's nothing left to argue about."]
  };
  var q = new URLSearchParams(location.search), ac = (q.get("utm_content")||"").toLowerCase().replace(/^ad[-_ ]?/,"").charAt(0);
  try { var v = V[ac], h1 = document.getElementById("hero-h1");
    if (v && h1){ h1.innerHTML = '<span class="l1">'+v[0]+'</span> <span class="l2">'+v[1]+'</span>'; var l = document.getElementById("hero-lead"); if (l) l.innerHTML = v[2]; } } catch(e){}
  var C = window.MH || {}, P = {content_name:"The 21-Day Morning Handover", content_ids:"morning-handover", content_type:"product", value:C.value||27, currency:"USD"};
  function track(n, p, custom){ if (typeof fbq === "function") fbq(custom ? "trackCustom" : "track", n, p || {}); if (window.posthog && posthog.capture) posthog.capture(n, p || {}); }
  function once(el, cb){ if (!el) return; if (!("IntersectionObserver" in window)) { cb(); return; } var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if (e.isIntersecting){ cb(); io.disconnect(); } }); }, {threshold:0.5}); io.observe(el); }
  once(document.getElementById("price"), function(){ track("ViewContent", P); });
  var modal = document.getElementById("ea"), clicked = false, last = null;
  function open(btn){ last = btn; modal.hidden = false; document.body.classList.add("lock"); setTimeout(function(){ var i = document.getElementById("ea-email"); if (i) i.focus(); }, 30);
    if (!clicked){ clicked = true; track("ClickedEarlyAccess", P, true); } }
  function close(){ modal.hidden = true; document.body.classList.remove("lock"); if (last) last.focus(); }
  document.querySelectorAll("[data-ea]").forEach(function(b){ b.addEventListener("click", function(){ open(b); }); });
  document.querySelectorAll("[data-close]").forEach(function(b){ b.addEventListener("click", close); });
  modal.addEventListener("click", function(e){ if (e.target === modal) close(); });
  document.addEventListener("keydown", function(e){ if (e.key === "Escape" && !modal.hidden) close(); });
  var sticky = document.getElementById("sticky"), hero = document.getElementById("top"), offer = document.getElementById("offer");
  if (sticky && hero && "IntersectionObserver" in window){ var ho = false, oi = false; function upd(){ sticky.classList.toggle("on", ho && !oi); }
    new IntersectionObserver(function(es){ ho = !es[0].isIntersecting; upd(); }).observe(hero);
    if (offer) new IntersectionObserver(function(es){ oi = es[0].isIntersecting; upd(); }).observe(offer); }
  once(document.getElementById("how"), function(){ if (window.posthog && posthog.capture) posthog.capture("ReachedMechanism", P); });
  var form = document.getElementById("ea-form"), sent = false;
  form.addEventListener("submit", function(e){
    e.preventDefault(); if (sent) return;
    var email = (form.email.value||"").trim(), routine = form.routine.value, err = document.getElementById("ea-err");
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)){ err.hidden = false; form.email.focus(); return; }
    err.hidden = true; sent = true;
    var props = {routine: routine || "(none)", angle: ac || "(none)"};
    if (window.posthog){ try { posthog.identify(email, {email: email, offer: "morning-handover", hardest_routine: routine || null, signup_angle: ac || null}); } catch(x){} }
    track("Lead", Object.assign({}, P, props));
    if (C.ghlWebhook){ try { fetch(C.ghlWebhook, {method:"POST", headers:{"Content-Type":"application/json"}, body: JSON.stringify({email: email, routine: routine, utm_content: q.get("utm_content")||"", offer: "morning-handover", tags: ["mh-early-access"]}), keepalive: true}); } catch(x){} }
    document.getElementById("ea-form-wrap").hidden = true; document.getElementById("ea-done").hidden = false;
  });
})();