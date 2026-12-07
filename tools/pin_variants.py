"""Extra Pinterest pin designs (fresh pins for the same article): pins/<slug>-b.jpg (dark question hook) and -c.jpg (blush list-style).
usage: python3 tools/pin_variants.py [slug ...]"""
import os, sys, glob, json, html, tempfile, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import featured as F
C = F.C
HOOK = {
 'gentle-parenting-in-islam': 'Is gentle parenting really Islamic?',
 'islamic-parenting-guide': 'Where do I even start raising Muslim kids?',
 'how-to-stop-yelling-at-your-kids': 'Yelled again? Do this next.',
 'how-to-discipline-a-child-in-islam': 'Firm or gentle? You can be both.',
 'toddler-tantrums-islamic-parenting': 'Meltdown in public? Say this.',
 'daily-duas-for-kids': 'Can your child say these 12 duas?',
 'muslim-mom-burnout': 'Too tired to pray and parent?',
 'teach-kids-about-allah': 'How do I explain Allah to a child?',
 'phrases-every-child-needs-to-hear': 'Words your child needs to hear today',
 'teaching-salah-by-age': 'When should kids start praying?',
 'get-kids-up-for-fajr': 'Fajr battles every morning?',
 'teach-quran-to-kids-at-home': 'Quran time ending in tears?',
 'ramadan-with-kids': 'Ramadan with kids, without the stress',
 'how-much-sleep-does-my-child-need': 'Is your child getting enough sleep?',
 'teach-kids-to-fast-ramadan': 'Ready to teach your child to fast?',
 'praying-with-kids-around-you': 'Kids climbing on you in sujud?',
 'ramadan-planner-for-kids': 'Ramadan is coming. Do you have a plan?',
 'ramadan-activities-for-muslim-kids': 'Bored kids in Ramadan? Try these.',
 'ramadan-family-routine': 'What does a calm Ramadan day look like?',
 'ramadan-gift-ideas-for-kids': 'What to give kids in Ramadan?',
 'product-planner': 'Plan Ramadan 2027 in one sitting',
 'product-book': 'Parent from the heart, not from guilt',
}
CTA = {'product-planner': ('Get the planner  &rarr;', 'Get the $7 planner  &rarr;', 'Tap to get the planner &rarr;'), 'product-book': ('Get the book  &rarr;', 'Get the book  &rarr;', 'Tap to get the book &rarr;')}
# Research-driven "d" variant (5 Dec 2026): checklist/numbered style — kicker band + checkmark
# rows. Hooks follow Google/Pinterest research (Ramadan 2027 window, by-age charts, numbered
# lists, question gaps). Every list item is taken from the vetted pin/SEO descriptions — no new claims.
HOOK_D = {
 'daily-duas-for-kids': '12 Duas Every Child Can Learn',
 'gentle-parenting-in-islam': 'Gentle, Firm and Faith-Led',
 'how-much-sleep-does-my-child-need': 'Is Your Child Sleeping Enough?',
 'how-to-discipline-a-child-in-islam': 'Discipline With Mercy, Not Anger',
 'islamic-parenting-guide': 'Your Islamic Parenting Roadmap',
 'praying-with-kids-around-you': 'Salah With Kids Climbing On You',
 'ramadan-with-kids': 'A Joyful Ramadan With Kids',
 'teach-kids-about-allah': 'Teach Kids Allah Through Love',
 'teach-kids-to-fast-ramadan': 'Teach Kids to Fast, Gently',
 'teach-quran-to-kids-at-home': 'Quran at Home in 10 Minutes',
 'ramadan-planner-for-kids': '30 Days, One Calm Plan',
 'ramadan-activities-for-muslim-kids': '30 Low-Prep Ramadan Ideas',
 'ramadan-family-routine': 'Suhoor to Taraweeh: A Real Day',
 'ramadan-gift-ideas-for-kids': 'Gifts That Build Faith, Not Clutter',
 'how-to-stop-yelling-at-your-kids': 'Calm Down Before You Correct',
 'toddler-tantrums-islamic-parenting': 'The Calm-Down Plan for Meltdowns',
 'teaching-salah-by-age': 'Salah by Age: Toddler to Teen',
 'muslim-mom-burnout': '9 Gentle Ways to Recover',
 'get-kids-up-for-fajr': 'The Night-Before Trick for Fajr',
 'phrases-every-child-needs-to-hear': '10 Phrases to Say Tonight',
 'product-planner': '19 Pages to a Calmer Ramadan',
 'product-book': 'Heart First, Habit Second',
}
ITEMS_D = {
 'ramadan-gift-ideas-for-kids': ('GIFTS BY AGE · 1 TO TEEN', ['Ideas for every age', 'A simple 30-day gift plan', 'Free and low-cost gifts', 'Gifts that teach giving']),
 'daily-duas-for-kids': ('12 DUAS KIDS CAN LEARN', ['Waking up & going to sleep', 'Before and after eating', 'Entering and leaving home', 'Easy ways to make them stick']),
 'gentle-parenting-in-islam': ('GENTLE & FIRM', ['What the Prophet\'s mercy teaches', 'Gentle is not permissive', 'Words that connect, not shame', 'Real scripts for hard moments']),
 'how-much-sleep-does-my-child-need': ('SLEEP BY AGE', ['Hours needed, toddler to teen', 'Signs they are overtired', 'A calm bedtime with du\'as', 'Fajr without the fight']),
 'how-to-discipline-a-child-in-islam': ('DISCIPLINE WITH MERCY', ['Connect before you correct', 'Natural, fair consequences', 'What to avoid', 'Repair after hard moments']),
 'islamic-parenting-guide': ('THE COMPLETE GUIDE', ['The 4 C\'s framework', 'Faith at every age', 'Calm in hard moments', 'Your first 30 days']),
 'praying-with-kids-around-you': ('SALAH WITH LITTLE ONES', ['Pray with kids climbing on you', 'Make it part of their day', 'Short, calm, consistent', 'No guilt, just steps']),
 'ramadan-with-kids': ('RAMADAN WITH KIDS', ['Prepare hearts before day one', 'Kid-sized goals', 'Family iftar ideas', 'Keep it joyful']),
 'teach-kids-about-allah': ('LOVE FIRST', ['Start with love and mercy', 'Simple words by age', 'Notice Allah in everyday things', 'Answer hard questions gently']),
 'teach-kids-to-fast-ramadan': ('FASTING BY AGE', ['Start small, build gently', 'What is fard and when', 'Suhoor and iftar tips', 'Praise effort, not perfection']),
 'teach-quran-to-kids-at-home': ('QURAN AT HOME', ['A 10-minute daily routine', 'Make it a loved habit', 'Age-by-age ideas', 'Build love before memorising']),
 'ramadan-planner-for-kids': ('RAMADAN 2027 · FOR KIDS', ['What to include (and skip)', 'A simple weekly layout', 'Age-by-age goals that stick', 'Salah, Quran & good-deeds trackers', 'Start before Ramadan 2027']),
 'ramadan-activities-for-muslim-kids': ('BY AGE · TODDLER TO TEEN', ['30 simple, low-prep ideas', 'Toddler crafts to teen projects', 'Meaningful, not just busy', 'A rhythm so you don\'t burn out']),
 'ramadan-family-routine': ('RAMADAN FAMILY ROUTINE', ['A sample day, suhoor to taraweeh', 'Sleep tips that actually work', 'Easy meals, less stress', 'A plan for hard days']),
 'how-to-stop-yelling-at-your-kids': ('7 SUNNAH STEPS', ['7 steps to calm down in the moment', 'Exact words to say instead', 'What to do after you yell', 'Gentle, faith-rooted, no guilt']),
 'toddler-tantrums-islamic-parenting': ('AGES 1–4 · BIG FEELINGS', ['Why the meltdown happens', 'What to say instead of \'stop\'', 'Du\'as for calm', 'A step-by-step plan for Muslim moms']),
 'teaching-salah-by-age': ('WHAT TO EXPECT BY AGE', ['Toddlers watch you pray', 'Gentle routines by age', 'Age 7: salah becomes fard', 'Real scripts for hard days']),
 'muslim-mom-burnout': ('REST WITHOUT GUILT', ['Know the signs of burnout', 'What Islam says about rest', '9 gentle ways to recover', 'Permission to be imperfect']),
 'get-kids-up-for-fajr': ('EASIER MORNINGS', ['The night-before steps', 'The exact words that wake them', 'Age-by-age tips', 'Stop the morning battle']),
 'phrases-every-child-needs-to-hear': ('SAY ONE TONIGHT', ['10 phrases children need to hear', 'Words of affirmation, Islamic heart', 'Watch your child light up tonight', 'Printable cards in the free kit']),
 'product-planner': ('JUST $7 · RAMADAN 2027', ['19 printable pages', 'Good-deeds calendar', 'Fasting & salah trackers', 'Quran tracker + duas + word search', 'Print today, use all month']),
 'product-book': ('NEW BOOK · KINDLE $4.99', ['Heart first, habit second', 'Real scripts for hard moments', 'Quran & hadith with sources', 'Kindle $4.99 · Paperback $14.99']),
}
def variant_e(slug):
    """Variant 'e' (5 Dec 2026): owner-approved Canva style (cream + watercolor floral corners
    extracted from her own design) + research structure (kicker, numbered rows, CTA pill).
    Content comes from the vetted HOOK_D/ITEMS_D — no new claims. See docs/pin-playbook.md."""
    kick, rows = ITEMS_D[slug]
    hook = HOOK_D[slug]
    cta = CTA[slug][0] if slug in CTA else 'Read the free guide  &rarr;'
    cream, terra, brown, sage, mustard, blush = ('#F8F0E3', C['terra'], C['brown'],
                                                 C['sage'], C['mustard'], C['blush'])
    # numbered rows: badge color cycles terracotta/mustard/sage like her age-row design
    badge_colors = [terra, mustard, sage, terra, mustard]
    lis = ''
    for i, r in enumerate(rows):
        bc = badge_colors[i % len(badge_colors)]
        lis += (f'<li style="display:flex;gap:22px;align-items:center;background:#FFFDF8;'
                f'border:2px solid rgba(168,85,63,.14);border-radius:22px;padding:24px 28px;margin:24px 0">'
                f'<span style="flex:0 0 60px;width:60px;height:60px;border-radius:50%;background:{bc};'
                f'color:#fff;font-weight:900;font-size:32px;display:flex;align-items:center;'
                f'justify-content:center">{i + 1}</span>'
                f'<span style="font-size:35px;font-weight:700;line-height:1.25;color:{brown}">'
                f'{html.escape(r)}</span></li>')
    hsize = 74 if len(hook) < 24 else (64 if len(hook) < 34 else 54)
    # floral corners (owner's own artwork) as body BACKGROUND layers — <img> overlays were
    # getting composited over the content in full-page captures (rows/CTA vanished); a
    # background can never occlude content. Absolute paths: HTML renders from a temp dir.
    _img = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'img', 'pins')
    def _f(name):
        return (os.path.join(_img, name)).replace('\\', '/')
    florals = (f'url(file:///{_f("floral-tl.png")}) left top / 190px auto no-repeat,'
               f'url(file:///{_f("floral-tr.png")}) right top / 190px auto no-repeat,'
               f'url(file:///{_f("floral-bl.png")}) left bottom / 190px auto no-repeat,'
               f'url(file:///{_f("floral-br.png")}) right bottom / 190px auto no-repeat,')
    ornament = ('<div style="display:flex;align-items:center;justify-content:center;gap:16px;margin:26px 0 8px">'
                '<span style="width:90px;height:3px;background:{m}"></span>'
                '<span style="color:{m};font-size:30px">&#10086;</span>'
                '<span style="width:90px;height:3px;background:{m}"></span></div>').format(m=mustard)
    body = f'''<div style="position:absolute;left:190px;right:190px;top:150px;text-align:center">
<div style="font-weight:900;letter-spacing:.2em;font-size:24px;color:{terra};text-transform:uppercase">{html.escape(kick)}</div>
<div style="font-family:'Playfair Display',serif;font-weight:800;font-size:{hsize}px;line-height:1.1;color:{brown};text-wrap:balance;margin-top:30px">{html.escape(hook)}</div>
{ornament}
<ul style="list-style:none;margin:24px 0 0;padding:0;text-align:left">{lis}</ul>
<div style="background:{terra};color:#fff;font-weight:900;font-size:36px;padding:30px;border-radius:70px;text-align:center;margin-top:46px;box-shadow:0 6px 0 rgba(0,0,0,.10)">{cta}</div>
<div style="font-weight:900;letter-spacing:.24em;font-size:22px;color:{sage};text-transform:uppercase;margin-top:36px">islamicparenting101.com</div>
</div>'''
    return f'''<!doctype html><html><head><meta charset="utf-8">{F.FONTS}<style>*{{margin:0;box-sizing:border-box}}html,body{{width:1000px;height:1500px;overflow:hidden}}body{{background:{florals} {cream};position:relative;font-family:Lato,sans-serif}}</style></head><body>{body}</body></html>'''

def variant(slug, v):
    if v == 'e':
        return variant_e(slug)
    ph, sub = F.PIN.get(slug, (slug, ''))
    headline, ic, tint = F.ART.get(slug, (ph, 'hearts', 'blush'))
    hook = HOOK.get(slug, ph)
    if v == 'b':
        bg, fg, acc = C['terra'], C['cream'], C['mustard']
        body = f'''<div style="position:absolute;left:230px;top:90px;width:540px;height:540px;border-radius:50%;background:{C['blush']}"></div>
<div style="position:absolute;left:260px;top:120px;width:480px;height:480px">{F.svg(ic)}</div>
<div style="position:absolute;left:70px;right:70px;top:700px;text-align:center;color:{fg}">
<div style="font-family:'Playfair Display',serif;font-weight:800;font-size:{92 if len(hook) < 34 else 78}px;line-height:1.08;text-wrap:balance">{html.escape(hook)}</div>
<div style="width:120px;height:6px;background:{acc};margin:34px auto 26px"></div>
<div style="font-size:38px;font-weight:700;line-height:1.3;color:{C['blush']}">{html.escape(ph)}</div></div>
<div style="position:absolute;left:50%;transform:translateX(-50%);bottom:150px;background:{acc};color:{C['brown']};font-weight:900;font-size:40px;padding:26px 64px;border-radius:70px;white-space:nowrap">Read the free guide  &rarr;</div>
<div style="position:absolute;left:0;right:0;bottom:0;height:100px;display:flex;align-items:center;justify-content:center;color:{C['cream']};font-weight:900;font-size:30px;letter-spacing:.04em">islamicparenting101.com</div>'''
        pbg = bg
    elif v == 'd':
        kick, rows = ITEMS_D[slug]
        pbg = C['cream'] if slug == 'product-book' else (C[tint] if tint in C else C['blush'])
        ck = '<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg"><rect x="70" y="70" width="260" height="260" rx="46" fill="#fff"/><path d="M140 210 l50 52 l78 -110" stroke="{t}" stroke-width="34" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'.format(t=C['terra'])
        brown = C['brown']
        lis = ''.join(f'<li style="display:flex;gap:22px;align-items:center;background:#fff;border-radius:20px;padding:20px 26px;margin:20px 0;box-shadow:0 3px 0 rgba(0,0,0,.06)"><span style="flex:0 0 54px;width:54px;height:54px;display:block">{ck}</span><span style="font-size:36px;font-weight:700;line-height:1.25;color:{brown}">{html.escape(r)}</span></li>' for r in rows)
        cta = CTA.get(slug, ('Tap to read the guide  &rarr;',))[0] if slug in CTA else 'Tap to read the guide  &rarr;'
        blush, terra, brown2, sage = C['blush'], C['terra'], C['brown'], C['sage']
        hook = HOOK_D[slug]
        htop, ltop = (190, 330) if len(hook) < 26 else (190, 360)
        body = f'''<div style="position:absolute;left:70px;right:70px;top:64px;display:flex;gap:20px;align-items:center">
<div style="flex:0 0 84px;width:84px;height:84px;border-radius:24px;background:{blush};display:flex;align-items:center;justify-content:center"><div style="width:56px;height:56px">{F.svg(ic)}</div></div>
<div style="font-weight:900;letter-spacing:.18em;font-size:25px;color:{terra};text-transform:uppercase">{html.escape(kick)}</div></div>
<div style="position:absolute;left:70px;right:70px;top:{htop}px;font-family:'Playfair Display',serif;font-weight:800;font-size:{70 if len(hook) < 26 else 58}px;line-height:1.06;color:{brown2};text-wrap:balance">{html.escape(hook)}</div>
<div style="position:absolute;left:70px;right:70px;top:{ltop}px"><ul style="list-style:none;margin:0;padding:0">{lis}</ul></div>
<div style="position:absolute;left:70px;right:70px;bottom:110px;background:{terra};color:#fff;font-weight:900;font-size:36px;padding:26px;border-radius:70px;text-align:center">{cta}</div>
<div style="position:absolute;left:0;right:0;bottom:44px;text-align:center;font-size:24px;color:{sage};font-weight:700">islamicparenting101.com</div>'''
    else:
        pbg = C[tint] if tint in C else C['blush']
        body = f'''<div style="position:absolute;left:70px;top:80px;font-weight:900;letter-spacing:.2em;color:{C['terra']};font-size:28px">SAVE FOR LATER</div>
<div style="position:absolute;left:70px;right:70px;top:150px;font-family:'Playfair Display',serif;font-weight:800;font-size:{112 if len(ph) < 26 else 92}px;line-height:1.04;color:{C['brown']};text-wrap:balance">{html.escape(ph)}</div>
<div style="position:absolute;left:70px;top:{560 if len(ph) < 26 else 600}px;width:140px;height:6px;background:{C['mustard']}"></div>
<div style="position:absolute;left:70px;right:70px;top:{600 if len(ph) < 26 else 640}px;font-family:'Playfair Display',serif;font-style:italic;font-weight:700;font-size:44px;line-height:1.25;color:{C['sage']}">{html.escape(sub)}</div>
<div style="position:absolute;left:170px;top:860px;width:660px;height:480px">{F.svg(ic)}</div>
<div style="position:absolute;left:70px;bottom:40px;background:{C['terra']};color:#fff;font-weight:900;font-size:36px;padding:22px 52px;border-radius:70px;box-shadow:0 7px 0 {C['mustard']}">Tap to read the guide &rarr;</div>'''
    return f'''<!doctype html><html><head><meta charset="utf-8">{F.FONTS}<style>*{{margin:0;box-sizing:border-box}}html,body{{width:1000px;height:1500px;overflow:hidden}}body{{background:{pbg};position:relative;font-family:Lato,sans-serif}}</style></head><body>{body}</body></html>'''
def main():
    want = set(sys.argv[1:]); tmp = tempfile.mkdtemp(); jobs = []
    slugs = [os.path.basename(x)[:-3] for x in sorted(glob.glob('posts/*.md'))] + ['product-planner', 'product-book']
    for slug in slugs:
        if want and slug not in want: continue
        if slug.startswith('product-'):
            for v, f in (('a', None), ('b', 'b'), ('c', 'c'), ('d', 'd'), ('e', 'e')):
                if v == 'a':
                    t = F.page(slug, *F.ART[slug][:1], 'RAMADAN 2027' if 'planner' in slug else 'NEW BOOK', F.ART[slug][1], F.ART[slug][2], True).replace('Read the free guide  \u2192', CTA[slug][0]).replace('Read the free guide  →', CTA[slug][0])
                else:
                    t = variant(slug, v).replace('Read the free guide  &rarr;', CTA[slug][1]).replace('Tap to read the guide &rarr;', CTA[slug][2])
                src = os.path.join(tmp, f'{slug}-{v}.html'); open(src, 'w', encoding='utf-8').write(t)
                jobs.append({'src': src, 'out': os.path.abspath(f'pins/{slug}-{v}.jpg'), 'w': 1000, 'h': 1500})
            continue
        for v in ('b', 'c', 'd', 'e'):
            if v in ('d', 'e') and slug not in ITEMS_D:
                continue
            src = os.path.join(tmp, f'{slug}-{v}.html'); open(src, 'w', encoding='utf-8').write(variant(slug, v))
            jobs.append({'src': src, 'out': os.path.abspath(f'pins/{slug}-{v}.jpg'), 'w': 1000, 'h': 1500})
    json.dump(jobs, open(os.path.join(tmp, 'jobs.json'), 'w'))
    subprocess.run(['node', os.path.join(os.path.dirname(__file__), 'render_images.js'), os.path.join(tmp, 'jobs.json')], check=True)
    print('rendered', len(jobs))
if __name__ == '__main__': main()
