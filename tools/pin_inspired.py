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

# 10. dense cheat sheet (13 Dec 2026 data: 12-40 item illustrated sheets are the most-saved advice pins in the niche)
def sheet(p):
    H = p.get('h', 2100); cols = p.get('cols', 2)
    tints = [(C['terra'], C['terraL']), (C['sage'], C['sageL']), (C['mus'], C['musL']), ('#B5677A', C['blush']), (C['ink'], C['cream2'])]
    n = 0; secs = ''
    for i, (lab, items) in enumerate(p['sections']):
        dk, lt = tints[i % 5]; boxes = ''
        for it in items:
            n += 1; boxes += f'<div class="bx" style="background:{lt}"><span class="nm" style="background:{dk}">{n}</span><span>{E(it)}</span></div>'
        secs += f'<div class="sec"><div class="sh" style="color:{dk}"><i style="background:{dk}"></i>{E(lab)}<i style="background:{dk}"></i></div><div class="gr">{boxes}</div></div>'
    swaps = ''
    if p.get('swaps'):
        rows = ''.join(f'<div class="sw"><div class="so">{E(a)}</div><div class="ar">&rarr;</div><div class="sn">{E(b)}</div></div>' for a, b in p['swaps'])
        swaps = f'<div class="sec"><div class="sh" style="color:{C["terra"]}"><i style="background:{C["terra"]}"></i>{E(p.get("swaplab","INSTEAD OF \u2192 TRY"))}<i style="background:{C["terra"]}"></i></div>{rows}</div>'
    return f"""<style>{BASE}html,body{{height:{H}px}}body{{background:{C['cream']}}}
.top{{background:{C['terra']};padding:56px 50px 44px;text-align:center;position:relative}}.k{{font:900 24px Lato;letter-spacing:.26em;color:{C['musL']}}}
.h{{font:900 {p.get('fs',92)}px/1 "Playfair Display",serif;color:#fff;margin:14px 0 10px}}.s{{font:700 italic 32px Lato;color:#fff;opacity:.95}}
.sv{{position:absolute;right:34px;bottom:-30px;background:{C['mus']};color:{C['ink']};font:900 22px Lato;letter-spacing:.1em;padding:14px 22px;border-radius:40px;transform:rotate(-4deg)}}
.body{{padding:34px 40px 0}}.sec{{margin-bottom:{p.get('gap',22)}px}}
.sh{{display:flex;align-items:center;gap:16px;font:900 {p.get('shs',30)}px Lato;letter-spacing:.14em;margin-bottom:12px;white-space:nowrap}}.sh i{{flex:1;height:3px;border-radius:2px;opacity:.5}}
.gr{{display:grid;grid-template-columns:repeat({cols},1fr);gap:10px 12px}}
.bx{{display:flex;align-items:center;gap:12px;border-radius:16px;padding:{p.get('bp',11)}px 14px;font:700 {p.get('bs',27)}px/1.15 Lato;color:{C['ink']}}}
.nm{{flex:none;width:{p.get('ns',40)}px;height:{p.get('ns',40)}px;border-radius:50%;color:#fff;font:900 {int(p.get('ns',40)*.5)}px/{p.get('ns',40)}px Lato;text-align:center}}
.sw{{display:flex;align-items:center;gap:10px;margin-bottom:10px}}.so,.sn{{flex:1;border-radius:16px;padding:14px 18px;font:700 26px/1.2 Lato;color:{C['ink']};min-height:96px;display:flex;align-items:center}}
.so{{background:{C['terraL']};font-style:italic}}.sn{{background:#fff;border:3px solid {C['sage']}}}.ar{{font:900 36px Lato;color:{C['terra']}}}
.ft{{position:absolute;left:0;right:0;bottom:78px;text-align:center;font:700 42px "Dancing Script",cursive;color:{C['terra']}}}</style>
<div class="top"><div class="k">{p['kick']}</div><div class="h">{p['head']}</div><div class="s">{p['sub']}</div><div class="sv">SAVE FOR LATER</div></div>
<div class="body">{secs}{swaps}</div><div class="ft">{p.get('foot','')}</div>{URL}"""

# 11. storybook illustration pins (owner's boards: "Raising Independent Kids", "The Power of Play", "Nature-Based Parenting").
# Illustrations are made free in Google Flow (Nano Banana 3, 1:1, watercolour storybook, no text) -> img/illus/<name>.jpg
def il(name): return 'file:///' + os.path.join(ROOT, 'img', 'illus', name + '.jpg').replace(os.sep, '/')
def illus(p):
    bg = p.get('bg', C['cream']); hc = p.get('hc', C['terra']); acc = p.get('acc', C['sage'])
    slab = p.get('font') == 'slab'
    hfont = f'400 {p.get("fs", 100)}px/1 "Alfa Slab One",serif' if slab else f'900 {p.get("fs", 100)}px/1 "Playfair Display",serif'
    stroke = f';-webkit-text-stroke:2px {C["ink"]}' if slab else ''
    cols = [C['terra'], C['sage'], C['mus']]
    sym = (lambda i: str(i + 1)) if p.get('numbered') else (lambda i: '&#10003;')
    li = ''.join(f'<div class="li"><span class="ck" style="background:{cols[i % 3]}">{sym(i)}</span><span>{E(t)}</span></div>' for i, t in enumerate(p['items']))
    pw = p.get('pw', 700)
    return f'''<style>{BASE}body{{background:{bg}}}
.k{{position:absolute;top:70px;left:0;right:0;text-align:center;font:900 25px Lato;letter-spacing:.24em;color:{acc}}}
.h{{position:absolute;top:112px;left:50px;right:50px;text-align:center;font:{hfont};color:{hc};text-transform:uppercase{stroke}}}
.s{{position:absolute;top:{p.get('stop', 330)}px;left:80px;right:80px;text-align:center;font:700 38px/1.25 Lato;color:{C['ink']}}}
.pic{{position:absolute;top:{p.get('ptop', 420)}px;left:{(1000 - pw) // 2}px;width:{pw}px;height:{pw}px;border-radius:{p.get('rad', '36px')};
background:url({il(p['name'])}) center/cover;box-shadow:0 0 0 10px #fff,0 0 0 13px {p.get('ring', C['mus'])}}}
.ls{{position:absolute;top:{p.get('ltop', 1160)}px;left:110px;right:90px}}
.li{{display:flex;align-items:center;gap:22px;font:700 {p.get('ls', 36)}px/1.2 Lato;color:{C['ink']};margin-bottom:{p.get('lg', 18)}px}}
.ck{{flex:none;width:50px;height:50px;border-radius:50%;color:#fff;font:900 28px/50px Lato;text-align:center}}</style>
{blobs(p.get('b1', C['sageL']), p.get('b2', C['musL']), p.get('b3', C['blush']), p.get('b4', C['sageL']))}
<div class="k">{p['kick']}</div><div class="h">{p['head']}</div><div class="s">{p['sub']}</div><div class="pic"></div><div class="ls">{li}</div>{URL}'''


S = dict(blob=blob, pills=pills, cheat=cheat, ages=ages, arch=arch, card=card, retro=retro, board=board, duo=duo, sheet=sheet, illus=illus)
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
 dict(name='screenfree-sheet', style='sheet', h=2100, cols=2, slug='screen-free-activities-for-muslim-kids', board='gentle', bs=25, bp=9, ns=36, gap=16,
      kick='SCREEN-FREE MUSLIM HOME', head='40 Screen-Free Activities', fs=84, sub='by age, from toddlers to teens', foot='Replace, don’t just remove.',
      sections=[('TODDLERS 1–3', ['Water play', 'Sensory bin', 'Pots and spoons band', 'Blanket fort', 'Stickers on paper', 'Washing toys', 'Dance to a nasheed', 'Nature walk']),
                ('PRESCHOOL 3–5', ['Play dough', 'Alphabet hunt', 'Sponge painting', 'Pretend prayer corner', 'Cooking help', 'Sorting games', 'Puppet story time', 'Treasure hunt']),
                ('AGES 6–8', ['Build something', 'Draw a comic', 'Plant seeds', 'Mini du’a book', 'Board games', 'Scavenger hunt', 'Bake together', 'Learn a new skill']),
                ('AGES 9–12', ['Gratitude journal', 'Read a chapter book', 'Arabic calligraphy', 'Family newsletter', 'Cooking night', 'Build a model', 'Sport or swimming', 'Volunteer']),
                ('TEENS 13+', ['Own a project', 'Learn an instrument', 'Walk with a parent', 'Quran study circle', 'Cook a family dish', 'Mentor a child', 'Digital sabbath', 'Plan a family outing'])],
      title='40 Screen-Free Activities for Kids by Age | Muslim Family Cheat Sheet',
      desc='40 screen-free activities for kids by age, from toddler water play to teen projects, on one cheat sheet for Muslim families. Swap screen time for real connection, crafts, cooking and service.'),
 dict(name='ramadan30-sheet', style='sheet', h=2100, cols=2, slug='ramadan-activities-for-muslim-kids', board='ramadan', bs=27, bp=16, ns=40, gap=28,
      kick='RAMADAN WITH KIDS', head='30 Ramadan Activities', fs=86, sub='one small thing a day, by age', foot='One meaningful thing beats five rushed ones.',
      sections=[('AGES 2–5', ['Colour a lantern a night', 'Moon and star stickers', 'Date tasting', 'Night-sky sensory tray', 'Bismillah games', 'Set the iftar table', 'Kindness stars jar', 'Play-dough crescents']),
                ('AGES 6–9', ['A practice fast', 'Good-deeds calendar', 'A du’a a week', 'Word search and colouring', 'Kindness jar', 'Charity box', 'Iftar for a neighbour', 'Prophet story time']),
                ('AGES 10–12', ['A personal Ramadan goal', 'Quran tracker', 'Cook one iftar dish', 'Service project', 'Journal prompts', 'Teach a sibling']),
                ('TEENS 13+', ['Design a family iftar', 'Volunteer or fundraise', 'Teen-led Quran circle', 'Digital detox hour', 'Plan Eid gifts']),
                ('WHOLE FAMILY', ['Weekly family night', 'Countdown to Eid', 'Eid-eve craft'])],
      title='30 Ramadan Activities for Kids by Age | Easy One-a-Day Ideas',
      desc='30 easy Ramadan activities for kids by age, from lantern colouring and date tasting to Quran trackers and teen-led iftars. One small, meaningful activity a day for a calm, joyful Ramadan at home.'),
 dict(name='yelling-sheet', style='sheet', h=2100, cols=1, slug='how-to-stop-yelling-at-your-kids', board='gentle', bs=31, bp=19, ns=46, gap=36,
      kick='GENTLE MUSLIM PARENTING', head='Stop Yelling Cheat Sheet', fs=80, sub='7 Sunnah steps + what to say instead', foot='Fewer, shorter, gentler. Not never.',
      sections=[('THE 7 STEPS', ['Notice your warning signs early', 'Seek refuge in Allah', 'Stay silent for a moment', 'Change your position', 'Cool down with water, or step away', 'Make a short du’a', 'Correct gently, then reconnect'])],
      swaplab='INSTEAD OF SHOUTING \u2192 TRY',
      swaps=[('“How many times do I have to tell you?!”', '“I’ve asked twice. Look at me. What do you need to do now?”'),
             ('“Stop crying right now!”', '“I can see you’re really upset. I’m right here.”'),
             ('“You never listen!”', '“I’ll wait until your eyes are on mine.”'),
             ('“Get in the car NOW!”', '“Two minutes. Bag or water bottle?”'),
             ('“Why are you so naughty?”', '“That choice wasn’t okay. Let’s fix it.”')],
      title='Stop Yelling Cheat Sheet | 7 Sunnah Steps and What to Say Instead',
      desc='A stop-yelling cheat sheet for Muslim moms: the 7 Sunnah steps to calm down before you correct, plus five things to say instead of shouting. Print it and keep it on the fridge.'),
 dict(name='lunchbox-sheet', style='sheet', h=2100, cols=2, slug='halal-lunchbox-ideas-for-kids', board='printables', bs=24, bp=9, ns=34, gap=16,
      kick='HALAL SCHOOL LUNCHES', head='40 Lunchbox Ideas', fs=92, sub='halal, simple and kid-approved', foot='Main + protein + fruit + veg + a small extra.',
      sections=[('WRAPS & SANDWICHES', ['Chicken sweetcorn wrap', 'Hummus carrot wrap', 'Egg mayo triangles', 'Cheese cucumber pinwheels', 'Kofta in pitta', 'Seed butter and banana', 'Tuna sweetcorn roll', 'Halloumi pepper wrap']),
                ('NO-SANDWICH LUNCHES', ['Pasta salad', 'Chicken drumstick and rice', 'Mini snack plate', 'Egg and toast fingers', 'Leftover pizza slice', 'Veg fried rice', 'Chickpea couscous', 'Falafel and hummus', 'Savoury egg muffins', 'Paratha potato roll', 'Chicken noodles', 'Dhal and naan']),
                ('WARM IN A FLASK', ['Chicken veg soup', 'Mild chicken curry', 'Mac and cheese', 'Lentil soup', 'Beef bolognese', 'Khichdi', 'Leftover biryani']),
                ('FRUIT, VEG & EXTRAS', ['Apple slices', 'Clementines', 'Grapes, cut long', 'Veg sticks and hummus', 'Sweetcorn pot', 'Two dates', 'Yoghurt pot', 'Banana oat muffin', 'Plain popcorn', 'Rice cakes', 'Homemade flapjack', 'Dried apricots', 'Fruit cake'])],
      title='40 Halal Lunchbox Ideas for Kids | One-Page School Lunch List',
      desc='40 halal lunchbox ideas for kids on one page: wraps, no-sandwich lunches, warm flask meals and easy fruit and veg extras. Simple school lunches Muslim kids actually eat.'),
 dict(name='duas-sheet', style='sheet', h=1500, cols=2, slug='daily-duas-for-kids', board='dua', bs=30, bp=16, ns=44, gap=26, shs=28,
      kick='DAILY DU’AS FOR KIDS', head='12 Du’a Moments', fs=96, sub='the daily duas to teach, one a week', foot='Say it with them. Praise effort, not accuracy.',
      sections=[('EVERY DAY', ['Waking up', 'Before eating', 'After eating', 'Entering the bathroom', 'Leaving home', 'Getting in the car', 'Sneezing', 'When upset or worried', 'When learning', 'For your parents', 'Before sleeping', 'A du’a for the heart'])],
      swaplab='HOW TO MAKE THEM STICK',
      swaps=[('Attach it to a habit', 'Meals, shoes, bed: the moment is the reminder.'), ('Sing it or tell its story', 'A tune or the story behind it makes it stay.')],
      title='12 Daily Duas for Kids | The Du’a Moments to Teach, One a Week',
      desc='12 daily duas for kids to learn, from waking up and eating to leaving home and bedtime, with a gentle plan to teach one du’a a week. A simple cheat sheet for Muslim parents.'),
 # storybook illustration pins (Google Flow pictures in img/illus/), 14 Dec 2026
 dict(name='siblings-illus', style='illus', slug='sibling-rivalry-islamic-parenting', board='gentle', font='slab', fs=96, numbered=True,
      kick='GENTLE MUSLIM PARENTING', head='Siblings Fighting?', sub='A 5-step calm reset that works', stop=340, ptop=450, pw=600, ltop=1100,
      items=['Calm yourself first', 'Check that everyone is safe', 'Describe, don’t judge', 'Hear each child once', 'Ask them to solve it'],
      title='Siblings Fighting? A 5-Step Calm Reset | Sibling Rivalry in Islam',
      desc='When siblings fight, try this 5-step calm reset: regulate yourself first, check safety, describe without judging, hear each child once and let them solve it. Gentle Islamic parenting with scripts and a 2-week plan.'),
 dict(name='quran-illus', style='illus', slug='teach-quran-to-kids-at-home', board='gentle', fs=96, numbered=True, bg=C['cream2'],
      b1=C['blush'], b2=C['sageL'], b3=C['musL'], b4=C['blush'], hc=C['sage'], acc=C['terra'], ring=C['sage'],
      kick='A GENTLE DAILY ROUTINE', head='Quran at Home', sub='10 calm minutes a day with your kids', stop=240, ptop=340, pw=660, ltop=1060,
      items=['Same time, same cozy spot', 'Begin with Bismillah and a du’a', 'Listen first, then repeat after me', 'Review yesterday’s verses', 'End with warm praise'],
      title='How to Teach Quran to Kids at Home | A Gentle 10-Minute Routine',
      desc='A simple 10 to 15 minute daily Quran routine for kids at home: same time and place, Bismillah and a short du’a, listen first, repeat after me, review, then end with warm praise. Love first, for busy Muslim moms.'),
 dict(name='garden-illus', style='illus', slug='screen-free-activities-for-muslim-kids', board='gentle', font='slab', fs=92, bg=C['musL'],
      b1=C['sageL'], b2=C['cream'], b3=C['blush'], b4=C['cream'], acc=C['terra'], ring=C['sage'],
      kick='SCREEN-FREE PLAY', head='Unplug &amp; Play', sub='Easy screen-free ideas for ages 6 to 8', stop=240, ptop=340, pw=660, ltop=1060,
      items=['Plant seeds and watch them grow', 'Build with blocks or boxes', 'Bake date balls together', 'Draw a comic about their day', 'Go on a backyard scavenger hunt'],
      title='Unplug and Play | Screen-Free Activities for Kids Ages 6 to 8',
      desc='Easy screen-free activities for kids ages 6 to 8: plant seeds, build with boxes, bake date balls, draw a comic of their day and go on a backyard scavenger hunt. 40 ideas by age for Muslim families.'),
 dict(name='allah-illus', style='illus', slug='teach-kids-about-allah', board='dua', fs=84, bg=C['blush'],
      b1=C['cream'], b2=C['musL'], b3=C['sageL'], b4=C['cream'], hc=C['ink'], acc=C['terra'], ring=C['terra'],
      kick='LOVE FIRST, ALWAYS', head='Teach Kids About Allah', sub='5 small habits that grow big love', stop=330, ptop=440, pw=600, ltop=1090,
      items=['Thank Him together every day', 'Make du’a together', 'Notice His creation: stars, rain, plants', 'Read stories of the Prophets', 'Show them mercy at home'],
      title='How to Teach Kids About Allah | 5 Habits That Build Love, Not Fear',
      desc='Teach kids about Allah with love, not fear: thank Him together daily, make du’a together, notice His creation, read stories of the Prophets and show them mercy at home. Gentle words by age for Muslim moms.'),
 dict(name='praying-illus', style='illus', slug='praying-with-kids-around-you', board='salah', fs=84, numbered=True,
      b1=C['musL'], b2=C['blush'], b3=C['sageL'], b4=C['musL'], hc=C['terra'], ring=C['terra'],
      kick='FOR BUSY MOMS', head='Praying With Kids Around', sub='A calm salah routine, step by step', stop=330, ptop=440, pw=600, ltop=1090,
      items=['Pray when the house is calmer', 'Give them their own mat', 'Make a little salah basket', 'Set up the room first', 'Keep your prayer simple'],
      title='Praying With Kids Around You | A Calm Salah Routine for Busy Moms',
      desc='Kids climbing on you during salah? A calm routine for busy Muslim moms: pray when the house is calmer, give them their own mat, make a salah basket, set up the room first and keep your prayer simple.'),
 dict(name='sadaqah-sheet', style='sheet', h=2250, cols=1, slug='teach-kids-about-sadaqah-in-ramadan', board='ramadan', bs=30, bp=16, ns=44, gap=26, shs=28,
      kick='SADAQAH FOR KIDS', head='Teach Kids Sadaqah', fs=96, sub='what to do at every age, plus a 4-week plan', foot='Invite, don’t demand.',
      sections=[('AGES 2–5', ['Drop one coin in the jar', 'Share a snack or a date', 'Smile at someone']),
                ('AGES 6–12', ['Pick a cause together', 'Give from own pocket money', 'Help pack a food bag']),
                ('TEENS', ['Run a small drive', 'Volunteer at an iftar', 'Give in secret']),
                ('THE 4-WEEK PLAN', ['Week 1: notice who needs help', 'Week 2: give kindness', 'Week 3: give something real', 'Week 4: give quietly'])],
      swaplab='WHEN THEY SAY “IT’S MY MONEY”',
      swaps=[('“But it’s MY money!”', 'It is yours, you decide. Would you share one coin?'), ('Refuses to give', 'Offer a choice: which cause, which day.')],
      title='Teach Kids About Sadaqah | Ideas by Age + a 4-Week Ramadan Plan',
      desc='Teach kids about sadaqah with ideas for every age, from toddlers dropping a coin in the jar to teens giving in secret, plus a simple four-week Ramadan giving plan and what to say when they refuse.'),
 dict(name='last10-sheet', style='sheet', h=1600, cols=2, slug='last-10-nights-of-ramadan-with-kids', board='ramadan', bs=26, bp=12, ns=38, gap=20, shs=28,
      kick='LAYLATUL QADR WITH KIDS', head='Last 10 Nights', fs=104, sub='21 calm ideas to do with your kids', foot='Pick three. Ignore the rest.',
      sections=[('MAKE IT SPECIAL', ['Ten-night light', 'Ten paper stars', 'Kid-made prayer corner', 'Pyjama prayer', 'Lamp-light story']),
                ('SMALL WORSHIP', ['Teach the one du\u2019a', 'A line of Surah al-Qadr', 'Two rak\u2019ahs side by side', 'A du\u2019a list', 'Listen in bed', 'Name a Name of Allah']),
                ('SOFT HEARTS', ['A coin every night', 'The sorry round', 'Card for someone alone', 'Suhoor for someone else', 'Du\u2019a for a friend']),
                ('BIG KIDS + MOM', ['One big night out', 'A teen\u2019s own plan', 'A late walk', 'Mom\u2019s 20 minutes', 'The last-night letter'])],
      title='Last 10 Nights of Ramadan with Kids | 21 Calm Ideas',
      desc='Last 10 nights of Ramadan with kids: 21 calm ideas on one cheat sheet, from a special ten-night light and pyjama prayer to a du\u2019a list, a coin every night and a last-night letter. Pick three and keep it small.'),
 dict(name='last10-arch', style='arch', slug='last-10-nights-of-ramadan-with-kids', board='ramadan', pos='22% center',
      head='Last 10 Nights', sub='a calm plan with kids', tag='What to do at every age',
      title='Last 10 Nights Family Plan: 2 Simple Nights with Kids',
      desc='A last 10 nights of Ramadan family plan with only two kinds of night: a 10-minute even night and a 30-minute odd night. What to do with kids by age, how late they can stay up and what to say when they fade.'),
 dict(name='gooddeeds-pills', style='pills', slug='ramadan-good-deeds-for-kids', board='ramadan',
      head='When They Say No', sub='5 gentle replies for Ramadan good deeds',
      items=['“Before iftar or after?”', '“Pick the slip you like.”', '“I saw that. Now one nobody sees.”', '“Do the smallest one today.”', '“We’ll double up tomorrow.”'],
      foot='Choice, not pressure.',
      title='Ramadan Good Deeds for Kids: 5 Things to Say When They Resist',
      desc='Ramadan good deeds for kids work best without pressure. Five gentle things to say when your child refuses, argues or only wants a reward, from offering a choice of time to the secret deed idea.'),
]

def render(p, out, tmp):
    src = os.path.join(tmp, p['name'] + '.html')
    open(src, 'w', encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8">{FONTS}</head><body>{S[p["style"]](p)}</body></html>')
    png = os.path.join(tmp, p['name'] + '.png')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--virtual-time-budget=8000',
                    f"--window-size=1000,{p.get('h',1500)}", f'--screenshot={png}', 'file:///' + src.replace(os.sep, '/')], check=True, capture_output=True)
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
        pos = min(len(L), start + 2 + k * 4)  # about one new pin per day, mixed with the rest
        while pos < len(L) and any(x['link'] == e['link'] for x in L[max(start, pos - 7):pos + 7]): pos += 1
        L.insert(pos, e)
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
