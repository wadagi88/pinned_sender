# -*- coding: utf-8 -*-
"""Getting in.

Two doors, three screens. The code is never a screen of its own: asking for a
number and then asking for the code it was sent is one question in two halves,
so the field grows a code box and the screen stays where it is.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sslib import *

def wordmark(sub=None):
    s = '<p class="tiny" style="margin:6px 0 0">%s</p>' % sub if sub else ""
    return ('  <div class="center pad" style="flex:none;padding-top:18px;padding-bottom:16px">'
            '<span class="row gap-4" style="display:inline-flex">'
            '<span style="font-size:22px;font-weight:600;letter-spacing:-.02em">Pinned</span>'
            '</span>%s</div>\n' % s)

def authtabs(active):
    return ('  <div class="authtabs" role="tablist" aria-label="Log in or create an account">'
            '<a class="authtab%s" href="%s" role="tab">Log in</a>'
            '<a class="authtab%s" href="%s" role="tab">Create account</a></div>\n'
            % (" is-on" if active == "in" else "", f("j0-01"),
               " is-on" if active == "up" else "", f("j0-03")))

def audience(kind, who, forwhom, inner):
    return ('<section class="audience audience-%s"><p class="who">%s</p>'
            '<p class="for">%s</p>%s</section>' % (kind, who, forwhom, inner))

BIZ_CREDS = ('<div class="stack" style="gap:10px;margin-top:10px">'
             '<input class="field" type="email" placeholder="Work email" aria-label="Work email">'
             '<input class="field" type="password" placeholder="Password" aria-label="Password">'
             '</div>')

# ── j0-01 · log in ───────────────────────────────────────────────────────────
screen("j0-01", "Log in",
  wordmark()
  + authtabs("in")
  + sc(audience("individual", "Individual", "Sending your own parcels",
                inline_code("Phone number", "lp", "0720 952 991")
                + '<div style="margin-top:11px">%s</div>'
                  % btn("Verify and continue", f("j1-02"), icon="arrow"))
       + '<div style="margin-top:14px">%s</div>'
         % audience("business", "Business or host", "Vendors, parcel handlers and corporate accounts",
                    btn("Continue with Google", f("j5-01"), kind="quiet", icon="google")
                    + BIZ_CREDS
                    + '<div class="between" style="margin-top:10px">'
                      '<label class="row gap-4 tiny" style="color:var(--ink-soft)">'
                      '<input type="checkbox" style="width:14px;height:14px;accent-color:var(--brand)"> '
                      'Keep me signed in</label>'
                      '<a class="tiny pink bold" href="%s" data-stub="Password reset is not in this prototype">Forgot password?</a></div>' % f("j0-01")
                    + '<div style="margin-top:11px">%s</div>' % btn("Log in", f("j5-01"), kind="dark"))
       + '<p class="small center" style="margin:16px 0 0">Don&rsquo;t have an account? '
         '<a class="pink bold" href="%s">Create one</a></p>' % f("j0-03")
       + '<p class="tiny center" style="margin:14px 0 0">Parcel handlers and corporate accounts are created by '
         'Pinned. They log in here; there is no sign-up for them.</p>'))

# ── j0-03 · create account, myself ───────────────────────────────────────────
screen("j0-03", "Create account",
  wordmark()
  + authtabs("up")
  + sc('<p class="small center" style="margin:0">Who is this account for?</p>'
       + '<div style="margin-top:12px">%s</div>' % kind_choice("me", {"me": f("j0-03"), "biz": f("j0-04")})
       + '<div style="margin-top:14px">%s</div>'
         % audience("individual", "Individual", "A name and a number &mdash; we text you a code.",
                    '<div class="stack" style="gap:12px">%s</div>'
                    % field("Your name", "sn", placeholder="James Odipo")
                    + '<div style="margin-top:12px">%s</div>' % inline_code("Phone number", "sp")
                    + '<div style="margin-top:12px">%s</div>'
                      % btn("Create account and continue", f("j1-02"), icon="arrow"))
       + '<p class="small center" style="margin:16px 0 0">Already have an account? '
         '<a class="pink bold" href="%s">Log in</a></p>' % f("j0-01")))

# ── j0-04 · create account, a business ───────────────────────────────────────
screen("j0-04", "Create a business account",
  wordmark()
  + authtabs("up")
  + sc('<p class="small center" style="margin:0">Who is this account for?</p>'
       + '<div style="margin-top:12px">%s</div>' % kind_choice("biz", {"me": f("j0-03"), "biz": f("j0-04")})
       + '<div style="margin-top:14px">%s</div>'
         % audience("business", "Business or host", "Four things, and where you send from.",
                    '<div class="stack" style="gap:12px">%s%s%s</div>'
                    % (field("Business name", "bn", placeholder="Sokoni Traders"),
                       field("Work email", "be", placeholder="you@sokoni.co.ke"),
                       phone_field("Phone number", "bp"))
                    + '<div style="margin-top:12px">%s</div>'
                      % ('<label class="label" for="bl">Where you send from</label>'
                         + '<div style="margin-top:5px">%s</div>'
                           % field("Where you send from", "bl", "Woodvale Grove, Westlands", hint=None)
                         + '<button type="button" class="locbtn" data-locate style="margin-top:9px">%s'
                           '<span class="grow">Drop a pin where I am now</span>%s</button>'
                           % (ico("crosshair", "width:18px"), ico("chevron", "width:15px"))
                         + '<div style="margin-top:9px;border-radius:12px;overflow:hidden">%s</div>'
                           % svgmap(132, [(206, 62, "Your counter", True)], []).strip())
                    + '<div style="margin-top:12px">%s</div>'
                      % btn("Create account", f("j5-01"), kind="dark", icon="arrow"))
       + '<p class="small center" style="margin:16px 0 0">Already have an account? '
         '<a class="pink bold" href="%s">Log in</a></p>' % f("j0-01")))
import sslib; print("J0 done:", len(sslib._written))
