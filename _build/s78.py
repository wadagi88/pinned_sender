# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sslib import *
from s4 import countdown
from s5 import workhead

def banner(title, body, tone="bad", icon="alert"):
    bg, bd, fg = {"bad": ("#FDECEC", "#F3C9C9", "#B83030"),
                  "warn": ("#FFF6E6", "#EEDCB4", "#96600A"),
                  "info": ("var(--info-tint)", "var(--info-line)", "#1D5FAA"),
                  "quiet": ("var(--page)", "var(--line)", "var(--ink-soft)")}[tone]
    return ('<div class="card" style="background:%s;border-color:%s"><div class="row gap-12" '
            'style="align-items:flex-start">%s<span>'
            '<span class="bold" style="display:block;font-size:13.5px;color:%s">%s</span>'
            '<span style="display:block;margin-top:3px;font-size:11.5px;line-height:1.5;color:%s">%s</span>'
            '</span></div></div>' % (bg, bd, ico(icon, "width:18px;color:%s" % fg), fg, title, fg, body))

# ── j7-01 ────────────────────────────────────────────────────────────────────
screen("j7-01", "At risk",
  appbar("PN-4K2LX8", back=f("j5-01"))
  + sc(banner("Nobody has collected this",
              "26 hours at Ruaka Pod. Ksh 900 of storage has accrued to Faith A., and the bay is needed. "
              "In 46 hours it returns to you.")
       + card('<div class="between">%s<span class="tiny">Sent 26 Sep</span></div>'
              % st_chip("Action needed", "fail"), style="margin-top:12px")
       + '<div style="margin-top:12px">%s</div>'
         % route_card("Wangige Center", "Ruaka Pod", "To Faith Atieno &middot; bay M")
       + '<div style="margin-top:12px">%s</div>'
         % money("Storage owed by Faith", "Ksh 900",
                 "Ksh 50 an hour since 3:20 pm yesterday. It is hers to settle, not yours.")
       + '<div style="margin-top:12px">%s</div>'
         % countdown("46 h until return",
                     "We have messaged Faith three times. You can keep waiting, pay her storage to unblock it, "
                     "or pull it back now.", tone="warn")
       + eyebrow("Your options", "margin-top:16px")
       + '<div class="stack" style="gap:9px;margin-top:8px">%s%s%s</div>'
         % (btn("Message Faith again", None, kind="quiet", icon="bell", stub="Message sent to Faith"),
            btn("Pay her Ksh 900 storage", f("j3-06"), kind="quiet", icon="card"),
            btn("Return it to me now", f("j7-02"), kind="secondary", icon="refresh")),
       cls="pad has-tabbar"),
  tabbar_name="Parcels")

# ── j7-02 ────────────────────────────────────────────────────────────────────
screen("j7-02", "Return",
  appbar("Return this parcel", back=f("j7-01"))
  + sc(route_card("Ruaka Pod", "Wangige Center", "Pulling it back from Faith Atieno")
       + '<div style="margin-top:12px">%s</div>'
         % banner("Returning stops the storage clock",
                  "Charges to Faith stop the moment a runner lifts it. What has already accrued stays "
                  "owed by her.", "warn", "clock")
       + card(eyebrow("Where should it come back to?")
              + '<div style="margin-top:10px">%s</div>' % ends("A Pod near me", "My address", "A Pod near me")
              + '<div class="row gap-12" style="margin-top:10px;padding:12px 13px;background:var(--page);'
                'border-radius:8px">%s<span class="grow bold" style="font-size:13.5px">Wangige Center</span>'
                '<span class="tiny">0.4 km</span></div>' % ico("locker", "width:17px;color:var(--brand)"),
              style="margin-top:12px")
       + '<div style="margin-top:12px">%s</div>'
         % money("Return leg", "Ksh 140", "Ruaka Pod back to Wangige Center")
       + '<div style="margin-top:9px">%s</div>'
         % money("You pay", "Ksh 0", "Set against Faith&rsquo;s storage debt &mdash; you are not charged "
                 "twice for a delivery that did not happen.", tone="total"))
  + footer(btn("Bring it back to Wangige", f("j7-03"), icon="refresh")))

# ── j7-03 ────────────────────────────────────────────────────────────────────
screen("j7-03", "Returned to you",
  appbar("PN-4K2LX8", back=f("j7-01"))
  + sc(card('<div class="between">%s<span class="tiny">Today, 4:12 PM</span></div>'
            % st_chip("Back with you", "quiet"))
       + '<div style="margin-top:12px">%s</div>'
         % route_card("Ruaka Pod", "Wangige Center", "Back with you &middot; bay M, free for 8 hours")
       + '<div style="margin-top:12px">%s</div>'
         % codebox("8 1 4 2 0 9", "Your collection PIN", "Same Pod, same keypad. Free until midnight.", tone="teal")
       + card(eyebrow("Parcel journey")
              + '<div style="margin-top:12px">%s</div>' % journey([
                  ("Dropped at Wangige Center", "26 Sep, 9:02 AM", "done"),
                  ("Deposited at Ruaka Pod", "26 Sep, 1:40 PM", "done"),
                  ("Not collected &mdash; return triggered", "27 Sep, 3:44 PM", "done"),
                  ("Back at Wangige Center", "Today, 4:12 PM", "now")]), style="margin-top:12px")
       + '<div style="margin-top:12px">%s</div>'
         % money("Still owed by Faith", "Ksh 900",
                 "Storage plus the return leg. We keep chasing it; you do not have to."),
       cls="pad has-tabbar"),
  tabbar_name="Parcels")

# ── j7-04 ────────────────────────────────────────────────────────────────────
def problem(label, sub, href):
    return ('<a class="row gap-12" href="%s" style="padding:13px;background:#fff;border:1px solid var(--line);'
            'border-radius:12px;text-decoration:none;color:inherit">%s<span class="grow">'
            '<span class="bold" style="display:block;font-size:14px">%s</span>'
            '<span class="tiny">%s</span></span>%s</a>'
            % (href, ico("alert", "width:19px"), label, sub, ico("chevron", "width:16px")))

screen("j7-04", "Report a problem",
  appbar("Report a problem", back=f("j4-03"))
  + sc('<div class="card row gap-12" style="background:var(--page)">'
       '<span class="grow" style="font-size:13.5px;font-weight:600;letter-spacing:.06em">PN-4K2LX8</span>%s</div>'
       % st_chip("In transit", "transit")
       + eyebrow("What went wrong?", "margin-top:14px")
       + '<div class="stack" style="gap:9px;margin-top:8px">%s%s%s%s%s</div>'
         % (problem("The bay will not open", "PIN rejected, or the door is jammed", f("j7-05")),
            problem("It never arrived", "Marked delivered, but not to me", f("j7-05")),
            problem("It arrived damaged", "Photos help &mdash; you can add them next", f("j7-05")),
            problem("Wrong parcel", "The code on it is not mine", f("j7-05")),
            problem("The runner was not who the app said", "Report a mismatch", f("j7-05"))))
  + footer(btn("Continue", f("j7-05"), icon="arrow")))

# ── j7-05 ────────────────────────────────────────────────────────────────────
screen("j7-05", "Under investigation",
  appbar("PN-4K2LX8", back=f("j7-04"))
  + sc(banner("We are looking for it",
              "A case is open. Someone from Pinned will call 0720 *** 991 within two hours, and the Pod and the "
              "runner are both being checked.", "info")
       + '<div style="margin-top:12px">%s</div>'
         % route_card("Wangige Center", "Ruaka Pod", "To Faith Atieno &middot; case CASE-7741")
       + card('<div class="between">%s<span class="tiny">CASE-7741</span></div>'
              '<div style="margin-top:11px">%s</div>'
              % (st_chip("Under investigation", "transit"), journey([
                  ("You reported it", "Today, 4:20 PM", "done"),
                  ("Pod bay audited", "Ruaka Pod &middot; 4:31 PM", "done"),
                  ("Runner contacted", "Brian Otieno &middot; in progress", "now"),
                  ("Outcome and refund decision", "Within 24 hours", "todo")])), style="margin-top:12px")
       + card(eyebrow("While this is open")
              + '<p class="small" style="margin:9px 0 0">Storage stops accruing.</p>'
                '<p class="small" style="margin:7px 0 0">Nothing more is charged to you or the receiver.</p>'
                '<p class="small" style="margin:7px 0 0">If it is not found, the delivery fee is refunded in '
                'full and the goods claim opens separately.</p>',
              style="margin-top:12px;background:var(--page)"))
  + footer(btn("Add photos", None, kind="secondary", icon="camera", stub="Camera is not in this prototype")))

# ── j7-06 ────────────────────────────────────────────────────────────────────
screen("j7-06", "Cancel and refund",
  appbar("Cancel this send", back=f("j2-06"))
  + sc('<div class="card row gap-12" style="background:var(--page)">'
       '<span class="grow" style="font-size:13.5px;font-weight:600;letter-spacing:.06em">PN-2QW81C</span>%s</div>'
       '<p class="tiny" style="margin:7px 0 0">Booked 10:12 AM &middot; no runner has lifted it yet</p>'
       % st_chip("Pickup", "await")
       + '<div style="margin-top:12px">%s</div>'
         % route_card("Ring Road Kilimani", "Mirema Drive, Roysambu",
                      "To Lucy Mwikali &middot; no runner has lifted it yet",
                      from_net="runner", to_net="runner")
       + '<div style="margin-top:12px">%s</div>'
         % money("Trip fee you paid", "Ksh 320", "Cancellation fee: none, because nothing has moved.")
       + '<div style="margin-top:9px">%s</div>'
         % money("Refunded to M-Pesa", "Ksh 320", "0720 *** 991 &middot; usually within minutes", tone="total")
       + '<div style="margin-top:12px">%s</div>'
         % banner("Free only until a runner lifts it",
                  "Once a runner has your parcel, cancelling becomes a return and the leg is charged. You will "
                  "see that price before you confirm.", "warn", "clock"))
  + footer(btn("Cancel and refund Ksh 320", f("j4-01"), kind="secondary")
           + '<div style="margin-top:9px">%s</div>' % btn("Keep the send", f("j2-06"), kind="quiet")))

# ── j7-07 ────────────────────────────────────────────────────────────────────
screen("j7-07", "Not live here yet",
  wizhead(1, "Doorstep &rarr; Doorstep")
  + sc('<div class="route2">'
       + end_section("to",
           ends("At their Pod", "At their door", "At their door")
           + '<div class="row gap-12" style="margin-top:10px;padding:11px 12px;background:#fff;'
             'border:1.5px solid #96600A;border-radius:8px">%s'
             '<span class="grow" style="font-size:14px">Kitengela, Acacia Estate</span></div>'
             % ico("pin", "width:17px;color:#96600A"))
       + '</div>'
       + '<div style="margin-top:12px">%s</div>'
         % banner("Not live in Kitengela yet",
                  "No runners are onboarded there, so we will not quote a price we cannot keep. Two things "
                  "still work from here.", "warn", "pin")
       + '<a class="card card-tint row gap-12" href="%s" style="margin-top:12px;text-decoration:none;'
         'color:inherit;border-color:var(--brand)">%s<span class="grow">'
         '<span class="bold" style="display:block;font-size:14px;color:var(--brand-dark)">'
         'Send to Athi River Pod instead</span>'
         '<span class="tiny" style="color:var(--brand-dark)">9 km from Kitengela &middot; the nearest live point'
         '</span></span>%s</a>' % (f("j1-02"), ico("locker", "width:22px;color:var(--brand)"),
                                   ico("chevron", "width:16px;color:var(--brand)"))
       + '<button class="card row gap-12" type="button" style="width:100%%;margin-top:9px;font-family:inherit;'
         'text-align:left;cursor:pointer">%s<span class="grow">'
         '<span class="bold" style="display:block;font-size:14px">Tell me when Kitengela goes live</span>'
         '<span class="tiny">One message, when it happens</span></span></button>' % ico("bell", "width:22px")))

# ── j7-08 ────────────────────────────────────────────────────────────────────
screen("j7-08", "Offline",
  appbar("Drop it off", back=f("j1-08"))
  + '  <div class="row gap-12 pad" style="flex:none;padding-top:11px;padding-bottom:11px;'
    'background:var(--navy-soft);color:#fff">%s<span class="bold" style="font-size:12px;'
    'color:rgba(255,255,255,.9)">No signal &mdash; showing what we already had</span></div>\n'
    % ico("nosignal", "width:17px;color:var(--green)")
  + sc(codebox("P7X4K", "Write this on the parcel",
               "Issued when you booked, so it works with no signal at all.")
       + '<div style="margin-top:12px">%s</div>'
         % route_card("Wangige Center", "Upperhill Central",
                      "Bay M held until 1:00 pm &middot; last checked 11 min ago")
       + '<div style="margin-top:12px">%s</div>'
         % banner("The bay still opens",
                  "The Pod keypad works offline. Drop as normal &mdash; the receipt and the timeline will catch "
                  "up the moment you have signal again.", "quiet", "check")
       + card(eyebrow("What is stale on this screen")
              + '<p class="small" style="margin:9px 0 0">Live bay counts &mdash; frozen at 11 min ago</p>'
                '<p class="small" style="margin:7px 0 0">Runner positions &mdash; hidden rather than wrong</p>'
                '<p class="small" style="margin:7px 0 0">Your codes &mdash; not stale; they were issued to you</p>',
              style="margin-top:12px"))
  + footer(btn("Open bay M", f("j4-01"), icon="locker")))

# ══ J8 ═══════════════════════════════════════════════════════════════════════
def arow(title, sub, href=None, icon=None):
    ic = '<span style="display:grid;place-items:center;width:30px;height:30px;flex:none;border-radius:8px;' \
         'background:var(--chip);color:var(--ink-soft)">%s</span>' % ico(icon, "width:15px") if icon else ""
    inner = ('%s<span class="grow"><span class="bold" style="display:block;font-size:14.5px">%s</span>'
             '<span class="tiny">%s</span></span>%s' % (ic, title, sub, ico("chevron", "width:17px")))
    if href: return '<a class="listrow" href="%s">%s</a>' % (href, inner)
    return '<div class="listrow">%s</div>' % inner

# ── j8-01 · the individual's account ────────────────────────────────────────
screen("j8-01", "Account",
  appbar("Account")
  + '  <div class="center" style="flex:none;padding:22px 18px 20px;background:var(--navy);color:#fff">'
    '<div style="display:inline-flex;align-items:center;justify-content:center;width:72px;height:72px;'
    'background:var(--chip);border-radius:50%;font-size:24px;font-weight:600;color:var(--brand)">JO</div>'
    '<h2 class="h-sm" style="margin:10px 0 0;color:#fff">James Odipo</h2>'
    '<p class="tiny" style="margin:2px 0 0;color:rgba(255,255,255,.7)">0720 *** 991 &middot; '
    '<span style="color:var(--green)">Individual</span></p></div>\n'
  + '  <div class="pad" style="flex:none;padding-top:14px;padding-bottom:4px">%s'
    '<p class="tiny center" style="margin:9px 0 0">28 parcels this month. Past about twenty, the single '
    'flow starts costing you time.</p></div>\n'
    % btn("Upgrade to a business account", f("j8-03"), icon="shop")
  + sc(arow("Activity", "Every payment, code and sign-in", f("j9-12"), icon="chart")
       + arow("Saved receivers", "12 contacts", icon="person")
       + arow("Payment methods", "M-Pesa 0720 *** 991", icon="card")
       + arow("Help and support", "Claims, FAQs, contact", icon="info")
       + '<div class="pad" style="padding-top:16px">%s</div>'
         % btn("Log out", f("j0-01"), kind="secondary"),
       cls="has-tabbar", style="padding:0"),
  tabbar_name="Account")

# ── j8-03 · individual to business, in one screen ───────────────────────────
screen("j8-03", "Become a business",
  appbar("Business account", back=f("j8-01"))
  + sc('<div class="card" style="background:#EEF5D8;border-color:#DCE9BC">'
       '<div class="eyebrow" style="color:#3F5A0F">What you gain</div>'
       '<p style="margin:8px 0 0;font-size:12.5px;line-height:1.55;color:#5B7A18">'
       'Notify customers instead of sending blind &middot; batch a pickup to several receivers &middot; '
       'send on account and settle weekly &middot; branches, staff and insights. '
       '<b>Same number, same 28 parcels of history.</b> Prices do not change.</p></div>'
       + card(eyebrow("Your business")
              + '<div class="stack" style="gap:12px;margin-top:11px">%s%s%s%s</div>'
                % (field("Business name", "bn", placeholder="Sokoni Traders"),
                   field("Admin name", "an", "James Odipo"),
                   phone_field("Phone number", "ap", "0720 952 991"),
                   field("Admin email", "ae", placeholder="you@sokoni.co.ke")),
              style="margin-top:12px")
       + card(eyebrow("Where you send from")
              + '<div style="margin-top:10px">%s</div>'
                % field("Pick-up point", "bl", "Woodvale Grove, Westlands")
              + '<button type="button" class="locbtn" data-locate style="margin-top:9px">%s'
                '<span class="grow">Drop a pin where I am now</span>%s</button>'
                % (ico("crosshair", "width:18px"), ico("chevron", "width:15px"))
              + '<div style="margin-top:9px;border-radius:12px;overflow:hidden">%s</div>'
                % svgmap(126, [(206, 58, "Your counter", True)], []).strip(),
              style="margin-top:12px")
       + card(eyebrow("More than one of anything?")
              + '<div class="stack" style="gap:9px;margin-top:10px">%s%s</div>'
                % (btn("Add branches", None, kind="quiet", icon="shop",
                       stub="Branches are added after the account is made"),
                   btn("Add staff", None, kind="quiet", icon="person",
                       stub="Staff are added after the account is made"))
              + '<p class="tiny" style="margin:10px 0 0">Both can wait. The first pick-up point is the '
                'head office and you can add the rest later.</p>',
              style="margin-top:12px"))
  + footer(btn("Create the business account", f("j5-01"), kind="dark", icon="arrow")
           + '<p class="tiny center" style="margin:10px 0 0">Your individual sending keeps working '
             'untouched while we check the details.</p>'))
import sslib; print("J7+J8 done, total", len(sslib._written))
