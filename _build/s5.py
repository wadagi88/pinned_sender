# -*- coding: utf-8 -*-
"""Volume: the shared work home, and a batch that means what it says.

A batch is **one pickup and several receivers** — not several senders, not a
discount, and not the single wizard repeated. The from end is settled once at
the top; every row after that answers only the questions that can differ: where
it goes, how big it is, how fast, and who pays for it.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sslib import *

def workhead(title, sub, switcher="Westlands"):
    return ('  <div class="between pad" style="flex:none;padding-top:4px;padding-bottom:12px;background:#fff;'
            'border-bottom:1px solid var(--line)"><div><h1 class="h-md" style="margin:0">%s</h1>'
            '<p class="tiny" style="margin:1px 0 0">%s</p></div>'
            '<button class="chip" type="button" style="height:36px" data-stub="Branch switching is not in this prototype">%s %s</button></div>\n'
            % (title, sub, switcher, ico("chevron", "width:13px")))

def pm(name, sub, sel=False, icon="card"):
    return ('<button class="row gap-12" type="button" style="width:100%%;padding:13px;background:%s;'
            'border:1.5px solid %s;border-radius:12px;font-family:inherit;text-align:left;cursor:pointer">%s'
            '<span class="grow"><span class="bold" style="display:block;font-size:14px">%s</span>'
            '<span class="tiny">%s</span></span>%s</button>'
            % ("var(--brand-tint)" if sel else "#fff", "var(--brand)" if sel else "var(--line-strong)",
               ico(icon, "width:20px;color:%s" % ("var(--brand)" if sel else "var(--ink-soft)")), name, sub,
               ico("check", "width:18px;color:var(--brand)") if sel else ""))

def hello(name, sub):
    return ('  <div class="pad" style="flex:none;padding-top:6px;padding-bottom:13px;background:#fff">'
            '<p class="tiny" style="margin:0">Signed in as</p>'
            '<h1 class="h-lg" style="margin:2px 0 0">%s</h1>'
            '<p class="small" style="margin:3px 0 0">%s</p></div>\n' % (name, sub))

# ── j5-01 · the work home, shared by a business and a station ───────────────
PREVIEW = {
  "new": (listrow("PN-7K21MD", st_chip("Created", "quiet"), "Amin M. &middot; waiting on the customer",
                  href=f("j9-03"), select=True)
          + listrow("PN-3LQ88X", st_chip("Created", "quiet"), "Faith A. &middot; ready to drop",
                    href=f("j9-03"), select=True)
          + listrow("PN-5TY09B", st_chip("Created", "quiet"), "Peter K. &middot; code written",
                    href=f("j9-03"), select=True)),
  "mov": (listrow("PN-6VDRMQ", st_chip("In transit", "transit"), "Brian O. &middot; ETA 11:40 AM",
                  href=f("j2-08"), select=True)
          + listrow("PN-2QW81C", st_chip("Pickup", "await"), "Awaiting a runner &middot; Westlands",
                    href=f("j7-06"), select=True)),
  "arr": (listrow("PN-9TR40B", st_chip("Collect now", "collect"), "Ruaka Pod &middot; free until 4:10 PM",
                  href=f("j7-01"), select=True)
          + listrow("P7X4K", st_chip("Delivered", "collect"), "Amin M. &middot; 2:04 pm",
                    href=f("j3-08"), select=True)),
  "inc": listrow("PN-8LK21D", st_chip("At station", "quiet"), "Returned by Faith A. &middot; bay 14",
                 href=f("j7-03"), select=True),
}

screen("j5-01", "Work home",
  topbar()
  + hello("Sokoni Traders", "Westlands branch &middot; business sender")
  + sc('<div class="stack" style="gap:9px">%s%s</div>'
       % (btn("Notify a customer", f("j9-04"), icon="bellplus"),
          btn("Check a price", f("j9-11"), kind="secondary", icon="money"))
       + eyebrow("Needs you", "margin-top:16px;color:#96600A")
       + '<div class="stack" style="gap:8px;margin-top:8px">%s%s</div>'
         % (needs("4 parcels unpaid", "Receivers owe Ksh 1 040 &mdash; codes held", "Remind", "warn",
                  f("j9-03")),
            needs("1 parcel at risk", "PN-4K2LX8 sat 26 h at Ruaka Pod", "Open", "bad", f("j7-01")))
       + '<div class="tiles" style="margin-top:14px">%s%s</div>'
         % (tile("Out today", "38", "6 pending drop"), tile("Delivered", "27", "71% of today", "green"))
       + '<div style="margin-top:12px">%s</div>' % netstrip(14, 9, f("j1-02"))
       + '<a class="card card-tint row gap-12" href="%s" style="margin-top:12px;text-decoration:none;'
         'color:inherit">%s<span class="grow"><span class="bold" style="display:block;font-size:13.5px">'
         'Station &middot; River Road stage</span><span class="tiny">Check parcels in, run the day, read '
         'the report. Parcel handlers only.</span></span>%s</a>'
         % (f("j6-02"), ico("shop", "width:20px;color:var(--brand)"), ico("chevron", "width:16px")),
       cls="pad")
  + inpage_tabs([("new", "Created", "6"), ("mov", "In transit", "2"),
                 ("arr", "Arrived", "3"), ("inc", "Incoming", "1")], "mov")
  + sc('<p class="tiny" style="margin:0 0 8px">Tick any of these to act on them together.</p>'
       + '<div class="menu">%s%s%s%s</div>'
         % (tabpanel("new", PREVIEW["new"]), tabpanel("mov", PREVIEW["mov"], on=True),
            tabpanel("arr", PREVIEW["arr"]), tabpanel("inc", PREVIEW["inc"]))
       + '<p class="tiny center" style="margin:12px 0 0"><a class="pink bold" href="%s">'
         'See every parcel &rarr;</a></p>' % f("j9-03"),
       cls="pad has-tabbar")
  + select_bar("Remind receivers", f("j9-03")),
  tabbar_name="Work", tabs="biz")

# ── j5-03 · the batch: one pickup, many receivers ───────────────────────────
def opt(label, on=False):
    """A summary of the row, not a control: the row is edited on its own
    screen, and a chip that cannot be tapped must not look like it can."""
    return '<span class="opt%s">%s</span>' % (" is-on" if on else "", label)

def brow(n, who, where, size, speed, pays, amt, href):
    return ('<div class="brow"><div class="r1"><span class="n" style="display:grid;place-items:center;'
            'width:22px;height:22px;border-radius:7px;background:var(--chip);font-size:11px;'
            'color:var(--ink-soft)">%d</span><b>%s</b>'
            '<a class="pink bold" href="%s" style="font-size:11.5px">Edit</a></div>'
            '<div class="tiny" style="margin-top:3px;padding-left:31px">%s</div>'
            '<div class="opts" style="padding-left:31px">%s%s%s'
            '<span class="opt is-on" style="margin-left:auto;border:0;background:none">%s</span></div></div>'
            % (n, who, href, where, opt(size, True), opt(speed, True), opt(pays, True), amt))

screen("j5-03", "Batch",
  appbar("Batch", back=f("j1-02"), right="Save draft")
  + '  <div class="pad" style="flex:none;padding-bottom:11px;background:#fff;'
    'border-bottom:1px solid var(--line)">%s'
    '<p class="tiny" style="margin:8px 0 0">One pickup, several receivers. The from end is settled here '
    'and never asked again &mdash; every row below answers only what can differ.</p></div>\n'
    % end_section("from", net="locker", inner=
        '<div class="row gap-12" style="padding:11px 12px;background:var(--page);border-radius:8px">%s'
        '<span class="grow bold" style="font-size:13.5px">Wangige Center</span>'
        '<span class="tiny">0.4 km</span></div>' % ico("locker", "width:17px;color:var(--lockline)"))
  + sc(brow(1, "Amin Mwangi", "Upperhill Central &middot; Pod", "M", "Standard", "They pay",
            "Ksh 100", f("j5-04"))
       + brow(2, "Lucy Mwikali", "Mirema Drive &middot; door", "L", "Express", "Covered",
              "Ksh 420", f("j5-04"))
       + brow(3, "Kelvin Deche", "Westgate Mall &middot; Pod", "S", "Standard", "Covered",
              "Ksh 96", f("j5-04"))
       + brow(4, "Jane Njeri", "Needs an address", "M", "Standard", "Covered",
              "&mdash;", f("j5-04"))
       + '<div class="pad" style="padding-top:12px;padding-bottom:0">%s</div>'
         % ('<button type="button" class="addrow" data-stub="Adding a row is not in this prototype">%s'
            'Add another receiver</button>' % ico("plus", "width:17px")),
       cls="", style="padding:0;background:#fff")
  + footer('<div class="between" style="margin-bottom:10px"><span class="small">3 of 4 ready</span>'
           '<span style="font-size:16px;font-weight:600">Ksh 616</span></div>'
           + btn("Fix row 4", f("j5-04"), icon="alert")))

# ── j5-04 · a row, and everything that can differ on it ─────────────────────
screen("j5-04", "Row 4",
  appbar("Row 4 &middot; Jane Njeri", back=f("j5-03"))
  + sc(card('<div class="row gap-12" style="align-items:flex-start">%s<span>'
            '<span class="bold" style="display:block;font-size:13.5px;color:#B83030">No address yet</span>'
            '<span style="display:block;margin-top:2px;font-size:11.5px;line-height:1.45;color:#B83030">'
            'A row cannot be priced until it knows where it lands.</span></span></div>'
            % ico("alert", "width:18px;color:#B83030"),
            style="background:#FDECEC;border-color:#F3C9C9")
       + '<div class="route2" style="margin-top:12px">%s</div>'
         % end_section("to", net="runner", inner=
             ends("At their Pod", "At their door", "At their door")
             + '<div class="stack" style="gap:12px;margin-top:11px">%s%s</div>'
               % (field("Delivery address", "a4", "Kiambu Road, Runda"),
                  phone_field("Receiver&rsquo;s phone number", "p4")))
       + card(eyebrow("Size")
              + '<div class="sizes" style="margin-top:8px">'
                '<button class="size" type="button" data-size="S" data-mult="0.8" aria-pressed="false">'
                '<b>S</b><span>Shoe box</span></button>'
                '<button class="size is-on" type="button" data-size="M" data-mult="1" aria-pressed="true">'
                '<b>M</b><span>Laptop bag</span></button>'
                '<button class="size" type="button" data-size="L" data-mult="1.3" aria-pressed="false">'
                '<b>L</b><span>Backpack</span></button>'
                '<button class="size" type="button" data-size="XL" data-mult="1.7" aria-pressed="false">'
                '<b>XL</b><span>Suitcase</span></button></div>'
              + eyebrow("How fast", "margin-top:14px")
              + '<div class="ends" style="grid-template-columns:repeat(4,1fr);margin-top:8px">'
                '<button class="end" type="button">Overnight</button>'
                '<button class="end is-on" type="button">Standard</button>'
                '<button class="end" type="button">Priority</button>'
                '<button class="end" type="button">Express</button></div>'
              + eyebrow("Who pays the trip", "margin-top:14px")
              + '<div class="ends" style="grid-template-columns:repeat(3,1fr);margin-top:8px">'
                '<button class="end" type="button">Pay now</button>'
                '<button class="end" type="button">They pay</button>'
                '<button class="end is-on" type="button">Covered</button></div>',
              style="margin-top:12px")
       + '<p class="tiny" style="margin:12px 0 0">Goods owed are not asked in a batch. One parcel, one '
         'conversation about money &mdash; at volume it belongs on the parcel, not the manifest.</p>')
  + footer(btn("Save and reprice", f("j5-05"), icon="check")))

# ── j5-05 · review ──────────────────────────────────────────────────────────
screen("j5-05", "Review batch",
  appbar("Review batch", back=f("j5-03"))
  + sc('<div class="tiles">%s%s</div>'
       % (tile("Receivers", "4"), tile("Parcels", "4", "one each"))
       + card(eyebrow("Everyone in this batch")
              + '<div class="stack" style="gap:9px;margin-top:11px">'
                '<div class="row gap-12"><span class="mk mk-to net-locker"></span>'
                '<span class="grow bold" style="font-size:13px">Amin Mwangi</span>'
                '<span class="small">Upperhill &middot; Ksh 100</span></div>'
                '<div class="row gap-12"><span class="mk mk-to net-runner"></span>'
                '<span class="grow bold" style="font-size:13px">Lucy Mwikali</span>'
                '<span class="small">Mirema &middot; Ksh 420</span></div>'
                '<div class="row gap-12"><span class="mk mk-to net-locker"></span>'
                '<span class="grow bold" style="font-size:13px">Kelvin Deche</span>'
                '<span class="small">Westgate &middot; Ksh 96</span></div>'
                '<div class="row gap-12"><span class="mk mk-to net-runner"></span>'
                '<span class="grow bold" style="font-size:13px">Jane Njeri</span>'
                '<span class="small">Runda &middot; Ksh 180</span></div></div>',
              style="margin-top:12px")
       + '<div style="margin-top:12px">%s</div>'
         % money("To pay", "Ksh 796", "Four parcels, one drop &middot; locked when you confirm",
                 tone="total")
       + card(eyebrow("One drop for all four")
              + '<div class="row gap-12" style="margin-top:9px">%s'
                '<span class="grow bold" style="font-size:13.5px">Wangige Center</span>'
                '<span class="tiny">0.4 km</span></div>' % ico("locker", "width:17px;color:var(--brand)")
              + '<div style="margin-top:9px">%s</div>' % bays((12, 5, 4, 2))
              + '<p class="tiny" style="margin:9px 0 0">Four parcels, four bays. Write each code on its '
                'own parcel before you leave &mdash; a bay will not accept a parcel whose code it does '
                'not know.</p>',
              style="margin-top:12px;background:var(--page)"))
  + footer(btn("Pay Ksh 796", f("j5-06"), icon="card")))

# ── j5-06 · pay for the batch ───────────────────────────────────────────────
screen("j5-06", "Pay for batch",
  appbar("Pay for this batch", back=f("j5-05"))
  + sc(money("Batch total", "Ksh 796", "Four parcels &middot; two to a door", tone="total")
       + eyebrow("Pay with", "margin-top:14px")
       + '<div class="stack" style="gap:9px;margin-top:8px">%s%s</div>'
         % (pm("Covered &mdash; on account", "Added to this week&rsquo;s delivery bill &middot; "
               "Ksh 14 280 so far", True, "chart"),
            pm("M-Pesa now", "0712 *** 567"))
       + '<p class="tiny" style="margin:12px 0 0">Rows set to <b>they pay</b> are not in this total. '
         'Their codes stay held until each receiver clears. '
         '<a class="pink bold" href="%s">See this week&rsquo;s bill &rarr;</a></p>' % f("j9-14"))
  + footer(btn("Confirm &middot; Ksh 796 on account", f("j5-07"), icon="check")))

# ── j5-07 · the codes to write ──────────────────────────────────────────────
def codeline(n, name, code):
    return ('<div class="row gap-12" style="padding:11px 13px;background:#fff;border-bottom:1px solid var(--line)">'
            '<span class="n" style="display:flex;align-items:center;justify-content:center;width:24px;height:24px;'
            'border-radius:8px;background:var(--chip);font-size:11px;color:var(--ink-soft)">%d</span>'
            '<span class="grow bold" style="font-size:13px">%s</span>'
            '<span class="pink" style="font-size:16px;font-weight:600;letter-spacing:.16em">%s</span></div>'
            % (n, name, code))

screen("j5-07", "Batch codes",
  appbar("Batch booked")
  + sc('<div class="card row gap-12" style="background:#EEF5D8;border-color:#DCE9BC">%s'
       '<span class="bold" style="font-size:13.5px;color:#3F5A0F">4 parcels booked &middot; Ksh 796 on '
       'account</span></div>' % ico("check", "width:20px;color:#5B7A18")
       + '<div class="card row gap-12" style="margin-top:12px;align-items:flex-start;background:#FEF7E6;'
         'border-color:#EAD79A">%s<span style="font-size:11.5px;line-height:1.5;color:#8A6A12">Write each '
         'code on its own parcel before you leave the counter.</span></div>'
         % ico("alert", "width:17px;color:#8A6A12")
       + '<div class="menu" style="margin-top:12px">%s%s%s%s</div>'
         % (codeline(1, "Amin Mwangi", "P7X4K"), codeline(2, "Lucy Mwikali", "K2M9D"),
            codeline(3, "Kelvin Deche", "R4T8W"), codeline(4, "Jane Njeri", "B6N1Q")))
  + footer(btn("Print labels", None, icon="qr", stub="Printing is not in this prototype")
           + '<div style="margin-top:9px">%s</div>'
             % btn("Track this batch", f("j9-03"), kind="secondary")))
import sslib; print("J5 done, total", len(sslib._written))
