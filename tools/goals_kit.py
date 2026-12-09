#!/usr/bin/env python3
"""Builds the PAID "2027 Muslim Mom Goals & Habit Kit" (18 printable pages).

    python tools/goals_kit.py <out_dir>

Writes <out_dir>/goals-kit-Letter.html and -A4.html, prints them to
goals-habit-kit-Letter.pdf / -A4.pdf with local Google Chrome, and makes
preview-NN.png screenshots (Letter) of every page.
The PDFs are the product: NEVER commit them to this public repo. Upload them to Payhip.
Look and helpers match tools/ramadan_pack.py (same brand tokens, same footer).
Only sources already checked for the Ramadan pack are quoted (Bukhari 1, Bukhari 6464/Muslim 783, Quran 25:74).
"""
import os, re, sys, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '.')
os.makedirs(OUT, exist_ok=True)
CHROME = r'C:/Program Files/Google/Chrome/Application/chrome.exe'

src = open(os.path.join(HERE, 'ramadan_pack.py'), encoding='utf-8').read()
CSS = re.search(r"CSS = r'''(.*?)'''", src, re.S).group(1)
FONTS = re.search(r"FONTS = \((.*?)\)\n", src, re.S).group(1)
FONTS = ''.join(re.findall(r"'([^']*)'", FONTS))
CSS += r'''
.page{padding:15mm 15mm 16mm}
.days7{display:grid;grid-template-columns:repeat(7,1fr);gap:2mm}
.ht{table-layout:fixed}
.ht th{font-size:7pt;padding:1.4mm 0;letter-spacing:0}
.ht td{padding:0;text-align:center;font-size:7pt;height:var(--rowh,9mm)}
.ht td.hn{text-align:left;padding:0 1.6mm;font-size:9pt;font-weight:700}
.q604{display:grid;grid-template-columns:repeat(20,1fr);gap:.7mm}
.q604 div{border:1px solid var(--sage-soft);border-radius:1mm;height:5.6mm;font-size:5.6pt;color:#b9a796;text-align:center;line-height:5.6mm;background:#fff}
.q604 div.j{border-color:var(--mustard);color:var(--terracotta);font-weight:900}
.dots span{display:inline-block;width:6mm;height:6mm;border:1.4px solid var(--sage);border-radius:50%;margin-left:1.6mm;vertical-align:middle}
.area{display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid var(--border);padding:2.2mm 0}
.box{border:1.6px dashed var(--terracotta-soft);border-radius:var(--radius-md);background:#fff;position:relative}
.box .lab{position:absolute;left:4mm;top:3mm}
'''

def lantern_free_star(fill='#D9A94A', stroke='none', w=7):
    return (f'<svg class="star" style="width:{w}mm;height:{w}mm" viewBox="0 0 24 24"><path d="M12 2l2.9 6.6 7.1.6-5.4 4.7 1.6 7-6.2-3.8-6.2 3.8 1.6-7L2 9.2l7.1-.6z" fill="{fill}" stroke="{stroke}" stroke-width="1.4" stroke-linejoin="round"/></svg>')
star = lantern_free_star

def sprig(w=26):
    return (f'<svg width="{w}mm" viewBox="0 0 120 40" xmlns="http://www.w3.org/2000/svg"><path d="M5 30C40 28 80 20 115 6" stroke="#4F7358" stroke-width="2.4" fill="none"/>'
            + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="4" transform="rotate({r} {x} {y})" fill="#8FB39A"/>' for x, y, r in [(25,22,-30),(45,16,20),(62,17,-35),(80,9,15),(96,8,-40)])
            + '<circle cx="12" cy="29" r="5" fill="#F3D9CF"/><circle cx="12" cy="29" r="2" fill="#D9A94A"/></svg>')

def flower(w=20, petal='#D9917A', mid='#D9A94A'):
    petals = ''.join(f'<ellipse cx="50" cy="26" rx="13" ry="22" fill="{petal}" transform="rotate({a} 50 50)"/>' for a in range(0, 360, 60))
    return f'<svg width="{w}mm" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">{petals}<circle cx="50" cy="50" r="13" fill="{mid}"/></svg>'

FOOT = '<div class="foot">ISLAMIC PARENTING 101  ·  ISLAMICPARENTING101.COM  ·  PERSONAL &amp; FAMILY USE ONLY</div>'
def page(inner, cls=''):
    return f'<section class="page {cls}">{inner}{FOOT}</section>'
def head(kicker, title, sub=None):
    return f'<div class="kicker">{kicker}</div><h1>{title}</h1>' + (f'<div class="sub">{sub}</div>' if sub else '') + '<div class="rule"></div>'
def lines(n, h=None):
    st = f' style="height:{h}mm"' if h else ''
    return '<div class="lines">' + f'<div{st}></div>' * n + '</div>'
def card(label, n, h=None, extra=''):
    return f'<div class="card"{extra}><div class="lab">{label}</div>{lines(n, h)}</div>'

P = []

# 1 cover
P.append(page(f'''
<div style="position:absolute;right:16mm;top:14mm">{flower(24)}</div>
<div style="position:absolute;left:18mm;top:24mm">{star(w=8)}{star(w=5)}</div>
<div style="text-align:center;margin-top:30mm"><span class="badge">2027 · PRINTABLE KIT</span></div>
<h1 style="font-size:40pt;margin-top:8mm">My 2027 Goals<br>&amp; Habit Kit</h1>
<div class="sub" style="font-size:16pt">for the Muslim mom who wants a calmer, closer-to-Allah year</div>
<div class="rule"></div>
<div style="display:flex;justify-content:center;gap:5mm;align-items:center;margin:9mm 0">{sprig(34)}{flower(26,'#8FB39A','#D9A94A')}{sprig(34)}</div>
<p class="en" style="font-size:13pt;max-width:150mm;margin:4mm auto 0">Gentle pages to set a few real goals, build small daily habits — salah, Quran, rest, family — and check in each month without guilt.</p>
<p style="text-align:center;margin-top:9mm"><span class="badge" style="background:#fff">18 PAGES</span> <span class="badge" style="background:#fff">US LETTER &amp; A4</span> <span class="badge" style="background:#fff">PRINT EVERY MONTH</span></p>
<p class="en" style="margin-top:12mm;font-family:var(--display);font-weight:700;font-size:13pt">Tabasum Majeed</p>
<p class="src">Author of <i>Hearts Before Habits</i> · Islamic Parenting 101</p>
<div style="position:absolute;left:0;right:0;bottom:20mm;display:flex;justify-content:center;gap:4mm">{flower(12)}{flower(16,'#8FB39A')}{flower(12)}</div>''', 'cover'))

# 2 welcome
P.append(page(head('BISMILLAH', 'Before you begin', 'Small and steady beats big and abandoned') + '''
<div class="card"><p>Assalamu alaykum, dear sister.</p>
<p>Most new-year plans fail in February — not because we don't care, but because they are too big for a mom's real life. This kit is different. You will choose <b>a few</b> goals, break them into tiny steps, and track <b>small</b> habits you can keep on a tired day.</p>
<p>The Prophet ﷺ said: <i>“The most beloved deeds to Allah are those done consistently, even if they are small.”</i> <span class="small">(Bukhari 6464, Muslim 783)</span></p>
<p style="margin:0">May Allah put barakah in your year and your family. — <b>Tabasum</b></p></div>
<h2>How to use this kit</h2>
<table><tr><th>Page</th><th>When</th><th>Print</th></tr>
<tr><td>Looking back at 2026 · My intentions · Goals for 6 areas · Vision page</td><td>Late December / New Year</td><td>Once</td></tr>
<tr><td>Goal planner (2 goals per page)</td><td>New Year</td><td>1–2 pages</td></tr>
<tr><td>Monthly habit tracker · Salah tracker · Monthly check-in</td><td>Every month</td><td>12 of each</td></tr>
<tr><td>Weekly planner · Kids' habit chart</td><td>Every week</td><td>As many as you like</td></tr>
<tr><td>Quran in a year (604 pages) · Du'a list · Mama refills</td><td>All year</td><td>Once</td></tr>
<tr><td>Ramadan 2027 head start · My year in colour</td><td>January · December</td><td>Once</td></tr></table>
<p class="small" style="margin-top:4mm">Printing: US Letter and A4 versions are included. Choose “fit to page”. Tip: print the monthly pages on one day each month — that is your check-in date.</p>'''))

# 3 looking back
P.append(page(head('LOOKING BACK', 'My 2026, gently', 'Before new goals, notice the blessings you already have') +
    card('Alhamdulillah for…', 5) +
    '<div class="grid2">' + card('A moment I am proud of', 4) + card('What drained me', 4) +
    card('What I learned', 4) + card('What I want to leave in 2026', 4) + '</div>' +
    card('One word for how 2026 felt', 1)))

# 4 intentions
P.append(page(head('NIYYAH', 'My intentions for 2027', '“Actions are only by intentions.” — Bukhari 1, Muslim 1907') + '''
<div class="card" style="text-align:center"><div class="lab">My word for 2027</div><div style="height:20mm;border-bottom:1.5px solid var(--border);width:110mm;margin:0 auto"></div>
<p class="small" style="margin:2mm 0 0">e.g. calm · consistent · present · gentle · grateful</p></div>''' +
    card('This year, for the sake of Allah, I want to…', 4) +
    card('I want to feel more…', 3) +
    card('I want my children to remember this year as…', 3) +
    card('By December 2027, with Allah’s help, I hope…', 4)))

# 5 six areas
AREAS = [('Deen &amp; ibadah', 'salah, Quran, dhikr, du’a'), ('Family', 'the kids, marriage, relatives'), ('My health &amp; rest', 'sleep, food, movement'),
         ('Home &amp; routines', 'mornings, meals, bedtime'), ('Learning &amp; growth', 'books, a class, a skill'), ('Money &amp; work', 'saving, giving, a project')]
cells = ''.join(f'<div class="card" style="margin:0"><div class="lab">{a}</div><div class="small">{b}</div>'
                f'<div class="small" style="margin-top:2mm"><b>One goal:</b></div>{lines(3)}'
                f'<div class="small" style="margin-top:2mm"><b>First tiny step:</b></div>{lines(1)}</div>' for a, b in AREAS)
P.append(page(head('THE BIG PICTURE', 'One goal for each area', 'Leave an area blank if this is not its year — that is wisdom, not failure') +
    f'<div class="grid2" style="gap:4mm">{cells}</div>'))

# 6 goal planner (2 per page)
def goal_block(n):
    q = ''.join(f'<tr><td style="width:22%"><b>{a}</b> <span class="small">{b}</span></td><td></td></tr>' for a, b in
                [('Jan–Mar', ''), ('Apr–Jun', ''), ('Jul–Sep', ''), ('Oct–Dec', '')])
    return (f'<div class="card"><div class="lab">Goal {n}</div>{lines(1)}'
            f'<div class="grid2" style="margin-top:2mm"><div><div class="small"><b>Why it matters to me (and to Allah)</b></div>{lines(2)}</div>'
            f'<div><div class="small"><b>My tiny first step this week</b></div>{lines(2)}</div></div>'
            f'<table style="--rowh:9mm;margin-top:3mm;box-shadow:none;border:1px solid var(--border)"><tr><th>When</th><th>Step</th></tr>{q}</table>'
            f'<div class="small" style="margin-top:2mm"><b>A du’a for this goal</b></div>{lines(1)}</div>')
P.append(page(head('GOAL PLANNER', 'From big goal to tiny step', 'Print this page again for more goals') + goal_block(1) + goal_block(2)))

# 7 vision page
boxes = ''.join(f'<div class="box" style="height:{h}mm"><div class="lab">{t}</div></div>' for t, h in
                [('My deen', 62), ('My family', 62), ('My home', 62), ('My health', 62), ('Somewhere I want to go', 62), ('Something I want to learn', 62)])
P.append(page(head('VISION PAGE', 'What a good 2027 looks like', 'Draw, write, or glue in pictures — keep it where you can see it') +
    f'<div class="grid2">{boxes}</div>'))

# 8 monthly habit tracker
dayh = ''.join(f'<th>{d}</th>' for d in range(1, 32))
rows = ''.join('<tr><td class="hn"></td>' + '<td></td>' * 31 + '</tr>' for _ in range(12))
P.append(page(head('EVERY MONTH', 'My habit tracker', 'Month: ______________ · Colour a square each day you do it') +
    f'<table class="ht" style="--rowh:13.4mm"><colgroup><col style="width:34mm">' + '<col>' * 31 + f'</colgroup><tr><th>Habit</th>{dayh}</tr>{rows}</table>'
    '<div class="card" style="margin-top:4mm"><div class="lab">Ideas (pick 3–5, not all 10)</div><p class="small" style="margin:1mm 0 0">Morning adhkar · 1 page of Quran · water before coffee · 10-minute walk · phone away at dinner · one kind word to each child · tidy for 10 minutes · bed by ____ · evening adhkar · read with the kids</p></div>'))

# 9 salah tracker
pr = ['Fajr', 'Dhuhr', 'Asr', 'Maghrib', 'Isha']
th = '<tr><th>Day</th>' + ''.join(f'<th>{p}</th>' for p in pr) + '</tr>'
def srows(a, b):
    return ''.join(f'<tr><td style="text-align:center"><b>{i}</b></td>' + '<td></td>' * 5 + '</tr>' for i in range(a, b))
P.append(page(head('EVERY MONTH', 'My salah tracker', 'Month: ______________ · A gentle record, not a scorecard') +
    '<p class="small" style="text-align:center;margin:-2mm 0 3mm">Mark ✓ prayed · ★ prayed on time · ♡ prayed with my children. Missed one? Make it up, make du’a, and begin again — Allah loves those who return to Him.</p>'
    f'<div class="grid2" style="--rowh:10.6mm"><table>{th}{srows(1,17)}</table><table>{th}{srows(17,32)}<tr><td colspan="6" style="text-align:center" class="small">Alhamdulillah!</td></tr></table></div>'))

# 10 Quran 604
JUZ_START = [1, 22, 42, 62, 82, 102, 121, 142, 162, 182, 201, 222, 242, 262, 282, 302, 322, 342, 362, 382, 402, 422, 442, 462, 482, 502, 522, 542, 562, 582]
cells = ''.join(f'<div class="{"j" if p in JUZ_START else ""}">{p}</div>' for p in range(1, 605))
P.append(page(head('ALL YEAR', 'Read the whole Quran in 2027', 'Colour one square for every page you read') +
    '<p class="small" style="text-align:center;margin:-2mm 0 3mm">The common Madinah mushaf has 604 pages — about 12 pages a week, or 2 a day, finishes it within the year. Gold squares mark where each juz begins in that mushaf; your copy may differ slightly.</p>'
    f'<div class="q604">{cells}</div>'))

# 11 kids habit chart
KH = ['Say bismillah before eating', 'Pray with the family', 'Brush teeth morning &amp; night', 'Tidy my toys', 'Kind words, no hitting', 'Listen to or read Quran', '', '']
wd = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
rows = ''.join(f'<tr><td class="hn" style="font-size:10.5pt">{h}</td>' + ''.join(f'<td>{star("none", "#D9A94A", 6)}</td>' for _ in wd) + '</tr>' for h in KH)
P.append(page(head('FOR THE KIDS', 'My good habits chart', 'Name: __________________ · Week of: ____________') +
    f'<table class="ht" style="--rowh:17mm"><colgroup><col style="width:62mm">' + '<col>' * 7 + '</colgroup><tr><th>My habit</th>' + ''.join(f'<th style="font-size:9pt">{d}</th>' for d in wd) + f'</tr>{rows}</table>'
    '<div class="grid2" style="margin-top:4mm"><div class="card"><div class="lab">When I get ____ stars…</div>' + lines(2) + '</div>'
    '<div class="card"><div class="lab">What I did best this week</div>' + lines(2) + '</div></div>'
    '<p class="small" style="text-align:center">Print one for each child. Praise the effort out loud — the star is just the reminder.</p>'))

# 12 weekly planner
days = ''.join(f'<div class="card" style="margin:0;padding:3mm 3.5mm"><div class="lab">{d}</div>{lines(6, 7)}</div>' for d in ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'])
P.append(page(head('EVERY WEEK', 'My week', 'Week of: ________________') +
    '<div class="grid2">' + card('My top 3 this week', 4, 7) + card('Du’a or ayah I am learning', 4, 7) + '</div>' +
    f'<div class="grid3">{days}</div>' +
    '<div class="grid2" style="margin-top:4mm">' + card('Sunday: rest, family &amp; plan', 4, 7) + card('Meals I don’t have to think about', 4, 7) + '</div>'))

# 13 monthly check-in
areas = ''.join(f'<div class="area"><b>{a}</b><span class="dots">' + '<span></span>' * 5 + '</span></div>' for a, _ in AREAS)
P.append(page(head('EVERY MONTH', 'Monthly check-in', 'Month: ______________ · 10 quiet minutes with a cup of tea') +
    f'<div class="card"><div class="lab">How did each area feel? Colour 1–5 circles</div>{areas}</div>' +
    '<div class="grid2">' + card('What went well (Alhamdulillah)', 3) + card('What was hard', 3) + '</div>' +
    card('Habits I kept / habits to drop or shrink', 2) + card('Next month I will…', 2)))

# 14 Ramadan head start
prep = ['Read Quran for 10 minutes a day, starting now', 'Move bedtimes 20–30 minutes earlier, little by little', 'Plan 4 easy iftar meals for the freezer',
        'Talk about Ramadan at dinner: why we fast, what it feels like', 'Choose each child’s fasting practice (ask a scholar if unsure)', 'Print your Ramadan family pages']
P.append(page(head('A HEAD START', 'Ramadan 2027 is coming', 'Expected around 8 February 2027 — the date depends on the moon sighting') +
    '<div class="card"><h2>January to-do</h2><ul class="check">' + ''.join(f'<li>{i}</li>' for i in prep) + '</ul></div>' +
    '<div class="grid2">' + card('My Ramadan goal', 3) + card('Our family Ramadan goal', 3) + card('My Quran goal for Ramadan', 3) + card('One habit to start now', 3) + '</div>' +
    '<p class="small" style="text-align:center">Want the full month planned? Our <b>Ramadan Family Planner &amp; Kids Activity Pack</b> has 19 pages: good-deeds calendar, fasting stars, du’as and kids’ activities — islamicparenting101.com/ramadan-planner.html</p>'))

# 15 mama refills
REF = [('5 minutes', ['Make wudu slowly, on purpose', 'Step outside and breathe', 'Say SubhanAllah, Alhamdulillah, Allahu Akbar', 'Drink a full glass of water']),
       ('15 minutes', ['A short nap while the kids rest', 'Read a few pages of a good book', 'Call a friend who lifts you up', 'Stretch or walk around the block']),
       ('1 hour', ['A walk with no phone', 'A class or halaqah', 'Coffee alone (yes, alone)', 'An early night — the dishes can wait'])]
body = ''.join(f'<div class="card" style="margin:0"><h2>{t}</h2><ul class="check">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul></div>' for t, items in REF)
P.append(page(head('FOR YOU, MAMA', 'My refill menu', 'Rest is how you keep going — not a reward for finishing') +
    f'<div class="grid3">{body}</div>' +
    '<div style="height:4mm"></div>' + card('My own refills', 5) + card('People I can ask for help', 4) +
    f'<div style="text-align:center;margin-top:2mm">{sprig(40)}</div>'))

# 16 du'a list
P.append(page(head('DU’A LIST', 'What I am asking Allah for', 'Write it down — then keep asking') + '''
<div class="card"><div class="lab">A du’a for our family (from the Quran)</div>
<div class="ar">رَبَّنَا هَبْ لَنَا مِنْ أَزْوَاجِنَا وَذُرِّيَّاتِنَا قُرَّةَ أَعْيُنٍ</div>
<div class="tr">Rabbanā hab lanā min azwājinā wa dhurriyyātinā qurrata a‘yun</div>
<div class="en">“Our Lord, grant us from our spouses and children the comfort of our eyes.”</div>
<div class="src">Surah al-Furqan 25:74</div></div>''' +
    '<div class="grid2">' + card('For me', 6) + card('For my children', 6) + card('For my family &amp; parents', 5) + card('For the ummah', 5) + '</div>'))

# 17 year in colour
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
rows = ''.join(f'<tr><td style="text-align:center"><b>{m}</b></td><td></td><td></td><td></td><td></td><td></td></tr>' for m in months)
P.append(page(head('MY YEAR IN COLOUR', 'How 2027 went', 'Fill one row at each monthly check-in') +
    '<table style="--rowh:13.4mm"><tr><th style="width:12%">Month</th><th>Habit 1 ✓</th><th>Habit 2 ✓</th><th>Habit 3 ✓</th><th>One word</th><th>Best moment</th></tr>' + rows + '</table>' +
    card('At the end of 2027, I am most grateful for…', 2, extra=' style="margin-top:4mm"')))

# 18 thank you
P.append(page(head('JAZAKILLAHU KHAYRAN', 'Thank you, dear sister', 'May this be your gentlest, most blessed year yet') + f'''
<div class="card" style="text-align:center"><p>If this kit helped you, the kindest thing you can do is tell a friend (send them the link — please don’t share the file), or write and tell me how your year is going.</p></div>
<div class="card" style="display:flex;gap:6mm;align-items:center"><div style="flex:0 0 42mm;height:56mm;border-radius:3mm;background:linear-gradient(160deg,#A8553F,#D9917A);color:#fff;display:flex;flex-direction:column;justify-content:center;text-align:center;padding:4mm"><div style="font-family:var(--display);font-weight:800;font-size:16pt;line-height:1.1">Hearts Before Habits</div><div style="font-size:8pt;margin-top:3mm;letter-spacing:1px">TABASUM MAJEED</div></div>
<div><div class="lab">Want more?</div><h2>Hearts Before Habits</h2><p style="margin:0 0 2mm">A gentle Islamic parenting guide built on the 4 C’s — Connection, Character, Consciousness and Correction — with scripts for hard moments, du’as and a 30-day plan.</p><p class="small" style="margin:0">On Amazon. Plus the <b>Ramadan Family Planner</b>, free articles and printables at <b>islamicparenting101.com</b></p></div></div>
<div class="card"><div class="lab">Licence</div><p class="small" style="margin:1mm 0 0">© 2026 Tabasum Majeed · Islamic Parenting 101. For personal and family use. Please do not resell, share the file, or upload it elsewhere. This kit shares general guidance and is not a religious ruling; for fiqh questions please ask a qualified scholar.</p></div>
<div style="text-align:center;margin-top:6mm">{sprig(40)}</div>'''))

def build(fmt, W, H):
    css = CSS.replace('size:var(--pw,A4)', f'size:{fmt}') + f':root{{--W:{W};--H:{H}}}'
    doc = f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>2027 Muslim Mom Goals &amp; Habit Kit</title>{FONTS}<style>{css}</style></head><body>' + ''.join(P) + '</body></html>'
    path = os.path.join(OUT, f'goals-kit-{fmt}.html')
    open(path, 'w', encoding='utf-8').write(doc)
    return path, doc

def chrome(args):
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
                    '--virtual-time-budget=10000', '--no-pdf-header-footer'] + args, check=True, capture_output=True)

for fmt, W, H in (('Letter', '215.9mm', '279.4mm'), ('A4', '210mm', '297mm')):
    path, doc = build(fmt, W, H)
    chrome([f'--print-to-pdf={os.path.join(OUT, f"goals-habit-kit-{fmt}.pdf")}', 'file:///' + path.replace('\\', '/')])
    if fmt == 'Letter' and '--no-previews' not in sys.argv:
        for i in range(1, len(P) + 1):
            one = doc.replace('</style>', f'section.page{{display:none}}section.page:nth-of-type({i}){{display:block}}</style>')
            pp = os.path.join(OUT, f'_p{i}.html'); open(pp, 'w', encoding='utf-8').write(one)
            chrome(['--window-size=816,1056', f'--screenshot={os.path.join(OUT, f"preview-{i:02d}.png")}', 'file:///' + pp.replace('\\', '/')])
            os.remove(pp)
print(f'{len(P)} pages -> {OUT}')
