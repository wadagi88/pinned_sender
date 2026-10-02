# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sslib import *
from s5 import pm
from s4 import qr

# ── j6-02 ────────────────────────────────────────────────────────────────────
screen("j6-02", "Check parcels in",
  appbar("Check parcels in", back=f("j5-01"), right="9 to go")
  + '  <div class="scanwrap">\n'
    '    <div class="scanbox"><i class="tl"></i><i class="tr"></i><i class="bl"></i><i class="br"></i>'
    '<span style="position:absolute;left:50%%;top:50%%;transform:translate(-50%%,-50%%);opacity:.35">%s</span></div>\n'
    '    <div style="position:absolute;left:18px;right:18px;bottom:18px;padding:13px 14px;'
    'background:rgba(255,255,255,.10);border-radius:12px;text-align:center">'
    '<div class="bold" style="font-size:12.5px;color:#fff">Point at the parcel code</div>'
    '<div style="margin-top:3px;font-size:11.5px;line-height:1.45;color:rgba(255,255,255,.75)">'
    'Or type it &mdash; the code on the parcel is the same five characters the sender wrote.</div></div>\n'
    '  </div>\n' % qr(120)
  + '  <div class="pad" style="flex:none;padding-top:13px;padding-bottom:13px">'
    '<div class="card row gap-12" style="background:#EEF5D8;border-color:#DCE9BC">%s'
    '<span><span class="bold" style="display:block;font-size:13px;color:#3F5A0F">PN-8LK21D checked in</span>'
    '<span class="tiny" style="color:#5B7A18">From Amin M. &middot; onward to Kilimani Pod</span></span></div>'
    '<div style="margin-top:11px">%s</div></div>\n'
    % (ico("check", "width:18px;color:#5B7A18"), field("Or type the code", "tc", placeholder="P7X4K"))
  + footer(btn("Done &mdash; 9 checked in", f("j5-01"), icon="check")
           + '<p class="tiny center" style="margin:10px 0 0">Consolidating them into a trip and putting '
             'a runner on it happen on the server. Nothing to do here.</p>'))

# ── j6-05 · station report ───────────────────────────────────────────────────
screen("j6-05", "Station report",
  appbar("Station report", back=f("j9-17"), right="Export")
  + '  <div class="pad" style="flex:none;padding-bottom:11px;background:#fff">'
    '<div class="ends" style="grid-template-columns:repeat(3,1fr)">'
    '<button class="end is-on" type="button">This week</button>'
    '<button class="end" type="button">Month</button>'
    '<button class="end" type="button">All</button></div></div>\n'
  + sc('<div class="tiles">%s%s</div>'
       % (tile("Handled", "312", "+18 on last week"), tile("On time", "94%", "294 of 312", "green"))
       + card(barchart("Parcels through River Road", "Last 7 days",
                       [38, 44, 41, 52, 47, 58, 32], ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]),
              style="margin-top:12px")
       + card(eyebrow("Where they went")
              + '<div class="stack" style="gap:9px;margin-top:11px">'
                '<div class="row gap-12">%s<span class="grow bold" style="font-size:13px">Onward to a Pod</span>'
                '<span class="small">241</span></div>'
                '<div class="row gap-12">%s<span class="grow bold" style="font-size:13px">Onward to a door</span>'
                '<span class="small">64</span></div>'
                '<div class="row gap-12">%s<span class="grow bold" style="font-size:13px">Returned</span>'
                '<span class="small">7</span></div></div>'
                % (ico("locker", "width:17px"), ico("pin", "width:17px"), ico("refresh", "width:17px")),
              style="margin-top:12px"),
       cls="pad has-tabbar"),
  tabbar_name="Account", tabs="han")

# ── j6-06 ────────────────────────────────────────────────────────────────────
screen("j6-06", "Earnings",
  appbar("Earnings", back=f("j9-17"))
  + sc(money("Settling Friday", "Ksh 6 210",
             "312 parcels this week &middot; paid to M-Pesa 0712 *** 567", tone="total")
       + '<div class="tiles" style="margin-top:12px">%s%s</div>'
         % (tile("Last settled", "Ksh 5 840", "19 Sep"), tile("Per parcel", "Ksh 19.9", "average"))
       + eyebrow("Recent settlements", "margin-top:16px")
       + '<div class="menu" style="margin-top:8px">%s%s%s</div>'
         % (listrow("19 Sep", '<span class="bold">Ksh 5 840</span>', "294 parcels"),
            listrow("12 Sep", '<span class="bold">Ksh 5 330</span>', "268 parcels"),
            listrow("05 Sep", '<span class="bold">Ksh 5 990</span>', "301 parcels")))
  + footer(btn("Open Friday&rsquo;s statement", f("j6-07"), icon="chevron")))

# ── j6-07 ────────────────────────────────────────────────────────────────────
def li(label, amt, strong=False):
    return ('<div class="row gap-12"%s><span class="grow" style="font-size:13px%s">%s</span>'
            '<span style="font-size:%s;font-weight:%s;color:%s">%s</span></div>'
            % (' style="padding-top:11px;border-top:1px solid var(--line)"' if strong else "",
               ";font-weight:600" if strong else ";color:var(--ink-soft)", label,
               "17px" if strong else "13.5px", "600" if strong else "500",
               "var(--brand)" if strong else "var(--ink)", amt))

screen("j6-07", "Settlement",
  appbar("Friday, 2 Oct", back=f("j6-06"), right="Export")
  + sc(card(eyebrow("How it adds up")
            + '<div class="stack" style="gap:10px;margin-top:12px">%s%s%s%s</div>'
              % (li("312 parcels handled", "Ksh 6 240"), li("7 returns &mdash; handling only", "Ksh 105"),
                 li("Storage collected on your behalf", "Ksh 450"), li("Platform share", "&minus; Ksh 585")))
       + '<div style="margin-top:12px">%s</div>'
         % money("Paid to you", "Ksh 6 210", "Friday, 2 Oct &middot; M-Pesa 0712 *** 567", tone="total")
       + card('<div class="row gap-12" style="align-items:flex-start">%s<span class="tiny">Settlement is worked '
              'out after the customer price, never inside it. What a customer was quoted does not change because '
              'of how the trip was fulfilled.</span></div>' % ico("info"),
              style="margin-top:12px;background:var(--page)"))
  + footer(btn("Download statement", None, icon="chart", stub="Export is not in this prototype")))
import sslib; print("J6 done, total", len(sslib._written))
