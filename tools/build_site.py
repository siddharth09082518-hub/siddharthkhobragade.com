#!/usr/bin/env python3
"""Build the redesigned site from _design templates.
Usage: python3 tools/build_site.py . .   (live)   |   python3 tools/build_site.py . _preview --preview
Source of truth: _src/blog.html (cards) + _src/<post>.html (old-format posts). Design: _design/.
--preview: writes into <out_dir> with <base href="/"> fixes so it works under /_preview/.
"""
import re, sys, os, json, html, glob

REPO, OUT = sys.argv[1], sys.argv[2]
SRC = os.path.join(REPO, '_src')
PREVIEW = '--preview' in sys.argv
D = os.path.join(REPO, '_design')
os.makedirs(OUT, exist_ok=True)

HUBS = [('mind','Mind &amp; Psychology'),('study','Study &amp; Memory'),('money','Career &amp; Productivity'),
        ('ai','Mindset &amp; Personal Growth'),('life','Life &amp; Leisure'),('news','News Briefs')]
HUBNAME = dict(HUBS)
CAT2HUB = {'ai':'ai','prompts':'ai','education':'study','study':'study','students':'study','jobs':'money',
           'finance':'money','money-online':'money','health':'mind','manifestation':'mind','mind-science':'mind',
           'hypnosis':'mind','sleep':'mind','stress':'mind','entertainment':'life','food':'life','games':'life',
           'sports':'life','travel':'life','trends':'life','news':'news'}

def strip_tags(s): return re.sub(r'<[^>]+>', '', s)

# ---------- collect posts from current blog.html ----------
old_blog = open(os.path.join(SRC, 'blog.html'), encoding='utf-8').read()
posts = []
for m in re.finditer(r'<article class="x-card[^"]*" data-cat="([^"]+)">(.*?)</article>', old_blog, re.S):
    cats, inner = m.group(1).split(), m.group(2)
    href = re.search(r'href="([^"]+\.html)"', inner)
    if not href: continue
    href = href.group(1)
    img = re.search(r'<img src="([^"]+)"', inner)
    title = re.search(r'<h3>(.*?)</h3>', inner, re.S)
    summ = re.search(r'</h3>\s*<p>(.*?)</p>', inner, re.S)
    path = os.path.join(SRC, href)
    if not os.path.exists(path) or any(p['href'] == href for p in posts): continue
    src = open(path, encoding='utf-8').read()
    date = (re.search(r'"datePublished":\s*"([0-9-]{10})', src)
            or re.search(r'<meta\s+property="article:published_time"\s+content="([0-9-]{10})"', src))
    body = re.search(r'<div class="x-article__body">(.*)</article>', src, re.S)
    words = len(strip_tags(body.group(1)).split()) if body else 800
    hub = next((CAT2HUB[c] for c in cats if c in CAT2HUB), 'mind')
    if href.startswith('world-news-brief'): hub = 'news'
    posts.append(dict(href=href, cats=cats, hub=hub,
        img=html.unescape(img.group(1)) if img else 'hero.png',
        title=strip_tags(title.group(1)).strip() if title else href,
        summary=strip_tags(summ.group(1)).strip() if summ else '',
        date=date.group(1) if date else '2026-11-20', mins=max(2, round(words/220))))
posts.sort(key=lambda p: p['date'], reverse=True)

# ---------- hidden posts (AdSense focus fix, 6 Dec 2026): page stays live, but noindex + not listed ----------
_hf = os.path.join(SRC, 'hidden.txt')
HIDDEN = {l.strip() for l in open(_hf, encoding='utf-8') if l.strip() and not l.startswith('#')} if os.path.exists(_hf) else set()
def is_hidden(href): return href in HIDDEN or href.startswith('world-news-brief')
all_posts = posts
posts = [p for p in all_posts if not is_hidden(p['href'])]

def fmt_date(d):
    y, m, dd = d.split('-'); mon = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[int(m)-1]
    return f'{int(dd)} {mon} {y}'

def esc(s): return html.escape(s, quote=True)

def card(p, horiz=False):
    cls = 'x-card x-card--h x-reveal' if horiz else 'x-card x-reveal'
    img = p['img'].replace('w=640', 'w=640')
    return f'''        <!-- CARD -->
        <article class="{cls}" data-hub="{p['hub']}">
          <a class="x-card__img" href="{p['href']}"><img src="{esc(img)}" alt="" loading="lazy" width="640" height="360" /></a>
          <div class="x-card__body">
            <span class="x-tag">{HUBNAME[p['hub']]}</span>
            <h3><a href="{p['href']}">{esc(p['title'])}</a></h3>
            <p class="x-muted">{esc(p['summary'])}</p>
            <p class="x-card__meta"><time datetime="{p['date']}">{fmt_date(p['date'])}</time> · {p['mins']} min read</p>
          </div>
        </article>
        <!-- /CARD -->
'''

def featured(p):
    return f'''      <!-- CARD -->
      <article class="x-featured x-reveal" data-hub="{p['hub']}">
        <a class="x-featured__img" href="{p['href']}"><img src="{esc(p['img'].replace('w=640','w=1280'))}" alt="" width="1200" height="675" /></a>
        <div class="x-featured__body">
          <span class="x-tag">{HUBNAME[p['hub']]}</span>
          <h2><a href="{p['href']}">{esc(p['title'])}</a></h2>
          <p class="x-lede">{esc(p['summary'])}</p>
          <p class="x-card__meta"><time datetime="{p['date']}">{fmt_date(p['date'])}</time> · {p['mins']} min read</p>
          <a class="x-btn x-btn--gold" href="{p['href']}">Read the article</a>
        </div>
      </article>
      <!-- /CARD -->
'''

def fill_section(doc, sec_id, cards_html):
    # replace all CARD blocks inside <section id="sec_id"> with cards_html
    m = re.search(r'(<section[^>]*id="%s"[^>]*>)(.*?)(</section>)' % re.escape(sec_id), doc, re.S)
    if not m: return doc
    inner = m.group(2)
    first = inner.find('<!-- CARD -->'); last = inner.rfind('<!-- /CARD -->')
    if first < 0: return doc
    inner = inner[:first] + cards_html.lstrip() + inner[last+len('<!-- /CARD -->'):]
    return doc[:m.start()] + m.group(1) + inner + m.group(3) + doc[m.end():]

def clean_common(doc):
    # remove manual ad units without a slot id (Auto ads handle placement)
    doc = re.sub(r'\s*<div class="x-ad">.*?</div>', '', doc, flags=re.S)
    return doc


# ---------- unify header/footer with the homepage ----------
_IDX = open(os.path.join(D, 'index.html'), encoding='utf-8').read()
_H = _IDX[_IDX.find('<div class="x-topbar">'):_IDX.find('</header>')+len('</header>')]
_fs = _IDX.find('<footer class="x-footer">'); _sc = _IDX.find('<script>', _fs)
_F = _IDX[_fs:_sc]
_js = _IDX[_sc:]
_NAVJS = '<script>\n' + _js[_js.find('(function () {'):_js.find('/* ---- hero search')] + '})();\n</script>\n'

def unify(doc):
    a = doc.find('<div class="x-topbar">'); b = doc.find('<main id="main">')
    if a >= 0 and b > a: doc = doc[:a] + _H + '\n\n' + doc[b:]
    fs = doc.find('<footer class="x-footer">'); sc = doc.find('<script', fs)
    if fs >= 0 and sc > fs: doc = doc[:fs] + _F + doc[sc:]
    doc = doc.replace('class="x-grid"', 'class="x-grid x-grid--3"').replace('href="#tools"', 'href="index.html#tools"')
    return doc.replace('</body>', _NAVJS + '</body>', 1)


# ---------- YouTube videos (from _src/videos.json) ----------
_vj = os.path.join(SRC, 'videos.json')
VIDEOS = json.load(open(_vj, encoding='utf-8')) if os.path.exists(_vj) else None
def vcard(v):
    vid, title, kind = v
    return (f'<article class="x-vcard x-reveal{" x-vcard--short" if kind=="short" else ""}">'
            f'<button class="x-vcard__play" type="button" data-yt="{vid}" aria-label="Play: {esc(title)}">'
            f'<img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="" loading="lazy" width="480" height="360" />'
            f'<span class="x-vcard__btn" aria-hidden="true">▶</span></button>'
            f'<h3>{esc(title)}</h3></article>')
VJS = """<script>document.addEventListener('click',function(e){var b=e.target.closest('[data-yt]');if(!b)return;var id=b.getAttribute('data-yt');var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&rel=0';f.allow='autoplay; encrypted-media; picture-in-picture';f.allowFullscreen=true;f.title='YouTube video';f.className='x-vcard__frame';b.replaceWith(f);});</script>"""
def videos_section(limit=None, heading=True):
    vs = VIDEOS['videos'][:limit] if limit else VIDEOS['videos']
    return ('<section class="x-section x-band" id="videos"><div class="x-wrap">'
      + ('<div class="x-head x-head--row"><div class="x-head" style="margin:0"><span class="x-eyebrow">▶ On YouTube</span><h2>Watch: the mind, explained simply</h2><p class="x-muted">Short Hindi and Hinglish videos on psychology and the mind.</p></div>'
         f'<a class="x-btn x-btn--yt" href="{VIDEOS["channel"]}" target="_blank" rel="noopener">▶ Subscribe on YouTube</a></div>' if heading else '')
      + '<div class="x-vgrid">' + ''.join(vcard(v) for v in vs) + '</div>'
      + (f'<p class="x-center" style="margin-top:24px"><a class="x-more" href="videos.html">See all videos →</a></p>' if limit else '')
      + '</div></section>')

# ---------- blog.html ----------
blog = open(os.path.join(D, 'blog.html'), encoding='utf-8').read()
nonnews = [p for p in posts if p['hub'] != 'news']
feat = nonnews[0]
blog = fill_section(blog, 'featured', featured(feat))
blog = fill_section(blog, 'latest', ''.join(card(p) for p in [p for p in posts if p is not feat][:6]))
PICKS = ['what-is-mind.html', 'why-manifestation-fails.html', '30-day-board-exam-plan.html']
picks = [p for h in PICKS for p in posts if p['href'] == h] or nonnews[1:4]
blog = fill_section(blog, 'picks', ''.join(card(p) for p in picks[:3]))
for key, _ in HUBS:
    hp = [p for p in posts if p['hub'] == key]
    if hp:
        blog = fill_section(blog, 'hub-' + key, ''.join(card(p) for p in hp))
    else:  # no empty sections
        blog = re.sub(r'\s*<!-- HUB: [^>]*-->\s*<section[^>]*id="hub-%s".*?</section>' % key, '', blog, flags=re.S)
blog = unify(clean_common(blog))
open(os.path.join(OUT, 'blog.html'), 'w', encoding='utf-8').write(blog)

# ---------- index.html ----------
idx = clean_common(open(os.path.join(D, 'index.html'), encoding='utf-8').read())
# point homepage "latest" cards at real newest posts if it uses CARD markers
if '<!-- CARD -->' in idx:
    m = re.search(r'<section[^>]*id="([^"]*)"[^>]*>(?:(?!</section>).)*<!-- CARD -->', idx, re.S)
    if m: idx = fill_section(idx, m.group(1), ''.join(card(p) for p in nonnews[:5]))
# homepage "From the blog" (#home-blog): always the 6 newest non-news posts
_m = re.search(r'(<section[^>]*id="home-blog"[^>]*>.*?<div class="x-grid x-grid--3">)(.*?)(</div>\s*</div>\s*</section>)', idx, re.S)
if _m:
    idx = idx[:_m.start()] + _m.group(1) + ''.join(card(p) for p in nonnews[:6]) + '\n        ' + _m.group(3) + idx[_m.end():]
if VIDEOS and 'id="videos"' not in idx:
    idx = idx.replace('<!-- 9. Latest from the blog -->', videos_section(4) + '\n    <!-- 9. Latest from the blog -->', 1)
    idx = idx.replace('</body>', VJS + '</body>', 1)
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(idx)
# videos.html page (built from the blog page shell)
if VIDEOS:
    vb = open(os.path.join(OUT, 'blog.html'), encoding='utf-8').read()
    a = vb.find('<main id="main">'); b = vb.find('</main>')
    main = ('<main id="main"><section class="x-section x-section--tight"><div class="x-wrap"><div class="x-head x-head--center"><p class="x-eyebrow">Videos</p><h1>Mind is Everything on YouTube</h1>'
            '<p class="x-lede">Simple Hindi and Hinglish videos on psychology, habits and the mind. Tap any video to play it here.</p>'
            f'<p><a class="x-btn x-btn--yt x-btn--lg" href="{VIDEOS["channel"]}" target="_blank" rel="noopener">▶ Subscribe on YouTube</a></p></div></div></section>'
            + videos_section(None, heading=False)
            + '<section class="x-section"><div class="x-wrap x-prose" style="max-width:820px">'
              '<h2>About the Mind is Everything channel</h2>'
              '<p>Mind is Everything is my YouTube channel, where I explain how your mind works in simple Hindi and Hinglish. In 24+ years of working with people of all ages, I have seen the same struggles again and again: overthinking at night, exam fear, low confidence, habits that refuse to go, and the feeling of being stuck. These short videos take one such problem at a time and show you why it happens and what you can do about it today.</p>'
              '<h3>What you will find here</h3>'
              '<p><b>Psychology facts</b> that explain everyday behaviour, like why we love fresh starts on the 1st of the month or why being alone sometimes feels good. <b>Exam and study help</b> for students who feel nervous, forget answers or cannot focus. <b>Habit and mindset videos</b> on procrastination, motivation and self-talk. <b>Calm-mind practices</b> such as simple breathing and relaxation exercises you can do in a few minutes.</p>'
              '<h3>How to get the most from the videos</h3>'
              '<p>Pick one video that matches what you are going through right now. Watch it once, then try the small exercise or idea it suggests for a few days. Small changes, repeated daily, change the mind far more than big promises. If a topic feels heavier, read the matching article on the <a href="blog.html">blog</a>, or <a href="book.html">book a free session</a> to talk it through with me.</p>'
              '<p>New videos are added regularly. <a href="' + VIDEOS["channel"] + '" target="_blank" rel="noopener">Subscribe on YouTube</a> so you do not miss them.</p>'
              '</div></section></main>')
    vp = vb[:a] + main + vb[b+len('</main>'):]
    vp = re.sub(r'<title>.*?</title>', '<title>Videos | Mind is Everything – Siddharth Khobragade</title>', vp, count=1, flags=re.S)
    vp = re.sub(r'<meta name="description" content="[^"]*"', '<meta name="description" content="Watch short Hindi and Hinglish videos on psychology, habits and the mind by Mind Coach Siddharth Khobragade."', vp, count=1)
    vp = re.sub(r'<link rel="canonical" href="[^"]*"', '<link rel="canonical" href="https://www.siddharthkhobragade.com/videos.html"', vp, count=1)
    vp = vp.replace('</body>', VJS + '</body>', 1)
    open(os.path.join(OUT, 'videos.html'), 'w', encoding='utf-8').write(vp)


# ---------- Amazon Associates (tag siddharthkhob-21) ----------
AMZ_TAG = 'siddharthkhob-21'
AMZ = {
 'mind':  [('Books on calming an anxious mind','anxiety self help books'),('Guided meditation & sleep aids','sleep mask eye mask'),('Gratitude & mindfulness journals','gratitude journal')],
 'study': [('Best study planners for students','study planner for students'),('Mind map & smart study books','mind mapping book'),('Desk lamps that are kind to your eyes','study table lamp led')],
 'money': [('Top personal finance books (India)','personal finance books india'),('Budget planners & expense diaries','budget planner diary'),('Career & interview prep books','interview preparation books')],
 'ai':    [('Beginner books on AI & ChatGPT','artificial intelligence books for beginners'),('Prompt engineering guides','prompt engineering book'),('Laptops for students & creators','laptop for students')],
 'life':  [('Bestselling self-improvement books','self improvement books bestseller'),('Fitness & yoga essentials','yoga mat'),('Healthy cooking basics','healthy cookbook indian')],
 'news':  [('World affairs & current events books','current affairs books'),('Kindle & e-readers','kindle e reader'),('Atlas & world map for home','world map for wall')],
}
def amz_box(hub):
    items = AMZ.get(hub) or AMZ['life']
    lis = ''.join(f'<li><a href="https://www.amazon.in/s?k={q.replace(" ", "+")}&amp;tag={AMZ_TAG}" target="_blank" rel="nofollow sponsored noopener">{t} →</a></li>' for t, q in items)
    return ('<aside class="x-amz" aria-label="Recommended on Amazon"><p class="x-amz__title">🛒 Helpful picks on Amazon</p>'
            f'<ul>{lis}</ul><p class="x-amz__note">Some links are affiliate links. I may earn a small commission at no extra cost to you.</p></aside>')

# ---------- posts ----------
tpl = unify(clean_common(open(os.path.join(D, 'post-template.html'), encoding='utf-8').read()))
tpl_legacy = unify(clean_common(open(os.path.join(D, 'post-template-legacy.html'), encoding='utf-8').read()))

# Six topic-hub assignment for related-post recommendations.
TOPIC_HUBS = {
 'stress-anxiety': ('Stress & Anxiety', 'stress anxiety worry panic calm fear tension'),
 'sleep': ('Sleep', 'sleep insomnia bedtime night rest fatigue'),
 'overthinking-habits': ('Overthinking & Habits', 'overthinking habit procrastination doomscrolling scrolling routine subconscious'),
 'study-focus': ('Study & Focus', 'study focus student exam memory learning concentration revision'),
 'confidence': ('Confidence', 'confidence self-doubt impostor perfectionism motivation mindset courage'),
 'relationships': ('Relationships', 'relationship loneliness parenting children family communication empathy')
}
def topic_for(p):
    hay = (p['href'] + ' ' + p['title'] + ' ' + ' '.join(p['cats'])).lower()
    for key, (_, words) in TOPIC_HUBS.items():
        if any(w in hay for w in words.split()):
            return key
    return 'overthinking-habits'
def convert_post(p):
    src = open(os.path.join(SRC, p['href']), encoding='utf-8').read()
    m = re.search(r'<div class="x-article__body">(.*?)\n\s*</div>\s*(?:<p class="x-pn">.*?</p>\s*)?</article>', src, re.S)
    if not m: return None
    body = m.group(1)
    post_tpl = tpl if '<!-- NEW-EDITORIAL-STRUCTURE -->' in src else tpl_legacy
    body = re.sub(r'<aside class="x-cta.*?</aside>', '', body, flags=re.S)
    faq = ''; srcs = ''
    fm = re.search(r'<h3>(?:Questions people ask|Frequently Asked Questions|FAQs?)</h3>\s*(<div class="x-faq">.*?</div>)', body, re.S)
    if fm: faq = fm.group(1); body = body.replace(fm.group(0), '')
    sm = re.search(r'<h3>Sources</h3>\s*(<ul class="x-sources">.*?</ul>)', body, re.S)
    if sm: srcs = sm.group(1); body = body.replace(sm.group(0), '')
    toc = []
    def h2(mm):
        t = strip_tags(mm.group(1)).strip(); sid = re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')[:60]
        toc.append((sid, t)); return f'<h2 id="{sid}">{mm.group(1)}</h2>'
    body = re.sub(r'<h3 class="x-sec">(.*?)</h3>', h2, body, flags=re.S)
    if '<!-- NEW-EDITORIAL-STRUCTURE -->' in src and len(toc) >= 3:
        mid_id = toc[max(1, len(toc)//2)][0]
        ad_mid = '<div class="x-ad x-ad--mid-article" aria-label="Advertisement"><ins class="adsbygoogle" style="display:block" data-ad-client="ca-pub-9260881913350767" data-ad-format="auto" data-full-width-responsive="true"></ins><script>(adsbygoogle = window.adsbygoogle || []).push({});</script></div>'
        body = re.sub(r'(<h2 id="' + re.escape(mid_id) + r'">)', lambda mm: ad_mid + mm.group(1), body, count=1)
    toc_html = '<ol>' + ''.join(f'<li><a href="#{i}">{html.escape(t)}</a></li>' for i, t in toc) + '</ol>' if toc else ''
    # takeaways: first sentence of the paragraph after each of the first 3 sections
    tk = []
    for sid, t in toc[:4]:
        mm = re.search(r'id="%s">.*?</h2>\s*<p>(.*?)</p>' % re.escape(sid), body, re.S)
        if mm:
            s = strip_tags(mm.group(1)).strip(); s = re.split(r'(?<=[.!?])\s', s)[0]
            if 20 < len(s) < 220 and s not in tk: tk.append(s)
    tk_html = '<ul>' + ''.join(f'<li>{html.escape(s)}</li>' for s in tk[:3]) + '</ul>' if tk else ''
    desc = re.search(r'<meta name="description" content="([^"]*)"', src)
    desc = html.unescape(desc.group(1)) if desc else p['summary']
    ogs = re.findall(r'<meta property="og:image" content="([^"]+)"', src)
    hero = next((o for o in ogs if 'pexels' in o), ogs[-1] if ogs else 'https://www.siddharthkhobragade.com/hero.png')
    cred = re.search(r'<figcaption class="x-credit">(.*?)</figcaption>', src, re.S)
    cred = cred.group(1) if cred else ''
    # the intro already sits under the H1: drop the body copy when the wording is the same
    plain = lambda x: ' '.join(html.unescape(strip_tags(x)).split())
    body = re.sub(r'\s*<p class="x-article__lede">(.*?)</p>', lambda mm: '' if plain(mm.group(1)) == plain(desc) else mm.group(0), body, flags=re.S)
    # don't show the hero photo again as the first picture in the article
    fig = re.search(r'\s*<figure class="x-subfig">\s*<img src="([^"]+)".*?</figure>', body, re.S)
    if fig and html.unescape(fig.group(1)).split('?')[0] == html.unescape(hero).split('?')[0]:
        body = body[:fig.start()] + body[fig.end():]
    rel = [q for q in posts if topic_for(q) == topic_for(p) and q is not p][:3] or [q for q in posts if q is not p][:3]
    out = post_tpl
    question_meta = re.search(r'<meta name="question-title" content="([^"]+)"', src, re.I)
    question_title = html.unescape(question_meta.group(1)) if question_meta else p['title']
    note_match = re.search(r'<div class="coach-note">([\s\S]*?)</div>', src, re.I)
    coach_note = note_match.group(1).strip() if note_match else '<p>In my sessions, I often suggest starting with one small, observable change rather than trying to solve everything at once. Notice what is happening, name the next useful action, and give yourself five quiet minutes to begin.</p>'
    if note_match: body = body.replace(note_match.group(0), '')
    modified_meta = re.search(r'<meta property="article:modified_time" content="([0-9-]{10})"', src, re.I)
    updated_iso = modified_meta.group(1) if modified_meta else p['date']
    updated_date = updated_iso
    try:
        yy, mm, dd = updated_iso.split('-'); updated_date = f'{dd}-{mm}-{yy}'
    except Exception: pass
    try_this = 'Set a timer for five minutes. Put distractions aside, sit comfortably and take a few unforced breaths. Write down what is occupying your mind, then circle one small action you can take next. Spend the remaining time doing only that action. When the timer ends, pause and notice what changed.'
    rep = {'{{TITLE}}': esc(p['title']), '{{QUESTION_TITLE}}': esc(question_title), '{{UPDATED_DATE}}': updated_date, '{{COACH_NOTE}}': coach_note, '{{TRY_THIS}}': try_this, '{{DESCRIPTION}}': esc(desc), '{{CATEGORY}}': HUBNAME[p['hub']],
           '{{DATE}}': p['date'], '{{READTIME}}': f"{p['mins']} min read", '{{HERO_IMG}}': esc(hero),
           '{{HERO_CREDIT}}': cred, '{{TAKEAWAYS}}': tk_html, '{{TOC}}': toc_html, '{{BODY}}': body.strip(),
           '{{FAQ}}': faq, '{{SOURCES}}': srcs, '{{RELATED}}': ''.join(card(q) for q in rel),
           '{{CANONICAL}}': 'https://www.siddharthkhobragade.com/' + p['href']}
    for k, v in rep.items(): out = out.replace(k, v)
    if p['hub'] in ('mind', 'study') and not is_hidden(p['href']):  # Amazon box only where it fits
        out = out.replace('<!-- AUTHOR BOX -->', amz_box(p['hub']) + '\n          <!-- AUTHOR BOX -->', 1)
    if not tk_html: out = re.sub(r'\s*<div class="x-takeaways">.*?</div>', '', out, count=1, flags=re.S)
    if not faq: out = re.sub(r'\s*<section id="faq".*?</section>', '', out, count=1, flags=re.S)
    if not srcs: out = re.sub(r'\s*<section id="sources".*?</section>', '', out, count=1, flags=re.S)
    if not toc_html: out = re.sub(r'\s*<nav class="x-toc[^"]*".*?</nav>', '', out, flags=re.S)
    # Generate page-specific structured data from actual metadata and visible FAQ content.
    faq_items = []
    for detail in re.findall(r'<details>(.*?)</details>', faq, re.S):
        q = re.search(r'<summary>(.*?)</summary>', detail, re.S)
        a = re.search(r'<p>(.*?)</p>', detail, re.S)
        if q and a:
            question, answer = plain(q.group(1)), plain(a.group(1))
            if question and answer:
                faq_items.append({"@type": "Question", "name": question,
                    "acceptedAnswer": {"@type": "Answer", "text": answer}})
    canonical = rep['{{CANONICAL}}']
    article_schema = {
        "@context": "https://schema.org", "@type": "BlogPosting",
        "headline": html.unescape(question_title), "description": desc, "image": hero,
        "datePublished": p['date'], "dateModified": updated_iso, "articleSection": html.unescape(HUBNAME[p['hub']]),
        "mainEntityOfPage": {"@type": "WebPage", "@id": canonical},
        "author": {"@type": "Person", "name": "Siddharth Khobragade",
            "url": "https://www.siddharthkhobragade.com/"},
        "publisher": {"@type": "Person", "name": "Siddharth Khobragade",
            "url": "https://www.siddharthkhobragade.com/"}
    }
    schema_graph = [article_schema]
    if faq_items:
        schema_graph.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": faq_items})
    schema_json = json.dumps(schema_graph, ensure_ascii=False).replace("<", "\\u003c")
    out = out.replace('{{STRUCTURED_DATA}}', schema_json)
    # Fail the build if JSON-LD is malformed, mismatched, or FAQ markup is out of sync.
    emitted = re.search(r'<script type="application/ld\+json">(.*?)</script>', out, re.S)
    if not emitted:
        raise ValueError(f"Missing structured data in {p['href']}")
    parsed = json.loads(emitted.group(1))
    nodes = parsed if isinstance(parsed, list) else [parsed]
    article = next((node for node in nodes if node.get("@type") == "BlogPosting"), None)
    page_ref = article.get("mainEntityOfPage", {}) if article else {}
    if not article or article.get("headline") != html.unescape(question_title) or page_ref.get("@id") != canonical:
        raise ValueError(f"Article structured data mismatch: {p['href']}")
    if any(node.get("@type") not in ("BlogPosting", "FAQPage") for node in nodes):
        raise ValueError(f"Unexpected JSON-LD type in {p['href']}")
    if bool(faq_items) != any(node.get("@type") == "FAQPage" for node in nodes):
        raise ValueError(f"FAQ structured data mismatch: {p['href']}")
    return out

n = 0
only = [a for a in sys.argv[3:] if a.endswith('.html')]
for p in all_posts:
    if only and p['href'] not in only: continue
    o = convert_post(p)
    if o and is_hidden(p['href']):
        o = o.replace('<head>', '<head>\n<meta name="robots" content="noindex,follow" />', 1)
    if o:
        open(os.path.join(OUT, p['href']), 'w', encoding='utf-8').write(o); n += 1

# ---------- preview fixes ----------
if PREVIEW:
    pv = '/' + os.path.basename(OUT.rstrip('/')) + '/'
    local = set(os.listdir(OUT))
    for f in glob.glob(os.path.join(OUT, '*.html')):
        s = open(f, encoding='utf-8').read()
        s = s.replace('<head>', '<head>\n<meta name="robots" content="noindex,nofollow" />', 1)
        s = s.replace('href="site.css"', f'href="{pv}site.css"')
        def fix(mm):
            attr, url = mm.group(1), mm.group(2)
            if re.match(r'(https?:|mailto:|#|/|data:|javascript:)', url): return mm.group(0)
            base = url.split('#')[0]
            return f'{attr}="{pv if base in local else "/"}{url}"'
        s = re.sub(r'\b(href|src)="([^"]+)"', fix, s)
        open(f, 'w', encoding='utf-8').write(s)
    import shutil; shutil.copy(os.path.join(D, 'site.css'), os.path.join(OUT, 'site.css'))
else:
    import shutil; shutil.copy(os.path.join(D, 'site.css'), os.path.join(OUT, 'site.css'))

import hashlib
_ver = hashlib.md5(open(os.path.join(D, 'site.css'), 'rb').read()).hexdigest()[:8]
for f in glob.glob(os.path.join(OUT, '*.html')):
    t = open(f, encoding='utf-8').read()
    t = re.sub(r'href="([^"]*site\.css)(\?v=[^"]*)?"', lambda m: f'href="{m.group(1)}?v={_ver}"', t)
    open(f, 'w', encoding='utf-8').write(t)
WA = '<a class="x-wa" target="_blank" rel="noopener" href="https://wa.me/919152335588?text=Hello%20Siddharth%2C%20I%20have%20a%20question." aria-label="Chat with Siddharth on WhatsApp"><svg viewBox="0 0 32 32" aria-hidden="true"><path fill="#fff" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6c-2 0-4-.6-5.7-1.6l-.4-.2-3.9 1 1-3.8-.3-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.7 3.7 0 0 0-1.1 2.7 6.4 6.4 0 0 0 1.3 3.4 14.6 14.6 0 0 0 5.6 5c2.1.9 2.9.9 4 .8a3.4 3.4 0 0 0 2.2-1.6 2.8 2.8 0 0 0 .2-1.6c-.1-.2-.3-.3-.6-.4z"/></svg><span>Chat on WhatsApp</span></a>'
for f in glob.glob(os.path.join(OUT, '*.html')):
    t = open(f, encoding='utf-8').read()
    if 'site.css?v=' in t or 'site-nav.js' in t:
        t = re.sub(r'<a class="x-wa".*?</a>', '', t, flags=re.S)   # always refresh, so label and link stay current
        t = t.replace('</body>', WA + '</body>', 1)
        open(f, 'w', encoding='utf-8').write(t)
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Montserrat:wght@500;600;700;800&display=swap" rel="stylesheet">'
for f in glob.glob(os.path.join(OUT, '*.html')):
    t = open(f, encoding='utf-8').read()
    if 'site.css?v=' not in t: continue
    if 'family=Montserrat' not in t:
        t = re.sub(r'(<link rel="stylesheet" href="[^"]*site\.css)', FONTS + r'\n\1', t, count=1)
    if ('id="home-blog"' in t or 'id="latest"' in t) and 'carousel.js' not in t:
        t = t.replace('</body>', '<script src="carousel.js" defer></script></body>', 1)
    open(f, 'w', encoding='utf-8').write(t)
RV = """<script>(function(){var d=document.documentElement;d.classList.add('rv');var els=document.querySelectorAll('.x-reveal');if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('is-in')});return;}var io=new IntersectionObserver(function(en){en.forEach(function(x){if(x.isIntersecting){x.target.classList.add('is-in');io.unobserve(x.target);}})},{rootMargin:'0px 0px -40px 0px'});els.forEach(function(e){io.observe(e)});setTimeout(function(){els.forEach(function(e){e.classList.add('is-in')})},2500);})();</script>"""
for f in glob.glob(os.path.join(OUT, '*.html')):
    t = open(f, encoding='utf-8').read()
    if 'x-reveal' in t and "classList.add('rv')" not in t:
        t = t.replace('</body>', RV + '</body>', 1)
        open(f, 'w', encoding='utf-8').write(t)
print(f'posts found: {len(posts)}; converted: {n}; hubs:', {k: sum(p["hub"]==k for p in posts) for k,_ in HUBS})

# ---------- Safety net for posts written straight into the root (e.g. by ChatGPT) ----------
ADS = '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-9260881913350767" crossorigin="anonymous"></script>'
HUBWORDS = [('money', 'money salary saving invest finance budget freelanc income loan'), ('ai', ' ai chatgpt prompt artificial'),
            ('study', 'study exam student revision ssc school'), ('mind', 'mind stress anxiety calm sleep habit brain hypno'),
            ('news', 'news brief')]
for f in glob.glob(os.path.join(OUT, '*.html')):
    t = open(f, encoding='utf-8').read(); o = t
    if 'adsbygoogle.js' not in t:
        t = t.replace('</head>', ADS + '\n</head>', 1)
    if False and 'BlogPosting' in t and 'x-amz' not in t and '</article>' in t:  # disabled 6 Dec 2026
        title = (re.search(r'<title>(.*?)</title>', t, re.S) or [None, ''])[1].lower()
        hub = next((h for h, w in HUBWORDS if any(x.strip() and x in ' ' + title for x in w.split(' '))), 'life')
        t = t.replace('</article>', amz_box(hub) + '</article>', 1)
    if t != o:
        open(f, 'w', encoding='utf-8').write(t)

# (Amazon boxes on homepage and Blog page removed 6 Dec 2026 - AdSense fix)

# ---------- Infolinks REMOVED (6 Dec 2026): no second ad network while AdSense reviews the site ----------
_IL = re.compile(r'<script type="text/javascript">var infolinks_pid = \d+; var infolinks_wsid = \d+;</script><script type="text/javascript" src="https://resources.infolinks.com/js/infolinks_main.js"></script>\n?')
for f in glob.glob(os.path.join(OUT, '*.html')):
    t = open(f, encoding='utf-8').read()
    if 'infolinks' in t:
        open(f, 'w', encoding='utf-8').write(_IL.sub('', t))

# ---------- sitemap.xml: drop hidden posts ----------
_sm = os.path.join(OUT, 'sitemap.xml')
if os.path.exists(_sm) and not PREVIEW:
    t = open(_sm, encoding='utf-8').read()
    n2 = re.sub(r'\s*<url>\s*<loc>https://www\.siddharthkhobragade\.com/([^<]+)</loc>.*?</url>',
                lambda m: '' if is_hidden(m.group(1)) else m.group(0), t, flags=re.S)
    if n2 != t: open(_sm, 'w', encoding='utf-8').write(n2)

# ---------- "Watch on my YouTube channel" box on every post (videos from _src/videos.json) ----------
try:
    _V = json.load(open(os.path.join(SRC_DIR if 'SRC_DIR' in dir() else '_src', 'videos.json'), encoding='utf-8'))
except Exception:
    _V = json.load(open('_src/videos.json', encoding='utf-8'))
_longs = [v for v in _V['videos'] if len(v) < 3 or v[2] == 'long'] or _V['videos']
import hashlib as _hl
def yt_box(slug):
    n = int(_hl.md5(slug.encode()).hexdigest(), 16)
    picks = [_longs[(n + i) % len(_longs)] for i in range(2)] if len(_longs) > 1 else _longs
    cards = ''.join(
        f'<a class="x-yt__card" href="https://www.youtube.com/watch?v={v[0]}" target="_blank" rel="noopener">'
        f'<img src="https://i.ytimg.com/vi/{v[0]}/hqdefault.jpg" alt="" loading="lazy" width="480" height="360" />'
        f'<span>{html.escape(v[1])}</span></a>' for v in picks)
    return ('<aside class="x-yt" aria-label="Watch on YouTube"><h3>▶ Watch on my YouTube channel</h3>'
            f'<div class="x-yt__grid">{cards}</div>'
            f'<a class="x-yt__sub" href="{_V["channel"]}" target="_blank" rel="noopener">Subscribe on YouTube</a></aside>')
for f in glob.glob(os.path.join(OUT, '*.html')):
    t = open(f, encoding='utf-8').read()
    if 'BlogPosting' in t and 'x-yt"' not in t and ('<aside class="x-amz"' in t or '<!-- AUTHOR BOX -->' in t):
        slug = os.path.basename(f)[:-5]
        anchor = '<aside class="x-amz"' if '<aside class="x-amz"' in t else '<!-- AUTHOR BOX -->'
        t = t.replace(anchor, yt_box(slug) + anchor, 1)
        open(f, 'w', encoding='utf-8').write(t)

# ---------- dates shown as "4 Dec 2026" everywhere ----------
import datetime as _dt
def _fmt(m):
    try: d = _dt.date.fromisoformat(m.group(1)); return f'<time datetime="{m.group(1)}">{d.day} {d.strftime("%b %Y")}</time>'
    except Exception: return m.group(0)
for f in glob.glob(os.path.join(OUT, '*.html')):
    t = open(f, encoding='utf-8').read()
    n = re.sub(r'<time datetime="(\d{4}-\d{2}-\d{2})">\1</time>', _fmt, t)
    if n != t: open(f, 'w', encoding='utf-8').write(n)

# ---------- book.html: booking form -> WhatsApp (+ Google Form copy when entry IDs are set) ----------
GFORM_ID = '1FAIpQLScB7uqhOojEg-TU_Vm-mVajqX-kdC55XapOWyYiUv65_KsBYg'
GFORM_ENTRIES = {'name':'entry.1444231505','age':'entry.170492666','city':'entry.1663642908','phone':'entry.303652652','email':'entry.731478146','help':'entry.1027495914','more':'entry.1352951285','type':'entry.1560484377','lang':'entry.924294193','when':'entry.1599097246','gender':'entry.219243212','occ':'entry.2043961456','parent':'entry.1876752543','consent':'entry.736142704'}   # from the live form; {'name':'entry.123', ...} - fill from the form's "Get pre-filled link" to also save answers in Google Forms
_bk = open(os.path.join(OUT, 'blog.html'), encoding='utf-8').read()
_a = _bk.find('<main id="main">'); _b = _bk.find('</main>')
_opts = ['Stress / overthinking','Anxiety / worry','Exam fear / study focus','Sleep problems','Breaking a habit','Fears / phobias','Confidence / self-doubt','Emotions / relationships','Other']
_chk = ''.join(f'<label class="bk-chk"><input type="checkbox" name="help" value="{o}"> {o}</label>' for o in _opts)
_form = f'''<main id="main"><section class="x-section bk"><div class="x-wrap bk__wrap">
<div class="bk__intro"><p class="x-eyebrow">Free first session</p><h1>Book your free session</h1>
<p class="x-lede">Fill this short form. When you tap <b>Send on WhatsApp</b>, WhatsApp opens with your answers already typed, ready to send to Siddharth. You will get a reply on WhatsApp.</p>
<ul class="bk__points"><li>✓ First session free, no pressure to continue</li><li>✓ Online sessions, from anywhere</li><li>✓ Your details stay private</li></ul></div>
<form class="bk__form" id="bkForm" novalidate>
<label>Full name *<input name="name" required autocomplete="name"></label>
<div class="bk__row"><label>Age *<input name="age" required inputmode="numeric" maxlength="3"></label>
<label>Gender *<select name="gender" required><option value="">Choose…</option><option>Female</option><option>Male</option><option>Other</option><option>Prefer not to say</option></select></label></div>
<div class="bk__row"><label>Occupation *<input name="occ" required maxlength="80" placeholder="e.g. Student, Teacher, Business, Homemaker"></label>
<label>City / Country *<input name="city" required></label></div>
<fieldset class="bk-fu" id="bkMinor" hidden><legend>For under-18s: parent or guardian</legend><p class="bk-minor__t">Please ask your parent or guardian to fill this part.</p>
<label>Parent / guardian's name *<input name="parent" maxlength="80"></label>
<label class="bk-chk bk-agree"><input type="checkbox" name="parentok" value="yes"> <span>I am the parent / guardian, and I agree to my child having this session. *</span></label></fieldset>
<div class="bk__row"><label>Your WhatsApp number *<input name="phone" required inputmode="tel" placeholder="+91 98xxxxxxxx" autocomplete="tel"></label>
<label>Email *<input name="email" type="email" autocomplete="email" required></label></div>
<fieldset><legend>What would you like help with? *</legend><div class="bk__chks">{_chk}</div></fieldset><div id="bkFu"></div><p id="bkSafe" hidden>If you feel unsafe or in crisis, please call <b>Tele-MANAS 14416</b> (free, 24×7) right now.</p><style>.bk-fu{{border:1px solid #d7dde8;border-radius:12px;padding:12px 14px;margin:10px 0;background:#f7f9fc}}.bk-fu legend{{font-weight:700;padding:0 6px}}.bk-q{{margin:8px 0}}.bk-q p{{margin:6px 0;font-weight:600}}.bk-op{{display:inline-flex;align-items:center;gap:6px;margin:4px 6px 4px 0;padding:6px 10px;border:1px solid #cfd6e3;border-radius:20px;background:#fff;cursor:pointer;font-weight:400}}.bk-op:has(input:checked){{background:#0b2a55;color:#fff;border-color:#0b2a55}}.bk-fu textarea{{width:100%}}.bk__form .bk-op{{display:inline-flex;width:auto;flex-direction:row}}.bk__form .bk-op input{{width:auto;margin:0;padding:0;min-height:0}}.bk__form .bk-q{{display:block}}.x-wa,a.js-wa[href="book.html"]{{display:none!important}}#bkSafe{{background:#fff4d6;border-radius:10px;padding:10px;font-size:.95em}}</style>
<label>Tell me a little more (optional)<textarea name="more" rows="4"></textarea></label>
<div class="bk__row"><label>Session type *<select name="type" required><option value="">Choose…</option><option>Online (video call)</option><option>In person</option></select></label>
<label>Preferred language<select name="lang"><option value="">Any</option><option>English</option><option>Hindi</option><option>Marathi</option></select></label></div>
<label>Preferred day and time (optional)<input name="when" placeholder="e.g. Saturday evening"></label>
<label class="bk-chk bk-agree"><input type="checkbox" name="consent" value="Yes, I agree to share these details with Siddharth for my session"> <span>I agree to share these details with Siddharth for my session. *</span></label>
<p class="bk__err" id="bkErr" hidden>Please fill all fields marked * (age in numbers), tick the agreement box, and answer every question under the topics you chose.</p>
<button class="x-btn x-btn--wa x-btn--lg bk__btn" type="submit">Send on WhatsApp</button>
<p class="bk__note">This opens WhatsApp with your answers. Please tap <b>Send</b> there.</p>
</form></div></section></main>
<script>(function(){{var E={json.dumps(GFORM_ENTRIES)},F="{GFORM_ID}",f=document.getElementById('bkForm');
var C=[["How long has this been going on?",["Less than 1 month","1–6 months","6–12 months","1–3 years","More than 3 years"]],["How much does it affect your daily life?",["A little","Moderate","A lot","Very severe"]],["Have you tried any help before?",["No, this is my first time","Counselling / therapy","Medicine from a doctor","Yoga / meditation / self-help"]]];
var T={{"Stress / overthinking":[["What do you overthink about most?",["Work / job","Studies","Family","Relationship","Money","Health","Future","Almost everything"]],["When is it worst?",["Morning","During work / study","Night / bedtime","All day"]]],
"Anxiety / worry":[["How does it show up?",["Constant worry","Racing heart / breathless","Panic attacks","Body tension / stomach upset","Avoiding situations"]],["What usually triggers it?",["Meeting people","Health worries","Work / studies","Travel / going out","Not sure"]]],
"Exam fear / study focus":[["Who is this for?",["Myself","My child"]],["Which level?",["School (up to 10th)","11th / 12th","College","Competitive exam","Job / promotion exam"]],["What is the main problem?",["Fear before the exam","Mind goes blank in the exam","Can't focus while studying","Forget what I study","Keep postponing study"]]],
"Sleep problems":[["What is the main sleep problem?",["Can't fall asleep","Wake up in the night","Wake up too early","Bad dreams","Tired even after sleeping"]],["How many hours do you sleep?",["Less than 4","4–6 hours","6–8 hours","More than 8"]]],
"Breaking a habit":[["Which habit?",["Smoking","Alcohol","Tobacco / gutkha","Phone / social media","Overeating / sweets","Nail biting","Other habit"]],["Have you tried to quit before?",["Never","Once or twice","Many times"]]],
"Fears / phobias":[["Fear of what?",["Heights","Water","Flying / travel","Animals / insects","Public speaking","Closed spaces","Doctors / injections","Something else"]],["What happens when you face it?",["I avoid it completely","I panic","I feel nervous but manage"]]],
"Confidence / self-doubt":[["Where is your confidence lowest?",["Speaking / English","Interviews / work","Studies","Meeting new people","Looks / body","Making decisions"]],["What does your inner voice say most?",["I'm not good enough","People will judge me","I will fail","I can't decide"]]],
"Emotions / relationships":[["What is it mainly about?",["Anger","Sadness / low mood","Grief / loss","Breakup","Husband / wife","Family conflict","Loneliness"]],["Who else is involved?",["Only me","Partner","Parents / children","Friends / colleagues"]]],
"Other":[]}};
var box=document.getElementById('bkFu');
function age(){{var a=(f.elements.age.value||'').trim().replace(/[\\u0966-\\u096F]/g,function(c){{return c.charCodeAt(0)-2406}});return /^\\d+$/.test(a)&&+a>0&&+a<=120?+a:0}}
function minor(){{var a=age();return a>0&&a<18}}
function showMinor(){{document.getElementById('bkMinor').hidden=!minor()}}
f.elements.age.addEventListener('input',showMinor);showMinor();window.addEventListener('pageshow',showMinor);
function q(t,qi,qs){{var id='fu'+t.replace(/\\W/g,'')+qi;if(document.getElementById(id))return;var w=document.createElement('div');w.className='bk-q';w.id=id;w.innerHTML='<p>'+qs[0]+' *</p>'+qs[1].map(function(o){{return '<label class="bk-op"><input type="radio" name="'+id+'" value="'+o+'"> '+o+'</label>'}}).join('');w.addEventListener('change',function(){{var a=document.querySelectorAll('#'+id+'~.bk-q');var all=(T[t]||[]).concat(C);if(qi+1<all.length)q2(t,qi+1);if(qs[0].indexOf('affect')>-1){{var s=w.querySelector('input:checked').value=='Very severe';var n=document.getElementById('bkSafe');if(n)n.hidden=!s&&!document.querySelector('.bk-q input[value="Very severe"]:checked')}}}});document.getElementById('fs'+t.replace(/\\W/g,'')).appendChild(w)}}
function q2(t,i){{var all=(T[t]||[]).concat(C);q(t,i,all[i])}}
document.querySelectorAll('input[name=help]').forEach(function(cb){{cb.addEventListener('change',function(){{var t=cb.value,k='fs'+t.replace(/\\W/g,''),el=document.getElementById(k);if(!cb.checked){{if(el)el.remove();return}}el=document.createElement('fieldset');el.className='bk-fu';el.id=k;el.innerHTML='<legend>'+t+'</legend>'+(t=='Other'?'<label>Please describe your problem *<textarea name="otherdesc" rows="3"></textarea></label>':'');box.appendChild(el);q2(t,0)}})}});
function det(){{var out=[],ok=true;document.querySelectorAll('input[name=help]:checked').forEach(function(cb){{var t=cb.value,all=(T[t]||[]).concat(C),k=t.replace(/\\W/g,''),l=[t+':'];if(t=='Other'){{var od=(document.querySelector('[name=otherdesc]')||{{}}).value||'';if(!od.trim())ok=false;l.push('  Problem: '+od.trim())}}all.forEach(function(qs,i){{var c=document.querySelector('input[name=fu'+k+i+']:checked');if(!c)ok=false;else l.push('  '+qs[0]+' '+c.value)}});out.push(l.join('\\n'))}});return ok?out.join('\\n'):null}}
f.addEventListener('submit',function(e){{e.preventDefault();var d=new FormData(f),g=function(k){{return (d.get(k)||'').trim()}},h=d.getAll('help');var D=det();
if(!g('name')||!g('age')||!g('gender')||!g('occ')||!g('city')||!g('phone')||!g('email')||!h.length||D===null||!g('type')||!age()||!g('consent')||(minor()&&(!g('parent')||!g('parentok')))){{document.getElementById('bkErr').hidden=false;return}}
var m='*New free session booking*\\n\\nName: '+g('name')+'\\nAge: '+g('age')+'\\nGender: '+g('gender')+'\\nOccupation: '+g('occ')+(minor()?'\\nParent/guardian: '+g('parent')+' (agrees to the session)':'')+'\\nCity/Country: '+g('city')+'\\nWhatsApp: '+g('phone')+(g('email')?'\\nEmail: '+g('email'):'')+'\\nHelp with: '+h.join(', ')+'\\n\\n*Details*\\n'+D+'\\n'+(g('more')?'\\nMore: '+g('more'):'')+'\\nSession: '+g('type')+(g('lang')?'\\nLanguage: '+g('lang'):'')+(g('when')?'\\nPreferred time: '+g('when'):'')+'\\nConsent: '+g('consent')+'\\n\\n(Sent from siddharthkhobragade.com)';
try{{if(Object.keys(E).length){{var p=new URLSearchParams();Object.keys(E).forEach(function(k){{if(k==='help')h.forEach(function(v){{if(v==='Other'){{p.append(E[k],'__other_option__');p.append(E[k]+'.other_option_response','Other')}}else p.append(E[k],v)}});else if(k==='more')p.append(E[k],D+(g('more')?'\\n\\n'+g('more'):''));else if(k==='parent'){{if(minor())p.append(E[k],g(k)+' (parent / guardian agrees to the session)')}}else if(g(k))p.append(E[k],g(k))}});
fetch('https://docs.google.com/forms/d/e/'+F+'/formResponse',{{method:'POST',mode:'no-cors',body:p}})}}}}catch(x){{}}
setTimeout(function(){{location.href='https://wa.me/919152335588?text='+encodeURIComponent(m);}},700);}});}})();</script>'''
_page = _bk[:_a] + _form + _bk[_b+len('</main>'):]
_page = re.sub(r'<title>.*?</title>', '<title>Book a Free Session | Siddharth Khobragade</title>', _page, count=1, flags=re.S)
_page = re.sub(r'(<link rel="canonical" href=")[^"]*', r'\1https://www.siddharthkhobragade.com/book.html', _page, count=1)
_page = re.sub(r'(<meta name="description" content=")[^"]*', r'\1Book your free first session with Siddharth Khobragade, mind coach. Fill a short form and send it on WhatsApp.', _page, count=1)
# Browsers may keep a copy for 10 minutes (GitHub Pages). If that copy is old, load the new page once, unless the visitor has started the form.
_bv = hashlib.md5(_page.encode('utf-8')).hexdigest()[:10]
_fresh = """<script>(function(){var v="%s",k="bkv",f=document.getElementById("bkForm"),used=false;
["input","change"].forEach(function(e){f.addEventListener(e,function(){used=true})});
fetch(location.pathname,{cache:"reload"}).then(function(r){return r.ok?r.text():""}).then(function(t){var m=t.match(/var v="([0-9a-f]{10})",k="bkv"/);
if(!m||m[1]===v||used)return;try{if(sessionStorage.getItem(k)===m[1])return;sessionStorage.setItem(k,m[1])}catch(e){return}location.reload()}).catch(function(){})})();</script>""" % _bv
_page = _page.replace('</body>', _fresh + '</body>', 1)
open(os.path.join(OUT, 'book.html'), 'w', encoding='utf-8').write(_page)


# ---------- about.html (built from the blog page shell; facts only from existing site pages) ----------
_ab = open(os.path.join(OUT, 'blog.html'), encoding='utf-8').read()
_a = _ab.find('<main id="main">'); _b = _ab.find('</main>')
_about = """<main id="main"><section class="x-section"><div class="x-wrap x-prose" style="max-width:820px">
<p class="x-eyebrow">About me</p>
<h1>Hi, I'm Siddharth Khobragade</h1>
<p class="x-lede">I'm a mind coach, hypnotherapist, NLP trainer and author. For more than 24 years I've helped people of all ages, from young children to the elderly, deal with stress, anxiety, fear, unwanted habits and self-doubt.</p>
<figure class="x-subfig"><img src="therapy-session-hero.webp" alt="A hypnotherapy session in a calm room" loading="lazy" width="1200" height="675" /></figure>
<h2>What I do</h2>
<p>My work brings together hypnotherapy and NLP (Neuro-Linguistic Programming). Hypnotherapy helps change patterns at the subconscious level, where habits and fears actually live. NLP helps you notice how you think and react, and change it. I also teach self-hypnosis, simple breathing and relaxation tools, and smart study and memory techniques for students.</p>
<p>The problems people bring to me most often are overthinking, anxiety and worry, exam fear, sleep trouble, habits like smoking or too much screen time, fears and phobias, and low confidence. You can read more on <a href="who-i-help.html">who I help</a> and <a href="how-i-help.html">how I help</a>.</p>
<h2>Why I write this blog</h2>
<p>Most people never get to sit with a coach. So I write about the same things I talk about in sessions: how the mind works, why we get stuck, and small, practical steps that actually help. I keep it simple and warm, the way I would explain it to a friend sitting across from me.</p>
<p>The blog covers the mind and calm, study and memory, sleep, habits and the subconscious. My <a href="what-is-mind.html">What Is Mind?</a> series tells the story of the mind from the first cells to the human brain, and how hypnosis and NLP fit into it.</p>
<h2>My books</h2>
<p>I've written self-help workbooks and ebooks based on my sessions, including <em>The Nervous System Reset</em> (a 30-day self-hypnosis workbook), <em>21 Days to Reprogram Your Mind</em>, <em>The Manifestation Code</em>, <em>Older Than Language</em> (your survival brain, explained) and the <em>Smart Study</em> series for students. See them all on the <a href="books.html">books page</a>.</p>
<h2>On YouTube</h2>
<p>On my channel <em>Mind is Everything</em> I explain psychology and the mind in simple Hindi and Hinglish. <a href="videos.html">Watch the videos here</a>, or <a href="https://www.youtube.com/channel/UCk6VOlOoOu8FLUIPvDp2cVA" target="_blank" rel="noopener">subscribe on YouTube</a>.</p>
<h2>How this site works</h2>
<p>Articles on this site are for learning and general wellbeing. They are not medical advice. Hypnotherapy and NLP coaching support wellbeing and are not a substitute for medical or psychiatric care. If you are struggling with something serious, please see a doctor. Where I use stories in posts, they are composites of common experiences with names and details changed, and I say so in the post.</p>
<p>Sources are linked at the end of each article. If you spot a mistake, please <a href="contact.html">tell me</a> and I'll fix it.</p>
<h2>Let's talk</h2>
<p>Your first session is free, online, and there's no pressure to continue. <a href="book.html">Book your free session</a> or reach me through the <a href="contact.html">contact page</a>. You can also find me on <a href="https://www.instagram.com/mindiseverything.official/" target="_blank" rel="noopener">Instagram</a>, <a href="https://www.facebook.com/mindiseverything.official" target="_blank" rel="noopener">Facebook</a> and <a href="https://www.linkedin.com/in/mindiseverythingofficial" target="_blank" rel="noopener">LinkedIn</a>.</p>
<p><a class="x-btn x-btn--gold x-btn--lg" href="book.html">Book a free session</a></p>
</div></section></main>"""
_pg = _ab[:_a] + _about + _ab[_b+len('</main>'):]
_pg = re.sub(r'<title>.*?</title>', '<title>About Siddharth Khobragade | Mind Coach, Hypnotherapist, NLP Trainer</title>', _pg, count=1, flags=re.S)
_pg = re.sub(r'(<link rel="canonical" href=")[^"]*', r'\1https://www.siddharthkhobragade.com/about.html', _pg, count=1)
_pg = re.sub(r'(<meta name="description" content=")[^"]*', r'\1Siddharth Khobragade is a mind coach, hypnotherapist, NLP trainer and author with 24+ years of helping people with stress, anxiety, exam fear, sleep and habits.', _pg, count=1)
_pg = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\1About Siddharth Khobragade', _pg, count=1)
_pg = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\1Mind coach, hypnotherapist, NLP trainer and author with 24+ years of experience.', _pg, count=1)
_pg = re.sub(r'(<meta property="og:url" content=")[^"]*', r'\1https://www.siddharthkhobragade.com/about.html', _pg, count=1)
open(os.path.join(OUT, 'about.html'), 'w', encoding='utf-8').write(_pg)


# ---------- Topic hubs, author profile and editorial policy (28 Dec 2026) ----------
TOPIC_HUBS = {
 'stress-anxiety': ('Stress & Anxiety', 'stress anxiety worry panic calm fear tension'),
 'sleep': ('Sleep', 'sleep insomnia bedtime night rest fatigue'),
 'overthinking-habits': ('Overthinking & Habits', 'overthinking habit procrastination doomscrolling scrolling routine subconscious'),
 'study-focus': ('Study & Focus', 'study focus student exam memory learning concentration revision'),
 'confidence': ('Confidence', 'confidence self-doubt impostor perfectionism motivation mindset courage'),
 'relationships': ('Relationships', 'relationship loneliness parenting children family communication empathy')
}
def topic_for(p):
    hay = (p['href'] + ' ' + p['title'] + ' ' + ' '.join(p['cats'])).lower()
    for key, (_, words) in TOPIC_HUBS.items():
        if any(w in hay for w in words.split()):
            return key
    return 'overthinking-habits'
TOPIC_INTROS = {
 'stress-anxiety': "Stress is part of being human, but it can become exhausting when the mind keeps treating every demand as urgent. This hub brings together practical, research-informed articles on everyday stress, anxiety, worry and ways to settle yourself. You will find simple explanations of the body's stress response, small calming practices, and ideas for handling difficult moments without expecting yourself to feel calm all the time. The aim is not to diagnose or replace professional support. It is to help you understand what may be happening, notice your own patterns and choose one manageable next step. Start with the article that feels closest to your day. Try one suggestion gently, and give it time rather than judging yourself after one attempt. If distress is severe or persistent, speak with a qualified health professional. Use this page as a starting point, not a checklist you must finish. Read the article that speaks to your current question, note one idea worth testing, and return when you are ready to explore another angle. The goal is steady understanding and practical progress, one small step at a time.",
 'sleep': "Sleep affects how we feel, learn, remember and respond to everyday pressure. Yet a busy mind, irregular routines and late-night habits can make rest difficult. This hub gathers clear articles about sleep routines, bedtime overthinking, memory and the habits that support better rest. You will find practical ideas that can fit ordinary family and work schedules, not complicated routines that are hard to maintain. The suggestions here are for general education and wellbeing; they are not a diagnosis or treatment plan. Notice what affects your own sleep, make one small change at a time and seek medical advice if sleep problems are persistent, severe or affecting your daily life. Choose an article below and begin with the step that feels realistic tonight. You can return to the hub as your routine changes and explore another idea when you are ready. Small, repeatable adjustments are usually easier to learn from than trying to change every part of your evening at once.",
 'overthinking-habits': "Overthinking can make a small decision feel enormous and can keep unfinished worries running long after the day is over. Habits can also become automatic, especially when we are tired or under pressure. This hub explores the everyday patterns behind repetitive thinking, procrastination, digital distractions and routines that are difficult to change. The articles offer plain-language explanations and practical exercises to help you pause, notice triggers and choose a more useful response. You do not need to fix everything at once. Start by observing one repeated pattern without blaming yourself, then try a small adjustment for a few days. These ideas support learning and self-reflection; they do not replace professional care when distress is serious or persistent. Use this collection to explore one question at a time. Read slowly, keep the ideas that are useful, and test a small step in your real routine rather than expecting an instant change.",
 'study-focus': "Good study habits are not about sitting with a book for endless hours. They are about attention, understanding, retrieval practice, rest and a plan you can follow. This hub brings together articles on concentration, memory, study routines, exam pressure and learning strategies for students and lifelong learners. You will find practical methods such as breaking work into manageable blocks, testing what you remember and reviewing mistakes without losing confidence. Parents can also find ways to support students without adding unnecessary pressure. Choose one technique, try it in your next study session and notice what changes. The content is educational and does not promise a particular score or result. Different students need different routines, so adapt the suggestions to your subject, timetable and energy. Return to this page whenever you want another practical way to make learning more active and manageable.",
 'confidence': "Confidence is not the absence of fear or doubt. It often grows when we take small, meaningful actions even while feeling uncertain. This hub explores self-talk, motivation, perfectionism, impostor feelings, personal growth and the habits that help people trust their ability to learn. The articles combine simple explanations with practical reflection prompts and exercises. You do not have to become a different person overnight. Begin with one situation where you hold back, identify the smallest useful action and give yourself credit for following through. These resources are for education and personal reflection, not a substitute for professional help when emotional distress is affecting daily life. Confidence develops differently for different people. Use the articles as prompts to understand your own patterns and practise a response that feels honest and manageable, rather than comparing your progress with someone else's.",
 'relationships': "Relationships shape much of everyday life, from family conversations and parenting to friendship, loneliness and the way we respond when emotions run high. This hub offers accessible articles about communication, empathy and the habits that can make relationships feel more balanced. The aim is not to label people or offer one rule for every family. Instead, the articles invite you to notice patterns, listen carefully and try small changes in how you speak and respond. Every relationship has its own context, and safety matters. If a relationship involves abuse, threats or serious distress, seek appropriate professional or local support. Healthy communication takes practice, and one conversation rarely changes everything. Start with one situation where you can listen more carefully, express a need clearly or pause before reacting. Return to these articles as you learn what works in your own relationships."
}
HUB_INTRO_ENDING = ' These articles are written in plain language for everyday readers. They offer context and small ideas to try, not a single answer for everyone. Take what is useful, adapt it to your circumstances and seek qualified support when a concern is serious or persistent. You can browse the other hubs to find related perspectives and practical ideas.'
TOPIC_INTROS = {key: value + HUB_INTRO_ENDING for key, value in TOPIC_INTROS.items()}
_blog_shell = open(os.path.join(OUT, 'blog.html'), encoding='utf-8').read()
_main_a = _blog_shell.find('<main id="main">'); _main_b = _blog_shell.find('</main>', _main_a)
for key, (label, _) in TOPIC_HUBS.items():
    selected = [p for p in posts if topic_for(p) == key]
    cards_html = ''.join(card(p) for p in selected)
    main = '<main id="main"><section class="x-section"><div class="x-wrap"><div class="x-head x-hub-intro"><p class="x-eyebrow">Explore the topic</p><h1>' + label + '</h1><p class="x-lede">' + TOPIC_INTROS[key] + '</p></div><div class="x-grid x-grid--3">' + cards_html + '</div></div></section></main>'
    page = _blog_shell[:_main_a] + main + _blog_shell[_main_b+len('</main>'):]
    page = re.sub(r'<title>.*?</title>', label + ' | Mind &amp; Calm Articles', page, count=1, flags=re.S)
    page = re.sub(r'<meta name="description" content="[^"]*"', '<meta name="description" content="Explore practical, research-informed articles about ' + label.lower() + ', with clear explanations and simple steps from Siddharth Khobragade."', page, count=1)
    page = re.sub(r'<link rel="canonical" href="[^"]*"', '<link rel="canonical" href="https://www.siddharthkhobragade.com/' + key + '.html"', page, count=1)
    open(os.path.join(OUT, key + '.html'), 'w', encoding='utf-8').write(page)

_author_main = '''<main id="main"><section class="x-section"><div class="x-wrap x-prose" style="max-width:850px">
<p class="x-eyebrow">Author profile</p><h1>Siddharth Khobragade</h1>
<figure class="x-subfig"><img src="avatar.jpg" alt="Siddharth Khobragade author profile photograph" width="240" height="240" loading="lazy"></figure>
<p class="x-lede">I'm Siddharth Khobragade, a Mind Coach, hypnotherapist, NLP trainer and author. For more than 24 years, I've helped people understand their thoughts, habits and reactions.</p>
<p>You may be surprised to know that I also have a master's degree in engineering and a degree in law. To me, it all fits together. Engineering taught me to find out how something works before trying to fix it. Law taught me to hear the whole story before reaching a conclusion. I bring both to my work with the mind. First I listen. Then we look for the pattern behind the problem, and take one small step at a time.</p>
<p>I write the same way, in simple words you can use in everyday life.</p>
<h2>My story and approach</h2><p>Over the years, my work has brought me into conversations with people dealing with everyday stress, overthinking, self-doubt, unwanted habits and study pressure. Those conversations have shaped the way I teach: listen first, explain simply, and help a person identify one practical next step. I draw on hypnotherapy, NLP and simple self-reflection tools, while recognising that coaching is not a replacement for medical or mental-health care.</p>
<h2>Workshops and learning</h2><p>I create learning sessions and practical workshops on mindset, self-awareness, confidence, study habits, concentration and memory. The focus is on useful exercises people can practise, not big promises. For workshop information, use the <a href="contact.html">contact page</a>.</p>
<h2>Books and workbooks</h2><p>My books and workbooks explore calm, habits, the subconscious mind, manifestation and smart study. You can find the current catalogue on the <a href="books.html">books page</a>.</p>
<h2>Mind is Everything on YouTube</h2><p>On <a href="https://www.youtube.com/channel/UCk6VOlOoOu8FLUIPvDp2cVA" target="_blank" rel="noopener">Mind is Everything</a>, I explain psychology and the mind in simple Hindi and Hinglish. Visit the <a href="videos.html">video library</a> to watch the latest uploads.</p>
</div></section></main>'''
_policy_main = '''<main id="main"><section class="x-section"><div class="x-wrap x-prose" style="max-width:850px">
<p class="x-eyebrow">Editorial standards</p><h1>Editorial Policy</h1>
<p class="x-lede">This policy explains how articles on siddharthkhobragade.com are researched, written, sourced, checked and updated.</p>
<h2>Purpose and scope</h2><p>The site publishes accessible educational articles about the mind, habits, stress, sleep, confidence, relationships and learning. Articles are written to help readers understand a topic and consider practical next steps. They are not medical advice, diagnosis or treatment.</p>
<h2>Research and sources</h2><p>Writers begin with the specific question an article aims to answer. Factual claims are checked against reliable primary sources where possible, including peer-reviewed research, government health and education resources, universities and recognised professional organisations. Sources are listed at the end of each article so readers can explore the original material. Quotes, dates, figures and named claims should be verified before publication. If a claim cannot be supported, it is removed or clearly qualified.</p>
<h2>Writing and fact-checking</h2><p>Articles are written in plain language and edited for clarity, accuracy and usefulness. Research is compared across sources when a claim is important or disputed. Practical examples are illustrative and are not presented as identifiable client testimonials. The author's experience may inform explanations and exercises, but it does not replace research evidence.</p>
<h2>Images and credits</h2><p>Images are selected to fit the subject and are credited to the photographer or source where required. We aim to use appropriately licensed photographs and avoid misleading imagery.</p>
<h2>Updates and corrections</h2><p>Articles are reviewed when important evidence changes, a source is found to be inaccurate, or a reader reports a possible error. Updated dates are shown on revised posts. To report a correction, use the <a href="contact.html">contact page</a> and include the article URL and the detail that needs checking.</p>
<h2>Author and accountability</h2><p>Articles are written and published under the responsibility of <a href="author.html">Siddharth Khobragade</a>, hypnotherapist, NLP trainer and author. Learn more about his background on the <a href="about.html">About page</a>.</p>
<h2>Health and safety</h2><p>Content about stress, sleep or emotional wellbeing is general information. It does not replace advice from a qualified health professional. If you are in crisis, call Tele-MANAS at 14416 (free, 24x7) in India, or contact local emergency services.</p>
</div></section></main>'''
for slug, main, title, desc in [
 ('author', _author_main, 'Author | Siddharth Khobragade, Hypnotherapist and NLP Trainer', 'Read Siddharth Khobragade’s story, explore his workshops and books, and watch Mind is Everything on YouTube.'),
 ('editorial-policy', _policy_main, 'Editorial Policy | Siddharth Khobragade', 'Learn how Siddharth Khobragade’s articles are researched, sourced, fact-checked, credited and updated to support reader trust.')]:
    page = _blog_shell[:_main_a] + main + _blog_shell[_main_b+len('</main>'):]
    page = re.sub(r'<title>.*?</title>', title, page, count=1, flags=re.S)
    page = re.sub(r'<meta name="description" content="[^"]*"', '<meta name="description" content="' + desc + '"', page, count=1)
    page = re.sub(r'<link rel="canonical" href="[^"]*"', '<link rel="canonical" href="https://www.siddharthkhobragade.com/' + slug + '.html"', page, count=1)
    open(os.path.join(OUT, slug + '.html'), 'w', encoding='utf-8').write(page)
_sitemap = os.path.join(OUT, 'sitemap.xml')
if os.path.exists(_sitemap) and not PREVIEW:
    st = open(_sitemap, encoding='utf-8').read()
    for slug in list(TOPIC_HUBS) + ['author', 'editorial-policy']:
        url = 'https://www.siddharthkhobragade.com/' + slug + '.html'
        if url not in st:
            st = st.replace('</urlset>', '<url><loc>' + url + '</loc></url>\n</urlset>')
    open(_sitemap, 'w', encoding='utf-8').write(st)
