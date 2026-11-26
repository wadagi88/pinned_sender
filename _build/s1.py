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
PODS_S = [(100,96,None,False),(286,140,None,False),(198,194,"Wangige Center",True)]
RUN_S  = [(148,150,28),(258,178,-155),(92,220,72),(324,84,200),(58,68,140)]

# ── j1-01 · the splash, carousel and all ────────────────────────────────────
# The carousel was retired here on the grounds that an installed app has
# nobody left to pitch to. Production put it back, so it is back: three
# slides, and "Drop it Done." is the first of them.
screen("j1-01", "Splash",
  '  <div class="splash">\n'
  + '    <div class="top"><a href="%s">Log In</a></div>\n' % f("j0-01")
  + '    <div class="shot" style="position:relative">%s'
    '<div class="maptip"><b>Drop here (0.4km)</b><span>Pod Station Closest To You</span></div>'
    '</div>\n'
    % svgmap(280, [(206, 70, None, True), (96, 150, None, False), (330, 160, None, False)], [],
             route=[(96, 150), (150, 182), (196, 196)]).strip()
  + '    <div style="margin-top:28px">'
    '<h1><em>Drop it</em> Done.</h1>'
    '<p class="sub">Drop your parcel in minutes. No waiting. Get it delivered anywhere.</p>'
    '<div class="dots"><i class="is-on"></i><i></i><i></i></div></div>\n'
  + '    <div class="foot">%s'
    '<p class="alt">Already have an account? <a href="%s">Log In</a></p>'
    '<div class="wm">%s<b>Pinned</b><span>FLOW</span></div></div>\n'
    % (btn("Start sending parcels", f("j1-02"), icon="arrow"), f("j0-01"),
       '<span style="display:grid;place-items:center;width:26px;height:26px;border-radius:7px;'
       'background:var(--brand);color:#fff">%s</span>' % ico("pin", "width:15px"))
  + '  </div>\n')

# ── j1-02 · the map, and the sheet that lives on it ─────────────────────────
PODS_LIVE = [("WahlShop", "10.9 km"), ("NTBH Heights", "12.9 km"), ("kwa ibra", "23.5 km")]

sheet = ('  <div class="sheet docked" style="background:var(--navy);color:#fff">\n'
  + '    <div class="sheetbody">'
  + sheet_head("Pod &rarr; Pod", "1 of 3", f("j0-01"))
  + '<div class="card" style="padding:12px">'
  + live_ends(from_area="you", pods=PODS_LIVE, origin="pod", dest="pod", await_origin=True)
  + price_card("100", "Size M &middot; Standard")
  + '</div></div>\n'
  + '    <div class="sheetact">%s</div>\n' % mode_cta(f("j1-04"), f("j2-03"), "pod")
  + '  </div>\n')

screen("j1-02", "Map dashboard",
  topbar()
  + svgmap(262, PODS_S, RUN_S, you=150, overlay=runchip(10))
  + '  <div class="screen" style="justify-content:flex-end;background:#E4E7EB"></div>\n'
  + sheet, tabbar_name="Send", account=f("j0-01"))

# ── j1-04 · size and speed ──────────────────────────────────────────────────
screen("j1-04", "Size and speed",
  wizhead(2, "Pod &rarr; Pod")
  + sc(route_card("Wangige Center", "Upperhill Central",
                  "Distance: 4.2 km &middot; Pod &rarr; Pod", href=f("j1-02"))
       + pricer(100, size="M", full=("XL",), scan_href=f("j1-04"))
       + whats_inside("gd1"))
  + footer(btn("Next: Receiver &amp; pay", f("j1-05"), icon="arrow")))

# ── j1-05 · details and pay, before anyone knows who you are ────────────────
screen("j1-05", "Details &amp; pay",
  wizhead(3, "Pod &rarr; Pod")
  + sc(route_card("Wangige Center", "Upperhill Central",
                  "Size M &middot; standard &middot; Pod &rarr; Pod &middot; <b>Ksh 100</b>",
                  href=f("j1-02"))
       + card('<h2 class="h-sm" style="margin:0">Sign in to send</h2>'
              '<p class="small" style="margin:5px 0 0">A number and a code. Your send is already built '
              '&mdash; it carries straight through.</p>'
              + '<div style="margin-top:12px">%s</div>' % whopair("me")
              + '<div style="margin-top:12px">%s</div>'
                % phone_field("Phone number", "sp", placeholder="720 *** ***"),
              style="margin-top:12px")
       + card('<h2 class="h-sm" style="margin:0">Who are you sending to?</h2>'
              + '<div class="stack" style="gap:12px;margin-top:11px">%s%s</div>'
                % (field("Receiver&rsquo;s name", "rn", placeholder="Amin Mwangi"),
                   phone_field("Receiver&rsquo;s phone number", "rp", placeholder="0722 118 640")),
              style="margin-top:12px"))
  + footer(paybar("100", "Send me a code", "+254700000000", f("j9-18"))))

# ── j9-18 · the same screen, once the code has landed ───────────────────────
screen("j9-18", "Details &amp; pay &mdash; signed in",
  wizhead(3, "Pod &rarr; Pod")
  + sc(route_card("Wangige Center", "Upperhill Central",
                  "Size M &middot; standard &middot; Pod &rarr; Pod &middot; <b>Ksh 100</b>",
                  href=f("j1-02"))
       + '<div style="margin-top:12px">%s</div>' % verified_sender()
       + eyebrow("Recent receivers", "margin-top:14px")
       + '<div style="margin-top:8px">%s</div>' % faces()
       + card('<h2 class="h-sm" style="margin:0">Who are you sending to?</h2>'
              + '<div class="stack" style="gap:12px;margin-top:11px">%s%s</div>'
                % (field("Receiver&rsquo;s name", "rn2", placeholder="Amin Mwangi"),
                   phone_field("Receiver&rsquo;s phone number", "rp2", placeholder="0722 118 640"))
              + '<div style="margin-top:14px">%s</div>'
                % who_pays("100", f("j1-08"), f("j3-02")),
              style="margin-top:12px"))
  + footer(paybar("100", "Confirm drop", "+254720952991", f("j1-08"))))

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
