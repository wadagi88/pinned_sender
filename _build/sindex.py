# -*- coding: utf-8 -*-
import sys, os, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sslib import f, OUT, V, SLUG, NUM, ORDER

# Every screen sits in exactly one group. Two of them are the flows that matter
# — a send, and getting an account — and the rest are arranged by who is doing
# the thing rather than by which journey they were drawn in.
SECTIONS = [
 ("1", "The send", "An individual has a thing in their hand, so the route comes first. Brought into line with "
  "the live sender, 2026-11-24. "
  "map settles both ends, size and speed settle the price, one screen takes the sender and the money, and "
  "booked tells you what to actually do next.",
  [("j1-01", "Splash", "The carousel, back from retirement"),
   ("j1-02", "The map", "One field an end, mode derived"),
   ("j1-04", "Size &amp; speed", "Ends on the price"),
   ("j1-05", "Details &amp; pay", "Myself or a business, then the code"),
   ("j9-18", "Details &amp; pay &mdash; signed in", "Verified, and who pays on collection"),
   ("j1-08", "Booked", "Label it, walk there, open the bay")]),

 ("2", "Getting an account", "Two doors and no code screens: the field that asked for the number grows "
  "the box. An individual becomes a business on one screen, keeping the number and the history.",
  [("j0-01", "Log in", "Two audiences, code inline"),
   ("j0-03", "Create account", "Name, number, code, done"),
   ("j0-04", "Create &mdash; a business", "Four things and a pin"),
   ("j8-01", "Account &mdash; individual", "Upgrade up front, log out at the foot"),
   ("j8-03", "Become a business", "One screen, prefilled, history kept"),
   ("j9-12", "Activity", "What the account did, not what moved")]),

 ("3", "Sending options", "The door origin, and the ways a send goes wrong. Parcels is one screen with "
  "three tabs that switch in place.",
  [("j2-01", "From my location", "Located, pre-filled, editable"),
   ("j2-03", "Size &amp; speed &mdash; door", "Every size: no bay to fit"),
   ("j2-04", "Details &amp; pay &mdash; door", "M-Pesa, and the number is a field"),
   ("j2-05", "Pickup requested", "Label it, watch him come, read the code"),
   ("j2-06", "Runner on the way", "Live position, pickup code"),
   ("j2-07", "Verify runner", "Plate and assignment, before you let go"),
   ("j2-08", "In transit", "Shared tracking"),
   ("j4-01", "Parcels", "All, Incoming and Sent &mdash; one screen"),
   ("j7-01", "At risk", "26 hours, and what ends it"),
   ("j7-02", "Return", "Set against what she already owes"),
   ("j7-03", "Returned to you", "A fresh PIN at your own Pod"),
   ("j7-06", "Cancel and refund", "Free until a runner lifts it"),
   ("j7-07", "Not live here yet", "A guard, not a broken quote"),
   ("j7-08", "Offline", "Codes were issued at booking")]),

 ("4", "Receiving options", "The same app from the other end. A signed-up receiver sees it arrive; "
  "everyone else keeps the SMS and the public page.",
  [("j3-03", "Incoming", "It appears without an SMS"),
   ("j3-04", "Code held", "Blurred, with the amount owed"),
   ("j3-05", "Pay to release", "Trip fee and goods, separately"),
   ("j3-06", "M-Pesa request", "Waiting on the STK push"),
   ("j3-07", "Code released", "Generated on release, not at booking"),
   ("j3-08", "Delivered", "Receipt. No rating, ever."),
   ("j4-02", "PIN and countdown", "Free storage, then Ksh 50/hr"),
   ("j4-03", "At the Pod", "Keypad or QR"),
   ("j4-04", "Collected", "And an invitation to send back"),
   ("j4-05", "Storage charging", "The debt in gold, the clock in amber"),
   ("j4-06", "SMS &mdash; no account", "The PIN is in the message"),
   ("j4-07", "Public page (web)", "No login, with Use app"),
   ("j4-08", "Claim in the app", "Matched on phone number"),
   ("j9-19", "Confirm your address", "Theirs to move, within 500 m"),
   ("j7-04", "Report a problem", "Five ways it goes wrong"),
   ("j7-05", "Under investigation", "Charges stop while it is open")]),

 ("5", "Business and station", "One work home for both, because the difference between them is what they "
  "are asked, not where they live. The station is a card on that home, not a second app. Reports and money "
  "sit in the account, where you go looking for them.",
  [("j5-01", "Work home", "Who you are, what needs you, what is moving"),
   ("j5-03", "Batch", "One pickup, several receivers"),
   ("j5-04", "A row", "Everything that can differ, on one row"),
   ("j5-05", "Review", "Everyone in it, and the labelling"),
   ("j5-06", "Pay for the batch", "Covered, or now"),
   ("j5-07", "Codes", "One code per parcel, to write on"),
   ("j3-02", "Booked, they owe", "The sender&rsquo;s side of a held code"),
   ("j6-02", "Check parcels in", "Scan, or type the five characters"),
   ("j6-05", "Station report", "Single series, peak labelled"),
   ("j6-06", "Earnings", "What settles Friday"),
   ("j6-07", "Settlement", "Worked out after the customer price"),
   ("j9-17", "Account &mdash; business", "Its own, not the individual&rsquo;s"),
   ("j9-14", "Delivery bills", "Only covered trips reach a bill"),
   ("j9-15", "Branches and staff", "Where you send from, and who may"),
   ("j9-16", "Insights", "Including what is costing you time")]),

 ("6", "Notifying a customer", "A business and a station do not send &mdash; they <b>notify</b>. The goods "
  "are already theirs, or already in their care, so the person comes first and the route comes last: the "
  "receiver may be the one who picks it.",
  [("j9-04", "Notify &mdash; business", "From, receiver, where, size, money"),
   ("j9-05", "Notify &mdash; station", "Four fields: it is someone else&rsquo;s parcel"),
   ("j9-08", "Notified", "And who is waiting on whom"),
   ("j9-03", "The board", "Four states, one screen"),
   ("j9-21", "What you can still change", "Three windows, and why each is open"),
   ("j9-22", "Confirm the goods money", "Only the seller can see their own till"),
   ("j9-20", "SMS &mdash; goods to accept", "The amount before the link")]),

 ("7", "What every type gets", "Three things above every home, for an individual, a business and a station "
  "alike.",
  [("j9-09", "Verify &mdash; scan or type", "One or the other, never both at once"),
   ("j9-10", "Verify &mdash; confirmed", "Him, what he is here for, the code"),
   ("j9-11", "Check price", "Nothing booked, nobody told"),
   ("j9-13", "Notifications", "Where the bell goes")]),
]

# every screen exactly once, and nothing left off
placed = [sid for _, _, _, items in SECTIONS for sid, _, _ in items]
missing = sorted(set(SLUG) - set(placed))
dupes = sorted(s for s in set(placed) if placed.count(s) > 1)
if missing or dupes:
    raise SystemExit("board: missing %s, duplicated %s" % (missing, dupes))

def grid(items):
    return "\n".join(
        '    <a class="thumb" href="{h}">'
        '<span class="dev"><iframe src="{h}" loading="lazy" scrolling="no" tabindex="-1" '
        'aria-hidden="true" title=""></iframe><span class="hit"></span></span>'
        '<span class="cap"><b><span class="no">{n}</span>{t}</b><span>{s}</span>'
        '<span class="id">{i}</span></span></a>'
        .format(h=f(sid), t=t, s=sub, i=sid, n=NUM[sid]) for sid, t, sub in items)

rows = "\n\n".join(
    '  <h2><span class="n">%s</span> %s <span class="count">%d screens</span></h2>\n'
    '  <p class="note">%s</p>\n  <div class="board">\n%s\n  </div>'
    % (n, title, len(items), note, grid(items)) for n, title, note, items in SECTIONS)

html = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>PinnedFlow &mdash; Sender prototype</title>
<link rel="stylesheet" href="assets/app.css?v={v}">
</head>
<body class="index">
<div class="index-wrap">

  <h1>PinnedFlow &mdash; sender prototype</h1>
  <p class="lede">
    A clickable simulation of the unified sender app, rebuilt in HTML. {nscreens} screens, sharing a
    stylesheet with the runner prototype so the two surfaces stay one family. No data and no backend &mdash;
    every screen is real markup you can edit. Press <code>h</code> on any screen to highlight its tappable
    areas, <code>&#8592;</code> to go back, <code>i</code> to come back here.
  </p>

  <h2><span class="n plain">&#9873;</span> Pointing at a screen</h2>
  <p class="sublede">
    Every screen carries a <b>number</b> &mdash; on its caption here, and on the screen itself, top-left,
    outside the phone. Say &ldquo;<b>41</b>, move the price above the fold&rdquo; and there is no ambiguity.
    The numbers are <b>append-only</b>: a new screen takes the next free one rather than pushing everyone
    along, so a note written today still points at the same screen next week. That is also why a late
    addition can sit out of sequence on the board.
  </p>

  <h2><span class="n plain">&#9654;</span> Start here</h2>
  <div class="jrow">
    <a href="{splash}"><span class="kicker">Not signed in</span><b>First send, no account</b><span>Splash &rarr; map &rarr; size &amp; speed &rarr; a number and a code &rarr; booked</span></a>
    <a href="{signedin}"><span class="kicker">Signed in</span><b>Sending again</b><span>Signed in, the sender block collapses to a verified row</span></a>
    <a href="{login}"><span class="kicker">Account</span><b>Get an account</b><span>From the map&rsquo;s Account tab &rarr; sign in or sign up</span></a>
    <a href="{biz}"><span class="kicker">Business</span><b>Send a batch</b><span>One pickup &rarr; a row each &rarr; price &rarr; codes</span></a>
    <a href="{station}"><span class="kicker">Station</span><b>Check parcels in</b><span>Scan them in &rarr; notify &rarr; the server builds the trip</span></a>
    <a href="{notify}"><span class="kicker">Business</span><b>Notify a customer</b><span>One screen: from &rarr; receiver &rarr; where &rarr; size &rarr; money</span></a>
  </div>

  <h2><span class="n plain">&#9776;</span> One shell, three bodies</h2>
  <p class="sublede">
    An individual composes, so <b>Send</b> is their home and the map is it. A business and a station work a
    queue, so their home is the queue and the composer is a tab &mdash; and it opens <b>Notify</b>, not Send,
    because the goods are already theirs. The route, the size and the four codes never fork.
  </p>
  <div class="law">
    <div class="lawrow"><span class="t">Individual</span><span class="k">Send &middot; Parcels &middot; Account</span></div>
    <div class="lawrow"><span class="t">Business sender</span><span class="k">Work &middot; Notify &middot; Parcels &middot; Account</span></div>
    <div class="lawrow"><span class="t">Parcel handler</span><span class="k">Station &middot; Notify &middot; Parcels &middot; Account</span></div>
  </div>
  <p class="note" style="border-left-color:#C0DB87">
    An individual is never asked who pays &mdash; they pay now. Pay on delivery and <b>covered</b> are
    capabilities of an account that has a bill, and a handler never carries goods money, because the goods
    are somebody else&rsquo;s.
  </p>

  <h2><span class="n plain">&#8644;</span> Four modes, two questions</h2>
  <p class="sublede">
    Nobody picks a mode from a list. Both ends answer the same question &mdash; <b>a Pod, or an address?</b>
    &mdash; and the mode is whatever the pair adds up to. There are no tabs: the mode comes from <i>what you
    put in each field</i>. Shape says which end (a filled dot starts, a ring lands); <b>colour says which
    end, not which network</b> &mdash; green From, orange To &mdash; which is how live reads.
    <b>&ldquo;Doorstep&rdquo; is the noun; &ldquo;At their door&rdquo; is the tab.</b> Deliberately different.
  </p>
  <div class="law">
    <div class="lawrow"><span class="pair"><span class="mk mk-from net-locker"></span><span class="arr">&rarr;</span><span class="mk mk-to net-locker"></span></span><span class="t">Pod to Pod</span><span class="k">pod_to_pod</span></div>
    <div class="lawrow"><span class="pair"><span class="mk mk-from net-locker"></span><span class="arr">&rarr;</span><span class="mk mk-to net-runner"></span></span><span class="t">Pod to Doorstep</span><span class="k">pod_to_user</span></div>
    <div class="lawrow"><span class="pair"><span class="mk mk-from net-runner"></span><span class="arr">&rarr;</span><span class="mk mk-to net-locker"></span></span><span class="t">Pickup to Pod</span><span class="k">user_to_pod</span></div>
    <div class="lawrow"><span class="pair"><span class="mk mk-from net-runner"></span><span class="arr">&rarr;</span><span class="mk mk-to net-runner"></span></span><span class="t">Doorstep to Doorstep</span><span class="k">user_to_user</span></div>
  </div>
  <p class="note" style="border-left-color:#C0DB87">
    Underscores, not hyphens &mdash; a hyphen silently skipped the door uplift on the web and under-priced
    every pod-to-door quote.
  </p>

  <h2><span class="n plain">&#164;</span> Money says which kind it is</h2>
  <p class="sublede">
    Two payments never share a highlight, so nobody has to ask &ldquo;KES 2,400 for what?&rdquo;. The colour
    is the answer before the label is read.
  </p>
  <div class="law">
    <div class="lawswatch trip"><span class="sw"></span><span class="tx"><b>Trip side</b><span>the fee, storage, a return leg</span></span></div>
    <div class="lawswatch goods"><span class="sw"></span><span class="tx"><b>Goods</b><span>owed to a seller, paid to their till</span></span></div>
    <div class="lawswatch total"><span class="sw"></span><span class="tx"><b>A settled total</b><span>paid, or coming back</span></span></div>
  </div>

  <h2><span class="n plain">&#9881;</span> What makes a parcel float</h2>
  <p class="sublede">
    <b>Address known + goods off.</b> The trip-fee mode gates nothing on its own. An individual is never
    gated &mdash; whoever is paying, once the address is known the trip schedules, and the receiver&rsquo;s
    page is where they track, pay and refine rather than a gate. A <b>business sender with goods on</b> is
    the one case that waits, because the receiver is being asked to owe somebody money they never agreed to.
  </p>
  <p class="note" style="border-left-color:#E4955F">
    A parcel that has not floated is <b>not</b> &ldquo;created and fine&rdquo;. It is one of two different
    problems &mdash; nobody has said where it goes, or nobody has agreed to the goods &mdash; and the board
    says which, because they are chased differently.
    <b>Ahead of production:</b> main still gates individuals on pay-on-delivery; the business half is
    unmerged; the individual half is built nowhere.
  </p>

  <h2><span class="n plain">&#128274;</span> The four codes, and the one hold</h2>
  <p class="note" style="border-left-color:#E4955F">
    <b>Parcel code</b> &mdash; public, written on the parcel, opens nothing &middot;
    <b>Pickup code</b> &mdash; sender&rsquo;s, proves a runner may collect, <b>never held</b> &middot;
    <b>Collection PIN</b> &mdash; receiver&rsquo;s, opens the destination bay, expires with free storage &middot;
    <b>Handover code</b> &mdash; receiver&rsquo;s, and the only one ever withheld:
    <code>code_held? == trip_fee_due? || goods_owed? || extension_payment_due?</code>.
    Generated on release, not at booking. Never cache it, never derive it client-side, and never apply the
    hold to the other three. <b>Anything outstanding holds it</b> &mdash; <code>pay_now + goods</code> and
    <code>covered + goods</code> hold the code too, so the hold is not a property of the fee mode alone.
  </p>

{rows}

  <h2><span class="n plain">&#167;</span> Reading this against the spec</h2>
  <p class="note">
    These are the screens, not the contract. Surfaces, state rules, the 21-state machine behind the 13
    app-facing labels, and the open questions live in <b>~/pinned-docs/SENDER_APP_SPEC.md</b>. Where a
    screen and the spec disagree, the spec wins.
  </p>

</div>
<script src="assets/app.js?v={v}"></script>
<script src="assets/sender.js?v={v}"></script>
</body>
</html>
'''.format(v=V, nscreens=len(placed), splash=f("j1-01"), signedin=f("j1-05"),
           login=f("j0-01"), biz=f("j5-03"), station=f("j6-02"),
           notify=f("j9-04"), rows=rows)

io.open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(html)
print("index written ·", len(placed), "screens in", len(SECTIONS), "groups")
