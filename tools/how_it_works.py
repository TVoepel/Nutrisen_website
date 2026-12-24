#!/usr/bin/env python3
"""Page "How does it work" (English) and "So funktioniert es" (German), from the pitch decks of December 2026.

Replaces the content between the page header and the blue "We've got your back" band (which stays as it is) with: headline, five steps
with photos, the comparison with the lab, the three app screens, the season timeline, what you need and what it brings.
Texts: tools/how_content.py. Styles: assets/how.css (linked on these two pages only). Images: assets/how-*.webp.
Safe to re-run. Run after apply_design_system.py (needs <main> and the ds.css link), before reader_mode.py and cachebust.py:  python3 tools/how_it_works.py <site root>"""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import how_content as C

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '.')
PAGES = (('agriculture/how-does-it-work', 'en'), ('de/agriculture/how-does-it-work', 'de'))
E = lambda s: html.escape(s, quote=False)
A = lambda s: html.escape(s, quote=True)

GREEN, GREEN_DK = '#06b262', '#048048'
CHECK = '<svg class="hw-check" viewBox="0 0 36 36" aria-hidden="true" focusable="false"><circle cx="18" cy="18" r="18" fill="#fff"/><path d="M10 18.6l5.6 5.6L26.4 13" fill="none" stroke="%s" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>' % GREEN


# ---------------------------------------------------------------- small icons (own drawings)
SEED = '<svg viewBox="0 0 48 40" width="40" height="33"><g fill="{0}"><ellipse cx="13" cy="27" rx="6.2" ry="11" transform="rotate(-38 13 27)"/><ellipse cx="27" cy="13" rx="6.2" ry="11" transform="rotate(24 27 13)"/><ellipse cx="36" cy="29" rx="6.2" ry="11" transform="rotate(-14 36 29)"/></g></svg>'.format(GREEN)
SPROUT = '<svg viewBox="0 0 48 48" width="%d" height="%d"><path d="M24 46V24" stroke="{0}" stroke-width="4.5" stroke-linecap="round"/><path d="M24 30C12 30 5 23 4 11c12 0 20 7 20 19z" fill="{0}"/><path d="M24 25C24 13 31 5 44 4c0 13-7 21-20 21z" fill="{0}"/></svg>'.format(GREEN)
_g = lambda x, y, r: '<ellipse cx="%s" cy="%s" rx="4.4" ry="8.4" transform="rotate(%d %s %s)"/>' % (x, y, r, x, y)
WHEAT = ('<svg viewBox="0 0 48 72" width="%d" height="%d"><path d="M24 70V20" stroke="#c9a227" stroke-width="3.4" stroke-linecap="round"/><g fill="#c9a227">' + _g(24, 10, 0) +
         ''.join(_g(34, y, 32) + _g(14, y, -32) for y in (20, 33, 46)) + '</g></svg>')
ICON = {
    'kit': '<rect x="3" y="9" width="26" height="17" rx="3" fill="#fff"/><path d="M11 9V7a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v2" fill="none" stroke="#fff" stroke-width="2.4"/><path d="M3 16.5h9.5m7 0H29" stroke="{0}" stroke-width="2"/><rect x="13" y="14" width="6" height="5" rx="1.4" fill="{0}"/>',
    'strip': '<rect x="10" y="2" width="12" height="28" rx="2.6" fill="#fff"/><rect x="13.4" y="8" width="5.2" height="11" rx="2.4" fill="{0}"/><path d="M13 25.5h1.6m2.6 0h1.8" stroke="{0}" stroke-width="3"/>',
    'app': '<rect x="8" y="2" width="16" height="28" rx="3.4" fill="#fff"/><rect x="10.4" y="6" width="11.2" height="18" rx="1" fill="{0}"/><path d="M12.5 19l3-5 2.2 2.6 1.6-2.1 2.3 4.5z" fill="#fff"/><circle cx="16" cy="27" r="1.2" fill="{0}"/>',
}


def icon(k): return '<span class="hw-ico" aria-hidden="true"><svg viewBox="0 0 32 32" focusable="false">%s</svg></span>' % ICON[k].format(GREEN_DK)


# ---------------------------------------------------------------- page
def build(lang, up):
    t = lambda x: x[lang]
    img = lambda name, w1, w2, W, H, alt, sizes, lazy: (
        '<img src="{u}assets/how-{n}-{b}.webp" srcset="{u}assets/how-{n}-{a}.webp {a}w,{u}assets/how-{n}-{b}.webp {b}w" sizes="{s}" width="{W}" height="{H}" alt="{alt}" decoding="async"{l}>'
        .format(u=up, n=name, a=w1, b=w2, s=sizes, W=W, H=H, alt=A(alt), l=' loading="lazy"' if lazy else ''))
    head = lambda d, tag='h2': '<p class="nb-eyebrow">%s</p><%s class="nb-h2">%s</%s>' % (E(t(d['eyebrow'])), tag, E(t(d['h2'])), tag)
    sec = lambda body, cls='': '<section class="nb-section%s"><div class="nb-wrap">%s</div></section>' % (cls, body)

    h, s = C.HERO, ''
    a, b = t(h['h1'])
    s += '<div class="nb-hero"><div class="nb-wrap"><p class="nb-eyebrow">%s</p><h1>%s <span>%s</span></h1><p class="nb-lead">%s</p><p class="hw-pills">%s</p></div></div>' % (
        E(t(h['eyebrow'])), E(a), E(b), E(t(h['lead'])), ' '.join('<span>%s</span>' % E(t(x)) for x in h['pills']))

    # five steps, the sixth cell names what is not needed
    c = C.STEPS
    cards = ''.join('<div class="hw-card hw-step">%s<div class="hw-body"><h3><span class="hw-num">%d</span> %s</h3><p>%s</p></div></div>' % (
        img(k, 420, 760, 760, 570, t(alt), '(max-width:600px) 92vw,(max-width:1000px) 46vw,354px', i > 2), i + 1, E(t(ti)), E(t(tx)))
        for i, (k, alt, ti, tx) in enumerate(c['items']))
    cards += '<div class="hw-card hw-usp">%s</div>' % ''.join('<p>%s %s</p>' % (CHECK, E(t(x))) for x in c['usp'])
    check = CHECK.replace('#fff', GREEN_DK).replace('stroke="%s"' % GREEN, 'stroke="#fff"')
    s += sec(head(c) + '<div class="hw-grid">%s</div><p class="hw-lab">%s <span><strong>%s</strong> %s</span></p>' % (cards, check, E(t(c['lab'][0])), E(t(c['lab'][1]))), ' hw-first')

    # app: text on top, the phone rises from the bottom edge of the card
    c = C.APP
    cards = ''.join('<div class="hw-card hw-shot"><div class="hw-body"><p class="hw-tag">%s</p><h3>%s</h3><p>%s</p></div>%s</div>' % (
        E(t(tag)), E(t(ti)), E(t(tx)), img('app-' + k, 320, 600, 600, 888, t(alt), '270px', True)) for k, alt, tag, ti, tx in c['items'])
    s += sec(head(c) + '<p class="nb-sub">%s</p><div class="hw-grid hw-grid--app">%s</div><p class="nb-note">%s</p>' % (E(t(c['status'])), cards, E(t(c['source']))))

    # season timeline: a drawing for wide screens, the same as a list for phones, screen readers and reader mode
    c = C.SEASON
    col = lambda a, n=1: 'grid-column:%d/span %d' % (a, n)
    icons = ((1, SEED), (6, SPROUT % (34, 34)), (7, SPROUT % (48, 48)), (8, WHEAT % (38, 57)), (9, WHEAT % (43, 65)))
    tl = ''.join('<span class="hw-tl-ic" style="%s">%s</span>' % (col(x), i) for x, i in icons)
    tl += ''.join('<span class="hw-tl-ev" style="%s">%s</span>' % (col(x, n), E(t(l))) for x, n, l in c['events'])
    tl += '<i class="hw-tl-axis"></i>' + ''.join('<i class="hw-tl-dot" style="%s"></i>' % col(x) for x in (1, 2, 3, 6, 9))
    tl += '<span class="hw-tl-bar hw-tl-bar--plan" style="%s">%s</span><span class="hw-tl-bar" style="%s">%s <small>%s</small></span>' % (
        col(4, 2), E(t(c['bar_soil'])), col(7, 2), c['bar_ns'], c['bar_tag'])
    tl += ''.join('<span class="hw-tl-mo" style="%s">%s</span>' % (col(i + 1), E(m)) for i, m in enumerate(t(c['months'])))
    tl += '<span class="hw-tl-note">%s</span>' % E(t(c['note']))
    lst = ''.join('<li%s><b>%s</b> <span>%s</span></li>' % (' class="%s"' % k if k else '', E(t(a)), E(t(b))) for a, b, k in c['list'])
    s += sec(head(c) + '<p class="nb-sub">%s</p><div class="hw-tl" aria-hidden="true">%s</div><ol class="hw-tl-list">%s</ol>' % (E(t(c['sub'])), tl, lst))

    # what you need, what it brings
    n, g = C.NEED, C.GAIN
    need = head(n) + '<div class="hw-needs">%s</div>' % ''.join('<div class="hw-need">%s<h3>%s</h3><p>%s</p></div>' % (icon(k), E(t(ti)), E(t(tx))) for k, ti, tx in n['items']) + '<p class="hw-used">%s</p>' % E(t(n['used']))
    gain = head(g) + '<div class="hw-stats">%s</div><p class="hw-foot">%s <a href="../use-cases/">%s</a></p>' % (
        ''.join('<p class="hw-stat"><b>%s</b> <span>%s</span></p>' % (E(t(a)), E(t(b))) for a, b in g['items']), E(t(g['note'])), E(t(g['link'])))
    s += sec('<div class="hw-two"><div>%s</div><div class="hw-gain">%s</div></div>' % (need, gain), ' hw-last')
    return s


n = 0
for page, lang in PAGES:
    f = os.path.join(ROOT, page, 'index.html')
    t = old = open(f, encoding='utf-8').read()
    up = '../' * (page.count('/') + 1)
    m = re.search(r'(<main id="main"><article[^>]*>)<div class="nb[^"]*">.*?(<section class="nb-cta">)', t, re.S)
    assert m, 'page content not found in ' + page
    t = t[:m.start()] + m.group(1) + '<div class="nb hw">' + build(lang, up) + m.group(2) + t[m.end():]
    if 'assets/how.css' not in t:
        t, k = re.subn(r'(<link rel="stylesheet" href="(?:\.\./)*assets/ds\.css[^"]*">)', lambda x: x.group(1) + '\n<link rel="stylesheet" href="%sassets/how.css">' % up, t, count=1)
        assert k == 1, 'ds.css link not found in ' + page
    if t != old: open(f, 'w', encoding='utf-8').write(t); n += 1
print('how_it_works: wrote %d pages' % n)
