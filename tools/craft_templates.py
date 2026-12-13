#!/usr/bin/env python3
"""Builds the FREE "Ramadan Craft Templates" printable (3 pages).

    python tools/craft_templates.py <out_dir>

Writes ramadan-craft-templates-Letter.pdf / -A4.pdf and preview-01..03.png (Letter).
The Letter PDF is committed as printables/ramadan-craft-templates.pdf (free).
Goes with posts/ramadan-crafts-for-kids.md. Same look as tools/grocery_list.py.
"""
import math, os, re, sys, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '.')
os.makedirs(OUT, exist_ok=True)
CHROME = r'C:/Program Files/Google/Chrome/Application/chrome.exe'
src = open(os.path.join(HERE, 'ramadan_pack.py'), encoding='utf-8').read()
CSS = re.search(r"CSS = r'''(.*?)'''", src, re.S).group(1)
FONTS = ''.join(re.findall(r"'([^']*)'", re.search(r"FONTS = \((.*?)\)\n", src, re.S).group(1)))
CSS += r'''
.page{padding:13mm 14mm 16mm}
.how{background:#fff;border-radius:var(--radius-md);box-shadow:0 1.2mm 0 var(--border);padding:3mm 5mm;font-size:10.5pt;margin-top:3mm}
.how b{color:var(--terracotta)}
svg text{font-family:Lato,sans-serif}
'''
INK, LINE, DARK = '#3B2A20', '#3B2A20', '#DCE4EA'
FOOT = '<div class="foot">ISLAMIC PARENTING 101  ·  ISLAMICPARENTING101.COM  ·  FREE FOR PERSONAL &amp; FAMILY USE</div>'
def page(inner): return f'<section class="page">{inner}{FOOT}</section>'
def head(k, t, s): return f'<div class="kicker">{k}</div><h1>{t}</h1><div class="sub">{s}</div><div class="rule"></div>'

def moon(cx, cy, r, th):
    """Moon phase th in [0,1): 0 new, .25 first quarter, .5 full, .75 last quarter."""
    base = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{DARK}"/>'
    a = th * 2 * math.pi
    if abs(th - .5) < 1e-6:
        lit = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff"/>'
    elif th == 0:
        lit = ''
    else:
        rx = abs(math.cos(a)) * r
        waxing = th < .5
        gibbous = .25 < th < .75
        limb = 1 if waxing else 0
        term = (1 if gibbous else 0) if waxing else (0 if gibbous else 1)
        lit = (f'<path d="M{cx} {cy-r} A{r} {r} 0 0 {limb} {cx} {cy+r} A{rx:.2f} {r} 0 0 {term} {cx} {cy-r}Z" fill="#fff" transform="translate({2*cx},0) scale(-1,1)"/>')
    return base + lit + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{LINE}" stroke-width="0.5"/>'

def star8(cx, cy, R, r=None):
    r = r or R * 0.72
    pts = []
    for i in range(16):
        rad = R if i % 2 == 0 else r
        a = math.pi / 8 * i - math.pi / 2
        pts.append(f'{cx + rad*math.cos(a):.2f},{cy + rad*math.sin(a):.2f}')
    return f'<polygon points="{" ".join(pts)}" fill="#fff" stroke="{LINE}" stroke-width="0.5" stroke-dasharray="1.6 1"/>'

def star5(cx, cy, R):
    pts = []
    for i in range(10):
        rad = R if i % 2 == 0 else R * 0.42
        a = math.pi / 5 * i - math.pi / 2
        pts.append(f'{cx + rad*math.cos(a):.2f},{cy + rad*math.sin(a):.2f}')
    return f'<polygon points="{" ".join(pts)}" fill="#fff" stroke="{LINE}" stroke-width="0.5" stroke-dasharray="1.6 1"/>'

_cid = [0]
def crescent(cx, cy, r, flip=False):
    """Crescent = circle minus an offset circle; dashed cut outline drawn with masks."""
    _cid[0] += 1; n = _cid[0]
    s = -1 if flip else 1
    ox, oy, r2 = cx + s * r * 0.42, cy - r * 0.12, r * 0.86
    d = 'stroke="#3B2A20" stroke-width="0.5" stroke-dasharray="1.6 1" fill="none"'
    return (f'<defs><mask id="co{n}"><rect x="{cx-2*r}" y="{cy-2*r}" width="{4*r}" height="{4*r}" fill="#fff"/><circle cx="{ox}" cy="{oy}" r="{r2}" fill="#000"/></mask>'
            f'<mask id="ci{n}"><circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff"/></mask></defs>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" mask="url(#co{n})"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" {d} mask="url(#co{n})"/>'
            f'<circle cx="{ox}" cy="{oy}" r="{r2}" {d} mask="url(#ci{n})"/>')

P = []
# 1 moon-phase plate
names = ['New moon', 'Crescent', 'First quarter', 'Gibbous', 'Full moon', 'Gibbous', 'Last quarter', 'Crescent']
ring = ''
for i, nm in enumerate(names):
    a = -math.pi / 2 + i * math.pi / 4
    x, y = 90 + 58 * math.cos(a), 90 + 58 * math.sin(a)
    ring += moon(round(x, 2), round(y, 2), 12, i / 8)
    ly = y + 17.5 if math.sin(a) > -0.5 else y - 15
    ring += f'<text x="{x:.1f}" y="{ly:.1f}" font-size="4" font-weight="700" text-anchor="middle" fill="{INK}">{nm}</text>'
P.append(page(head('RAMADAN CRAFT · AGES 4+', 'Moon-Phase Plate', 'Watch the moon together all month') +
    f'''<svg viewBox="0 0 180 180" style="width:150mm;height:150mm;display:block;margin:0 auto">
<circle cx="90" cy="90" r="88" fill="#fff" stroke="{LINE}" stroke-width="0.6" stroke-dasharray="2.5 1.5"/>
<circle cx="90" cy="90" r="80" fill="none" stroke="#EADFCF" stroke-width="0.6"/>{ring}
<text x="90" y="84" font-size="6" font-weight="900" text-anchor="middle" fill="#A8553F" letter-spacing="0.6">WATCHING THE MOON</text>
<text x="90" y="92" font-size="5.2" text-anchor="middle" fill="{INK}">with</text>
<line x1="62" y1="103" x2="118" y2="103" stroke="{LINE}" stroke-width="0.4"/></svg>
<div class="how"><b>How to make it:</b> colour the bright part of each moon yellow or gold, write your name in the middle, then cut along the dashed circle and glue it onto a paper plate. Each evening, look at the sky together and point to the moon you can see. <b>Talk about it:</b> our months begin when the new crescent is seen, which is how we know when Ramadan starts and when Eid comes.</div>'''))

# 2 Eid card (fold with picture outside)
stars = ''.join(star5(x, y, 4) for x, y in [(26, 28), (122, 20), (162, 92), (30, 92), (66, 18)]) + star8(22, 60, 7) + star8(170, 22, 6)
P.append(page(
    f'''<svg viewBox="0 0 188 236" style="width:182mm;height:228mm;display:block;margin:0 auto">
<g transform="rotate(180 94 59)"><rect x="2" y="2" width="184" height="114" rx="5" fill="#fff" stroke="#EADFCF" stroke-width="0.5"/>
<text x="94" y="52" font-size="5" text-anchor="middle" font-weight="900" fill="#A8553F" letter-spacing="1">MADE WITH LOVE BY</text>
<line x1="56" y1="66" x2="132" y2="66" stroke="{LINE}" stroke-width="0.4"/>
<text x="94" y="100" font-size="3.6" text-anchor="middle" fill="#4F7358" font-weight="700" letter-spacing="0.8">ISLAMICPARENTING101.COM</text></g>
<line x1="0" y1="118" x2="188" y2="118" stroke="#A8553F" stroke-width="0.5" stroke-dasharray="3 2"/>
<text x="186" y="115.5" font-size="3.4" text-anchor="end" fill="#A8553F" font-weight="700">fold here</text>
<rect x="2" y="120" width="184" height="114" rx="5" fill="#fff" stroke="#EADFCF" stroke-width="0.5"/>
<g transform="translate(0,118)">{stars}{crescent(152, 54, 16)}
<text x="94" y="58" font-size="26" text-anchor="middle" font-family="Playfair Display,serif" font-weight="800" fill="#fff" stroke="{LINE}" stroke-width="0.55">Eid</text>
<text x="94" y="84" font-size="20" text-anchor="middle" font-family="Playfair Display,serif" font-weight="800" fill="#fff" stroke="{LINE}" stroke-width="0.5">Mubarak</text>
<path d="M30 104 Q94 92 158 104" fill="none" stroke="{LINE}" stroke-width="0.5"/></g></svg>
<div class="how"><b>How to make it:</b> colour the front, fold along the dashed line with the picture on the outside, and write your Eid message inside. Give it to a grandparent, a teacher, a neighbour or a friend.</div>'''))

# 3 stars and crescents
shapes = ''
for row in range(3):
    for col in range(3):
        x, y = 32 + col * 62, 34 + row * 66
        k = (row + col) % 3
        shapes += star8(x, y, 24) if k == 0 else (crescent(x, y, 24) if k == 1 else star5(x, y, 26))
P.append(page(head('CUT-OUTS · ANY CRAFT', 'Stars &amp; Crescents', 'Colour, cut out and use them anywhere') +
    f'<svg viewBox="0 0 188 202" style="width:180mm;height:193mm;display:block;margin:0 auto">{shapes}</svg>'
    '<div class="how"><b>Ideas:</b> glue them on the masjid collage, the Eid card or the moon-phase plate, punch a hole and string them into a garland, or stick them on a window. Grown-ups can do the cutting for little ones.</div>'))

def chrome(args):
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
                    '--virtual-time-budget=10000', '--no-pdf-header-footer'] + args, check=True, capture_output=True)

for fmt, W, H in (('Letter', '215.9mm', '279.4mm'), ('A4', '210mm', '297mm')):
    css = CSS.replace('size:var(--pw,A4)', f'size:{fmt}') + f':root{{--W:{W};--H:{H}}}'
    doc = f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Ramadan Craft Templates</title>{FONTS}<style>{css}</style></head><body>' + ''.join(P) + '</body></html>'
    path = os.path.join(OUT, f'crafts-{fmt}.html'); open(path, 'w', encoding='utf-8').write(doc)
    chrome([f'--print-to-pdf={os.path.join(OUT, f"ramadan-craft-templates-{fmt}.pdf")}', 'file:///' + path.replace('\\', '/')])
    if fmt == 'Letter':
        for i in range(1, len(P) + 1):
            one = doc.replace('</style>', f'section.page{{display:none}}section.page:nth-of-type({i}){{display:block}}</style>')
            pp = os.path.join(OUT, f'_p{i}.html'); open(pp, 'w', encoding='utf-8').write(one)
            chrome(['--window-size=816,1056', f'--screenshot={os.path.join(OUT, f"preview-{i:02d}.png")}', 'file:///' + pp.replace('\\', '/')])
            os.remove(pp)
print(f'{len(P)} pages -> {OUT}')
