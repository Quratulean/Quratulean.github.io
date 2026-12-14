#!/usr/bin/env python3
"""KDP full cover wrap for My Ramadan Journal (8.5x11, 72 pp colour). Spine = pages x 0.002252 in (verify in KDP's cover calculator)."""
import os, sys, subprocess
IMG=os.path.abspath(sys.argv[1]); OUT=os.path.abspath(sys.argv[2])
SP=round(72*0.002252,3); W=round(0.125+8.5+SP+8.5+0.125,3); H=11.25
u=lambda n:'file:///'+os.path.join(IMG,n).replace('\\','/')
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'build_journal.py'),encoding='utf-8').read().split("pages = []")[0].split("IMG = ")[0]) if False else None
CSS=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'build_journal.py'),encoding='utf-8').read().split("CSS = r'''")[1].split("'''")[0]
FONTS=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'build_journal.py'),encoding='utf-8').read().split("FONTS = (")[1].split("\n\npages")[0]
FONTS=eval('('+FONTS)
html=f'''<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}
@page{{size:{W}in {H}in;margin:0}} .pg{{width:{W}in;height:{H}in}}
.front{{position:absolute;left:{0.125+8.5+SP}in;top:0;width:8.625in;height:{H}in;overflow:hidden}}
.back{{position:absolute;left:0;top:0;width:8.625in;height:{H}in;background:var(--surface)}}
.spine{{position:absolute;left:8.625in;top:0;width:{SP}in;height:{H}in;background:var(--terra)}}
.sptxt{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%) rotate(90deg);white-space:nowrap;color:#fff;font-family:var(--display);font-weight:800;font-size:13pt;letter-spacing:1px}}
</style></head><body><section class="pg" style="background:var(--surface)">
<div class="back"><div style="position:absolute;left:.9in;right:.8in;top:1in">
<div class="kicker">For Muslim kids, ages 5 to 12</div><div class="rule"></div>
<h2 style="font-size:26pt">30 days. 30 small, happy ways to love Ramadan.</h2>
<p style="font-size:14.5pt;margin:.25in 0">One page a day. A little challenge, a dua, a gratitude line and a check-in for fasting, prayer and Quran. Written for children to fill in and for parents to enjoy beside them.</p>
<div style="font-size:14pt;display:grid;gap:.1in">
<div>✦ 30 daily pages in three gentle parts</div><div>✦ Niyyah, dua list and Laylat al-Qadr pages</div><div>✦ Sadaqah jar, iftar menu and recipe card</div><div>✦ Eid plan, colour-in card and certificate</div><div>✦ Full-colour photographs and parent guide</div></div>
<div class="card sunk" style="margin-top:.4in"><span style="font-size:13pt">By the author of <i>Hearts Before Habits</i>. Free printables at islamicparenting101.com</span></div></div>
<div style="position:absolute;left:.9in;bottom:.7in;font-weight:900;font-size:9pt;letter-spacing:3px;color:var(--sage)">ISLAMIC PARENTING 101</div>
<div style="position:absolute;right:.8in;bottom:.7in;width:1.9in;height:1.2in;background:#fff;border-radius:6px"></div></div>
<div class="spine"><div class="sptxt">My Ramadan Journal  ·  Islamic Parenting 101</div></div>
<div class="front"><img class="full" src="{u('cover_b.jpg')}" style="object-position:center bottom">
<div class="c" style="position:absolute;left:.75in;right:.75in;top:.7in;background:rgba(251,245,236,.95);border-radius:26px;padding:.45in .4in .4in;box-shadow:0 6px 0 rgba(234,223,207,.95)"><div class="kicker" style="color:var(--terra)">A journal for the 30 best days</div><div class="rule"></div>
<h1 style="font-size:58pt;line-height:1.0">My Ramadan<br>Journal</h1>
<div class="it" style="font-size:19pt;margin-top:.18in">for Muslim kids and the grown-ups who love them</div></div></div>
</section></body></html>'''
os.makedirs(OUT,exist_ok=True); p=os.path.join(OUT,'cover.html'); open(p,'w',encoding='utf-8').write(html)
pdf=os.path.join(OUT,'cover-wrap.pdf')
subprocess.run([r'C:/Program Files/Google/Chrome/Application/chrome.exe','--headless=new','--disable-gpu','--allow-file-access-from-files','--virtual-time-budget=15000','--no-pdf-header-footer',f'--print-to-pdf={pdf}','file:///'+p.replace('\\','/')],check=True,capture_output=True)
print('cover',W,'x',H,'spine',SP)
