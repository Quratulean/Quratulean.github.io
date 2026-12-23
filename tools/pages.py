#!/usr/bin/env python3
"""Builds the form pages (free gift, thank-you, contact) with the site's header/footer from about.html.
Run from repo root: python3 tools/pages.py   (publish.py calls shell() the same way)"""
import re, html, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SIGNUP_FORM = '''<div class="ml-embedded" data-form="JjOyLM"></div>'''
def shell():
    src = open('about.html', encoding='utf-8').read()
    head, rest = src.split('<main>', 1); _, foot = rest.split('</main>', 1)
    return head, foot
def page(fname, title, desc, body, noindex=False, on=None):
    head, foot = shell()
    if len(f'{title} — Islamic Parenting 101') > 60:
        raise SystemExit(f'title too long ({len(title)}ch, max 60): {title}')
    if len(html.escape(desc)) > 165:
        raise SystemExit(f'description too long ({len(html.escape(desc))}ch, max 165): {desc}')
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', head, flags=re.S)  # drop About-page schema copied from the shell
    head = re.sub(r'<title>.*?</title>', f'<title>{html.escape(title)} — Islamic Parenting 101</title>', head, flags=re.S)
    head = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{html.escape(desc)}">', head)
    head = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{html.escape(title)}">', head)
    head = re.sub(r'<meta property="og:description" content=".*?">', f'<meta property="og:description" content="{html.escape(desc)}">', head)
    head = re.sub(r' class=on', '', head)
    if on: head = head.replace(f'<a href="{on}">', f'<a href="{on}" class=on>', 1)
    if 'p:domain_verify' not in head:
        head = head.replace('</head>', '<meta name="p:domain_verify" content="7ef4da08a9bc8f1ef568d82c019d2f69"/>\n</head>', 1)
    if noindex: head = head.replace('</head>', '<meta name="robots" content="noindex,nofollow">\n</head>', 1)
    foot = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', foot, flags=re.S)  # About-page Person schema
    open(fname, 'w', encoding='utf-8').write(head + '<main>' + body + '</main>' + foot)

page('free-starter-kit.html', 'Free Calm Mama Starter Kit',
 'Get the free Calm Mama Starter Kit: 4 printable cards for gentler, calmer days — phrases, Sunnah calm-down steps, a bedtime routine and a weekly planner.',
 f'''<section class="wrap art kitpage"><div class="kit"><img class="cover" src="img/gifts/starter-kit.jpg" alt="The four cards of the free Calm Mama Starter Kit" width="1200" height="800"><div>
<div class="kick">FREE GIFT</div><h1>The Calm Mama Starter Kit</h1>
<p class="lead">Four printable cards for gentler, calmer days with your children. Print them, stick them on the fridge — and start with just one.</p>
<ul class="chk"><li><b>10 Phrases Every Child Needs to Hear</b> — words that build confidence and faith</li><li><b>7 Sunnah Steps Before You Raise Your Voice</b> — what to do in the heat of the moment</li><li><b>A Calm Bedtime Routine</b> — ten minutes, with du'as</li><li><b>Your One Step This Week</b> — a simple planner so change actually sticks</li></ul>
<p class="sm"><b>Free forever</b> — prints in 2 minutes on A4 or US Letter, unsubscribe with one click, no spam. Your download link appears the second you sign up — no waiting for an email. Tip: print card 2 first — the 7 Sunnah steps are the one you'll reach for in the heat of the moment.</p>
<div class="signup" id="kit-signup" hidden style="margin-top:20px"><h2>Where should I send it?</h2>{SIGNUP_FORM}</div>
<p class="needs-signup-off sm" id="soon">The free kit sign-up opens very soon. In the meantime, enjoy the <a href="printables.html">free printables</a> and <a href="articles.html">articles</a>.</p>
</div></div>
<div class="inside"><div class="kick c">LOOK INSIDE</div><h2 class="c">Every page of your free kit</h2>
<div class="kpages">{''.join(f'<figure><img src="img/gifts/kit-page-{i}.jpg" alt="{t}" loading="lazy"><figcaption>{t}</figcaption></figure>' for i, t in ((1, 'Welcome page'), (2, '10 Phrases Every Child Needs to Hear'), (3, '7 Sunnah Steps Before You Raise Your Voice'), (4, 'A Calm Bedtime Routine'), (5, 'Your One Step This Week')))}</div>
<p class="c"><a class="btn" href="#kit-signup">Send me the free kit</a></p></div></section>
<script>document.addEventListener("DOMContentLoaded",function(){{if(window.SITE_FORMS&&window.SITE_FORMS.signup){{var s=document.getElementById("soon");if(s)s.hidden=true;}});</script>''', on='free-starter-kit.html')

page('thank-you.html', 'Thank you', 'Your free Calm Mama Starter Kit is ready to download.',
 '''<section class="wrap art c"><div class="kick">THANK YOU</div><h1>Your kit is ready</h1>
<p class="lead">Jazakillahu khayran for joining. Download your <b>Calm Mama Starter Kit</b> below, print it, and choose <b>one</b> card to start with this week.</p>
<p><a class="btn" href="gift/calm-mama-starter-kit.pdf" download>Download the Starter Kit (PDF)</a></p>
<p class="sm">Tip: print on A4 or US Letter ("fit to page"). Stick card 1 on the fridge and card 3 by the bedroom door.</p>
<p>While you are here: start with <a href="gentle-parenting-in-islam.html">Gentle Parenting in Islam: The Complete Guide</a>, or <a href="how-to-stop-yelling-at-your-kids.html">How to Stop Yelling at Your Kids</a>.</p></section>''', noindex=True)


# Printables that ask for an email first. Same MailerLite form as the kit; forms.js sends each
# sign-up to thank-you-<slug>.html (the [data-gift] on .signup), which has the PDF download.
GATED = {
 'salah-tracker': ('Free 30-Day Salah Tracker Printable', '30-Day Salah Tracker',
   'Get the free 30-day Salah tracker printable for kids: colour one box each day all five prayers are done. A gentle, visual way to build the prayer habit.',
   'A gentle, visual way to build the prayer habit. Your child colours one box for each day all five prayers are done. A missed day is not a failure, just a fresh box tomorrow.',
   ['30 days on one page, prints on A4 or US Letter', 'Kids colour a box or add a star sticker after the last prayer', 'Prefer a screen? Try the free <a href="tracker.html">interactive tracker</a> too'],
   'The printable 30-day Salah Tracker'),
 'good-deeds-checklist': ('Free Good Deeds Checklist for Kids', 'Daily Good Deeds Checklist',
   'Get the free daily good deeds checklist for Muslim kids: seven small, beautiful deeds to tick off every day of the week. Prints on A4 or US Letter.',
   'Seven small, beautiful deeds for kids to tick off every day of the week. Stick it on the fridge and let them feel the joy of doing good for Allah.',
   ['One week of seven daily good deeds on a page', 'Tick each one or add a sticker', 'Prints on A4 or US Letter'],
   'The printable Daily Good Deeds checklist'),
 'lunchbox-planner': ('Free Lunchbox Planner Printable', 'Lunchbox Planner',
   'Get the free lunchbox planner printable: plan a week of halal lunchboxes with the five-part lunchbox, a shopping column and 40 halal lunchbox ideas.',
   'Plan a week of halal lunchboxes in ten minutes on Sunday, and stop staring into the fridge at 7 a.m.',
   ['A weekly planner with the five-part lunchbox for every day', 'A shopping column, so one shop covers the week', 'A page of 40 halal lunchbox ideas'],
   'Printable weekly lunchbox planner and a page of 40 halal lunchbox ideas'),
}
for slug, (title, name, desc, lead, bullets, alt) in GATED.items():
    lis = ''.join(f'<li>{b}</li>' for b in bullets)
    page(f'free-{slug}.html', title, desc,
     f'''<section class="wrap art kitpage"><div class="kit"><img class="cover" src="img/gifts/{slug}.jpg" alt="{alt}" width="1200" height="800"><div>
<div class="kick">FREE PRINTABLE</div><h1>{name}</h1>
<p class="lead">{lead}</p>
<ul class="chk">{lis}<li><b>Bonus:</b> the Calm Mama Starter Kit, free as a thank-you</li></ul>
<div class="signup" id="kit-signup" data-gift="{slug}" hidden style="margin-top:20px"><h2>Where should I send it?</h2>{SIGNUP_FORM}
<p class="sm">Your download opens the second you sign up, no waiting for an email. You will also get gentle emails from me with new printables. Unsubscribe with one click.</p></div>
<p class="needs-signup-off sm" id="soon">Sign-up is loading. If it does not appear, please refresh the page.</p>
</div></div></section>
<script>document.addEventListener("DOMContentLoaded",function(){{if(window.SITE_FORMS&&window.SITE_FORMS.signup){{var s=document.getElementById("soon");if(s)s.hidden=true;}}}});</script>''', on='printables.html')
    page(f'thank-you-{slug}.html', 'Thank you', f'Your free {name} is ready to download.',
     f'''<section class="wrap art c"><div class="kick">THANK YOU</div><h1>Your {name} is ready</h1>
<p class="lead">Jazakillahu khayran for joining. Download it below, print it, and put it where your family will see it.</p>
<p><a class="btn" href="printables/{slug}.pdf" download>Download the {name} (PDF)</a></p>
<p>And as a thank-you, here is the <b>Calm Mama Starter Kit</b>: 4 printable cards for calmer days.</p>
<p><a class="btn ghost" href="gift/calm-mama-starter-kit.pdf" download>Download the Starter Kit (PDF)</a></p>
<p class="sm">Tip: print on A4 or US Letter ("fit to page").</p>
<p>More free printables are on the <a href="printables.html">printables page</a>, and the full guide is in <a href="book.html">Hearts Before Habits</a>.</p></section>''', noindex=True)

page('contact.html', 'Contact', 'Contact Tabasum Majeed at Islamic Parenting 101: ask a parenting question, share feedback, suggest an article topic or report a problem with a printable.',
 '''<section class="wrap art"><div class="kick">CONTACT</div><h1>Say salam</h1>
<p class="lead">Questions, feedback, or a topic you would love me to write about? I read every message.</p>
<h2>What you can write to me about</h2>
<ul><li><b>A parenting question.</b> Tell me your child's age and the moment you are stuck on. I cannot give religious rulings, but I can point you to a gentle next step and suggest a qualified scholar for fiqh questions.</li><li><b>An article idea.</b> The best posts here began as a mother's question. Tell me what you are struggling with.</li><li><b>A problem with a printable or the free kit.</b> Say which page or file, and what device you are using, and I will fix it.</li><li><b>Feedback.</b> What helped, what did not, and what you wish was here.</li></ul>
<p>I usually reply within a few days. While you wait, browse the <a href="articles.html">full article library</a>, grab the <a href="free-starter-kit.html">free Calm Mama Starter Kit</a>, or see the <a href="printables.html">free printables</a>.</p>
<div class="needs-contact" hidden><form class="cform contact-form" novalidate>
<input type="text" name="name" placeholder="Your name" required autocomplete="name"><input type="email" name="email" placeholder="Your email" required autocomplete="email">
<input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true"><textarea name="message" placeholder="Your message" required></textarea>
<button class="btn" type="submit">Send message</button><p class="fnote" role="status"></p></form>
<p class="tiny">Your details are used only to reply to you. For religious rulings, please ask a qualified scholar.</p></div>
<div class="contact-fallback" hidden><p>The message form opens very soon. For now, please message me on <a href="https://www.pinterest.com/digitalallio428/" target="_blank" rel="noopener">Pinterest</a>.</p></div></section>''', on='contact.html')
print('built free-starter-kit.html, thank-you.html, contact.html, ' + ', '.join(f'free-{k}.html' for k in GATED))
