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
    "pod|pod":  { key: "pod_to_pod",   badge: "Pod &rarr; Pod",
                  cta: "Drop here and continue" },
    "pod|door": { key: "pod_to_user",  badge: "Pod &rarr; Doorstep",
                  cta: "Drop here and continue" },
    "loc|pod":  { key: "user_to_pod",  badge: "Pickup &rarr; Pod",
                  cta: "Request a pickup here" },
    "loc|door": { key: "user_to_user", badge: "Doorstep &rarr; Doorstep",
                  cta: "Request a pickup here" }
  };

  function ico(n, s) { return '<i data-icon="' + n + '"' + (s ? ' style="' + s + '"' : "") + "></i>"; }
  function icons(r) { if (window.PinnedProto && window.PinnedProto.renderIcons) window.PinnedProto.renderIcons(r); }
  function show(el, on) { if (el) el.hidden = !on; }
  function esc(s) { return String(s).replace(/"/g, "&quot;"); }

  /* ---- the two ends, as production asks them ---------------------------
     The tabs are gone. There is one field per end and the mode is derived
     from WHAT goes in it: a Pod makes that leg a Pod leg, an address makes
     it a door leg. Same principle the tabs served — nobody picks a mode from
     a list — with one less tap.

     We still only offer what we are entitled to know. Pods near YOU can be
     listed on sight, because the phone has a fix; where the receiver lives
     cannot, so To stays a search that answers once asked. */
  function init(root) {
    var state = {
      origin: root.dataset.origin || "loc",
      dest: root.dataset.dest || "pod",
      fromSet: root.hasAttribute("data-from-set"),
      toSet: root.hasAttribute("data-to-set")
    };
    var awaitOrigin = root.hasAttribute("data-await-origin");
    var q = function (sel) { return root.querySelector(sel); };
    var scope = root.closest(".sheet, .screen, .phone") || document;
    var cta = scope.querySelector("[data-mode-cta]");
    var ctaLabel = cta && cta.querySelector("[data-cta-label]");
    var pills = [].slice.call(scope.querySelectorAll("[data-seam-pill]"));
    var fromValue = q("[data-from-value]");
    var area = q("[data-from-area]");

    function started() { var p = root.closest(".phone"); if (p) p.dataset.started = "1"; }

    var toSec = root.querySelector(".endsec-to");
    var seam = root.querySelector(".seam");
    var priceCard = scope.querySelector("[data-price-card]");

    function paint() {
      var m = MODES[state.origin + "|" + state.dest];
      pills.forEach(function (p) { p.innerHTML = m.badge; });
      if (ctaLabel) ctaLabel.innerHTML = m.cta;
      if (cta && cta.dataset.hrefPod && cta.dataset.hrefLoc) {
        cta.setAttribute("href", state.origin === "pod" ? cta.dataset.hrefPod : cta.dataset.hrefLoc);
      }
      root.dataset.mode = m.key;

      /* One question at a time: until a From is answered, the To end is not
         on the screen at all. Collapsed rather than dimmed, because a dimmed
         field still reads as a thing to fill in and invites a tap that goes
         nowhere; `hidden` is the one mechanism that cannot be out-specified,
         out-layered or out-cached, so "is it showing" has one answer. The seam
         goes with it: the mode it names is a fact about two ends, and at this
         point there is one. */
      if (awaitOrigin) {
        var waiting = !state.fromSet;
        if (toSec) toSec.hidden = waiting;
        if (seam) seam.hidden = waiting;
      }

      /* The price is a fact about a route, so it appears the moment there is
         one — and the send bar does not pretend to be ready before that. */
      var ready = state.fromSet && state.toSet;
      if (priceCard) priceCard.hidden = !ready;
      if (cta) cta.classList.toggle("is-inert", !ready);
    }

    function setFrom(text, origin) {
      if (fromValue) { fromValue.textContent = text; fromValue.classList.remove("ph"); }
      if (area) area.textContent = text;
      state.origin = origin;
      state.fromSet = true;
      started(); paint();
    }

    [].slice.call(root.querySelectorAll("[data-podpick]")).forEach(function (b) {
      b.addEventListener("click", function () { setFrom(b.dataset.podpick, "pod"); });
    });

    var loc = q("[data-locate]");
    if (loc) loc.addEventListener("click", function () {
      loc.disabled = true;
      loc.innerHTML = ico("crosshair", "width:15px") + " Finding you&hellip;";
      icons(loc);
      setTimeout(function () {
        setFrom(MY_LOCATION, "loc");
        loc.innerHTML = ico("crosshair", "width:15px") + " My location";
        icons(loc); loc.disabled = false;
      }, 750);
    });

    /* Wired by name rather than once at startup: typing into the From field
       replaces its contents, so the clear button that comes back is a new
       element and the old listener would be on a node nobody can see. */
    function wireClear() {
      var clear = q("[data-from-clear]");
      if (!clear || clear.dataset.wired) return;
      clear.dataset.wired = "1";
      clear.addEventListener("click", function () {
        if (!fromValue) return;
        fromValue.textContent = "Where is it now?"; fromValue.classList.add("ph");
        state.fromSet = false;
        closeFromSearch();
        started(); paint();
      });
    }

    /* From, by hand. The phone can offer where it is and the chips can offer a
       Pod, but somebody sending from an address neither of those knows has to
       be able to say it — live calls this "or type an address". A Pod picked
       here makes it a Pod leg; anything else is a pickup from that address. */
    var ef = root.querySelector(".endfield");
    var toprow = root.querySelector(".toprow");
    var chips = root.querySelector(".podchips");
    var fromList = null;

    function closeFromSearch() {
      if (fromList) fromList.innerHTML = "";
      if (toprow) toprow.hidden = false;
      if (chips) chips.hidden = false;
    }

    function openFromSearch() {
      var f = q("[data-from-field]");
      if (!f || f.dataset.open) return;
      f.dataset.open = "1";
      f.innerHTML = '<input type="text" aria-label="Where is it now?" ' +
                    'placeholder="Start typing an address\u2026" data-from-input>';
      var input = f.querySelector("[data-from-input]");
      input.style.cssText = "flex:1;min-width:0;border:0;background:none;font-family:inherit;" +
                            "font-size:15px;color:var(--ink);outline:none";
      input.focus();
      /* The chips answer the same question a different way. While the field is
         open they would be a second list under a first one. */
      if (toprow) toprow.hidden = true;
      if (chips) chips.hidden = true;
      if (!fromList && ef) {
        fromList = document.createElement("div");
        ef.parentNode.insertBefore(fromList, ef.nextSibling);
      }

      function choose(text, origin) {
        f.innerHTML = '<span data-from-value>' + esc(text) + '</span>' +
          '<button type="button" class="clear" data-from-clear aria-label="Clear">\u00d7</button>';
        delete f.dataset.open;
        fromValue = f.querySelector("[data-from-value]");
        wireClear();
        closeFromSearch();
        setFrom(text, origin);
      }

      function render(v) {
        var hits = [];
        POD_DIRECTORY.forEach(function (r) { hits.push([r[0], r[1], "pod"]); });
        ADDRESSES.forEach(function (r) { hits.push([r[0], r[1], "door"]); });
        hits = hits.filter(function (r) {
          return (r[0] + " " + r[1]).toLowerCase().indexOf(v) > -1;
        }).slice(0, 4);
        if (hits.length) {
          fromList.innerHTML = '<div class="suggest">' + hits.map(function (r) {
            return '<button type="button" data-from-pick="' + esc(r[0]) + '" data-kind="' + r[2] + '">' +
                   ico(r[2] === "pod" ? "locker" : "pin", "width:15px") +
                   '<span><span class="t">' + r[0] + '</span><span class="s">' + r[1] +
                   '</span></span></button>';
          }).join("") + '</div>';
        } else {
          /* Unlike the To end there is no fallback to argue about: a typed
             origin that matches no Pod is simply where a runner collects it. */
          fromList.innerHTML = '<div class="suggest"><button type="button" data-from-miss>' +
            ico("pin", "width:15px") +
            '<span><span class="t">Collect it from here</span><span class="s">' +
            esc(input.value.trim()) + '</span></span></button></div>';
        }
        icons(fromList);
        var miss = fromList.querySelector("[data-from-miss]");
        if (miss) miss.addEventListener("click", function () {
          choose(input.value.trim(), "loc");
        });
        [].slice.call(fromList.querySelectorAll("[data-from-pick]")).forEach(function (b) {
          b.addEventListener("click", function () {
            choose(b.dataset.fromPick, b.dataset.kind === "pod" ? "pod" : "loc");
          });
        });
      }

      input.addEventListener("input", function () {
        var v = input.value.trim().toLowerCase();
        if (v.length < 2) { fromList.innerHTML = ""; return; }
        render(v);
      });
    }

    var ftype = q("[data-from-type]");
    if (ftype) ftype.addEventListener("click", openFromSearch);

    var ffield = q("[data-from-field]");
    if (ffield) ffield.addEventListener("click", function (e) {
      if (e.target.closest("[data-from-clear]")) return;
      openFromSearch();
    });

    wireClear();

    /* To: a field that answers only once it is asked. A Pod picked here makes
       the leg a Pod leg; an area makes it a doorstep. */
    var tf = q("[data-to-field]");
    if (tf) tf.addEventListener("click", function openTo() {
      if (tf.dataset.open) return;
      tf.dataset.open = "1";
      tf.innerHTML = '<input type="text" aria-label="Search a pod or area" ' +
                     'placeholder="Search a pod or area" data-to-input>';
      tf.style.background = "#fff";
      tf.style.borderColor = "var(--runline)";
      var input = tf.querySelector("[data-to-input]");
      input.style.cssText = "flex:1;min-width:0;border:0;background:none;font-family:inherit;" +
                            "font-size:15px;color:var(--ink);outline:none";
      input.focus();
      var list = document.createElement("div");
      tf.parentNode.appendChild(list);

      function render(v) {
        var hits = [];
        POD_DIRECTORY.forEach(function (r) { hits.push([r[0], r[1], "pod"]); });
        ADDRESSES.forEach(function (r) { hits.push([r[0], r[1], "door"]); });
        hits = hits.filter(function (r) {
          return (r[0] + " " + r[1]).toLowerCase().indexOf(v) > -1;
        }).slice(0, 4);
        if (hits.length) {
          list.innerHTML = '<div class="suggest">' + hits.map(function (r) {
            return '<button type="button" data-pick="' + esc(r[0]) + '" data-kind="' + r[2] + '">' +
                   ico(r[2] === "pod" ? "locker" : "pin", "width:15px") +
                   '<span><span class="t">' + r[0] + '</span><span class="s">' + r[1] +
                   '</span></span></button>';
          }).join("") + '</div>';
        } else {
          /* No pod and no known area. Live calls this podMissToDoor: the
             typed text becomes the address rather than the end of the road.
             Somebody who typed "Kitengela" has told us where it is going. */
          list.innerHTML = '<div class="suggest"><button type="button" data-miss>' +
            ico("pin", "width:15px") +
            '<span><span class="t">Use this as an address instead</span>' +
            '<span class="s">No pod matches &ldquo;' + esc(input.value.trim()) + '&rdquo;</span>' +
            '</span></button></div>';
        }
        icons(list);
        var miss = list.querySelector("[data-miss]");
        if (miss) miss.addEventListener("click", function () {
          state.dest = "door";
          state.toSet = true;
          list.innerHTML = "";
          started(); paint();
        });
        [].slice.call(list.querySelectorAll("[data-pick]")).forEach(function (b) {
          b.addEventListener("click", function () {
            input.value = b.dataset.pick;
            state.dest = b.dataset.kind;
            state.toSet = true;
            list.innerHTML = "";
            started(); paint();
          });
        });
      }
      input.addEventListener("input", function () {
        var v = input.value.trim().toLowerCase();
        if (v.length < 2) { list.innerHTML = ""; return; }
        render(v);
      });
    });

    var toDoor = q("[data-to-door]");
    if (toDoor) toDoor.addEventListener("click", function () {
      state.dest = "door";
      toDoor.hidden = true;
      var tf2 = q("[data-to-field]");
      if (tf2 && !tf2.dataset.open) tf2.click();
      var inp = q("[data-to-input]");
      if (inp) inp.placeholder = "Start typing an address\u2026";
      started(); paint();
    });

    paint();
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

  /* ---- who settles the trip --------------------------------------------
     Two answers, and the second changes what the button at the foot of the
     screen is even for: when the receiver pays, nothing is charged to anyone
     here, so "Pay KSh 100" becomes "Send request". A Pay button that takes no
     payment is the kind of thing people notice at the till. */
  function initFeeMode(root) {
    var pills = [].slice.call(root.querySelectorAll("[data-fee]"));
    var note = root.querySelector("[data-fee-note]");
    var phone = root.closest(".phone") || document;
    var bar = phone.querySelector("[data-paybar]");
    var main = bar && bar.querySelector("[data-pay-main]");
    var sub = bar && bar.querySelector("[data-pay-sub]");
    var d = root.dataset;

    pills.forEach(function (b) {
      b.addEventListener("click", function () {
        pills.forEach(function (o) {
          var on = o === b;
          o.classList.toggle("is-on", on);
          o.setAttribute("aria-pressed", on ? "true" : "false");
        });
        var senderPays = b.dataset.fee === "covered";
        if (note) note.hidden = senderPays;
        if (main) {
          main.innerHTML = senderPays
            ? "Pay KSh " + d.amount + " &middot; Confirm drop"
            : "Send request";
        }
        if (sub) {
          sub.innerHTML = senderPays
            ? "STK push &rarr; " + d.number
            : "They are asked on their own page";
        }
        if (bar) bar.setAttribute("href", senderPays ? d.payHref : d.requestHref);
        phone.dataset && (phone.dataset.started = "1");
      });
    });
  }

  /* ---- the receiver confirming where it comes --------------------------
     The locate button is the one control on this page that does work, so it
     says so while it works. The refusal is shown rather than hidden, because
     "more than 500 m" is the one answer a receiver cannot guess at. */
  function initConfirmAddress(root) {
    var input = root.querySelector("[data-pc-input]");
    var locate = root.querySelector("[data-pc-locate]");
    var err = root.querySelector("[data-pc-error]");
    var clear = root.querySelector("[data-pc-clear]");

    var edit = root.querySelector("[data-pc-edit]");
    if (edit) edit.addEventListener("click", function () {
      if (input) { input.focus(); input.select(); }
    });

    if (clear) clear.addEventListener("click", function () {
      if (input) { input.value = ""; input.focus(); }
      if (err) err.hidden = true;
    });

    if (locate) locate.addEventListener("click", function () {
      var label = locate.querySelector("[data-pc-locate-label]");
      if (label) label.textContent = "Locating you\u2026";
      locate.disabled = true;
      setTimeout(function () {
        if (input) input.value = "Gatundu Road, Kileleshwa";
        if (label) label.textContent = "Use my current location";
        locate.disabled = false;
        /* Far enough to be refused — the cap is the point of the screen. */
        if (err) err.hidden = false;
      }, 800);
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
    document.querySelectorAll("[data-feemode]").forEach(initFeeMode);
    document.querySelectorAll("[data-confirm-address]").forEach(initConfirmAddress);
    document.querySelectorAll(".phone").forEach(initDetails);
    document.querySelectorAll(".phone").forEach(initLeftovers);
    fitDevice();
    window.addEventListener("resize", fitDevice);
  });
})();
