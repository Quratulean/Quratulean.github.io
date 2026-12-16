"""Heart-message pins (owner's example style, 9 Dec 2026): cinematic photo + headline with a red word + heart divider + script 'love' line.
Photos: img/heart/<name>.jpg (AI-generated: first 7 via vidIQ, later ones free via Google Flow, cropped 1000x1500). Output: pins/heart/<name>.jpg
usage: python tools/pin_heart.py [--queue] [name ...]   (renders with local Google Chrome; --queue appends missing pins to docs/pin-queue.json)"""
import sys, os, json, html, subprocess, tempfile
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(__file__))
PINS = [
 {
  "name": "yelling",
  "red": "Stop",
  "big": "yelling",
  "sub": "at your children.",
  "msg": "Guide them with love, not fear.",
  "slug": "how-to-stop-yelling-at-your-kids",
  "board": "gentle",
  "title": "How to Stop Yelling at Your Kids | Guide Them With Love"
 },
 {
  "name": "discipline",
  "red": "Correct",
  "big": "gently",
  "sub": "the way the Prophet ﷺ did.",
  "msg": "Teach them with love, not humiliation.",
  "layout": "top",
  "fr": 110,
  "fk": 110,
  "slug": "how-to-discipline-a-child-in-islam",
  "board": "gentle",
  "title": "Gentle Discipline in Islam | Correct With Love, Not Shame"
 },
 {
  "name": "tantrums",
  "red": "Stay",
  "big": "calm",
  "sub": "in their storm.",
  "msg": "Hold them with love, not anger.",
  "slug": "toddler-tantrums-islamic-parenting",
  "board": "gentle",
  "title": "Toddler Tantrums | Stay Calm in Their Storm"
 },
 {
  "name": "words",
  "red": "Your words",
  "big": "become",
  "sub": "their inner voice.",
  "msg": "Speak to them with love, not shame.",
  "fr": 104,
  "slug": "phrases-every-child-needs-to-hear",
  "board": "gentle",
  "title": "Words Your Child Needs to Hear | Speak With Love"
 },
 {
  "name": "salah",
  "red": "Don't force",
  "big": "salah.",
  "sub": "Invite them to it.",
  "msg": "Teach prayer with love, not pressure.",
  "fr": 110,
  "layout": "top",
  "fk": 110,
  "slug": "teaching-salah-by-age",
  "board": "salah",
  "title": "Teach Kids Salah Without Force | Invite With Love"
 },
 {
  "name": "teen",
  "red": "Stay close",
  "big": "to your teen",
  "sub": "even when they pull away.",
  "msg": "Reach them with love, not lectures.",
  "fr": 96,
  "fk": 84,
  "crop": 0.45,
  "slug": "when-your-teen-stops-praying",
  "board": "salah",
  "title": "When Your Teen Stops Praying | Stay Close With Love"
 },
 {
  "name": "burnout",
  "red": "Tired mama,",
  "big": "you're not failing.",
  "sub": "",
  "msg": "Care for yourself with love, not guilt.",
  "fr": 100,
  "fk": 96,
  "slug": "muslim-mom-burnout",
  "board": "mom",
  "title": "Tired Muslim Mom? You're Not Failing | Rest Without Guilt"
 },
 {
  "name": "fajr",
  "red": "Wake them",
  "big": "gently",
  "sub": "for Fajr.",
  "msg": "Start their day with love, not shouting.",
  "fr": 104,
  "top": 110,
  "mask": 50,
  "slug": "get-kids-up-for-fajr",
  "board": "salah",
  "title": "Get Kids Up for Fajr Without a Fight | Wake Them Gently"
 },
 {
  "name": "taraweeh-toddler-heart",
  "red": "Pray",
  "big": "in peace",
  "sub": "with a toddler on you.",
  "msg": "Give what you can, with love, not guilt.",
  "layout": "top",
  "fr": 120,
  "fk": 120,
  "slug": "taraweeh-with-toddlers",
  "board": "ramadan",
  "title": "Taraweeh With Toddlers | Pray in Peace, Not Guilt"
 },
 {
  "name": "sibling-hug-heart",
  "red": "Make peace",
  "big": "between siblings",
  "sub": "",
  "msg": "Reconcile them with love, not punishment.",
  "layout": "top",
  "fr": 110,
  "fk": 100,
  "slug": "sibling-rivalry-islamic-parenting",
  "board": "gentle",
  "title": "Sibling Rivalry in Islam | Make Peace With Love"
 },
 {
  "name": "noibadah-heart",
  "red": "Rest",
  "big": "in Allah's mercy",
  "sub": "even on your busiest days.",
  "msg": "Worship with love, not guilt.",
  "slug": "no-time-for-ibadah-as-a-mom",
  "board": "mom",
  "title": "No Time for Ibadah as a Mom? Worship With Love, Not Guilt"
 },
 {
  "name": "prep-heart",
  "layout": "top",
  "red": "Welcome",
  "big": "Ramadan",
  "sub": "together, one small step at a time.",
  "msg": "Prepare hearts with love, not pressure.",
  "slug": "prepare-for-ramadan-with-kids",
  "board": "ramadan",
  "title": "How to Prepare for Ramadan With Kids | Gentle Home Plan"
 },
 {
  "name": "countdown-heart",
  "layout": "top",
  "red": "Count",
  "big": "down",
  "sub": "to Ramadan, one little star at a time.",
  "msg": "Build the waiting with love, not rushing.",
  "fr": 120,
  "fk": 120,
  "top": 60,
  "mask": 30,
  "slug": "ramadan-countdown-for-kids",
  "board": "ramadan",
  "title": "Ramadan Countdown for Kids | Count Down With Love"
 },
 {
  "name": "guide-heart",
  "layout": "top",
  "red": "Raise",
  "big": "them",
  "sub": "to love Allah, one ordinary day at a time.",
  "msg": "Parent with love, not fear.",
  "fr": 120,
  "fk": 120,
  "top": 70,
  "mask": 32,
  "slug": "islamic-parenting-guide",
  "board": "gentle",
  "title": "Islamic Parenting Guide | Raise Them With Love, Not Fear"
 }
]
CHROME = r'C:/Program Files/Google/Chrome/Application/chrome.exe'
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@800;900&family=Oswald:wght@600;700&family=Lora:wght@500;600&family=Dancing+Script:wght@700&display=swap" rel="stylesheet">'
RED = '#A8232A'; INK = '#2A211C'
def page(p, photo):
    E = html.escape
    top = p.get('layout') == 'top'
    FADE = 'linear-gradient(180deg,rgba(250,244,234,.95) 0%,rgba(250,244,234,.86) 36%,rgba(250,244,234,0) 56%)' if top else 'linear-gradient(90deg,rgba(250,244,234,.93) 0%,rgba(250,244,234,.80) 32%,rgba(250,244,234,0) 54%)'
    MASK = f"-webkit-mask-image:linear-gradient(180deg,#000 {p['mask']}%,transparent {p['mask']+20}%)" if p.get('mask') else ''
    msg = E(p['msg']).replace('love', f'<span class="sc">love</span>')
    return f'''<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>
*{{margin:0;box-sizing:border-box}}html,body{{width:1000px;height:1500px;overflow:hidden}}
body{{position:relative;background:#eee url(file:///{photo}) center {p.get('pos','50%')}/cover}}
.fade{{position:absolute;inset:0;background:{FADE};{MASK}}}
.t{{position:absolute;left:62px;top:{p.get('top',70 if top else 300)}px;width:{p.get('w',880 if top else 470)}px}}
.r{{font:900 {p.get('fr',128)}px/0.95 "Playfair Display",serif;color:{RED}}}
.k{{font:700 {p.get('fk',118)}px/1.0 Oswald,sans-serif;color:{INK};letter-spacing:-.5px;margin-top:6px}}
.k2{{font:700 {p.get('fk',118)}px/1 Oswald,sans-serif;color:{INK}}}.s{{font:600 50px/1.15 Lora,serif;color:{INK};margin-top:14px}}
.hr{{display:flex;align-items:center;gap:18px;margin:40px 0 34px}}.hr i{{display:block;width:110px;height:3px;background:{INK}}}
.m{{font:500 44px/1.32 Lora,serif;color:{INK}}}.sc{{font:700 64px/1 "Dancing Script",cursive;color:{RED}}}
.ul{{width:330px;height:4px;background:{RED};border-radius:4px;margin-top:22px;transform:rotate(-1deg)}}
.url{{position:absolute;left:0;right:0;bottom:34px;text-align:center;font:600 24px Lora,serif;letter-spacing:.18em;color:#fff;text-shadow:0 2px 10px rgba(0,0,0,.7)}}
</style></head><body><div class="fade"></div><div class="t">
<div class="r">{E(p['red'])}{' <span class=k2>'+E(p['big'])+'</span>' if top else ''}</div>{'' if top else '<div class=k>'+E(p['big'])+'</div>'}<div class="s">{E(p['sub'])}</div>
<div class="hr"><i></i><svg width="34" height="30" viewBox="0 0 24 22"><path fill="{RED}" d="M12 21.5 10.3 20C4.2 14.5 0 10.8 0 6.3 0 2.7 2.8 0 6.4 0 8.4 0 10.4.9 12 2.4 13.6.9 15.6 0 17.6 0 21.2 0 24 2.7 24 6.3c0 4.5-4.2 8.2-10.3 13.7z"/></svg><i></i></div>
<div class="m">{msg}</div><div class="ul"></div></div>
<div class="url">ISLAMICPARENTING101.COM</div></body></html>'''
def render(p, out_dir, tmp):
    photo = os.path.join(ROOT, 'img', 'heart', p['name'] + '.jpg').replace(os.sep, '/')
    src = os.path.join(tmp, p['name'] + '.html'); open(src, 'w', encoding='utf-8').write(page(p, photo))
    png = os.path.join(tmp, p['name'] + '.png')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--virtual-time-budget=8000',
                    '--window-size=1000,1500', f'--screenshot={png}', 'file:///' + src.replace(os.sep, '/')], check=True, capture_output=True)
    Image.open(png).convert('RGB').save(os.path.join(out_dir, p['name'] + '.jpg'), quality=86)
def queue():
    import pin_queue as Q
    path = os.path.join(ROOT, 'docs', 'pin-queue.json'); q = json.load(open(path, encoding='utf-8'))
    have = {e['title'] for e in q['pins']}
    for p in PINS:
        if p['title'] in have: continue
        d = Q.meta(p['slug'])['description'].rstrip()
        d += ('' if d[-1] in '.!?' else '.') + Q.CTA + ' ' + ' '.join(Q.TAGS[p['board']].split()[:3])
        n = len(q['pins']) + 1
        q['pins'].append({'board_id': Q.B[p['board']], 'board': p['board'], 'title': p['title'][:100], 'image': f"{Q.SITE}/pins/heart/{p['name']}.jpg",
                          'link': f"{Q.SITE}/{p['slug']}.html", 'description': d, 'n': n, 'day': (n - 1) // 5 + 1})
    t = [e['title'] for e in q['pins']]; assert len(set(t)) == len(t), 'dup title'
    json.dump(q, open(path, 'w', encoding='utf-8'), indent=1); print(len(q['pins']), 'pins in queue')
if __name__ == '__main__':
    names = [a for a in sys.argv[1:] if not a.startswith('--')]
    out = os.path.join(ROOT, 'pins', 'heart'); os.makedirs(out, exist_ok=True); tmp = tempfile.mkdtemp()
    for p in PINS:
        if not names or p['name'] in names: render(p, out, tmp); print('ok', p['name'])
    if '--queue' in sys.argv: queue()
