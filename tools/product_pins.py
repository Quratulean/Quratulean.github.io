"""Planner product pins that show the REAL printable pages (img/shop/ramadan-planner-pages.jpg).
Overwrites pins/product-planner-{a,b,c}.jpg.  usage: python3 tools/product_pins.py"""
import os, sys, json, base64, tempfile, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import featured as F
C = F.C
IMG = 'data:image/jpeg;base64,' + base64.b64encode(open('img/shop/ramadan-planner-pages.jpg', 'rb').read()).decode()
H = lambda s: s
def shell(bg, top, mock, cta, ctabg, ctafg):
    return f'''<!doctype html><html><head><meta charset="utf-8">{F.FONTS}<style>*{{margin:0;box-sizing:border-box}}html,body{{width:1000px;height:1500px;overflow:hidden}}body{{background:{bg};position:relative;font-family:Lato,sans-serif;color:{C['brown']}}}
.mock{{position:absolute;left:50%;transform:translateX(-50%) rotate(-2deg);{mock};border-radius:22px;box-shadow:0 30px 60px rgba(60,35,20,.28);background:url({IMG}) center/cover;border:10px solid #fff}}
.cta{{position:absolute;left:50%;transform:translateX(-50%);bottom:36px;background:{ctabg};color:{ctafg};font-weight:900;font-size:42px;padding:26px 70px;border-radius:70px;white-space:nowrap;box-shadow:0 8px 0 {C['mustard']}}}
.price{{position:absolute;right:60px;top:{'520px'};width:210px;height:210px;border-radius:50%;background:{C['mustard']};color:{C['brown']};display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:900;transform:rotate(8deg);box-shadow:0 10px 24px rgba(0,0,0,.25)}}.price b{{font-family:'Playfair Display',serif;font-size:84px;line-height:1}}.price span{{font-size:26px;letter-spacing:.08em}}
h1{{font-family:'Playfair Display',serif;font-weight:800;text-wrap:balance;line-height:1.05}}</style></head><body>{top}<div class="mock"></div><div class="price"><span>ONLY</span><b>$7</b><span>19 PAGES</span></div><div class="cta">{cta}</div></body></html>'''
A = shell(C['cream'], f'''<div style="position:absolute;top:60px;left:60px;right:60px;text-align:center"><div style="font-weight:900;letter-spacing:.2em;color:{C['terra']};font-size:28px;margin-bottom:16px">PRINTABLE &middot; RAMADAN 2027</div><h1 style="font-size:74px;white-space:nowrap">A calm Ramadan, planned</h1></div>''', 'top:300px;width:700px;height:980px;background-position:center 10%', 'Get the planner &rarr;', C['terra'], '#fff')
B = shell(C['terra'], f'''<div style="position:absolute;top:60px;left:60px;right:60px;text-align:center;color:{C['cream']}"><h1 style="font-size:96px">Ramadan with kids is easier with a plan</h1><div style="font-size:40px;color:{C['blush']};margin-top:20px;font-weight:700">Good-deeds chart &middot; fasting stars &middot; puzzles &middot; du&#39;as</div></div>''', 'top:400px;width:660px;height:900px;background-position:center 10%', 'Get the $7 planner &rarr;', C['mustard'], C['brown'])
Cc = shell(C['blush'], f'''<div style="position:absolute;top:60px;left:70px;right:70px"><div style="font-weight:900;letter-spacing:.2em;color:{C['terra']};font-size:28px">WHAT&#39;S INSIDE</div><h1 style="font-size:84px;margin-top:12px;text-align:left">30 good deeds, fasting stars, word search &amp; more</h1></div>''', 'top:400px;width:660px;height:900px;background-position:center 10%', 'Print it today &rarr;', C['terra'], '#fff')
tmp = tempfile.mkdtemp(); jobs = []
for v, t in (('a', A), ('b', B), ('c', Cc)):
    src = os.path.join(tmp, f'{v}.html'); open(src, 'w', encoding='utf-8').write(t)
    jobs.append({'src': src, 'out': os.path.abspath(f'pins/product-planner-{v}.jpg'), 'w': 1000, 'h': 1500})
json.dump(jobs, open(os.path.join(tmp, 'jobs.json'), 'w'))
subprocess.run(['node', os.path.join(os.path.dirname(__file__), 'render_images.js'), os.path.join(tmp, 'jobs.json')], check=True)
