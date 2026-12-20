#!/usr/bin/env python3
"""Builds the FREE "One-Page Dad Guide" (1 page, evergreen).

    python tools/dad_guide.py <out_dir>

Writes muslim-dad-guide-Letter.pdf / -A4.pdf and preview-01.png.
The Letter PDF is committed as printables/muslim-dad-guide.pdf and is a direct
download (no email), because moms send it to their husbands.
Text comes from posts/gentle-parenting-for-muslim-dads.md. Keep both in step.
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
.page{padding:11mm 13mm 14mm}
h1{font-size:33pt}
.sub{font-size:13pt}
.h{display:grid;grid-template-columns:13mm 1fr 78mm;gap:3.5mm;align-items:center;background:#fff;border-radius:var(--radius-md);box-shadow:0 1mm 0 var(--border);padding:2.5mm 3.5mm;margin-bottom:2.3mm}
.n{width:12mm;height:12mm;border-radius:50%;background:var(--terracotta);color:#fff;font:800 17pt/12mm var(--display);text-align:center}
.h:nth-child(even) .n{background:var(--sage)}
.h b{display:block;font-family:var(--display);font-size:14.5pt;line-height:1.15;color:var(--ink)}
.h p{margin:.6mm 0 0;font-size:11.2pt;line-height:1.28;color:var(--ink)}
.h small{font-size:8.6pt;color:var(--ink-muted)}
.say{background:var(--blush);border-radius:var(--radius-sm);padding:2.4mm 3.4mm;font-size:12pt;line-height:1.28;font-weight:700}
.two{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin-top:3mm}
.box{border-radius:var(--radius-md);padding:3mm 4.4mm;font-size:11.2pt;line-height:1.32;background:#fff;box-shadow:0 1mm 0 var(--border)}
.box b{display:block;font-family:var(--display);font-size:13.5pt;color:var(--terracotta);margin-bottom:.6mm}
'''
FOOT = '<div class="foot">ISLAMIC PARENTING 101  ·  ISLAMICPARENTING101.COM  ·  FREE FOR PERSONAL &amp; FAMILY USE</div>'
HABITS = [
 ('Say the love out loud', 'One hug and one kiss a day, at the door or at bedtime.', 'Bukhari 5997', 'I thought about you today. I’m happy you’re mine.'),
 ('Be useful at home', 'Own one daily job, so nobody has to remind you.', 'Bukhari 676', 'Come and help me. We look after each other.'),
 ('Get down to their size', 'Ten minutes on the floor. Phone in another room.', 'Bukhari 6129', 'Show me how this one works.'),
 ('Let them near you in prayer', 'One salah a day where they can see you.', 'Bukhari 5996', 'I saved you a space next to me.'),
 ('Lower your voice, keep the rule', 'Stop. Breathe. Walk over. Then speak.', 'Quran 31:19 · Bukhari 6114', 'I’m angry, so I’m taking a minute. Then we’ll sort this out.'),
 ('Teach like Luqman', 'One real talk a week, just the two of you.', 'Quran 31:13–19', 'Can I tell you something I wish I’d known at your age?'),
 ('Same team as their mother', 'Disagree later, in private. Answer together.', 'Tirmidhi 3895', 'Mom said no, so it’s no. Let me talk with her.'),
]
rows = ''.join(f'<div class="h"><div class="n">{i}</div><div><b>{t}</b><p>{d}</p><small>{s}</small></div><div class="say">“{q}”</div></div>'
               for i, (t, d, s, q) in enumerate(HABITS, 1))
PAGE = ('<section class="page"><div class="kicker">THE ONE-PAGE DAD GUIDE</div><h1>7 Habits of a Gentle Muslim Dad</h1>'
        '<div class="sub">From the Quran and Sunnah. Pick one. Do it for a week.</div><div class="rule"></div>'
        f'<div>{rows}</div><div class="two"><div class="box"><b>If you already shouted</b>“I shouted and that was wrong. I’m sorry. The rule is still the rule, but you didn’t deserve my shouting.”</div>'
        '<div class="box"><b>Start tonight</b>Phone in a drawer for the first ten minutes at home. Greet each child by name with salam.</div></div>'
        f'{FOOT}</section>')

def chrome(args):
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
                    '--virtual-time-budget=10000', '--no-pdf-header-footer'] + args, check=True, capture_output=True)

for fmt, W, H in (('Letter', '215.9mm', '279.4mm'), ('A4', '210mm', '297mm')):
    css = CSS.replace('size:var(--pw,A4)', f'size:{fmt}') + f':root{{--W:{W};--H:{H}}}'
    doc = f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>The One-Page Dad Guide</title>{FONTS}<style>{css}</style></head><body>{PAGE}</body></html>'
    path = os.path.join(OUT, f'dad-{fmt}.html'); open(path, 'w', encoding='utf-8').write(doc)
    url = 'file:///' + path.replace('\\', '/')
    chrome([f'--print-to-pdf={os.path.join(OUT, f"muslim-dad-guide-{fmt}.pdf")}', url])
    if fmt == 'Letter':
        chrome(['--window-size=816,1056', '--force-device-scale-factor=1.5', f'--screenshot={os.path.join(OUT, "preview-01.png")}', url])
print('1 page ->', OUT)
