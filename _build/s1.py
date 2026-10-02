# -*- coding: utf-8 -*-
"""The individual's send: first run, the map, size and speed, details and pay,
and one booked screen that tells you what to actually do next.

Four screens, not seven. The code is not a screen (it grows under the field
that asked for the number), the signed-in state is not a screen (it is what
details & pay looks like once you are signed in), and the walk to the Pod is
not a screen (it is the second half of being booked).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sslib import *

def callout(x, y, title, w=196, dot=None):
    d = ('<span style="width:11px;height:11px;border-radius:50%%;background:%s;flex:none;'
         'display:inline-block"></span>' % dot) if dot else ""
    return ('<div style="position:absolute;left:%dpx;top:%dpx;width:%dpx" class="card card-navy">'
            '<div class="row gap-6" style="display:flex;align-items:center;gap:7px">%s'
            '<span class="bold" style="font-size:13px;color:#fff">%s</span></div></div>'
            % (x, y, w, d, title))

PODS = [(100,150,None,False),(286,200,None,False),(198,318,"Wangige Center",True),(348,396,None,False)]
RUN  = [(148,232,28),(258,286,-155),(92,372,72),(324,134,200),(206,436,-20)]
CHIPS = (floatchip("My pods", "star", stub="Saved Pods are not in this prototype")
         + floatchip("Send again", "truck", f("j1-04"))
         + floatchip("Batch", "grid", f("j5-03")))
PODS_S = [(100,132,None,False),(286,186,None,False),(198,262,"Wangige Center",True),(348,316,None,False)]
RUN_S  = [(148,216,28),(258,256,-155),(92,312,72),(324,114,200),(58,96,140)]

# ── j1-01 · first run ────────────────────────────────────────────────────────
screen("j1-01", "First run",
  svgmap(470, PODS, RUN, net=(7, 14),
         overlay=callout(16, 116, "Lockers near you", w=190, dot="var(--lockline)")
                 + callout(16, 268, "Runners near you", w=190, dot="var(--runline)"))
  + sc('<h1 class="h-lg" style="margin:0">Everything starts here.</h1>'
       + '<p class="small" style="margin:8px 0 0">Your nearest Pod is already picked. Change either end '
         'and you have started a send.</p>',
       cls="pad", style="padding-top:18px")
  + footer(btn("Got it &mdash; send now", f("j1-02"), icon="arrow")
           + '<div style="margin-top:9px">%s</div>'
             % btn("I have an account &middot; Log in", f("j0-01"), kind="secondary")))

# ── j1-02 · the map dashboard ────────────────────────────────────────────────
sheet = ('  <div class="sheet docked" style="background:var(--navy);color:#fff">\n'
  + '    <div class="sheetbody">'
  + route_block(origin="pod", dest="pod", on_navy=True)
  + '</div>\n'
  + '    <div class="sheetact">%s</div>\n' % mode_cta(f("j1-04"), f("j2-03"), "pod")
  + '  </div>\n')
screen("j1-02", "Map dashboard",
  topbar()
  + svgmap(356, PODS_S, RUN_S, net=(7, 14), floats=CHIPS)
  + '  <div class="screen" style="justify-content:flex-end;background:#E4E7EB"></div>\n'
  + sheet, tabbar_name="Send", account=f("j0-01"))

# ── j1-04 · size and speed ───────────────────────────────────────────────────
screen("j1-04", "Size and speed",
  wizhead(2, "Pod &rarr; Pod")
  + sc(route_card("Wangige Center", "Upperhill Central", href=f("j1-02"))
       + pricer(100, size="M", full=("XL",), scan_href=f("j1-04")))
  + footer(btn("One more step", f("j1-05"), icon="arrow")))

# ── j1-05 · details and pay — every sender state, on one screen ──────────────
def acct_option(key, title, sub, on=False):
    return ('<button type="button" class="%s" data-pick-one="%s" data-shows="%s" aria-pressed="%s">'
            '<b>%s</b><span>%s</span></button>'
            % ("is-on" if on else "", key, key, "true" if on else "false", title, sub))

sender_block = (
  '<div data-pick-scope>'
  + '<div class="srcpick" data-pick-group>'
  + acct_option("guest", "Send as guest", "A number and a code", True)
  + acct_option("acct", "I have an account", "Or make one now")
  + '</div>'
  + '<div data-pick-panel="guest" style="margin-top:12px">'
    + inline_code("Your phone number", "gp", "0720 952 991")
    + '<p class="tiny" style="margin:9px 0 0">No account is made. The code proves the number is yours, '
      'which is how the pickup code and the tracking reach you.</p>'
  + '</div>'
  + '<div data-pick-panel="acct" hidden style="margin-top:12px"><div data-pick-scope>'
    + '<div class="srcpick trip3" data-pick-group>'
    + acct_option("ind", "Individual", "Phone", True)
    + acct_option("biz", "Business", "Email")
    + acct_option("new", "Create", "New account")
    + '</div>'
    + '<div data-pick-panel="ind" style="margin-top:11px">%s</div>'
      % inline_code("Phone number", "ip", "0720 952 991")
    + '<div data-pick-panel="biz" hidden style="margin-top:11px">'
      + btn("Continue with Google", f("j5-01"), kind="quiet", icon="google")
      + '<div class="stack" style="gap:10px;margin-top:10px">'
        '<input class="field" type="email" placeholder="Work email" aria-label="Work email">'
        '<input class="field" type="password" placeholder="Password" aria-label="Password">'
        '</div>'
      + '<p class="tiny" style="margin:9px 0 0">A business signing in here keeps this send and gains its '
        'own questions &mdash; who it is from, who says where, who pays.</p>'
    + '</div>'
    + '<div data-pick-panel="new" hidden style="margin-top:11px">'
      + '<div class="stack" style="gap:12px">%s</div>' % field("Your name", "nn", placeholder="James Odipo")
      + '<div style="margin-top:11px">%s</div>' % inline_code("Phone number", "np")
    + '</div>'
  + '</div></div></div>')

screen("j1-05", "Details &amp; pay",
  wizhead(3, "Pod &rarr; Pod")
  + sc(route_card("Wangige Center", "Upperhill Central",
                  "Size M &middot; Standard &middot; <b>Ksh 100</b>", href=f("j1-02"))
       + card('<h2 class="h-sm" style="margin:0">Who is sending</h2>'
              + '<div style="margin-top:11px">%s</div>' % sender_block,
              style="margin-top:12px;background:var(--page)")
       + eyebrow("Recent receivers", "margin-top:14px")
       + '<div style="margin-top:8px">%s</div>' % faces()
       + card('<h2 class="h-sm" style="margin:0">Receiver</h2>'
              + '<div class="stack" style="gap:12px;margin-top:11px">%s%s</div>'
                % (field("Receiver&rsquo;s name", "rn", "Amin Mwangi"),
                   phone_field("Receiver&rsquo;s phone number", "rp", "0722 118 640")),
              style="margin-top:12px")
       + '<div style="margin-top:12px">%s</div>' % mpesa_cta("100", f("j1-08"))))

# ── j1-08 · booked, and what to do about it ──────────────────────────────────
screen("j1-08", "Booked",
  appbar("Booked", back=f("j1-05"), right="P7X4K")
  + sc(card('<div class="center">%s<h2 class="h-md green" style="margin:9px 0 0">Booked.</h2>'
            '<p class="small" style="margin:3px 0 0;color:#C6CEDA">Ksh 100 paid &middot; bay M held until '
            '1:00 pm</p></div>' % ico("check", "width:40px;color:var(--green)"),
            cls="card-navy", style="padding:18px")
       + '<div style="margin-top:12px">%s</div>'
         % route_card("Wangige Center", "Upperhill Central", "To Amin Mwangi &middot; Size M")
       + eyebrow("Do these three things", "margin-top:16px")
       + '<div class="stack" style="gap:9px;margin-top:9px">'
         + nextstep(1, "Write P7X4K on the parcel",
                    "Marker pen, anywhere visible. The bay will not accept a parcel whose code it "
                    "cannot read.")
         + nextstep(2, "Walk to Wangige Center",
                    "0.4 km &middot; about 5 minutes &middot; open until 10:00 pm")
         + nextstep(3, "Open bay M from this screen",
                    "It unlocks for 90 seconds and photographs the parcel as a receipt.")
         + '</div>'
       + '<div style="margin-top:12px">%s</div>'
         % codebox("P7X4K", "Write this on the parcel",
                   "Issued now, so it works at the Pod even with no signal.")
       + '<div style="margin-top:12px;border-radius:12px;overflow:hidden">%s</div>'
         % svgmap(150, [(206, 72, "Wangige Center", True)], [],
                  route=[(40, 126), (104, 104), (168, 86), (198, 82)]).strip()
       + '<p class="tiny" style="margin:10px 0 0">After the drop you can track it from Parcels, and Amin '
         'gets his collection PIN the moment the bay closes.</p>')
  + footer(btn("Open bay M", f("j4-01"), icon="locker")
           + '<div style="margin-top:9px">%s</div>'
             % btn("Directions to Wangige Center", None, kind="secondary", icon="nav",
                   stub="Maps are not in this prototype")))
import sslib; print("J1:", len(sslib._written))
