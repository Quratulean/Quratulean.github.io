#!/usr/bin/env python3
"""Site-wide pass for Islamic Parenting 101. Run LAST, after publish.py and pages.py:
    python3 tools/publish.py && python3 tools/pages.py && python3 tools/site.py

- Builds privacy.html, disclaimer.html, terms.html, resources.html (Amazon affiliate) and 404.html.
- Gives every page the same footer (with legal links) and the same <!--SITEHEAD--> block,
  which switches on Google AdSense / Google Analytics only when their ids are set in tools/site.json.
- Writes ads.txt when AdSense is set, and adds the new pages to sitemap.xml.
"""
import glob, html, json, os, re, urllib.parse

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CFG = json.load(open('tools/site.json', encoding='utf-8'))
DOMAIN = open('CNAME').read().strip() if os.path.exists('CNAME') else 'quratulean.github.io'
BASE = f'https://{DOMAIN}'
PIN = 'https://www.pinterest.com/digitalallio428/'
FB = 'https://www.facebook.com/profile.php?id=61573040110829'
SVG_FB = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M22 12a10 10 0 1 0-11.6 9.9v-7H7.9V12h2.5V9.8c0-2.5 1.5-3.9 3.8-3.9 1.1 0 2.2.2 2.2.2v2.5h-1.3c-1.2 0-1.6.8-1.6 1.6V12h2.8l-.4 2.9h-2.3v7A10 10 0 0 0 22 12z"/></svg>'
SVG_PIN = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M12.017 0C5.396 0 .029 5.367.029 11.987c0 5.079 3.158 9.417 7.618 11.162-.105-.949-.199-2.403.041-3.439.219-.937 1.406-5.957 1.406-5.957s-.359-.72-.359-1.781c0-1.663.967-2.911 2.168-2.911 1.024 0 1.518.769 1.518 1.688 0 1.029-.653 2.567-.992 3.992-.285 1.193.6 2.165 1.775 2.165 2.128 0 3.768-2.245 3.768-5.487 0-2.861-2.063-4.869-5.008-4.869-3.41 0-5.409 2.562-5.409 5.199 0 1.033.394 2.143.889 2.741.099.12.112.225.085.345-.09.375-.293 1.199-.334 1.363-.053.225-.172.271-.401.165-1.495-.69-2.433-2.878-2.433-4.646 0-3.776 2.748-7.252 7.92-7.252 4.158 0 7.392 2.967 7.392 6.923 0 4.135-2.607 7.462-6.233 7.462-1.214 0-2.354-.629-2.758-1.379l-.749 2.848c-.269 1.045-1.004 2.352-1.498 3.146 1.123.345 2.306.535 3.55.535 6.607 0 11.985-5.365 11.985-11.987C23.97 5.39 18.592.026 11.985.026L12.017 0z"/></svg>'
SOC = (f'<a class="soc" href="{FB}" target="_blank" rel="noopener" aria-label="Islamic Parenting 101 on Facebook" title="Facebook">{SVG_FB}</a>'
       f'<a class="soc" href="{PIN}" target="_blank" rel="noopener" aria-label="Islamic Parenting 101 on Pinterest" title="Pinterest">{SVG_PIN}</a>')
UPDATED = 'November 24, 2026'

FOOTER = f'''<footer><div class="wrap">
<div class="fcols"><div class="fbrand"><div class="fl"><img src="img/logo-v2.jpg" alt="" width="64" height="64"><div><b>Islamic Parenting 101</b><br>Nurturing children's hearts before shaping their habits.</div></div>
<p class="sm">Gentle, Sunnah-rooted help for Muslim parents, by Tabasum Majeed.</p><span class="socrow">{SOC}</span></div>
<div><b class="fh">Read</b><a href="articles.html">All posts</a><a href="topic-islamic-parenting.html">Islamic Parenting</a><a href="topic-gentle-parenting.html">Gentle Parenting</a><a href="topic-salah-and-quran.html">Salah &amp; Quran</a><a href="topic-ramadan.html">Ramadan</a></div>
<div><b class="fh">Free resources</b><a href="free-starter-kit.html">Free Starter Kit</a><a href="kids.html">Kids Activities</a><a href="printables.html">Free Printables</a><a href="tracker.html">Salah Tracker App</a><a href="resources.html">Recommended</a></div>
<div><b class="fh">Shop &amp; more</b><a href="book.html">Hearts Before Habits</a><a href="ramadan-planner.html">Ramadan Planner</a><a href="goals-habit-kit.html">2027 Goals Kit</a><a href="about.html">About</a><a href="contact.html">Contact</a><a href="{FB}" target="_blank" rel="noopener">Facebook</a><a href="{PIN}" target="_blank" rel="noopener">Pinterest</a></div></div>
<p class="sm legal"><a href="privacy.html">Privacy Policy</a> · <a href="disclaimer.html">Disclaimer &amp; Affiliate Disclosure</a> · <a href="terms.html">Terms of Use</a> · <a href="refund-policy.html">Refund Policy</a></p>
<p class="sm">© 2026 Tabasum Majeed · Islamic Parenting 101. This site shares general educational and spiritual guidance; it is not a substitute for professional or scholarly advice. As an Amazon Associate I earn from qualifying purchases. Some images on this site are AI-generated, for illustration only.</p></div></footer>'''


def site_head():
    parts = []
    # Google Discover eligibility: allow large previews on any surface that asks
    parts.append('<meta name="robots" content="max-image-preview:large">')
    if CFG.get('google_verify'):
        parts.append(f'<meta name="google-site-verification" content="{CFG["google_verify"]}" />')
    if CFG.get('adsense_client'):
        c = CFG['adsense_client']
        parts.append(f'<meta name="google-adsense-account" content="{c}">\n'
                     f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={c}" crossorigin="anonymous"></script>')
    if CFG.get('ga4_id'):
        g = CFG['ga4_id']
        parts.append(f'<script async src="https://www.googletagmanager.com/gtag/js?id={g}"></script>\n'
                     f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{g}');</script>\n"
                     # sales tracking: outbound_click with link_type=book|shop so GA4 shows
                     # which pages produce Amazon/Payhip clicks (book-500-system, §2)
                     "<script>document.addEventListener('click',function(e){var t=e.target,"
                     "a=t&&t.closest?t.closest('a'):null;if(!a||!window.gtag)return;var u=a.href,n=null;"
                     "if(u.indexOf('amazon.')>-1&&(u.indexOf('/dp/')>-1||u.indexOf('/gp/product/')>-1))n='book';"
                     "else if(u.indexOf('payhip.com')>-1)n='shop';"
                     "if(n)gtag('event','outbound_click',{link_url:u,link_type:n});},true);</script>")
    parts.append(f'<link rel="alternate" type="application/rss+xml" title="Islamic Parenting 101" href="{BASE}/feed.xml">')
    return '<!--SITEHEAD-->' + '\n'.join(parts) + '<!--/SITEHEAD-->'


def shell():
    src = open('about.html', encoding='utf-8').read()
    head, rest = src.split('<main>', 1)
    _, foot = rest.split('</main>', 1)
    return head, foot


def page(fname, title, desc, body, noindex=False, on=None, og=None):
    head, foot = shell()
    if len(title) > 60:
        raise SystemExit(f'title too long ({len(title)}ch, max 60): {title}')
    t, d = html.escape(title), html.escape(desc)
    if len(d) > 165:
        raise SystemExit(f'description too long ({len(d)}ch, max 165): {desc}')
    full = f'{t} — Islamic Parenting 101'
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', head, flags=re.S)  # drop About-page schema copied from the shell
    head = re.sub(r'<title>.*?</title>', f'<title>{full if len(full) <= 60 else t}</title>', head, flags=re.S)
    head = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{d}">', head)
    head = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{t}">', head)
    head = re.sub(r'<meta property="og:description" content=".*?">', f'<meta property="og:description" content="{d}">', head)
    head = re.sub(r'<link rel="canonical" href=".*?">\n?', '', head)
    if og:
        head = re.sub(r'<meta property="og:image" content=".*?">', f'<meta property="og:image" content="{BASE}/{og}">', head)
    head = re.sub(r' class=on', '', head)
    if on:
        head = head.replace(f'<a href="{on}">', f'<a href="{on}" class=on>', 1)
    canon = f'<link rel="canonical" href="{BASE}/{fname}">\n' if not noindex else '<meta name="robots" content="noindex">\n'
    head = head.replace('</head>', canon + '</head>', 1)
    foot = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', foot, flags=re.S)  # About-page Person schema
    open(fname, 'w', encoding='utf-8').write(head + '<main>' + body + '</main>' + foot)


def amazon(query):
    """A search link sorted by Amazon's Best Sellers ranking, or a product link when given an ASIN ('dp:XXXX')."""
    tag = CFG.get('amazon_tag')
    if query.startswith('dp:'):
        return f'https://www.amazon.com/dp/{query[3:]}' + (f'?tag={tag}' if tag else '')
    q = {'k': query, 's': 'exact-aware-popularity-rank'}
    if tag:
        q['tag'] = tag
    return 'https://www.amazon.com/s?' + urllib.parse.urlencode(q)


# ---------- legal pages
page('privacy.html', 'Privacy Policy', 'How Islamic Parenting 101 collects, uses and protects your information: cookies, email sign-ups, analytics, ads, affiliate links and your choices.', f'''
<section class="wrap art"><div class="kick">LEGAL</div><h1>Privacy Policy</h1><p class="sm">Last updated: {UPDATED}</p>
<p>Islamic Parenting 101 ({html.escape(DOMAIN)}) is run by Tabasum Majeed. This policy explains what information is collected when you visit, and how it is used. If you have questions, please use the <a href="contact.html">contact page</a>.</p>
<h2>Information you give us</h2>
<ul><li><b>Email sign-up.</b> When you request the free Calm Parent Starter Kit, your name (optional) and email address are stored by our email provider, <b>MailerLite</b>, so we can send you the kit and occasional emails. Every email has an unsubscribe link.</li>
<li><b>Contact form.</b> Messages sent through the contact form are delivered by <b>Formspree</b> and used only to reply to you.</li>
<li><b>Purchases.</b> When you buy a printable, the order is handled by our shop provider (<b>Payhip</b>) and its payment processors (such as Stripe or PayPal). They receive your name, email and payment details to complete the order and deliver your download. We see your name, email and what you bought, never your full card details.</li></ul>
<h2>Information collected automatically</h2>
<p>Like most websites, our host and the services below may receive basic technical information (such as your IP address, browser type and the pages you visit) and may use cookies or similar technologies.</p>
<ul><li><b>Advertising (Google AdSense).</b> We may show ads served by Google. Google and its partners use cookies to serve ads based on your visits to this and other websites. You can opt out of personalised advertising at <a href="https://www.google.com/settings/ads" target="_blank" rel="noopener">Google Ads Settings</a> or <a href="https://www.aboutads.info/choices/" target="_blank" rel="noopener">aboutads.info</a>. Learn how Google uses data at <a href="https://policies.google.com/technologies/partner-sites" target="_blank" rel="noopener">policies.google.com/technologies/partner-sites</a>.</li>
<li><b>Analytics.</b> We may use Google Analytics to understand which articles are helpful. It collects anonymous usage statistics using cookies.</li>
<li><b>Affiliate links.</b> Some links go to Amazon. If you click one, Amazon may set a cookie to credit the referral. See our <a href="disclaimer.html">Disclaimer &amp; Affiliate Disclosure</a>.</li>
<li><b>Embedded services.</b> Pages load fonts from Google Fonts and may include Pinterest "Save" buttons and MailerLite forms, which may receive your IP address.</li>
<li><b>On your device.</b> The site remembers on your own browser if you closed the free-gift box, so it does not show again. This stays on your device and is not sent to us.</li></ul>
<h2>How we use information</h2><p>To send the emails you asked for, reply to messages, improve the site, and keep it free through ads and affiliate links. We never sell your personal information.</p>
<h2>Your choices and rights</h2><p>You can unsubscribe from emails at any time, block or delete cookies in your browser, and ask us to access, correct or delete your personal information by writing through the <a href="contact.html">contact page</a>. Depending on where you live (for example the EU/UK under GDPR, or California under CCPA/CPRA), you may have additional rights, which we will honour.</p>
<h2>Children</h2><p>This website is written for parents. It is not directed at children under 13, and we do not knowingly collect personal information from children.</p>
<h2>Changes</h2><p>We may update this policy; the date at the top shows the latest version.</p></section>''')

page('disclaimer.html', 'Disclaimer & Affiliate Disclosure', 'General guidance disclaimer and Amazon affiliate disclosure for Islamic Parenting 101 — how we handle ads, links and religious guidance.', f'''
<section class="wrap art"><div class="kick">LEGAL</div><h1>Disclaimer &amp; Affiliate Disclosure</h1><p class="sm">Last updated: {UPDATED}</p>
<h2>General and religious guidance</h2><p>Articles on this site share general educational and spiritual guidance for parents. They are not medical, psychological or legal advice, and they are not religious rulings (fatwa). For questions of fiqh, please ask a qualified scholar; for health, development or safety concerns, please speak to a qualified professional. Quran and hadith are quoted with their sources so you can check them.</p>
<h2>Affiliate disclosure</h2><p>Islamic Parenting 101 is a participant in the <b>Amazon Services LLC Associates Program</b>, an affiliate advertising program designed to provide a means for sites to earn advertising fees by advertising and linking to Amazon.com. <b>As an Amazon Associate I earn from qualifying purchases.</b> This costs you nothing extra. I only recommend things I believe are genuinely useful for Muslim families.</p>
<h2>Advertising</h2><p>This site may show ads from Google AdSense. Ads are chosen by Google, not by us, and showing an ad is not an endorsement.</p>
<h2>Our own products</h2><p>Links to <i>Hearts Before Habits</i> and the printables we sell (such as the Ramadan Family Planner) are our own products. Purchases are handled by our shop provider; see the <a href="refund-policy.html">Refund Policy</a>.</p>
<h2>No guaranteed results</h2><p>Every child and family is different. We share what has helped many families, but we cannot promise any particular result from following an article, printable or the book.</p></section>''')

page('terms.html', 'Terms of Use', 'Terms of use for the Islamic Parenting 101 website, articles and free printables: personal use, copyright, affiliate links and our limits of liability.', f'''
<section class="wrap art"><div class="kick">LEGAL</div><h1>Terms of Use</h1><p class="sm">Last updated: {UPDATED}</p>
<p>By using this website you agree to these terms.</p>
<h2>Content</h2><p>All articles, images and printables are © Tabasum Majeed / Islamic Parenting 101 unless stated otherwise. You are welcome to share links and to pin our images to Pinterest. Please do not copy full articles or resell printables.</p>
<h2>Paid printables</h2><p>When you buy a printable you get a personal licence to print it as many times as you need for your own family, or for one classroom or masjid class. You may not resell it, share the file, or upload it anywhere else. Purchases are covered by our <a href="refund-policy.html">Refund Policy</a>.</p>
<h2>Free printables</h2><p>Free printables are for personal, family, classroom and masjid-school use. They may not be sold, redistributed as files, or uploaded to other websites.</p>
<h2>No guarantees</h2><p>We work hard to be accurate, but content is provided "as is" without warranties. See the <a href="disclaimer.html">Disclaimer</a>.</p>
<h2>Links to other sites</h2><p>We are not responsible for the content or privacy practices of other websites we link to.</p>
<h2>Contact</h2><p>Questions about these terms: please use the <a href="contact.html">contact page</a>.</p></section>''')

# ---------- recommended resources (Amazon affiliate)
GROUPS = [
    ('For little hearts (ages 2–6)', [
        ('Golden Domes and Silver Lanterns', 'Board book by Hena Khan: a red prayer rug, a blue hijab — the colours of a Muslim home. One of the most-loved Muslim picture books on Amazon.', 'dp:1797212532'),
        ('My First Quran Storybook', '42 short Quran stories, each with one simple lesson. A long-time favourite for bedtime.', 'dp:8178985543'),
        ('Kids prayer mat', 'A child-sized prayer mat so they can "pray with mama".', 'kids prayer mat islamic'),
    ]),
    ('For growing Muslims (ages 6–12)', [
        ('101 Quran Stories and Dua', 'A story and a du\'a on every page — one of the best-selling Islamic children\'s books on Amazon, with 1,000+ reviews.', 'dp:9351790126'),
        ('Salah learning tools', 'Wudu and salah step cards, posters and talking prayer mats.', 'salah learning cards for kids'),
        ('Islamic board games', 'Family games night with an Islamic twist.', 'islamic board game for kids'),
    ]),
    ('Ramadan & Eid with kids', [
        ('Night of the Moon', 'Hena Khan\'s picture book about Ramadan, Chaand Raat and Eid through a 7-year-old\'s eyes.', 'dp:1452168962'),
        ('Momin Explorers Ramadan Activity Book', '70+ pages of crafts, puzzles and an ibadah tracker for ages 6–10.', 'dp:199906710X'),
        ('KYMY felt Ramadan countdown calendar', 'Kids move a star each day. It is soft felt with 30 reusable stars, so it comes out again every year.', 'dp:B09PRPXMMZ'),
        ('OLEEK Ramadan lantern lights (2 × 8 in)', 'Battery LED lanterns, safe for a child\'s room, that make the home glow all month. Batteries not included.', 'dp:B0DKP1W3Q7'),
    ]),
    ('For you, mama', [
        ('Positive Parenting in the Muslim Home', 'Noha Alshugairi and Munira Lekovic Ezzeldine\'s classic: 49 gentle tools rooted in Islamic values. The perfect next read after Hearts Before Habits.', 'dp:0974295051'),
        ("Du'a journal", 'A journal to write your du\'as for your children.', 'islamic dua journal'),
    ]),
]
NO_BADGE = {'dp:B09PRPXMMZ', 'dp:B0DKP1W3Q7'}
cards = ''
for title, items in GROUPS:
    cards += f'<h2>{html.escape(title)}</h2>'
    if title == 'For you, mama':
        cards += '<p>Not sure which one to read first? See our guide to the <a href="best-islamic-parenting-books.html">best Islamic parenting books</a>, matched to what you need.</p>'
    cards += '<div class="recs">'
    for name, why, q in items:
        if q.startswith('dp:'):
            # badge only the books checked as best sellers; newer product picks get no badge
            badge = '' if q in NO_BADGE else '<i class="bs">Best seller</i>'
            cta = 'See it on Amazon →'
        else:
            badge, cta = '', 'See the best sellers on Amazon →'
        cards += (f'<a class="rec" href="{html.escape(amazon(q))}" target="_blank" rel="sponsored noopener">'
                  f'{badge}<b>{html.escape(name)}</b><span>{html.escape(why)}</span><em>{cta}</em></a>')
    cards += '</div>'
page('resources.html', 'Free Gifts & Recommended Islamic Resources for Muslim Kids',
     'Free Calm Parent Starter Kit and printables, plus hand-picked Islamic books, Ramadan activities, prayer mats and learning tools for Muslim children of every age.', f'''
<section class="wrap art"><div class="kick">RESOURCES</div><h1>Free Gifts &amp; Recommended Resources</h1>
<p class="lead">Start with the free stuff — it's genuinely free, forever. Then, if you want more, the picks below are grouped by age — specific best-selling books, a few hand-picked Ramadan favourites, and Amazon's current best sellers for things like prayer mats. <b>If you only get one thing: a cozy book at bedtime does more than a shelf full of unread ones</b> — start there.</p>
<p class="sm"><i>As an Amazon Associate I earn from qualifying purchases, at no extra cost to you. <a href="disclaimer.html">Read the full affiliate disclosure</a>.</i></p>

<h2>Free first — no cost, no strings</h2>
<div class="gifts">
  <a class="gift" href="free-starter-kit.html"><img src="img/gifts/starter-kit.jpg" alt="The four cards of the free Calm Parent Starter Kit" width="1200" height="800" loading="lazy"><div><span class="chip">Free gift</span><b>The Calm Parent Starter Kit</b><span>4 printable cards for gentler days: 10 phrases every child needs to hear, 7 Sunnah steps before you raise your voice, a calm bedtime routine and a one-step planner.</span><em>Get the free gift →</em></div></a>
  <a class="gift" href="tracker.html"><img src="img/gifts/salah-tracker-app.jpg" alt="The interactive 30-day Salah Tracker on a phone" width="1200" height="800" loading="lazy"><div><span class="chip">Free app</span><b>30-Day Salah Tracker</b><span>Tap a box on your phone after each day your family prays together. Saves your streak on your device, works offline, no sign-up.</span><em>Open the tracker →</em></div></a>
  <a class="gift" href="free-salah-tracker.html"><img src="img/gifts/salah-tracker.jpg" alt="The printable 30-day Salah Tracker" width="1200" height="800" loading="lazy"><div><span class="chip">Free PDF</span><b>Salah Tracker (printable)</b><span>Colour a box for every prayer, Fajr to Isha — a gentle, visual way to build the habit.</span><em>Get it free →</em></div></a>
  <a class="gift" href="free-good-deeds-checklist.html"><img src="img/gifts/good-deeds-checklist.jpg" alt="The printable Daily Good Deeds checklist" width="1200" height="800" loading="lazy"><div><span class="chip">Free PDF</span><b>Daily Good Deeds Checklist</b><span>Seven small, beautiful deeds for kids to tick off every day of the week.</span><em>Get it free →</em></div></a>
</div>

<h2>Recommended by age</h2>
{cards}
<div class="cta"><img src="img/cover.jpg" alt="Hearts Before Habits book cover"><div><b>And for you: Hearts Before Habits</b><p>A gentle Islamic parenting guide with scripts, du'as and a 30-day plan.</p><a class="btn" href="book.html">See the book</a></div></div></section>''', on=None)



import sys as _sys
_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from printable_extras import EXTRAS
EXTRAS_HTML = ('<h2 id="extras" style="margin-top:44px">Supplies that make these printables easier</h2>'
               '<p class="sm">A few things moms find handy. These are Amazon links: as an Amazon Associate I earn from qualifying purchases, at no extra cost to you.</p>')
for _slug, (_name, _items) in EXTRAS.items():
    EXTRAS_HTML += f'<h3 id="extras-{_slug}">For the {html.escape(_name)}</h3><div class="recs">'
    for _n, _w, _q in _items:
        _cta = 'See it on Amazon →' if _q.startswith('dp:') else 'See the best sellers on Amazon →'
        EXTRAS_HTML += (f'<a class="rec" href="{html.escape(amazon(_q))}" target="_blank" rel="sponsored noopener">'
                        f'<b>{html.escape(_n)}</b><span>{html.escape(_w)}</span><em>{_cta}</em></a>')
    EXTRAS_HTML += '</div>'
EXTRAS_HTML += ('<div class="box book" style="margin-top:30px;text-align:center"><img src="img/cover.jpg" alt="Hearts Before Habits book cover" width="150">'
                '<h2>Hearts Before Habits</h2><p>The gentle Islamic parenting guide for Muslim parents. Heart first. Habit second.</p>'
                '<p><a class="btn" href="book.html">Kindle $4.99 · Paperback $14.99</a></p></div>')

page('printables.html', 'Free Islamic Printables for Muslim Kids',
     'Free printable Salah tracker, good-deeds checklist, lunchbox planner, one-page dad guide and craft templates, plus an offline 30-day Salah tracker app.', '''
<section class="bloghead"><div class="wrap"><div class="kick">FREE RESOURCES</div><h1>Free Printables</h1>
<p class="lead">Use them on screen or print at home, free for personal and family use. Some download straight away; for the others, just tell me where to send them.</p></div></section>
<section class="wrap hsec" style="padding-top:34px"><div class="gifts three">
<a class="gift" href="tracker.html"><img src="img/gifts/salah-tracker-app.jpg" alt="The interactive 30-day Salah Tracker on a phone" width="1200" height="800"><div><span class="chip">Free app · works offline</span><b>30-Day Salah Tracker, interactive</b><span>Tap a box on your phone after each day. Saves your streak on your device, works offline, no sign-up.</span><em>Open the tracker →</em></div></a>
<a class="gift" href="free-salah-tracker.html"><img src="img/gifts/salah-tracker.jpg" alt="The printable 30-day Salah Tracker" width="1200" height="800"><div><span class="chip">Free PDF · A4 / Letter</span><b>30-Day Salah Tracker</b><span>Colour a box for every prayer, Fajr to Isha. A gentle, visual way to build the habit.</span><em>Get it free →</em></div></a>
<a class="gift" href="free-good-deeds-checklist.html"><img src="img/gifts/good-deeds-checklist.jpg" alt="The printable Daily Good Deeds checklist" width="1200" height="800"><div><span class="chip">Free PDF · A4 / Letter</span><b>Daily Good Deeds Checklist</b><span>Seven small, beautiful deeds for kids to tick off every day.</span><em>Get it free →</em></div></a>
<a class="gift" href="free-lunchbox-planner.html"><img src="img/gifts/lunchbox-planner.jpg" alt="Printable weekly lunchbox planner and a page of 40 halal lunchbox ideas" width="1200" height="800"><div><span class="chip">Free PDF · 2 pages</span><b>Lunchbox Planner</b><span>Plan a week of school lunches in five minutes, plus 40 halal lunchbox ideas for the fridge.</span><em>Get it free →</em></div></a>
<a class="gift" href="printables/muslim-dad-guide.pdf" download><img src="img/gifts/muslim-dad-guide.jpg" alt="One-page guide with 7 habits of a gentle Muslim dad and the words to say" width="1200" height="800"><div><span class="chip">Free PDF · 1 page</span><b>The One-Page Dad Guide</b><span>Seven Sunnah habits with the exact words to say. Made to send to your husband.</span><em>Download PDF ↓</em></div></a>
<a class="gift" href="printables/ramadan-craft-templates.pdf" download><img src="img/gifts/ramadan-craft-templates.jpg" alt="Printable Ramadan craft templates: moon-phase plate, Eid card and star cut-outs" width="1200" height="800"><div><span class="chip">Free PDF · 3 pages</span><b>Ramadan Craft Templates</b><span>A moon-phase plate, a colour-in Eid card and stars and crescents to cut out.</span><em>Download PDF ↓</em></div></a>
<a class="gift" href="printables/ramadan-grocery-list.pdf" download><img src="img/gifts/ramadan-grocery-list.jpg" alt="The printable Ramadan grocery list and weekly grocery list" width="1200" height="800"><div><span class="chip">Free PDF · 2 pages</span><b>Ramadan Grocery List</b><span>A stock-up list for easy suhoor and iftar, plus a weekly list to print each week of Ramadan.</span><em>Download PDF ↓</em></div></a>
</div>
'''+EXTRAS_HTML+'''
<div class="giftband in"><div class="gb"><div><span class="chip">Free gift</span><h2>Want more? The Calm Parent Starter Kit</h2>
<p>4 printable cards for calmer days: phrases every child needs to hear, 7 Sunnah steps before you raise your voice, a bedtime routine with du'as and a one-step planner.</p>
<p><a class="btn" href="free-starter-kit.html">Get the free kit</a></p></div>
<img src="img/gifts/starter-kit.jpg" alt="The four cards of the free Calm Parent Starter Kit" width="1200" height="800" loading="lazy"></div></div></section>''', og='img/gifts/salah-tracker.jpg')

page('trending.html', 'Trending on Pinterest: Muslim Mom & Ramadan Ideas',
     'What parents are searching and pinning on Pinterest right now, from vision boards to screen-free play and Ramadan planners, with our guides for each.', """
<section class="wrap art"><div class="kick">TRENDING</div><h1>Trending on Pinterest for Muslim Parents</h1>
<p class="lead">What parents are searching for right now, and the guides we wrote for each idea. Updated 8 December 2026 from Pinterest's public ideas pages and its 2026 Parenting Trend Report.</p>
<h2>Parenting trends</h2>
<div class="recs">
<a class="rec" href="screen-free-activities-for-muslim-kids.html"><b>Screen-free activities</b><span>Searches up 200% year on year (Pinterest Parenting Trend Report 2026).</span><em>Read our guide &rarr;</em></a>
<a class="rec" href="muslim-mom-burnout.html"><b>Slow motherhood</b><span>Up 310%. Rest, pacing and gentler days, the heart of Heart first. Habit second.</span><em>Read our guide &rarr;</em></a>
<a class="rec" href="how-to-discipline-a-child-in-islam.html"><b>Positive discipline</b><span>Up 295%. Our Sunnah-based way to correct without shouting or shaming.</span><em>Read our guide &rarr;</em></a>
<a class="rec" href="ramadan-vision-board.html"><b>Vision boards</b><span>Family vision boards are rising fast (up 545% for family trips). Here is a Ramadan one.</span><em>Read our guide &rarr;</em></a>
</div>
<h2>Ramadan trends</h2>
<div class="recs">
<a class="rec" href="ramadan-planner-for-kids.html"><b>Planners and trackers</b><span>Ramadan planner, prayer tracker and countdown searches lead the Ramadan boards.</span><em>Read our guide &rarr;</em></a>
<a class="rec" href="ramadan-countdown-for-kids.html"><b>Ramadan countdown</b><span>Date and countdown ideas for the weeks before Ramadan.</span><em>Read our guide &rarr;</em></a>
<a class="rec" href="ramadan-decoration-ideas-for-kids.html"><b>Lanterns and string lights</b><span>Simple decor your children can make and hang.</span><em>Read our guide &rarr;</em></a>
<a class="rec" href="easy-ramadan-recipes-for-families.html"><b>Easy Ramadan recipes</b><span>Quick suhoor and iftar ideas for busy mothers.</span><em>Read our guide &rarr;</em></a>
</div>
<p class="sm"><i>Pinterest does not publish exact search volumes, so the figures above are the percentages Pinterest itself reports. We refresh this page as new reports come out.</i></p>
<div class="cta"><img src="img/cover.jpg" alt="Hearts Before Habits book cover"><div><b>Follow us on Pinterest</b><p>New pins every day from these trends.</p><a class="btn" href="https://www.pinterest.com/digitalallio428/" target="_blank" rel="noopener">Follow on Pinterest</a> <a class="btn ghost" href="ramadan-planner.html">Ramadan Planner</a></div></div>
</section>""")

page('refund-policy.html', 'Refund Policy', 'Refund policy for printables and digital products bought from Islamic Parenting 101 — what to do if a purchase is not right for your family.', f'''
<section class="wrap art"><div class="kick">LEGAL</div><h1>Refund Policy</h1><p class="sm">Last updated: {UPDATED}</p>
<p>Our printables are digital downloads, delivered by email and as an instant download link right after you pay.</p>
<h2>If something is wrong</h2><p>If a file will not open, prints badly, or is not what the product page described, write to us through the <a href="contact.html">contact page</a> within <b>14 days</b> of buying, with your order email. We will fix it or send a new file, and if we cannot, we will give you a full refund.</p>
<h2>If you are not happy</h2><p>Because a download cannot be returned, we do not normally refund simply for a change of mind. But we would rather have a happy customer than keep your money: if you are genuinely disappointed, tell us within 14 days and we will look at it kindly.</p>
<h2>How refunds are paid</h2><p>Refunds go back to the original payment method through our shop provider. It can take 5–10 working days for your bank or PayPal to show it.</p>
<h2>Your legal rights</h2><p>This policy does not take away any rights you have under the consumer law of your country.</p></section>''')

SHOP = CFG.get('shop_url', '')
buy = (f'<a class="btn buy" href="{html.escape(SHOP)}" target="_blank" rel="noopener" onclick="window.gtag&&gtag(\'event\',\'begin_checkout\',{{currency:\'USD\',value:7,items:[{{item_name:\'Ramadan Planner\'}}]}})">Get the pack — $7 &rarr;</a>' if SHOP else
       '<a class="btn" href="free-starter-kit.html">Launching soon — join the list to hear first</a>')
INSIDE = [('Family intentions & pre-Ramadan checklist', 'Start calm, two weeks before the first suhoor.'),
          ('Family routine & suhoor/iftar planner', 'A simple rhythm for your days, with little-helper jobs for kids.'),
          ('30 Days of Good Deeds', 'One small deed a day for the whole family to colour in.'),
          ('My Fasting Stars & Ramadan Salah tracker', 'Gentle, by-age practice for children — no shaming.'),
          ('Family Quran tracker & sadaqah jar', 'Colour a juz, colour a coin, decide together where it goes on Eid.'),
          ("3 Ramadan du'as with Arabic, transliteration & sources", 'Including the du\'a for breaking the fast and for Laylat al-Qadr.'),
          ('Last ten nights planner', 'A small, special plan for each night.'),
          ('Kids pages', 'Word search with answers, colouring page, My Ramadan journal and a Ramadan Star award.')]
page('ramadan-planner.html', 'Ramadan Family Planner & Kids Activity Pack (Printable)',
     'A 19-page printable Ramadan planner for Muslim parents: good-deeds calendar, fasting and salah trackers, Quran tracker, du\'as and kids activities.', f'''
<section class="wrap art" style="max-width:1000px"><div class="kick">RAMADAN 2027 · PRINTABLE PACK</div>
<h1>Our Family Ramadan Planner &amp; Kids Activity Pack</h1>
<p class="lead">19 gentle, printable pages to plan a calm Ramadan — and help your children <b>love</b> the blessed month, not just get through it.</p>
<p class="btns">{buy}</p>
<p class="meta" style="text-align:center;margin:-6px 0 18px"><b>Instant PDF download</b> · A4 &amp; US Letter · print as often as you like · 100% for Muslim families</p>
<figure class="feature"><img src="img/shop/ramadan-planner.jpg" alt="Ramadan Family Planner cover and inside pages" width="1200" height="800"></figure>
<h2>Ramadan with kids is easier with a plan</h2>
<p>Ramadan 2027 is expected to begin around 8 February. Mamas tell us the hardest part is not the fasting. It is the tired afternoons, the sibling squabbles, and the feeling that you are not doing enough. This pack gives every day a small, doable job, so the month feels calmer and your children feel part of it.</p>
<img src="img/shop/ramadan-planner-pages.jpg" alt="Pages from the Ramadan planner: cover, good deeds calendar, fasting stars and word search" width="1000" height="1500" style="width:100%;max-width:560px;height:auto;margin:12px auto 24px;border-radius:16px">
<h2>What's inside</h2><ul class="chk">{''.join(f'<li><b>{html.escape(a)}</b> — {html.escape(b)}</li>' for a, b in INSIDE)}</ul>
<h2>Good to know</h2><ul><li>Instant PDF download in <b>A4 and US Letter</b>. Print at home as many times as you need for your family.</li>
<li>Made for ages 3–12 and their mamas. Ramadan and Eid dates are left blank for your local moon sighting.</li>
<li>Quran and hadith are quoted with their sources. For fiqh questions (like when a child must fast), please ask a qualified scholar.</li>
<li>Personal, family and single-classroom use. Please don't share the file.</li>
<li>Something wrong with your files? See our <a href="refund-policy.html">Refund Policy</a>; we'll fix it or refund you.</li></ul>
<p class="btns">{buy}</p>
<p>Planning ahead? Read <a href="ramadan-with-kids.html">Ramadan with Kids: The Complete Guide</a> and <a href="teach-kids-to-fast-ramadan.html">How to Teach Kids to Fast</a>.</p></section>''', og='img/shop/ramadan-planner.jpg')

KIT = CFG.get('goals_kit_url', '')
kbuy = (f'<a class="btn buy" href="{html.escape(KIT)}" target="_blank" rel="noopener" onclick="window.gtag&&gtag(\'event\',\'begin_checkout\',{{currency:\'USD\',value:9,items:[{{item_name:\'2027 Goals Kit\'}}]}})">Get the kit — $9 &rarr;</a>' if KIT else
        '<a class="btn" href="free-starter-kit.html">Coming soon — join the free list to hear first</a>')
KIN = [('Looking back at 2026 &amp; my intentions for 2027', 'Start with gratitude and a clear niyyah, not a long list.'),
       ('One goal for each of 6 areas', 'Deen, family, health, home, learning and money — leave a blank if it isn’t its year.'),
       ('Goal planner', 'Turn a big goal into four quarterly steps and one tiny step for this week.'),
       ('Vision page', 'Draw, write or glue in what a good 2027 looks like.'),
       ('Monthly habit tracker &amp; salah tracker', 'Small daily habits, tracked gently — print 12 of each.'),
       ('Read the whole Quran in 2027', 'A 604-square page tracker: under 2 pages a day finishes it in the year.'),
       ('Weekly planner &amp; kids’ good-habits chart', 'Your week on one page, plus a star chart for each child.'),
       ('Monthly check-in, du’a list, mama refill menu', 'Ten quiet minutes a month to adjust without guilt.'),
       ('Ramadan 2027 head start', 'A January to-do list so Ramadan doesn’t sneak up on you.')]
page('goals-habit-kit.html', '2027 Goals & Habit Kit for Muslim Parents (Printable)',
     'An 18-page printable 2027 goal planner and habit tracker for Muslim parents: salah and Quran trackers, monthly check-ins, a weekly planner and a kids habit chart.', f'''
<section class="wrap art" style="max-width:1000px"><div class="kick">2027 · PRINTABLE KIT</div>
<h1>The 2027 Goals &amp; Habit Kit for Muslim Parents</h1>
<p class="lead">18 gentle, printable pages to set a few real goals, build small daily habits — salah, Quran, rest, family — and check in each month <b>without guilt</b>.</p>
<p class="btns">{kbuy}</p>
<p class="meta" style="text-align:center;margin:-6px 0 18px"><b>Instant PDF download</b> · US Letter &amp; A4 · print the monthly pages as often as you like</p>
<figure class="feature"><img src="img/shop/goals-kit.jpg" alt="2027 Goals and Habit Kit cover with the habit tracker and Quran tracker pages" width="1200" height="800"></figure>
<h2>New year goals that survive February</h2>
<p>Most new-year plans fail by February — not because we don't care, but because they are too big for a mom's real life. This kit keeps it small: a few goals, tiny first steps, and habits you can keep on a tired day. As the Prophet ﷺ said, the most beloved deeds to Allah are those done consistently, even if small (Bukhari 6464, Muslim 783).</p>
<img src="img/shop/goals-kit-pages.jpg" alt="Pages from the kit: cover, six-area goals, habit tracker, salah tracker, Quran in a year tracker and weekly planner" width="1000" height="1500" style="width:100%;max-width:560px;height:auto;margin:12px auto 24px;border-radius:16px">
<h2>What's inside</h2><ul class="chk">{''.join(f'<li><b>{a}</b> — {b}</li>' for a, b in KIN)}</ul>
<h2>Good to know</h2><ul><li>Instant PDF download in <b>US Letter and A4</b>. Print the monthly and weekly pages as many times as you need.</li>
<li>Undated monthly pages, so you can start any month.</li>
<li>Hadith and Quran are quoted with their sources. For fiqh questions, please ask a qualified scholar.</li>
<li>Personal and family use. Please don't share the file.</li>
<li>Something wrong with your files? See our <a href="refund-policy.html">Refund Policy</a>; we'll fix it or refund you.</li></ul>
<p class="btns">{kbuy}</p>
<p>Ramadan 2027 starts around 8 February: see the <a href="ramadan-planner.html">Ramadan Family Planner</a> too.</p></section>''', og='img/shop/goals-kit.jpg')

page('404.html', 'Page not found', 'This page could not be found.', '''
<section class="wrap art c"><div class="kick">404</div><h1>This page wandered off</h1>
<p class="lead">The page you were looking for isn't here. Try one of these instead:</p>
<p><a class="btn" href="articles.html">All articles</a> <a class="btn ghost" href="free-starter-kit.html">Free starter kit</a></p></section>''', noindex=True)

# ---------- interactive 30-day salah tracker (the site's first PWA feature)
TCELLS = ''.join(f'<button type="button" aria-label="Day {i + 1}" aria-pressed="false"></button>' for i in range(30))
page('tracker.html', '30-Day Salah Tracker — Free Interactive Habit Chart',
     'Tap a box after each day your family prays together. A free interactive 30-day salah tracker that saves on your device, works offline and needs no sign-up.', f'''
<section class="wrap art" style="max-width:820px"><div class="kick">FREE TOOL · WORKS OFFLINE</div><h1>30-Day Salah Tracker</h1>
<p class="lead">Print it or tap it — whatever you'll actually use. Tap a box after each day your family prays together. Your progress is saved <b>on your device only</b> (no account, no email), and the page keeps working offline once you've visited it.</p>
<div class="tgrid" id="tgrid">{TCELLS}</div>
<p id="tstat" class="lead" style="font-weight:900">Day 0 of 30 · current streak: 0</p>
<p class="sm">Colour the day even if it was a messy day and you only prayed one prayer together — <b>consistency beats perfection</b>, and Allah sees the effort (see <a href="teaching-salah-by-age.html">Teaching Salah by Age</a> for what to expect at each age).</p>
<div class="btns"><button class="btn ghost" id="treset" type="button">Reset tracker</button> <a class="btn" href="printables.html">Prefer paper? Get the PDF</a></div>
<div class="signup" data-gift="salah-tracker" hidden style="margin-top:22px"><h3>Get the printable tracker + weekly tips</h3><p>Prefer paper on the fridge? Get the printable 30-day Salah Tracker, plus the Calm Parent Starter Kit as a bonus and gentle parenting tips by email. Your download opens the second you sign up.</p><div class="ml-embedded" data-form="JjOyLM"></div></div>

<h2>Add it to your phone (free)</h2>
<ul class="chk"><li><b>Android (Chrome):</b> tap the ⋮ menu → "Add to Home screen" → Install. It opens like an app, with our icon.</li>
<li><b>iPhone (Safari):</b> tap the Share button → "Add to Home Screen".</li>
<li><b>Computer:</b> click the install icon in the address bar (Chrome/Edge).</li></ul>
<p class="sm">Once installed, it opens instantly and your tracker remembers your streak even without internet.</p>

<h2>What families do next</h2>
<ul class="chk"><li><b>Make the mat happy first</b> — no forcing; let them climb on you during sujood (it's Sunnah).</li>
<li><b>One step a week</b> — add the du'as of daily life after the 30 days feel easy.</li>
<li><b>Want the full system?</b> — <i>Hearts Before Habits</i> has the scripts for bad days and the 30-day plan: <a href="book.html">see the book</a>.</li></ul>
</section>
<script>
(function(){{
  var KEY='ip101_salah30',grid=document.getElementById('tgrid'),stat=document.getElementById('tstat');
  var btns=grid.querySelectorAll('button'),state=[];
  try{{state=JSON.parse(localStorage.getItem(KEY))||[];}}catch(e){{}}
  function save(){{try{{localStorage.setItem(KEY,JSON.stringify(state));}}catch(e){{}}}}
  function render(){{
    var n=0,streak=0;
    for(var i=0;i<30;i++){{
      var on=!!state[i];
      btns[i].classList.toggle('on',on);
      btns[i].setAttribute('aria-pressed',on?'true':'false');
      if(on){{n++;if(i===streak)streak++;}}
    }}
    stat.textContent='Day '+n+' of 30 · current streak: '+streak+(n===30?' — mashaAllah, you completed all 30 days!':'');
  }}
  grid.addEventListener('click',function(e){{
    var b=e.target.closest('button');if(!b)return;
    var i=Array.prototype.indexOf.call(btns,b);
    state[i]=!state[i];save();render();
  }});
  document.getElementById('treset').addEventListener('click',function(){{state=[];save();render();}});
  render();
}})();
</script>''')

# ---------- site-wide footer + head block
NAV = [('index.html', 'Home'), ('articles.html', 'Blog'), ('resources.html', 'Resources'),
       ('book.html', 'The Book'), ('about.html', 'About'), ('contact.html', 'Contact')]
# dropdowns under Blog and Resources ('' href = small group heading)
_TOPICS = [('topic-islamic-parenting.html', 'Islamic Parenting'), ('topic-gentle-parenting.html', 'Gentle Parenting'),
           ('topic-salah-and-quran.html', 'Salah & Quran'), ('topic-ramadan.html', 'Ramadan')]
_CATS = [(c['file'], c['name']) for c in json.load(open('tools/categories.json', encoding='utf-8'))]
MENU_SUB = {
    'articles.html': [('articles.html', 'All posts'), ('', 'Topics')] + _TOPICS + [('', 'By age & need')] + _CATS,
    'resources.html': [('free-starter-kit.html', 'Free Starter Kit'), ('printables.html', 'Free Printables'),
                       ('tracker.html', 'Salah Tracker App'), ('ramadan-planner.html', 'Ramadan Planner'),
                       ('goals-habit-kit.html', '2027 Goals & Habit Kit'),
                       ('resources.html', 'Recommended Books & Tools')],
}
POSTS = {a['slug'] + '.html' for a in json.load(open('articles.json', encoding='utf-8'))}


MENU = ('<button class="menubtn" type="button" aria-label="Open menu" aria-expanded="false">'
        '<span></span><span></span><span></span></button>')
# sitewide book announcement bar (docs/book-500-system.md): one offer, under the header,
# injected before <main> with markers so the pass stays idempotent; skipped on book.html
ANNBAR = ('<!--ANNBAR--><div class="annbar"><span>Hearts Before Habits is here — '
          'the gentle Islamic parenting guide for Muslim parents</span>'
          '<a href="book.html">Kindle $4.99 · Paperback $14.99 →</a></div><!--/ANNBAR-->\n')
ICONS = ('<link rel="icon" type="image/png" sizes="32x32" href="/img/icon-32.png">'
         '<link rel="apple-touch-icon" href="/img/icon-180.png">'
         '<link rel="manifest" href="/manifest.webmanifest">'
         '<meta name="theme-color" content="#4F7358">')
# PWA: register the service worker on every page (idempotent)
SWREG = ('<script>if("serviceWorker" in navigator){navigator.serviceWorker.register("/sw.js");}</script>')


def nav_for(f):
    cur = 'articles.html' if (f in POSTS or f.startswith(('topic-', 'category-'))) else f
    out = []
    for h, t in NAV:
        sub = MENU_SUB.get(h)
        on = h == cur or (sub and any(sh == cur for sh, _ in sub))
        link = f'<a href="{h}"{" class=on" if on else ""}>{t}</a>'
        if not sub:
            out.append(link)
            continue
        items = ''.join(f'<span class="subh">{html.escape(st)}</span>' if not sh else
                        f'<a href="{sh}"{" class=cur" if sh == f else ""}>{html.escape(st)}</a>' for sh, st in sub)
        out.append(f'<div class="dd">{link}<div class="sub">{items}</div></div>')
    return '<nav>' + ''.join(out) + SOC + '</nav>'


PRODUCTS = {  # page: (name, price, image, buy link; no link = not on sale, so no Product data)
    'ramadan-planner.html': ('Ramadan Family Planner & Kids Activity Pack', '7.00', 'img/shop/ramadan-planner.jpg', SHOP),
    'goals-habit-kit.html': ('2027 Goals & Habit Kit for Muslim Parents', '9.00', 'img/shop/goals-kit.jpg', KIT),
}
for f in sorted(glob.glob('*.html')):
    s = open(f, encoding='utf-8').read()
    s = re.sub(r'<footer>.*?</footer>', lambda m: FOOTER, s, count=1, flags=re.S)
    s = re.sub(r'(<button class="menubtn".*?</button>)?<nav>.*?</nav>', lambda m: MENU + nav_for(f), s, count=1, flags=re.S)
    s = re.sub(r'<link rel="(?:icon|apple-touch-icon|manifest)"[^>]*>\n?', '', s)
    s = re.sub(r'<meta name="theme-color"[^>]*>\n?', '', s)
    s = s.replace('</head>', ICONS + '\n</head>', 1)
    s = re.sub(r'<script>if\("serviceWorker".*?</script>\n?', '', s)
    s = s.replace('</body>', SWREG + '\n</body>', 1)
    s = s.replace('<img src="img/logo.png" alt="Islamic Parenting 101 logo">', '<img src="img/logo-v2.jpg" alt="Islamic Parenting 101 logo" width="46" height="46">')
    s = re.sub(r'<!--SITEHEAD-->.*?<!--/SITEHEAD-->\n?', '', s, flags=re.S)
    s = s.replace('</head>', site_head() + '\n</head>', 1)
    # book announcement bar under the header (skip the book page itself)
    s = re.sub(r'<!--ANNBAR-->.*?<!--/ANNBAR-->\n?', '', s, flags=re.S)
    if f != 'book.html' and '<main>' in s:
        s = s.replace('<main>', ANNBAR + '<main>', 1)
    # social + indexation hygiene (idempotent; covers pages built by any tool).
    # These tags are *normalized*, not merely added: about.html is the shell
    # template every generator copies, so it carries og:url/og:type/canonical
    # for about.html itself — an "add if missing" pass would leave each page
    # claiming to be about.html (and duplicate publish.py's own tags).
    s = re.sub(r'<meta property="og:image" content="(?!https?:)([^"]+)">',
               lambda m: f'<meta property="og:image" content="{BASE}/{m.group(1)}">', s)
    url = (BASE + '/') if f == 'index.html' else f'{BASE}/{f}'
    s = re.sub(r'<meta property="og:url" content="[^"]*">\n?', '', s)
    s = s.replace('</head>', f'<meta property="og:url" content="{url}">\n</head>', 1)
    ogtypes = re.findall(r'<meta property="og:type" content="([^"]*)">', s)
    s = re.sub(r'<meta property="og:type" content="[^"]*">\n?', '', s)
    keep = 'article' if 'article' in ogtypes else 'website'
    s = s.replace('</head>', f'<meta property="og:type" content="{keep}">\n</head>', 1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">\n?', '', s)
    if '<meta name="robots" content="noindex' not in s and f != '404.html':
        s = s.replace('</head>', f'<link rel="canonical" href="{url}">\n</head>', 1)
    # structured data for pages that carry none of their own (articles and the
    # home page ship their own Article/WebSite schema; skip those, and skip
    # noindex pages where it would do nothing).
    if ('application/ld+json' not in s and '<meta name="robots" content="noindex' not in s
            and f != '404.html'):
        _t = re.search(r'<title>([^<]*)</title>', s)
        _d = re.search(r'<meta name="description" content="([^"]*)">', s)
        if _t and _d:
            _web = json.dumps({"@context": "https://schema.org", "@type": "WebPage",
                               "name": html.unescape(_t.group(1)),
                               "description": html.unescape(_d.group(1)),
                               "url": url}, ensure_ascii=False)
            s = s.replace('</head>', f'<script type="application/ld+json">{_web}</script>\n</head>', 1)
    # Product data for the two paid printables (prices match the buttons on each page)
    if f in PRODUCTS and '"@type": "Product"' not in s:
        _n, _price, _img, _buy = PRODUCTS[f]
        if _buy:
            _d = re.search(r'<meta name="description" content="([^"]*)">', s)
            _prod = json.dumps({"@context": "https://schema.org", "@type": "Product", "name": _n,
                                "description": html.unescape(_d.group(1)), "image": f'{BASE}/{_img}', "url": url,
                                "brand": {"@type": "Brand", "name": "Islamic Parenting 101"},
                                "offers": {"@type": "Offer", "price": _price, "priceCurrency": "USD",
                                           "availability": "https://schema.org/InStock", "url": url}}, ensure_ascii=False)
            s = s.replace('</head>', f'<script type="application/ld+json">{_prod}</script>\n</head>', 1)
    if f == '404.html':  # served from any path, so links must be absolute
        s = re.sub(r'(href|src)="(?!https?:|#|/|mailto:)([^"]+)"', r'\1="/\2"', s)
    # one home address: link to / so analytics does not split it with /index.html
    s = re.sub(r'href="index\.html(#[^"]*)?"', lambda m: f'href="/{m.group(1) or ""}"', s)
    open(f, 'w', encoding='utf-8').write(s)

if CFG.get('adsense_client'):
    pub = CFG['adsense_client'].replace('ca-', '')
    open('ads.txt', 'w').write(f'google.com, {pub}, DIRECT, f08c47fec0942fa0\n')
elif os.path.exists('ads.txt'):
    os.remove('ads.txt')

sm = open('sitemap.xml', encoding='utf-8').read()
lastmod = re.search(r'<lastmod>(.*?)</lastmod>', sm).group(1)
for p in ('ramadan-planner.html', 'goals-habit-kit.html', 'trending.html', 'printables.html', 'kids.html', 'refund-policy.html', 'resources.html', 'privacy.html', 'disclaimer.html', 'terms.html'):
    if f'/{p}</loc>' not in sm:
        sm = sm.replace('</urlset>', f'  <url><loc>{BASE}/{p}</loc><lastmod>{lastmod}</lastmod></url>\n</urlset>')
open('sitemap.xml', 'w', encoding='utf-8').write(sm)
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import images
images.run()
on = [k for k in ('adsense_client', 'amazon_tag', 'ga4_id') if CFG.get(k)]
print(f'site pass done for {DOMAIN}; switched on: {", ".join(on) or "nothing yet"}')
