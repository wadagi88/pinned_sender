# -*- coding: utf-8 -*-
"""Invariants this prototype has broken at least once each.

Every rule here exists because the thing it catches actually shipped. Run it
after any build: ./_build/build.sh does.
"""
import io, os, re, sys, glob, collections
from html.parser import HTMLParser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sslib import V, OUT, SLUG, NUM, ORDER, RETIRED

VOID = {'area','base','br','col','embed','hr','img','input','link','meta','source','track','wbr',
        'path','circle','rect','text','use','stop','polygon','polyline','line','ellipse','iframe'}
GROUPS = ('ends','hands','segments','kindpick','faces','suggest','selrow','selprow')

class Tags(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=False); s.st = []; s.bad = []
    def handle_starttag(s, t, a):
        if t != 'iframe' and t not in VOID: s.st.append(t)
    def handle_endtag(s, t):
        if t in VOID: return
        if not s.st: s.bad.append('stray </%s>' % t); return
        if s.st[-1] != t: s.bad.append('</%s> closes <%s>' % (t, s.st[-1]))
        s.st.pop()

def main():
    os.chdir(OUT)
    files = sorted(f for f in os.listdir('.') if f.endswith('.html'))
    screens = sorted(glob.glob('j*.html'))
    app = io.open('assets/app.js', encoding='utf-8').read()
    js = app + io.open('assets/sender.js', encoding='utf-8').read()

    # what the scripts actually listen to — bare attributes included
    wired = set(re.findall(r'\[data-([a-z-]+)[\]=]', js))
    wired |= {re.sub(r'([A-Z])', lambda m: '-' + m.group(1).lower(), w)
              for w in re.findall(r'dataset\.([a-zA-Z]+)', js)}
    cls = set(re.findall(r'querySelector(?:All)?\("\.?([a-z-]+)', js))
    cls |= set(re.findall(r'\.([a-z-]+) button', js))

    p = collections.defaultdict(list)
    def bad(f, msg): p[f].append(msg)

    for fn in files:
        h = io.open(fn, encoding='utf-8').read()
        if 'app.css?v=%s' % V not in h: bad(fn, 'stale asset version (expected v=%s)' % V)
        if 'Locked the moment you continue' in h: bad(fn, 'price commentary is back')

        if fn == 'index.html':
            for w in ('Sixty', 'Thirteen', 'Twelve', 'nine flows'):
                if w in h: bad(fn, 'hand-written count: ' + w)
            if h.count('class="thumb"') != len(screens):
                bad(fn, 'thumbnails (%d) do not match screens on disk (%d)'
                        % (h.count('class="thumb"'), len(screens)))
        else:
            for need, msg in (('data-statusbar', 'no status bar'),
                              ('class="phone"', 'no phone frame'),
                              ('assets/sender.js', 'no sender.js')):
                if need not in h: bad(fn, msg)
            # a control that looks pressable must do something
            for m in re.finditer(r'<button\b([^>]*)>(.{0,140}?)</button>', h, re.S):
                attrs = m.group(1)
                if 'disabled' in attrs: continue
                label = re.sub(r'<[^>]*>', '', m.group(2)).strip()[:30]
                hooks = set(re.findall(r'data-([a-z-]+)', attrs))
                classes = set((re.search(r'class="([^"]*)"', attrs) or ['', ''])[1].split())
                before = h[max(0, m.start() - 500):m.start()]
                if hooks & wired or classes & (wired | cls): continue
                if any('class="%s' % g in before for g in GROUPS) or label == 'Resend': continue
                bad(fn, 'dead control: %s' % (label or '(icon only)'))
            for m in re.finditer(r'<div class="faces">(.{0,900}?)</div>', h, re.S):
                if 'data-receiver' not in m.group(1): bad(fn, 'recent receivers that fill nothing')

        for m in re.finditer(r'class="ptab(?: [^"]*)?"([^>]*)>', h):
            if 'href=' not in m.group(1) and 'data-pick-one' not in m.group(1):
                bad(fn, 'tab that neither links nor switches a panel')
        for m in re.finditer(r'<a\b[^>]*>(.*?)</a>', h, re.S):
            if '<button' in m.group(1): bad(fn, 'button nested inside an anchor')
        hasbar, hasrows = 'class="selectbar"' in h, 'data-selrow' in h
        if hasbar != hasrows:
            bad(fn, 'select bar without rows' if hasbar else 'selectable rows without a bar')
        for m in re.finditer(r'<div class="(selrow|selprow)"[^>]*>(.{0,400})', h, re.S):
            if 'class="selbox"' not in m.group(2): bad(fn, 'selectable row without the shared box')
        for m in re.finditer(r'class="routecard"', h):
            seg = h[m.start():m.start() + 900]
            if 'mk-from net-' not in seg or 'mk-to net-' not in seg:
                bad(fn, 'route card leg without a network colour')
        for m in re.finditer(r'class="money(?: ([a-z]+))?"', h):
            if m.group(1) not in ('trip', 'goods', 'total'): bad(fn, 'money block without a tone')
        for m in re.finditer(r'class="screen[^"]*"[^>]*>', h):
            if re.search(r'position:absolute;[^"]*top:-\d', h[m.end():m.end() + 4000]):
                bad(fn, 'absolute child above a scrolling .screen (it gets clipped)')
        for href in re.findall(r'href="([^"]+)"', h):
            if href.startswith(('http', '#', 'mailto', 'assets/')): continue
            if not os.path.exists(href): bad(fn, 'dead link -> ' + href)
        for src in re.findall(r'<iframe src="([^"]+)"', h):
            if not os.path.exists(src): bad(fn, 'dead iframe -> ' + src)
        for ic in set(re.findall(r'data-icon="([^"]+)"', h)):
            if '%s:' % ic not in app: bad(fn, 'unknown icon ' + ic)
        t = Tags(); t.feed(h)
        if t.st: bad(fn, 'unclosed ' + str(t.st[:4]))
        if t.bad: bad(fn, '; '.join(t.bad[:2]))

    # the numbers people write notes against
    if len(set(ORDER)) != len(ORDER):
        bad('_build/sslib.py', 'a screen is numbered twice')
    for sid in ORDER:
        if sid not in SLUG and sid not in RETIRED:
            bad('_build/sslib.py', 'numbered, but neither built nor retired: ' + sid)
    for sid in RETIRED:
        if sid in SLUG: bad('_build/sslib.py', 'retired but still built: ' + sid)
    for sid in SLUG:
        if sid not in NUM: bad('_build/sslib.py', 'screen with no number: ' + sid)
        else:
            fn = '%s-%s.html' % (sid, SLUG[sid])
            if os.path.exists(fn):
                h = io.open(fn, encoding='utf-8').read()
                if '<b>%d</b>' % NUM[sid] not in h: bad(fn, 'screen does not wear its number')

    # every declared screen exists, and nothing is stranded
    for sid in SLUG:
        f = '%s-%s.html' % (sid, SLUG[sid])
        if not os.path.exists(f): bad(f, 'declared in SLUG but not built')
    linked = set()
    for fn in files:
        h = io.open(fn, encoding='utf-8').read()
        linked |= {x for x in re.findall(r'href="([^"]+)"', h) if x.endswith('.html')}
    for f in screens:
        if f not in linked: bad(f, 'orphan: nothing links to it')

    n = sum(len(v) for v in p.values())
    print("lint: %d screens, %d problems" % (len(screens), n))
    for fn in sorted(p):
        for msg in p[fn][:6]:
            print("   %-30s %s" % (fn, msg))
    return 1 if n else 0

if __name__ == '__main__':
    sys.exit(main())
