#!/usr/bin/env python3
"""Builds the FREE "Ramadan Grocery List" printable (2 pages).

    python tools/grocery_list.py <out_dir>

Writes ramadan-grocery-list-Letter.pdf / -A4.pdf and preview-01/02.png (Letter).
Free printable: the Letter PDF is committed as printables/ramadan-grocery-list.pdf.
Items come from posts/ramadan-meal-plan-with-kids.md. Same look as tools/goals_kit.py.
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
'''
FOOT = '<div class="foot">ISLAMIC PARENTING 101  ·  ISLAMICPARENTING101.COM  ·  FREE FOR PERSONAL &amp; FAMILY USE</div>'
def page(inner): return f'<section class="page">{inner}{FOOT}</section>'
def head(k, t, s): return f'<div class="kicker">{k}</div><h1>{t}</h1><div class="sub">{s}</div><div class="rule"></div>'
def cat(icon, name, items, blanks=0):
    li = ''.join(f'<li>{x}</li>' for x in items) + '<li class="blank"></li>' * blanks
    return f'<div class="cat"><h3><i>{icon}</i>{name}</h3><ul>{li}</ul></div>'

P = []
P.append(page(head('BEFORE RAMADAN · STOCK UP ONCE', 'Ramadan Grocery List', 'The pantry basics for easy suhoor and iftar') + '<div class="cats">' +
    cat('🌴', 'Iftar basics', ['Dates (a big box)', 'Milk or yoghurt', 'Lentils for soup', 'Soup stock or broth', 'Fresh fruit'], 1) +
    cat('🌙', 'Suhoor', ['Oats', 'Eggs', 'Whole-grain bread or wraps', 'Bananas', 'Peanut or almond butter', 'Honey'], 1) +
    cat('🍚', 'Pantry', ['Rice', 'Chickpeas and beans (tins)', 'Pasta', 'Spices you cook with most', 'Cooking oil'], 1) +
    cat('❄️', 'Freezer (batch cooking)', ['Chicken or meat for curries', 'Mince', 'Samosa or spring-roll pastry', 'Paratha', 'Frozen vegetables'], 1) +
    cat('🥕', 'Fresh', ['Onions, garlic, ginger', 'Tomatoes', 'Potatoes', 'Salad and herbs', 'Seasonal vegetables'], 1) +
    cat('💧', 'Drinks & snacks', ['Water bottles for the kids', 'Nuts', 'Easy snacks for little ones who aren’t fasting', 'Freezer bags and labels'], 2) +
    '</div><div class="tip"><b>Kids can help:</b> give each child one section to find in the shop and tick off. It turns a long shop into a team job.</div>'))

days = ''.join(f'<div><b>{d}</b></div>' for d in ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'])
P.append(page(head('PLAN THE WEEK, NOT THE MONTH', 'Weekly Grocery List', 'Print one each week of Ramadan') +
    '<div class="wk">Week of <span></span>   Budget <span></span></div>' +
    f'<div class="lab" style="margin-bottom:1.6mm">Iftar this week</div><div class="meals">{days}</div><div class="cats">' +
    cat('🌴', 'Iftar', [], 9) + cat('🌙', 'Suhoor', [], 9) + cat('🥕', 'Fresh', [], 9) + cat('🍚', 'Pantry & freezer', [], 9) +
    '</div><div class="tip">Repeat favourites, cook once and eat twice, and keep one easy no-cook night. That is a good plan.</div>'))

def chrome(args):
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
                    '--virtual-time-budget=10000', '--no-pdf-header-footer'] + args, check=True, capture_output=True)

for fmt, W, H in (('Letter', '215.9mm', '279.4mm'), ('A4', '210mm', '297mm')):
    css = CSS.replace('size:var(--pw,A4)', f'size:{fmt}') + f':root{{--W:{W};--H:{H}}}'
    doc = f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Ramadan Grocery List</title>{FONTS}<style>{css}</style></head><body>' + ''.join(P) + '</body></html>'
    path = os.path.join(OUT, f'grocery-{fmt}.html'); open(path, 'w', encoding='utf-8').write(doc)
    chrome([f'--print-to-pdf={os.path.join(OUT, f"ramadan-grocery-list-{fmt}.pdf")}', 'file:///' + path.replace('\\', '/')])
    if fmt == 'Letter':
        for i in range(1, len(P) + 1):
            one = doc.replace('</style>', f'section.page{{display:none}}section.page:nth-of-type({i}){{display:block}}</style>')
            pp = os.path.join(OUT, f'_p{i}.html'); open(pp, 'w', encoding='utf-8').write(one)
            chrome(['--window-size=816,1056', f'--screenshot={os.path.join(OUT, f"preview-{i:02d}.png")}', 'file:///' + pp.replace('\\', '/')])
            os.remove(pp)
print(f'{len(P)} pages -> {OUT}')
