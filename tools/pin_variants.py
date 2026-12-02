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
 'product-planner': 'Plan Ramadan 2027 in one sitting',
 'product-book': 'Parent from the heart, not from guilt',
}
CTA = {'product-planner': ('Get the planner  &rarr;', 'Get the $7 planner  &rarr;', 'Tap to get the planner &rarr;'), 'product-book': ('Get the book  &rarr;', 'Get the book  &rarr;', 'Tap to get the book &rarr;')}
def variant(slug, v):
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
            for v, f in (('a', None), ('b', 'b'), ('c', 'c')):
                if v == 'a':
                    t = F.page(slug, *F.ART[slug][:1], 'RAMADAN 2027' if 'planner' in slug else 'NEW BOOK', F.ART[slug][1], F.ART[slug][2], True).replace('Read the free guide  \u2192', CTA[slug][0]).replace('Read the free guide  →', CTA[slug][0])
                else:
                    t = variant(slug, v).replace('Read the free guide  &rarr;', CTA[slug][1]).replace('Tap to read the guide &rarr;', CTA[slug][2])
                src = os.path.join(tmp, f'{slug}-{v}.html'); open(src, 'w', encoding='utf-8').write(t)
                jobs.append({'src': src, 'out': os.path.abspath(f'pins/{slug}-{v}.jpg'), 'w': 1000, 'h': 1500})
            continue
        for v in ('b', 'c'):
            src = os.path.join(tmp, f'{slug}-{v}.html'); open(src, 'w', encoding='utf-8').write(variant(slug, v))
            jobs.append({'src': src, 'out': os.path.abspath(f'pins/{slug}-{v}.jpg'), 'w': 1000, 'h': 1500})
    json.dump(jobs, open(os.path.join(tmp, 'jobs.json'), 'w'))
    subprocess.run(['node', os.path.join(os.path.dirname(__file__), 'render_images.js'), os.path.join(tmp, 'jobs.json')], check=True)
    print('rendered', len(jobs))
if __name__ == '__main__': main()
