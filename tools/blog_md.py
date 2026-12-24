# -*- coding: utf-8 -*-
"""Blog posts written as Markdown files: tools/posts/<slug>.en.md and .de.md. The text goes to the page word for word.

Front matter: title, description, lang, translation. Body: "# title", "**subtitle**", "*reading time*", then paragraphs, "## headings",
numbered and "-" lists, tables, and the numbered references under the last heading. [1] in the text becomes a link to reference 1.
The section before the references is the call to action: its last sentence becomes the button that opens the contact form.
Used by blog_content.py (title, excerpt, reading time), add_blog.py (English page) and i18n.py (German page).

On the finished site, add or refresh these posts in both languages with
  python3 tools/blog_md.py <site root>     then reader_mode.py, seo.py and cachebust.py
A post marked draft=True in blog_content.py gets its pages, but no card in the blog overview. Without the mark the card is added. Idempotent."""
import html, os, re, sys

DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'posts')
E = lambda x: html.escape(x, quote=False)

def load(slug, lang):
    raw = open(os.path.join(DIR, '%s.%s.md' % (slug, lang)), encoding='utf-8').read()
    front, body = re.match(r'---\n(.*?)\n---\n(.*)', raw, re.S).groups()
    d = {k: v.strip().strip('"') for k, v in (l.split(':', 1) for l in front.splitlines() if ':' in l)}
    blocks = [b.strip('\n') for b in re.split(r'\n\s*\n', body) if b.strip()]
    assert blocks[0] == '# ' + d['title'], 'title differs from the front matter'
    d['lead'] = re.fullmatch(r'\*\*(.+)\*\*', blocks[1]).group(1)
    d['minutes'] = int(re.search(r'\d+', re.fullmatch(r'\*([^*]+)\*', blocks[2]).group(1)).group(0))
    d['sections'] = []   # (heading or None, [blocks])
    for b in blocks[3:]:
        if b.startswith('## '): d['sections'].append((b[3:], []))
        else:
            if not d['sections']: d['sections'].append((None, []))
            d['sections'][-1][1].append(b)
    return d

def inline(s):
    s = E(s)
    s = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'<a href="\2" target="_blank" rel="noopener">\1</a>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    # a unit stays on the line of its number, a citation on the line of the word before it
    s = re.sub(r'(?<=\d) (?=(?:mg|kg|g|ppm|l|L|ha|%|a\.m\.|p\.m\.|Uhr)(?![A-Za-zÄÖÜäöüß]))', '\u00a0', s)
    return re.sub(r' ?\[(\d+)\]', lambda m: ('\u00a0' if m.group(0)[0] == ' ' else '') + '<a class="ns-cite" href="#ref-%s">[%s]</a>' % (m.group(1), m.group(1)), s)

def cell(head, c):
    """a value like "about 2,200–5,300 mg/kg": number, range and unit never break, on wide screens the whole cell stays on one line"""
    t, num = inline(c), re.search(r'\d', c) and len(c) <= 28
    if '<' not in t: t = re.sub(r'\d[\d.,]*(?:–\d[\d.,]*)?(?:\u00a0[^\s<]+)?', r'<span class="ns-nw">\g<0></span>', t)
    return '<td%s data-label="%s"><span>%s</span></td>' % (' class="num"' if num else '', html.escape(head, quote=True), t)

def table(b):
    rows = [[c.strip() for c in l.strip().strip('|').split('|')] for l in b.splitlines()]
    head, rows = rows[0], rows[2:]
    return '<table class="ns-blog-table"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (
        ''.join('<th scope="col">%s</th>' % inline(h) for h in head),
        ''.join('<tr><th scope="row">%s</th>%s</tr>' % (inline(r[0]), ''.join(cell(h, c) for h, c in zip(head[1:], r[1:]))) for r in rows))

def items(b, mark): return [re.sub(mark, '', l) for l in b.splitlines()]

def block(b):
    if b.startswith('|'): return table(b)
    if re.match(r'\d+\. ', b): return '<ol>%s</ol>' % ''.join('<li>%s</li>' % inline(x) for x in items(b, r'^\d+\. '))
    if b.startswith('- '): return '<ul>%s</ul>' % ''.join('<li>%s</li>' % inline(x) for x in items(b, r'^- '))
    return '<p>%s</p>' % inline(b)

def article(slug, lang, contact, faq=None):
    """inner HTML of <article class="ns-blog-article">; contact = link to the page with the contact form, faq = (heading, [(question, answer)])"""
    d = load(slug, lang); out = ['<p class="ns-blog-intro">%s</p>' % inline(d['lead'])]
    *body, cta, refs = d['sections']
    for h, blocks in body:
        if h: out.append('<h2>%s</h2>' % inline(h))
        out += [block(b) for b in blocks]
    text, last = re.fullmatch(r'(.*[.?!]) ([^.?!]+)\.', ' '.join(cta[1]), re.S).groups()
    out.append('<aside class="ns-blog-cta"><h2>%s</h2><p>%s</p><a class="ns-blog-btn" href="%s">%s</a></aside>' % (inline(cta[0]), inline(text), contact, inline(last)))
    if faq:
        out.append('<section class="ns-blog-faq"><h2>%s</h2>%s</section>' % (E(faq[0]), ''.join('<div class="ns-blog-q"><h3>%s</h3><p>%s</p></div>' % (E(q), E(a)) for q, a in faq[1])))
    out.append('<section class="ns-blog-src"><h2>%s</h2><ol>%s</ol></section>' % (inline(refs[0]), ''.join('<li id="ref-%d">%s</li>' % (i, inline(x)) for i, x in enumerate(items(refs[1][0], r'^\d+\. '), 1))))
    return ''.join(out)

def post(slug, **kw):
    """entry for blog_content.POSTS"""
    d = {l: load(slug, l) for l in ('en', 'de')}; pick = lambda k: {l: d[l][k] for l in d}
    return dict({'slug': slug, 'md': True, 'title': pick('title'), 'excerpt': pick('description'), 'lead': pick('lead'), 'minutes': d['en']['minutes'], 'blocks': [], 'sources': []}, **kw)

# ---------------------------------------------------------------- finished site: pages and overview cards
FRAME = 'nutrient-prices-eu-reporting'   # finished post whose head, menu and footer are reused
BODY = re.compile(r'(<main id="main"><article[^>]*>).*?(</article></main>)', re.S)

def meta(p, lang, BC):
    return '<p class="ns-blog-meta"><time datetime="%s">%s</time><span aria-hidden="true">·</span><span>%d %s</span></p>' % (p['date'], E(p['date_txt'][lang]), BC.minutes(p), E(BC.BLOG['min'][lang]))

def main(root):
    import blog_content as BC
    for p in [x for x in BC.POSTS if x.get('md')]:
        for lang, base in (('en', ''), ('de', 'de/')):
            path = lambda *x: os.path.join(root, base, 'blog', *x, 'index.html')
            faq = (BC.BLOG['faq'][lang], [(q[lang], a[lang]) for q, a in p['faq']]) if p.get('faq') else None
            body = ('<div class="ns-blog"><div class="ns-blog-hero"><div class="ns-blog-wrap narrow"><a class="ns-blog-back" href="../">%s</a><p class="ns-blog-tag">%s</p><h1>%s</h1>%s</div></div>'
                    '<div class="ns-blog-wrap narrow"><article class="ns-blog-article">%s</article></div></div>') % (
                    E(BC.BLOG['back'][lang]), E(p['tag'][lang]), E(p['title'][lang]), meta(p, lang, BC), article(p['slug'], lang, '../../agriculture/test-your-field/', faq))
            t = open(path(FRAME), encoding='utf-8').read().replace(FRAME, p['slug'])
            assert len(BODY.findall(t)) == 1
            t = BODY.sub(lambda m: m.group(1) + body + m.group(2), t)
            t = re.sub(r'<title>.*?</title>', lambda m: '<title>%s</title>' % E(p['title'][lang]), t, count=1, flags=re.S)
            t = re.sub(r'<meta\s+name="description"[^>]*>', lambda m: '<meta name="description" content="%s">' % html.escape(p['excerpt'][lang], quote=True), t, count=1)
            os.makedirs(os.path.dirname(path(p['slug'])), exist_ok=True)
            open(path(p['slug']), 'w', encoding='utf-8').write(t)
            # overview card: only for published posts, after the existing ones
            o = open(path(), encoding='utf-8').read()
            o = re.sub(r'<article class="ns-blog-card">(?:(?!</article>).)*?href="%s/"(?:(?!</article>).)*</article>' % re.escape(p['slug']), '', o, flags=re.S)
            if not p.get('draft'):
                card = ('<article class="ns-blog-card"><p class="ns-blog-tag">%s</p><h2><a href="%s/">%s</a></h2><p class="ns-blog-ex">%s</p>%s<a class="ns-blog-more" href="%s/">%s</a></article>'
                        % (E(p['tag'][lang]), p['slug'], E(p['title'][lang]), E(p['excerpt'][lang]), meta(p, lang, BC), p['slug'], E(BC.BLOG['read'][lang])))
                i = o.rindex('</article>', 0, o.rindex('</article></main>')) + len('</article>')
                o = o[:i] + card + o[i:]
            open(path(), 'w', encoding='utf-8').write(o)
        print('blog_md: %s (%s)' % (p['slug'], 'draft, not listed' if p.get('draft') else 'published'))

if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    main(os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '.'))
