#!/usr/bin/env python3
"""Adds a "Before you go" page to the end of every free printable PDF.

    python tools/printable_extras.py

The page shows: supplies that help with that printable (linked to the
Printables page on the site, where the Amazon affiliate links live; Amazon
does not allow affiliate links inside PDFs), the book Hearts Before Habits
(links to book.html), and the Free Starter Kit sign-up.

Safe to run again: if a PDF already ends with this page it is replaced.
The supply lists are also used by tools/site.py for the Printables page.
"""
import os, re, sys, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CHROME = r'C:/Program Files/Google/Chrome/Application/chrome.exe'
SITE = 'https://islamicparenting101.com'
MARK = 'BEFORE YOU GO'

# slug -> (printable name, [(supply, why, amazon search)])  -- shared with site.py
EXTRAS = {
    'salah-tracker': ('30-Day Salah Tracker', [
        ('Decorably gold star stickers (2,040)', 'Kids add a star for each prayer, with enough stars for months.', 'dp:B0BQMSS26W'),
        ('A kids prayer mat', 'Their own mat makes salah feel special.', 'kids prayer mat'),
        ('Dry-erase pockets + markers (10-pack)', 'Slide the tracker in and reuse it every month.', 'dp:B01HN47UC6'),
    ]),
    'good-deeds-checklist': ('Daily Good Deeds Checklist', [
        ('Decorably gold star stickers (2,040)', 'A little star for each good deed ticked off.', 'dp:B0BQMSS26W'),
        ('Magnetic fridge clips', 'Keep the checklist where everyone sees it.', 'magnetic clips for fridge'),
        ('I Can Do Good Deeds (book)', 'A picture book of 30 good deeds by Sameera Sajjad, a perfect match for the checklist.', 'dp:B0CSZ1TP62'),
    ]),
    'lunchbox-planner': ('Lunchbox Planner', [
        ('Bentgo Kids bento lunch box', 'Leak-proof with 5 little sections, sized for ages 3 to 7.', 'dp:B00PKNO7LK'),
        ('Bentgo slim ice packs (4-pack)', 'Thin enough to slip in beside the box and keep yoghurt cool till lunch.', 'dp:B00OH5IVSM'),
        ('Silicone muffin cups', 'Neat dividers for snacks and fruit.', 'silicone muffin cups lunch box'),
    ]),
    'ramadan-grocery-list': ('Ramadan Grocery List', [
        ('Terrasoul organic Medjool dates (2 lb)', 'For opening the fast, the Sunnah way.', 'dp:B01MREWFHO'),
        ('Freezer labels', 'Label batch-cooked meals before Ramadan.', 'freezer labels'),
        ('Prep Naturals glass meal-prep boxes (5-pack)', 'Batch-cook before Ramadan: cook once, eat twice.', 'dp:B07JK1LGHQ'),
    ]),
    'ramadan-craft-templates': ('Ramadan Craft Templates', [
        ('Astrobrights bright cardstock (250 sheets)', 'Print the templates on sturdy, colourful card so they last.', 'dp:B01MRF0AX4'),
        ('Fiskars blunt-tip kids scissors (3-pack)', 'Safe for ages 4 to 7, so little hands can cut the stars and moons.', 'dp:B00TJSS9ZW'),
        ('Glue sticks', 'Less mess than liquid glue for small crafters.', 'glue sticks for kids'),
    ]),
}

PAGE_CSS = r'''
.page{padding:15mm 16mm 18mm}
h1{font-size:28pt}
.box{background:#fff;border-radius:var(--radius-md);box-shadow:0 1.2mm 0 var(--border);padding:5mm 6mm;margin-bottom:5mm}
.box h2{font-family:var(--display);color:var(--terracotta);font-size:15pt;margin:0 0 2.5mm}
.sup{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin-bottom:3mm}
.sup div{background:var(--surface);border-radius:var(--radius-sm);padding:3mm;font-size:9.6pt;color:var(--ink-muted)}
.sup b{display:block;color:var(--ink);font-size:10.6pt;margin-bottom:1mm}
a.go{display:inline-block;background:var(--terracotta);color:#fff;text-decoration:none;font-weight:900;font-size:10pt;
 padding:2.2mm 5mm;border-radius:var(--radius-pill)}
.book{display:flex;gap:6mm;align-items:center;background:var(--blush)}
.book img{width:38mm;border-radius:2mm;box-shadow:0 2mm 4mm #3b2a2033}
.book p{margin:0 0 3mm;font-size:10.8pt}
.kit{text-align:center;background:var(--sage);color:#fff}
.kit h2{color:#fff}.kit p{margin:0 0 3mm;font-size:10.6pt}
.kit a.go{background:var(--mustard);color:var(--ink)}
.url{font-size:8.6pt;color:var(--ink-muted);margin-top:1.5mm}
.kit .url{color:#eef5ef}
'''


def load_style():
    src = open(os.path.join(HERE, 'ramadan_pack.py'), encoding='utf-8').read()
    css = re.search(r"CSS = r'''(.*?)'''", src, re.S).group(1)
    fonts = ''.join(re.findall(r"'([^']*)'", re.search(r"FONTS = \((.*?)\)\n", src, re.S).group(1)))
    return css, fonts


def page_html(slug, name, items, css, fonts, fmt, W, H):
    sup = ''.join(f'<div><b>{n}</b>{w}</div>' for n, w, _ in items)
    cover = 'file:///' + os.path.join(ROOT, 'img', 'cover.jpg').replace('\\', '/')
    body = f'''<section class="page">
<div class="kicker">{MARK}</div><h1>A few extras for you</h1>
<div class="sub">May this {name} bring barakah to your home</div><div class="rule"></div>
<div class="box"><h2>Supplies that make it easier</h2><div class="sup">{sup}</div>
<a class="go" href="{SITE}/printables.html#extras-{slug}">See my picks &rarr;</a>
<div class="url">islamicparenting101.com/printables.html</div></div>
<div class="box book"><img src="{cover}" alt="Hearts Before Habits book cover"><div>
<h2>Hearts Before Habits</h2>
<p>The gentle Islamic parenting guide for Muslim moms. Calm, Sunnah-rooted ways to raise children who love Allah,
with real words to say on the hard days. <b>Heart first. Habit second.</b></p>
<p><b>Kindle $4.99 &middot; Paperback $14.99</b></p>
<a class="go" href="{SITE}/book.html">Get the book &rarr;</a>
<div class="url">islamicparenting101.com/book.html</div></div></div>
<div class="box kit"><h2>Free: the Calm Parent Starter Kit</h2>
<p>4 printable cards for calmer days, sent to your inbox, plus new printables as soon as they are ready.</p>
<a class="go" href="{SITE}/free-starter-kit.html">Send me the free kit &rarr;</a>
<div class="url">islamicparenting101.com/free-starter-kit.html</div></div>
<div class="foot">ISLAMIC PARENTING 101  &middot;  ISLAMICPARENTING101.COM  &middot;  FREE FOR PERSONAL &amp; FAMILY USE</div>
</section>'''
    c = css.replace('size:var(--pw,A4)', f'size:{fmt}') + f':root{{--W:{W};--H:{H}}}' + PAGE_CSS
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{name}</title>{fonts}<style>{c}</style></head><body>{body}</body></html>'


def main():
    from pypdf import PdfReader, PdfWriter
    css, fonts = load_style()
    tmp = tempfile.mkdtemp()
    for slug, (name, items) in EXTRAS.items():
        pdf = os.path.join(ROOT, 'printables', f'{slug}.pdf')
        r = PdfReader(pdf)
        w = float(r.pages[0].mediabox.width)
        fmt, W, H = ('A4', '210mm', '297mm') if w < 600 else ('Letter', '215.9mm', '279.4mm')
        hp = os.path.join(tmp, f'{slug}.html')
        open(hp, 'w', encoding='utf-8').write(page_html(slug, name, items, css, fonts, fmt, W, H))
        bp = os.path.join(tmp, f'{slug}-extra.pdf')
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
                        '--virtual-time-budget=10000', '--no-pdf-header-footer', f'--print-to-pdf={bp}',
                        'file:///' + hp.replace('\\', '/')], check=True, capture_output=True)
        pages = list(r.pages)
        last_links = [str(a.get_object().get('/A', {}).get('/URI', '')) for a in (pages[-1].get('/Annots') or [])]
        if any('#extras-' in u for u in last_links):
            pages = pages[:-1]
        out = PdfWriter()
        for p in pages:
            out.add_page(p)
        extra = PdfReader(bp)
        out.add_page(extra.pages[0])
        out.add_metadata({'/Title': name, '/Author': 'Tabasum Majeed · Islamic Parenting 101'})
        with open(pdf, 'wb') as f:
            out.write(f)
        print(f'{slug}: {len(pages)} + 1 page ({fmt}), extra file had {len(extra.pages)} page(s)')


if __name__ == '__main__':
    main()
