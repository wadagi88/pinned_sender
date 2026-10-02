/* ==========================================================================
   Pinned Flow — sender prototype
   Sender-only behaviour. app.js is shared verbatim with the runner
   prototype, so nothing sender-specific goes in there.

   Both ends of a send answer the same question — a Pod, or an address? —
   and the routing mode is whatever the pair adds up to. Nobody picks a mode
   from a list, so the pair has to be real even in a prototype.

   Two rules this file exists to keep honest:

   1. A suggestion is not a choice. The nearest Pod is offered, but the bay
      counts stay back until one is actually locked in — before that they
      describe a guess.
   2. We only suggest what we could know. Pods near YOU can be listed on
      sight, because the phone knows where it is. Where the receiver lives
      cannot, so the destination — Pod or door — only answers once you have
      started typing it.
   ========================================================================== */
(function () {
  "use strict";

  var MY_LOCATION = "Ring Road Kilimani, House 14";

  /* Knowable on sight: the phone has a fix, so these are ranked by distance. */
  var PODS_NEAR_ME = [
    ["Wangige Center", "0.4 km · S M L XL open"],
    ["Kilimani Pod", "1.1 km · S M L open"],
    ["Westlands Pod", "1.8 km · S M XL open"],
    ["Ngara Pod", "3.2 km · S L open"]
  ];
  /* Not knowable until asked for: searched, never volunteered. */
  var POD_DIRECTORY = [
    ["Upperhill Central", "Upperhill · closes 10:00 pm"],
    ["Ralph Bunche", "Upperhill · closes 10:00 pm"],
    ["Hospital Road", "Upperhill · closes 9:00 pm"],
    ["Kilimani Pod", "Kilimani · closes 10:00 pm"],
    ["Ruaka Pod", "Ruaka · closes 8:00 pm"],
    ["Westgate Mall", "Westlands · closes 10:00 pm"]
  ];
  var ADDRESSES = [
    ["Mirema Drive, Roysambu", "Off Thika Road · 8.4 km"],
    ["Gatundu Road, Kileleshwa", "Near the shops · 3.1 km"],
    ["Kiambu Road, Runda", "Gate B · 11.2 km"],
    ["Mombasa Road, South B", "Capital Centre · 6.8 km"],
    ["Ngong Road, Karen", "Hardy · 14.1 km"]
  ];

  /* mode = origin × destination. Underscores: core compares on those, and a
     hyphen once cost every pod-to-door quote its door uplift. */
  var MODES = {
    "pod|pod":  { key: "pod_to_pod",   badge: "Pod &rarr; Pod",     cta: "Drop here and continue" },
    "pod|door": { key: "pod_to_user",  badge: "Pod &rarr; Door",    cta: "Drop here and continue" },
    "loc|pod":  { key: "user_to_pod",  badge: "Pickup &rarr; Pod",  cta: "Request a pickup here" },
    "loc|door": { key: "user_to_user", badge: "Pickup &rarr; Door", cta: "Request a pickup here" }
  };

  function ico(n, s) { return '<i data-icon="' + n + '"' + (s ? ' style="' + s + '"' : "") + "></i>"; }
  function icons(r) { if (window.PinnedProto && window.PinnedProto.renderIcons) window.PinnedProto.renderIcons(r); }
  function show(el, on) { if (el) el.hidden = !on; }
  function esc(s) { return String(s).replace(/"/g, "&quot;"); }

  function init(root) {
    var state = {
      origin: root.dataset.origin || "pod",
      dest: root.dataset.dest || "pod",
      originAddr: root.dataset.originAddr || "",
      originPod: root.dataset.originPod || "Wangige Center",
      originLocked: root.dataset.originLocked === "1",
      destValue: root.dataset.destValue || ""
    };

    var q = function (s) { return root.querySelector(s); };
    var qa = function (s) { return [].slice.call(root.querySelectorAll(s)); };

    var phone = root.closest(".phone");
    var scope = root.closest(".sheet, .screen, .phone") || document;
    var cta = scope.querySelector("[data-mode-cta]");
    var ctaLabel = cta && cta.querySelector("[data-cta-label]");
    var badge = scope.querySelector("[data-mode-badge]");

    function started() { if (phone) phone.dataset.started = "1"; }

    function paint() {
      var m = MODES[state.origin + "|" + state.dest];

      qa("[data-origin-tab]").forEach(function (b) {
        var on = b.dataset.originTab === state.origin;
        b.classList.toggle("is-on", on); b.setAttribute("aria-pressed", on);
      });
      qa("[data-dest-tab]").forEach(function (b) {
        var on = b.dataset.destTab === state.dest;
        b.classList.toggle("is-on", on); b.setAttribute("aria-pressed", on);
      });
      qa("[data-origin-panel]").forEach(function (p) { show(p, p.dataset.originPanel === state.origin); });
      qa("[data-dest-panel]").forEach(function (p) { show(p, p.dataset.destPanel === state.dest); });

      /* Colour says which network carries this end. */
      var from = q(".endsec-from"), to = q(".endsec-to");
      if (from) from.dataset.net = state.origin === "pod" ? "locker" : "runner";
      if (to) to.dataset.net = state.dest === "pod" ? "locker" : "runner";

      /* Bays describe a Pod that has been agreed to, not the nearest guess. */
      show(q("[data-bays]"), state.origin === "pod" && state.originLocked);
      show(q("[data-pick-pending]"), state.origin === "pod" && !state.originLocked);
      show(q("[data-pick-locked]"), state.origin === "pod" && state.originLocked);

      if (badge) badge.innerHTML = m.badge;
      if (ctaLabel) ctaLabel.innerHTML = m.cta;
      if (cta && cta.dataset.hrefPod && cta.dataset.hrefLoc) {
        cta.setAttribute("href", state.origin === "pod" ? cta.dataset.hrefPod : cta.dataset.hrefLoc);
      }
      var seam = q("[data-seam-pill]");
      if (seam) seam.innerHTML = m.badge;
      root.dataset.mode = m.key;
    }

    /* ---- a list we are entitled to show ---------------------------------- */
    function listHtml(rows, attr, icon) {
      return '<div class="suggest" data-list>' + rows.map(function (r) {
        return '<button type="button" ' + attr + '="' + esc(r[0]) + '">' + ico(icon, "width:15px") +
          '<span><span class="t">' + r[0] + '</span><span class="s">' + r[1] + "</span></span></button>";
      }).join("") + "</div>";
    }

    function openOriginPods() {
      var panel = q('[data-origin-panel="pod"]');
      if (!panel || panel.querySelector("[data-list]")) return;
      panel.insertAdjacentHTML("beforeend", listHtml(PODS_NEAR_ME, "data-podpick", "locker"));
      icons(panel);
      panel.querySelectorAll("[data-podpick]").forEach(function (b) {
        b.addEventListener("click", function () {
          state.originPod = b.dataset.podpick;
          state.originLocked = true;              /* locked in — now the bays mean something */
          q("[data-pod-name]").textContent = state.originPod;
          panel.querySelector("[data-list]").remove();
          started();
          paint();
        });
      });
    }

    /* ---- a field that only answers once asked ---------------------------- */
    function typeahead(panel, source, icon, label) {
      if (!panel || panel.dataset.wired) return;
      panel.dataset.wired = "1";
      panel.innerHTML = '<div class="addrfield"><span class="lead">' + ico("pin", "width:17px") + "</span>" +
        '<input type="text" aria-label="' + label + '" value="' + esc(state.destValue) + '" data-dest-input></div>';
      icons(panel);
      var input = panel.querySelector("[data-dest-input]");

      input.addEventListener("input", function () {
        var v = input.value.trim().toLowerCase();
        var old = panel.querySelector("[data-list]");
        if (old) old.remove();
        if (v.length < 2) return;
        var hits = source.filter(function (r) {
          return (r[0] + " " + r[1]).toLowerCase().indexOf(v) > -1;
        }).slice(0, 4);
        if (!hits.length) return;
        panel.insertAdjacentHTML("beforeend", listHtml(hits, "data-pick", icon));
        icons(panel);
        panel.querySelectorAll("[data-pick]").forEach(function (b) {
          b.addEventListener("click", function () {
            input.value = b.dataset.pick;
            state.destValue = b.dataset.pick;
            panel.querySelector("[data-list]").remove();
            started();
          });
        });
      });
    }

    function wireDest() {
      if (state.dest === "pod") typeahead(q('[data-dest-panel="pod"]'), POD_DIRECTORY, "locker", "Search a Pod");
      else typeahead(q('[data-dest-panel="door"]'), ADDRESSES, "pin", "Delivery address");
    }

    /* Editing the destination must not happen below the fold. */
    function revealTo() {
      var to = q(".endsec-to");
      if (!to) return;
      setTimeout(function () { to.scrollIntoView({ block: "start", behavior: "smooth" }); }, 30);
    }

    /* ---- origin: my location -------------------------------------------- */
    function locate() {
      var btn = q("[data-locate]");
      if (!btn) return;
      btn.dataset.busy = "1";
      btn.innerHTML = ico("crosshair", "width:17px") + '<span class="grow">Finding where you are&hellip;</span>';
      icons(btn);
      setTimeout(function () { state.originAddr = MY_LOCATION; renderOriginAddress(); paint(); }, 850);
    }
    function originButtonHTML() {
      return '<button type="button" class="locbtn" data-locate>' + ico("crosshair", "width:18px") +
        '<span class="grow">Use my current location</span>' + ico("chevron", "width:15px") + "</button>";
    }
    function renderOriginAddress() {
      var panel = q('[data-origin-panel="loc"]');
      if (!panel) return;
      panel.innerHTML = '<div class="addrfield"><span class="lead">' + ico("pin", "width:17px") + "</span>" +
        '<input type="text" value="' + esc(state.originAddr) + '" aria-label="Pickup address">' +
        '<button type="button" class="act" data-locate aria-label="Use my current location">' +
        ico("crosshair", "width:17px") + "</button></div>" +
        '<p class="addrhint">From your phone. <b>Edit it</b> if the pin is off.</p>';
      icons(panel);
      panel.querySelector("[data-locate]").addEventListener("click", function () {
        panel.innerHTML = originButtonHTML(); icons(panel);
        panel.querySelector("[data-locate]").addEventListener("click", locate);
        locate();
      });
    }

    /* ---- wiring ---------------------------------------------------------- */
    qa("[data-origin-tab]").forEach(function (b) {
      b.addEventListener("click", function () {
        if (b.dataset.originTab === state.origin) return;
        state.origin = b.dataset.originTab;
        if (state.origin === "pod") state.originLocked = false;   /* choose again */
        started(); paint();
        if (state.origin === "loc" && !state.originAddr) locate();
      });
    });
    qa("[data-dest-tab]").forEach(function (b) {
      b.addEventListener("click", function () {
        if (b.dataset.destTab === state.dest) return;
        state.dest = b.dataset.destTab;
        state.destValue = "";
        started(); paint(); wireDest(); revealTo();
      });
    });

    var row = q("[data-pod-row]");
    if (row) row.addEventListener("click", openOriginPods);
    var lb = q("[data-locate]");
    if (lb) lb.addEventListener("click", locate);

    paint();
    if (state.origin === "loc" && state.originAddr) renderOriginAddress();
    wireDest();
    if (root.dataset.started === "1") started();
  }

  /* ---- work homes: selection is what starts a process ------------------
     Same hand-off as the send sheet — the menu owns the bottom strip until
     there is something to act on. Here that is a selection, and unlike a
     send it can be undone, so the menu comes back when the last row is
     cleared. The row itself still opens the parcel; only the box selects. */
  function initSelect(phone) {
    var rows = [].slice.call(phone.querySelectorAll("[data-selrow]"));
    var bar = phone.querySelector(".selectbar");
    if (!rows.length || !bar) return;
    var count = bar.querySelector("[data-sel-count]");
    var noun = bar.dataset.noun || "parcel";

    function sync() {
      var n = phone.querySelectorAll("[data-selrow].is-sel").length;
      if (n) {
        phone.dataset.started = "1";
        if (count) count.textContent = n + " " + noun + (n === 1 ? "" : "s") + " selected";
      } else {
        delete phone.dataset.started;
      }
    }
    rows.forEach(function (r) {
      var box = r.querySelector(".selbox");
      if (!box) return;
      box.addEventListener("click", function (e) {
        e.preventDefault(); e.stopPropagation();
        r.classList.toggle("is-sel");
        box.setAttribute("aria-pressed", r.classList.contains("is-sel"));
        sync();
      });
    });
    var clr = bar.querySelector("[data-sel-clear]");
    if (clr) clr.addEventListener("click", function () {
      rows.forEach(function (r) { r.classList.remove("is-sel"); });
      sync();
    });
    sync();
  }

  /* ---- step 2: the controls actually control something ------------------
     Every price on the screen is derived from the same two choices, so
     picking a size moves all four speed prices and the total with it. The
     screen was a picture of a decision; now it is the decision. */
  function initPricer(root) {
    var base = parseFloat(root.dataset.base);
    var extra = root.dataset.subExtra || "";
    var sizeBtns = [].slice.call(root.querySelectorAll("[data-size]"));
    var speedBtns = [].slice.call(root.querySelectorAll("[data-speed]"));
    var handBtns = [].slice.call(root.querySelectorAll("[data-handling]"));
    var out = root.querySelector("[data-price]");
    var sub = root.querySelector("[data-price-sub]");

    function on(list, el) {
      list.forEach(function (b) {
        var is = b === el;
        b.classList.toggle("is-on", is);
        b.setAttribute("aria-pressed", is ? "true" : "false");
      });
    }
    function cur(list, attr) {
      var el = list.filter(function (b) { return b.classList.contains("is-on"); })[0] || list[0];
      return { el: el, mult: parseFloat(el.dataset.mult || 1), val: el.dataset[attr] };
    }
    function paint() {
      var sz = cur(sizeBtns, "size"), sp = cur(speedBtns, "speed"), hd = cur(handBtns, "handling");
      /* every price on the screen is what you would actually pay, so the
         cards reprice for the size AND the handling, not just the size */
      speedBtns.forEach(function (b) {
        var amt = b.querySelector("[data-amt]");
        if (amt) amt.textContent = "Ksh " +
          Math.round(base * sz.mult * hd.mult * parseFloat(b.dataset.mult));
      });
      if (out) out.textContent = Math.round(base * sz.mult * sp.mult * hd.mult);
      if (sub) sub.innerHTML = "Size " + sz.val + " \u00b7 " + sp.el.dataset.title +
        " \u00b7 handling " + hd.val.toLowerCase() + extra;
    }
    sizeBtns.forEach(function (b) {
      if (b.disabled) return;
      b.addEventListener("click", function () { on(sizeBtns, b); paint(); });
    });
    speedBtns.forEach(function (b) {
      b.addEventListener("click", function () { on(speedBtns, b); paint(); });
    });
    handBtns.forEach(function (b) {
      b.addEventListener("click", function () { on(handBtns, b); paint(); });
    });
    paint();
  }

  /* ---- details and pay: the controls fill the form -----------------------
     A recent receiver that does not fill the fields is decoration, and a
     pay-on-delivery toggle that does not change the button is a lie about
     who is paying. Both do their jobs here. */
  function initDetails(phone) {
    /* tapping a recent receiver fills the two fields below it */
    var name = phone.querySelector("#rn");
    var num = phone.querySelector("#rp");
    phone.querySelectorAll("[data-receiver]").forEach(function (b) {
      b.addEventListener("click", function () {
        phone.querySelectorAll("[data-receiver]").forEach(function (o) { o.classList.remove("is-on"); });
        b.classList.add("is-on");
        if (name) name.value = b.dataset.receiver;
        if (num) num.value = b.dataset.phone;
        swap();
      });
    });

    /* which kind of account, when the choice is not a navigation */
    var kinds = [].slice.call(phone.querySelectorAll(".kindpick button"));
    kinds.forEach(function (b) {
      b.addEventListener("click", function () {
        kinds.forEach(function (o) {
          o.classList.toggle("is-on", o === b);
          o.setAttribute("aria-pressed", o === b ? "true" : "false");
        });
        /* an individual signs in with a number; a business with an email and
           a password. Choosing the kind has to change what is asked for, or
           a business signing in mid-send has nowhere to put its details. */
        phone.querySelectorAll("[data-kind-panel]").forEach(function (p) {
          p.hidden = p.dataset.kindPanel !== b.dataset.kind;
        });
      });
    });

    /* pay on delivery moves the payment to the receiver, so the button says so */
    var cta = phone.querySelector("[data-paycta]");
    var pod = phone.querySelector("#pod");
    function swap() {
      if (!cta || !pod || !cta.dataset.altAmount) return;
      var t = cta.querySelector("[data-pay-t]"), sline = cta.querySelector("[data-pay-s]");
      if (!cta.dataset.ownT) { cta.dataset.ownT = t.innerHTML; cta.dataset.ownS = sline.innerHTML; }
      /* composed from the current receiver, not patched into a stored string:
         the dataset value is already decoded, so matching "&middot;" in it
         never fired and the label kept whoever was there first. */
      var who = (name && name.value.trim().split(" ")[0]) || "They";
      t.innerHTML = pod.checked
        ? "Book \u00b7 " + who + " pays KSh " + cta.dataset.altAmount
        : cta.dataset.ownT;
      sline.innerHTML = pod.checked ? cta.dataset.altS : cta.dataset.ownS;
    }
    if (pod) pod.addEventListener("change", swap);
    swap();
  }

  /* ---- the leftovers: segmented controls, resend, and honest stubs ------
     A control that looks pressable and is not is worse than no control. The
     segmented groups now select, Resend restarts its countdown, and anything
     genuinely outside a no-backend prototype says so rather than pretending. */
  function initLeftovers(phone) {
    /* any segmented group whose buttons have no more specific job */
    phone.querySelectorAll(".ends, .hands, .segments").forEach(function (group) {
      var btns = [].slice.call(group.querySelectorAll("button"));
      if (!btns.length || btns.some(function (b) {
        return b.dataset.size || b.dataset.speed || b.dataset.handling ||
               b.dataset.originTab || b.dataset.destTab;
      })) return;
      btns.forEach(function (b) {
        b.addEventListener("click", function () {
          btns.forEach(function (o) {
            o.classList.toggle("is-on", o === b);
            o.setAttribute("aria-pressed", o === b ? "true" : "false");
          });
        });
      });
    });

    /* a code can be sent again */
    phone.querySelectorAll("button").forEach(function (b) {
      if (b.textContent.trim() !== "Resend") return;
      b.addEventListener("click", function () {
        var row = b.parentElement, t = row && row.querySelector(".tiny");
        if (!t) return;
        var left = 60;
        b.disabled = true; b.style.opacity = ".45";
        var id = setInterval(function () {
          left -= 1;
          t.textContent = "00:" + (left < 10 ? "0" : "") + left;
          if (left <= 0) { clearInterval(id); b.disabled = false; b.style.opacity = ""; }
        }, 1000);
        t.textContent = "01:00";
      });
    });

    /* things a prototype with no backend cannot do */
    phone.querySelectorAll("[data-stub]").forEach(function (b) {
      b.addEventListener("click", function (e) {
        e.preventDefault();
        var n = phone.querySelector(".stubnote") || document.createElement("div");
        n.className = "stubnote";
        n.textContent = b.dataset.stub || "Not in this prototype";
        if (!n.parentElement) phone.appendChild(n);
        n.classList.add("is-up");
        clearTimeout(n._t);
        n._t = setTimeout(function () { n.classList.remove("is-up"); }, 2200);
      });
    });
  }


  /* ---- one answer out of two or three ----------------------------------
     Several V2 panels ask a question whose answer is a card: who this is
     from, who pays the trip, who gets to say where it goes. The answer
     always carries a consequence — which till the money lands in, whether a
     code is held, whether the price can settle yet — so the control writes
     that consequence out rather than leaving it to be found later.

     One behaviour, declared on the group, because three near-identical
     pickers written three times is how they end up behaving differently. */
  function initPickOne(group) {
    var btns = [].slice.call(group.querySelectorAll("[data-pick-one]"));
    if (!btns.length) return;
    var out = group.dataset.pickOut ? document.getElementById(group.dataset.pickOut) : null;
    /* Scoped, so two pickers on one screen do not hide each other's
       panels — a nested question is still its own question. */
    var scope = group.closest("[data-pick-scope]") || group.closest(".phone") || document;
    var panels = [].slice.call(scope.querySelectorAll("[data-pick-panel]"));

    function choose(b) {
      btns.forEach(function (o) {
        var on = o === b;
        o.classList.toggle("is-on", on);
        o.setAttribute("aria-pressed", on ? "true" : "false");
      });
      if (out && b.dataset.says) { out.innerHTML = b.dataset.says; icons(out); }
      if (b.dataset.shows) {
        panels.forEach(function (p) { p.hidden = p.dataset.pickPanel !== b.dataset.shows; });
      }
      var phone = group.closest(".phone");
      if (phone) phone.dataset.started = "1";
    }
    btns.forEach(function (b) { b.addEventListener("click", function () { choose(b); }); });
  }

  /* ---- a field that grows a code box rather than a second screen --------
     Asking for a number and then asking for the code it was sent is one
     question in two halves, not two screens. The box appears under the field
     that caused it and the screen never changes. */
  function initInlineCode(block) {
    var send = block.querySelector("[data-send-code]");
    var box = block.querySelector("[data-code-box]");
    if (!send || !box) return;
    send.addEventListener("click", function (e) {
      e.preventDefault();
      box.hidden = false;
      send.textContent = "Resend the code";
      var first = box.querySelector("input");
      if (first) first.focus();
      var phone = block.closest(".phone");
      if (phone) phone.dataset.started = "1";
    });
  }

  /* ---- a dropdown that shows its own consequence ------------------------
     Some questions have a short list of answers and only one of them needs a
     panel underneath. A card each would be three screens of cards; a select
     is one line, and the panel follows the answer. */
  function initSelectPanel(sel) {
    var scope = sel.closest("[data-pick-scope]") || sel.closest(".phone") || document;
    function paint() {
      [].slice.call(scope.querySelectorAll("[data-pick-panel]")).forEach(function (p) {
        p.hidden = p.dataset.pickPanel !== sel.value;
      });
      var phone = sel.closest(".phone");
      if (phone) phone.dataset.started = "1";
    }
    sel.addEventListener("change", paint);
    paint();
  }

  /* ---- a dropdown whose options are worth reading -----------------------
     A native select cannot carry a description, a measure and an icon, and
     those are the whole reason the list is worth opening: "Pay now" and "Pay
     on delivery" are indistinguishable until the line underneath says who is
     paying. The trigger never repeats the section heading above it. */
  function initDropdown(dd) {
    var trigger = dd.querySelector("[data-dd-toggle]");
    var list = dd.querySelector("[data-dd-list]");
    var value = dd.querySelector("[data-dd-value]");
    var opts = [].slice.call(dd.querySelectorAll("[data-dd-opt]"));
    if (!trigger || !list) return;

    function close() {
      dd.classList.remove("is-open"); list.hidden = true;
      trigger.setAttribute("aria-expanded", "false");
    }
    function open() {
      [].slice.call(document.querySelectorAll("[data-dd]")).forEach(function (o) {
        if (o !== dd) { o.classList.remove("is-open");
                        var l = o.querySelector("[data-dd-list]"); if (l) l.hidden = true; }
      });
      dd.classList.add("is-open"); list.hidden = false;
      trigger.setAttribute("aria-expanded", "true");
      /* The screen scrolls and clips, so a list opened near the foot of it
         would be cut in half. If there is no room below, it opens upward. */
      dd.classList.remove("drop-up");
      var box = dd.closest(".screen");
      if (box) {
        var lr = list.getBoundingClientRect(), br = box.getBoundingClientRect();
        if (lr.bottom > br.bottom - 8 && lr.height < trigger.getBoundingClientRect().top - br.top) {
          dd.classList.add("drop-up");
        }
      }
    }
    trigger.addEventListener("click", function (e) {
      e.stopPropagation();
      dd.classList.contains("is-open") ? close() : open();
    });
    opts.forEach(function (o) {
      o.addEventListener("click", function () {
        opts.forEach(function (x) { x.classList.remove("is-on"); });
        o.classList.add("is-on");
        var b = o.querySelector("b");
        value.textContent = o.dataset.ddLabel || (b ? b.textContent : "");
        trigger.classList.add("has-value");
        if (dd.hasAttribute("data-dd-panel")) {
          var scope = dd.closest("[data-pick-scope]") || dd.closest(".phone") || document;
          [].slice.call(scope.querySelectorAll("[data-pick-panel]")).forEach(function (p) {
            p.hidden = p.dataset.pickPanel !== o.dataset.ddOpt;
          });
        }
        close();
        var phone = dd.closest(".phone"); if (phone) phone.dataset.started = "1";
      });
    });
    document.addEventListener("click", function (e) { if (!dd.contains(e.target)) close(); });
  }

  /* ---- what does not have to be asked now ------------------------------- */
  function initDisclose(btn) {
    var body = document.getElementById(btn.dataset.disclose);
    if (!body) return;
    btn.addEventListener("click", function () {
      body.hidden = !body.hidden;
      btn.setAttribute("aria-expanded", body.hidden ? "false" : "true");
    });
  }

  /* ---- a switch that reveals what it switches on ------------------------ */
  function initSwitch(sw) {
    var body = document.getElementById(sw.dataset.sw);
    sw.addEventListener("click", function () {
      var on = sw.classList.toggle("is-on");
      sw.setAttribute("aria-pressed", on ? "true" : "false");
      if (body) body.hidden = !on;
      var phone = sw.closest(".phone"); if (phone) phone.dataset.started = "1";
    });
  }

  /* ---- fit the device to the window ------------------------------------
     412x917 is taller than most browser windows, so the frame was being cut
     off. It scales down to fit and never up, so the design is still authored
     at full size and simply shown smaller. CSS cannot do this on its own:
     calc(length / number) is a length, and scale() wants a number.

     Skipped inside a board thumbnail, because the board already scales those
     and a second scale would shrink each one inside its own frame. Checking
     for "any iframe" was too broad: some viewers embed the page itself. */
  function fitDevice() {
    var inThumb = false;
    try { inThumb = !!(window.frameElement && window.frameElement.closest(".thumb")); } catch (e) {}
    if (inThumb) return;
    var ph = document.querySelector("body.device .phone");
    if (!ph) return;
    /* 58px, not a hair: the prototype bar is fixed to the window bottom, so
       a phone scaled to the full height collides with it. */
    var s = Math.min(1, (window.innerHeight - 58) / 917);
    ph.style.setProperty("--fit", s.toFixed(4));
  }

  /* A screen number belongs to the person reviewing, not to the product —
     and inside a board thumbnail the caption already carries it. */
  function hideTagInThumb() {
    var inThumb = false;
    try { inThumb = !!(window.frameElement && window.frameElement.closest(".thumb")); } catch (e) {}
    if (!inThumb) return;
    var t = document.querySelector("[data-screentag]");
    if (t) t.remove();
  }

  document.addEventListener("DOMContentLoaded", function () {
    hideTagInThumb();
    document.querySelectorAll("[data-endpicker]").forEach(init);
    document.querySelectorAll(".phone").forEach(initSelect);
    document.querySelectorAll("[data-pricer]").forEach(initPricer);
    document.querySelectorAll("[data-pick-group]").forEach(initPickOne);
    document.querySelectorAll("[data-inline-code]").forEach(initInlineCode);
    document.querySelectorAll("[data-select-panel]").forEach(initSelectPanel);
    document.querySelectorAll("[data-dd]").forEach(initDropdown);
    document.querySelectorAll("[data-disclose]").forEach(initDisclose);
    document.querySelectorAll("[data-sw]").forEach(initSwitch);
    document.querySelectorAll(".phone").forEach(initDetails);
    document.querySelectorAll(".phone").forEach(initLeftovers);
    fitDevice();
    window.addEventListener("resize", fitDevice);
  });
})();
