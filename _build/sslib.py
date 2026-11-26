# -*- coding: utf-8 -*-
"""Emit the PinnedFlow sender prototype in the runner prototype's vocabulary."""
import io, os, re

OUT = os.environ.get("PROTO_OUT") or os.path.abspath(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
V = "43"   # bump whenever app.css or sender.js changes, or browsers serve the old one

SLUG = {
 "j0-01":"login","j0-03":"signup","j0-04":"signup-business",
 "j1-01":"first-run","j1-02":"map","j1-04":"size-speed","j1-05":"create-account",
 "j1-08":"booked","j2-01":"from-my-location","j2-03":"size-speed","j2-04":"receiver-pay",
 "j2-05":"pickup-requested","j2-06":"runner-coming","j2-07":"verify-runner","j2-08":"in-transit",
 "j3-02":"booked-owed","j3-03":"incoming","j3-04":"code-held",
 "j3-05":"pay-to-release","j3-06":"mpesa","j3-07":"code-released","j3-08":"delivered",
 "j4-01":"ready-to-collect","j4-02":"pin","j4-03":"at-the-pod","j4-04":"collected",
 "j4-05":"storage-charging","j4-06":"sms","j4-07":"public-page","j4-08":"claim","j5-01":"work-home","j5-03":"manifest","j5-04":"fix-row","j5-05":"review",
 "j5-06":"pay-on-account","j5-07":"codes","j6-02":"check-in","j6-05":"station-report","j6-06":"earnings","j6-07":"settlement",
 "j7-01":"at-risk","j7-02":"return","j7-03":"returned","j7-04":"report-problem",
 "j7-05":"investigation","j7-06":"cancel-refund","j7-07":"not-live-here","j7-08":"offline",
 "j8-01":"account","j8-03":"business-details","j9-03":"parcel-board","j9-04":"notify-who",
 "j9-05":"notify-who-handler","j9-08":"notified",
 "j9-09":"verify-scan","j9-10":"verify-confirmed","j9-11":"check-price","j9-12":"activity",
 "j9-13":"notifications","j9-14":"delivery-bills","j9-15":"branches-staff","j9-16":"insights","j9-17":"business-account","j9-18":"details-signed-in","j9-19":"confirm-address","j9-20":"sms-accept","j9-21":"still-changeable","j9-22":"goods-confirm",
}
def f(sid): return "%s-%s.html" % (sid, SLUG[sid])

# ── the numbers you point at ─────────────────────────────────────────────────
# Review happens by number ("change 42"), so a number has to mean the same
# screen tomorrow as it did when the note was written. ORDER is therefore
# APPEND-ONLY: a new screen takes the next free number wherever it lands on the
# board. The board may then read out of sequence — that is the price of the
# number being worth writing down, and the id is printed beside it either way.
ORDER = [
 "j1-01", "j1-02", "j1-04", "j1-05", "j1-06", "j1-07", "j1-08", "j1-09", "j9-01", "j0-01",
 "j0-02", "j0-03", "j0-04", "j0-05", "j8-01", "j8-02", "j8-03", "j8-04", "j8-05", "j9-12",
 "j2-01", "j2-03", "j2-04", "j2-05", "j2-06", "j2-07", "j2-08", "j3-01", "j3-02", "j7-01",
 "j7-02", "j7-03", "j7-06", "j7-07", "j7-08", "j4-09", "j4-10", "j3-03", "j3-04", "j3-05",
 "j3-06", "j3-07", "j3-08", "j4-01", "j4-02", "j4-03", "j4-04", "j4-05", "j4-06", "j4-07",
 "j4-08", "j7-04", "j7-05", "j5-01", "j5-02", "j5-03", "j5-04", "j5-05", "j5-06", "j5-07",
 "j5-08", "j5-09", "j6-01", "j6-02", "j6-03", "j6-04", "j6-05", "j6-06", "j6-07", "j9-14",
 "j9-15", "j9-16", "j9-04", "j9-05", "j9-06", "j9-07", "j9-08", "j9-02", "j9-03", "j9-09",
 "j9-10", "j9-11", "j9-13",
"j9-17", "j9-18", "j9-19", "j9-20", "j9-21", "j9-22",
]
NUM = {sid: i + 1 for i, sid in enumerate(ORDER)}
assert len(NUM) == len(ORDER), "a screen is numbered twice"

# Screens taken out in the 2026-10-01 review. They keep their numbers forever —
# a retired number is never handed to a new screen, so an old note can always be
# resolved, even if the answer is "that screen is gone and here is why".
RETIRED = {
 "j0-02": "code entry is inline on j0-01 now",
 "j0-05": "it was a note to ourselves, not a screen",
 "j1-06": "code entry is inline on 4",
 "j1-07": "signed-in is a state of 4, not a screen",
 "j1-09": "folded into 7 — booked now carries the walk and the bay",
 "j3-01": "the merged notify screen (73) covers it",
 "j4-09": "All is a tab of 38, switched in place",
 "j4-10": "Sent is a tab of 38, switched in place",
 "j5-02": "batch is a toggle on Send now / Notify, not a fork",
 "j5-08": "parcel information lives on the board (75)",
 "j5-09": "who-pays is a section of the merged notify screen (73)",
 "j6-01": "the station is a button on the shared work home (54)",
 "j6-03": "building a trip is the server's job, not a surface",
 "j6-04": "assigning a runner is the server's job, not a surface",
 "j8-02": "the advantages are summarised during onboarding",
 "j8-04": "merged into one business-details screen (67)",
 "j8-05": "redundant with the work home (54)",
 "j9-01": "signing in mid-send is handled in place on 4",
 "j9-02": "send-as is a row on the merged notify screen (73)",
 "j9-06": "merged into 73",
 "j9-07": "merged into 73",
}

def num(sid): return NUM.get(sid, 0)

def screentag(sid, title):
    """Chrome, not app UI: it sits outside the phone frame, so it can never be
    mistaken for something the product itself shows."""
    return ('<div class="screentag" data-screentag><b>@N@</b>'
            '<span class="t">@T@</span><span class="i">@I@</span></div>\n'
            .replace("@N@", str(num(sid))).replace("@T@", title).replace("@I@", sid))


_written = []
def screen(sid, title, body, tabbar_name=None, dark_status=False, account=None, tabs="ind"):
    sb = '<div data-statusbar%s></div>' % (" data-dark" if dark_status else "")
    html = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            '<title>%s &middot; PinnedFlow Sender</title>\n'
            '<link rel="stylesheet" href="assets/app.css?v=%s">\n</head>\n'
            '<body class="device">\n%s\n<div class="phone">\n  %s\n\n%s\n%s</div>\n\n'
            '<script src="assets/app.js?v=%s"></script>\n'
            '<script src="assets/sender.js?v=%s"></script>\n</body>\n</html>\n'
            % (title, V, screentag(sid, title), sb, body,
               tabbar(tabbar_name, kind=tabs, account=account) if tabbar_name else "", V, V))
    io.open(os.path.join(OUT, f(sid)), "w", encoding="utf-8").write(html)
    _written.append((sid, title))

def ico(n, style=""):
    return '<i data-icon="%s"%s></i>' % (n, ' style="%s"' % style if style else "")

# ── chrome ───────────────────────────────────────────────────────────────────
def appbar(title, back=None, right=""):
    b = ('<a class="back" href="%s" aria-label="Back">%s</a>' % (back, ico("back"))) if back else ""
    r = ('<span class="pink bold" style="font-size:13.5px">%s</span>' % right) if right else ""
    return ('  <div class="appbar between">\n    <div class="row gap-12">%s'
            '<h1 class="h-md">%s</h1></div>%s\n  </div>\n' % (b, title, r))

def tabbar(active, kind="ind", account=None):
    """Three tab bars, because there are three jobs. The individual composes,
    so Send is their home; the other two work a queue, so their home is the
    queue and the composer is a tab of its own — and what it opens is Notify,
    not Send, because the goods are already theirs (V2-D1)."""
    sets = {
      "ind": [("grid", "Send", f("j1-02")), ("package", "Parcels", f("j4-01")),
              ("person", "Account", account or f("j8-01"))],
      "biz": [("chart", "Work", f("j5-01")), ("bellplus", "Notify", f("j9-04")),
              ("package", "Parcels", f("j9-03")), ("person", "Account", f("j9-17"))],
      "han": [("chart", "Work", f("j5-01")), ("bellplus", "Notify", f("j9-05")),
              ("package", "Parcels", f("j9-03")), ("person", "Account", f("j9-17"))],
    }
    out = []
    for icn, lab, href in sets[kind]:
        if lab == active: out.append('    <a class="is-on" href="%s">%s %s</a>' % (href, ico(icn), lab))
        else: out.append('    <a href="%s" aria-label="%s">%s</a>' % (href, lab, ico(icn)))
    return '  <nav class="tabbar">\n%s\n  </nav>\n' % "\n".join(out)

def topbar():
    """Two words beat two icons nobody could name. The bell keeps its glyph,
    because that one everybody can name. The wordmark is the mark and the
    name; FLOW was a second thing to read in the corner of every screen."""
    return ('  <div class="topbar">'
            '<span class="wm"><span class="mark">@MARK@</span><b>Pinned</b></span>'
            '<a class="tbw" href="@VERIFY@">Verify</a>'
            '<a class="tbw" href="@PRICE@">Check price</a>'
            '<a class="tb bell" href="@BELL@" aria-label="Notifications">@BI@<i class="dot"></i></a>'
            '</div>\n'
            .replace("@MARK@", ico("pin", "width:15px"))
            .replace("@VERIFY@", f("j9-09")).replace("@PRICE@", f("j9-11"))
            .replace("@BELL@", f("j9-13")).replace("@BI@", ico("bell", "width:19px")))

def inpage_tabs(items, active):
    """Four tabs that were four pages. One page, four panels, switched in
    place: less to build, one set of calls, and no white flash between taps."""
    return ('  <div class="ptabs four" data-pick-group>%s</div>\n'
            % "".join('<button type="button" class="ptab%s" data-pick-one="%s" data-shows="%s" '
                      'aria-pressed="%s">%s <b>%s</b></button>'
                      % (" is-on" if key == active else "", key, key,
                         "true" if key == active else "false", lab, n)
                      for key, lab, n in items))

def tabpanel(key, inner, on=False):
    return '<div data-pick-panel="%s" class="tabpanel"%s>%s</div>' % (key, "" if on else " hidden", inner)

def inline_code(label, fid, value="", sent_to="0720 *** 991", cta="Send me a code"):
    """A number and the code it was sent are one question in two halves. The
    box grows under the field that caused it; the screen never changes."""
    return ('<div data-inline-code>%s'
            '<button type="button" class="btn btn-quiet btn-sm" data-send-code '
            'style="margin-top:9px">%s</button>'
            '<div class="inlinecode" data-code-box hidden>'
            '<div class="otp">%s</div>'
            '<p class="hint">Sent to <b>%s</b> &middot; '
            '<button type="button" class="linkbtn" data-send-code>change the number</button></p>'
            '</div></div>'
            % (phone_field(label, fid, value), cta,
               "".join('<input aria-label="Digit %d" value="">' % (i + 1) for i in range(6)),
               sent_to))

def mpesa_cta(amount, href, number="0720 952 991", label="Pay and book"):
    """The push goes to a number the sender may have mistyped, so the number
    is a field rather than a sentence, and M-Pesa looks like M-Pesa."""
    return ('<div class="mpesa"><div class="hd"><span class="logo">M-PESA</span>'
            '<span class="k">The request goes to this number</span></div>'
            '<div class="row2"><input value="%s" aria-label="M-Pesa number" inputmode="tel"></div>'
            '<p class="note">You will get a prompt on that phone. Nothing is charged until you enter '
            'your PIN.</p></div>'
            '<div style="margin-top:10px">%s</div>'
            % (number, btn("%s &middot; Ksh %s" % (label, amount), href, icon="card")))

# ── the web modal's form language ───────────────────────────────────────────
# Ported from the built notify modal on the web. The rule it is built on: the
# section heading does the labelling, so the control never repeats it. A
# control that reads "Trip" and then "Covered by business" has said the same
# thing twice, and the heading above it already said which question this is.

def fsec(text):
    return '<p class="fsec">@T@</p>'.replace("@T@", text)

def flab(text):
    return '<p class="flab">@T@</p>'.replace("@T@", text)

def boxicon(scale=1.0):
    """The size options wear a box, the way the web's do — and it grows with
    the size it names, so the list reads before it is read."""
    w = 13 + 9 * scale
    return ('<svg viewBox="0 0 24 24" width="@W@" height="@W@" aria-hidden="true">'
            '<path d="M12 2.6 21.4 7 12 11.4 2.6 7z" fill="#E88AB4"/>'
            '<path d="M2.6 7 12 11.4V21.4L2.6 17z" fill="#C2095A"/>'
            '<path d="M21.4 7 12 11.4V21.4L21.4 17z" fill="#9A0748"/></svg>'
            .replace("@W@", "%.0f" % w))

def dropdown(placeholder, options, panel=False, label=None):
    """options: [(value, title, desc, meta, icon_html)]. Nothing is selected on
    open — the placeholder is the question, asked once."""
    rows = []
    for value, title, desc, meta, icon in options:
        rows.append(
            '<button type="button" class="ddopt" data-dd-opt="@V@" data-dd-label="@L@">'
            '@IC@<span class="tx"><b>@T@</b>@D@</span>@M@</button>'
            .replace("@V@", value)
            .replace("@L@", (label or title) if False else title)
            .replace("@IC@", '<span class="ic">%s</span>' % icon if icon else "")
            .replace("@T@", title)
            .replace("@D@", '<span>%s</span>' % desc if desc else "")
            .replace("@M@", '<span class="meta">%s</span>' % meta if meta else ""))
    return ('<div class="dd" data-dd@P@>'
            '<button type="button" class="ddtrigger" data-dd-toggle aria-expanded="false" '
            'aria-haspopup="listbox"><span class="v" data-dd-value>@PH@</span>'
            '<span class="cv">@CV@</span></button>'
            '<div class="ddlist" data-dd-list hidden role="listbox">@ROWS@</div></div>'
            .replace("@P@", " data-dd-panel" if panel else "")
            .replace("@PH@", placeholder).replace("@CV@", ico("chevron", "width:17px"))
            .replace("@ROWS@", "".join(rows)))

def fromto(from_k, from_v, mid, to_k, to_v):
    return ('<div class="fromto">'
            '<span class="end"><span class="mk mk-from net-runner"></span>'
            '<span><span class="k">@FK@</span><span class="v">@FV@</span></span></span>'
            '<span class="seamtxt"><b>@MID@</b><i></i></span>'
            '<span class="end"><span class="mk mk-to net-runner"></span>'
            '<span><span class="k">@TK@</span><span class="v">@TV@</span></span></span>'
            '</div>'
            .replace("@FK@", from_k).replace("@FV@", from_v).replace("@MID@", mid)
            .replace("@TK@", to_k).replace("@TV@", to_v))

def disclose(label, body_id, inner):
    return ('<button type="button" class="disclose" data-disclose="@ID@" aria-expanded="false">'
            '@L@<span class="cv">@CV@</span></button>'
            '<div id="@ID@" hidden style="margin-top:10px">@IN@</div>'
            .replace("@ID@", body_id).replace("@L@", label)
            .replace("@CV@", ico("chevron", "width:16px")).replace("@IN@", inner))

def goods_panel(body_id="goodsbody"):
    """Pinned never holds this money, so the panel says so and then asks only
    what the receiver needs in order to pay the seller directly."""
    return ('<div class="goodspanel"><div class="gh"><span class="tx">'
            '<b>Goods payment</b><span>Receiver pays you for the items &mdash; leave off unless you '
            'sell on delivery.</span></span>'
            '<button type="button" class="sw" data-sw="@ID@" aria-pressed="false" '
            'aria-label="Goods payment"><i></i></button></div>'
            '<div class="gb" id="@ID@" hidden>'
            '<p class="note">Pinned doesn&rsquo;t collect this &mdash; we show it to the receiver and the '
            'runner confirms it at handover.</p>'
            '@HOW@'
            '<div style="margin-top:11px">@PH@</div>'
            '<div class="pair" style="margin-top:11px">@AMT@@INS@</div>'
            '</div></div>'
            .replace("@ID@", body_id)
            .replace("@HOW@", flab("How the receiver pays you")
                     + '<div class="pair">'
                       '<input class="field" value="Send Money" aria-label="How the receiver pays you">'
                       '<button type="button" class="btn btn-quiet btn-sm" style="width:auto;padding:0 14px" '
                       'data-stub="Saving a payment method is not in this prototype">Save for future use'
                       '</button></div>')
            .replace("@PH@", flab("Phone number")
                     + '<div class="prefixed"><span class="px">+254</span>'
                       '<input class="field" placeholder="712 345 678" aria-label="Phone number"></div>')
            .replace("@AMT@", '<div style="flex:0 0 42%%">' + flab("Amount")
                     + '<div class="prefixed"><span class="px">KSh</span>'
                       '<input class="field" placeholder="0" aria-label="Amount"></div></div>')
            .replace("@INS@", '<div style="flex:1">' + flab("Instruction (optional)")
                     + '<input class="field" placeholder="e.g. Pay before opening" '
                       'aria-label="Instruction"></div>'))


def whats_inside(fid="gd", value=""):
    """The one field in the wizard that is not optional: CAK requires a carrier
    to know what it is carrying. It sits on the size step because this is where
    the parcel itself is described, and because asking at Details & pay would
    put a text box between a sender and the Pay button.

    Free text, not a category: a fixed list has to be agreed with CAK before it
    can be trusted, and until then the sender's own words beat a wrong list."""
    return ('<div class="inside">'
            '<p class="flab">What&rsquo;s inside '
            '<span class="pink" aria-hidden="true">*</span>'
            '<span class="sr">(required)</span></p>'
            '<input class="field" id="@F@" type="text" maxlength="120" autocomplete="off"'
            ' required@V@ placeholder="Two pairs of shoes, a phone charger"'
            ' aria-label="What&rsquo;s inside">'
            '<p class="tiny" style="margin:6px 0 0">Your own words, up to 120 characters. '
            'A Pod and a runner may not carry what they have not been told about.</p>'
            '</div>'
            .replace("@F@", fid)
            .replace("@V@", ' value="%s"' % value if value else ""))


def nextstep(n, title, sub):
    return ('<div class="nextstep"><span class="n">%s</span><span>'
            '<b>%s</b><span>%s</span></span></div>' % (n, title, sub))

def statetabs(active, items, four=True):
    """The business and station boards are the same board: what has been
    created, what is moving, what has landed, what is coming in."""
    return ('  <div class="ptabs%s">%s</div>\n'
            % (" four" if four else "",
               "".join('<a class="ptab%s" href="%s">%s <b>%s</b></a>'
                       % (" is-on" if lab == active else "", href, lab, n)
                       for lab, n, href in items)))

def wizhead(step, mode):
    """Live names the first step after the route it produced — "Doorstep ->
    Doorstep", not "Route" — so the crumb and the badge say the same thing and
    the mode is never out of sight."""
    names = [mode, "Size &amp; speed", "Details &amp; pay"]
    cs = []
    for i, n in enumerate(names, 1):
        cls = "is-done" if i < step else ("is-on" if i == step else "")
        tick = ico("check", "width:13px") if i < step else ""
        cs.append('<span class="crumb %s">%s%s</span>' % (cls, tick, n))
    return ('  <div class="wizhead">\n    <div class="wt"><h1>Send Now</h1>'
            '<span class="modebadge">%s</span></div>\n'
            '    <div class="crumbs" aria-label="Progress">%s</div>\n  </div>\n'
            % (mode, "".join(cs)))

def sc(inner, cls="pad", style=""):
    return '  <div class="screen %s"%s>\n%s\n  </div>\n' % (cls, ' style="%s"' % style if style else "", inner)

def footer(inner, above_tabbar=False):
    return ('  <div class="footer-cta%s">%s</div>\n'
            % (" above-tabbar" if above_tabbar else "", inner))

def btn(label, href=None, kind="primary", icon=None, style="", stub=None):
    i = ico(icon) if icon else ""
    st = ' style="%s"' % style if style else ""
    sb = ' data-stub="%s"' % stub if stub else ""
    if href: return '<a class="btn btn-%s" href="%s"%s%s>%s%s</a>' % (kind, href, st, sb, i, label)
    return '<button class="btn btn-%s" type="button"%s%s>%s%s</button>' % (kind, st, sb, i, label)

# ── content pieces ───────────────────────────────────────────────────────────
def card(inner, cls="", style=""):
    return '<div class="card %s"%s>%s</div>' % (cls, ' style="%s"' % style if style else "", inner)

def eyebrow(t, style=""):
    return '<div class="eyebrow"%s>%s</div>' % (' style="%s"' % style if style else "", t)

def st_chip(label, tone):
    return '<span class="st st-%s">%s</span>' % (tone, label)

def route_card(frm, to, meta=None, href=None, from_net="locker", to_net="locker"):
    """The route, stated the same way at every point of a parcel's life.
    Shape says which end: a filled dot starts, a ring lands. The network
    colours the live build dropped are kept as classes so nothing downstream
    breaks, but they no longer carry meaning."""
    m = '<div class="meta">%s</div>' % meta if meta else ""
    edit = ('<span class="edit">Edit %s</span>' % ico("chevron", "width:12px")) if href else ""
    inner = ('<div class="leg"><span class="mk mk-from net-%s"></span>'
             '<span class="muted">From</span> <b>%s</b>%s</div>'
             '<div class="rail"></div>'
             '<div class="leg"><span class="mk mk-to net-%s"></span>'
             '<span class="muted">To</span> <b>%s</b></div>%s'
             % (from_net, frm, edit, to_net, to, m))
    if href:
        return '<a class="routecard" href="%s">%s</a>' % (href, inner)
    return '<div class="routecard">%s</div>' % inner

def ends(a, b, on, dark=False):
    w = '<div class="ends">%s%s</div>'
    mk = lambda t: '<button class="end%s" type="button" aria-pressed="%s">%s</button>' % (
        " is-on" if t == on else "", "true" if t == on else "false", t)
    inner = w % (mk(a), mk(b))
    return '<div class="on-dark">%s</div>' % inner if dark else inner

def bays(counts=(12, 5, 4, 2), dark=False):
    cells = "".join('<div class="bay%s"><b>%s</b><span>%s</span></div>'
                    % (" is-full" if n == 0 else "", code, "full" if n == 0 else "%d open" % n)
                    for code, n in zip(("S", "M", "L", "XL"), counts))
    out = '<div class="bays">%s</div>' % cells
    return '<div class="on-dark">%s</div>' % out if dark else out

def liveline(n, area, eta):
    return ('<div class="liveline"><span class="pulse"><i></i><em></em></span>'
            '<span><b>%d runners</b> around %s &middot; pickup ~%d min</span></div>' % (n, area, eta))

def codebox(code, kick, note=None, tone="gold", held=False):
    n = '<div class="note">%s</div>' % note if note else ""
    return ('<div class="codebox %s%s"><div class="kick">%s</div>'
            '<div class="val">%s</div>%s</div>' % (tone, " held" if held else "", kick, code, n))

def journey(steps):
    out = []
    for i, (t, m, s) in enumerate(steps):
        last = i == len(steps) - 1
        rail = "" if last else '<span class="rail"></span>'
        out.append('<li class="is-%s"><span class="dot"><i></i>%s</span>'
                   '<span class="txt"><b>%s</b><span>%s</span></span></li>' % (s, rail, t, m))
    return '<ul class="journey">%s</ul>' % "".join(out)

def tile(k, v, s=None, cls=""):
    sub = '<div class="s">%s</div>' % s if s else ""
    return '<div class="tile %s"><div class="k">%s</div><div class="v">%s</div>%s</div>' % (cls, k, v, sub)

def needs(title, sub, act, tone="warn", href=None):
    inner = ('%s<span class="grow"><b>%s</b><span>%s</span></span><span class="act">%s</span>'
             % (ico("alert"), title, sub, act))
    if href: return '<a class="needs %s" href="%s">%s</a>' % (tone, href, inner)
    return '<div class="needs %s">%s</div>' % (tone, inner)

def netstrip(pods=14, runners=9, href=None):
    inner = ('%s<span>%d Pods</span><span class="sep"></span>'
             '<span class="pulse"><i></i><em></em></span><span>%d runners free</span>'
             '<span class="grow"></span>%s'
             % (ico("locker", "width:16px;color:var(--green)"), pods, runners, ico("chevron", "width:15px")))
    if href: return '<a class="netstrip" href="%s">%s</a>' % (href, inner)
    return '<div class="netstrip">%s</div>' % inner

def field(label, fid, value="", placeholder="", hint=None):
    v = ' value="%s"' % value if value else ""
    p = ' placeholder="%s"' % placeholder if placeholder else ""
    h = '<div class="hint">%s<span>%s</span></div>' % (ico("info"), hint) if hint else ""
    return ('<div><label class="label" for="%s">%s</label>'
            '<input class="field" id="%s" type="text"%s%s>%s</div>' % (fid, label, fid, v, p, h))

RECENT = [("Micheal G.", "Micheal Githinji", "0733 118 204"),
          ("Kelvin D.", "Kelvin Deche", "0722 640 118"),
          ("Jane N.", "Jane Njeri", "0711 902 455"),
          ("Lucy M.", "Lucy Mwikali", "0733 402 118")]

def faces(names=None):
    """A recent receiver is a shortcut or it is decoration. Tapping one fills
    the two fields below, which is the whole reason to have kept the list."""
    rows = RECENT if names is None else [r for r in RECENT if r[0] in names]
    bs = "".join('<button type="button" data-receiver="%s" data-phone="%s">'
                 '<span class="av">%s</span><span>%s</span></button>'
                 % (full, phone, ico("person", "width:20px"), short) for short, full, phone in rows)
    return '<div class="faces">%s</div>' % bs

def prow(code, l1, l2, chip_html, action=None, href=None, select=False):
    a = '<div class="act">%s</div>' % action if action else ""
    inner = ('<div class="top"><span class="code">%s</span>%s</div>'
             '<div class="l1">%s</div><div class="l2">%s</div>%s' % (code, chip_html, l1, l2, a))
    if select:
        return ('<div class="selprow" data-selrow>'
                '<button class="selbox" type="button" aria-pressed="false" aria-label="Select %s">%s</button>'
                '<a href="%s">%s</a></div>' % (code, ico("check", "width:14px"), href or "#", inner))
    if href: return '<a class="prow" href="%s">%s</a>' % (href, inner)
    return '<div class="prow">%s</div>' % inner

def ptabs(active, counts=("8", "3", "5")):
    """Parcels is one screen with three panels now, so all three tabs land on
    the same page. Kept as a link set for screens that are not that page and
    want to point at it."""
    out = "".join('<a class="ptab%s" href="%s">%s (%s)</a>'
                  % (" is-on" if lab == active else "", f("j4-01"), lab, n)
                  for lab, n in zip(("All", "Incoming", "Sent"), counts))
    return '  <div class="ptabs">%s</div>\n' % out

def listrow(left, right, sub=None, href=None, select=False):
    """select=True puts a checkbox in front. The row still opens the parcel;
    only the box selects, so nothing is taken away to add the behaviour."""
    s = '<div class="tiny" style="margin-top:2px">%s</div>' % sub if sub else ""
    body = '<div style="font-size:13.5px;font-weight:500">%s</div>%s' % (left, s)
    if select:
        inner = ('<button class="selbox" type="button" aria-pressed="false" '
                 'aria-label="Select %s">%s</button>' % (left, ico("check", "width:14px"))
                 + ('<a href="%s">%s</a>' % (href, body) if href else '<div class="grow">%s</div>' % body)
                 + right)
        return '<div class="selrow" data-selrow>%s</div>' % inner
    inner = '<div class="grow">%s</div>%s' % (body, right)
    if href: return '<a class="listrow" href="%s">%s</a>' % (href, inner)
    return '<div class="listrow">%s</div>' % inner

def select_bar(action, href, noun="parcel"):
    return ('  <div class="selectbar" data-noun="%s">'
            '<span class="n" data-sel-count>0 %ss selected</span>'
            '<button class="clr" type="button" data-sel-clear>Clear</button>'
            '<a class="go" href="%s">%s %s</a></div>\n'
            % (noun, noun, href, action, ico("arrow", "width:16px")))

# ── the map: Pods fixed, runners moving ──────────────────────────────────────
ROADS = ["M-10 92 L130 74 L232 118 L420 96","M-10 210 L104 196 L206 238 L420 214",
         "M-10 330 L142 312 L268 352 L420 330","M-10 432 L120 414 L250 452 L420 430",
         "M46 -10 L64 130 L38 262 L60 400 L44 500","M150 -10 L166 140 L140 280 L162 500",
         "M258 -10 L272 128 L248 268 L270 500","M348 -10 L360 150 L338 300 L356 500"]
BLOCKS = [(70,110,52,60),(184,130,58,52),(292,108,62,66),(74,238,58,54),(188,250,60,56),
          (296,232,56,62),(78,360,56,50),(196,370,62,54),(300,346,58,60)]

def svgmap(h=420, pods=(), runners=(), route=None, tag=None, floats=None, you=None, net=None,
           overlay=""):
    p = ['<svg viewBox="0 0 412 %d" width="412" height="%d" aria-hidden="true">' % (h, h)]
    p.append('<rect width="412" height="%d" fill="#F1EDE6"/>' % h)
    for bx, by, bw, bh in BLOCKS:
        if by < h: p.append('<rect x="%d" y="%d" width="%d" height="%d" rx="3" fill="#E4DFD5"/>' % (bx, by, bw, bh))
    for d in ROADS:
        p.append('<path d="%s" stroke="#E9E4DB" stroke-width="9" fill="none" stroke-linecap="round"/>' % d)
        p.append('<path d="%s" stroke="#DCD6CB" stroke-width="1.1" fill="none" stroke-linecap="round"/>' % d)
    if route:
        p.append('<path d="M%s" stroke="#1C3255" stroke-width="3.4" fill="none" stroke-linecap="round" '
                 'stroke-linejoin="round" stroke-dasharray="1 9"/>' % " L".join("%d %d" % q for q in route))
    for rx, ry, rot in runners:
        p.append('<g class="rider-live" transform="translate(%d %d) rotate(%d)">' % (rx, ry, rot))
        p.append('<path d="M-14 7 L-4 2" stroke="#E4955F" stroke-width="2" stroke-linecap="round" opacity=".45"/>')
        p.append('<path d="M-22 12 L-14 7" stroke="#E4955F" stroke-width="2" stroke-linecap="round" opacity=".2"/>')
        p.append('<circle r="8.5" fill="#E4955F" fill-opacity=".16"/>')
        p.append('<path d="M6 0 -4.5 5 -2 0 -4.5 -5 Z" fill="#E4955F"/></g>')
    for px, py, name, active in pods:
        c = "#C2095A" if active else "#1C3255"
        if active: p.append('<circle cx="%d" cy="%d" r="24" fill="#C2095A" fill-opacity=".10"/>' % (px, py))
        p.append('<path d="M%d %d c0 7.5 -10 16 -10 16 s-10 -8.5 -10 -16 a10 10 0 1 1 20 0z" fill="%s"/>'
                 % (px + 10, py - 4, c))
        p.append('<rect x="%.1f" y="%d" width="9" height="10" rx="1.6" fill="none" stroke="#fff" stroke-width="1.4"/>'
                 % (px - 4.5, py - 9))
        p.append('<path d="M%.1f %.1f h9" stroke="#fff" stroke-width="1.2"/>' % (px - 4.5, py - 4))
        if name:
            w = 7.2 * len(name) + 18
            p.append('<rect x="%.1f" y="%d" width="%.1f" height="21" rx="10.5" fill="#fff" stroke="#DCD6CB"/>'
                     % (px - w / 2, py + 15, w))
            p.append('<text x="%d" y="%d" text-anchor="middle" font-size="11" font-weight="600" fill="#1C3255">%s</text>'
                     % (px, py + 29, name))
    p.append('</svg>')
    over = ""
    if net:
        over += ('<div class="netpill"><span class="pulse"><i></i><em></em></span>'
                 '<span><b>%d runners</b></span><span class="sep"></span>'
                 '<span class="pods">%d Pods near</span></div>' % net)
    if tag:
        over += ('<div class="overtag"><span class="pulse"><i></i><em></em></span>%s</div>' % tag)
    if floats:
        cls = "floats below" if (tag or net) else "floats"
        over += '<div class="%s">%s</div>' % (cls, floats)
    if you:
        over += ('<div class="youare" style="top:%dpx"><span class="dot"></span><span>You</span></div>' % you)
    return ('  <div class="svgmap" style="height:%dpx">%s%s%s</div>\n'
            % (h, "".join(p), over, overlay))

def floatchip(label, icon, href=None, stub=None):
    sb = ' data-stub="%s"' % stub if stub else ""
    return ('<a class="floatchip" href="%s"%s>%s%s</a>'
            % (href or "#", sb, ico(icon, "width:15px;color:var(--brand)"), label))

def barchart(title, sub, values, labels, w=318, h=104):
    n = len(values); mx = max(values); gap = 9.0
    bw = (w - gap * (n - 1)) / n; top, base = 20.0, h - 18.0
    b = []
    for i, v in enumerate(values):
        bh = max(3.0, (v / float(mx)) * (base - top)); x = i * (bw + gap); peak = v == mx
        b.append('<path d="M%.1f %.1f v%.1f a4 4 0 0 1 4 -4 h%.1f a4 4 0 0 1 4 4 v%.1f z" fill="%s"/>'
                 % (x, base, -(bh - 4), bw - 8, bh - 4, "#C2095A" if peak else "#1C3255"))
        if peak:
            b.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="11" font-weight="600" '
                     'fill="#C2095A">%d</text>' % (x + bw / 2, base - bh - 6, v))
        b.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="10.5" fill="#6A6A6A">%s</text>'
                 % (x + bw / 2, h - 4, labels[i]))
    return ('<div><div class="bold" style="font-size:12.5px">%s</div>'
            '<div class="tiny">%s</div>'
            '<svg class="barchart" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-label="%s" '
            'style="display:block;margin-top:10px">%s'
            '<path d="M0 %.1f H%d" stroke="#DCD6CB" stroke-width="1"/></svg></div>'
            % (title, sub, w, h, w, h, title, "".join(b), base + 0.5, w))


# ── the two ends of a send, as sections ──────────────────────────────────────
def runchip(n=10):
    return ('<div class="runchip">@I@<span>@N@ runners nearby</span></div>'
            .replace("@I@", ico("boda", "width:16px")).replace("@N@", str(n)))

def sheet_head(mode, step="1 of 3", login_href=None):
    log = '<a class="pill" href="@H@">Log in</a>'.replace("@H@", login_href) if login_href else ""
    return ('<div class="sheethead"><h2>Send Now</h2>'
            '<span class="modechip" data-seam-pill>@M@</span>@L@<span class="step">@S@</span></div>'
            .replace("@M@", mode).replace("@L@", log).replace("@S@", step))

# Live's four strings. Note the irregularity, which is production's and not a
# transcription slip: the same address origin is "Pickup" into a Pod and
# "Doorstep" into a door.
MODE_LABEL = {("pod", "pod"): "Pod &rarr; Pod", ("pod", "door"): "Pod &rarr; Doorstep",
              ("loc", "pod"): "Pickup &rarr; Pod", ("loc", "door"): "Doorstep &rarr; Doorstep"}

def live_ends(from_value="", from_area="Guango Estate, Muchatha", pods=(),
              to_value="", origin="loc", dest="pod", await_origin=False):
    """One field per end. The chips under From are the Pods we are entitled to
    offer, because the phone knows where it is; To stays a search, because
    where the receiver lives is not ours to guess.

    `await_origin` withholds the To end entirely until a From is answered —
    one question at a time. Not dimmed: collapsed, the way live does it, because
    a dimmed field still reads as a thing to fill in and invites a tap that goes
    nowhere. The seam goes with it, since the mode it names is a fact about two
    ends and there is only one. Live passes it on the hero and not inside the
    full wizard, where the step header already frames both ends. It is a staging
    rule, not an auth rule: it applies signed in or out."""
    chips = "".join(
        '<button type="button" class="podchip" data-podpick="@N@">@P@ @N@ (@D@)</button>'
        .replace("@N@", n).replace("@D@", d).replace("@P@", ico("pin", "width:13px"))
        for n, d in pods)
    fromfield = (
      '<div class="endfield"><div class="f" data-from-field>'
      '<span data-from-value@E@>@V@</span>'
      '<button type="button" class="clear" data-from-clear aria-label="Clear">&times;</button></div>'
      '<button type="button" class="loc" data-locate>@C@ My location</button></div>'
      '<button type="button" class="endswitch" data-from-type>or type an address</button>'
      .replace("@E@", "" if from_value else ' class="ph"')
      .replace("@V@", from_value or "Where is it now?")
      .replace("@C@", ico("crosshair", "width:15px")))
    tofield = ('<div class="searchfield" data-to-field>@I@<span data-to-value@E@>@V@</span></div>'
               '<button type="button" class="endswitch" data-to-door>'
               '&larr; Send it to their door instead</button>'
               .replace("@I@", ico("locker", "width:17px"))
               .replace("@E@", "" if to_value else ' class="ph"')
               .replace("@V@", to_value or "Search a pod or area"))
    return (
      '<div class="route2" data-endpicker data-origin="@O@" data-dest="@D@"@AWR@@FS@@TS@>'
      '<section class="endsec endsec-from">'
      '<div class="endhead"><span class="mk mk-from"></span><span class="lab">From</span></div>'
      '@FF@'
      '<p class="toprow">Top pods near <span data-from-area>@A@</span>:</p>'
      '<div class="podchips">@CH@</div>'
      '</section>'
      '<div class="seam"><span class="pill" data-seam-pill>@M@</span></div>'
      '<section class="endsec endsec-to">'
      '<div class="endhead"><span class="mk mk-to"></span><span class="lab">To</span></div>'
      '@TF@</section></div>'
      .replace("@O@", origin).replace("@D@", dest).replace("@FF@", fromfield)
      .replace("@A@", from_area).replace("@CH@", chips).replace("@TF@", tofield)
      .replace("@AWR@", " data-await-origin" if await_origin else "")
      .replace("@FS@", " data-from-set" if from_value else "")
      .replace("@TS@", " data-to-set" if to_value else "")
      .replace("@M@", MODE_LABEL[(origin, dest)]))

def price_card(amount, sub, shown=False):
    """The price belongs on the route step, the moment both ends resolve —
    and it is stated the same way here as on the step that refines it, so a
    sender meets one price component, not two."""
    return ('<div data-price-card%s style="margin-top:12px">%s</div>'
            % ("" if shown else " hidden", price_lock(amount, sub)))

def paybar(amount, label, number, href):
    """Live rewrites this button by who is paying: `Pay <amount>` when the
    sender settles, `Send request` when the receiver does — because in the
    second case nothing is charged to anybody here."""
    return ('<a class="paybar" href="@H@" data-paybar><span class="badge">M-PESA</span>'
            '<span class="tx"><b data-pay-main>Pay KSh @A@ &middot; @L@</b>'
            '<span data-pay-sub>STK push &rarr; @N@</span></span>@I@</a>'
            .replace("@H@", href).replace("@A@", amount).replace("@L@", label)
            .replace("@N@", number).replace("@I@", ico("arrow", "width:20px")))

def who_pays(amount, pay_href, request_href, number="+254720952991"):
    """Two pills, not three modes. The individual surface offers only the two
    that make sense to a person sending their own parcel, and it NEVER shows
    the stored token: `covered` is "I pay now" here and "Covered by business"
    on a business surface — same two booleans, different word by actor.

    The third mode, `pay_now`, means the RECEIVER pays before the parcel
    exists. It is not offered here because that is not what Send Now does.

    The consequence line appears for one option only. "I pay now" needs no
    explanation; handing the fee to someone else does."""
    return ('<div class="whopays" data-feemode data-amount="@A@" data-number="@N@" '
            'data-pay-href="@PH@" data-request-href="@RH@">'
            '<span class="k">Who pays</span>'
            '<div class="pills" role="radiogroup" aria-label="Who pays for delivery">'
            '<button type="button" class="fpill is-on" data-fee="covered" aria-pressed="true">'
            'I pay now</button>'
            '<button type="button" class="fpill" data-fee="pay_on_delivery" aria-pressed="false">'
            'They pay</button></div>'
            '<p class="feenote" data-fee-note hidden>Their code is held until they pay.</p>'
            '</div>'
            .replace("@A@", amount).replace("@N@", number)
            .replace("@PH@", pay_href).replace("@RH@", request_href))

def whopair(sel="me"):
    return ('<div class="whopair" data-pick-group>'
            '<button type="button" class="@A@" data-pick-one="me" data-shows="me" aria-pressed="@PA@">'
            '<b>Myself</b><span>Send your own parcels</span></button>'
            '<button type="button" class="@B@" data-pick-one="biz" data-shows="biz" aria-pressed="@PB@">'
            '<b>A business</b><span>Send to your customers</span></button></div>'
            .replace("@A@", "is-on" if sel == "me" else "").replace("@PA@", str(sel == "me").lower())
            .replace("@B@", "is-on" if sel == "biz" else "").replace("@PB@", str(sel == "biz").lower()))

def mode_cta(href_pod, href_loc, origin="pod"):
    """One button whose label and destination follow the derived mode."""
    label = "Drop here and continue" if origin == "pod" else "Request a pickup here"
    return ('<a class="btn btn-primary" data-mode-cta data-href-pod="%s" data-href-loc="%s" href="%s">%s'
            '<span data-cta-label>%s</span></a>'
            % (href_pod, href_loc, href_pod if origin == "pod" else href_loc, ico("arrow"), label))

def end_section(which, inner, on_navy=False, val=None, net=None):
    """A single end, for screens whose contents are richer than route_block's."""
    v = '<span class="val">%s</span>' % val if val else ""
    return ('<section class="endsec endsec-%s"%s><div class="endhead">'
            '<span class="mk mk-%s"></span><span class="lab">%s</span>%s</div>%s</section>'
            % ("from" if which == "from" else "to", ' data-net="%s"' % net if net else "",
               "from" if which == "from" else "to",
               "From" if which == "from" else "To", v, inner))

def seam(mode):
    return '<div class="seam"><span class="pill">%s</span></div>' % mode


def price_lock(amount, sub="Size M &middot; Standard &middot; handling standard"):
    """Step 2 ends on the number and stops. The explanation that used to sit
    under it was commentary — the figure is the point."""
    return ('<div class="pricelock"><div class="top">'
            '<div><div class="k">Your price &middot; all-in</div><div class="s">%s</div></div>'
            '<div class="v"><small>Ksh </small>%s</div></div></div>' % (sub, amount))

def verified_sender(number="254 720 952 991"):
    return ('<div class="verified">%s<span><span class="vk">Verified sender</span>'
            '<span class="vn">%s</span></span><a class="ch" href="%s">Change</a></div>'
            % (ico("verified", "width:22px"), number, f("j0-01")))

def pay_cta(amount, href, number="+254720952991", label="Confirm drop", receiver=None):
    """Two labels: what it says when the sender pays, and what it says when
    the receiver does. The toggle above it decides which is showing."""
    alt = ('data-alt-amount="%s" data-alt-s="They pay before the Pod opens"' % amount) if receiver else ""
    return ('<a class="paycta" href="%s" data-paycta %s><span class="mark">M&#8209;PESA</span>'
            '<span><span class="t" data-pay-t>Pay KSh %s &middot; %s</span>'
            '<span class="s" data-pay-s>STK push &rarr; %s</span></span>'
            '<span class="go">%s</span></a>'
            % (href, alt, amount, label, number, ico("arrow", "width:20px")))


# ── onboarding and auth: one component per question ──────────────────────────
def phone_field(label, fid, value="", placeholder="712 345 678"):
    """A Kenyan number is a country and a number, so the field is a country
    and a number — the same shape wherever it is asked for."""
    return ('<div><label class="label" for="%s">%s</label>'
            '<div class="row gap-4" style="margin-top:5px">'
            '<span class="chip" style="height:50px;border-radius:8px;padding:0 11px;background:#fff;'
            'border:1px solid var(--line-strong)">KE +254</span>'
            '<input class="field grow" id="%s" type="tel" value="%s" placeholder="%s"></div></div>'
            % (fid, label, fid, value, placeholder))

def otp_block(sent_to, filled=3, timer="00:41", resend=True):
    """Six boxes, a countdown and a way out. Defined once so the code screen
    inside a send and the code screen on its own cannot drift apart."""
    cells = "".join(
        '<input class="field" style="width:46px;text-align:center;border-color:%s" value="%s" '
        'aria-label="Digit %d">'
        % ("var(--brand)" if i < filled else "var(--line-strong)", "4" if i < filled else "", i + 1)
        for i in range(6))
    foot = ('<div class="between" style="margin-top:11px"><span class="tiny">%s</span>'
            '<button class="tiny pink bold" type="button" style="border:0;background:none;padding:0;'
            'font-family:inherit;text-decoration:underline;cursor:pointer">Resend</button></div>'
            % timer) if resend else ""
    return ('<p class="small" style="margin:0">Enter the code sent to %s</p>'
            '<div class="otp" style="margin-top:13px">%s</div>%s' % (sent_to, cells, foot))

def kind_choice(sel, hrefs=None):
    """Which kind of account, before anything is typed — the same two cards
    whether the choice is made on its own screen or inside a send."""
    opts = [("me", "Myself", "Send your own parcels"),
            ("biz", "A business", "Send to your customers")]
    out = []
    for key, title, sub in opts:
        on = " is-on" if key == sel else ""
        body = "<b>%s</b><span>%s</span>" % (title, sub)
        if hrefs: out.append('<a class="%s" href="%s" role="tab" data-kind="%s">%s</a>'
                             % (on.strip(), hrefs[key], key, body))
        else: out.append('<button type="button" class="%s" role="tab" data-kind="%s" aria-pressed="%s">%s</button>'
                         % (on.strip(), key, "true" if on else "false", body))
    return '<div class="kindpick" role="tablist" aria-label="Account type">%s</div>' % "".join(out)

def business_fields(with_credentials=False):
    """A business is a business. The same four questions whether it is signing
    up or an individual is upgrading; only the credentials differ, because on
    an upgrade there is already an account."""
    rows = [field("Business name", "bn", placeholder="Sokoni Traders"),
            field("What you send", "bt", placeholder="Retail goods, documents, spare parts"),
            field("KRA PIN", "kp", placeholder="A000000000X"),
            field("Main pick-up point", "bp", placeholder="Westlands, Woodvale Grove")]
    if with_credentials:
        rows += ['<div><label class="label" for="be">Work email</label>'
                 '<input class="field" id="be" type="email" placeholder="you@sokoni.co.ke" '
                 'style="margin-top:5px"></div>',
                 '<div><label class="label" for="bpw">Password</label>'
                 '<input class="field" id="bpw" type="password" placeholder="At least 10 characters" '
                 'style="margin-top:5px"></div>']
    return '<div class="stack" style="gap:12px">%s</div>' % "".join(rows)


def money(label, amount, sub=None, tone="trip"):
    """One shape for money, and its colour says which kind it is: gold for
    anything the network charges (fee, storage, a return leg), rose for goods
    owed to a seller, navy for a settled total — paid or coming back."""
    ms = '<div class="ms">%s</div>' % sub if sub else ""
    return ('<div class="money %s"><div class="mtop"><span class="ml">%s</span>'
            '<span class="ma">%s</span></div>%s</div>' % (tone, label, amount, ms))


def storage_clock(text, sub, tone="ok"):
    """Time, not money. The free window and what ends it — the amount owed
    is a money block in its own right, because a figure in a clock reads as
    a deadline rather than a debt."""
    bg, fg = ("#EEF5D8", "#5B7A18") if tone == "ok" else ("#FFF6E6", "#96600A")
    return ('<div style="padding:13px 14px;background:%s;border-radius:12px">'
            '<div class="row gap-12">%s<span style="font-size:19px;font-weight:600;color:%s">%s</span></div>'
            '<p style="margin:4px 0 0;font-size:11.5px;line-height:1.45;color:%s">%s</p></div>'
            % (bg, ico("clock", "width:19px;color:%s" % fg), fg, text, fg, sub))


def flow_length(entry_file, out_dir=None):
    """How many screens a flow actually runs to, walked from its entry along
    the primary action. Counted rather than asserted, because a hand-written
    number drifts the moment a screen is added — one of them already had."""
    import os, re
    d = out_dir or OUT
    seen, cur = [], entry_file
    while cur and cur not in seen and os.path.exists(os.path.join(d, cur)):
        seen.append(cur)
        h = io.open(os.path.join(d, cur), encoding="utf-8").read()
        nxt = None
        for pat in (r'<div class="sheetact">.*?href="([^"]+\.html)"',
                    r'<div class="footer-cta[^"]*">.*?href="([^"]+\.html)"',
                    r'<div class="selectbar"[^>]*>.*?class="go" href="([^"]+\.html)"'):
            m = re.search(pat, h, re.S)
            if m: nxt = m.group(1); break
        cur = nxt
    return len(seen)


def live_status(text):
    """What is happening to a parcel right now — a rider closing in, an ETA.
    A list of parcels that only says what they are is a manifest; this makes
    it a live view."""
    return ('<div class="row gap-4" style="margin-top:7px">'
            '<span class="pulse"><i></i><em></em></span>'
            '<span style="font-size:12px;font-weight:600;color:var(--ink2)">%s</span></div>' % text)


# ── size, speed and the price they produce ───────────────────────────────────
SIZES = [("S", "Shoe box", 0.8), ("M", "Laptop bag", 1.0), ("L", "Backpack", 1.3), ("XL", "Suitcase / Heavy", 1.7)]
SPEEDS = [("overnight", "Overnight", "By morning", 0.9, "&times;0.90 &middot; best price"),
          ("standard", "Standard", "Same day", 1.0, "&times;1.00 &middot; baseline"),
          ("priority", "Priority", "Sooner today", 1.2, "&times;1.20"),
          ("express", "Express", "Within hours", 1.5, "&times;1.50")]
# Handling is a multiplier on the customer price. Note this diverges from
# pinned_pricing_routing_logic_v4, where the formula is distance x size x
# service only — see SENDER_APP_SPEC.md.
HANDLING = [("Standard", 1.0), ("Fragile", 1.15), ("Hazardous", 1.4)]

def pricer(base, size="M", speed="standard", handling="Standard", full=(), scan_href=None, sub_extra=""):
    """The whole of step 2, and it works: pick a size or a speed and every
    price on the screen moves with it. `full` names sizes with no bay at the
    origin — they are disabled, not merely annotated.

    Price is distance x size x service, which is the formula core uses.
    Handling is recorded and does not move the number, because it does not
    move it in the formula either."""
    def sz(code, label, mult):
        off = code in full
        return ('<button class="size%s" type="button" data-size="%s" data-mult="%s"%s'
                ' aria-pressed="%s"><b>%s</b><span>%s</span></button>'
                % (" is-on" if code == size and not off else "", code, mult,
                   " disabled" if off else "", "true" if code == size else "false",
                   code, "no bay" if off else label))

    def sp(key, title, when, mult, badge):
        return ('<button class="speed%s" type="button" data-speed="%s" data-mult="%s" data-title="%s"'
                ' aria-pressed="%s"><b>%s</b>'
                '<span class="between"><span class="when">%s</span>'
                '<span class="amt" data-amt>Ksh %d</span></span>'
                '<span class="mult">%s</span></button>'
                % (" is-on" if key == speed else "", key, mult, title,
                   "true" if key == speed else "false", title, when,
                   round(base * dict((c, m) for c, _, m in SIZES)[size]
                         * dict(HANDLING)[handling] * mult), badge))

    def hd(name, mult):
        return ('<button class="hand%s" type="button" data-handling="%s" data-mult="%s" aria-pressed="%s">'
                '<b>%s</b><span>&times;%.2f</span></button>'
                % (" is-on" if name == handling else "", name, mult,
                   "true" if name == handling else "false", name, mult))

    scan = ('<a class="row gap-12" href="%s" style="margin-top:10px;padding:11px 13px;background:#fff;'
            'border:1.5px dashed var(--line-strong);border-radius:8px;text-decoration:none;color:inherit">%s'
            '<span class="grow"><span class="bold" style="display:block;font-size:13px">Scan the parcel '
            'instead</span><span class="tiny">Point the camera at it and we size it</span></span>%s</a>'
            % (scan_href, ico("camera", "width:19px;color:var(--brand)"), ico("chevron", "width:15px"))
            ) if scan_href else ""

    price = round(base * dict((c, m) for c, _, m in SIZES)[size]
                  * dict((k, m) for k, _, _, m, _ in SPEEDS)[speed]
                  * dict(HANDLING)[handling])
    title = dict((k, t) for k, t, _, _, _ in SPEEDS)[speed]
    return ('<div data-pricer data-base="%s" data-sub-extra="%s">' % (base, sub_extra)
            + eyebrow("Size")
            + '<div class="sizes" style="margin-top:8px">%s</div>'
              % "".join(sz(c, l, m) for c, l, m in SIZES)
            + scan
            + eyebrow("Time &amp; pricing", "margin-top:16px")
            + '<div class="speeds" style="margin-top:8px">%s</div>'
              % "".join(sp(k, t, w, m, b) for k, t, w, m, b in SPEEDS)
            + eyebrow("Handling", "margin-top:16px")
            + '<div class="hands" style="margin-top:8px">%s</div>'
              % "".join(hd(n, m) for n, m in HANDLING)
            + '<div class="pricelock" style="margin-top:16px"><div class="top">'
              '<div><div class="k">Your price &middot; all-in</div>'
              '<div class="s" data-price-sub>Size %s &middot; %s &middot; handling %s%s</div></div>'
              '<div class="v"><small>Ksh </small><span data-price>%d</span></div></div></div>'
              % (size, title, handling.lower(), sub_extra, price)
            + '</div>')
