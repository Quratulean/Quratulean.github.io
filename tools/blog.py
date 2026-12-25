#!/usr/bin/env python3
"""Blog front-end for Islamic Parenting 101. Run after publish.py and pages.py, before site.py:
    python3 tools/publish.py && python3 tools/pages.py && python3 tools/blog.py && python3 tools/site.py

Builds from articles.json:
- index.html      blog home: featured post, latest posts, sidebar (author, free kit, Ramadan planner, book, topics)
- articles.html   "Blog": every post with search + topic filter
- topic-<name>.html  one page per topic (Islamic Parenting, Gentle Parenting, Salah & Quran, Ramadan)
- feed.xml        RSS feed (Pinterest can auto-pin new posts from it)
and adds the topic pages to sitemap.xml.
"""
import datetime, html, json, os, re
from email.utils import format_datetime
SIGNUP_FORM = '''<div class="ml-embedded" data-form="JjOyLM"></div>'''

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DOMAIN = open('CNAME').read().strip() if os.path.exists('CNAME') else 'quratulean.github.io'
BASE = f'https://{DOMAIN}'
REG = json.load(open('articles.json', encoding='utf-8'))  # newest first
TOPICS = [  # (pillar slug, name, file, blurb)
    ('islamic-parenting-guide', 'Islamic Parenting', 'topic-islamic-parenting.html', 'Raising children who love Allah: foundations, faith, du\'as and everyday habits from the Quran and Sunnah.'),
    ('gentle-parenting-in-islam', 'Gentle Parenting', 'topic-gentle-parenting.html', 'Discipline without yelling or shaming: calm, firm, Prophetic ways through tantrums, anger and hard days.'),
    ('teaching-salah-by-age', 'Salah & Quran', 'topic-salah-and-quran.html', 'Teaching prayer and Quran with love, from toddlers on the prayer mat to Fajr with teens.'),
    ('ramadan-with-kids', 'Ramadan', 'topic-ramadan.html', 'Making Ramadan joyful for children: traditions, first fasts and a calm family plan.'),
]
# Short, helpful introduction on each topic page: where to begin, by situation
TOPIC_INTRO = {
 'islamic-parenting-guide': 'New here? Read the guide below first. Then go to what you need today: <a href="phrases-every-child-needs-to-hear.html">kind words your child needs to hear</a>, <a href="daily-duas-for-kids.html">daily du\'as to learn together</a>, or <a href="raising-muslim-kids-in-the-west.html">raising Muslim kids in the West</a>. If you are running on empty, start with <a href="muslim-mom-burnout.html">Muslim mom burnout</a>.',
 'gentle-parenting-in-islam': 'Gentle does not mean letting everything go. It means staying kind while you hold the limit. Is today about <a href="toddler-tantrums-islamic-parenting.html">a tantrum</a>, <a href="sibling-rivalry-islamic-parenting.html">fighting siblings</a> or <a href="how-to-stop-yelling-at-your-kids.html">your own shouting</a>? Go straight there. For the bigger picture, begin with the guide below.',
 'teaching-salah-by-age': 'Start with your child\'s age, not with what other families are doing. The guide below shows what to teach and when. You can also print the free <a href="free-salah-tracker.html">30-day salah tracker</a>, get help with <a href="get-kids-up-for-fajr.html">waking kids for Fajr</a>, or learn what to do <a href="when-your-teen-stops-praying.html">when a teen stops praying</a>.',
 'ramadan-with-kids': 'Not sure where to begin? <b>Weeks before:</b> <a href="prepare-for-ramadan-with-kids.html">prepare your home and children</a> and start a <a href="ramadan-countdown-for-kids.html">countdown</a>. <b>During the month:</b> follow a <a href="ramadan-family-routine.html">simple family routine</a>, an easy <a href="ramadan-meal-plan-with-kids.html">meal plan</a> and a few <a href="ramadan-activities-for-muslim-kids.html">activities</a>. <b>First fasts:</b> read <a href="teach-kids-to-fast-ramadan.html">how to teach kids to fast</a>.',
}
TNAME = {t[0]: t[1] for t in TOPICS}
TFILE = {t[0]: t[2] for t in TOPICS}

# Extra categories (by age and need). A post can sit in several. Each gets a page
# like the topic pages, and appears in the Blog menu (tools/site.py MENU_BLOG).
CATS = json.load(open('tools/categories.json', encoding='utf-8'))
CAT_POSTS = {c['file']: [a for a in REG if a['slug'] in c['slugs']] for c in CATS}


def topic_of(a):
    return a.get('pillar') or a['slug']


def mins(a):
    s = open(f'{a["slug"]}.html', encoding='utf-8').read()
    m = re.search(r'(\d+) min read', s)
    return int(m.group(1)) if m else 5


def date_txt(a):
    d = datetime.date.fromisoformat(a['date'])
    return f'{d.strftime("%b")} {d.day}, {d.year}'


def shell():
    src = open('about.html', encoding='utf-8').read()
    head, rest = src.split('<main>', 1)
    _, foot = rest.split('</main>', 1)
    return head, foot


def page(fname, title, desc, body, on='articles.html'):
    head, foot = shell()
    if len(title) > 60:
        raise SystemExit(f'title too long ({len(title)}ch, max 60): {title}')
    t, d = html.escape(title), html.escape(desc)
    if len(d) > 165:
        raise SystemExit(f'description too long ({len(d)}ch, max 165): {desc}')
    head = re.sub(r'<title>.*?</title>', f'<title>{t}</title>', head, flags=re.S)
    head = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{d}">', head)
    head = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{t}">', head)
    head = re.sub(r'<meta property="og:description" content=".*?">', f'<meta property="og:description" content="{d}">', head)
    head = re.sub(r'<link rel="canonical" href=".*?">\n?', '', head)
    head = re.sub(r'<link rel="alternate" type="application/rss\+xml".*?>\n?', '', head)
    head = re.sub(r' class=on', '', head)
    head = head.replace(f'<a href="{on}">', f'<a href="{on}" class=on>', 1)
    url = BASE + '/' + ('' if fname == 'index.html' else fname)
    head = head.replace('</head>', f'<link rel="canonical" href="{url}">\n</head>', 1)
    open(fname, 'w', encoding='utf-8').write(head + '<main>' + body + '</main>' + foot)


def card(a, big=False, lvl=3):
    tp = topic_of(a)
    img = (f'<img src="{a["image"]}" alt="{html.escape(a["title"], quote=True)}" width="1200" height="800" loading="{"eager" if big else "lazy"}">'
           if a.get('image') else '<div class="ph">☾</div>')
    search = html.escape((a['title'] + ' ' + a['description']).lower())
    return (f'<a class="card{" featured" if big else ""}" href="{a["slug"]}.html" data-guide="{tp}" data-text="{search}">{img}<div>'
            f'<span class="chip">{html.escape(TNAME.get(tp, "Islamic Parenting"))}</span>'
            f'<h{lvl}>{html.escape(a["title"])}</h{lvl}><p>{html.escape(a["description"])}</p>'
            f'<span class="meta">{date_txt(a)} · {mins(a)} min read</span></div></a>')


def sidebar():
    topics = ''.join(f'<li><a href="{f}">{html.escape(n)}</a><span>{sum(1 for a in REG if topic_of(a) == s)}</span></li>' for s, n, f, _ in TOPICS)
    topics += ''.join(f'<li><a href="{c["file"]}">{html.escape(c["name"])}</a><span>{len(CAT_POSTS[c["file"]])}</span></li>' for c in CATS)
    popular = [a for a in REG if a.get('type') == 'pillar'][:4]
    pop = ''.join(f'<li><a href="{a["slug"]}.html">{html.escape(a["title"])}</a></li>' for a in popular)
    return f'''<aside class="side">
<div class="box author"><img src="img/tabasum.jpg" alt="A Muslim mother in hijab holding wildflowers at sunrise" width="110" height="110" loading="lazy"><b>Assalamu alaykum, I'm Tabasum</b>
<p>I write gentle, Sunnah-rooted help for Muslim parents — less yelling, more connection, and children whose good habits grow from a loving heart.</p><a href="about.html">More about me →</a></div>
<div class="box gift"><span class="chip">Free gift</span><b>Calm Parent Starter Kit</b><p>4 printable cards for calmer days: phrases, Sunnah calm-down steps, a bedtime routine and a planner.</p><a class="btn" href="free-starter-kit.html">Get it free</a></div>
<div class="box"><span class="chip">New</span><a href="ramadan-planner.html"><img src="img/shop/ramadan-planner.jpg" alt="Ramadan Family Planner" width="1200" height="800" loading="lazy"></a><b>Ramadan Family Planner &amp; Kids Pack</b><p>19 printable pages to plan a calm, joyful Ramadan.</p><a href="ramadan-planner.html">See inside →</a></div>
<div class="box"><b>Categories</b><ul class="topics">{topics}</ul></div>
<div class="box"><b>Start here</b><ul class="pop">{pop}</ul></div>
<div class="box book"><a href="book.html"><img src="img/cover.jpg" alt="Hearts Before Habits book cover" loading="lazy"></a><b>Hearts Before Habits</b><p>The complete guide: the 4 C's, scripts, du'as and a 30-day plan.</p><a href="book.html">About the book →</a></div>
<div class="box"><a class="btn pinbtn" href="https://www.pinterest.com/digitalallio428/" target="_blank" rel="noopener">Follow on Pinterest</a><p><a href="trending.html">See what Muslim parents are pinning now →</a></p></div>
</aside>'''


FILTERS = ('<div class="filters" role="group" aria-label="Filter posts by topic"><button class="on" data-f="all">All</button>'
           + ''.join(f'<button data-f="{s}">{html.escape(n)}</button>' for s, n, _, _ in TOPICS) + '</div>')

# ---------- home
HOME_SCHEMA = json.dumps({"@context": "https://schema.org", "@graph": [
    {"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/", "name": "Islamic Parenting 101",
     "description": "A gentle Islamic parenting blog for Muslim parents.", "publisher": {"@id": BASE + "/#org"},
     "potentialAction": {"@type": "SearchAction", "target": BASE + "/articles.html?q={search_term_string}", "query-input": "required name=search_term_string"}},
    {"@type": "Organization", "@id": BASE + "/#org", "name": "Islamic Parenting 101", "url": BASE + "/",
     "logo": BASE + "/img/icon-512.png", "sameAs": ["https://www.pinterest.com/digitalallio428/"],
     "founder": {"@type": "Person", "name": "Tabasum Majeed"}}]}, ensure_ascii=False)
feat, rest = REG[0], REG[1:]
def _tile(f, n, b, im, count):
    return (f'<a class="ctile" href="{f}"><img src="{im}" alt="{html.escape(n, quote=True)}" width="1200" height="800" loading="lazy">'
            f'<div><b>{html.escape(n)}</b><span>{html.escape(b)}</span><em>{count} posts →</em></div></a>')
_by = {a['slug']: a for a in REG}
topic_tiles = ''.join(_tile(f, n, b, _by.get(s_, {}).get('image', 'img/cover.jpg'), sum(1 for a in REG if topic_of(a) == s_)) for s_, n, f, b in TOPICS)
topic_tiles += ''.join(_tile(c['file'], c['name'], c['blurb'], _by.get(c['photo'], {}).get('image', 'img/cover.jpg'), len(CAT_POSTS[c['file']])) for c in CATS)
by = {a['slug']: a for a in REG}
guides = [by[s_] for s_, *_ in TOPICS if s_ in by]
def guide_card(a):
    return (f'<a class="gcard" href="{a["slug"]}.html"><img src="{a.get("image", "img/cover.jpg")}" alt="{html.escape(a["title"], quote=True)}" width="1200" height="800" loading="lazy">'
            f'<div><span class="chip">{html.escape(TNAME.get(a["slug"], "Guide"))} · Guide</span><b>{html.escape(a["title"])}</b>'
            f'<span class="meta">{mins(a)} min read</span></div></a>')
hero_imgs = [a.get('image') for a in guides[:3] if a.get('image')]
collage = ''.join(f'<img class="h{i}" src="{im}" alt="" width="1200" height="800">' for i, im in enumerate(hero_imgs))
PET = ''.join(f'<i style="left:{l}%;animation-delay:-{d}s;animation-duration:{t}s;--s:{sc}"></i>' for l, d, t, sc in [(6,0,14,1),(18,5,17,.7),(31,9,15,.9),(47,2,19,.6),(63,7,16,1.1),(78,11,18,.8),(90,4,15,.7)])
page('index.html', 'Islamic Parenting 101 — Gentle Parenting for Muslim Parents',
     'Gentle, practical Islamic parenting for Muslim parents: Quran and Sunnah help on salah, Ramadan, discipline without yelling and raising kids who love Allah.', f'''
<section class="hero home"><div class="flor" aria-hidden="true"></div><div class="petals" aria-hidden="true">{PET}</div>
<div class="wrap hg"><div><div class="kick">FOR MUSLIM PARENTS</div>
<h1>Raise children who love Allah — from the heart.</h1>
<p class="lead">Gentle, practical Islamic parenting from the Quran and Sunnah. Less yelling, more connection, and good habits that grow from a loving heart.</p>
<div class="btns"><a class="btn" href="free-starter-kit.html">Get the free starter kit</a><a class="btn ghost" href="#start">Start here</a></div>
<p style="margin:14px 0 0"><a href="ramadan-planner.html" style="display:inline-block;background:#F3D9CF;color:#3B2A22;border-radius:30px;padding:9px 18px;font-weight:700;text-decoration:none">New: Ramadan 2027 Planner, 19 printable pages, $7 &rarr;</a></p>
<p class="trust"><span>✓ Quran &amp; hadith with sources</span><span>✓ Real scripts for hard moments</span><span>✓ Free printables</span></p></div>
<div class="collage" aria-hidden="true">{collage}</div></div></section>

<section class="wrap hsec" id="start"><div class="kick c">START HERE</div><h2 class="c">Four gentle guides to begin with</h2>
<p class="c lead narrow">Each guide is a complete, step-by-step starting point. Pick the one closest to what your home needs right now.</p>
<div class="guides">{''.join(guide_card(a) for a in guides)}</div></section>

<section class="giftband"><div class="wrap gb"><div><span class="chip">Free gift</span><h2>The Calm Parent Starter Kit</h2>
<p>4 printable cards for gentler, calmer days: phrases every child needs to hear, 7 Sunnah steps before you raise your voice, a calm bedtime routine with du'as, and a simple weekly planner.</p>
<div class="signup" hidden>{SIGNUP_FORM}</div>
<p><a class="btn ghost" href="free-starter-kit.html">See what's inside the kit</a></p></div>
<img src="img/gifts/starter-kit.jpg" alt="The four cards of the free Calm Parent Starter Kit" width="1200" height="800" loading="lazy"></div></section>

<section class="wrap hsec"><div class="kick c">FROM THE BLOG</div><h2 class="c">Latest posts</h2>
<!--CARDS--><div class="cards">{''.join(card(a) for a in REG[:6])}</div><!--/CARDS-->
<p class="c"><a class="btn ghost" href="articles.html">See all {len(REG)} posts →</a></p></section>

<section class="wrap hsec"><div class="kick c">BROWSE</div><h2 class="c">Browse by category</h2><div class="ctiles">{topic_tiles}</div></section>

<section class="wrap hsec c4"><div class="kick c">THE APPROACH</div><h2 class="c">The 4 C's of heart-first parenting</h2>
<div class="grid4"><div class="t teal"><b>1. Connection</b><p>Build the bond first. Without it, every piece of advice feels like criticism.</p></div>
<div class="t green"><b>2. Character</b><p>Children copy what they see. You are their most beautiful example.</p></div>
<div class="t gold"><b>3. Consciousness</b><p>Introduce Allah with love, as a warm and present reality, not a threat.</p></div>
<div class="t brown"><b>4. Correction</b><p>Only then, discipline that nurtures (tarbiyah) and never humiliates.</p></div></div></section>

<section class="wrap hsec"><div class="kick c">MADE FOR YOUR FAMILY</div><h2 class="c">Planners &amp; books</h2>
<div class="shop2">
<a class="prod" href="ramadan-planner.html"><img src="img/shop/ramadan-planner.jpg" alt="Ramadan Family Planner and Kids Activity Pack" width="1200" height="800" loading="lazy"><div><span class="chip">Printable · $7</span><b>Ramadan Family Planner &amp; Kids Activity Pack</b><p>19 pages to plan a calm, joyful Ramadan: good-deeds calendar, fasting and salah trackers, du'as and kids' activities.</p><span class="more">See inside →</span></div></a>
<a class="prod" href="book.html"><div class="bookimg"><img src="img/cover.jpg" alt="Hearts Before Habits book cover" loading="lazy"></div><div><span class="chip">Book · Kindle on Amazon</span><b>Hearts Before Habits</b><p>The complete guide to the 4 C's, with scripts for hard moments, du'as for your children and a 30-day plan.</p><span class="more">About the book →</span></div></a>
</div></section>

<section class="wrap hsec"><div class="aboutrow"><img src="img/tabasum.jpg" alt="A Muslim mother in hijab holding wildflowers at sunrise" width="200" height="200" loading="lazy">
<div><div class="kick">ASSALAMU ALAYKUM</div><h2>I'm Tabasum, and I'm so glad you're here.</h2>
<p>I write for Muslim parents who love their children deeply and want to raise them close to Allah, without the yelling, guilt and power struggles. Everything here is rooted in the Quran and the example of the Prophet ﷺ, and written to be used tonight, not someday.</p>
<p><a href="about.html">Read my story →</a></p></div></div></section>

<section class="band c"><div class="wrap"><h2>Daily ideas on Pinterest</h2><p>Save gentle reminders, du'as and printables for your family.</p>
<a class="btn" href="https://www.pinterest.com/digitalallio428/" target="_blank" rel="noopener">Follow on Pinterest</a></div></section>
<script type="application/ld+json">{HOME_SCHEMA}</script>''', on='index.html')

# ---------- all posts
page('articles.html', 'Blog — Islamic Parenting 101', 'Every post on the Islamic Parenting 101 blog: gentle, Sunnah-rooted help for Muslim parents on salah, Quran, Ramadan, discipline and faith.', f'''
<section class="bloghead"><div class="wrap"><div class="kick">THE BLOG</div><h1>All posts</h1><p class="lead">Gentle, Sunnah-rooted help for everyday parenting moments.</p></div></section>
<div class="wrap blog"><div class="main">
<label class="search"><span class="sr">Search posts</span><input type="search" id="q" placeholder="Search posts — e.g. fajr, tantrums, Ramadan" autocomplete="off"></label>
{FILTERS}<p class="none" id="none" hidden>No posts match that yet. Try another word, or <a href="contact.html">ask me to write about it</a>.</p>
<!--CARDS--><div class="cards two">{''.join(card(a, lvl=2) for a in REG)}</div><!--/CARDS-->
</div>{sidebar()}</div>''')

# ---------- topic pages
for slug, name, fname, blurb in TOPICS:
    posts = [a for a in REG if topic_of(a) == slug]
    posts = [a for a in posts if a['slug'] == slug] + sorted([a for a in posts if a['slug'] != slug], key=lambda a: a['date'], reverse=True)
    page(fname, f'{name} — Islamic Parenting 101 Blog', f'{blurb} Posts for Muslim parents on {name.lower()}.', f'''
<section class="bloghead"><div class="wrap"><div class="kick">TOPIC</div><h1>{html.escape(name)}</h1><p class="lead">{html.escape(blurb)}</p></div></section>
<div class="wrap blog"><div class="main"><p>{TOPIC_INTRO[slug]}</p><h2 class="sec">Start with the guide</h2>{card(posts[0], big=True)}
<h2 class="sec">More on {html.escape(name.lower())}</h2><div class="cards two">{''.join(card(a) for a in posts[1:])}</div>
<p class="c"><a href="articles.html">← All posts</a></p></div>{sidebar()}</div>''')

# ---------- category pages
for c in CATS:
    posts = sorted(CAT_POSTS[c['file']], key=lambda a: a['date'], reverse=True)
    lead = [a for a in posts if a['slug'] == c['photo']] or posts[:1]
    rest_ = [a for a in posts if a is not lead[0]]
    page(c['file'], c['title'], c['desc'], f'''
<section class="bloghead"><div class="wrap"><div class="kick">CATEGORY</div><h1>{html.escape(c['name'])}</h1><p class="lead">{html.escape(c['blurb'])}</p></div></section>
<div class="wrap blog"><div class="main"><h2 class="sec">Start here</h2>{card(lead[0], big=True)}
<h2 class="sec">More for {html.escape(c['name'].lower())}</h2><div class="cards two">{''.join(card(a) for a in rest_)}</div>{('<h2 class="sec">Coming soon</h2><ul class="soon">' + ''.join(f'<li>{html.escape(x)}</li>' for x in c['soon']) + '</ul><p>Want them first? <a href="free-starter-kit.html">Join the free list</a> and they come to your inbox.</p>') if c.get('soon') else ''}
<p class="c"><a href="articles.html">← All posts</a></p></div>{sidebar()}</div>''')

# ---------- RSS
items = ''
for a in REG[:20]:
    d = datetime.datetime.fromisoformat(a['date'] + 'T08:00:00+00:00')
    img = f'{BASE}/{a["image"]}' if a.get('image') else f'{BASE}/img/cover.jpg'
    items += (f'<item><title>{html.escape(a["title"])}</title><link>{BASE}/{a["slug"]}.html</link><guid>{BASE}/{a["slug"]}.html</guid>'
              f'<pubDate>{format_datetime(d)}</pubDate><category>{html.escape(TNAME.get(topic_of(a), "Islamic Parenting"))}</category>'
              f'<description>{html.escape(a["description"])}</description><enclosure url="{img}" type="image/jpeg" length="0"/></item>\n')
rss = (f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
       f'<title>Islamic Parenting 101</title><link>{BASE}/</link><atom:link href="{BASE}/feed.xml" rel="self" type="application/rss+xml"/>'
       f'<description>Gentle Islamic parenting for Muslim parents, from the Quran and Sunnah.</description><language>en</language>\n{items}</channel></rss>\n')
open('feed.xml', 'w', encoding='utf-8').write(rss)

# ---------- sitemap
sm = open('sitemap.xml', encoding='utf-8').read()
lastmod = re.search(r'<lastmod>(.*?)</lastmod>', sm).group(1)
for f in [t[2] for t in TOPICS] + [c['file'] for c in CATS]:
    if f'/{f}</loc>' not in sm:
        sm = sm.replace('</urlset>', f'  <url><loc>{BASE}/{f}</loc><lastmod>{lastmod}</lastmod></url>\n</urlset>')
open('sitemap.xml', 'w', encoding='utf-8').write(sm)
print(f'blog built: home, all posts, {len(TOPICS)} topic pages, {len(CATS)} category pages, feed.xml ({len(REG)} posts)')
