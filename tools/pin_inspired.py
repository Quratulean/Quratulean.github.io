"""Pins inspired by the owner's example boards (13 Dec 2026): soft organic blobs + icon steps, numbered pills,
'instead of / try' cheat sheet, age-by-age boxes, arch photo frame with leaves, framed card with phrases,
retro sunburst poster, kraft scrapbook board, and the food-niche 'two photos + text in the middle' layout.
Original designs, brand colours only, text set in code (always spelled right). Photos: img/photos/<slug>.jpg.
usage: python tools/pin_inspired.py [--queue] [name ...]   -> pins/inspired/<name>.jpg (local Chrome)"""
import sys, os, json, html, subprocess, tempfile
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = r'C:/Program Files/Google/Chrome/Application/chrome.exe'
SITE = 'https://islamicparenting101.com'
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;0,800;0,900;1,600&family=Lato:wght@400;700;900&family=Dancing+Script:wght@700&family=Caveat:wght@700&family=Alfa+Slab+One&display=swap" rel="stylesheet">'
C = dict(cream='#FBF5EC', cream2='#F9F0E1', terra='#A8553F', sage='#4F7358', mus='#D9A94A', blush='#F3D9CF', ink='#3B2A20',
         sageL='#DCE5D6', musL='#F5E3BC', terraL='#EBC7B8')
E = html.escape
def ph(slug): return 'file:///' + os.path.join(ROOT, 'img', 'photos', slug + '.jpg').replace(os.sep, '/')
URL = '<div class="url">ISLAMICPARENTING101.COM</div>'
BASE = f'''*{{margin:0;box-sizing:border-box}}html,body{{width:1000px;height:1500px;overflow:hidden;background:{C['cream']};position:relative}}
.url{{position:absolute;left:0;right:0;bottom:30px;text-align:center;font:900 22px Lato,sans-serif;letter-spacing:.2em;color:{C['ink']}}}
.img{{background-size:cover;background-position:center}}'''

def leaf(c, s=140, rot=0):
    leaves = ''.join(f'<ellipse cx="{50+i*14}" cy="{60-i*10}" rx="9" ry="20" fill="{c}" transform="rotate({-50+i*12} {50+i*14} {60-i*10})"/>'
                     f'<ellipse cx="{36+i*14}" cy="{48-i*10}" rx="9" ry="20" fill="{c}" opacity=".8" transform="rotate({40+i*8} {36+i*14} {48-i*10})"/>' for i in range(5))
    return f'<svg width="{s}" height="{s}" viewBox="0 0 140 140" style="transform:rotate({rot}deg)"><path d="M20 130 Q70 80 120 0" stroke="{c}" stroke-width="3" fill="none"/>{leaves}</svg>'

def blobs(*cols):
    """Soft organic corner shapes (top-left, top-right, bottom-left, bottom-right)."""
    a, b, c, d = cols
    return f'''<svg style="position:absolute;inset:0" width="1000" height="1500">
<path d="M0 0H330C350 120 250 170 160 200S20 330 0 360Z" fill="{a}"/>
<path d="M1000 0V420C880 400 820 330 800 230S720 40 640 0Z" fill="{b}"/>
<path d="M0 1500V1080C110 1100 180 1180 210 1290S330 1460 420 1500Z" fill="{c}"/>
<path d="M1000 1500H660C690 1400 770 1360 860 1330S990 1230 1000 1150Z" fill="{d}"/>
<path d="M60 560 Q120 470 230 500" stroke="{C['terra']}" stroke-width="3" fill="none" opacity=".5"/></svg>'''

ICONS = {  # simple line icons drawn in a 60x60 box
 'pause': '<rect x="18" y="14" width="8" height="32" rx="3"/><rect x="34" y="14" width="8" height="32" rx="3"/>',
 'heart': '<path d="M30 50 15 36C8 29 10 16 20 15c5 0 8 3 10 6 2-3 5-6 10-6 10 1 12 14 5 21z"/>',
 'down': '<circle cx="30" cy="16" r="8"/><path d="M18 50q0-22 12-22t12 22z"/><path d="M6 54h48" stroke-width="4"/>',
 'water': '<path d="M30 8C22 22 16 30 16 38a14 14 0 0 0 28 0c0-8-6-16-14-30z"/>',
 'hands': '<path d="M14 46V26q0-6 5-6t5 6v10M24 36V18q0-5 5-5t5 5v18M34 36V22q0-5 5-5t5 5v18q0 12-14 12h-4q-12 0-12-10"/>',
 'chat': '<path d="M10 14h40v24H28l-10 10v-10h-8z"/>',
 'moon': '<path d="M38 8a22 22 0 1 0 14 34A18 18 0 0 1 38 8z"/>',
 'star': '<path d="M30 8l6 14 15 1-11 10 4 15-14-8-14 8 4-15-11-10 15-1z"/>',
}
def icon(name, col, bg, s=110):
    return (f'<div style="width:{s}px;height:{s}px;border-radius:50%;background:{bg};display:flex;align-items:center;justify-content:center;margin:0 auto">'
            f'<svg width="{s*.55:.0f}" height="{s*.55:.0f}" viewBox="0 0 60 60" fill="none" stroke="{col}" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round">{ICONS[name]}</svg></div>')

# 1. organic blobs + headline + 3 icon steps (inspired by "The Power of Positive Discipline")
def blob(p):
    steps = ''.join(f'<div class="st">{icon(i, C["terra"], C["cream2"], 160)}<div class="sl"><b>{n+1}.</b> {E(t)}</div></div>' for n, (i, t) in enumerate(p['steps']))
    return f'''<style>{BASE}body{{background:{C['blush']}}}.k{{position:absolute;top:420px;left:0;right:0;text-align:center;font:900 26px Lato;letter-spacing:.24em;color:{C['sage']}}}
.h{{position:absolute;top:470px;left:40px;right:40px;text-align:center;font:900 108px/1 "Playfair Display",serif;color:{C['ink']};text-transform:uppercase}}
.s{{position:absolute;top:{p.get('stop',760)}px;left:100px;right:100px;text-align:center;font:700 40px/1.3 Lato;color:{C['ink']}}}
.row{{position:absolute;top:{p.get('rtop',900)}px;left:60px;right:60px;display:flex;justify-content:space-between}}
.st{{width:270px;text-align:center}}.sl{{font:700 36px/1.25 Lato;color:{C['ink']};margin-top:18px}}.sl b{{color:{C['terra']}}}</style>
{blobs(C['sageL'], C['musL'], C['terraL'], C['sageL'])}<div class="k">{p['kick']}</div><div class="h">{p['head']}</div><div class="s">{p['sub']}</div><div class="row">{steps}</div>{URL}'''

# 2. numbered pills on soft shapes (inspired by "Positive Discipline: Hacks That Actually Work")
def pills(p):
    cols = [C['terra'], C['mus'], C['sage'], C['ink'], C['terra']]
    li = ''.join(f'<div class="pl" style="background:{cols[i % 5]}"><span>{i+1}.</span> {E(t)}</div>' for i, t in enumerate(p['items']))
    return f'''<style>{BASE}.h{{position:absolute;top:250px;left:70px;right:70px;text-align:center;font:900 116px/0.98 "Playfair Display",serif;color:{C['terra']};text-transform:uppercase}}
.s{{position:absolute;top:{p.get('stop',520)}px;left:80px;right:80px;text-align:center;font:700 44px/1.25 Lato;color:{C['ink']}}}
.ls{{position:absolute;top:{p.get('ltop',640)}px;left:130px;right:130px}}.pl{{border-radius:60px;color:#fff;font:900 42px/1.1 Lato;padding:30px 44px;margin-bottom:28px;box-shadow:0 8px 0 rgba(59,42,32,.12)}}
.pl span{{opacity:.85;margin-right:8px}}.f{{position:absolute;left:0;right:0;bottom:80px;text-align:center;font:700 52px Caveat,cursive;color:{C['sage']}}}</style>
{blobs(C['terraL'], C['musL'], C['sageL'], C['terraL'])}<div class="h">{p['head']}</div><div class="s">{p['sub']}</div><div class="ls">{li}</div><div class="f">{E(p['foot'])}</div>{URL}'''

# 3. cheat sheet: "instead of" -> "try" tiles (inspired by "Toddler Emotions Cheat Sheet")
def cheat(p):
    rows = ''.join(f'''<div class="r"><div class="a" style="background:{[C['terraL'],C['musL'],C['sageL'],C['blush']][i%4]}">{E(a)}</div>
<svg width="54" height="40" viewBox="0 0 54 40"><path d="M4 20h40M32 8l12 12-12 12" stroke="{C['ink']}" stroke-width="4" fill="none" stroke-linecap="round"/></svg>
<div class="b">{E(b)}</div></div>''' for i, (a, b) in enumerate(p['rows']))
    return f'''<style>{BASE}.h{{position:absolute;top:70px;left:60px;right:60px;text-align:center;font:900 84px/1 "Playfair Display",serif;color:{C['ink']};text-transform:uppercase}}
.s{{position:absolute;top:{p.get('stop',270)}px;left:60px;right:60px;text-align:center;font:700 36px Lato;color:{C['terra']}}}
.lab{{position:absolute;top:{p.get('stop',270)+80}px;left:60px;right:60px;display:flex;justify-content:space-between;font:900 24px Lato;letter-spacing:.2em;color:{C['sage']}}}
.lab div{{width:380px;text-align:center}}.g{{position:absolute;top:{p.get('stop',270)+130}px;left:60px;right:60px}}
.r{{display:flex;align-items:center;justify-content:space-between;margin-bottom:28px}}.a,.b{{width:380px;min-height:{p.get('rh',170)}px;border-radius:26px;display:flex;align-items:center;justify-content:center;text-align:center;padding:20px 26px;font:700 33px/1.25 Lato;color:{C['ink']}}}
.a{{font-style:italic}}.b{{background:#fff;border:4px solid {C['sage']};font-weight:900}}</style>
<div class="h">{p['head']}</div><div class="s">{p['sub']}</div><div class="lab"><div>INSTEAD OF</div><div>TRY</div></div><div class="g">{rows}</div>{URL}'''

# 4. age-by-age boxes (inspired by "Screen Time Boundaries: A Realistic Age-by-Age Guide")
def ages(p):
    bg = [C['blush'], C['musL'], C['sageL'], C['terraL'], C['cream2']]
    rows = ''.join(f'''<div class="r" style="background:{bg[i%5]}">{icon(ic, C['terra'], '#fff', 96)}<div class="tx"><div class="ag">{E(a)}</div><div class="v">{E(v)}</div></div></div>''' for i, (ic, a, v) in enumerate(p['rows']))
    return f'''<style>{BASE}body{{background:{C['terra']}}}.pg{{position:absolute;inset:44px 44px 100px;background:{C['cream']};border-radius:34px;padding:60px 54px}}
.h{{text-align:center;font:900 88px/1 "Playfair Display",serif;color:{C['ink']};text-transform:uppercase}}.s{{text-align:center;font:700 36px Lato;color:{C['sage']};margin:20px 0 40px}}
.r{{display:flex;align-items:center;gap:34px;border-radius:26px;padding:{p.get('pad',34)}px 30px;margin-bottom:22px}}.r>div:first-child{{margin:0;flex:none}}
.ag{{font:900 34px Lato;color:{C['terra']};letter-spacing:.04em;text-transform:uppercase}}.v{{font:700 38px/1.2 Lato;color:{C['ink']};margin-top:4px}}
.src{{text-align:center;font:400 22px Lato;color:{C['ink']};opacity:.7;margin-top:10px}}.url{{color:#fff}}</style>
<div class="pg"><div class="h">{p['head']}</div><div class="s">{p['sub']}</div>{rows}<div class="src">{p.get('src','')}</div></div>{URL}'''

# 5. arch photo frame with leaves (inspired by "Mindful Parenting")
def arch(p):
    return f'''<style>{BASE}body{{background:{C['cream2']}}}.h{{position:absolute;top:80px;left:60px;right:60px;text-align:center;font:900 104px/1 "Playfair Display",serif;color:{C['terra']};text-transform:uppercase}}
.ar{{position:absolute;top:{p.get('atop',330)}px;left:190px;width:620px;height:640px;border-radius:310px 310px 24px 24px;border:10px solid #fff;box-shadow:0 0 0 3px {C['mus']}}}
.s{{position:absolute;top:1010px;left:80px;right:80px;text-align:center;font:600 84px/1.05 "Playfair Display",serif;color:{C['ink']}}}
.t{{position:absolute;top:1240px;left:80px;right:80px;text-align:center;font:700 36px Lato;color:{C['sage']}}}
.l1{{position:absolute;left:20px;top:420px}}.l2{{position:absolute;right:20px;top:620px}}.l3{{position:absolute;left:50px;bottom:120px}}
.b1{{position:absolute;right:-80px;bottom:-60px;width:380px;height:300px;border-radius:50%;background:{C['sageL']}}}
.b2{{position:absolute;left:-90px;top:-80px;width:320px;height:260px;border-radius:50%;background:{C['blush']}}}</style>
<div class="b1"></div><div class="b2"></div><div class="l1">{leaf(C['sage'],180,-20)}</div><div class="l2">{leaf(C['mus'],170,160)}</div><div class="l3">{leaf(C['terra'],120,10)}</div>
<div class="h">{p['head']}</div><div class="ar img" style="background-image:url({ph(p['slug'])});background-position:{p.get('pos','center')}"></div>
<div class="s">{p['sub']}</div><div class="t">{p['tag']}</div>{URL}'''

# 6. framed card: kicker, title, photo, numbered quotes (inspired by "5 Phrases to De-escalate Tantrums")
def card(p):
    li = ''.join(f'<div class="q"><b>{i+1}.</b> &ldquo;{E(t)}&rdquo;</div>' for i, t in enumerate(p['items']))
    return f'''<style>{BASE}body{{background:{C['cream2']}}}.fr{{position:absolute;inset:50px 50px 100px;border:4px solid {C['terra']};padding:50px 50px}}
.k{{text-align:center;font:900 26px Lato;letter-spacing:.24em;color:{C['terra']}}}.h{{text-align:center;font:800 76px/1.05 "Playfair Display",serif;color:{C['ink']};margin:16px 0 34px}}
.pic{{height:{p.get('ph',470)}px;border-radius:6px}}.ls{{margin-top:34px}}.q{{font:700 38px/1.2 Lato;color:{C['ink']};margin-bottom:22px;font-style:italic}}.q b{{color:{C['terra']};font-style:normal}}
.tag{{position:absolute;left:0;right:0;bottom:-26px;text-align:center}}.tag span{{background:{C['terra']};color:#fff;font:900 22px Lato;letter-spacing:.14em;padding:12px 26px;border-radius:30px}}
.url{{bottom:30px}}</style>
<div class="fr"><div class="k">{p['kick']}</div><div class="h">{p['head']}</div><div class="pic img" style="background-image:url({ph(p['slug'])});background-position:{p.get('pos','center')}"></div><div class="ls">{li}</div>
<div class="tag"><span>{E(p['tag'])}</span></div></div>{URL}'''

# 7. retro sunburst poster with ribbon (inspired by "Practical Parenting Hacks")
def retro(p):
    rays = ''.join(f'<path d="M500 760 L{500+1400*__import__("math").cos(a/57.3):.0f} {760+1400*__import__("math").sin(a/57.3):.0f} L{500+1400*__import__("math").cos((a+9)/57.3):.0f} {760+1400*__import__("math").sin((a+9)/57.3):.0f}Z" fill="{C["mus"]}" opacity=".35"/>' for a in range(0, 360, 18))
    return f'''<style>{BASE}body{{background:{C['musL']}}}.fr{{position:absolute;inset:34px;border:6px solid {C['terra']};border-radius:30px;overflow:hidden}}
.h{{position:absolute;top:80px;left:50px;right:50px;text-align:center;font:400 112px/0.98 "Alfa Slab One",serif;color:{C['terra']};text-transform:uppercase;-webkit-text-stroke:3px {C['ink']};text-shadow:6px 6px 0 {C['mus']}}}
.pic{{position:absolute;top:{p.get('ptop',420)}px;left:150px;width:700px;height:620px;border-radius:50%;border:12px solid {C['cream']};box-shadow:0 0 0 6px {C['terra']}}}
.rb{{position:absolute;top:1030px;left:80px;right:80px;background:{C['terra']};color:{C['cream']};text-align:center;font:900 italic 58px/1.1 "Playfair Display",serif;padding:30px 30px;clip-path:polygon(0 0,100% 0,96% 50%,100% 100%,0 100%,4% 50%)}}
.s{{position:absolute;top:1250px;left:90px;right:90px;text-align:center;font:700 38px/1.25 Lato;color:{C['ink']}}}</style>
<svg style="position:absolute;inset:0" width="1000" height="1500">{rays}<path d="M0 1500V1150Q250 1060 500 1150T1000 1150V1500Z" fill="{C['terraL']}"/></svg>
<div class="fr"></div><div class="h">{p['head']}</div><div class="pic img" style="background-image:url({ph(p['slug'])});background-position:{p.get('pos','center')}"></div>
<div class="rb">{p['ribbon']}</div><div class="s">{p['sub']}</div>{URL}'''

# 8. kraft scrapbook board: taped title note, polaroid, sticky note (inspired by "Toddler Survival Guide")
def board(p):
    return f'''<style>{BASE}body{{background:#C9A77C repeating-linear-gradient(45deg,rgba(255,255,255,.04) 0 6px,transparent 6px 12px)}}
.n1{{position:absolute;top:80px;left:70px;right:70px;background:{C['cream']};padding:50px 40px;transform:rotate(-1.5deg);box-shadow:0 10px 24px rgba(0,0,0,.22);text-align:center}}
.h{{font:900 92px/1 "Playfair Display",serif;color:{C['ink']};text-transform:uppercase}}.s{{font:700 38px/1.25 Lato;color:{C['terra']};margin-top:18px}}
.tape{{position:absolute;width:170px;height:46px;background:rgba(249,240,225,.75)}}
.n2{{position:absolute;top:{p.get('n2top',640)}px;left:70px;width:360px;background:{C['musL']};padding:40px 34px;transform:rotate(-4deg);box-shadow:0 10px 24px rgba(0,0,0,.2)}}
.n2 div{{font:700 58px/1.2 Caveat,cursive;color:{C['ink']}}}
.pol{{position:absolute;top:{p.get('ptop',540)}px;right:60px;width:520px;background:#fff;padding:22px 22px 90px;transform:rotate(4deg);box-shadow:0 14px 30px rgba(0,0,0,.25)}}
.pic{{height:480px}}.cap{{position:absolute;left:0;right:0;bottom:20px;text-align:center;font:700 46px Caveat,cursive;color:{C['terra']}}}
.n3{{position:absolute;top:1220px;left:90px;right:90px;background:{C['sageL']};padding:30px 40px;transform:rotate(1.5deg);box-shadow:0 10px 24px rgba(0,0,0,.18);font:700 50px/1.2 Caveat,cursive;color:{C['ink']};text-align:center}}
.url{{color:#fff;text-shadow:0 2px 6px rgba(0,0,0,.5)}}</style>
<div class="n1"><span class="tape" style="left:-40px;top:-14px;transform:rotate(-25deg)"></span><span class="tape" style="right:-40px;top:-14px;transform:rotate(25deg)"></span><div class="h">{p['head']}</div><div class="s">{p['sub']}</div></div>
<div class="n2"><span class="tape" style="left:90px;top:-24px"></span><div>{p['note']}</div></div>
<div class="pol"><span class="tape" style="left:170px;top:-22px"></span><div class="pic img" style="background-image:url({ph(p['slug'])});background-position:{p.get('pos','center')}"></div><div class="cap">{E(p['cap'])}</div></div>
<div class="n3">{p['tip']}</div>{URL}'''

# 9. food-niche style: two photos, text band in the middle (white edges, script word + bold title)
def duo(p):
    a, b = p['photos']; bg = p.get('bg', C['cream'])
    return f'''<style>{BASE}body{{background:#fff}}.p{{position:absolute;left:24px;right:24px;height:{p.get('ph',540)}px;border-radius:8px}}
.m{{position:absolute;left:0;right:0;top:{p.get('ph',540)+40}px;bottom:{p.get('ph',540)+40}px;background:{bg};display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 50px}}
.sc{{font:700 74px/1 "Dancing Script",cursive;color:{p.get('scc',C['terra'])}}}.h{{font:900 {p.get('fs',86)}px/1 "Playfair Display",serif;color:{p.get('hc',C['ink'])};text-transform:uppercase;margin:8px 0 14px}}
.s{{font:900 26px Lato;letter-spacing:.2em;color:{p.get('sc',C['sage'])}}}.url{{bottom:auto;top:{p.get('ph',540)+56}px;font-size:0}}
.u2{{position:absolute;left:0;right:0;bottom:50px;text-align:center;font:900 22px Lato;letter-spacing:.2em;color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.75)}}</style>
<div class="p img" style="top:24px;background-image:url({ph(a)});background-position:{p.get('pa','center')}"></div>
<div class="p img" style="bottom:24px;background-image:url({ph(b)});background-position:{p.get('pb','center')}"></div>
<div class="m"><div class="sc">{p['script']}</div><div class="h">{p['head']}</div><div class="s">{p['sub']}</div></div><div class="u2">ISLAMICPARENTING101.COM</div>'''

S = dict(blob=blob, pills=pills, cheat=cheat, ages=ages, arch=arch, card=card, retro=retro, board=board, duo=duo)
PINS = [
 dict(name='yelling-blob', style='blob', slug='how-to-stop-yelling-at-your-kids', board='gentle', kick='GENTLE MUSLIM PARENTING',
      head='Calm Before You Correct', sub='How to stop yelling, the Sunnah way',
      steps=[('pause', 'Pause and seek refuge in Allah'), ('down', 'Change your position, sit down'), ('heart', 'Correct gently, then reconnect')],
      title='How to Stop Yelling at Your Kids | 3 Sunnah Steps to Stay Calm',
      desc='Want to stop yelling at your kids? Three gentle Sunnah steps to calm down before you correct: pause and seek refuge in Allah, change your position, then correct gently and reconnect.'),
 dict(name='discipline-pills', style='pills', slug='how-to-discipline-a-child-in-islam', board='gentle',
      head='Gentle Discipline', sub='Tools that actually work, the Islamic way',
      items=['Set clear, simple rules together', 'Notice the good out loud', 'Offer two good choices', 'Use a calm-down space', 'Say “no” kindly and mean it'],
      foot='Teach, don’t hurt.',
      title='Gentle Discipline in Islam | 5 Tools That Actually Work',
      desc='How to discipline a child in Islam without hitting or shouting: five gentle and firm tools that work, from clear rules and noticing the good to calm-down spaces and kind, firm “no”s.'),
 dict(name='tantrum-cheat', style='cheat', slug='toddler-tantrums-islamic-parenting', board='gentle',
      head='Tantrum Cheat Sheet', sub='What to say when your toddler melts down',
      rows=[('“Stop crying right now!”', '“You’re really upset. I’m here.”'), ('“You’re being ridiculous.”', '“That felt so big for you.”'),
            ('“No treats ever if you don’t stop!”', '“When you’re calm, we’ll choose what to do next.”'), ('“Good Muslims don’t scream.”', '“We use gentle voices. Let’s practise together.”'),
            ('“Why can’t you be like your cousin?”', '“You’re having a hard time. I love you.”')],
      title='Toddler Tantrum Cheat Sheet | What to Say Instead',
      desc='A toddler tantrum cheat sheet for Muslim moms: five things we often say in the heat of a meltdown, and calm, loving words to try instead. Stay, soothe and wait, then reconnect and teach.'),
 dict(name='sleep-ages', style='ages', slug='how-much-sleep-does-my-child-need', board='mom',
      head='Sleep by Age', sub='Hours per 24 hours, naps included',
      rows=[('moon', 'Babies 4–12 months', '12–16 hours'), ('star', 'Toddlers 1–2 years', '11–14 hours'), ('heart', 'Preschool 3–5 years', '10–13 hours'),
            ('moon', 'School age 6–12 years', '9–12 hours'), ('star', 'Teens 13–18 years', '8–10 hours')],
      src='Ranges from the AASM (2016), endorsed by the AAP',
      title='How Much Sleep Does a Child Need? Simple Sleep Chart by Age',
      desc='How much sleep does a child need? A simple sleep chart by age, from babies to teens, with naps included, plus a gentle Muslim bedtime routine that also makes Fajr easier.'),
 dict(name='fajr-ages', style='ages', slug='get-kids-up-for-fajr', board='salah', pad=36,
      head='Fajr by Age', sub='What is realistic, and what helps',
      rows=[('moon', 'Toddlers 1–4', 'No pressure: pray near them'), ('star', 'Ages 5–7', 'Fajr with Mama/Baba on weekends'), ('heart', 'Ages 8–10', 'An alarm they choose + a buddy'),
            ('moon', 'Ages 11–13', 'Earlier bedtime + family routine'), ('star', 'Teens', 'Own it: support, don’t nag')],
      title='Fajr by Age | How to Wake Kids for Fajr Without a Fight',
      desc='What is realistic for Fajr at every age, from toddlers to teens, and what actually helps: earlier sleep, weekend Fajr with Mama or Baba, an alarm they choose and a gentle two-week plan.'),
 dict(name='burnout-arch', style='arch', slug='muslim-mom-burnout', board='mom', pos='30% center',
      head='Tired Mama', sub='Finding calm in the chaos of motherhood', tag='9 gentle ways to recover from burnout',
      title='Muslim Mom Burnout | 9 Gentle Ways to Find Calm Again',
      desc='Feeling burned out as a Muslim mom? Nine gentle ways to recover: lower the bar on purpose, protect your sleep, ask for specific help, take 10 minutes that are only yours and make worship lighter, not heavier.'),
 dict(name='phrases-card', style='card', slug='phrases-every-child-needs-to-hear', board='gentle', pos='center 35%',
      kick='GENTLE MUSLIM PARENTING', head='5 Phrases Every Child Needs to Hear', tag='SAVE FOR LATER',
      items=['I’m so glad Allah gave you to me.', 'Everyone makes mistakes. Let’s fix it together.', 'It’s okay to feel that way.', 'Allah is always with you.', 'I believe in you.'],
      title='5 Phrases Every Muslim Child Needs to Hear',
      desc='Five short phrases every child needs to hear from a Muslim parent, words that build faith, confidence and connection, plus phrases to retire and how to make kind words a daily habit.'),
 dict(name='fajr-retro', style='retro', slug='get-kids-up-for-fajr', board='salah', pos='center 40%',
      head='Fajr Without the Fight', ribbon='A gentle wake-up routine', sub='Sleep earlier, wake softly and make the dawn feel special',
      title='How to Get Kids Up for Fajr | A Gentle Wake-Up Routine',
      desc='How to get kids up for Fajr without shouting: start the night before, wake them softly the Sunnah way, make dawn feel special and follow a simple two-week plan that builds the habit.'),
 dict(name='salah-board', style='board', slug='teaching-salah-by-age', board='salah',
      head='Teaching Salah by Age', sub='Love before rules, step by step', note='0–3: let them be near.<br>4–6: make it playful.',
      cap='love before rules', tip='7–9: build the habit gently. 10+: help them own it.',
      title='Teaching Salah by Age | A Gentle Guide for Muslim Parents',
      desc='Teaching salah by age, gently: let toddlers be near, make it playful at 4 to 6, build the habit at 7 to 9 and help older children and teens own their prayer, with love before rules.'),
 dict(name='recipes-duo', style='duo', slug='easy-ramadan-recipes-for-families', board='ramadan',
      photos=['easy-ramadan-recipes-for-families', 'ramadan-meal-plan-with-kids'], script='easy & family-friendly', head='Ramadan Recipes', sub='SUHOOR · IFTAR · KIDS CAN HELP',
      title='Easy Ramadan Recipes for Families | Suhoor and Iftar Ideas',
      desc='Easy Ramadan recipes for the whole family: filling suhoor ideas, a gentle iftar and simple dishes the kids can help make, so you spend less time in the kitchen and more time together.'),
 dict(name='lunchbox-duo', style='duo', slug='halal-lunchbox-ideas-for-kids', board='printables', bg=C['sage'], scc=C['musL'], hc='#fff', sc=C['cream'],
      photos=['halal-lunchbox-ideas-for-kids', 'easy-ramadan-recipes-for-families'], script='no more uneaten sandwiches', head='40 Halal Lunchbox Ideas', fs=80, sub='+ FREE WEEKLY PLANNER',
      title='40 Halal Lunchbox Ideas for Kids + Free Weekly Planner',
      desc='Forty halal lunchbox ideas for school: wraps, warm flask meals, no-sandwich lunches and easy extras, with a five-part lunchbox formula and a free printable weekly planner.'),
 dict(name='mealplan-duo', style='duo', slug='ramadan-meal-plan-with-kids', board='ramadan', bg=C['terra'], scc=C['musL'], hc='#fff', sc=C['blush'],
      photos=['ramadan-meal-plan-with-kids', 'ramadan-family-routine'], script='a calm sample week', head='Ramadan Meal Plan', sub='FOR BUSY MUSLIM FAMILIES',
      title='Ramadan Meal Plan for Busy Families | A Calm Sample Week',
      desc='A Ramadan meal plan for busy Muslim families: four simple rules, slow-energy suhoor, a light iftar, batch cooking tips and a sample week that won’t wear you out.'),
 dict(name='ibadah-duo', style='duo', slug='no-time-for-ibadah-as-a-mom', board='mom',
      photos=['no-time-for-ibadah-as-a-mom', 'praying-with-kids-around-you'], script='for busy moms', head='Small Ibadah, Big Love', fs=80, sub='WORSHIP IN THE MIDDLE OF MOTHERHOOD',
      title='No Time for Ibadah as a Mom? Small Acts of Worship That Count',
      desc='No time for ibadah as a busy mom? Small acts of worship that fit into real days with little ones: dhikr while you work, short du’as, intention in your chores and gentle ways to pray with kids around.'),
]

def render(p, out, tmp):
    src = os.path.join(tmp, p['name'] + '.html')
    open(src, 'w', encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8">{FONTS}</head><body>{S[p["style"]](p)}</body></html>')
    png = os.path.join(tmp, p['name'] + '.png')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--virtual-time-budget=8000',
                    '--window-size=1000,1500', f'--screenshot={png}', 'file:///' + src.replace(os.sep, '/')], check=True, capture_output=True)
    Image.open(png).convert('RGB').save(os.path.join(out, p['name'] + '.jpg'), quality=86)

def queue():
    """Insert new pins among the unposted ones, spaced out (not all at the end). Never moves posted pins."""
    path = os.path.join(ROOT, 'docs', 'pin-queue.json'); q = json.load(open(path, encoding='utf-8'))
    L = q['pins']; have = {e['title'] for e in L}
    B = {x['board']: x['board_id'] for x in L if x['board_id']}
    new = [p for p in PINS if p['title'] not in have]
    start = int(os.environ.get('FIRST_UNPOSTED', len(L)))  # index of the first pin not yet posted
    for k, p in enumerate(new):
        e = {'board_id': B[p['board']], 'board': p['board'], 'title': p['title'][:100], 'image': f"{SITE}/pins/inspired/{p['name']}.jpg",
             'link': f"{SITE}/{p['slug']}.html", 'description': p['desc'] + ' Save this pin and read the full guide at islamicparenting101.com.'}
        L.insert(min(len(L), start + 2 + k * 4), e)  # about one new pin per day, mixed with the rest
    for i, e in enumerate(L, 1): e['n'] = i; e['day'] = (i - 1) // 5 + 1
    t = [e['title'] for e in L]; assert len(set(t)) == len(t), 'dup title'
    d = [e['description'] for e in L]; assert len(set(d)) == len(d), 'dup description'
    json.dump(q, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(len(L), 'pins in queue')

if __name__ == '__main__':
    out = os.path.join(ROOT, 'pins', 'inspired'); os.makedirs(out, exist_ok=True)
    names = [a for a in sys.argv[1:] if not a.startswith('--')]
    with tempfile.TemporaryDirectory() as tmp:
        for p in PINS:
            if not names or p['name'] in names: render(p, out, tmp); print('wrote', p['name'])
    if '--queue' in sys.argv: queue()
