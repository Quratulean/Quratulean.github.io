#!/usr/bin/env python3
"""My Ramadan Journal for Muslim Kids: 72-page KDP interior (8.5x11 + bleed = 8.625x11.25 in).

    python build_journal.py <img_dir> <out_dir>

img_dir must hold: cover.jpg, p1.jpg ... p8.jpg (Google Flow photos, see IMAGES below).
Writes journal.html, journal-interior.pdf (print-to-pdf with headless Chrome) and previews.
Brand tokens come from the Islamic Parenting 101 design system (cream, terracotta, sage, mustard).
"""
import os, sys, subprocess, html

IMG = os.path.abspath(sys.argv[1]); OUT = os.path.abspath(sys.argv[2]); os.makedirs(OUT, exist_ok=True)
CHROME = r'C:/Program Files/Google/Chrome/Application/chrome.exe'
def im(name): return 'file:///' + os.path.join(IMG, name).replace('\\', '/')

CSS = r'''
:root{--surface:#FBF5EC;--raised:#fff;--sunk:#F3E6DA;--ink:#3B2A20;--muted:#6B5A4E;--terra:#A8553F;--terra-soft:#D9917A;
--sage:#4F7358;--sage-soft:#8FB39A;--mustard:#D9A94A;--blue:#4E7388;--blush:#F3D9CF;--border:#EADFCF;
--display:"Playfair Display",Georgia,serif;--body:Lato,sans-serif;--ar:Amiri,"Traditional Arabic",serif}
@page{size:8.625in 11.25in;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:#fff;color:var(--ink);font-family:var(--body);font-size:14pt;line-height:1.45;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{width:8.625in;height:11.25in;position:relative;overflow:hidden;background:var(--surface);page-break-after:always;break-after:page}
.pg:last-child{page-break-after:auto}
.in{position:absolute;top:.8in;bottom:.95in}
.odd .in{left:.85in;right:.9in}.even .in{left:.9in;right:.85in}
.folio{position:absolute;bottom:.42in;font-weight:900;font-size:10pt;letter-spacing:2px;color:var(--sage)}
.odd .folio{right:.9in}.even .folio{left:.9in}
.full{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.kicker{font-weight:900;letter-spacing:4px;font-size:11pt;color:var(--terra);text-transform:uppercase}
h1,h2,h3{font-family:var(--display);margin:0;font-weight:800;line-height:1.08;color:var(--ink)}
h1{font-size:40pt}h2{font-size:28pt}h3{font-size:18pt;font-weight:700}
.it{font-family:var(--display);font-style:italic;font-weight:700;color:var(--sage)}
.rule{width:1.1in;height:.045in;background:var(--mustard);border-radius:3px;margin:.16in 0 .22in}
.c{text-align:center}.c .rule{margin-left:auto;margin-right:auto}
.card{background:var(--raised);border-radius:16px;padding:.22in .28in;box-shadow:0 5px 0 var(--border)}
.card.sunk{background:var(--sunk);box-shadow:none}
.lab{font-weight:900;font-size:11pt;letter-spacing:2.5px;color:var(--terra);text-transform:uppercase;margin-bottom:.07in}
.sage{color:var(--sage)}.terra{color:var(--terra)}.muted{color:var(--muted)}
.lines div{border-bottom:1.3px solid #D9CBB6;height:.46in}
.lines.t div{height:.5in}
.ck{display:flex;align-items:center;gap:.12in;font-size:13.5pt;font-weight:700}
.ck i{display:inline-block;width:.27in;height:.27in;border:2px solid var(--terra);border-radius:7px;background:#fff;flex:none}
.ck.r i{border-radius:50%;border-color:var(--sage)}
.row{display:flex;gap:.2in}.row>*{flex:1}
.ar{font-family:var(--ar);direction:rtl;font-size:27pt;line-height:2.05;text-align:center;color:var(--ink)}
.tr{font-style:italic;text-align:center;color:var(--sage);font-weight:700;font-size:13.5pt}
.en{text-align:center;font-size:14pt}
.src{text-align:center;font-size:11pt;color:var(--muted)}
.bignum{font-family:var(--display);font-weight:800;font-size:96pt;line-height:.9;color:var(--terra)}
.photo-frame{border-radius:14px;overflow:hidden;box-shadow:0 5px 0 var(--border)}
.photo-frame img{display:block;width:100%;height:100%;object-fit:cover}
.opener-card{position:absolute;left:50%;transform:translateX(-50%);bottom:1.05in;width:5.6in;background:rgba(251,245,236,.96);border-radius:22px;padding:.4in .45in .38in;text-align:center;box-shadow:0 6px 0 rgba(234,223,207,.9)}
.opener-card .bignum{font-size:54pt;line-height:1}
.dots{display:grid;grid-template-columns:repeat(10,1fr);gap:.1in}
.dot{aspect-ratio:1;border-radius:50%;border:2px solid var(--sage-soft);background:#fff;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:11pt;color:var(--sage)}
.grid30{display:grid;grid-template-columns:repeat(6,1fr);gap:.1in}
.cell{background:#fff;border-radius:10px;box-shadow:0 3px 0 var(--border);height:1.2in;padding:.08in .1in;font-weight:900;font-size:10pt;color:var(--terra);position:relative}
.cell b{position:absolute;right:.08in;bottom:.06in;width:.2in;height:.2in;border:1.6px solid var(--sage-soft);border-radius:50%}
.t1 .lab,.t2 .lab,.t3 .lab{color:var(--acc)}
.t1 .ck i,.t2 .ck i,.t3 .ck i{border-color:var(--acc)}
.sw{font-family:Amiri,serif;font-size:1.15em;line-height:1}
.sp .in{display:flex;flex-direction:column}
.rest{flex:1;display:flex;flex-direction:column;justify-content:space-between;margin-top:.22in}
.frame::before{content:"";position:absolute;inset:.38in;border:1.6px solid var(--border);border-radius:26px;pointer-events:none}
.t1{--acc:var(--terra);--acc-soft:var(--blush)}.t2{--acc:var(--sage);--acc-soft:#DCE8DF}.t3{--acc:#B8862B;--acc-soft:#F5E6C0}
.dayhead{display:flex;align-items:center;gap:.28in;background:var(--acc-soft);border-radius:22px;padding:.2in .3in;margin-top:.02in}
.dnum{flex:none;width:1.05in;height:1.05in;border-radius:50%;background:var(--acc);color:#fff;font-family:var(--display);font-weight:800;font-size:38pt;display:flex;align-items:center;justify-content:center;box-shadow:0 4px 0 rgba(59,42,32,.18)}
.dayhead .kicker{color:var(--acc)}
.photo-strip{height:2.6in;border-radius:20px;overflow:hidden;box-shadow:0 5px 0 var(--border);margin:.2in 0}
.photo-strip img{width:100%;height:100%;object-fit:cover;display:block}
.foot{position:absolute;left:0;right:0;bottom:.42in;text-align:center;font-weight:900;font-size:8.5pt;letter-spacing:3px;color:var(--sage)}
.faces{display:flex;gap:.16in}.faces svg{width:.5in;height:.5in}
.tag{display:inline-block;background:var(--blush);color:var(--terra);border-radius:999px;padding:.03in .16in;font-weight:900;font-size:10pt;letter-spacing:2px;text-transform:uppercase}
.sprig{position:absolute;opacity:.9}
table.gr{border-collapse:separate;border-spacing:0;width:100%;background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 5px 0 var(--border)}
table.gr th{background:var(--sage);color:#fff;font-size:10pt;letter-spacing:1.5px;padding:.07in .04in;font-weight:900}
table.gr td{border-top:1px solid var(--border);border-left:1px solid var(--border);height:.3in;text-align:center;font-weight:900;font-size:10pt;color:var(--terra)}
table.gr td:first-child{border-left:none}
.recipe-line{border-bottom:1.3px dotted #CDBB9E;height:.4in}
.two{display:grid;grid-template-columns:1fr 1fr;gap:.25in}
'''
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Lato:wght@400;700;900&family=Playfair+Display:ital,wght@0,700;0,800;1,700&display=swap" rel="stylesheet">')

pages = []
import re
def spread(inner):
    if '<!--NOSP-->' in inner or 'class="in c"' in inner or 'class="in c ' in inner or '<h2' not in inner: return inner, ''
    a = inner.index('<div class="in'); a = inner.index('>', a) + 1
    if '<!--S-->' in inner: h = inner.index('<!--S-->') + 8
    else:
        h = inner.index('</h2>') + 5
        m = re.match(r'\s*<div class="it"[^>]*>.*?</div>', inner[h:], re.S)
        if m: h += m.end()
    z = inner.rindex('</div>')
    return inner[:h] + '<div class="rest">' + inner[h:z] + '</div>' + inner[z:], 'sp'
def pg(inner, folio=True, cls=''):
    inner, extra = spread(inner); cls = (cls + ' ' + extra).strip()
    if 'class="full"' not in inner and 'frame' not in cls: cls += ' frame'
    n = len(pages) + 1
    side = 'odd' if n % 2 else 'even'
    f = f'<div class="folio">{n}</div>' if folio else ''
    pages.append(f'<section class="pg {side} {cls}">{inner}{f}</section>')

def lines(n, cls=''): return f'<div class="lines {cls}">' + '<div></div>' * n + '</div>'
def ck(t, r=False): return f'<div class="ck {"r" if r else ""}"><i></i>{t}</div>'
def sprig(style, flip=False):
    t = 'transform:scaleX(-1);' if flip else ''
    return (f'<svg class="sprig" style="{style}{t}" width="150" height="150" viewBox="0 0 100 100"><g fill="none" stroke="#8FB39A" stroke-width="1.6" stroke-linecap="round">'
            '<path d="M8 92 C30 70 52 48 90 10"/></g><g fill="#8FB39A" opacity=".85">'
            + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="4.2" transform="rotate({a} {x} {y})"/>' for x, y, a in
                      [(24,74,-30),(30,60,40),(40,64,-35),(46,50,35),(56,52,-40),(62,38,32),(72,40,-45),(78,26,30),(86,22,-40)])
            + '</g><circle cx="90" cy="10" r="4" fill="#D9917A"/></svg>')
def moon(sz=46, color='#D9A94A'):
    return f'<svg width="{sz}" height="{sz}" viewBox="0 0 40 40"><path d="M27 4a16 16 0 1 0 9 25A14 14 0 0 1 27 4z" fill="{color}"/><polygon points="31,9 32.6,13 37,13.3 33.6,16 34.7,20.3 31,17.8 27.3,20.3 28.4,16 25,13.3 29.4,13" fill="{color}"/></svg>'
def face(kind):
    mouths = {'a': 'M11 27 Q20 38 29 27', 'b': 'M12 29 Q20 33 28 29', 'c': 'M13 30 H27', 'd': 'M12 33 Q20 27 28 33', 'e': 'M12 35 Q20 24 28 35'}
    return (f'<svg viewBox="0 0 40 40"><circle cx="20" cy="20" r="17.5" fill="#fff" stroke="#D9A94A" stroke-width="2"/><circle cx="14" cy="17" r="2" fill="#3B2A20"/>'
            f'<circle cx="26" cy="17" r="2" fill="#3B2A20"/><path d="{mouths[kind]}" fill="none" stroke="#3B2A20" stroke-width="2" stroke-linecap="round"/></svg>')
FACES = '<div class="faces">' + ''.join(face(k) for k in 'edcba') + '</div>'
FOOTER = '<div class="foot">ISLAMIC PARENTING 101  ·  ISLAMICPARENTING101.COM</div>'

# ---------------------------------------------------------------- content
DAYS = [  # (title, challenge, question)
 ('Say your niyyah', 'Tell someone at home why you are excited for Ramadan. Then make a little promise to Allah in your heart.', 'What do I hope Ramadan will help me become?'),
 ('Smile like a Sunnah', 'Smile at three people today. The Prophet <span class="sw">ﷺ</span> said a smile at your brother is charity (Tirmidhi 1956).', 'Who smiled back? How did it feel?'),
 ('Set the table', 'Help your family set the iftar table. Put out the dates first, just like the Sunnah.', 'What did I put on the table? Who sat next to me?'),
 ('Bismillah, slowly', 'Say Bismillah before every drink and every bite today. Count how many times you remember.', 'How many Bismillahs did I say? What made me forget?'),
 ('Meet Surah Al-Ikhlas', 'Read or listen to Surah Al-Ikhlas (112) with a grown-up. It is short and tells us who Allah is.', 'What did I learn about Allah from this surah?'),
 ('A thank-you note', 'Write a few words to thank someone who cooks or cares for you. Give it to them tonight.', 'Who did I thank? What did they say?'),
 ('Tidy with love', 'Tidy your room without being asked. Do it for the sake of Allah and make your parents smile.', 'How does my room feel now?'),
 ('A kind word', 'Say one kind thing to a brother, sister or friend. Say it even if you feel grumpy.', 'What kind word did I say? How did they look?'),
 ('Learn the iftar dua', 'Learn this dua for breaking your fast: the thirst is gone, the veins are wet, and the reward is certain, if Allah wills.', 'Can I say the dua from memory?'),
 ('Dua for someone I love', 'Make dua for someone you love, by name. Ask Allah to give them something good.', 'Whose name did I say in my dua?'),
 ('Share something', 'Share a snack, a toy or a book with someone today. Sharing makes love grow.', 'What did I share? Who was happy?'),
 ('Call or visit family', 'Call, video call or visit a grandparent or relative. Ask them about their favourite Ramadan memory.', 'What story did they tell me?'),
 ('Fill the sadaqah jar', 'Put a coin or note in your sadaqah jar. Giving is a way to say thank you to Allah.', 'Who might my sadaqah help one day?'),
 ('Wudu with care', 'Make wudu slowly and carefully today. Then teach the steps to a younger child or a friend.', 'Which step of wudu is my favourite?'),
 ('Halfway there', 'Draw or write your favourite thing about Ramadan so far. Stick a little star next to it!', 'What has surprised me about Ramadan?'),
 ('Mend a heart', 'If you hurt someone, say sorry today. If someone hurt you, try to forgive. Allah loves those who forgive.', 'How does my heart feel after forgiving?'),
 ('Screen-free hour', 'Spend one whole hour with your family and no screens. Play, talk or build something together.', 'What did we do together? What was the best part?'),
 ('Pack to give', 'Fill a bag with clothes, books or toys in good condition to give away. Ask a grown-up where to take it.', 'What did I choose to give? Why?'),
 ('A name of Allah', 'Learn about Ar-Rahman, The Most Merciful. Find three mercies in your day.', 'What three mercies did I notice?'),
 ('Pray together', 'Pray one salah with your family and stand together in a row. Notice how it feels to pray side by side.', 'Who stood next to me?'),
 ('Look up!', 'After iftar, look at the sky and say SubhanAllah. Notice the moon, the clouds or the stars.', 'What did I see? What did I say?'),
 ('Make a dua list', 'Write the things you want to ask Allah for. It is a night to ask and a month to hope.', 'What is my biggest dua?'),
 ('A secret kindness', 'Do one kind thing and tell no one. Only Allah needs to know.', 'What did I do in secret? How did it feel?'),
 ('Cook with a grown-up', 'Help make something for iftar, even a small job like washing fruit or stirring a bowl.', 'What did I help make? Did it taste good?'),
 ('Letter to future me', 'Write a short letter to yourself for next Ramadan. What do you hope you will remember?', 'What do I want to tell next-year me?'),
 ('Think of hungry families', 'Make dua for families who do not have enough food. Ask a grown-up how you can help.', 'What could my family do to help?'),
 ('Thank the one who cares', 'Thank the person who takes care of you the most. Tell them one thing you love about them.', 'What did I say? What did they do?'),
 ('Eid cards and gifts', 'Make a card or wrap a small gift for someone you love. Eid is almost here!', 'Who is my gift for? Why did I choose it?'),
 ('Plan your Eid', 'Choose your Eid clothes, plan who you will visit and decide how you will greet people with kindness.', 'What am I most excited about for Eid?'),
 ('Look back, look ahead', 'Read your journal from the start. Say Alhamdulillah, then make dua that Allah accepts your Ramadan.', 'What is the best thing I did this Ramadan?'),
]
FACTS = {1: 'Ramadan is the ninth month of the Islamic calendar.', 3: 'The Prophet <span class="sw">ﷺ</span> used to break his fast with fresh dates, and if there were none, dry dates, or sips of water (Abu Dawud 2356).',
         8: 'Eid al-Fitr comes at the end of Ramadan, when Muslims celebrate with prayer, family and food.', 14: 'Muslims fast from the first light of dawn (Fajr) until sunset (Maghrib).',
         16: 'Allah says in the Quran that Ramadan is the month in which the Quran began to be sent down (2:185).', 20: 'Many Muslims look for Laylat al-Qadr in the odd nights of the last ten nights (Bukhari 2017).',
         22: 'Suhoor is the pre-dawn meal. The Prophet <span class="sw">ﷺ</span> said there is a blessing in it (Bukhari 1923).', 26: 'Sadaqah means giving for the sake of Allah. A kind word and a smile are sadaqah too.'}

PART = {1: ('Part One', 'Days 1 to 10', 'Open Your Heart', 'Start with a smile, a niyyah and a thankful heart. Small kindnesses are the seeds of a big Ramadan.'),
        2: ('Part Two', 'Days 11 to 20', 'Grow Your Heart', 'Now you have a rhythm. Let your kindness, your Quran and your dua grow a little taller each day.'),
        3: ('Part Three', 'Days 21 to 30', 'Seek the Light', 'The last ten nights are special. Stay close to Allah, give generously and look for Laylat al-Qadr.')}

# ---------------------------------------------------------------- pages 1-7
# 1 title
pg(f'''<img class="full" src="{im('cover.jpg')}" style="object-position:center bottom">
<div class="c" style="position:absolute;left:.7in;right:.7in;top:.85in"><div class="kicker">A journal for the 30 best days</div><div class="rule"></div>
<h1 style="font-size:50pt;line-height:1.02">My Ramadan<br>Journal</h1>
<div class="it" style="font-size:18pt;margin-top:.16in;color:var(--sage)">for Muslim kids and the grown-ups who love them</div></div>''', folio=False)
# 2 belongs to
pg(f'''{sprig("left:-.1in;top:-.1in;", False)}{sprig("right:-.1in;bottom:-.1in;transform:rotate(180deg);", False)}
<div class="in c" style="display:flex;flex-direction:column;justify-content:center;align-items:center">
<div class="kicker">This journal belongs to</div><div class="rule"></div>
<div style="width:5in;border-bottom:2px solid var(--terra);height:.7in"></div>
<div class="it" style="font-size:17pt;margin:.6in 0 .15in">My Ramadan begins on</div>
<div style="width:3.4in;border-bottom:2px solid var(--sage);height:.5in"></div>
<div style="margin-top:.7in">{moon(70)}</div></div>''', folio=False)
# 3 letter
pg(f'''<!--NOSP--><div class="in"><div class="kicker">Welcome, dear friend</div><div class="rule"></div>
<h2>Ramadan is a gift.<br>Let's open it together.</h2>
<div class="photo-strip"><img src="{im('p2.jpg')}" style="object-position:center 45%"></div>
<p style="margin:.1in 0 .12in;font-size:15.5pt">Every day of this journal gives you one small, happy thing to do for Allah and for the people you love. There is no wrong way to fill it in. You can write, draw, tick a box or just think.</p>
<p style="font-size:15.5pt;margin:0 0 .12in">Some days you will feel full of energy. Some days you will feel sleepy and grumpy, and that is okay. Allah knows your heart. What matters most is that you keep trying, with love.</p>
<p style="font-size:15.5pt;margin:0 0 .2in">Ready? Bismillah. Let's begin.</p>
<div class="card sunk c"><div class="ar" style="font-size:30pt">رَبِّ زِدْنِي عِلْمًا</div>
<div class="tr">Rabbi zidni 'ilma</div><div class="en">"My Lord, increase me in knowledge."</div><div class="src">Quran 20:114</div></div></div>''')
# 4 parents
pg(f'''<!--NOSP--><div class="in"><div class="kicker">For parents and carers</div><div class="rule"></div>
<h2>How to use this journal together</h2>
<div style="font-size:14.5pt;margin-top:.22in;line-height:1.5">
<p style="margin:0 0 .13in"><b class="terra">Ten minutes a day.</b> Sit with your child after iftar or before bed. Read the day's little challenge aloud and let them lead.</p>
<p style="margin:0 0 .13in"><b class="terra">Keep it gentle.</b> A skipped day is not a failure. Warmth first, habits second: connection is what makes a child love Allah.</p>
<p style="margin:0 0 .13in"><b class="terra">Fasting is your family's decision.</b> Fasting is not obligatory before puberty. Many families let children try part of a day or a few days. The daily pages say "fast or try", so every child can take part. Ask a trusted scholar if you are unsure.</p>
<p style="margin:0 0 .13in"><b class="terra">Dates vary.</b> The start of Ramadan depends on moon sighting in your community. Write your own dates on page 2.</p>
<p style="margin:0 0 .13in"><b class="terra">Sources.</b> Hadith references are given so you can check them. Ask a qualified teacher about anything you want to know more about.</p></div>
<div class="photo-strip" style="height:2.9in"><img src="{im('p5.jpg')}" style="object-position:center 60%"></div>
<div class="card sunk" style="margin-top:.2in"><div class="lab">Try this</div>Keep one pen, one pencil and a set of colours beside the journal so it is always easy to begin.</div></div>''')
# 5 niyyah
pg(f'''<div class="in"><div class="kicker">Before we begin</div><div class="rule"></div><h2>My niyyah</h2>
<div class="it" style="font-size:15pt;margin:.1in 0 .25in">Niyyah means the intention in your heart. Why do I want to do my best this Ramadan?</div>
{lines(5, 't')}
<div class="lab" style="margin-top:.35in">I am going to try to become more...</div>
<div class="row" style="margin-top:.1in">{''.join('<div class="card c" style="height:1.4in;display:flex;align-items:center;justify-content:center;font-weight:700;color:var(--muted)">' + w + '</div>' for w in ['kind','patient','thankful'])}</div>
<div class="muted" style="font-size:12pt;margin-top:.1in">Circle one, or write your own word in the box.</div></div>''')
# 6 hopes
pg(f'''<div class="in"><div class="kicker">My three hopes</div><div class="rule"></div><h2>This Ramadan I want to...</h2>
<div style="margin-top:.3in">
<div class="card" style="margin-bottom:.25in"><div class="lab">Learn</div>{lines(2)}</div>
<div class="card" style="margin-bottom:.25in"><div class="lab">Do</div>{lines(2)}</div>
<div class="card" style="margin-bottom:.25in"><div class="lab">Give</div>{lines(2)}</div>
</div>
<div class="it c" style="margin-top:.1in;font-size:15pt">Allah loves the small deeds done with sincerity.</div></div>''')
# 7 at a glance
cells = ''.join(f'<div class="cell">{i}<b></b></div>' for i in range(1, 31))
pg(f'''<div class="in"><div class="kicker">Ramadan at a glance</div><div class="rule"></div><h2>My 30 days</h2>
<div class="it" style="font-size:14.5pt;margin:.08in 0 .22in">Colour the circle each night when you finish the day's page.</div>
<div class="grid30">{cells}</div></div>''')

# ---------------------------------------------------------------- parts
def opener(part, photo, pos='center'):
    k, rng, title, blurb = PART[part]
    pg(f'''<img class="full" src="{im(photo)}" style="object-position:{pos}">
<div class="opener-card"><div class="kicker">{k}  ·  {rng}</div><div class="rule" style="margin:.14in auto .16in"></div>
<h1 style="font-size:36pt">{title}</h1><div style="font-size:14pt;margin-top:.14in;color:var(--muted)">{blurb}</div></div>''', folio=False)

def part_intro(part, ar, tr, en, src, title2):
    ph = {1: 'p4.jpg', 2: 'p7.jpg', 3: 'p3.jpg'}[part]
    k, rng, title, blurb = PART[part]
    pg(f'''{sprig("right:-.15in;top:.1in;", True)}<div class="in"><div class="kicker">{k}</div><div class="rule"></div><h2>{title2}</h2>
<div class="card sunk" style="margin-top:.35in"><div class="ar">{ar}</div><div class="tr">{tr}</div><div class="en">{en}</div><div class="src">{src}</div></div>
<div class="photo-strip"><img src="{im(ph)}" style="object-position:center 55%"></div>
<div class="lab" style="margin-top:.1in">This part: {rng}</div>
<div style="display:grid;gap:.12in;margin-top:.06in">{ck('Try to fast, or fast part of the day', True)}{ck('Pray with my family', True)}{ck('Read or listen to a little Quran', True)}{ck('Do the day\'s little challenge', True)}</div>
<div class="it" style="margin-top:.3in;font-size:15pt">Tick the boxes on each day's page. Small steps, every day.</div></div>''', cls=f't{part}')

def day(n, part):
    t, ch, q = DAYS[n - 1]
    fact = FACTS.get(n)
    fx = f'<div class="card sunk" style="margin-top:.2in;padding:.15in .25in"><div class="lab" style="margin-bottom:.03in">Did you know?</div><span style="font-size:12.5pt">{fact}</span></div>' if fact else ''
    # alternate sprig corner
    spr = ''
    pg(f'''{spr}<div class="in">
<div class="dayhead"><div class="dnum">{n}</div>
<div><div class="kicker">Day {n}  ·  {PART[part][2]}</div><h2 style="font-size:25pt;margin-top:.05in">{t}</h2></div></div><!--S-->
<div class="card"><div class="lab">Today's little challenge</div><div style="font-size:14.5pt">{ch}</div></div>{fx}
<div><div class="lab" style="margin:0 0 .06in">{q}</div>{lines(4 if fact else 5)}</div>
<div class="two"><div>{ck('Fasted, or tried to', True)}<div style="height:.1in"></div>{ck('Prayed with my family', True)}</div>
<div>{ck('Read some Quran', True)}<div style="height:.1in"></div>{ck('Did my challenge', True)}</div></div>
<div><div class="lab" style="margin:0 0 .02in">Today I am thankful for</div>{lines(2)}</div>
<div style="display:flex;justify-content:space-between;align-items:center"><div class="lab" style="margin:0">My heart feels</div>{FACES}</div>
</div>''', cls=f't{part} frame')

def reflection(part, rng):
    pg(f'''<div class="in"><div class="kicker">Looking back</div><div class="rule"></div><h2>{rng}: what I noticed</h2>
<div class="card" style="margin:.3in 0 .2in"><div class="lab">My favourite day was...</div>{lines(2)}</div>
<div class="card" style="margin-bottom:.2in"><div class="lab">Something kind I did</div>{lines(2)}</div>
<div class="card" style="margin-bottom:.2in"><div class="lab">Something I want to do better</div>{lines(2)}</div>
<div class="card"><div class="lab">Draw a star for every day you tried your best</div><div style="height:.9in"></div></div></div>''', cls=f't{part}')

opener(1, 'p1.jpg')
part_intro(1, 'ذَهَبَ الظَّمَأُ وَابْتَلَّتِ الْعُرُوقُ وَثَبَتَ الأَجْرُ إِنْ شَاءَ اللَّهُ',
           "Dhahabaz-zama'u wabtallatil-'uruqu wa thabatal-ajru in sha Allah", 'The thirst has gone, the veins are wet, and the reward is certain, if Allah wills.',
           'Dua when breaking the fast  ·  Abu Dawud 2357', 'Open your heart')
for n in range(1, 11): day(n, 1)
reflection(1, 'Days 1 to 10')
opener(2, 'p2.jpg', 'center 35%')
part_intro(2, 'وَإِذَا سَأَلَكَ عِبَادِي عَنِّي فَإِنِّي قَرِيبٌ', "Wa idha sa'alaka 'ibadi 'anni fa-inni qarib",
           '"When My servants ask you about Me, I am near."', 'Quran 2:186', 'Grow your heart')
for n in range(11, 21): day(n, 2)
reflection(2, 'Days 11 to 20')
opener(3, 'p3.jpg')
part_intro(3, 'اللَّهُمَّ إِنَّكَ عَفُوٌّ تُحِبُّ الْعَفْوَ فَاعْفُ عَنِّي', "Allahumma innaka 'afuwwun tuhibbul-'afwa fa'fu 'anni",
           '"O Allah, You are the Pardoner and You love to pardon, so pardon me."', 'Dua for Laylat al-Qadr  ·  Tirmidhi 3513', 'Seek the light')
for n in range(21, 31): day(n, 3)
reflection(3, 'Days 21 to 30')

# ---------------------------------------------------------------- back section
# Laylat al-Qadr
pg(f'''<div class="in"><div class="kicker">The night of power</div><div class="rule"></div><h2>Laylat al-Qadr</h2>
<div style="font-size:14.5pt;margin:.2in 0">Laylat al-Qadr is better than a thousand months (Quran 97:3). Many Muslims look for it in the odd nights of the last ten nights of Ramadan (Bukhari 2017). Nobody knows exactly which night it is, so we try to be awake in heart on every one of them.</div>
<div class="photo-frame" style="height:3.4in"><img src="{im('p3.jpg')}" style="object-position:center 60%"></div>
<div class="lab" style="margin-top:.28in">Nights I stayed close to Allah</div>
<div class="row" style="margin-top:.04in">{''.join('<div class="card c" style="padding:.12in"><b class="terra" style="font-size:20pt;font-family:var(--display)">' + str(d) + '</b><div style="height:.3in"></div><div class="ck r" style="justify-content:center"><i></i></div></div>' for d in (21,23,25,27,29))}</div></div>''')
# dua list
pg(f'''<div class="in"><div class="kicker">Ask and hope</div><div class="rule"></div><h2>My dua list</h2>
<div class="it" style="font-size:15pt;margin:.08in 0 .25in">Allah is near and He listens. Write what is in your heart.</div>
{''.join(f'<div style="display:flex;align-items:flex-end;gap:.15in;height:.78in;border-bottom:1.3px solid #D9CBB6"><b class="terra" style="font-family:var(--display);font-size:16pt">{i}</b></div>' for i in range(1, 11))}
<div class="c" style="margin-top:.25in">{moon(52)}</div></div>''')
# giving photo + plan
pg(f'''<img class="full" src="{im('p5.jpg')}">''', folio=False)
pg(f'''<div class="in"><div class="kicker">Giving and kindness</div><div class="rule"></div><h2>My giving plan</h2>
<div class="it" style="font-size:14.5pt;margin:.08in 0 .22in">The Prophet <span class="sw">ﷺ</span> said the one who feeds a fasting person earns the same reward as that person (Tirmidhi 807).</div>
<div class="card" style="margin-bottom:.2in"><div class="lab">Who I will give to</div>{lines(2)}</div>
<div class="card" style="margin-bottom:.2in"><div class="lab">What I will give</div>{lines(2)}</div>
<div class="lab">Sadaqah jar tracker</div>
<div class="dots" style="margin-top:.08in">{''.join('<div class="dot">' + str(i) + '</div>' for i in range(1, 11))}</div>
<div class="dots" style="margin-top:.1in">{''.join('<div class="dot">' + str(i) + '</div>' for i in range(11, 21))}</div>
<div class="dots" style="margin-top:.1in">{''.join('<div class="dot">' + str(i) + '</div>' for i in range(21, 31))}</div>
<div class="muted" style="font-size:12pt;margin-top:.12in">Colour a circle each day you put something in the jar.</div></div>''')
# iftar menu photo + plan
pg(f'''<img class="full" src="{im('p4.jpg')}">''', folio=False)
pg(f'''<div class="in"><div class="kicker">Iftar at our house</div><div class="rule"></div><h2>My iftar menu</h2>
<div class="it" style="font-size:14.5pt;margin:.08in 0 .2in">Dates and water first, then a lovely meal with the people I love.</div>
<table class="gr"><thead><tr><th style="width:1.1in">NIGHT</th><th>WHAT WE ATE</th><th style="width:1.2in">MY RATING</th></tr></thead><tbody>
{''.join('<tr><td style="height:.42in">' + str(i) + '</td><td></td><td>☆ ☆ ☆</td></tr>' for i in range(1, 17))}</tbody></table></div>''')
# recipe cards
def recipe(title, sub):
    pg(f'''<div class="in"><div class="kicker">{sub}</div><div class="rule"></div><h2>{title}</h2>
<div class="card" style="margin:.2in 0;height:2.3in"><div class="lab">A picture of my dish</div></div>
<div class="two"><div class="card"><div class="lab">Ingredients</div>{''.join('<div class="recipe-line"></div>' for _ in range(7))}</div>
<div class="card"><div class="lab">Steps</div>{''.join('<div class="recipe-line"></div>' for _ in range(7))}</div></div>
<div class="card" style="margin-top:.2in"><div class="lab">Taught to me by</div><div class="recipe-line"></div></div></div>''')
recipe('My favourite iftar recipe', 'Recipe card')
# quran tracker
pg(f'''<div class="in"><div class="kicker">My Quran time</div><div class="rule"></div><h2>Quran tracker</h2>
<div class="it" style="font-size:14.5pt;margin:.08in 0 .2in">Write the surah or page you read each day, or the part you listened to.</div>
<div class="grid30" style="grid-template-columns:repeat(5,1fr)">{''.join('<div class="cell" style="height:1.12in">Day ' + str(i) + '<b></b></div>' for i in range(1, 31))}</div></div>''')
# salah and fasting tracker
pg(f'''<div class="in"><div class="kicker">My daily habits</div><div class="rule"></div><h2>Salah and fasting tracker</h2>
<div class="it" style="font-size:14pt;margin:.08in 0 .18in">Tick a box each day you try. Trying is what counts.</div>
<table class="gr"><thead><tr><th>DAY</th><th>FAJR</th><th>DHUHR</th><th>ASR</th><th>MAGHRIB</th><th>ISHA</th><th>FAST</th></tr></thead><tbody>
{''.join('<tr><td>' + str(i) + '</td>' + '<td></td>' * 6 + '</tr>' for i in range(1, 31))}</tbody></table></div>''')
# words
WORDS = [('Sabr', 'Patience: staying calm and trusting Allah.'), ('Shukr', 'Gratitude: saying thank you to Allah.'), ('Sadaqah', 'Giving to others for the sake of Allah.'),
         ('Taqwa', 'Being mindful of Allah in everything we do.'), ('Suhoor', 'The meal before dawn when we begin our fast.'), ('Iftar', 'The meal when we break our fast at sunset.'),
         ('Dua', 'Talking to Allah and asking Him for what we need.'), ('Niyyah', 'The intention in our heart.')]
pg(f'''<div class="in"><div class="kicker">My Ramadan words</div><div class="rule"></div><h2>Words to treasure</h2>
<div style="display:grid;gap:.14in;margin-top:.25in">{''.join('<div class="card" style="padding:.14in .25in;display:flex;gap:.2in;align-items:baseline"><b class="terra" style="font-family:var(--display);font-size:17pt;min-width:1.2in">' + w + '</b><span style="font-size:13.5pt">' + d + '</span></div>' for w, d in WORDS)}</div>
<div class="lab" style="margin-top:.28in">A new word I learned</div>{lines(1)}</div>''')
# draw
pg(f'''<div class="in"><div class="kicker">Make it yours</div><div class="rule"></div><h2>Draw my Ramadan</h2>
<div class="card" style="height:6.7in;margin-top:.25in;border:2.5px dashed var(--sage-soft);box-shadow:none"></div>
<div class="it c" style="margin-top:.2in;font-size:15pt">My Ramadan looks like...</div>{lines(1)}</div>''')
# dear allah
pg(f'''<div class="in"><div class="kicker">From my heart</div><div class="rule"></div><h2>Dear Allah...</h2>
<div class="it" style="font-size:14.5pt;margin:.08in 0 .25in">Write whatever is in your heart: thank-yous, worries, wishes.</div>{lines(18)}</div>''')
# memories
pg(f'''<div class="in"><div class="kicker">Memories</div><div class="rule"></div><h2>Ramadan memories</h2>
<div class="it" style="font-size:14.5pt;margin:.08in 0 .22in">Stick photos or draw pictures of the moments you want to remember.</div>
<div class="two" style="grid-template-rows:2.4in 2.4in;gap:.25in">{''.join('<div class="card" style="border:2px dashed var(--sage-soft);box-shadow:none"></div>' for _ in range(4))}</div>
<div class="lab" style="margin-top:.25in">My best memory</div>{lines(2)}</div>''')
# eid opener
pg(f'''<img class="full" src="{im('p6.jpg')}">
<div class="opener-card"><div class="kicker">The celebration</div><div class="rule" style="margin:.14in auto .16in"></div><h1 style="font-size:40pt">Eid Mubarak!</h1>
<div style="font-size:14pt;margin-top:.14in;color:var(--muted)">You did it, with Allah's help. Now it is time to celebrate, give, hug and be thankful.</div></div>''', folio=False)
# eid plan
pg(f'''<div class="in"><div class="kicker">Getting ready</div><div class="rule"></div><h2>My Eid plan</h2>
<div class="card" style="margin:.25in 0 .2in"><div class="lab">My Eid outfit</div>{lines(1)}</div>
<div class="card" style="margin-bottom:.2in"><div class="lab">People I want to see</div>{lines(3)}</div>
<div class="card" style="margin-bottom:.2in"><div class="lab">Gifts I am giving</div>{lines(2)}</div>
<div class="card"><div class="lab">Food I hope we eat</div>{lines(2)}</div></div>''')
# eid morning
pg(f'''<div class="in"><div class="kicker">Eid morning</div><div class="rule"></div><h2>My Eid checklist</h2>
<div class="it" style="font-size:14pt;margin:.08in 0 .22in">Things many families do on Eid morning, following the Sunnah.</div>
<div style="display:grid;gap:.17in">{ck('Wash and wear my best clothes')}{ck('Eat a few dates before going to Eid prayer (Bukhari 953)')}{ck('Say the takbir on the way to the prayer')}{ck('Pray the Eid prayer with the community')}{ck('Come home by a different way if I can (Bukhari 986)')}{ck('Greet everyone with "Eid Mubarak"')}{ck('Give the Zakat al-Fitr, with my parents, before the prayer')}{ck('Visit family and share sweets')}</div>
<div class="card sunk" style="margin-top:.3in"><div class="lab">A common Eid greeting</div><span style="font-size:14pt">"Taqabbal Allahu minna wa minkum": May Allah accept it from us and from you.</span></div></div>''')
# eid card
pg(f'''<div class="in c"><div class="kicker">Make someone smile</div><div class="rule"></div><h2>Colour my Eid card</h2>
<div class="muted" style="font-size:12.5pt;margin:.08in 0 .1in">Colour it in, cut along the dotted edge, fold, and give it to someone you love.</div>
<div style="border:3px dashed var(--terra-soft);border-radius:22px;height:6.6in;margin-top:.1in;display:flex;flex-direction:column;align-items:center;justify-content:center;background:#fff">
<svg width="2.6in" height="2.6in" viewBox="0 0 100 100"><path d="M64 10a40 40 0 1 0 22 62A34 34 0 0 1 64 10z" fill="none" stroke="#3B2A20" stroke-width="2.2"/>
<polygon points="76,24 80,35 91,35 82,42 86,53 76,46 66,53 70,42 61,35 72,35" fill="none" stroke="#3B2A20" stroke-width="2.2"/></svg>
<div style="font-family:var(--display);font-weight:800;font-size:52pt;color:#fff;-webkit-text-stroke:2.2px #3B2A20;line-height:1">Eid</div>
<div style="font-family:var(--display);font-weight:800;font-size:52pt;color:#fff;-webkit-text-stroke:2.2px #3B2A20;line-height:1.1">Mubarak!</div>
<div style="margin-top:.25in;font-size:13pt;color:var(--muted)">To: ______________________ &nbsp;&nbsp; From: ______________________</div></div></div>''')
# eid journal
pg(f'''<div class="in"><div class="kicker">Eid day</div><div class="rule"></div><h2>My Eid day</h2>
<div class="card" style="margin:.25in 0 .2in"><div class="lab">The best part of Eid was...</div>{lines(2)}</div>
<div class="card" style="margin-bottom:.2in"><div class="lab">Something I gave or shared</div>{lines(2)}</div>
<div class="card" style="margin-bottom:.2in"><div class="lab">A gift I received</div>{lines(1)}</div>
<div class="card"><div class="lab">Draw my Eid</div><div style="height:1.8in"></div></div></div>''')
# thank you
pg(f'''<div class="in"><div class="kicker">Gratitude</div><div class="rule"></div><h2>People I want to thank</h2>
<div class="it" style="font-size:14.5pt;margin:.08in 0 .22in">The Prophet <span class="sw">ﷺ</span> said whoever does not thank people does not thank Allah (Abu Dawud 4811).</div>
{''.join('<div class="card" style="margin-bottom:.16in;padding:.14in .25in"><div class="lab" style="margin-bottom:0">Thank you, ' + '_' * 22 + '</div><div class="lines t"><div></div></div></div>' for _ in range(5))}</div>''')
# dua photo
pg(f'''<img class="full" src="{im('p7.jpg')}">''', folio=False)
pg(f'''<div class="in"><div class="kicker">A closing dua</div><div class="rule"></div><h2>Ya Allah...</h2>
<div class="card sunk" style="margin-top:.3in"><div class="ar">رَبَّنَا تَقَبَّلْ مِنَّا إِنَّكَ أَنتَ السَّمِيعُ الْعَلِيمُ</div><div class="tr">Rabbana taqabbal minna innaka antas-Sami'ul-'Alim</div>
<div class="en">"Our Lord, accept this from us. You are the All-Hearing, the All-Knowing."</div><div class="src">Quran 2:127</div></div>
<div class="lab" style="margin-top:.35in">In my own words, I ask Allah to...</div>{lines(5)}</div>''')
# keep going
pg(f'''<div class="in"><div class="kicker">After Ramadan</div><div class="rule"></div><h2>Three small habits I will keep</h2>
<div class="it" style="font-size:14.5pt;margin:.1in 0 .25in">The Prophet <span class="sw">ﷺ</span> said the most beloved deeds to Allah are the most regular, even if small (Bukhari 6464).</div>
{''.join('<div class="card" style="margin-bottom:.22in;display:flex;gap:.2in;align-items:center"><div class="bignum" style="font-size:44pt">' + str(i) + '</div><div style="flex:1">' + lines(2) + '</div></div>' for i in (1, 2, 3))}
<div class="c" style="margin-top:.1in">{moon(50)}</div></div>''')
# certificate
pg(f'''{sprig("left:.15in;top:.15in;", False)}{sprig("right:.15in;bottom:.15in;transform:rotate(180deg);", False)}
<div class="in c" style="border:3px solid var(--mustard);border-radius:26px;top:.7in;bottom:.7in;left:.7in;right:.7in;padding:.5in .5in;display:flex;flex-direction:column;align-items:center;justify-content:center">
<div>{moon(64)}</div><div class="kicker" style="margin-top:.2in">Certificate of a happy heart</div><div class="rule"></div>
<h1 style="font-size:34pt">Ramadan Star</h1>
<div style="font-size:15pt;margin:.28in 0 .1in">This certificate is proudly given to</div>
<div style="width:4.6in;border-bottom:2px solid var(--terra);height:.5in"></div>
<div style="font-size:14.5pt;margin:.3in .2in .3in">for trying their best, being kind, and keeping their heart close to Allah this Ramadan.</div>
<div class="row" style="width:100%"><div><div style="border-bottom:2px solid var(--sage);height:.45in"></div><div class="muted" style="font-size:11pt;margin-top:.05in">Parent or teacher</div></div>
<div><div style="border-bottom:2px solid var(--sage);height:.45in"></div><div class="muted" style="font-size:11pt;margin-top:.05in">Date</div></div></div></div>''', folio=False)
# colour lantern
LANT = '''<svg viewBox="0 0 200 300" width="4.1in" fill="none" stroke="#3B2A20" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round">
<circle cx="100" cy="14" r="8"/><path d="M100 22 V42"/><path d="M70 62 Q100 24 130 62Z"/><path d="M62 62 H138"/><path d="M62 62 L50 100 H150 L138 62"/>
<path d="M50 100 Q36 170 56 232 H144 Q164 170 150 100"/><path d="M82 100 Q70 170 80 232 M118 100 Q130 170 120 232 M100 100 V232"/>
<path d="M56 232 L66 252 H134 L144 232"/><path d="M92 252 V272 M108 252 V272 M84 272 H116"/><circle cx="100" cy="166" r="14"/>
<path d="M60 118 Q100 134 140 118 M58 206 Q100 222 142 206"/></svg>'''
pg(f'''<div class="in c"><div class="kicker">Colour me in</div><div class="rule"></div><h2>My Ramadan lantern</h2>
<div style="margin-top:.3in">{LANT}</div></div>''')
MOS = '''<svg viewBox="0 0 400 260" width="6.4in" fill="none" stroke="#3B2A20" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round">
<path d="M10 250 H390"/><path d="M110 250 V150 Q200 40 290 150 V250"/><path d="M200 38 V16"/><path d="M194 24 H206"/>
<path d="M150 250 V190 Q150 168 170 168 Q190 168 190 190 V250 M210 250 V190 Q210 168 230 168 Q250 168 250 190 V250"/>
<path d="M50 250 V110 L60 96 L70 110 V250 M52 110 H68 M48 150 H72"/><path d="M60 96 V76 M54 82 Q60 66 66 82"/>
<path d="M330 250 V110 L340 96 L350 110 V250 M332 110 H348 M328 150 H352"/><path d="M340 96 V76 M334 82 Q340 66 346 82"/>
<path d="M90 250 V190 Q90 176 100 176 Q110 176 110 190 V250 M290 250 V190 Q290 176 300 176 Q310 176 310 190 V250"/></svg>'''
pg(f'''<div class="in c"><div class="kicker">Colour me in</div><div class="rule"></div><h2>Mosque and stars</h2>
<div style="margin-top:.45in">{MOS}</div>
<div style="margin-top:.3in">{''.join(moon(46, '#fff') for _ in range(1))}</div>
<div class="it" style="font-size:15pt;margin-top:.1in">Add stars, a crescent and your favourite colours to the night sky.</div></div>''')
# back
pg(f'''{sprig("right:-.2in;top:-.1in;", True)}{sprig("left:-.2in;bottom:-.1in;transform:rotate(180deg) scaleX(-1);", False)}
<div class="in c" style="display:flex;flex-direction:column;justify-content:center;align-items:center">
<div>{moon(60)}</div><h2 style="margin-top:.3in">Barakallahu feekum</h2><div class="rule"></div>
<div style="font-size:14.5pt;max-width:5.2in">Thank you for sharing this journal. If you enjoyed it, a grown-up can leave an honest review on Amazon to help other families find it.</div>
<div class="card sunk" style="margin-top:.4in;max-width:5.2in"><div class="lab">For parents</div><span style="font-size:13.5pt">Looking for gentle, practical guidance for the whole year? Read <i>Hearts Before Habits</i> by Tabasum Majeed, and find free printables and articles at islamicparenting101.com.</span></div></div>{FOOTER}''', folio=False)

assert len(pages) == 72, len(pages)
doc = f'<!doctype html><html><head><meta charset="utf-8"><title>My Ramadan Journal</title>{FONTS}<style>{CSS}</style></head><body>{"".join(pages)}</body></html>'
path = os.path.join(OUT, 'journal.html'); open(path, 'w', encoding='utf-8').write(doc)
pdf = os.path.join(OUT, 'journal-interior.pdf')
subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--allow-file-access-from-files', '--virtual-time-budget=20000', '--no-pdf-header-footer',
                f'--print-to-pdf={pdf}', 'file:///' + path.replace('\\', '/')], check=True, capture_output=True)
print('pages', len(pages), 'pdf', os.path.getsize(pdf) // 1024, 'KB')
