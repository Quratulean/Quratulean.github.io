"""Photo-led professional pins using the owner's profile photo (img/profile.jpg). Output pins/photo/*.jpg
python3 tools/pin_photo.py"""
import os, sys, json, html, tempfile, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import featured as F
C = F.C
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POS = '55% 22%'
P = 'file:///' + os.path.join(ROOT, 'img', 'profile.jpg').replace('\\', '/')
FL = lambda n: 'file:///' + os.path.join(ROOT, 'img', 'pins', n)
BR, TE, MU, SA, BL, CR = C['brown'], C['terra'], C['mustard'], C['sage'], C['blush'], C['cream']
BASE = f'<!doctype html><html><head><meta charset="utf-8">{F.FONTS}<style>*{{margin:0;box-sizing:border-box}}html,body{{width:1000px;height:1500px;overflow:hidden}}body{{position:relative;font-family:Lato,sans-serif;background:{CR}}}h1{{font-family:"Playfair Display",serif;font-weight:800;text-wrap:balance}}.cta{{background:{TE};color:#fff;font-weight:900;text-align:center;border-radius:80px;box-shadow:0 7px 0 rgba(0,0,0,.18)}}.url{{font-weight:900;letter-spacing:.22em;text-transform:uppercase;text-align:center}}</style></head><body>%s</body></html>'

def li(items, cols, GAP=13, FS=37):
    o = ''
    for i, t in enumerate(items):
        c = cols[i % len(cols)]
        o += (f'<div style="display:flex;align-items:center;gap:22px;margin:{GAP}px 0"><span style="flex:0 0 70px;height:70px;border-radius:50%;background:{c};color:{BR if c==MU else "#fff"};font:900 32px Lato;display:flex;align-items:center;justify-content:center">{i+1}</span>'
              f'<span style="font-size:{FS}px;font-weight:800;line-height:1.18;color:{BR}">{html.escape(t)}</span></div>')
    return o

def photo_top(kick, head, items, cta):
    """photo on top, cream card slides up over it"""
    return BASE % (f'''<div style="position:absolute;left:0;top:0;width:1000px;height:900px;background:url({P}) {POS}/cover"></div>
<div style="position:absolute;left:0;top:0;width:1000px;height:900px;background:linear-gradient(180deg,rgba(0,0,0,.05) 50%,rgba(0,0,0,.18))"></div>
<div style="position:absolute;left:50px;top:50px;background:{TE};color:#fff;font-weight:900;letter-spacing:.2em;font-size:22px;padding:12px 28px;border-radius:40px">{html.escape(kick)}</div>
<div style="position:absolute;left:40px;right:40px;top:690px;bottom:0;background:{CR};border-radius:56px 56px 0 0;padding:48px 56px 0;box-shadow:0 -14px 40px rgba(0,0,0,.18)">
<h1 style="font-size:92px;line-height:1.02;color:{TE};text-align:center">{html.escape(head)}</h1>
<div style="width:120px;height:7px;background:{MU};border-radius:4px;margin:26px auto 16px"></div>
{li(items,[TE,SA,MU],20,42)}
<div class="cta" style="font-size:42px;padding:32px;margin-top:34px">{html.escape(cta)}</div>
<div class="url" style="font-size:23px;color:{SA};margin-top:30px">islamicparenting101.com</div></div>''')

def photo_full(kick, head, sub, cta):
    """full-bleed photo, big headline over dark gradient"""
    return BASE % (f'''<div style="position:absolute;inset:0;background:url({P}) 62% 0%/auto 100% no-repeat,{BR}"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(40,24,16,.0) 38%,rgba(40,24,16,.78) 70%,rgba(40,24,16,.92))"></div>
<div style="position:absolute;left:60px;top:60px;background:{CR};color:{TE};font-weight:900;letter-spacing:.2em;font-size:22px;padding:12px 28px;border-radius:40px">{html.escape(kick)}</div>
<div style="position:absolute;left:70px;right:70px;top:760px;text-align:center">
<h1 style="font-size:98px;line-height:1.02;color:#fff;text-shadow:0 4px 24px rgba(0,0,0,.35)">{head}</h1>
<div style="font-size:42px;font-weight:700;line-height:1.28;color:#F6E4D0;margin-top:34px">{html.escape(sub)}</div>
<div class="cta" style="font-size:40px;padding:30px;margin-top:46px;background:{MU};color:{BR}">{html.escape(cta)}</div>
<div class="url" style="font-size:21px;color:#F6E4D0;margin-top:30px">islamicparenting101.com</div></div>''')

def arch(kick, head, items, cta):
    """arched window photo (mihrab shape) on blush with florals, list under"""
    return BASE.replace(f'background:{CR}', f'background:{BL}') % (f'''<div style="position:absolute;inset:0;background:url({FL("floral-tl.png")}) left top/230px auto no-repeat,url({FL("floral-tr.png")}) right top/230px auto no-repeat,url({FL("floral-bl.png")}) left bottom/230px auto no-repeat,url({FL("floral-br.png")}) right bottom/230px auto no-repeat"></div>
<div style="position:absolute;left:50%;transform:translateX(-50%);top:60px;width:520px;height:640px;border-radius:260px 260px 26px 26px;border:10px solid {CR};background:url({P}) 60% 18%/cover;box-shadow:0 14px 34px rgba(60,35,20,.28)"></div>
<div style="position:absolute;left:150px;right:150px;top:740px;text-align:center">
<div style="font-weight:900;letter-spacing:.2em;font-size:22px;color:{TE}">{html.escape(kick)}</div>
<h1 style="font-size:84px;line-height:1.02;color:{BR};margin-top:14px">{html.escape(head)}</h1>
<div style="margin-top:16px;text-align:left">{li(items,[TE,MU,SA],18,40)}</div>
<div class="cta" style="font-size:40px;padding:30px;margin-top:28px;background:{SA}">{html.escape(cta)}</div>
<div class="url" style="font-size:22px;color:{TE};margin-top:26px">islamicparenting101.com</div></div>''')

STOCK = lambda n: 'file:///' + os.path.join(ROOT, 'img', 'stock', n)
def with_photo(url, fn, *a, pos='55% 22%'):
    global P, POS
    old, P, POS = P, url, pos
    try: return fn(*a)
    finally: P = old

PINS_OLD_UNUSED = lambda: {
 'photo-calm-after-yelling': photo_top('GENTLE ISLAMIC PARENTING', 'You Yelled. Now What?', ['Pause and breathe first', 'Say sorry to your child', 'Repair with a hug and a duʿa'], 'Read the gentle repair steps →'),
 'photo-burnout': photo_full('MUSLIM MOM BURNOUT', 'Tired Muslim Mom?<br>You Are Not Failing.', 'Rest without guilt. 9 gentle ways to recover', 'Read the guide →'),
 'photo-salah-by-age': arch('TEACH SALAH BY AGE', 'A Gentle Salah Plan', ['Ages 1-3: they watch you pray', 'Ages 4-6: short joyful practice', 'Ages 7+: a calm daily routine'], 'Read the free guide →'),
}
PINS = {
 'stock-quran-at-home': with_photo(STOCK('pexels-33488815.jpg'), photo_top, 'TEACH QURAN AT HOME', 'Teach Quran at Home', ['Start with 10 calm minutes', 'Make it a daily habit, not a fight', 'Praise effort, not perfection'], 'Read the gentle routine \u2192', pos='50% 92%'),
 'stock-ramadan-iftar': with_photo(STOCK('pexels-20488301.jpg'), photo_top, 'RAMADAN WITH KIDS', 'Ramadan Routine That Works', ['Plan suhoor and iftar ahead', 'Keep the days gentle and short', 'Make it joyful for the kids'], 'Get the free Ramadan guide \u2192'),
}
if __name__ == '__main__':
    d = tempfile.mkdtemp(); os.makedirs(os.path.join(ROOT, 'pins', 'photo'), exist_ok=True); jobs = []
    PINS.update(PINS_OLD) if False else None
    for n, h in PINS.items():
        src = os.path.join(d, n + '.html'); open(src, 'w', encoding='utf-8').write(h)
        jobs.append({'src': src, 'out': os.path.join(ROOT, 'pins', 'photo', n + '.jpg'), 'w': 1000, 'h': 1500})
    json.dump(jobs, open(os.path.join(d, 'j.json'), 'w'))
    subprocess.run(['node', os.path.join(ROOT, 'tools/render_images.js'), os.path.join(d, 'j.json')], check=True)
