"""Creative pin layouts (different formats) with free Pexels photos from img/stock/. python3 tools/pin_creative.py"""
import os, sys, json, html, tempfile, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import featured as F
C = F.C
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = lambda n: n if isinstance(n, str) else 'file:///' + os.path.join(ROOT, 'img', 'stock', f'pexels-{n}.jpg').replace(chr(92), '/')
FL = lambda n: 'file:///' + os.path.join(ROOT, 'img', 'pins', n)
BR, TE, MU, SA, BL, CR = C['brown'], C['terra'], C['mustard'], C['sage'], C['blush'], C['cream']
E = html.escape
BASE = f'<!doctype html><html><head><meta charset="utf-8">{F.FONTS}<style>*{{margin:0;box-sizing:border-box}}html,body{{width:1000px;height:1500px;overflow:hidden}}body{{position:relative;font-family:Lato,sans-serif;background:{CR}}}h1,.pf{{font-family:"Playfair Display",serif;font-weight:800;text-wrap:balance}}.url{{font-weight:900;letter-spacing:.22em;text-transform:uppercase;text-align:center}}.btn{{font-weight:900;text-align:center;border-radius:80px;box-shadow:0 7px 0 rgba(0,0,0,.2)}}</style></head><body>%s</body></html>'

def lantern(kick, head, sub, cta, photo=2233416):
    """1. dark moody full-bleed + gold type (curiosity / seasonal)"""
    return BASE % f'''<div style="position:absolute;inset:0;background:url({S(photo)}) 50% 50%/auto 100% no-repeat,#0b0705"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,4,2,.78) 0%,rgba(8,4,2,.25) 38%,rgba(8,4,2,.1) 55%,rgba(8,4,2,.85) 100%)"></div>
<div style="position:absolute;left:70px;right:70px;top:90px;text-align:center"><div style="color:{MU};font-weight:900;letter-spacing:.26em;font-size:32px">{E(kick)}</div>
<h1 style="font-size:136px;line-height:1.0;color:#FFF4DF;margin-top:26px;text-shadow:0 4px 28px rgba(0,0,0,.75),0 0 3px rgba(0,0,0,.6)">{head}</h1></div>
<div style="position:absolute;left:70px;right:70px;bottom:70px;text-align:center"><div style="font-size:54px;font-weight:800;line-height:1.22;color:#FFF4DF;text-shadow:0 3px 14px rgba(0,0,0,.8)">{E(sub)}</div>
<div class="btn" style="background:{MU};color:{BR};font-size:50px;padding:34px;margin-top:36px">{E(cta)}</div>
<div class="url" style="font-size:28px;color:{MU};margin-top:26px;text-shadow:0 2px 8px rgba(0,0,0,.8)">islamicparenting101.com</div></div>'''

def versus(photo, pos, kick, head, rows, cta):
    """2. instead-of / try-this split table under a photo band"""
    r = ''
    for a, b in rows:
        r += (f'<div style="display:flex;margin:16px 0;border-radius:26px;overflow:hidden;box-shadow:0 6px 0 rgba(0,0,0,.1)">'
              f'<div style="flex:1;background:#EBD7CE;padding:26px 26px"><div style="font-size:25px;font-weight:900;letter-spacing:.12em;color:{TE}">INSTEAD OF</div><div style="font-size:45px;font-weight:900;line-height:1.1;color:{BR};margin-top:8px;text-decoration:line-through;text-decoration-color:{TE}">{E(a)}</div></div>'
              f'<div style="flex:1.1;background:{SA};padding:24px 26px"><div style="font-size:25px;font-weight:900;letter-spacing:.12em;color:#E8F3E8">TRY</div><div style="font-size:45px;font-weight:900;line-height:1.1;color:#fff;margin-top:8px">{E(b)}</div></div></div>')
    return BASE % f'''<div style="position:absolute;left:0;top:0;width:1000px;height:540px;background:url({S(photo)}) {pos}/cover"></div>
<div style="position:absolute;left:0;top:0;width:1000px;height:540px;background:linear-gradient(180deg,rgba(0,0,0,.35),rgba(0,0,0,.2) 40%,rgba(0,0,0,.65))"></div>
<div style="position:absolute;left:60px;top:44px;background:{CR};color:{TE};font-weight:900;letter-spacing:.18em;font-size:28px;padding:14px 30px;border-radius:40px">{E(kick)}</div>
<div style="position:absolute;left:50px;right:50px;top:140px;text-align:center"><h1 style="font-size:104px;line-height:1.0;color:#fff;text-shadow:0 4px 22px rgba(0,0,0,.8),0 0 3px rgba(0,0,0,.6)">{E(head)}</h1></div>
<div style="position:absolute;left:45px;right:45px;top:590px">{r}
<div class="btn" style="background:{TE};color:#fff;font-size:46px;padding:30px;margin-top:26px">{E(cta)}</div>
<div class="url" style="font-size:26px;color:{SA};margin-top:22px">islamicparenting101.com</div></div>'''

def scrapbook(photo, kick, head, items, cta):
    """3. tilted photo with tape + ruled paper note checklist on blush"""
    li = ''.join(f'<div style="display:flex;gap:18px;align-items:center;padding:14px 0;border-bottom:2px dashed #E6CDBE"><span style="flex:0 0 52px;height:52px;border:5px solid {SA};border-radius:10px;display:inline-block"></span><span style="font-size:48px;font-weight:900;color:{BR};line-height:1.1">{E(t)}</span></div>' for t in items)
    return BASE.replace(f'background:{CR}', f'background:{BL}') % f'''<div style="position:absolute;inset:0;background:url({FL("floral-tr.png")}) right top/260px auto no-repeat,url({FL("floral-bl.png")}) left bottom/260px auto no-repeat"></div>
<div style="position:absolute;left:90px;top:60px;width:480px;height:500px;background:#fff;padding:22px 22px 80px;transform:rotate(-4deg);box-shadow:0 18px 40px rgba(60,35,20,.3)"><div style="width:100%;height:100%;background:url({S(photo)}) center/cover"></div></div>
<div style="position:absolute;left:300px;top:50px;width:170px;height:50px;background:rgba(217,169,74,.75);transform:rotate(-4deg)"></div>
<div style="position:absolute;right:70px;top:140px;width:300px;transform:rotate(5deg);background:{MU};padding:26px;box-shadow:0 12px 26px rgba(60,35,20,.3)"><div style="font-weight:900;letter-spacing:.14em;font-size:28px;color:{BR}">{E(kick)}</div></div>
<div style="position:absolute;left:100px;right:100px;top:640px;background:#FFFBF4;border-radius:14px;padding:34px 44px 36px;transform:rotate(1deg);box-shadow:0 16px 34px rgba(60,35,20,.25)">
<h1 style="font-size:88px;line-height:1.0;color:{TE}">{E(head)}</h1><div style="margin-top:12px">{li}</div>
<div class="btn" style="background:{SA};color:#fff;font-size:44px;padding:28px;margin-top:24px">{E(cta)}</div></div>
<div class="url" style="position:absolute;left:0;right:0;bottom:30px;font-size:26px;color:{TE}">islamicparenting101.com</div>'''

def collage(photos, kick, num, head, items, cta):
    """4. 3-photo tile collage, giant number + numbered sticker list"""
    t = ''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:30px;border:8px solid #fff;background:url({S(p)}) center/cover;box-shadow:0 10px 24px rgba(60,35,20,.25)"></div>' for p, (x, y, w, h) in zip(photos, [(40, 40, 450, 510), (510, 40, 450, 245), (510, 305, 450, 245)]))
    cols = [TE, SA, MU, '#4E7388', TE]
    li = ''.join(f'<div style="display:flex;align-items:center;gap:22px;margin:9px 0"><span style="flex:0 0 72px;height:72px;border-radius:50%;background:{cols[i%5]};color:{BR if cols[i%5]==MU else "#fff"};font:900 40px Lato;display:flex;align-items:center;justify-content:center">{i+1}</span><span style="font-size:48px;font-weight:900;color:{BR};line-height:1.1">{E(x)}</span></div>' for i, x in enumerate(items))
    return BASE % f'''{t}<div style="position:absolute;left:0;right:0;top:560px;text-align:center"><div style="display:inline-block;background:{TE};color:#fff;font-weight:900;letter-spacing:.16em;font-size:30px;padding:14px 32px;border-radius:40px;margin-top:20px">{E(kick)}</div>
<div style="display:flex;align-items:center;justify-content:center;gap:24px;margin-top:20px"><span class="pf" style="font-size:270px;line-height:.9;color:{MU}">{E(num)}</span><h1 style="font-size:98px;line-height:.98;color:{BR};text-align:left;max-width:560px">{E(head)}</h1></div></div>
<div style="position:absolute;left:70px;right:70px;top:940px">{li}<div class="btn" style="background:{SA};color:#fff;font-size:44px;padding:24px;margin-top:20px">{E(cta)}</div></div>
<div class="url" style="position:absolute;left:0;right:0;bottom:24px;font-size:26px;color:{TE}">islamicparenting101.com</div>'''

PINS = {
 'creative-lantern-ramadan': lantern('RAMADAN IS COMING', 'Ramadan Is Coming.<br>Do You Have a Plan?', 'A calm, joyful Ramadan with kids starts now', 'Get the free Ramadan guide →'),
 'creative-instead-of-yelling': versus(6157226, '50% 55%', 'GENTLE PARENTING', 'Instead of Yelling…', [('"Stop it right now!"', 'Get low, say it calmly'), ('Counting to three', 'Offer two choices'), ('Shouting from the kitchen', 'Walk over and connect')], 'Read the 7 Sunnah steps →'),
 'creative-scrapbook-morning': scrapbook(9579261, 'CALM MORNING', 'A Calm Fajr Morning', ['Clothes ready the night before', 'Wake gently, no shouting', 'Pray together, 2 minutes', 'Praise the effort'], 'Read the gentle fajr plan →'),
 'creative-collage-phrases': collage([5608541, 7494475, 6157226], 'EVERY MUSLIM CHILD', '4', 'Phrases to Say Tonight', ['"I love you"', '"I\'m proud of you"', '"I\'m sorry. Let\'s fix it"', '"Allah loves you"'], 'Read all 10 phrases →'),
}
if __name__ == '__main__':
    d = tempfile.mkdtemp(); os.makedirs(os.path.join(ROOT, 'pins', 'creative'), exist_ok=True); jobs = []
    for n, h in PINS.items():
        src = os.path.join(d, n + '.html'); open(src, 'w', encoding='utf-8').write(h)
        jobs.append({'src': src, 'out': os.path.join(ROOT, 'pins', 'creative', n + '.jpg'), 'w': 1000, 'h': 1500})
    json.dump(jobs, open(os.path.join(d, 'j.json'), 'w'))
    subprocess.run(['node', os.path.join(ROOT, 'tools/render_images.js'), os.path.join(d, 'j.json')], check=True)
