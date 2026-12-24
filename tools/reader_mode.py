#!/usr/bin/env python3
"""Reader mode (Safari Reader, Firefox Reader View, Instapaper): offered on every page, with the full page content.

Offered: a browser shows its reader button when a page calls itself an article (og:type, set in seo.py) or has a lot of text. The
<article> inside <main> also carries the publisher class `instapaper_body`: "this is the whole text". It counts on short pages too.

Full content: readers drop boxes that look like navigation, that is short boxes, boxes made mostly of links, boxes with a name like
"contact", lists without paragraphs and boxes with input fields. This script therefore
- adds the class token `ds-content` to the content boxes and gives the home closing cards a heading without an extra wrapper box,
- turns short rows (buttons, chips, figures) into paragraphs and puts the text of figure lists into paragraphs,
- takes the wrapper box away from source lists and fact rows and makes the call to action in posts a <section> (asides are dropped),
- puts the savings slider into a <form>, so that readers leave out the slider and not the text around it,
- puts a space between words that only the styles keep apart,
- marks the drawn timeline `instapaper_ignore`, because the list next to it says the same.
The look stays the same (styles: "reader mode" in ds.css).
Idempotent. Run after apply_design_system.py and how_it_works.py, before cachebust.py:  python3 tools/reader_mode.py <site root>"""
import glob, os, re, sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '.')
TOKEN = 'ds-content'
WHOLE = 'instapaper_body'
# content boxes (first class of the element); headers next to the main text are included
BOXES = ('nb', 'ns-uc', 'ns-fc', 'ns-blog', 'nb-wrap', 'nb-card', 'nb-hero', 'nb-tl-item', 'nb-section', 'nb-cta', 'nb-contact', 'ns-calc-card', 'ns-calc-in',
         'ns-calc-out', 'ns-blog-hero', 'ns-blog-cta', 'ns-uc-hero', 'ns-uc-wrap', 'ns-uc-card', 'ns-uc-cta', 'ns-fc-hero', 'ns-fc-card', 'ns-fc-cta', 'ns-split',
         'ds-goal', 'ds-cta-card', 'ns-inner')
CLS = re.compile(r'class="((?:%s)(?:\s[^"]*)?)"' % '|'.join(re.escape(b) for b in BOXES))
GOAL = re.compile(r'<div class="ds-goal-head">(<span class="ds-num" aria-hidden="true">\d</span>)\s*<h3>(.*?)</h3></div>')
# short rows with inline content only
ROW = re.compile(r'<div class="((?:nb-actions|nb-chips|nb-stat|ns-cta|ns-uc-actions|ns-calc-row)(?:\s[^"]*)?)"([^>]*)>((?:(?!</?(?:div|p|ul|ol|h\d|section|form)\b).)*)</div>', re.S)
FIGURES = re.compile(r'(<(ul|ol) class="(?:ns-stats|ns-uc-kpis|hw-tl-list)">)(.*?)(</\2>)', re.S)
AXIS = re.compile(r'<div class="ns-uc-axis"([^>]*)><div class="(ns-uc-half ns-uc-left)">(.*?)</div><div class="(ns-uc-half ns-uc-pos)">(.*?)</div></div>', re.S)
SLIDER = re.compile(r'(?<!return false">)(<input id="ns-ha"[^>]*>\s*<div class="ns-calc-scale"[^>]*>(?:(?!</div>).)*</div>)', re.S)
SOURCES = re.compile(r'<section class="ns-blog-src[^"]*"><h2>(.*?)</h2><(ul|ol)>(.*?)</\2></section>', re.S)
FACTS = re.compile(r'(<dl class="ns-facts">)(.*?)(</dl>)', re.S)
MAIN = re.compile(r'<main\b.*?</main>', re.S)

def spaced(s):
    """a space between inline neighbours that the styles show as separate blocks"""
    return re.sub(r'(</(?:a|b|span|time|label|small)>)(<(?:a|b|span|small|output)\b)', r'\1 \2', s)

def content(m):
    t = m.group(0)
    t = ROW.sub(lambda x: '<p class="%s"%s>%s</p>' % (x.group(1), x.group(2), spaced(x.group(3))), t)
    t = FIGURES.sub(lambda x: x.group(1) + re.sub(r'(<li\b[^>]*>)(?!<p>)(.*?)</li>', lambda y: '%s<p>%s</p></li>' % (y.group(1), spaced(y.group(2))), x.group(3), flags=re.S) + x.group(4), t)
    t = AXIS.sub(r'<span class="ns-uc-axis"\1><span class="\2">\3</span><span class="\4">\5</span></span>', t)
    t = SLIDER.sub(r'<form class="ns-calc-form" onsubmit="return false">\1</form>', t)
    t = SOURCES.sub(r'<h2 class="ns-src-head">\1</h2><\2 class="ns-src">\3</\2>', t)
    t = re.sub(r'<aside class="(ns-blog-cta[^"]*)">(.*?)</aside>', r'<section class="\1">\2</section>', t, flags=re.S)
    t = FACTS.sub(lambda x: x.group(1) + re.sub(r'</?div>', '', x.group(2)) + x.group(3), t)
    t = re.sub(r'<(p class="ns-blog-meta"|th scope="row"|td class="ns-uc-yield"[^>]*)>(.*?)</(p|th|td)>', lambda x: '<%s>%s</%s>' % (x.group(1), spaced(x.group(2)), x.group(3)), t, flags=re.S)
    t = t.replace('</b><span class="l">', '</b> <span class="l">')
    t = re.sub(r'(<span class="ds-num" aria-hidden="true">\d+</span>)(?=[^\s<])', r'\1 ', t)
    return t.replace('<div class="hw-tl" ', '<div class="hw-tl instapaper_ignore" ')

n = 0
for f in sorted(glob.glob(os.path.join(ROOT, '**', 'index.html'), recursive=True)):
    rel = os.path.relpath(f, ROOT)
    if rel.startswith(('wp-content', 'tools', 'assets', 'design-system')): continue
    t = open(f, encoding='utf-8').read()
    new = CLS.sub(lambda m: m.group(0) if TOKEN in m.group(1).split() else 'class="%s %s"' % (m.group(1).rstrip(), TOKEN), t)
    new = GOAL.sub(r'<h3 class="ds-goal-head">\1 \2</h3>', new)
    # cards with a heading and short paragraphs only (contact card): a <section> is not dropped by the readers' clean-up of
    # linky boxes, which on short pages runs without class weights
    new = re.sub(r'<div class="(nb-card ds-content)">(<h2>(?:(?!<div|</div>).)*?)</div>', r'<section class="\1">\2</section>', new, flags=re.S)
    new = MAIN.sub(content, new)
    # the article itself is the whole text
    new = re.sub(r'(<main id="main"><article)(?: class="[^"]*")?>', r'\1 class="%s %s">' % (TOKEN, WHOLE), new, count=1)
    if new != t:
        open(f, 'w', encoding='utf-8').write(new); n += 1
print('reader_mode: updated %d pages' % n)
