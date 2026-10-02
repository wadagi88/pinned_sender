# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sslib import *

def push(title, body, tone="brand"):
    return '<div class="pushcard %s">%s<span><b>%s</b><span>%s</span></span></div>' % (tone, ico("bell"), title, body)


# ── j3-02 ────────────────────────────────────────────────────────────────────
screen("j3-02", "Booked &middot; receiver pays",
  sc(card('<div class="center">%s<h2 class="h-md green" style="margin:9px 0 0">Booked.</h2>'
          '<p class="small" style="margin:3px 0 0;color:#C6CEDA">Drop at Wangige Center &mdash; Amin pays on '
          'delivery</p></div>' % ico("check", "width:42px;color:var(--green)"),
          cls="card-navy", style="padding:20px 18px")
     + '<div style="margin-top:13px">%s</div>'
       % codebox("P7H6H", "Parcel code", "Write this on the parcel before you go.")
     + '<div style="margin-top:13px">%s</div>'
       % money("Amin owes", "Ksh 260",
               "We have told him. He can pay any time before the runner reaches him &mdash; and his code is "
               "issued the moment he does."))
  + footer(btn("Directions to Wangige Center", f("j1-08"), icon="nav")
           + '<div style="margin-top:9px">%s</div>' % btn("Back to map", f("j1-02"), kind="secondary")))

# ── j3-03 · the receiver sees it arrive ──────────────────────────────────────
screen("j3-03", "Incoming",
  appbar("Parcels")
  + ptabs("Incoming")
  + '  <div class="pad" style="flex:none;padding-bottom:12px">%s</div>\n'
    % push("A parcel is coming to you",
           "Sokoni Traders sent you a parcel from Wangige Center. Ksh 260 due before it is released.")
  + sc(prow("P7H6H", "From Sokoni Traders &middot; Wangige Center", "Ksh 260 due &mdash; code held",
            st_chip("Payment due", "await"), href=f("j3-04"),
            action='<div class="row gap-12" style="padding:9px 11px;background:#FEF7E6;border-radius:8px">'
                   '%s<span class="grow bold" style="font-size:12px;color:#8A6A12">Pay to get your handover '
                   'code</span>%s</div>' % (ico("lock", "width:15px;color:#8A6A12"),
                                            ico("chevron", "width:14px;color:#8A6A12")))
       + '<p class="tiny center" style="margin:22px 0 0">Nothing else on the way.</p>',
       cls="has-tabbar", style="padding:0;background:#fff"),
  tabbar_name="Parcels")

# ── j3-04 · the hold, seen from the receiver's side ──────────────────────────
screen("j3-04", "Code held",
  appbar("P7H6H", back=f("j3-03"), right="Share tracking")
  + sc(card('<div class="between">%s<span class="tiny">Arriving ~11:40 AM</span></div>'
            % st_chip("Payment due", "await"))
       + '<div style="margin-top:12px">%s</div>'
         % route_card("Wangige Center", "Your door, Gatundu Road",
                      "From Sokoni Traders &middot; arriving ~11:40 AM", to_net="runner")
       + '<div style="margin-top:12px">%s</div>'
         % codebox("&bull; &bull; &bull; &bull; &bull; &bull;", "Handover code",
                   "Locked until Ksh 260 is paid. The runner cannot release the parcel without it.", held=True)
       + '<div style="margin-top:12px">%s</div>'
         % money("Delivery fee", "Ksh 260", "Set to pay-on-delivery by Sokoni Traders")
       + card(eyebrow("Parcel journey")
              + '<div style="margin-top:12px">%s</div>' % journey([
                  ("Dropped at Wangige Center", "Today, 9:02 AM", "done"),
                  ("Collected by runner", "Brian Otieno &middot; 10:34 AM", "done"),
                  ("On the way to you", "ETA 11:40 AM", "now"),
                  ("Released to you", "Needs your handover code", "todo")]),
              style="margin-top:12px"))
  + footer(btn("Pay Ksh 260 to release", f("j3-05"), icon="lock")))

# ── j3-05 ────────────────────────────────────────────────────────────────────
def paymethod(name, sub, sel=False):
    return ('<button class="row gap-12" type="button" style="width:100%%;padding:13px;background:%s;'
            'border:1.5px solid %s;border-radius:12px;font-family:inherit;text-align:left;cursor:pointer">%s'
            '<span class="grow"><span class="bold" style="display:block;font-size:14px">%s</span>'
            '<span class="tiny">%s</span></span>%s</button>'
            % ("var(--brand-tint)" if sel else "#fff", "var(--brand)" if sel else "var(--line-strong)",
               ico("card", "width:20px;color:%s" % ("var(--brand)" if sel else "var(--ink-soft)")), name, sub,
               ico("check", "width:18px;color:var(--brand)") if sel else ""))

screen("j3-05", "Pay to release",
  appbar("Pay to release", back=f("j3-04"))
  + sc(route_card("Wangige Center", "Your door, Gatundu Road",
                  "From Sokoni Traders &middot; arriving ~11:40 AM", to_net="runner")
       + '<div style="margin-top:12px">%s</div>'
         % money("Delivery fee", "Ksh 260", "What Sokoni Traders set you to pay")
       + '<div class="row gap-12" style="margin-top:12px;padding:12px 13px;background:var(--page);'
         'border-radius:12px">%s<span class="tiny">Nothing is owed for goods on this parcel. Goods owed would '
         'be listed separately and would hold the code in the same way.</span></div>'
         % ico("check", "width:17px")
       + '<div style="margin-top:12px">%s</div>' % money("Total to pay", "Ksh 260", tone="total")
       + eyebrow("Pay with", "margin-top:14px")
       + '<div class="stack" style="gap:9px;margin-top:8px">%s%s</div>'
         % (paymethod("M-Pesa", "0722 *** 640", True), paymethod("Card", "Visa or Mastercard")))
  + footer(btn("Pay Ksh 260", f("j3-06"), icon="lock")))

# ── j3-06 ────────────────────────────────────────────────────────────────────
screen("j3-06", "M-Pesa request",
  sc('<div class="center" style="margin:auto 0">'
     '<span style="display:inline-flex;align-items:center;justify-content:center;width:86px;height:86px;'
     'background:var(--brand-tint);border-radius:50%%">%s</span>'
     '<h2 class="h-md" style="margin:18px 0 0">Check your phone</h2>'
     '<p class="small" style="margin:8px 0 0">We sent an M-Pesa request to <b>0722 *** 640</b> for '
     '<b>Ksh 260</b>. Enter your PIN there and this screen moves on by itself.</p>'
     '<div class="row gap-12" style="display:inline-flex;margin-top:20px;padding:9px 14px;background:var(--chip);'
     'border-radius:999px">%s<span class="tiny">Waiting &middot; 00:48</span></div></div>'
     % (ico("card", "width:38px;color:var(--brand)"), ico("clock", "width:15px")),
     style="justify-content:center")
  + footer(btn("I have paid", f("j3-07"))
           + '<div style="margin-top:9px">%s</div>'
             % btn("Send the request again", None, kind="secondary", icon="refresh",
                 stub="STK request sent again")))

# ── j3-07 ────────────────────────────────────────────────────────────────────
screen("j3-07", "Code released",
  appbar("P7H6H", back=f("j3-04"))
  + sc(card('<div class="center">%s<h2 class="h-sm green" style="margin:8px 0 0">Paid. Code released.</h2>'
            '<p class="tiny" style="margin:3px 0 0;color:#C6CEDA">Ksh 260 &middot; M-Pesa QJ72K4LM90</p></div>'
            % ico("check", "width:38px;color:var(--green)"), cls="card-navy", style="padding:18px")
       + '<div style="margin-top:12px">%s</div>'
         % route_card("Wangige Center", "Your door, Gatundu Road",
                      "From Sokoni Traders &middot; Brian O. 4 min away", to_net="runner")
       + '<div style="margin-top:12px">%s</div>'
         % codebox("4 6 7 8 0 0", "Handover code",
                   "Read this to Brian at your door. Do not send it ahead by message.", tone="teal")
       + card('<div class="row gap-12"><span style="display:flex;align-items:center;justify-content:center;'
              'width:42px;height:42px;background:var(--chip);border-radius:50%%">%s</span>'
              '<span class="grow"><span class="bold" style="display:block;font-size:14px">Brian Otieno</span>'
              '<span class="tiny">KMFQ 118R &middot; 4 min away</span></span>'
              '<a href="%s" style="display:grid;place-items:center;width:44px;height:44px;border:1.5px solid '
              'var(--brand);border-radius:50%%;color:var(--brand)">%s</a></div>'
              % (ico("person", "width:20px"), f("j2-07"), ico("check", "width:18px")),
              style="margin-top:12px")
       + '<p class="small" style="margin:12px 0 0">Verify the runner before you read the code out. The code is '
         'what releases the parcel &mdash; once it is given, the delivery is closed.</p>')
  + footer(btn("Delivered &mdash; done", f("j3-08"), kind="dark", icon="check")))

# ── j3-08 ────────────────────────────────────────────────────────────────────
screen("j3-08", "Delivered",
  appbar("P7H6H", back=f("j3-03"))
  + sc(card('<div class="between">%s<span class="tiny">Today, 11:38 AM</span></div>'
            % st_chip("Delivered", "collect"))
       + '<div style="margin-top:12px">%s</div>'
         % route_card("Wangige Center", "Your door, Gatundu Road",
                      "From Sokoni Traders &middot; handed over 11:38 AM", to_net="runner")
       + card(eyebrow("Parcel journey")
              + '<div style="margin-top:12px">%s</div>' % journey([
                  ("Dropped at Wangige Center", "Today, 9:02 AM", "done"),
                  ("Collected by runner", "Brian Otieno &middot; 10:34 AM", "done"),
                  ("Delivery fee paid", "Ksh 260 &middot; 11:12 AM", "done"),
                  ("Released to you", "Code 467800 &middot; 11:38 AM", "done")]),
              style="margin-top:12px")
       + '<div style="margin-top:12px">%s</div>'
         % money("Receipt", "Ksh 260", "M-Pesa QJ72K4LM90 &middot; sent to your phone", tone="total")
       + '<a class="card card-tint row gap-12" href="%s" style="margin-top:12px;text-decoration:none;'
         'color:inherit">%s<span class="grow"><span class="bold" style="display:block;font-size:13.5px">'
         'Send one back?</span><span class="tiny">Your nearest Pod is 600 m away.</span></span>%s</a>'
         % (f("j1-02"), ico("package", "width:18px;color:var(--brand)"), ico("chevron", "width:16px")),
       cls="pad has-tabbar"),
  tabbar_name="Parcels")
import sslib; print("J3 done, total", len(sslib._written))
