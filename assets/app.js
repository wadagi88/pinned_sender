/* ==========================================================================
   Pinned Flow — Runner prototype
   Shared behaviour: icon rendering, status bar, overlays, navigation.
   No dependencies. Everything is simulated — no data, no network.
   ========================================================================== */

(function () {
  "use strict";

  /* ------------------------------------------------------------------------
     Icons — <i data-icon="bell"></i> is replaced with inline SVG.
     Stroke-based to match the line weight used throughout the design.
     ---------------------------------------------------------------------- */

  var S = 'fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"';

  var ICONS = {
    signal:   '<svg viewBox="0 0 18 12" width="17"><g fill="currentColor"><rect x="0" y="8" width="3" height="4" rx="1"/><rect x="4.5" y="5.5" width="3" height="6.5" rx="1"/><rect x="9" y="3" width="3" height="9" rx="1"/><rect x="13.5" y="0" width="3" height="12" rx="1"/></g></svg>',
    wifi:     '<svg viewBox="0 0 16 12" width="16"><path d="M8 10.2 5.6 7.6a3.4 3.4 0 0 1 4.8 0L8 10.2Z" fill="currentColor"/><path d="M2.6 4.9a7.7 7.7 0 0 1 10.8 0" ' + S + '/><path d="M4.8 7.1a4.7 4.7 0 0 1 6.4 0" ' + S + '/></svg>',
    battery:  '<svg viewBox="0 0 26 12" width="25"><rect x=".7" y=".7" width="21" height="10.6" rx="3" fill="none" stroke="currentColor" stroke-width="1.2" opacity=".45"/><rect x="2.4" y="2.4" width="17.6" height="7.2" rx="1.8" fill="currentColor"/><path d="M23.4 4.3v3.4a2 2 0 0 0 0-3.4Z" fill="currentColor" opacity=".5"/></svg>',

    bell:     '<svg viewBox="0 0 24 24" width="22"><path d="M18 8.5a6 6 0 1 0-12 0c0 6-2 7.5-2 7.5h16s-2-1.5-2-7.5Z" ' + S + '/><path d="M13.7 19.5a2 2 0 0 1-3.4 0" ' + S + '/></svg>',
    qr:       '<svg viewBox="0 0 24 24" width="26"><g ' + S + '><rect x="3" y="3" width="7" height="7" rx="1.4"/><rect x="14" y="3" width="7" height="7" rx="1.4"/><rect x="3" y="14" width="7" height="7" rx="1.4"/><path d="M14 14h3m4 0v3m-7 4h3m4-3v3"/></g></svg>',
    scan:     '<svg viewBox="0 0 24 24" width="44"><g ' + S + ' stroke-width="1.5"><path d="M3 8V5a2 2 0 0 1 2-2h3M16 3h3a2 2 0 0 1 2 2v3M21 16v3a2 2 0 0 1-2 2h-3M8 21H5a2 2 0 0 1-2-2v-3"/><rect x="7.5" y="7.5" width="9" height="9" rx="1.4"/></g></svg>',

    back:     '<svg viewBox="0 0 24 24" width="24"><path d="M15 5l-7 7 7 7" ' + S + '/></svg>',
    chevron:  '<svg viewBox="0 0 24 24" width="20"><path d="M9 5l7 7-7 7" ' + S + '/></svg>',
    arrow:    '<svg viewBox="0 0 24 24" width="20"><path d="M4 12h15m-6-6 6 6-6 6" ' + S + '/></svg>',
    turnleft: '<svg viewBox="0 0 24 24" width="22" style="color:var(--brand)"><path d="M14 20V9a4 4 0 0 0-4-4H6" ' + S + ' stroke-width="2.2"/><path d="M9 2 5.5 5 9 8" ' + S + ' stroke-width="2.2"/></svg>',

    pin:      '<svg viewBox="0 0 24 24" width="15"><path d="M12 21s7-6.2 7-11a7 7 0 1 0-14 0c0 4.8 7 11 7 11Z" fill="currentColor"/><circle cx="12" cy="10" r="2.6" fill="#fff"/></svg>',
    stops:    '<svg viewBox="0 0 24 24" width="15"><path d="M12 21s6.5-6 6.5-10.5a6.5 6.5 0 1 0-13 0C5.5 15 12 21 12 21Z" ' + S + '/><circle cx="12" cy="10.5" r="2.2" ' + S + '/></svg>',

    boda:     '<svg viewBox="0 0 28 18" width="20"><g ' + S + '><circle cx="5" cy="13" r="3.4"/><circle cx="23" cy="13" r="3.4"/><path d="M8.4 13h5l4-7h4M13 6h5M9 6.5 6.5 10"/></g></svg>',
    bicycle:  '<svg viewBox="0 0 28 18" width="20"><g ' + S + '><circle cx="5.5" cy="12.5" r="4"/><circle cx="22.5" cy="12.5" r="4"/><path d="M9.5 12.5h5l3.5-7M12 5.5h4M17 5.5l5.5 7"/></g></svg>',
    car:      '<svg viewBox="0 0 28 18" width="20"><g ' + S + '><path d="M2.5 12V9l2.5-4.5h14L23 9v3"/><path d="M2.5 12h21"/><circle cx="7.5" cy="12.8" r="2"/><circle cx="19" cy="12.8" r="2"/></g></svg>',
    walk:     '<svg viewBox="0 0 18 22" width="16"><g ' + S + '><circle cx="10" cy="3" r="2"/><path d="M10 7.5 7 10l1.5 4M8.5 14 6 20M8.5 14l3.5 2 1 4M7 10l-4 1M12 8.5l3.5 2"/></g></svg>',

    grid:     '<svg viewBox="0 0 24 24" width="21"><g ' + S + '><rect x="3.5" y="3.5" width="7" height="7" rx="1.6"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.6"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.6"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.6"/></g></svg>',
    money:    '<svg viewBox="0 0 24 24" width="21"><g ' + S + '><path d="M10 3.5c-1 1.4-1.6 2.2-3.4 3.6C4 9 3 11.4 3 14a9 9 0 0 0 18 0c0-2.6-1-5-3.6-6.9C15.6 5.7 15 4.9 14 3.5Z"/><path d="M12 9.5v7M13.8 11.3h-2.6a1.6 1.6 0 0 0 0 3.2h1.6a1.6 1.6 0 0 1 0 3.2h-2.6"/></g></svg>',
    person:   '<svg viewBox="0 0 24 24" width="21"><g ' + S + '><circle cx="12" cy="8" r="3.6"/><path d="M4.5 20.5a7.5 7.5 0 0 1 15 0"/></g></svg>',
    sliders:  '<svg viewBox="0 0 24 24" width="21"><g ' + S + '><path d="M4 7h10M18 7h2M4 17h2M10 17h10"/><circle cx="16" cy="7" r="2"/><circle cx="8" cy="17" r="2"/></g></svg>',

    clock:    '<svg viewBox="0 0 24 24" width="19"><g ' + S + '><circle cx="12" cy="12" r="8.6"/><path d="M12 7v5.4l3.2 2"/></g></svg>',
    check:    '<svg viewBox="0 0 24 24" width="19"><g ' + S + '><circle cx="12" cy="12" r="8.6"/><path d="M8.2 12.4 11 15l5-5.6"/></g></svg>',
    camera:   '<svg viewBox="0 0 24 24" width="19"><g ' + S + '><path d="M3.5 8.5h3.2l1.4-2h7.8l1.4 2h3.2a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1h-17a1 1 0 0 1-1-1v-9a1 1 0 0 1 1-1Z"/><circle cx="12" cy="13.5" r="3.4"/></g></svg>',
    idframe:  '<svg viewBox="0 0 48 40" width="46"><g ' + S + ' stroke-width="1.6"><path d="M2 12V4a2 2 0 0 1 2-2h8M36 2h8a2 2 0 0 1 2 2v8M46 28v8a2 2 0 0 1-2 2h-8M12 38H4a2 2 0 0 1-2-2v-8"/><circle cx="24" cy="16" r="5"/><path d="M15 31a9 9 0 0 1 18 0"/></g></svg>',
    phone:    '<svg viewBox="0 0 24 24" width="21"><path d="M6.5 3.5h3l1.5 4-2 1.5a11 11 0 0 0 6 6l1.5-2 4 1.5v3a2 2 0 0 1-2.2 2A16.5 16.5 0 0 1 4.5 5.7 2 2 0 0 1 6.5 3.5Z" fill="currentColor"/></svg>',
    refresh:  '<svg viewBox="0 0 24 24" width="19"><g ' + S + '><path d="M20 12a8 8 0 1 1-2.6-5.9"/><path d="M20 4v4h-4"/></g></svg>',
    share:    '<svg viewBox="0 0 24 24" width="18"><g ' + S + '><path d="M4 12v7a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-7"/><path d="M12 15V3.5M8 7l4-3.5L16 7"/></g></svg>',
    whatsapp: '<svg viewBox="0 0 24 24" width="19"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2Zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .1-1.7-.1a12 12 0 0 1-6.6-5.8c-.5-.9-.8-1.8-.8-2.6 0-.8.4-1.5.8-1.9.2-.2.4-.3.7-.3h.5c.2 0 .4 0 .6.4l.8 2c.1.2 0 .4-.1.6l-.4.5c-.1.2-.3.3-.1.6a8.6 8.6 0 0 0 3.9 3.3c.3.1.5.1.6-.1l.8-1c.2-.2.3-.2.6-.1l2 1c.3.1.4.2.4.4v.9Z" fill="currentColor"/></svg>',
    tag:      '<svg viewBox="0 0 28 28" width="30" style="color:var(--green)"><g ' + S + ' stroke-width="1.8"><path d="M14.6 2.5H6a3.5 3.5 0 0 0-3.5 3.5v8.6c0 .9.4 1.8 1 2.5l8.9 8.9a3.5 3.5 0 0 0 5 0l7-7a3.5 3.5 0 0 0 0-5l-8.9-8.9a3.5 3.5 0 0 0-.9-.6Z"/><circle cx="8.5" cy="8.5" r="1.8"/></g></svg>',
    withdraw: '<svg viewBox="0 0 28 28" width="28" style="color:var(--green)"><g ' + S + ' stroke-width="1.8"><rect x="2.5" y="6.5" width="23" height="15" rx="2.5"/><circle cx="14" cy="14" r="3.6"/><path d="M6.5 11v6M21.5 11v6"/></g></svg>',
    verified: '<svg viewBox="0 0 20 20" width="16"><path d="M10 1.5l2 1.6 2.5-.2 1 2.3 2.2 1.2-.7 2.5.7 2.4-2.2 1.2-1 2.3-2.5-.2-2 1.7-2-1.7-2.5.2-1-2.3-2.2-1.2.7-2.4-.7-2.5 2.2-1.2 1-2.3L8 3.1Z" fill="#8FBF3F"/><path d="M6.9 10.1 9 12.2l4.1-4.4" fill="none" stroke="#fff" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    google:   '<svg viewBox="0 0 24 24" width="21"><path fill="#4285F4" d="M23 12.3c0-.8-.1-1.6-.2-2.3H12v4.5h6.2a5.3 5.3 0 0 1-2.3 3.5v2.9h3.7c2.2-2 3.4-5 3.4-8.6Z"/><path fill="#34A853" d="M12 23.5c3.1 0 5.7-1 7.6-2.8l-3.7-2.9a7 7 0 0 1-10.4-3.6h-3.8v3a11.5 11.5 0 0 0 10.3 6.3Z"/><path fill="#FBBC05" d="M5.5 14.2a6.9 6.9 0 0 1 0-4.4v-3H1.7a11.5 11.5 0 0 0 0 10.4l3.8-3Z"/><path fill="#EA4335" d="M12 5a6.2 6.2 0 0 1 4.4 1.7l3.3-3.3A11 11 0 0 0 12 .5 11.5 11.5 0 0 0 1.7 6.8l3.8 3A6.9 6.9 0 0 1 12 5Z"/></svg>',
    close:    '<svg viewBox="0 0 24 24" width="21"><g ' + S + '><circle cx="12" cy="12" r="9"/><path d="M9 9l6 6M15 9l-6 6"/></g></svg>',
    info:     '<svg viewBox="0 0 16 16" width="14"><circle cx="8" cy="8" r="7" fill="none" stroke="currentColor" stroke-width="1.3"/><path d="M8 7.2v4M8 4.6v.9" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>',
    star:     '<svg viewBox="0 0 20 20" width="15"><path d="m10 1.6 2.6 5.3 5.8.8-4.2 4.1 1 5.8-5.2-2.7-5.2 2.7 1-5.8L1.6 7.7l5.8-.8Z" fill="currentColor"/></svg>',

    viewers:  '<svg viewBox="0 0 24 24" width="14"><g ' + S + ' stroke-width="1.9"><circle cx="9" cy="8" r="3"/><path d="M3.5 19a5.5 5.5 0 0 1 11 0"/><path d="M16 5.5a3 3 0 0 1 0 5M18 19a5.5 5.5 0 0 0-2.5-4.6"/></g></svg>',
    bolt:     '<svg viewBox="0 0 24 24" width="15"><path d="M13.5 2 4 13.5h6L9.5 22 20 10h-6.5L13.5 2Z" fill="currentColor"/></svg>',
    bellplus: '<svg viewBox="0 0 24 24" width="21"><g ' + S + '><path d="M18 8.5a6 6 0 1 0-12 0c0 6-2 7.5-2 7.5h16s-2-1.5-2-7.5Z"/><path d="M13.7 19.5a2 2 0 0 1-3.4 0"/></g></svg>',
    calendar: '<svg viewBox="0 0 24 24" width="19"><g ' + S + '><rect x="3.5" y="5" width="17" height="16" rx="2.4"/><path d="M3.5 10h17M8 3v4M16 3v4"/></g></svg>',
    hosting:  '<svg viewBox="0 0 24 24" width="17"><g ' + S + '><path d="M4 10.5 12 4l8 6.5V20a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1v-9.5Z"/><path d="M9.5 21v-6h5v6"/></g></svg>',
    eye:      '<svg viewBox="0 0 24 24" width="18"><g ' + S + '><path d="M2.6 12S6.2 5.8 12 5.8 21.4 12 21.4 12 17.8 18.2 12 18.2 2.6 12 2.6 12Z"/><circle cx="12" cy="12" r="3"/></g></svg>',
    package:  '<svg viewBox="0 0 24 24" width="15"><g ' + S + '><path d="M3.5 7.5 12 3l8.5 4.5v9L12 21l-8.5-4.5v-9Z"/><path d="m3.5 7.5 8.5 4.6 8.5-4.6M12 12.1V21"/></g></svg>',
    handover: '<svg viewBox="0 0 24 24" width="14"><g ' + S + '><rect x="2.5" y="7" width="9.5" height="10" rx="1.6"/><path d="M15 12h6.5m-3-3 3 3-3 3"/></g></svg>',
    alert:    '<svg viewBox="0 0 24 24" width="19"><g ' + S + '><path d="M12 4.5 21 20H3l9-15.5Z"/><path d="M12 10v4.2M12 17.2v.1"/></g></svg>',
    locker:   '<svg viewBox="0 0 24 24" width="19"><g ' + S + '><rect x="4" y="3" width="16" height="18" rx="2"/><path d="M4 12h16M15.5 7.5h1M15.5 16.5h1"/></g></svg>',
    photo:    '<svg viewBox="0 0 24 24" width="22"><g ' + S + '><rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="12" cy="12" r="3.2"/><path d="M17.5 8.5h.1"/></g></svg>',
    crosshair:'<svg viewBox="0 0 24 24" width="19"><g ' + S + '><circle cx="12" cy="12" r="7.5"/><circle cx="12" cy="12" r="2.2"/><path d="M12 1.8v3M12 19.2v3M22.2 12h-3M4.8 12h-3"/></g></svg>',
    shop:     '<svg viewBox="0 0 24 24" width="18"><g ' + S + '><path d="M4 9h16v10a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V9Z"/><path d="M3.5 9 5 4.5h14L20.5 9M9.5 13.5h5"/></g></svg>',
    trophy:   '<svg viewBox="0 0 24 24" width="19"><g ' + S + '><path d="M7 4h10v5a5 5 0 0 1-10 0V4Z"/><path d="M7 6H4.5v1.5A3.5 3.5 0 0 0 7 10.8M17 6h2.5v1.5A3.5 3.5 0 0 1 17 10.8"/><path d="M12 14v3.5M8.5 20.5h7"/></g></svg>',

    /* Added for the sender prototype. */
    lock:     '<svg viewBox="0 0 24 24" width="19"><g ' + S + '><rect x="4.6" y="10.4" width="14.8" height="10" rx="2.2"/><path d="M8.2 10.4V7.6a3.8 3.8 0 0 1 7.6 0v2.8"/></g></svg>',
    card:     '<svg viewBox="0 0 24 24" width="20"><g ' + S + '><rect x="2.8" y="5.5" width="18.4" height="13" rx="2.2"/><path d="M2.8 10h18.4"/></g></svg>',
    nav:      '<svg viewBox="0 0 24 24" width="19"><path d="M20.5 3.5 3.5 10.8l7.2 2.5 2.5 7.2Z" ' + S + '/></svg>',
    chart:    '<svg viewBox="0 0 24 24" width="20"><g ' + S + '><path d="M4 20V4M4 20h16"/><path d="M8 16.5v-4M12.5 16.5v-8M17 16.5v-5.5"/></g></svg>',
    plus:     '<svg viewBox="0 0 24 24" width="20"><path d="M12 5v14M5 12h14" ' + S + '/></svg>',
    truck:    '<svg viewBox="0 0 24 24" width="20"><g ' + S + '><path d="M2.8 6.5h10.4v9.8H2.8ZM13.2 9.8h3.9l3.1 3v3.5h-7Z"/><circle cx="6.6" cy="18.4" r="1.9"/><circle cx="16.8" cy="18.4" r="1.9"/></g></svg>',
    nosignal: '<svg viewBox="0 0 24 24" width="19"><g ' + S + '><path d="M2.8 9.2a13 13 0 0 1 18.4 0M6.3 12.9a8 8 0 0 1 11.4 0M9.9 16.6a3 3 0 0 1 4.2 0"/><path d="M4 4l16 16"/></g></svg>'
  };

  function renderIcons(root) {
    (root || document).querySelectorAll("i[data-icon]").forEach(function (el) {
      var svg = ICONS[el.dataset.icon];
      if (svg) { el.innerHTML = svg; el.classList.add("ico"); }
    });
  }

  /* ------------------------------------------------------------------------
     Status bar — <div data-statusbar></div>, add data-dark for light-on-navy
     ---------------------------------------------------------------------- */

  function renderStatusBars() {
    document.querySelectorAll("[data-statusbar]").forEach(function (el) {
      el.className = "statusbar" + (el.hasAttribute("data-dark") ? " on-dark" : "");
      el.innerHTML =
        '<span>9:41</span>' +
        '<span class="sb-icons"><i data-icon="signal"></i><i data-icon="wifi"></i><i data-icon="battery"></i></span>';
    });
  }


  /* ------------------------------------------------------------------------
     Scenario — the vhost sets two independent things on a parcel, and their
     combination decides what the runner meets at the door:

       fee   = now | pod | cov     how the trip fee is settled
       goods = 0 | 1               whether goods money is owed to the seller

     The handover code is held shut when the trip fee is due and unpaid, or
     when goods are owed. Six combinations in total; one set of screens covers
     all of them so the dev sees the same markup in every state.

     Markup opts in declaratively:
       data-when="fee:pod"        only in pay-on-delivery
       data-when="fee:now|cov"    either of those
       data-when="goods"          only when goods are owed
       data-when="!goods"         only when they are not
       data-when="gated"          whenever the code is held shut
       data-when="!gated"         whenever it is not

     Chosen from the index or the on-screen chip, and kept in sessionStorage so
     it survives every navigation in the walkthrough.
     ---------------------------------------------------------------------- */

  var FEE_MODES = {
    now: { name: "Pay now",          chip: "Paid up front" },
    pod: { name: "Pay on delivery",  chip: "Fee due at door" },
    cov: { name: "Covered by sender", chip: "Sender covered" }
  };

  var SCENARIO = (function () {
    var q = new URLSearchParams(location.search);
    var fee = q.get("fee") || sessionStorage.getItem("pf.fee") || "pod";
    var goods = q.get("goods");
    goods = goods === null
      ? (sessionStorage.getItem("pf.goods") !== "0")
      : goods !== "0";
    if (!FEE_MODES[fee]) fee = "pod";
    sessionStorage.setItem("pf.fee", fee);
    sessionStorage.setItem("pf.goods", goods ? "1" : "0");
    return { fee: fee, goods: goods, gated: (fee === "pod") || goods };
  })();

  function scenarioMatches(rule) {
    return rule.split(",").every(function (part) {
      part = part.trim();
      var neg = part.charAt(0) === "!";
      if (neg) part = part.slice(1);
      var hit;
      if (part.indexOf("fee:") === 0) {
        hit = part.slice(4).split("|").indexOf(SCENARIO.fee) !== -1;
      } else if (part === "goods") {
        hit = SCENARIO.goods;
      } else if (part === "gated") {
        hit = SCENARIO.gated;
      } else {
        hit = false;
      }
      return neg ? !hit : hit;
    });
  }

  function applyScenario() {
    document.querySelectorAll("[data-when]").forEach(function (el) {
      el.hidden = !scenarioMatches(el.dataset.when);
    });
  }

  /* On-screen chip + picker, so a reviewer can switch mid-walkthrough. */
  function addScenarioChip() {
    if (document.body.classList.contains("index") ||
        document.body.hasAttribute("data-bare")) return;

    var chip = document.createElement("button");
    chip.className = "scen-chip";
    chip.innerHTML = FEE_MODES[SCENARIO.fee].chip +
      (SCENARIO.goods ? ' <b>+ goods</b>' : "");
    chip.addEventListener("click", function () { openScenarioPicker(); });
    document.body.appendChild(chip);
  }

  function openScenarioPicker() {
    var wrap = document.createElement("div");
    wrap.className = "overlay bottom is-open scen-picker";
    wrap.innerHTML =
      '<div class="scrim"></div>' +
      '<div class="panel">' +
        '<div class="grab"></div>' +
        '<div class="eyebrow" style="text-align:center;margin-bottom:4px">Prototype control</div>' +
        '<h2 class="h-sm center" style="margin-bottom:2px">Which scenario?</h2>' +
        '<p class="small center" style="margin:0 0 14px">Set by the virtual host when the parcel is created</p>' +
        '<div class="scen-opts">' +
          Object.keys(FEE_MODES).map(function (k) {
            return '<button data-fee="' + k + '"' +
              (k === SCENARIO.fee ? ' class="is-on"' : "") + '>' +
              FEE_MODES[k].name + "</button>";
          }).join("") +
        "</div>" +
        '<button class="scen-goods' + (SCENARIO.goods ? " is-on" : "") + '" data-goods>' +
          '<span class="switch' + (SCENARIO.goods ? " is-on" : "") + '"></span>' +
          "Goods payment owed to the seller</button>" +
        '<button class="btn btn-primary btn-sm" data-apply style="margin-top:14px">Apply</button>' +
      "</div>";
    document.body.appendChild(wrap);

    var pick = { fee: SCENARIO.fee, goods: SCENARIO.goods };
    wrap.addEventListener("click", function (e) {
      var f = e.target.closest("[data-fee]");
      if (f) {
        pick.fee = f.dataset.fee;
        wrap.querySelectorAll("[data-fee]").forEach(function (b) {
          b.classList.toggle("is-on", b === f);
        });
      }
      if (e.target.closest("[data-goods]")) {
        pick.goods = !pick.goods;
        var g = wrap.querySelector("[data-goods]");
        g.classList.toggle("is-on", pick.goods);
        g.querySelector(".switch").classList.toggle("is-on", pick.goods);
      }
      if (e.target.closest("[data-apply]")) {
        sessionStorage.setItem("pf.fee", pick.fee);
        sessionStorage.setItem("pf.goods", pick.goods ? "1" : "0");
        location.search = "?fee=" + pick.fee + "&goods=" + (pick.goods ? 1 : 0);
      }
      if (e.target.classList.contains("scrim")) wrap.remove();
    });
  }

  /* ------------------------------------------------------------------------
     Navigation
     data-go="earnings.html"  — makes any element behave like a link
     ---------------------------------------------------------------------- */

  function wireNavigation() {
    document.addEventListener("click", function (e) {
      var go = e.target.closest("[data-go]");
      if (go && !e.target.closest("a")) {
        e.preventDefault();
        location.href = go.dataset.go;
      }
    });
  }

  /* ------------------------------------------------------------------------
     Overlays
     data-open="qr"  opens  #qr        data-close closes the nearest overlay
     ?open=qr in the URL opens one straight away (handy for deep links)
     ---------------------------------------------------------------------- */

  function openOverlay(id) {
    var el = document.getElementById(id);
    if (el) el.classList.add("is-open");
  }
  function closeOverlay(el) {
    (el || document.querySelector(".overlay.is-open") || {classList: {remove: function () {}}})
      .classList.remove("is-open");
  }

  function wireOverlays() {
    document.addEventListener("click", function (e) {
      var opener = e.target.closest("[data-open]");
      if (opener) { e.preventDefault(); openOverlay(opener.dataset.open); return; }

      var closer = e.target.closest("[data-close]");
      if (closer) {
        e.preventDefault();
        var ov = closer.closest(".overlay");
        // data-close="somewhere.html" closes and then navigates
        if (closer.dataset.close) { location.href = closer.dataset.close; return; }
        closeOverlay(ov);
        return;
      }

      if (e.target.classList.contains("scrim")) closeOverlay(e.target.closest(".overlay"));
    });

    var pre = new URLSearchParams(location.search).get("open");
    if (pre) openOverlay(pre);
  }

  /* ------------------------------------------------------------------------
     OTP / pin inputs — auto-advance, backspace, paste, then auto-continue.
     Put data-otp on the wrapper; data-otp-go="next.html" to move on when full.
     ---------------------------------------------------------------------- */

  function wireOtp() {
    document.querySelectorAll("[data-otp]").forEach(function (wrap) {
      var boxes = Array.prototype.slice.call(wrap.querySelectorAll("input"));

      function complete() {
        return boxes.every(function (b) { return b.value.length === 1; });
      }
      function finish() {
        var go = wrap.dataset.otpGo;
        var openId = wrap.dataset.otpOpen;
        if (go) { setTimeout(function () { location.href = go; }, 320); }
        else if (openId) { setTimeout(function () { openOverlay(openId); }, 260); }
      }

      // Tapping anywhere in the group lands you on the first empty box.
      wrap.addEventListener("click", function (e) {
        if (e.target.tagName === "INPUT") return;
        (boxes.filter(function (b) { return !b.value; })[0] || boxes[0]).focus();
      });

      boxes.forEach(function (box, i) {
        box.setAttribute("inputmode", "numeric");

        box.addEventListener("input", function () {
          // Fast typing (or autofill) can land several characters in one box —
          // spread the overflow across the boxes that follow.
          var digits = box.value.replace(/\D/g, "").split("");
          box.value = digits.shift() || "";
          digits.forEach(function (d, n) {
            if (boxes[i + 1 + n]) boxes[i + 1 + n].value = d;
          });
          var next = boxes[Math.min(i + Math.max(digits.length, 0) + 1, boxes.length - 1)];
          if (box.value && next) next.focus();
          if (complete()) finish();
        });

        box.addEventListener("keydown", function (e) {
          if (e.key === "Backspace" && !box.value && boxes[i - 1]) boxes[i - 1].focus();
        });

        box.addEventListener("paste", function (e) {
          e.preventDefault();
          var digits = (e.clipboardData.getData("text") || "").replace(/\D/g, "").split("");
          boxes.forEach(function (b, n) { b.value = digits[n] || ""; });
          (boxes[Math.min(digits.length, boxes.length - 1)] || box).focus();
          if (complete()) finish();
        });
      });
    });
  }

  /* ------------------------------------------------------------------------
     Countdown — <span data-countdown="59"></span> ticks down to 0:00
     ---------------------------------------------------------------------- */

  function wireCountdowns() {
    document.querySelectorAll("[data-countdown]").forEach(function (el) {
      var left = parseInt(el.dataset.countdown, 10) || 59;
      function tick() {
        var m = Math.floor(left / 60), s = left % 60;
        el.textContent = "0" + m + ":" + (s < 10 ? "0" : "") + s;
        if (left-- > 0) setTimeout(tick, 1000);
      }
      tick();
    });
  }

  /* ------------------------------------------------------------------------
     Selectable groups — one-of-N choices (transport mode, payout time)
     ---------------------------------------------------------------------- */

  function wireSegments() {
    document.querySelectorAll("[data-segments]").forEach(function (group) {
      group.addEventListener("click", function (e) {
        var seg = e.target.closest(".segment");
        if (!seg) return;
        group.querySelectorAll(".segment").forEach(function (s) { s.classList.remove("is-on"); });
        seg.classList.add("is-on");
      });
    });
  }

  /* ------------------------------------------------------------------------
     Simulated photo capture — tapping an upload tile marks it done
     ---------------------------------------------------------------------- */

  function wireUploads() {
    document.querySelectorAll(".upload").forEach(function (tile) {
      tile.addEventListener("click", function () {
        tile.classList.add("is-done");
        var label = tile.querySelector("[data-upload-label]");
        if (label) label.textContent = "Captured";
      });
    });
  }

  /* ------------------------------------------------------------------------
     Auto-advance screens — <body data-auto="next.html" data-auto-delay="1800">
     Used by the splash and the "wait as we process" states.
     ---------------------------------------------------------------------- */

  function wireAutoAdvance() {
    var to = document.body.dataset.auto;
    if (!to) return;
    setTimeout(function () { location.href = to; },
      parseInt(document.body.dataset.autoDelay, 10) || 1800);
  }


  /* ------------------------------------------------------------------------
     Map — a Mapbox-Streets-alike drawn in SVG so the prototype stays offline
     and dependency-free while showing the intended treatment: road casings,
     a cased route line, origin dot, destination pin and a heading puck.
     Production swaps this for a real Mapbox GL layer; the route and marker
     styling below is what should be carried across.
     ---------------------------------------------------------------------- */

  var MAP_C = {
    land: "#E9E9E4", water: "#A8CDE3", park: "#D6E7C8", build: "#DFDFD9",
    casing: "#D2D6DA", road: "#FFFFFF", arterial: "#FBEEC8", label: "#8C8C86",
    route: "#C2093A", routeCase: "#8E0742", done: "#B9C0C9"
  };

  var ROUTES = {
    // Coordinates sit inside the band that survives the slice crop, so the
    // destination pin is never hidden behind the turn card or the sheet.
    // Leg 1: current position up to the pick-up.
    pickup:  { d: "M118,500 L118,330 L250,322 L250,215", at: [118, 452], end: [250, 215] },
    // Leg 2: pick-up across to the drop-off.
    dropoff: { d: "M250,215 L250,322 L360,330 L366,500", at: [250, 322], end: [366, 500] }
  };

  function mapSvg(leg, arrived) {
    var r = ROUTES[leg] || ROUTES.pickup;
    var puck = arrived ? r.end : r.at;

    function road(d, w) {
      return '<path d="' + d + '" stroke="' + MAP_C.casing + '" stroke-width="' + (w + 4) +
             '" fill="none" stroke-linecap="round"/>' +
             '<path d="' + d + '" stroke="' + MAP_C.road + '" stroke-width="' + w +
             '" fill="none" stroke-linecap="round"/>';
    }

    return '' +
    '<svg class="mapcanvas" viewBox="0 0 412 600" preserveAspectRatio="xMidYMid slice" aria-hidden="true">' +
      '<rect width="412" height="600" fill="' + MAP_C.land + '"/>' +
      '<path d="M300,600 L412,600 L412,430 Q350,470 322,540 Z" fill="' + MAP_C.water + '"/>' +
      '<rect x="10" y="96" width="86" height="104" rx="8" fill="' + MAP_C.park + '"/>' +
      '<g fill="' + MAP_C.build + '">' +
        '<rect x="140" y="330" width="52" height="40" rx="3"/>' +
        '<rect x="278" y="180" width="46" height="58" rx="3"/>' +
        '<rect x="40" y="360" width="40" height="66" rx="3"/>' +
        '<rect x="286" y="360" width="54" height="44" rx="3"/>' +
        '<rect x="150" y="180" width="60" height="42" rx="3"/>' +
      '</g>' +

      // Arterial, then the street grid.
      '<path d="M0,214 L412,196" stroke="' + MAP_C.casing + '" stroke-width="18" fill="none"/>' +
      '<path d="M0,214 L412,196" stroke="' + MAP_C.arterial + '" stroke-width="14" fill="none"/>' +
      road("M0,146 L412,132", 9) +
      road("M0,300 L412,292", 9) +
      road("M0,486 L412,494", 9) +
      road("M118,0 L118,600", 9) +
      road("M250,0 L250,600", 9) +
      road("M366,0 L366,600", 9) +
      road("M0,560 L412,392", 7) +

      '<text x="20" y="152" font-size="11" fill="' + MAP_C.label + '" font-family="inherit">Uhuru Park</text>' +
      '<text x="140" y="196" font-size="10" fill="' + MAP_C.label + '" font-family="inherit">Ngong Road</text>' +
      '<text x="272" y="420" font-size="10" fill="' + MAP_C.label + '" font-family="inherit">River Road</text>' +

      // Route: casing under fill, exactly as a Mapbox line layer pair.
      '<path d="' + r.d + '" stroke="' + MAP_C.routeCase + '" stroke-width="12" fill="none"' +
        ' stroke-linecap="round" stroke-linejoin="round" opacity=".9"/>' +
      '<path d="' + r.d + '" stroke="' + MAP_C.route + '" stroke-width="7" fill="none"' +
        ' stroke-linecap="round" stroke-linejoin="round"/>' +

      // Destination pin.
      '<g transform="translate(' + r.end[0] + ',' + r.end[1] + ')">' +
        '<ellipse cx="0" cy="3" rx="9" ry="3.5" fill="rgba(0,0,0,.18)"/>' +
        '<path d="M0,0 C-9,-11 -13,-16 -13,-22 A13,13 0 1 1 13,-22 C13,-16 9,-11 0,0 Z" fill="' + MAP_C.route + '"/>' +
        '<circle cx="0" cy="-22" r="5" fill="#fff"/>' +
      '</g>' +

      // Runner puck with heading cone.
      '<g transform="translate(' + puck[0] + ',' + puck[1] + ')">' +
        '<circle r="26" fill="#2E7FA8" opacity=".14"/>' +
        '<path d="M-13,-6 L13,-6 L0,-30 Z" fill="#2E7FA8" opacity=".28"/>' +
        '<circle r="9.5" fill="#fff"/>' +
        '<circle r="6.5" fill="#2E7FA8"/>' +
      '</g>' +
    '</svg>' +
    '<span class="mapnote">Map placeholder &middot; Mapbox GL in production</span>';
  }

  function renderMaps() {
    document.querySelectorAll("[data-map]").forEach(function (el) {
      el.insertAdjacentHTML("afterbegin", mapSvg(el.dataset.map, el.hasAttribute("data-arrived")));
    });
  }

  /* ------------------------------------------------------------------------
     Proof ticker — rotates the "someone just earned" lines so the social
     evidence feels live rather than static copy.
     ---------------------------------------------------------------------- */

  function wireTickers() {
    document.querySelectorAll("[data-ticker]").forEach(function (wrap) {
      var items = wrap.querySelectorAll(".ticker-item");
      if (items.length < 2) return;
      var at = 0;
      setInterval(function () {
        items[at].classList.remove("is-on");
        at = (at + 1) % items.length;
        items[at].classList.add("is-on");
      }, parseInt(wrap.dataset.ticker, 10) || 3200);
    });
  }


  /* ------------------------------------------------------------------------
     Panel swap — lets one sheet hold two paths without navigating away.
     [data-panels] wraps them, [data-panel-id] marks each, [data-panel] switches.
     ---------------------------------------------------------------------- */

  function wirePanels() {
    document.addEventListener("click", function (e) {
      var t = e.target.closest("[data-panel]");
      if (!t) return;
      var group = t.closest("[data-panels]");
      if (!group) return;
      e.preventDefault();
      group.querySelectorAll("[data-panel-id]").forEach(function (p) {
        p.hidden = p.dataset.panelId !== t.dataset.panel;
      });
    });
  }

  /* ------------------------------------------------------------------------
     Sticky CTA — only surfaces once the in-page primary button scrolls away,
     so short screens never show the same action twice.
     ---------------------------------------------------------------------- */

  function wireStickyCta() {
    var sticky = document.querySelector("[data-cta-sticky]");
    var watch = document.querySelector("[data-cta-watch]");
    if (!sticky || !watch || !window.IntersectionObserver) return;

    // Scrolling happens inside .screen, not the viewport, so that is the root.
    var root = watch.closest(".screen") || null;

    sticky.classList.add("is-idle");
    new IntersectionObserver(function (entries) {
      sticky.classList.toggle("is-idle", entries[0].isIntersecting);
    }, { root: root, threshold: 0 }).observe(watch);
  }

  /* ------------------------------------------------------------------------
     Toggles — the notify-me switch on the empty state
     ---------------------------------------------------------------------- */

  function wireSwitches() {
    document.querySelectorAll(".switch").forEach(function (sw) {
      sw.addEventListener("click", function () {
        sw.classList.toggle("is-on");
        var say = document.getElementById(sw.dataset.says || "");
        if (say) say.textContent = sw.classList.contains("is-on")
          ? say.dataset.on || say.textContent
          : say.dataset.off || say.textContent;
      });
    });
  }

  /* ------------------------------------------------------------------------
     Prototype chrome — hotspot reveal, index link, keyboard shortcuts
     ---------------------------------------------------------------------- */

  function addProtoBar() {
    if (document.body.classList.contains("index") || document.body.hasAttribute("data-bare")) return;
    var bar = document.createElement("div");
    bar.className = "proto-bar";
    bar.innerHTML =
      '<a href="index.html">&#8592; All screens</a>' +
      '<span><kbd>h</kbd> hotspots</span>' +
      '<span><kbd>&#8592;</kbd> back</span>';
    document.body.appendChild(bar);

    // Phone-sized viewports get a button instead — no keyboard to shortcut with.
    var home = document.createElement("a");
    home.className = "proto-home";
    home.href = "index.html";
    home.setAttribute("aria-label", "All screens");
    home.innerHTML = "&#9776;";
    document.body.appendChild(home);
  }

  /* Exposed so sender.js can re-render icons in markup it injects. */
  window.PinnedProto = { renderIcons: renderIcons };

  function wireKeys() {
    document.addEventListener("keydown", function (e) {
      if (e.target.matches("input, textarea")) return;
      if (e.key === "h") document.body.classList.toggle("show-hotspots");
      if (e.key === "Escape") closeOverlay();
      if (e.key === "ArrowLeft") history.back();
      if (e.key === "i") location.href = "index.html";
    });
  }

  /* ---------------------------------------------------------------------- */

  document.addEventListener("DOMContentLoaded", function () {
    applyScenario();
    renderStatusBars();
    renderMaps();
    renderIcons();
    wireNavigation();
    wireOverlays();
    wireOtp();
    wireCountdowns();
    wireSegments();
    wireUploads();
    wireTickers();
    wireStickyCta();
    wireSwitches();
    wirePanels();
    wireAutoAdvance();
    addProtoBar();
    /* The scenario chip is runner-only: a virtual host sets a trip-fee mode there.
       On the sender side the equivalent choice is made in the send itself
       (pay-on-delivery, j3-01), so the chip has nothing to switch. */
    wireKeys();
  });
})();
