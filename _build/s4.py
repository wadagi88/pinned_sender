# -*- coding: utf-8 -*-
import sys, os, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sslib import *
from s3 import push, money

def qr(size=132):
    h = hashlib.md5(b"P7H6H-pinnedflow").digest() * 24
    n = 21; cells = []
    for r in range(n):
        for c in range(n):
            if (r < 7 and c < 7) or (r < 7 and c >= n-7) or (r >= n-7 and c < 7): continue
            if h[(r*n+c) % len(h)] & 1: cells.append('<rect x="%d" y="%d" width="1" height="1"/>' % (c, r))
    eyes = "".join('<path d="M%d %d h7 v7 h-7z M%d %d h5 v5 h-5z" fill="none" stroke="#1C3255" stroke-width="1"/>'
                   '<rect x="%d" y="%d" width="3" height="3"/>' % (x, y, x+1, y+1, x+2, y+2)
                   for x, y in [(0,0), (n-7,0), (0,n-7)])
    return ('<svg viewBox="0 0 %d %d" width="%d" height="%d" aria-label="Parcel QR code" style="display:block" '
            'fill="#1C3255">%s%s</svg>' % (n, n, size, size, "".join(cells), eyes))

countdown = storage_clock   # kept as an alias; the component now lives in sslib

# ── j4-01 · Parcels: three tabs, one screen ─────────────────────────────────
# All / Incoming / Sent were three pages, which meant three loads, three sets
# of calls and a white flash between taps. They are one screen now and the
# tabs swap the panel in place.
INCOMING = (
  prow("B6N1Q", "From Sokoni Traders &middot; to your door", "Ksh 260 due &mdash; code held",
       st_chip("In transit", "transit"), href=f("j3-04"), select=True,
       action=live_status("Brian O. &middot; 1.2 km away &middot; arriving ~11:40 AM"))
  + prow("P7H6H", "From Amin M. &middot; Kilimani Pod", "Free storage until 3:20 pm",
         st_chip("Collect now", "collect"), href=f("j4-02"), select=True,
         action='<div class="row gap-12">'
                '<div class="grow" style="padding:9px 11px;background:#E1F5EE;border-radius:8px">'
                '<span style="font-size:10px;font-weight:600;letter-spacing:.14em;color:#0F6E56">'
                'COLLECTION PIN</span><span style="display:block;margin-top:1px;font-size:18px;'
                'font-weight:600;letter-spacing:.16em;color:#0F6E56">467800</span></div>'
                '<span class="row gap-4" style="padding:10px 12px;border:1.5px solid var(--brand);'
                'border-radius:8px;font-size:12px;font-weight:600;color:var(--brand)">%s Navigate</span></div>'
                % ico("nav", "width:14px"))
  + prow("K2M9D", "From Lucy M. &middot; Kilimani Pod", "Free storage until 6:40 pm",
         st_chip("Collect now", "collect"), href=f("j4-02"), select=True,
         action=live_status("In bay S since 2:10 pm &middot; 4 h 30 m of free storage left")))

SENT = (
  prow("PN-6VDRMQ", "To Lucy Mwikali &middot; Mirema Drive", "Ksh 320 paid",
       st_chip("In transit", "transit"), href=f("j2-08"), select=True,
       action=live_status("Brian O. &middot; 3.4 km away &middot; ETA 11:15 AM"))
  + prow("PN-2QW81C", "To Lucy Mwikali &middot; Ring Road pickup", "Booked 10:12 AM",
         st_chip("Pickup", "await"), href=f("j7-06"), select=True,
         action=live_status("Looking for a runner &middot; 9 free within 2 km"))
  + prow("P7X4K", "To Amin Mwangi &middot; Upperhill Central", "Collected 2:04 pm &middot; Ksh 100",
         st_chip("Delivered", "collect"), href=f("j3-08"), select=True)
  + prow("PN-4K2LX8", "To Faith Atieno &middot; Ruaka Pod", "26 h uncollected &mdash; Ksh 900 storage",
         st_chip("Action needed", "fail"), href=f("j7-01"), select=True)
  + prow("H3L7Z", "To Peter Kamau &middot; Ruaka Pod", "Free until 4:10 PM",
         st_chip("Collect now", "collect"), href=f("j4-02"), select=True))

ALL = (
  prow("B6N1Q", "Incoming &middot; from Sokoni Traders", "Ksh 260 due &mdash; code held",
       st_chip("In transit", "transit"), href=f("j3-04"), select=True,
       action=live_status("Brian O. &middot; 1.2 km away &middot; arriving ~11:40 AM"))
  + prow("P7H6H", "Incoming &middot; from Amin M.", "Kilimani Pod &middot; free until 3:20 pm",
         st_chip("Collect now", "collect"), href=f("j4-02"), select=True)
  + prow("PN-6VDRMQ", "Sent &middot; to Lucy Mwikali", "Mirema Drive &middot; Brian O. carrying",
         st_chip("In transit", "transit"), href=f("j2-08"), select=True)
  + prow("P7X4K", "Sent &middot; to Amin Mwangi", "Upperhill Central &middot; collected 2:04 pm",
         st_chip("Delivered", "collect"), href=f("j3-08"), select=True)
  + prow("PN-4K2LX8", "Sent &middot; to Faith Atieno", "Ruaka Pod &middot; 26 h uncollected",
         st_chip("Action needed", "fail"), href=f("j7-01"), select=True))

screen("j4-01", "Parcels",
  appbar("Parcels")
  + inpage_tabs([("all", "All", "8"), ("in", "Incoming", "3"), ("sent", "Sent", "5")], "in")
  + '  <div class="pad" style="flex:none;padding-bottom:12px">%s</div>\n'
    % push("Brian is 1.2 km away", "B6N1Q is on its way to your door. Ksh 260 due before it is released.")
  + sc(tabpanel("all", ALL)
       + tabpanel("in", INCOMING, on=True)
       + tabpanel("sent", SENT),
       cls="has-tabbar", style="padding:0;background:#fff")
  + select_bar("Share tracking", f("j4-07")),
  tabbar_name="Parcels")

# ── j4-02 ────────────────────────────────────────────────────────────────────
screen("j4-02", "Collect &middot; PIN",
  appbar("P7H6H", back=f("j4-01"), right="Share tracking")
  + svgmap(178, [(206,86,"Kilimani Pod",True)], [], route=[(40,150),(114,124),(176,100),(200,98)])
  + sc(route_card("Nairobi CBD Pod", "Kilimani Pod",
                  "From Amin M. &middot; bay M &middot; 1.1 km, closes 10:00 pm")
       + '<div style="margin-top:12px">%s</div>'
         % codebox("4 6 7 8 0 0", "Collection PIN", "Type this on the Pod keypad. Bay M opens.", tone="teal")
       + '<div style="margin-top:12px">%s</div>'
         % countdown("Free until 3:20 pm",
                     "After that Ksh 50 an hour, charged to you. We will warn you first."))
  + footer(btn("Directions to Kilimani Pod", f("j4-03"), icon="nav")))

# ── j4-03 ────────────────────────────────────────────────────────────────────
screen("j4-03", "At the Pod",
  appbar("At the Pod", back=f("j4-02"))
  + sc(route_card("Nairobi CBD Pod", "Kilimani Pod", "From Amin M. &middot; bay M &middot; you are here")
       + '<div class="card center" style="margin-top:12px;display:flex;flex-direction:column;align-items:center;'
         'gap:12px;padding:18px">%s<span class="tiny">Or scan this at the Pod screen</span></div>' % qr(150)
       + '<div style="margin-top:12px">%s</div>' % codebox("4 6 7 8 0 0", "Collection PIN", tone="teal")
       + card(eyebrow("If the bay will not open")
              + '<p class="small" style="margin:9px 0 0">The PIN expires when storage ends. If it is past '
                '3:20 pm, settle the storage charge and a new PIN is issued.</p>'
                '<p class="small" style="margin:7px 0 0">Bay jammed? Report it here and the host opens it '
                'for you.</p>', style="margin-top:12px;background:var(--page)"))
  + footer(btn("Bay opened &mdash; collected", f("j4-04"), kind="dark", icon="check")
           + '<div style="margin-top:9px">%s</div>' % btn("Report a problem", f("j7-04"), kind="secondary")))

# ── j4-04 ────────────────────────────────────────────────────────────────────
screen("j4-04", "Collected",
  sc(card('<div class="center">%s<h2 class="h-md green" style="margin:9px 0 0">Collected.</h2>'
          '<p class="small" style="margin:3px 0 0;color:#C6CEDA">Kilimani Pod &middot; today, 2:04 pm '
          '&middot; no storage charged</p></div>' % ico("check", "width:42px;color:var(--green)"),
          cls="card-navy", style="padding:22px 18px")
     + '<div style="margin-top:13px">%s</div>'
       % route_card("Nairobi CBD Pod", "Kilimani Pod", "From Amin M. &middot; no storage charged")
     + card(eyebrow("Parcel journey")
            + '<div style="margin-top:12px">%s</div>' % journey([
                ("Dropped at Nairobi CBD Pod", "Today, 10:20 AM", "done"),
                ("In transit", "Vincent Otieno &middot; 11:02 AM", "done"),
                ("Deposited at Kilimani Pod", "1:14 PM &middot; bay M", "done"),
                ("Collected by you", "2:04 PM &middot; PIN 467800", "done")]), style="margin-top:13px")
     + '<a class="card card-tint row gap-12" href="%s" style="margin-top:13px;text-decoration:none;color:inherit">'
       '%s<span class="grow"><span class="bold" style="display:block;font-size:13.5px">Send something back</span>'
       '<span class="tiny">You are standing at a Pod. Two taps and it is on its way.</span></span>%s</a>'
       % (f("j1-02"), ico("package", "width:18px;color:var(--brand)"), ico("chevron", "width:16px")),
     cls="pad has-tabbar"),
  tabbar_name="Parcels")

# ── j4-05 ────────────────────────────────────────────────────────────────────
screen("j4-05", "Storage charging",
  appbar("P7H6H", back=f("j4-01"))
  + sc(card('%s' % st_chip("Collect now &middot; storage charging", "await"))
       + '<div style="margin-top:12px">%s</div>'
         % route_card("Nairobi CBD Pod", "Kilimani Pod", "From Amin Mwangi &middot; bay M since 1:14 pm")
       + '<div style="margin-top:12px">%s</div>'
         % money("Storage accrued", "Ksh 150",
                 "Ksh 50 an hour since 3:20 pm. Yours to settle, and it clears when you collect.")
       + '<div style="margin-top:9px">%s</div>'
         % storage_clock("3 hours over", "Free storage ended at 3:20 pm today.", tone="warn")
       + card(eyebrow("What happens next")
              + '<div style="margin-top:12px">%s</div>' % journey([
                  ("Free storage ended", "3:20 pm today", "done"),
                  ("Charging Ksh 50 / hour", "Ksh 150 so far", "now"),
                  ("We warn you again", "Tomorrow, 3:20 pm", "todo"),
                  ("Returned to sender", "In 3 days &mdash; charges stop there", "todo")]),
              style="margin-top:12px")
       + '<div style="margin-top:12px">%s</div>'
         % codebox("&bull; &bull; &bull; &bull; &bull; &bull;", "Collection PIN",
                   "Settle Ksh 150 and a fresh PIN is issued. The old one expired when free storage ended.",
                   held=True))
  + footer(btn("Pay Ksh 150 and collect", f("j3-06"), icon="lock")))

# ── j4-06 · the SMS a stranger gets ─────────────────────────────────────────
screen("j4-06", "SMS to a stranger",
  sc(eyebrow("Receiver has no account", "color:var(--ink-soft)")
     + '<div class="sms" style="margin-top:14px"><div class="from">PINNEDFLOW</div>'
       '<p>A parcel from Amin M. is waiting for you at Kilimani Pod, bay M.<br><br>'
       'Collection PIN <b style="letter-spacing:.1em">467800</b><br>'
       'Free until 3:20 pm, then Ksh 50/hr.<br><br>'
       'Track it: <span class="pink">pinnedflow.app/t/P7H6H</span></p></div>'
     + '<p class="small" style="margin:16px 0 0">No account, no app, no friction &mdash; the PIN is in the '
       'message and the Pod opens. The link is the only thing asking for anything, and it asks for nothing.</p>',
     style="background:#E4E7EB")
  + footer(btn("Open the tracking link", f("j4-07"), icon="arrow")))

# ── j4-07 · the public page ──────────────────────────────────────────────────
screen("j4-07", "Public tracking page",
  '  <div class="between pad" style="flex:none;padding-top:4px;padding-bottom:12px;background:#fff;'
  'border-bottom:1px solid var(--line)">'
  '<span class="row gap-4"><span style="font-size:17px;font-weight:600;letter-spacing:-.02em">Pinned</span>'
  '<span class="pink" style="font-size:11px;font-weight:600;letter-spacing:.1em">FLOW</span></span>'
  '<a href="%s" class="btn btn-secondary btn-sm" style="width:auto;padding:0 14px">Use app</a></div>\n' % f("j4-08")
  + sc(card('<div class="between">%s<span style="font-size:14px;font-weight:600;letter-spacing:.06em">P7H6H</span>'
            '</div>' % st_chip("Collect now", "collect"))
       + '<div style="margin-top:12px">%s</div>'
         % route_card("Nairobi CBD Pod", "Kilimani Pod", "From Amin M. &middot; bay M")
       + '<div class="card card-tint row gap-12" style="margin-top:12px">%s'
         '<span><span class="tiny">Direction to pick-up point</span>'
         '<span class="bold" style="display:block;font-size:13.5px">Kilimani Pod &middot; closing at 10 pm</span>'
         '</span></div>' % ico("nav", "width:17px;color:var(--brand)")
       + '<div style="margin-top:12px">%s</div>' % codebox("4 6 7 8 0 0", "Collection PIN", tone="teal")
       + '<div style="margin-top:12px">%s</div>' % countdown("Free until 3:20 pm", "Then Ksh 50 an hour.")
       + card(eyebrow("Parcel journey")
              + '<div style="margin-top:12px">%s</div>' % journey([
                  ("Booked at Nairobi CBD", "Today, 10:20 AM", "done"),
                  ("Dispatched", "Vincent Otieno &middot; 11:02 AM", "done"),
                  ("Arrived Kilimani Pod", "1:14 PM", "done")]), style="margin-top:12px"),
       style="background:#E4E7EB")
  + footer(btn("Get the app and keep your parcels here", f("j4-08"), icon="arrow")))

# ── j4-08 · claim ────────────────────────────────────────────────────────────
screen("j4-08", "Claim in the app",
  svgmap(236, [(100,116,None,False),(206,160,"Kilimani Pod",True),(324,88,None,False)],
         [(148,204,28),(280,128,-150)], tag="Live &middot; 9 runners")
  + sc('<h1 class="h-lg" style="margin:0">One parcel is already yours.</h1>'
       '<p class="small" style="margin:8px 0 0">Confirm the number the message came to and P7H6H moves into '
       'your Parcels. Everything after that &mdash; the PIN, the countdown, the next one &mdash; lives here.</p>'
       + '<div style="margin-top:14px">%s</div>' % field("Your phone number", "cp", "0722 118 640")
       + '<div style="margin-top:12px">%s</div>'
         % route_card("Nairobi CBD Pod", "Kilimani Pod",
                      "P7H6H from Amin M. &middot; free until 3:20 pm"))
  + footer(btn("Claim this parcel", f("j4-01"), icon="arrow")
           + '<p class="tiny center" style="margin:10px 0 0">Claiming creates an individual account. '
             'You can send from it straight away.</p>'))
PIN = """<svg width="17" height="20" viewBox="0 0 16 20" aria-hidden="true"><path d="M8 0C3.6 0 0 3.5 0 7.9 0 13.6 8 20 8 20s8-6.4 8-12.1C16 3.5 12.4 0 8 0z" fill="currentColor"/><circle cx="8" cy="7.7" r="2.9" fill="#fff"/></svg>"""


# ── j9-19 · the receiver confirms where it is coming ───────────────────────
# Their own page: no login, no app. The sender guessed at the address and the
# page says so. They may move it within 500 m and the price does not follow —
# a price that moved with a correction would make correcting it a risk.
#
# REVISED RULE (2026-11-24): this is refinement on a LIVE trip, not a gate.
# The runner is already coming. Nothing on this screen may say otherwise.
screen("j9-19", "Confirm your delivery address",
  '  <div class="between pad" style="flex:none;padding-top:4px;padding-bottom:12px;background:#fff;'
  'border-bottom:1px solid var(--line)">'
  '<span class="row gap-4"><span style="font-size:17px;font-weight:600;letter-spacing:-.02em">Pinned'
  '</span><span class="pink" style="font-size:11px;font-weight:600;letter-spacing:.1em">FLOW</span></span>'
  '<a href="@APP@" class="btn btn-secondary btn-sm" style="width:auto;padding:0 14px">Use app</a></div>\n'
    .replace("@APP@", f("j4-08"))
  + sc('<section class="pcpanel" data-confirm-address>'
       + '<div class="pcstep">Confirm &middot; Where to bring it</div>'
       + '<h1 class="pch">Confirm your delivery address</h1>'
       + '<div class="pcaddrlabel">Your delivery address</div>'
       + '<div class="pcfield"><span class="mk">@PIN@</span>'
         '<input type="text" value="Kileleshwa, Gatundu Road" aria-label="Your delivery address" '
         'data-pc-input>'
         '<button type="button" data-pc-edit aria-label="Edit address">@EDIT@</button>'
         '<button type="button" data-pc-clear aria-label="Clear delivery address">@X@</button></div>'
       + '<p class="pcaddrhint">James set this address &mdash; edit or clear it if it&rsquo;s not you. '
         'You can move it up to <b>500 m</b>; the price stays the same.</p>'
       + '<button type="button" class="pcuseloc" data-pc-locate>@PIN2@'
         '<span data-pc-locate-label>Use my current location</span></button>'
       + '<p class="pcerror" data-pc-error hidden>That&rsquo;s more than 500 m from the address James '
         'set. Please contact James to change it.</p>'
       + '<div class="pcband"><div><div class="gl">Your delivery</div>'
         '<div class="gs">Nothing to pay &mdash; James settled the trip</div></div>'
         '<div class="gp">&#10003; Paid</div></div>'
       + '<div style="margin-top:14px">@CTA@</div>'
       + '<p class="pcnote">No app, no account. Your handover code is on the tracking screen.</p>'
       + '</section>',
       style="background:#E4E7EB")
    .replace("@PIN@", PIN).replace("@PIN2@", PIN.replace('width="17" height="20"', 'width="13" height="15"'))
    .replace("@EDIT@", ico("pin", "width:13px")).replace("@X@", "&times;")
    .replace("@CTA@", btn("Confirm &amp; track", f("j4-07"), icon="arrow")))

import sslib; print("J4 done, total", len(sslib._written))


