"""Colourful floral pin demos: curiosity, signs list, age infographic (+ optional animation).
usage: python3 tools/pin_colorful.py            -> pins/demo/*.jpg
       python3 tools/pin_colorful.py video      -> pins/video/demo-curiosity.mp4"""
import os, sys, json, html, tempfile, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import featured as F
C = F.C
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, 'img', 'pins')
BROWN, TERRA, MUST, SAGE, BLUSH, CREAM, BLUE = C['brown'], C['terra'], C['mustard'], C['sage'], C['blush'], C['cream'], '#4E7388'
def fl(n): return 'file:///' + os.path.join(IMG, n).replace('\\', '/')
def florals(size=250):
    return (f'url({fl("floral-tl.png")}) left top / {size}px auto no-repeat,url({fl("floral-tr.png")}) right top / {size}px auto no-repeat,'
            f'url({fl("floral-bl.png")}) left bottom / {size}px auto no-repeat,url({fl("floral-br.png")}) right bottom / {size}px auto no-repeat,')
ANIM = '''<style>@keyframes pop{from{transform:scale(.6);opacity:0}to{transform:none;opacity:1}}
@keyframes rise{from{transform:translateY(60px);opacity:0}to{transform:none;opacity:1}}
@keyframes pulse{from{transform:scale(1)}to{transform:scale(1.06)}}
.a1{animation:rise .8s .2s both}.a2{animation:pop .8s 1s both}.a3{animation:rise .8s 1.8s both}.a4{animation:rise .8s 2.6s both}.a5{animation:rise .8s 3.4s both}.a6{animation:rise .8s 4.2s both}.a7{animation:rise .8s 5s both}
.cta{animation:rise .8s 5.4s both,pulse .8s 6.2s ease-in-out infinite alternate}</style>'''
def shell(bg, body, anim=False, fsize=250):
    return (f'<!doctype html><html><head><meta charset="utf-8">{F.FONTS}<style>*{{margin:0;box-sizing:border-box}}html,body{{width:1000px;height:1500px;overflow:hidden}}'
            f'body{{background:{florals(fsize)}{bg};position:relative;font-family:Lato,sans-serif}}h1{{font-family:"Playfair Display",serif;font-weight:800;text-wrap:balance}}</style>{ANIM if anim else ""}</head><body>{body}</body></html>')
def curiosity(anim=False):
    b = f'''<div style="position:absolute;left:150px;right:150px;top:170px;text-align:center">
<div class="a1" style="display:inline-block;background:{TERRA};color:#fff;font-weight:900;letter-spacing:.2em;font-size:24px;padding:14px 34px;border-radius:50px">GENTLE ISLAMIC PARENTING</div>
<h1 class="a2" style="font-size:150px;line-height:1.0;color:{TERRA};margin-top:60px">You yelled.<br><span style="color:{BROWN}">Now what?</span></h1>
<div class="a3" style="width:140px;height:8px;background:{MUST};border-radius:4px;margin:46px auto 40px"></div>
<div class="a4" style="font-size:46px;font-weight:700;line-height:1.3;color:{BROWN}">The gentle repair steps most moms were never taught</div>
<div class="a5" style="display:flex;gap:16px;justify-content:center;margin-top:56px">
<span style="background:{SAGE};color:#fff;font-weight:900;font-size:30px;padding:16px 30px;border-radius:40px">Sunnah-rooted</span>
<span style="background:{MUST};color:{BROWN};font-weight:900;font-size:30px;padding:16px 30px;border-radius:40px">No guilt</span></div>
<div class="a6 cta" style="background:{SAGE};color:#fff;font-weight:900;font-size:46px;padding:36px;border-radius:80px;margin-top:70px;box-shadow:0 8px 0 rgba(0,0,0,.15)">Read the answer &rarr;</div>
<div class="a7" style="font-weight:900;letter-spacing:.22em;font-size:23px;color:{TERRA};margin-top:44px">ISLAMICPARENTING101.COM</div></div>'''
    return shell(BLUSH, b, anim)
def signs():
    rows = [('You are tired even after resting', TERRA), ('You snap over small things', MUST), ('You feel guilty for resting', SAGE),
            ('Salah feels like one more task', BLUE), ('Small joys have faded', TERRA), ('You feel alone carrying it all', MUST)]
    li = ''
    for i, (t, c) in enumerate(rows):
        fg = BROWN if c == MUST else '#fff'
        li += (f'<div style="display:flex;align-items:center;gap:24px;background:{c};border-radius:26px;padding:20px 30px;margin:16px 0;box-shadow:0 5px 0 rgba(0,0,0,.12)">'
               f'<span style="flex:0 0 66px;width:66px;height:66px;border-radius:50%;background:#FBF5EC;color:{c if c!=MUST else BROWN};font-weight:900;font-size:36px;display:flex;align-items:center;justify-content:center">{i+1}</span>'
               f'<span style="font-size:38px;font-weight:800;line-height:1.2;color:{fg}">{html.escape(t)}</span></div>')
    b = f'''<div style="position:absolute;left:175px;right:175px;top:130px;text-align:center">
<div style="font-weight:900;letter-spacing:.2em;font-size:24px;color:{TERRA}">MUSLIM MOM BURNOUT</div>
<h1 style="font-size:88px;line-height:1.02;color:{BROWN};margin-top:22px">6 Signs You Are Running on Empty</h1>
<div style="margin-top:34px;text-align:left">{li}</div>
<div style="background:{TERRA};color:#fff;font-weight:900;font-size:38px;padding:28px;border-radius:70px;margin-top:34px;box-shadow:0 6px 0 rgba(0,0,0,.15)">Rest without guilt &rarr;</div>
<div style="font-size:21px;color:{BROWN};margin-top:20px;opacity:.8">Not medical advice. If it lasts, please see a doctor or counsellor.</div>
<div style="font-weight:900;letter-spacing:.22em;font-size:22px;color:{SAGE};margin-top:14px">ISLAMICPARENTING101.COM</div></div>'''
    return shell(CREAM, b, False, 230)
def ages():
    rows = [('1-3', 'They watch you pray and copy you', TERRA), ('4-6', 'Short, joyful practice together', MUST),
            ('7', 'A gentle daily routine begins', SAGE), ('10+', 'Consistency, with love not pressure', BLUE)]
    li = ''
    for a, t, c in rows:
        fg = BROWN if c == MUST else '#fff'
        li += (f'<div style="display:flex;align-items:stretch;border-radius:28px;overflow:hidden;margin:20px 0;box-shadow:0 6px 0 rgba(0,0,0,.12);background:#fff">'
               f'<div style="flex:0 0 190px;background:{c};color:{fg};font-family:Playfair Display,serif;font-weight:800;font-size:64px;display:flex;align-items:center;justify-content:center;padding:36px 0">{a}</div>'
               f'<div style="flex:1;padding:28px 34px;display:flex;align-items:center;font-size:37px;font-weight:800;line-height:1.2;color:{BROWN}">{html.escape(t)}</div></div>')
    b = f'''<div style="position:absolute;left:165px;right:165px;top:140px;text-align:center">
<div style="font-weight:900;letter-spacing:.2em;font-size:24px;color:{TERRA}">WHAT TO EXPECT BY AGE</div>
<h1 style="font-size:96px;line-height:1.02;color:{BROWN};margin-top:22px">Teaching Salah by Age</h1>
<div style="width:140px;height:8px;background:{MUST};border-radius:4px;margin:34px auto 20px"></div>
<div style="margin-top:20px;text-align:left">{li}</div>
<div style="background:{SAGE};color:#fff;font-weight:900;font-size:40px;padding:30px;border-radius:70px;margin-top:40px;box-shadow:0 6px 0 rgba(0,0,0,.15)">Read the free guide &rarr;</div>
<div style="font-weight:900;letter-spacing:.22em;font-size:22px;color:{TERRA};margin-top:30px">ISLAMICPARENTING101.COM</div></div>'''
    return shell(BLUSH, b, False, 230)
if __name__ == '__main__':
    d = tempfile.mkdtemp()
    if len(sys.argv) > 1 and sys.argv[1] == 'video':
        src = os.path.join(d, 'v.html'); open(src, 'w', encoding='utf-8').write(curiosity(True))
        os.makedirs(os.path.join(ROOT, 'pins', 'video'), exist_ok=True)
        env = dict(os.environ, NODE_PATH=subprocess.check_output(['npm', 'root', '-g']).decode().strip())
        subprocess.run(['node', os.path.join(ROOT, '.claude/skills/pinterest-viral-pins/animate.js'), src, os.path.join(ROOT, 'pins/video/demo-curiosity.mp4'), '8', '1000', '1500', '30'], check=True, env=env)
    else:
        jobs = []
        for n, fn in (('demo-curiosity', curiosity), ('demo-signs', signs), ('demo-ages', ages)):
            src = os.path.join(d, n + '.html'); open(src, 'w', encoding='utf-8').write(fn())
            jobs.append({'src': src, 'out': os.path.join(ROOT, 'pins', 'demo', n + '.jpg'), 'w': 1000, 'h': 1500})
        json.dump(jobs, open(os.path.join(d, 'j.json'), 'w'))
        subprocess.run(['node', os.path.join(ROOT, 'tools/render_images.js'), os.path.join(d, 'j.json')], check=True)
