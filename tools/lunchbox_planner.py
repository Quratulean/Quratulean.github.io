#!/usr/bin/env python3
"""Builds the FREE "Lunchbox Planner" printable (2 pages, evergreen, no year).

    python tools/lunchbox_planner.py <out_dir>

Writes lunchbox-planner-Letter.pdf / -A4.pdf and preview-01/02.png (Letter).
Free printable: the Letter PDF is committed as printables/lunchbox-planner.pdf.
Ideas come from posts/halal-lunchbox-ideas-for-kids.md. Same look as tools/grocery_list.py.
"""
import os, re, sys, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '.')
os.makedirs(OUT, exist_ok=True)
CHROME = r'C:/Program Files/Google/Chrome/Application/chrome.exe'
src = open(os.path.join(HERE, 'ramadan_pack.py'), encoding='utf-8').read()
CSS = re.search(r"CSS = r'''(.*?)'''", src, re.S).group(1)
FONTS = ''.join(re.findall(r"'([^']*)'", re.search(r"FONTS = \((.*?)\)\n", src, re.S).group(1)))
CSS += r'''
.page{padding:14mm 14mm 16mm}
h1{font-size:30pt}
.cats{display:grid;grid-template-columns:1fr 1fr;gap:3.6mm}
.cat{background:#fff;border-radius:var(--radius-md);box-shadow:0 1.2mm 0 var(--border);padding:3.6mm 4.4mm 2.6mm}
.cat h3{font-family:var(--display);font-size:13.5pt;margin:0 0 2mm;color:var(--terracotta);display:flex;align-items:center;gap:2mm}
.cat h3 i{font-style:normal;font-size:12pt}
.cat ul{padding:0;margin:0}
.cat li{list-style:none;font-size:10.6pt;padding:1.05mm 0 1.05mm 7mm;position:relative;border-bottom:1px solid #f1e8dc}
.cat li:last-child{border-bottom:none}
.cat li:before{content:"";position:absolute;left:0;top:1.7mm;width:3.8mm;height:3.8mm;border:1.4px solid var(--sage);border-radius:1mm}
.cat li.blank{height:6.6mm}
.tip{background:var(--blush);border-radius:var(--radius-md);padding:3mm 5mm;font-size:10pt;margin-top:3.6mm;text-align:center}
.wk{display:flex;gap:4mm;justify-content:center;margin:-1mm 0 4mm;font-weight:700;color:var(--ink-muted);font-size:10.5pt}
.wk span{border-bottom:1px solid var(--ink-muted);display:inline-block;width:34mm}
.meals{display:grid;grid-template-columns:repeat(7,1fr);gap:2mm;margin-bottom:3.6mm}
.meals div{background:#fff;border-radius:var(--radius-sm);box-shadow:0 .8mm 0 var(--border);height:27mm;padding:1.6mm 2mm;font-size:8.6pt;color:var(--ink-muted)}
.meals b{display:block;color:var(--terracotta);font-family:var(--display);font-size:11pt}
.plan{width:100%;border-collapse:separate;border-spacing:1.6mm;margin:-1.6mm -1.6mm 0;table-layout:fixed}
.plan th{background:none!important;border:none;font-family:var(--display);color:var(--terracotta);font-size:11.5pt;text-align:left;padding:0 1mm}
.plan th small{display:block;font:400 7.6pt Lato;color:var(--ink-muted)}
.plan td{background:#fff;border-radius:var(--radius-sm);box-shadow:0 .8mm 0 var(--border);height:20.5mm}
.plan td.day{background:var(--sage);color:#fff;font-family:var(--display);font-weight:800;font-size:12pt;text-align:center;width:17mm}
.plan td.note{background:var(--blush)}
.cat li.blank{height:6.3mm}
'''
FOOT = '<div class="foot">ISLAMIC PARENTING 101  ·  ISLAMICPARENTING101.COM  ·  FREE FOR PERSONAL &amp; FAMILY USE</div>'
def page(inner): return f'<section class="page">{inner}{FOOT}</section>'
def head(k, t, s): return f'<div class="kicker">{k}</div><h1>{t}</h1><div class="sub">{s}</div><div class="rule"></div>'
def cat(icon, name, items, blanks=0):
    li = ''.join(f'<li>{x}</li>' for x in items) + '<li class="blank"></li>' * blanks
    return f'<div class="cat"><h3><i>{icon}</i>{name}</h3><ul>{li}</ul></div>'

P = []
cols = ['Main', 'Protein', 'Fruit', 'Veg', 'Extra']
hdr = '<tr><th style="width:17mm"></th>' + ''.join(f'<th>{c}</th>' for c in cols) + '<th>Note<small>a Bismillah line</small></th></tr>'
rows = ''.join(f'<tr><td class="day">{d}</td>' + '<td></td>' * 5 + '<td class="note"></td></tr>' for d in ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'])
P.append(page(head('PLAN ONCE · PACK IN FIVE MINUTES', 'Weekly Lunchbox Planner', 'One thing from each box, every day') +
    '<div class="wk">Week of <span></span>   Name <span></span></div>' +
    f'<table class="plan">{hdr}{rows}</table><div class="cats" style="margin-top:3.6mm">' +
    cat('🛒', 'Shopping list', [], 6) + cat('🌙', 'Night-before check', ['Lunch packed and in the fridge', 'Water bottle filled', 'Flask set out', 'Note under the lid'], 2) +
    '</div><div class="tip"><b>Bismillah, right hand, and eat from what is nearer to you</b> (Sahih al-Bukhari 5376, Sahih Muslim 2022).</div>'))
P.append(page(head('STICK THIS ON THE FRIDGE', '40 Lunchbox Ideas', 'Halal, simple and made from what you have') + '<div class="cats">' +
    cat('🍝', 'No-sandwich lunches', ['Pasta salad with sweetcorn', 'Chicken drumstick and rice', 'Crackers and cheese plate', 'Boiled egg and toast fingers', 'Leftover pizza slice', 'Egg fried rice', 'Couscous with chickpeas', 'Falafel and hummus', 'Savoury egg muffins', 'Potato paratha roll', 'Chicken noodles', 'Dhal and naan']) +
    cat('🍎', 'Fruit, veg &amp; extras', ['Apple slices', 'Clementines', 'Grapes (cut lengthwise)', 'Veg sticks and hummus', 'Sweetcorn or peas', 'Two dates', 'Yoghurt pot', 'Banana oat muffin', 'Plain popcorn', 'Rice cakes', 'Flapjack', 'Dried apricots', 'Fruit cake']) +
    cat('🥪', 'Wraps &amp; sandwiches', ['Chicken and sweetcorn wrap', 'Hummus and carrot wrap', 'Egg mayo triangles', 'Cheese and cucumber pinwheels', 'Kofta in pitta', 'Seed butter and banana', 'Tuna and sweetcorn roll', 'Halloumi and pepper wrap']) +
    cat('🥣', 'Warm in a flask', ['Chicken vegetable soup', 'Mild curry and rice', 'Mac and cheese', 'Lentil soup', 'Spaghetti bolognese', 'Khichdi', 'Leftover biryani']) +
    '</div><div class="tip"><b>The formula:</b> main + protein + fruit + veg + one small extra. Check sweets and yoghurts for gelatine.</div>'))

def chrome(args):
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
                    '--virtual-time-budget=10000', '--no-pdf-header-footer'] + args, check=True, capture_output=True)

for fmt, W, H in (('Letter', '215.9mm', '279.4mm'), ('A4', '210mm', '297mm')):
    css = CSS.replace('size:var(--pw,A4)', f'size:{fmt}') + f':root{{--W:{W};--H:{H}}}'
    doc = f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Lunchbox Planner</title>{FONTS}<style>{css}</style></head><body>' + ''.join(P) + '</body></html>'
    path = os.path.join(OUT, f'lunch-{fmt}.html'); open(path, 'w', encoding='utf-8').write(doc)
    chrome([f'--print-to-pdf={os.path.join(OUT, f"lunchbox-planner-{fmt}.pdf")}', 'file:///' + path.replace('\\', '/')])
    if fmt == 'Letter':
        for i in range(1, len(P) + 1):
            one = doc.replace('</style>', f'section.page{{display:none}}section.page:nth-of-type({i}){{display:block}}</style>')
            pp = os.path.join(OUT, f'_p{i}.html'); open(pp, 'w', encoding='utf-8').write(one)
            chrome(['--window-size=816,1056', f'--screenshot={os.path.join(OUT, f"preview-{i:02d}.png")}', 'file:///' + pp.replace('\\', '/')])
            os.remove(pp)
print(f'{len(P)} pages -> {OUT}')
