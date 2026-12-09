#!/usr/bin/env python3
"""Shop images + 3 product pins for the 2027 Goals & Habit Kit, made from the REAL pages.

    python tools/goals_kit.py <kit_dir>      # makes preview-NN.png
    python tools/kit_images.py <kit_dir>     # writes img/shop/goals-kit*.jpg and pins/product-goals-kit-{a,b,c}.jpg
Run from the repo root. Renders pins with local Google Chrome.
"""
import os, sys, base64, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFilter

KIT = os.path.abspath(sys.argv[1])
CHROME = r'C:/Program Files/Google/Chrome/Application/chrome.exe'
PRICE = '9'
os.makedirs('img/shop', exist_ok=True); os.makedirs('pins', exist_ok=True)
pg = lambda n: Image.open(os.path.join(KIT, f'preview-{n:02d}.png')).convert('RGB')

def bg(w, h):
    a, b = (243, 217, 207), (251, 245, 236)
    im = Image.new('RGB', (w, h)); d = ImageDraw.Draw(im)
    for y in range(h):
        t = y / h; d.line([(0, y), (w, y)], fill=tuple(int(a[k] * (1 - t) + b[k] * t) for k in range(3)))
    ov = Image.new('RGBA', (w, h), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.ellipse((-120, h - 260, 220, h + 80), fill=(79, 115, 88, 40))
    od.ellipse((w - 230, -110, w + 110, 230), fill=(217, 169, 74, 55))
    return Image.alpha_composite(im.convert('RGBA'), ov)

def paper(img, h, angle=0):
    p = img.copy(); p.thumbnail((10_000, h), Image.LANCZOS)
    pad = 40
    sh = Image.new('RGBA', (p.width + pad * 2, p.height + pad * 2), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((pad, pad + 10, pad + p.width, pad + p.height + 10), 6, fill=(59, 42, 32, 70))
    sh = sh.filter(ImageFilter.GaussianBlur(14)); sh.paste(p, (pad, pad))
    return sh.rotate(angle, resample=Image.BICUBIC, expand=True)

def place(canvas, layers):
    for img, h, ang, cx, cy in layers:
        p = paper(img, h, ang); canvas.alpha_composite(p, (int(cx - p.width / 2), int(cy - p.height / 2)))
    return canvas

# 1200x800 hero: cover in front, habit tracker + Quran page behind
hero = place(bg(1200, 800), [(pg(8), 560, 8, 820, 420), (pg(10), 560, -7, 380, 420), (pg(1), 640, 0, 600, 400)])
hero.convert('RGB').save('img/shop/goals-kit.jpg', quality=86)
# 1000x1500 "what's inside" collage (2x3 real pages)
col = bg(1000, 1500)
for i, n in enumerate([1, 5, 8, 9, 10, 12]):
    p = paper(pg(n), 430, [-2, 2, 1, -1, 2, -2][i]); x, y = 250 + (i % 2) * 500, 260 + (i // 2) * 490
    col.alpha_composite(p, (int(x - p.width / 2), int(y - p.height / 2)))
col.convert('RGB').save('img/shop/goals-kit-pages.jpg', quality=86)

# pins (1000x1500), real page images embedded
def uri(path):
    return 'data:image/jpeg;base64,' + base64.b64encode(open(path, 'rb').read()).decode()
tmp = tempfile.mkdtemp()
for n in (1, 8, 10):
    pg(n).save(os.path.join(tmp, f'p{n}.jpg'), quality=90)
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Lato:wght@400;700;900&family=Playfair+Display:ital,wght@0,700;0,800;1,700&display=swap" rel="stylesheet">')
def shell(bgc, top, img, mock, cta, ctabg, ctafg, badge):
    return f'''<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>*{{margin:0;box-sizing:border-box}}html,body{{width:1000px;height:1500px;overflow:hidden}}
body{{background:{bgc};position:relative;font-family:Lato,sans-serif;color:#3B2A20}}h1{{font-family:'Playfair Display',serif;font-weight:800;line-height:1.05;text-wrap:balance}}
.mock{{position:absolute;left:50%;transform:translateX(-50%) rotate(-2deg);{mock};border-radius:18px;box-shadow:0 30px 60px rgba(60,35,20,.3);background:url({uri(img)}) center top/cover;border:10px solid #fff}}
.cta{{position:absolute;left:50%;transform:translateX(-50%);bottom:40px;background:{ctabg};color:{ctafg};font-weight:900;font-size:42px;padding:26px 70px;border-radius:70px;white-space:nowrap;box-shadow:0 8px 0 #D9A94A}}
.price{{position:absolute;right:50px;top:{badge};width:210px;height:210px;border-radius:50%;background:#D9A94A;color:#3B2A20;display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:900;transform:rotate(8deg);box-shadow:0 10px 24px rgba(0,0,0,.25)}}
.price b{{font-family:'Playfair Display',serif;font-size:84px;line-height:1}}.price span{{font-size:26px;letter-spacing:.08em}}</style></head>
<body>{top}<div class="mock"></div><div class="price"><span>ONLY</span><b>${PRICE}</b><span>18 PAGES</span></div><div class="cta">{cta}</div></body></html>'''
PINS = {
 'a': shell('#FBF5EC', '<div style="position:absolute;top:60px;left:60px;right:60px;text-align:center"><div style="font-weight:900;letter-spacing:.2em;color:#A8553F;font-size:28px;margin-bottom:16px">PRINTABLE · FOR MUSLIM MOMS</div><h1 style="font-size:88px">2027 Goals &amp; Habit Kit</h1></div>',
            os.path.join(tmp, 'p1.jpg'), 'top:330px;width:700px;height:930px', 'Start your year gently &rarr;', '#A8553F', '#fff', '800px'),
 'b': shell('#A8553F', '<div style="position:absolute;top:60px;left:60px;right:60px;text-align:center;color:#FBF5EC"><h1 style="font-size:92px">A Habit Tracker for Muslim Moms</h1><div style="font-size:40px;color:#F3D9CF;margin-top:18px;font-weight:700">Salah &middot; Quran &middot; rest &middot; family</div></div>',
            os.path.join(tmp, 'p8.jpg'), 'top:430px;width:660px;height:860px', 'Get the 2027 kit &rarr;', '#D9A94A', '#3B2A20', '620px'),
 'c': shell('#F3D9CF', '<div style="position:absolute;top:60px;left:70px;right:70px"><div style="font-weight:900;letter-spacing:.2em;color:#A8553F;font-size:28px">604 PAGES · 1 YEAR</div><h1 style="font-size:92px;margin-top:12px">Read the Whole Quran in 2027</h1><div style="font-size:38px;margin-top:14px;font-weight:700;color:#4F7358">Under 2 pages a day &mdash; colour as you go</div></div>',
            os.path.join(tmp, 'p10.jpg'), 'top:500px;width:640px;height:800px', 'Print the tracker &rarr;', '#A8553F', '#fff', '700px'),
}
for v, doc in PINS.items():
    src = os.path.join(tmp, f'{v}.html'); open(src, 'w', encoding='utf-8').write(doc)
    out = os.path.abspath(f'pins/product-goals-kit-{v}.png')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--virtual-time-budget=8000',
                    '--window-size=1000,1500', f'--screenshot={out}', 'file:///' + src.replace(os.sep, '/')], check=True, capture_output=True)
    Image.open(out).convert('RGB').save(out[:-4] + '.jpg', quality=88); os.remove(out)
print('wrote img/shop/goals-kit.jpg, img/shop/goals-kit-pages.jpg, pins/product-goals-kit-{a,b,c}.jpg')
