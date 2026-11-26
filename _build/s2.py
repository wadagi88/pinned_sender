# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sslib import *

PODS = [(100,98,None,False),(286,142,None,False),(348,208,None,False)]
RUN  = [(148,156,28),(258,184,-155),(92,222,72),(324,86,200),(58,70,140)]
CHIPS = (floatchip("My pods", "star", stub="Saved Pods are not in this prototype")
         + floatchip("Send again", "truck", f("j2-03"))
         + floatchip("Batch", "grid", f("j5-03")))

def addr(label, fid, value, hint=None, quiet=False):
    """quiet: the section already says which end this is, so the words would
    be the label twice — it stays for screen readers and goes from view."""
    h = '<div class="hint">%s<span>%s</span></div>' % (ico("info"), hint) if hint else ""
    return ('<div><label class="%s" for="%s">%s</label>' % ("sr" if quiet else "label", fid, label) + (''
            '<div style="position:relative"><input class="field" id="%s" value="%s" style="padding-left:38px;'
            'padding-right:44px;border-color:var(--brand)">'
            '<span style="position:absolute;left:12px;top:50%%;transform:translateY(-50%%);color:var(--brand)">%s</span>'
            '<button type="button" aria-label="Use my current location" style="position:absolute;right:7px;'
            'top:50%%;transform:translateY(-50%%);width:34px;height:34px;display:grid;place-items:center;border:0;'
            'background:none;cursor:pointer;color:var(--brand)">%s</button></div>%s</div>'
            % (fid, value, ico("pin", "width:17px"), ico("crosshair", "width:17px"), h)))

# ── j2-01 · the live sheet, exactly as production asks it ──────────────────
PODS_NEAR = [("WahlShop", "10.9 km"), ("NTBH Heights", "12.9 km"), ("kwa ibra", "23.5 km")]

sheet = ('  <div class="sheet docked" style="background:var(--navy);color:#fff">\n'
  + '    <div class="sheetbody">'
  + sheet_head("Pickup &rarr; Pod", "1 of 3", f("j0-01"))
  + '<div class="card" style="padding:12px">'
  + live_ends(from_value="Guango Estate, Muchatha", pods=PODS_NEAR, origin="loc", dest="pod",
              await_origin=True)
  + price_card("463", "Size S &middot; Standard")
  + '</div></div>\n'
  + '    <div class="sheetact">%s</div>\n' % mode_cta(f("j1-04"), f("j2-03"), "loc")
  + '  </div>\n')

screen("j2-01", "Pickup from my location",
  topbar()
  + svgmap(262, PODS, RUN, you=140, overlay=runchip(10))
  + '  <div class="screen" style="justify-content:flex-end;background:#E4E7EB"></div>\n'
  + sheet, tabbar_name="Send", account=f("j0-01"))

# ── j2-03 ────────────────────────────────────────────────────────────────────
screen("j2-03", "Size and speed",
  wizhead(2, "Doorstep &rarr; Doorstep")
  + sc(route_card("Guango Estate, Muchatha", "Popman House",
                  "Distance: 17.1 km &middot; Doorstep &rarr; Doorstep", href=f("j2-01"))
       + '<div class="row gap-12" style="margin-top:12px;padding:10px 12px;background:#EEF5D8;'
         'border-radius:8px">%s<span style="font-size:11.5px;line-height:1.45;color:#5B7A18">'
         'No bay to fit &mdash; a runner carries it the whole way, so every size is available.'
         '</span></div>' % ico("check", "width:16px;color:#5B7A18")
       + '<div style="margin-top:14px">%s</div>'
         % pricer(463, size="S", sub_extra=" &middot; door uplift included")
       + whats_inside("gd2"))
  + footer(btn("Next: Receiver &amp; pay", f("j2-04"), icon="arrow")))

# ── j2-04 ────────────────────────────────────────────────────────────────────
screen("j2-04", "Step 3 &middot; Receiver and pay",
  wizhead(3, "Doorstep &rarr; Doorstep")
  + sc(route_card("Guango Estate, Muchatha", "Popman House",
                  "Size S &middot; standard &middot; Doorstep &rarr; Doorstep &middot; <b>Ksh 463</b>",
                  href=f("j2-01"))
       + '<div style="margin-top:12px">%s</div>' % verified_sender()
       + eyebrow("Recent receivers", "margin-top:14px")
       + '<div style="margin-top:8px">%s</div>' % faces()
       + card('<h2 class="h-sm" style="margin:0">Who are you sending to?</h2>'
              + '<div class="stack" style="gap:12px;margin-top:11px">%s%s</div>'
                % (field("Receiver&rsquo;s name", "rn", "Lucy Mwikali"),
                   field("Receiver&rsquo;s phone number", "rp", "0733 402 118")),
              style="margin-top:12px")
       + card('<div class="row gap-12">%s<span class="bold" style="font-size:13px">'
              'You are paying, so nothing is held</span></div>'
              '<p class="tiny" style="margin:5px 0 0;padding-left:26px">Lucy gets her handover code the moment a '
              'runner picks up. Switch to pay-on-delivery and the code waits until she pays.</p>'
              % ico("lock", "width:17px;color:var(--brand)"),
              style="margin-top:12px;background:var(--page)")
       + '<div style="margin-top:12px">%s</div>'
         % paybar("463", "Confirm pickup", "+254720952991", f("j2-05"))))

# ── j2-05 ────────────────────────────────────────────────────────────────────
screen("j2-05", "Pickup requested",
  sc(card('<div class="center">%s<h2 class="h-md green" style="margin:9px 0 0">Runner on the way.</h2>'
          '<p class="small" style="margin:3px 0 0;color:#C6CEDA">Nothing to walk to &mdash; stay reachable on '
          '0720 *** 991</p></div>' % ico("truck", "width:42px;color:var(--green)"),
          cls="card-navy", style="padding:20px 18px")
     + '<div style="margin-top:13px">%s</div>'
       % codebox("4 8 2 9 1 6", "Pickup code",
                 "Read this out to the runner. It is never withheld &mdash; it only proves the parcel is the "
                 "right one.", tone="teal")
     + eyebrow("While you wait", "margin-top:16px")
     + '<div class="stack" style="gap:9px;margin-top:9px">%s%s%s</div>'
       % (nextstep(1, "Write PN-2QW81C on the parcel",
                   "The runner checks the code against the job before lifting it."),
          nextstep(2, "Watch the runner come to you",
                   "Name, plate and live position, from the moment one is assigned."),
          nextstep(3, "Read out the pickup code",
                   "4 8 2 9 1 6 &mdash; it proves the parcel is the right one. It is never withheld."))
     + card(journey([("Booked and paid", "Ksh 320 &middot; just now", "done"),
                     ("Runner assigned", "Looking &mdash; usually under 4 min", "now"),
                     ("Picked up from you", "You read out the pickup code", "todo"),
                     ("Delivered to Lucy", "She gives her handover code", "todo")]),
            style="margin-top:13px"))
  + footer(btn("Track this pickup", f("j2-06"), icon="nav")))

# ── j2-06 ────────────────────────────────────────────────────────────────────
screen("j2-06", "Runner on the way",
  appbar("Runner on the way", back=f("j2-05"))
  + svgmap(250, [], [(126,92,34)], route=[(126,92),(164,136),(196,190),(206,214)], you=214)
  + sc(route_card("Ring Road Kilimani", "Mirema Drive, Roysambu",
                  "To Lucy Mwikali &middot; Ksh 320 paid", from_net="runner", to_net="runner")
       + card('<div class="row gap-12" style="margin-top:0"><span style="display:flex;align-items:center;'
            'justify-content:center;width:46px;height:46px;background:var(--chip);border-radius:50%%">%s</span>'
            '<span class="grow"><span class="bold" style="display:block;font-size:15px">Brian Otieno</span>'
            '<span class="tiny">KMFQ 118R &middot; boda &middot; 1.2 km away</span></span>'
            '<a href="%s" style="display:grid;place-items:center;width:44px;height:44px;border:1.5px solid '
            'var(--brand);border-radius:50%%;color:var(--brand)">%s</a></div>'
            % (ico("person", "width:22px"), f("j2-07"), ico("check", "width:19px")))
       + '<div class="row gap-12" style="margin-top:12px;padding:13px 14px;background:var(--navy);'
         'border-radius:12px;color:#fff">%s<span><span class="tiny" style="color:rgba(255,255,255,.7)">'
         'Arriving in</span><span style="display:block;font-size:22px;font-weight:600;color:var(--green)">'
         '3 min</span></span></div>' % ico("clock", "width:26px;color:var(--green)")
       + '<div style="margin-top:12px">%s</div>' % codebox("4 8 2 9 1 6", "Pickup code", tone="teal")
       + '<p class="small" style="margin:12px 0 0">Check the plate before you hand anything over. If the person '
         'at your gate is not Brian, do not hand over &mdash; use Verify runner.</p>')
  + footer(btn("Verify this runner", f("j2-07"), icon="check")
           + '<div style="margin-top:9px">%s</div>' % btn("Cancel pickup", f("j7-06"), kind="secondary")))

# ── j2-07 ────────────────────────────────────────────────────────────────────
screen("j2-07", "Verify runner",
  appbar("Verify runner", back=f("j2-06"))
  + sc(card('<div class="center"><span style="display:inline-flex;align-items:center;justify-content:center;'
            'width:72px;height:72px;background:var(--chip);border-radius:50%%">%s</span>'
            '<h2 class="h-sm" style="margin:10px 0 0">Brian Otieno</h2>'
            '<p class="tiny" style="margin:2px 0 0">Runner since March 2026 &middot; 1 204 trips</p></div>'
            '<div class="stack" style="gap:9px;margin-top:14px">'
            '<div class="row gap-12" style="padding:11px 12px;background:var(--page);border-radius:8px">%s'
            '<span class="grow bold" style="font-size:13px">Plate</span>'
            '<span style="font-size:13.5px;font-weight:500">KMFQ 118R</span></div>'
            '<div class="row gap-12" style="padding:11px 12px;background:var(--page);border-radius:8px">%s'
            '<span class="grow bold" style="font-size:13px">Assigned to</span>'
            '<span style="font-size:13.5px;font-weight:500">PN-6VDRMQ</span></div></div>'
            % (ico("person", "width:34px"), ico("truck", "width:17px"), ico("package", "width:17px")))
       + card('<div class="row gap-12" style="align-items:flex-start">%s<span>'
              '<span class="bold" style="display:block;font-size:13.5px;color:#B83030">Does not match?</span>'
              '<span style="display:block;margin-top:2px;font-size:11.5px;line-height:1.45;color:#B83030">'
              'Do not hand the parcel over. Report it and we reassign within minutes.</span></span></div>'
              % ico("alert", "width:18px;color:#B83030"),
              style="margin-top:12px;background:#FDECEC;border-color:#F3C9C9"))
  + footer(btn("Matches &mdash; hand over", f("j2-08"), kind="dark", icon="check")
           + '<div style="margin-top:9px">%s</div>' % btn("Report a mismatch", f("j7-04"), kind="secondary")))

# ── j2-08 ────────────────────────────────────────────────────────────────────
screen("j2-08", "In transit",
  appbar("PN-6VDRMQ", back=f("j2-06"), right="Share tracking")
  + sc(card('<div class="between">%s<span class="tiny">Ksh 320 paid</span></div>'
            % st_chip("In transit", "transit"))
       + '<div style="margin-top:12px">%s</div>'
         % route_card("Ring Road Kilimani", "Mirema Drive, Roysambu",
                      "To Lucy Mwikali &middot; Brian O. carrying", from_net="runner", to_net="runner")
       + '<div style="margin-top:12px;border-radius:12px;overflow:hidden">%s</div>'
         % svgmap(150, [], [(190,70,42)], route=[(46,124),(118,96),(188,70)]).strip()
       + card(eyebrow("Parcel journey")
              + '<div style="margin-top:12px">%s</div>' % journey([
                  ("Booked and paid", "Today, 10:20 AM", "done"),
                  ("Picked up from Ring Road Kilimani", "Brian Otieno &middot; 10:34 AM", "done"),
                  ("In transit", "ETA Mirema Drive 11:15 AM", "now"),
                  ("Handed to Lucy", "She gives her handover code", "todo")]),
              style="margin-top:12px")
       + '<p class="small" style="margin:12px 0 0">Lucy already has her handover code &mdash; you paid, so '
         'nothing is held.</p>',
       cls="pad has-tabbar"),
  tabbar_name="Parcels")
import sslib; print("J2 done, total", len(sslib._written))
