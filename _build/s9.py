# -*- coding: utf-8 -*-
"""The account-type layer, after the review.

Notify was three screens with an explanation under every control. It is one
screen now: the questions that differ are dropdowns, the answer that needs a
panel gets one, and the commentary is gone. A question nobody can answer
without a paragraph of help is the wrong question, not an under-explained one.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sslib import *
from s5 import workhead, hello
from s78 import banner, arow


def pickfield(label, fid, options, panel=False):
    """One line, one answer. `options` is [(value, label, selected)]."""
    opts = "".join('<option value="%s"%s>%s</option>' % (v, " selected" if sel else "", lab)
                   for v, lab, sel in options)
    return ('<div class="pickfield"><span class="k">%s</span>'
            '<select id="%s" aria-label="%s"%s>%s</select></div>'
            % (label, fid, label, ' data-select-panel' if panel else "", opts))


# ── j9-03 · the board, four tabs, one screen ────────────────────────────────
def boardrow(code, who, where, chip, href, action=None):
    return prow(code, who, where, chip, href=href, select=True, action=action)

# A parcel floats on ADDRESS KNOWN + GOODS OFF. Those are two different
# reasons not to be moving, and they used to look identical on this board —
# four rows all reading "Created", which told a counter nothing about which
# one needed chasing and which was simply under way.
CREATED = (
  boardrow("PN-7K21MD", "To Amin Mwangi &middot; 0722 118 640", "No address yet &mdash; not moving",
           st_chip("Waiting on them", "await"), f("j9-08"),
           action=live_status("Choice link sent 14 min ago &middot; not opened yet"))
  + boardrow("PN-9ZK33T", "To Grace Wanjiku &middot; Kilimani", "Goods to accept &mdash; not moving",
             st_chip("Waiting on them", "await"), f("j9-08"),
             action=live_status("Goods KES 2,400 &middot; a goods notification waits; a trip fee never does"))
  + boardrow("PN-3LQ88X", "To Faith Atieno &middot; Ruaka", "Address known, no goods &mdash; scheduled",
             st_chip("Scheduled", "transit"), f("j9-08"))
  + boardrow("PN-5TY09B", "To Peter Kamau &middot; Kilimani Pod", "Code written, not dropped yet",
             st_chip("Created", "quiet"), f("j9-08"))
  + boardrow("PN-2QW81C", "To Jane Njeri &middot; Runda", "Needs a phone number",
             st_chip("Fix this", "fail"), f("j5-04")))

MOVING = (
  boardrow("PN-6VDRMQ", "To Lucy Mwikali &middot; Mirema Drive", "Brian O. carrying",
           st_chip("In transit", "transit"), f("j2-08"),
           action=live_status("3.4 km from Mirema Drive &middot; ETA 11:15 AM"))
  + boardrow("PN-9XW21K", "To Amin Mwangi &middot; Upperhill", "Goods Ksh 2 400 &mdash; code held",
             st_chip("In transit", "transit"), f("j3-04"))
  + boardrow("PN-6HJ04R", "To Kelvin Deche &middot; Westlands", "Says he has paid the goods",
             st_chip("Code held", "await"), f("j3-04"),
             action=live_status("Claimed, not confirmed &middot; only you can clear it")))

ARRIVED = (
  boardrow("PN-9TR40B", "To Peter Kamau &middot; Ruaka Pod", "Free until 4:10 PM",
           st_chip("Collect now", "collect"), f("j4-02"))
  + boardrow("P7X4K", "To Amin Mwangi &middot; Upperhill Central", "Collected 2:04 pm",
             st_chip("Delivered", "collect"), f("j3-08"))
  + boardrow("PN-4K2LX8", "To Faith Atieno &middot; Ruaka Pod", "26 h uncollected &mdash; Ksh 900 storage",
             st_chip("Action needed", "fail"), f("j7-01")))

INCOMING = boardrow("PN-8LK21D", "Returned by Faith Atieno", "Back at Wangige Center &middot; bay 14",
                    st_chip("At station", "quiet"), f("j7-03"))

screen("j9-03", "Parcels &middot; board",
  appbar("Parcels", right="Export")
  + inpage_tabs([("new", "Created", "5"), ("mov", "In transit", "3"),
                 ("arr", "Arrived", "3"), ("inc", "Incoming", "1")], "new")
  + sc(tabpanel("new", CREATED, on=True) + tabpanel("mov", MOVING)
       + tabpanel("arr", ARRIVED) + tabpanel("inc", INCOMING),
       cls="has-tabbar", style="padding:0;background:#fff")
  + select_bar("Remind receivers", f("j9-08")),
  tabbar_name="Parcels", tabs="biz")

# ── the shared parts of a notification ──────────────────────────────────────
SIZES_DD = [
  ("s", "S &middot; Small", "Mobile phone, envelope, documents", "&lt; 2 kg &middot; 20&times;20&times;10 cm",
   boxicon(0.0)),
  ("m", "M &middot; Medium", "Laptop, shoebox, small carton", "&lt; 7 kg &middot; 30&times;25&times;15 cm",
   boxicon(0.35)),
  ("l", "L &middot; Large", "Microwave, 20 L jerry can, full carton",
   "&lt; 20 kg &middot; 45&times;35&times;25 cm", boxicon(0.7)),
  ("xl", "XL &middot; X-large", "Chair, mini fridge, bulky items",
   "20 kg+ &middot; 60&times;50&times;40 cm", boxicon(1.0)),
]

ADDRESS_DD = [
  ("them", "Text them to choose",
   "We send a link now. They pick a Pod or their door, and the price settles when they answer.",
   None, None),
  ("me", "I have their address", "Priced now. They confirm, then pay or accept.", None, None),
]

TRIP_DD = [
  ("now", "Pay now", "Receiver pays for the trip before the parcel is created.", None, None),
  ("pod", "Pay on delivery", "Receiver pays for the trip when the rider arrives, before handover.",
   None, None),
  ("cov", "Covered by business", "You cover delivery. Receiver pays nothing for the trip.", None, None),
]

def inp(fid, label, value="", placeholder=""):
    """A bare input. The flab() above it is the label, so it does not carry a
    second one — the whole point of this form language."""
    return ('<input class="field" id="@I@" value="@V@" placeholder="@P@" aria-label="@L@">'
            .replace("@I@", fid).replace("@V@", value).replace("@P@", placeholder).replace("@L@", label))

def phoneinp(fid, label, value=""):
    return ('<div class="prefixed"><span class="px">+254</span>'
            '<input class="field" id="@I@" value="@V@" placeholder="712 123456" aria-label="@L@" '
            'inputmode="tel"></div>'
            .replace("@I@", fid).replace("@V@", value).replace("@L@", label))

def namephone(n_id, p_id, n_val="", p_val=""):
    return ('<div style="display:flex;gap:9px">'
            '<div style="flex:1.35;min-width:0">@N@</div><div style="flex:1;min-width:0">@P@</div></div>'
            .replace("@N@", flab("Name") + inp(n_id, "Name", n_val, "e.g. Jane Wanjiru"))
            .replace("@P@", flab("Phone") + phoneinp(p_id, "Phone", p_val)))

def note_field(fid):
    return (flab("Message to receiver")
            + '<div style="position:relative"><input class="field" id="@ID@" placeholder="Add a note" '
              'aria-label="Message to receiver" style="padding-right:42px">'
              '<span style="position:absolute;right:13px;top:50%;transform:translateY(-50%);'
              'color:var(--ink-soft)">@P@</span></div>'
              .replace("@ID@", fid).replace("@P@", ico("plus", "width:17px")))

OPTIONAL = disclose("Optional details", "optdetails",
  '<div class="card" style="background:var(--page)">'
  + flab("How fast")
  + '<div class="ends" style="grid-template-columns:repeat(2,1fr)">'
    '<button class="end is-on" type="button" data-speed="standard" data-mult="1" '
    'data-title="Standard" aria-pressed="true">Standard</button>'
    '<button class="end" type="button" data-speed="express" data-mult="1.5" data-title="Express" '
    'aria-pressed="false">Express</button></div>'
  + '<div style="margin-top:12px">' + flab("Handling")
  + '<div class="hands">'
    '<button class="hand is-on" type="button" data-handling="Standard" data-mult="1" '
    'aria-pressed="true"><b>Standard</b><span>&times;1.00</span></button>'
    '<button class="hand" type="button" data-handling="Fragile" data-mult="1.15" '
    'aria-pressed="false"><b>Fragile</b><span>&times;1.15</span></button>'
    '<button class="hand" type="button" data-handling="Hazardous" data-mult="1.4" '
    'aria-pressed="false"><b>Hazardous</b><span>&times;1.40</span></button></div></div>'
  + '</div>')

ADDRESS_PANEL = ('<div data-pick-panel="me" hidden style="margin-top:10px">'
                 + ends("At their Pod", "At their door", "At their door")
                 + '<div style="margin-top:10px">'
                 + inp("da", "Delivery address", placeholder="Street, estate or building")
                 + '</div></div>')

# ── j9-04 · notify a customer, as the web asks it ───────────────────────────
screen("j9-04", "Notify a customer",
  appbar("Send a parcel", back=f("j5-01"), right="New notification")
  + sc('<div data-pick-scope>'
       + fsec("Send as")
       + dropdown("Choose who it&rsquo;s from",
                  [("biz", "Sokoni Traders", "Business", None, None),
                   ("me", "James Odipo", "Me", None, None)])
       + '<div style="margin-top:12px">' + flab("Origin / branch")
       + inp("ob", "Origin branch", placeholder="Select branch") + '</div>'
       + '<div style="margin-top:16px">' + fsec("Receiver") + namephone("rn", "rp") + '</div>'
       + '<div style="margin-top:16px">' + fsec("Delivery address")
       + dropdown("Choose how it&rsquo;s addressed", ADDRESS_DD, panel=True) + ADDRESS_PANEL + '</div>'
       + '<div style="margin-top:16px">' + fsec("Parcel size")
       + dropdown("Choose a size", SIZES_DD) + '</div>'
       + '<div style="margin-top:14px">' + note_field("msg") + '</div>'
       + '<div style="margin-top:12px">' + OPTIONAL + '</div>'
       + '<div style="margin-top:16px">' + fsec("Delivery payment")
       + dropdown("Choose who pays for the trip", TRIP_DD) + '</div>'
       + '<div style="margin-top:14px">' + goods_panel() + '</div>'
       + '</div>')
  + footer(btn("Send notification", f("j9-08"), icon="arrow")))

# ── j9-05 · the station asks four things, in the same language ──────────────
screen("j9-05", "Notify &middot; station",
  appbar("Send a parcel", back=f("j5-01"), right="New notification")
  + sc('<div data-pick-scope>'
       + fsec("Who sent it") + namephone("sn", "sp")
       + '<div style="margin-top:16px">' + fsec("Receiver") + namephone("rn2", "rp2") + '</div>'
       + '<div style="margin-top:16px">' + fsec("Delivery address")
       + dropdown("Choose how it&rsquo;s addressed", ADDRESS_DD, panel=True) + ADDRESS_PANEL + '</div>'
       + '<div style="margin-top:16px">' + fsec("Parcel size")
       + dropdown("Choose a size", SIZES_DD) + '</div>'
       + '<div style="margin-top:14px">' + note_field("msg2") + '</div>'
       + '<div style="margin-top:12px">' + OPTIONAL + '</div>'
       + '<div style="margin-top:16px">' + fsec("Delivery payment")
       + dropdown("Choose who pays for the trip", TRIP_DD) + '</div>'
       + '<p class="tiny" style="margin:14px 0 0">No goods line: a station cannot attest to a sale it was '
         'not part of.</p>'
       + '</div>')
  + footer(btn("Send notification", f("j9-08"), icon="arrow")))

# ── j9-08 · notified ────────────────────────────────────────────────────────
screen("j9-08", "Notified",
  sc(card('<div class="center">%s<h2 class="h-md green" style="margin:9px 0 0">Amin has been told.</h2>'
          '<p class="small" style="margin:3px 0 0;color:#C6CEDA">Message sent to 0722 *** 640</p></div>'
          % ico("bellplus", "width:42px;color:var(--green)"),
          cls="card-navy", style="padding:20px 18px")
     + '<div style="margin-top:13px">%s</div>'
       % codebox("P7K21", "Parcel code", "Write this on the parcel before it leaves the counter.")
     + card(eyebrow("Where this goes next")
            + '<div style="margin-top:12px">%s</div>' % journey([
                ("Notified", "Just now", "done"),
                ("Amin accepts", "Goods are owed, so this one waits for him", "now"),
                ("You drop it", "Wangige Center, bay M", "todo"),
                ("A runner collects it", "You can track him from here", "todo"),
                ("In transit to Amin", "Live position and ETA", "todo"),
                ("Handed over", "His code releases it", "todo")]),
            style="margin-top:13px")
     + '<div style="margin-top:13px">%s</div>'
       % money("Trip, covered by you", "Ksh 100", "On this week&rsquo;s delivery bill", tone="trip")
     + '<div style="margin-top:9px">%s</div>'
       % money("Goods, owed to you", "KES 2,400", "Paid to your till, confirmed by you", tone="goods")
     + '<div class="card" style="margin-top:13px;background:var(--page)">'
       '<div class="row gap-12" style="align-items:flex-start">%s<span class="tiny">'
       '<b>Goods are on, so this one waits for Amin.</b> With goods off and the address known, a '
       'notification floats the moment you send it &mdash; whoever is paying the trip. The fee mode '
       'has never been what holds a parcel still.</span></div></div>'
       % ico("info", "width:16px"))
  + footer(btn("Notify another customer", f("j9-04"), icon="bellplus")
           + '<div style="margin-top:9px">%s</div>' % btn("Back to the board", f("j9-03"), kind="secondary")))

# ── j9-09 · verify a runner: scan, or type. Not both at once ────────────────
screen("j9-09", "Verify a runner",
  appbar("Verify a runner", back=f("j5-01"))
  + '  <div data-pick-scope style="display:flex;flex-direction:column;flex:1;min-height:0">\n'
  + '  <div class="pad" style="flex:none;padding-bottom:11px">'
    '<div class="ends" data-pick-group>'
    '<button type="button" class="end is-on" data-pick-one="scan" data-shows="scan" aria-pressed="true">'
    'Scan their QR</button>'
    '<button type="button" class="end" data-pick-one="type" data-shows="type" aria-pressed="false">'
    'Type their ID</button></div></div>\n'
  + '  <div data-pick-panel="scan" class="scanwrap">\n'
    '    <div class="scanbox"><i class="tl"></i><i class="tr"></i><i class="bl"></i><i class="br"></i></div>\n'
    '    <div style="position:absolute;left:18px;right:18px;bottom:18px;text-align:center;'
    'font-size:11.5px;line-height:1.45;color:rgba(255,255,255,.75)">'
    'On their lanyard and in their app. It carries their Pinned ID and nothing else.</div>\n'
    '  </div>\n'
  + '  <div data-pick-panel="type" hidden class="screen pad" style="padding-top:16px">%s'
    '<p class="tiny" style="margin:9px 0 0">The same lookup the camera does. Use it when the camera is '
    'blocked or there is no badge on them.</p></div>\n'
    % field("Runner ID", "rid", placeholder="PN-R-4471 or the last 4")
  + '  </div>\n'
  + footer(btn("Look this runner up", f("j9-10"), icon="check")))

# ── j9-10 · it is him, and this is what he is here for ──────────────────────
screen("j9-10", "Runner confirmed",
  appbar("Verified", back=f("j9-09"))
  + sc(card('<div class="runnerhead"><span class="pic">%s</span><span>'
            '<b>Brian Otieno</b><span>PN-R-4471 &middot; boda KMFQ 118R</span>'
            '<span style="color:#5B7A18;font-weight:600">On duty, assigned to this branch</span>'
            '</span></div>' % ico("person", "width:26px"))
       + eyebrow("Here to collect", "margin-top:16px")
       + '<div class="menu" style="margin-top:8px">%s%s%s</div>'
         % (listrow("PN-6VDRMQ", st_chip("Ready", "quiet"), "Lucy Mwikali &middot; Mirema Drive"),
            listrow("PN-9XW21K", st_chip("Ready", "quiet"), "Amin Mwangi &middot; Upperhill Central"),
            listrow("PN-3LQ88X", st_chip("Ready", "quiet"), "Faith Atieno &middot; Ruaka Pod"))
       + eyebrow("Pickup code", "margin-top:16px")
       + '<div class="inlinecode" style="margin-top:8px"><div class="otp">%s</div></div>'
         % "".join('<input aria-label="Digit %d" value="%s">'
                   % (i + 1, "4829"[i] if i < 4 else "") for i in range(6)))
  + footer(btn("Hand over 3 parcels", f("j5-01"), kind="dark", icon="check")
           + '<div style="margin-top:9px">%s</div>'
             % btn("Not him &mdash; report it", f("j7-04"), kind="secondary")))

# ── j9-11 · check a price without booking ───────────────────────────────────
screen("j9-11", "Check price",
  appbar("Check price", back=f("j5-01"))
  + sc('<div class="route2">%s%s%s</div>'
       % (end_section("from", net="locker", inner=
            ends("A Pod", "My location", "A Pod")
            + '<div style="margin-top:10px">%s</div>' % field("Which Pod", "cf", "Wangige Center")),
          seam("Pod &rarr; Pod"),
          end_section("to", net="locker", inner=
            ends("At their Pod", "At their door", "At their Pod")
            + '<div style="margin-top:10px">%s</div>' % field("Where to", "ct", "Upperhill Central")))
       + '<div style="margin-top:14px">%s</div>' % pricer(100, size="M")
       + whats_inside("gd3")
       + '<p class="tiny" style="margin:12px 0 0">Nothing is reserved and nobody is told. The price locks '
         'only at booking.</p>')
  + footer(btn("Send this parcel", f("j1-02"), icon="arrow")))

# ── j9-12 · activity ────────────────────────────────────────────────────────
def actrow(icon, title, sub, when):
    return ('<div class="actrow"><span class="ic">%s</span><span class="tx"><b>%s</b><span>%s</span></span>'
            '<span class="when">%s</span></div>' % (ico(icon, "width:15px"), title, sub, when))

screen("j9-12", "Activity",
  appbar("Activity", back=f("j8-01"), right="Export")
  + sc('<div class="actday">Today</div>'
       + actrow("card", "Paid Ksh 100", "M-Pesa QJ72K4LM90 &middot; parcel P7X4K", "2:04 pm")
       + actrow("package", "Booked P7X4K", "Wangige Center &rarr; Upperhill Central", "10:20 am")
       + actrow("verified", "Verified a runner", "Brian Otieno &middot; PN-R-4471", "10:12 am")
       + actrow("person", "Signed in", "This phone &middot; Nairobi", "7:41 am")
       + '<div class="actday">Yesterday</div>'
       + actrow("refresh", "Refunded Ksh 320", "PN-2QW81C cancelled before pickup", "4:48 pm")
       + actrow("bell", "Reminded Faith Atieno", "PN-4K2LX8 &middot; 26 h uncollected", "3:20 pm")
       + actrow("locker", "Collected P7H6H", "Kilimani Pod &middot; PIN 467800", "2:04 pm")
       + '<div class="actday">26 September</div>'
       + actrow("shop", "Asked to upgrade", "Business details submitted", "6:02 pm")
       + actrow("card", "Paid Ksh 260", "M-Pesa RK81M2PP40 &middot; parcel P7H6H", "9:02 am"),
       cls="has-tabbar", style="padding:0;background:#fff"),
  tabbar_name="Account")

# ── j9-13 · notifications ───────────────────────────────────────────────────
def notif(icon, title, body, when, unread=False):
    return ('<div class="actrow"%s><span class="ic"%s>%s</span><span class="tx"><b>%s</b>'
            '<span>%s</span></span><span class="when">%s</span></div>'
            % (' style="background:var(--brand-tint)"' if unread else "",
               ' style="background:var(--brand);color:#fff"' if unread else "",
               ico(icon, "width:15px"), title, body, when))

screen("j9-13", "Notifications",
  appbar("Notifications", back=f("j1-02"), right="Mark all read")
  + sc('<div class="actday">New</div>'
       + notif("truck", "Brian is 1.2 km away", "B6N1Q is on its way to your door", "4 min", True)
       + notif("lock", "Ksh 260 is due", "Pay to release the handover code on B6N1Q", "12 min", True)
       + '<div class="actday">Earlier</div>'
       + notif("locker", "P7H6H is ready to collect", "Kilimani Pod, bay M &middot; free until 3:20 pm", "2 h")
       + notif("clock", "Free storage ends at 3:20 pm", "Then Ksh 50 an hour, charged to you", "3 h")
       + notif("check", "P7X4K was collected", "Amin Mwangi &middot; 2:04 pm", "Yesterday")
       + notif("alert", "PN-4K2LX8 has sat 26 hours", "Faith has not collected &mdash; it returns in 46 h",
               "Yesterday"),
       cls="has-tabbar", style="padding:0;background:#fff"),
  tabbar_name="Parcels")

# ── j9-14 · delivery bills ──────────────────────────────────────────────────
def billrow(label, sub, amt, href=None):
    return listrow(label, '<span class="bold" style="font-size:13.5px">%s</span>' % amt, sub, href=href)

screen("j9-14", "Delivery bills",
  appbar("Delivery bills", back=f("j9-17"), right="Export")
  + sc(money("Due Friday, 3 Oct", "Ksh 14 280", "128 parcels this week &middot; covered trips only",
             tone="total")
       + '<div class="tiles" style="margin-top:12px">%s%s</div>'
         % (tile("Covered", "128", "on this bill"), tile("Paid now", "41", "settled at creation", "green"))
       + card(eyebrow("What is on it")
              + '<div style="margin-top:11px">%s%s%s</div>'
                % (billrow("Pod to Pod", "74 parcels", "Ksh 7 400"),
                   billrow("Pod to a door", "48 parcels &middot; uplift included", "Ksh 6 240"),
                   billrow("Returns and recoveries", "6 legs", "Ksh 640")),
              style="margin-top:12px;padding:4px 16px")
       + '<p class="tiny" style="margin:12px 0 0">Only <b>covered</b> trips reach a bill. Pay-now trips '
         'were settled at creation, and receiver-pays trips are the receiver&rsquo;s.</p>'
       + eyebrow("Settled bills", "margin-top:16px")
       + '<div class="menu" style="margin-top:8px">%s%s%s</div>'
         % (billrow("26 Sep", "119 parcels &middot; paid", "Ksh 13 090"),
            billrow("19 Sep", "131 parcels &middot; paid", "Ksh 14 870"),
            billrow("12 Sep", "104 parcels &middot; paid", "Ksh 11 440")),
       cls="has-tabbar"),
  tabbar_name="Account", tabs="biz")

# ── j9-15 · branches and staff ──────────────────────────────────────────────
screen("j9-15", "Branches and staff",
  appbar("Branches and staff", back=f("j9-17"))
  + sc(eyebrow("Branches")
       + '<p class="tiny" style="margin:2px 0 8px">Each one is a pick-up point with its own nearest Pod. '
         'The first is the head office.</p>'
       + '<div class="menu">%s%s%s</div>'
         % (listrow("Westlands &middot; head office", '<span class="tagpill">38 out</span>',
                    "Woodvale Grove &middot; nearest Pod Wangige Center"),
            listrow("Kilimani", '<span class="tagpill">12 out</span>',
                    "Gatundu Road &middot; nearest Pod Kilimani Pod"),
            listrow("Ruaka", '<span class="tagpill">4 out</span>', "Limuru Road &middot; nearest Pod Ruaka Pod"))
       + '<div style="margin-top:10px">%s</div>'
         % btn("Add a branch", None, kind="quiet", icon="plus", stub="Adding a branch is not in this prototype")
       + eyebrow("Staff", "margin-top:18px")
       + '<p class="tiny" style="margin:2px 0 8px">Who can send, and from where.</p>'
       + '<div class="menu">%s%s%s</div>'
         % (listrow("James Odipo", '<span class="tagpill">Owner</span>', "All branches &middot; bills and staff"),
            listrow("Mercy Atieno", '<span class="tagpill">Counter</span>', "Westlands &middot; notify and drop"),
            listrow("Dennis Kiprop", '<span class="tagpill">Counter</span>', "Kilimani &middot; notify and drop"))
       + '<div style="margin-top:10px">%s</div>'
         % btn("Invite someone", None, kind="quiet", icon="person", stub="Inviting staff is not in this prototype"),
       cls="has-tabbar"),
  tabbar_name="Account", tabs="biz")

# ── j9-16 · insights ────────────────────────────────────────────────────────
screen("j9-16", "Insights",
  appbar("Insights", back=f("j9-17"), right="Export")
  + '  <div class="pad" style="flex:none;padding-bottom:11px;background:#fff">'
    '<div class="ends" style="grid-template-columns:repeat(3,1fr)">'
    '<button class="end is-on" type="button">This week</button>'
    '<button class="end" type="button">Month</button>'
    '<button class="end" type="button">All</button></div></div>\n'
  + sc('<div class="tiles">%s%s</div>'
       % (tile("Sent", "169", "+22 on last week"), tile("Collected same day", "81%", "137 of 169", "green"))
       + card(barchart("Parcels out of Westlands", "Last 7 days",
                       [21, 28, 24, 31, 26, 33, 6], ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]),
              style="margin-top:12px")
       + card(eyebrow("Where they go")
              + '<div class="stack" style="gap:9px;margin-top:11px">'
                '<div class="row gap-12">%s<span class="grow bold" style="font-size:13px">To a Pod</span>'
                '<span class="small">112</span></div>'
                '<div class="row gap-12">%s<span class="grow bold" style="font-size:13px">To a door</span>'
                '<span class="small">57</span></div></div>'
                % (ico("locker", "width:17px"), ico("pin", "width:17px")),
              style="margin-top:12px")
       + card(eyebrow("What costs you time")
              + '<div class="stack" style="gap:10px;margin-top:11px">'
                '<div class="row gap-12">%s<span class="grow" style="font-size:12.5px">'
                '<b>14 receivers</b> have not said where to send it</span></div>'
                '<div class="row gap-12">%s<span class="grow" style="font-size:12.5px">'
                '<b>6 parcels</b> are held on goods you have not confirmed</span></div>'
                '<div class="row gap-12">%s<span class="grow" style="font-size:12.5px">'
                '<b>2 parcels</b> are past 24 h at a Pod</span></div></div>'
                % (ico("pin", "width:16px;color:#96600A"), ico("lock", "width:16px;color:#96600A"),
                   ico("clock", "width:16px;color:#B83030")),
              style="margin-top:12px"),
       cls="pad has-tabbar"),
  tabbar_name="Account", tabs="biz")

# ── j9-17 · the business account — its own, not the individual's ────────────
screen("j9-17", "Business account",
  appbar("Account")
  + '  <div class="center" style="flex:none;padding:22px 18px 20px;background:var(--navy);color:#fff">'
    '<div style="display:inline-flex;align-items:center;justify-content:center;width:72px;height:72px;'
    'background:var(--chip);border-radius:50%;font-size:22px;font-weight:600;color:var(--brand)">ST</div>'
    '<h2 class="h-sm" style="margin:10px 0 0;color:#fff">Sokoni Traders</h2>'
    '<p class="tiny" style="margin:2px 0 0;color:rgba(255,255,255,.7)">James Odipo &middot; owner '
    '&middot; <span style="color:var(--green)">Business sender</span></p></div>\n'
  + sc(eyebrow("Money", "margin-top:4px;padding:0 16px")
       + arow("Delivery bills", "Ksh 14 280 due Friday", f("j9-14"), icon="chart")
       + arow("Earnings and settlement", "Parcel handlers &middot; Ksh 6 210 Friday", f("j6-06"),
              icon="money")
       + eyebrow("The business", "margin-top:14px;padding:0 16px")
       + arow("Branches and staff", "3 branches &middot; 3 people", f("j9-15"), icon="shop")
       + arow("Insights", "Volume, on-time, what costs you time", f("j9-16"), icon="chart")
       + arow("Station report", "Parcel handlers only", f("j6-05"), icon="grid")
       + eyebrow("Account", "margin-top:14px;padding:0 16px")
       + arow("Activity", "Every payment, code and sign-in", f("j9-12"), icon="clock")
       + arow("Payment methods", "M-Pesa 0712 *** 567", icon="card")
       + arow("Help and support", "Claims, FAQs, contact", icon="info")
       + '<div class="pad" style="padding-top:16px">%s</div>'
         % btn("Log out", f("j0-01"), kind="secondary"),
       cls="has-tabbar", style="padding:0"),
  tabbar_name="Account", tabs="biz")
import sslib; print("J9 done, total", len(sslib._written))


# ── j9-20 · the message that asks, with the number in it ───────────────────
# Retargeted. Live fires this on awaiting_receiver_acceptance?, which on main
# still means "individual, pay on delivery". Under the revised rule that case
# never waits, so the trigger is GOODS ACCEPTANCE PENDING and the thing being
# accepted is the goods, not the delivery fee.
#
# What survives untouched is the ordering: the amount comes BEFORE the link.
# Somebody asked to pay for something they did not arrange needs the number
# first, not after a tap.
screen("j9-20", "SMS &middot; goods to accept",
  sc(eyebrow("Goods are owed &mdash; waiting on the receiver", "color:var(--ink-soft)")
     + '<div class="sms" style="margin-top:14px"><div class="from">PINNEDFLOW</div>'
       '<p>Hi Amin &mdash; Sokoni Traders has a parcel for you through Pinned (P7K21).<br><br>'
       'Goods are <b>KES 2,400</b>, paid to Sokoni Traders directly.<br><br>'
       'Accept and confirm where to bring it: <span class="pink">pinnedflow.app/p/7K21MD</span><br><br>'
       'Nothing is sent until you accept. The request expires in 24 hours.</p></div>'
     + card('<div class="row gap-12" style="align-items:flex-start">%s<span class="tiny">'
            '<b>The amount comes before the link.</b> Someone asked to pay for something they did not '
            'arrange needs the number first &mdash; not after a tap, and not on a page they have to be '
            'persuaded to open.</span></div>' % ico("info", "width:16px"),
            style="margin-top:14px;background:#fff")
     + card('<div class="row gap-12" style="align-items:flex-start">%s<span class="tiny">'
            'Sent <b>once</b>, guarded by a <code>receiver_acceptance_requested</code> event. A second '
            'copy of this message reads as a debt collector.</span></div>' % ico("bell", "width:16px"),
            style="margin-top:9px;background:#fff"),
     style="background:#E4E7EB")
  + footer(btn("Open the link", f("j9-19"), icon="arrow")))


# ── j9-21 · what a business may still change, and why ──────────────────────
def window(title, state, tone, body):
    bg, bd, fg = {"open": ("#EEF5D8", "#DCE9BC", "#3F5A0F"),
                  "shut": ("var(--page)", "var(--line)", "var(--ink-soft)")}[tone]
    return ('<div class="card" style="margin-top:12px;background:%s;border-color:%s">'
            '<div class="between"><span class="bold" style="font-size:13.5px">%s</span>'
            '<span class="tagpill" style="color:%s">%s</span></div>%s</div>'
            % (bg, bd, title, fg, state, body))

screen("j9-21", "What you can still change",
  appbar("PN-7K21MD", back=f("j9-03"), right="Notified 14 min ago")
  + sc(card('<div class="between">%s<span class="tiny">Not accepted</span></div>'
            % st_chip("Waiting on them", "await"))
       + '<div style="margin-top:12px">%s</div>'
         % route_card("Wangige Center", "No address yet", "To Amin Mwangi &middot; goods KES 2,400")
       + window("Where it goes", "Open", "open",
                '<p class="tiny" style="margin:8px 0 0">Notified, no address, not picked up &mdash; so you '
                'may fill it in yourself. They can still move it 500 m when they confirm.</p>'
                + '<div style="margin-top:10px">%s</div>'
                  % inp("addr9", "Delivery address", placeholder="Street, estate or building"))
       + window("Goods", "Open", "open",
                '<p class="tiny" style="margin:8px 0 0">Open because <b>you</b> would be filling the '
                'address in. An address the business set does not close this window &mdash; the receiver '
                'has still confirmed nothing. It shuts the moment they do.</p>'
                + '<div style="margin-top:10px">%s</div>'
                  % money("Goods owed to you", "KES 2,400", "Your till &middot; confirmed by you",
                          tone="goods"))
       + window("Who pays the trip", "Covered", "shut",
                '<div class="pills" style="display:flex;flex-wrap:wrap;gap:8px;margin-top:9px">'
                '<span class="fpill is-on">Covered by business</span>'
                '<button type="button" class="fpill" data-fee="pay_now">Pay now</button>'
                '<button type="button" class="fpill" disabled '
                'title="The receiver was told delivery is free. Charging them now isn&rsquo;t something '
                'they can agree to.">Pay on delivery</button></div>'
                + '<p class="tiny" style="margin:9px 0 0">A change that is not allowed is shown '
                  '<b>disabled with its reason</b>, never as an option that errors on submit. The reason '
                  'here: <i>&ldquo;The receiver was told delivery is free. Charging them now isn&rsquo;t '
                  'something they can agree to.&rdquo;</i></p>')
       + card('<div class="row gap-12" style="align-items:flex-start">%s<span class="tiny">'
              '<b>Note for the devs.</b> <code>ALLOWED_FEE_MODE_CHANGES</code> currently permits every '
              'transition from every mode, so no change is actually blocked and this reason cannot be '
              'reached. Either the list needs narrowing after notification &mdash; which its own copy '
              'implies &mdash; or the copy is dead.</span></div>' % ico("alert", "width:16px"),
              style="margin-top:14px;background:#FFF6E6;border-color:#EEDCB4"))
  + footer(btn("Save changes", f("j9-03"), icon="check")))


# ── j9-22 · the only person who can release a goods hold ───────────────────
# Goods money never touches Pinned. It moves on the seller's own till, so
# Pinned cannot see it, cannot confirm it and must never record it: a
# `payments` row feeds settlements and is Pinned's revenue, and this is not
# Pinned's revenue.
#
# Which leaves one person who can say the money arrived — the seller. The
# receiver may claim it and the runner may attest to having seen it, and
# NEITHER releases anything. That is the whole screen.
def attest(icon, who, what, when, tone="quiet"):
    bg = "#fff" if tone == "quiet" else "#EEF5D8"
    return ('<div class="row gap-12" style="align-items:flex-start;padding:11px 12px;background:%s;'
            'border:1px solid var(--line);border-radius:8px">%s<span class="grow">'
            '<span class="bold" style="display:block;font-size:13px">%s</span>'
            '<span class="tiny">%s</span></span><span class="tiny" style="white-space:nowrap">%s</span>'
            '</div>' % (bg, ico(icon, "width:16px"), who, what, when))

screen("j9-22", "Confirm the goods money",
  appbar("PN-6HJ04R", back=f("j9-03"), right="Code held")
  + sc(card('<div class="between">%s<span class="tiny">Claimed, not confirmed</span></div>'
            % st_chip("Code held", "await"))
       + '<div style="margin-top:12px">%s</div>'
         % route_card("Wangige Center", "Westlands, Mpaka Road",
                      "To Kelvin Deche &middot; Brian O. at the door")
       + '<div style="margin-top:12px">%s</div>'
         % money("Goods owed to you", "KES 2,400", "Your till &middot; Send Money 0712 *** 567",
                 tone="goods")
       + eyebrow("What you have been told", "margin-top:16px")
       + '<div class="stack" style="gap:8px;margin-top:8px">%s%s</div>'
         % (attest("person", "Kelvin says he has paid", "Send Money, KES 2,400", "11:02"),
            attest("truck", "Brian saw a confirmation", "Shown at the door, not verified", "11:04"))
       + card('<div class="row gap-12" style="align-items:flex-start">%s<span class="tiny">'
              '<b>Neither of those releases anything.</b> A claim and a runner&rsquo;s word are what you '
              'weigh &mdash; they are not the money arriving. Only you can see your till, so only you can '
              'say it did.</span></div>' % ico("lock", "width:16px"),
              style="margin-top:12px;background:var(--page)")
       + card('<div class="row gap-12" style="align-items:flex-start">%s<span class="tiny">'
              'Pinned never sees this money and never records it. Confirming here releases Kelvin&rsquo;s '
              'handover code and nothing else &mdash; no receipt, no payment on your Pinned bill, because '
              'this was never Pinned&rsquo;s to take.</span></div>' % ico("info", "width:16px"),
              style="margin-top:9px;background:var(--page)"))
  + footer(btn("The money is in &mdash; release his code", f("j3-07"), kind="dark", icon="check")
           + '<div style="margin-top:9px">%s</div>'
             % btn("Not yet &mdash; keep it held", f("j9-03"), kind="secondary")))
