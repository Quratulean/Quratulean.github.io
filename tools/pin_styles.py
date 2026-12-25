"""Pins in the 8 styles from David Kowalski's Pinterest videos (studied 2026-12-10), made original for our brand:
photo + text band, two photos + middle band, 4-photo collage, flat illustrated poster, checklist cover,
editorial serif, scrapbook, huge-text curiosity. Photos come from img/photos/<slug>.jpg.
usage: python tools/pin_styles.py [--queue] [name ...]   -> pins/style/<name>.jpg (local Chrome)"""
import sys, os, json, html, subprocess, tempfile
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = r'C:/Program Files/Google/Chrome/Application/chrome.exe'
SITE = 'https://islamicparenting101.com'
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;0,900;1,600&family=Oswald:wght@600;700&family=Lato:wght@400;700;900&family=Dancing+Script:wght@700&family=Caveat:wght@700&display=swap" rel="stylesheet">'
C = dict(cream='#FBF5EC', terra='#A8553F', sage='#4F7358', mus='#D9A94A', blush='#F3D9CF', ink='#3B2A20', blue='#4E7388')
E = html.escape
def ph(slug): return 'file:///' + os.path.join(ROOT, 'img', 'photos', slug + '.jpg').replace(os.sep, '/')
URL = '<div class="url">ISLAMICPARENTING101.COM</div>'
BASE = f'''*{{margin:0;box-sizing:border-box}}html,body{{width:1000px;height:1500px;overflow:hidden;background:{C['cream']}}}
.url{{position:absolute;left:0;right:0;bottom:30px;text-align:center;font:900 22px Lato,sans-serif;letter-spacing:.2em;color:{C['ink']}}}
.img{{background-size:cover;background-position:center}}'''

def flower(c, s=60, ctr=None):
    pet = ''.join(f'<ellipse cx="30" cy="14" rx="9" ry="14" fill="{c}" transform="rotate({a} 30 30)"/>' for a in range(0, 360, 60))
    return f'<svg width="{s}" height="{s}" viewBox="0 0 60 60">{pet}<circle cx="30" cy="30" r="8" fill="{ctr or C["mus"]}"/></svg>'

# 1. photo + solid text band
def band(p):
    return f'''<style>{BASE}.top{{position:absolute;inset:0 0 560px 0}}
.b{{position:absolute;left:0;right:0;bottom:0;height:600px;background:{C['terra']};color:#fff;text-align:center;padding:60px 60px 0}}
.k{{font:900 26px Lato;letter-spacing:.24em;color:{C['blush']}}}.h{{font:900 96px/1.02 "Playfair Display",serif;margin:22px 0}}
.s{{font:700 36px/1.3 Lato}}.b .url{{color:#fff}}</style>
<div class="top img" style="background-image:url({ph(p['slug'])});background-position:{p.get('pos','center')}"></div>
<div class="b"><div class="k">{p['kick']}</div><div class="h">{p['head']}</div><div class="s">{p['sub']}</div>{URL}</div>'''

# 2. two photos with the headline band in the middle
def two(p):
    a, b = p['photos']
    return f'''<style>{BASE}.p{{position:absolute;left:0;right:0;height:560px}}
.m{{position:absolute;left:0;right:0;top:520px;height:460px;background:{C['cream']};text-align:center;padding:44px 50px;border-top:10px solid {C['mus']};border-bottom:10px solid {C['mus']}}}
.n{{font:700 150px/0.9 Oswald;color:{C['terra']}}}.h{{font:900 68px/1.05 "Playfair Display",serif;color:{C['ink']};margin-top:6px}}
.s{{font:700 30px Lato;color:{C['sage']};margin-top:16px;letter-spacing:.06em}}
.url{{color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.7)}}</style>
<div class="p img" style="top:0;background-image:url({ph(a)})"></div><div class="p img" style="bottom:0;background-image:url({ph(b)})"></div>
<div class="m"><div class="n">{p['num']}</div><div class="h">{p['head']}</div><div class="s">{p['sub']}</div></div>{URL}'''

# 3. four-photo collage with a centre label
def collage(p):
    cells = ''.join(f'<div class="img c" style="background-image:url({ph(s)})"></div>' for s in p['photos'])
    return f'''<style>{BASE}.g{{position:absolute;inset:0;display:grid;grid-template:1fr 1fr/1fr 1fr;gap:12px;background:{C['cream']}}}
.lab{{position:absolute;left:90px;right:90px;top:470px;background:{C['cream']};border-radius:28px;text-align:center;padding:48px 40px;box-shadow:0 20px 50px rgba(0,0,0,.3);border:6px solid {C['sage']}}}
.k{{font:900 26px Lato;letter-spacing:.22em;color:{C['sage']}}}.h{{font:900 92px/1 "Playfair Display",serif;color:{C['ink']};margin:16px 0}}
.s{{font:700 42px "Dancing Script",cursive;color:{C['terra']}}}.url{{bottom:24px;color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.8)}}</style>
<div class="g">{cells}</div><div class="lab"><div class="k">{p['kick']}</div><div class="h">{p['head']}</div><div class="s">{p['sub']}</div></div>{URL}'''

# 4. flat illustrated poster (no photo): moon, lanterns, mother & child
def poster(p):
    lan = lambda x, h, c: f'<g transform="translate({x},0)"><line x1="0" y1="0" x2="0" y2="{h}" stroke="{C["mus"]}" stroke-width="3"/><rect x="-28" y="{h}" width="56" height="84" rx="22" fill="{c}"/><rect x="-16" y="{h+14}" width="32" height="56" rx="14" fill="{C["mus"]}" opacity=".8"/></g>'
    stars = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".8"/>' for x, y, r in [(120,180,4),(860,140,5),(720,300,3),(200,420,3),(900,520,4),(80,620,3),(520,90,3)])
    return f'''<style>{BASE}body{{background:#24344A}}.t{{position:absolute;left:0;right:0;top:500px;text-align:center;color:#fff;padding:0 60px}}
.k{{font:900 26px Lato;letter-spacing:.24em;color:{C['mus']}}}.h{{font:900 104px/1 "Playfair Display",serif;margin:18px 0}}
.s{{font:700 38px/1.3 Lato;color:{C['blush']}}}.url{{color:{C['mus']}}}</style>
<svg style="position:absolute;inset:0" width="1000" height="1500">{stars}
<circle cx="770" cy="250" r="110" fill="{C['mus']}"/><circle cx="820" cy="215" r="100" fill="#24344A"/>
{lan(140,90,C['terra'])}{lan(260,160,C['sage'])}{lan(380,60,C['blush'])}
<path d="M0 1500V1180q250-90 500 0t500 0V1500z" fill="#1A2738"/>
<g transform="translate(500,1190)"><circle cx="-70" cy="-120" r="52" fill="{C['blush']}"/><path d="M-160 120q0-190 90-190t90 190z" fill="{C['terra']}"/>
<path d="M-125-130q55-90 110 0q-5-60-55-62q-50 2-55 62z" fill="{C['sage']}"/>
<circle cx="80" cy="-20" r="36" fill="{C['blush']}"/><path d="M20 120q0-120 60-120t60 120z" fill="{C['mus']}"/></g>
</svg><div class="t"><div class="k">{p['kick']}</div><div class="h">{p['head']}</div><div class="s">{p['sub']}</div></div>{URL}'''

# 5. checklist / printable cover
def check(p):
    items = ''.join(f'<li><i></i>{E(x)}</li>' for x in p['items'])
    return f'''<style>{BASE}body{{background:{C['blush']}}}.pg{{position:absolute;left:60px;right:60px;top:60px;bottom:110px;background:{C['cream']};border-radius:20px;box-shadow:0 18px 40px rgba(0,0,0,.18);padding:56px 64px}}
.k{{font:900 24px Lato;letter-spacing:.22em;color:{C['terra']}}}.h{{font:900 84px/1 "Playfair Display",serif;color:{C['ink']};margin:14px 0 30px}}
ul{{list-style:none;padding:0;columns:1}}li{{font:700 {p.get('fs',40)}px/1.15 Lato;color:{C['ink']};display:flex;align-items:center;gap:24px;margin:0 0 {p.get('gap',33)}px}}
li i{{flex:none;width:44px;height:44px;border:4px solid {C['sage']};border-radius:8px}}.f{{position:absolute;right:40px;top:40px}}
.tag{{position:absolute;left:64px;bottom:40px;font:700 46px Caveat,cursive;color:{C['sage']}}}</style>
<div class="pg"><div class="f">{flower(C['terra'],90)}</div><div class="k">{p['kick']}</div><div class="h">{p['head']}</div><ul>{items}</ul><div class="tag">{p['sub']}</div></div>{URL}'''

# 6. editorial serif (magazine cover)
def editorial(p):
    return f'''<style>{BASE}body{{background:#F6EFE4}}.ph{{position:absolute;left:60px;right:60px;top:500px;height:800px;border-radius:6px}}
.k{{position:absolute;left:60px;top:70px;font:900 24px Lato;letter-spacing:.3em;color:{C['terra']}}}
.h{{position:absolute;left:60px;right:60px;top:120px;font:600 italic 104px/1 "Playfair Display",serif;color:{C['ink']}}}
.h b{{font-style:normal;font-weight:900;color:{C['terra']}}}.ln{{position:absolute;left:60px;top:470px;width:880px;height:2px;background:{C['ink']}}}
.s{{position:absolute;left:60px;right:60px;top:1330px;font:700 32px/1.3 Lato;color:{C['ink']};text-align:center}}.url{{bottom:28px;color:{C['terra']}}}</style>
<div class="k">{p['kick']}</div><div class="h">{p['head']}</div><div class="ln"></div>
<div class="ph img" style="background-image:url({ph(p['slug'])})"></div><div class="s">{p['sub']}</div>{URL}'''

# 7. scrapbook: taped photo on paper, handwritten notes
def scrap(p):
    notes = ''.join(f'<div class="n">&#10047; {E(x)}</div>' for x in p['items'])
    return f'''<style>{BASE}body{{background:{C['cream']} repeating-linear-gradient(0deg,transparent 0 58px,#E8DCCB 58px 60px)}}
.h{{position:absolute;left:60px;right:60px;top:60px;font:900 92px/1 "Playfair Display",serif;color:{C['ink']}}}.h span{{color:{C['sage']}}}
.pol{{position:absolute;left:120px;top:360px;width:760px;background:#fff;padding:24px 24px 90px;transform:rotate(-3deg);box-shadow:0 14px 34px rgba(0,0,0,.22)}}
.pic{{height:560px}}.cap{{position:absolute;left:0;right:0;bottom:22px;text-align:center;font:700 48px Caveat,cursive;color:{C['terra']}}}
.tape{{position:absolute;width:190px;height:52px;background:rgba(217,169,74,.65);top:-22px}}
.ns{{position:absolute;left:110px;right:90px;top:1110px;transform:rotate(1deg)}}.n{{font:700 62px/1.25 Caveat,cursive;color:{C['ink']}}}
.f1{{position:absolute;right:50px;top:300px}}.f2{{position:absolute;left:30px;top:1080px}}</style>
<div class="h">{p['head']}</div><div class="pol"><span class="tape" style="left:-30px;transform:rotate(-30deg)"></span><span class="tape" style="right:-30px;transform:rotate(30deg)"></span>
<div class="img pic" style="background-image:url({ph(p['slug'])})"></div><div class="cap">{E(p['cap'])}</div></div>
<div class="f1">{flower(C['terra'],80)}</div><div class="f2">{flower(C['sage'],60)}</div><div class="ns">{notes}</div>{URL}'''

# 8. huge-text curiosity on high contrast
def huge(p):
    return f'''<style>{BASE}body{{background:{C['sage']}}}.t{{position:absolute;left:70px;right:70px;top:120px;color:#fff}}
.h{{font:700 150px/0.95 Oswald;text-transform:uppercase;letter-spacing:-1px}}.h span{{color:{C['mus']}}}
.s{{font:600 italic 60px/1.15 "Playfair Display",serif;margin-top:40px;color:{C['cream']}}}
.ph{{position:absolute;left:70px;right:70px;bottom:110px;height:560px;border-radius:24px;border:8px solid {C['cream']}}}
.url{{color:#fff}}</style><div class="t"><div class="h">{p['head']}</div><div class="s">{p['sub']}</div></div>
<div class="ph img" style="background-image:url({ph(p['slug'])})"></div>{URL}'''

S = dict(band=band, two=two, collage=collage, poster=poster, check=check, editorial=editorial, scrap=scrap, huge=huge)
PINS = [
 dict(name='sleep-band', style='band', slug='how-much-sleep-does-my-child-need', board='mom', kick='SLEEP CHART BY AGE',
      head='How Much Sleep Does My Child Need?', sub='Hours by age + a calm bedtime routine',
      title='How Much Sleep Does My Child Need? Sleep Chart by Age',
      desc='How much sleep does my child need? See the sleep chart by age, signs your child is overtired and a gentle bedtime routine for Muslim families that also makes Fajr easier.'),
 dict(name='screenfree-two', style='two', slug='screen-free-activities-for-muslim-kids', board='gentle',
      photos=['screen-free-activities-for-muslim-kids', 'ramadan-activities-for-muslim-kids'], num='40', head='Screen-Free Activities for Muslim Kids', sub='IDEAS BY AGE · TODDLERS TO TEENS',
      title='40 Screen-Free Activities for Muslim Kids (Ideas by Age)',
      desc='40 screen-free activities for Muslim kids, sorted by age, from toddlers to teens: crafts, games, outdoor ideas and faith-filled family time, plus what to say when they protest.'),
 dict(name='countdown-collage', style='collage', slug='ramadan-countdown-for-kids', board='ramadan', kick='RAMADAN WITH KIDS',
      photos=['ramadan-countdown-for-kids', 'ramadan-decoration-ideas-for-kids', 'ramadan-activities-for-muslim-kids', 'ramadan-gift-ideas-for-kids'],
      head='Ramadan Countdown for Kids', sub='30 days of small joys',
      title='Ramadan Countdown for Kids | 30-Day Calendar of Small Joys',
      desc='A 30-day Ramadan countdown for kids: three simple phases of small daily joys that build excitement for Ramadan, with ideas by age and a five-minute evening routine.'),
 dict(name='taraweeh-poster', style='poster', slug='taraweeh-with-toddlers', board='ramadan', kick='A CALM PLAN FOR MOMS',
      head='Taraweeh With Toddlers', sub='A quiet bag, the right spot<br>and a gentle exit plan',
      title='Taraweeh With Toddlers | A Calm Plan for Muslim Moms',
      desc='Taraweeh with toddlers doesn’t have to be stressful: choose a plan for the season, pack a quiet bag, pick your spot, give your toddler a small job and plan a gentle exit.'),
 dict(name='duas-check', style='check', slug='daily-duas-for-kids', board='dua', kick='CHECKLIST FOR KIDS',
      head='12 Daily Duas for Kids', sub='Learn one a week, tick it off!',
      items=['Waking up', 'Before eating', 'After eating', 'Entering the bathroom', 'Leaving home', 'Getting in the car', 'Sneezing', 'When upset or worried', 'When you learn something', 'For your parents', 'Before sleeping', 'A du’a for the heart'],
      title='12 Daily Duas for Kids | Checklist for Muslim Children',
      desc='12 easy daily duas every Muslim child can learn: waking up, eating, leaving home, sneezing, before sleeping and more. Learn one a week with this gentle checklist and a 12-week plan.'),
 dict(name='allah-editorial', style='editorial', slug='teach-kids-about-allah', board='gentle', kick='FOR MUSLIM MOMS',
      head='How to Teach Kids About <b>Allah</b>, Gently', sub='Love first, simple words, everyday moments',
      title='How to Teach Kids About Allah | Gentle Ideas for Muslim Moms',
      desc='How to teach kids about Allah gently: start with love, use simple words and everyday moments, and answer their big questions in a way that builds a warm, lasting faith.'),
 dict(name='quran-scrap', style='scrap', slug='teach-quran-to-kids-at-home', board='salah',
      head='Teach Quran at Home <span>Without the Tears</span>', cap='10–15 minutes a day',
      items=['Love first, then lessons', 'A cosy Quran corner', 'A 4-week starter plan'],
      title='How to Teach Quran to Kids at Home | Gentle 10-Minute Routine',
      desc='How to teach Quran to kids at home without tears: a gentle 10–15 minute daily routine, tips by age, a cosy Quran corner and a simple four-week starter plan for busy moms.'),
 dict(name='teen-huge', style='huge', slug='when-your-teen-stops-praying', board='salah',
      head='Your teen <span>stopped</span> praying?', sub='Read this before you say a word.',
      title='When Your Teen Stops Praying | What to Say (and Not Say)',
      desc='When your teen stops praying, what you say next matters. Gentle, practical steps for Muslim parents to reconnect, keep the door open and help your teen come back to salah.'),

 # batch 2 (2026-12-10): articles that had no pins
 dict(name='ramadan-prep-check', style='check', slug='prepare-for-ramadan-with-kids', board='ramadan', kick='6-WEEK PLAN · RAMADAN',
      head='Prepare for Ramadan With Kids', sub='A little each week, starting now', fs=50, gap=92,
      items=['Talk before you plan', 'Move sleep earlier, slowly', 'A 5-minute Quran habit', 'Plan the food once', 'Excitement kids can see'],
      title='How to Prepare for Ramadan With Kids | 6-Week Plan Checklist',
      desc='How to prepare for Ramadan with kids in 6 gentle weeks: talk first, move sleep earlier, start a 5-minute Quran habit, plan the food once and build excitement kids can see. Start a few weeks before Ramadan.'),
 dict(name='grocery-check', style='check', slug='ramadan-meal-plan-with-kids', board='ramadan', kick='FREE PRINTABLE · RAMADAN',
      head='Ramadan<br>Grocery List', sub='Stock up once, then shop weekly', fs=52, gap=86,
      items=['Dates and milk for iftar', 'Oats, eggs and bananas', 'Lentils, rice and chickpeas', 'Freezer: samosas, paratha', 'Fresh: onions, garlic, ginger', 'Water bottles for the kids'],
      title='Free Ramadan Grocery List Printable | Suhoor and Iftar Shopping List',
      desc='A free printable Ramadan grocery list for Muslim families: a stock-up page with the pantry basics for easy suhoor and iftar, plus a weekly grocery list with space to plan each night of iftar. Shop once a week and keep Ramadan calm and on budget.'),
 dict(name='crafts-check', style='check', slug='ramadan-crafts-for-kids', board='ramadan', kick='FREE TEMPLATES · RAMADAN &amp; EID',
      head='Ramadan Crafts<br>for Kids', sub='10 easy crafts from things you have', fs=52, gap=86,
      items=['Moon-phase paper plate', 'Cereal-box masjid collage', 'Handmade Quran bookmark', 'Tissue-paper star window', 'Fold-and-colour Eid cards', 'Thirty-hearts kindness chain'],
      title='Easy Ramadan Crafts for Kids | 10 Ramadan and Eid Craft Ideas',
      desc='Ten easy Ramadan and Eid crafts for kids, sorted by age: a moon-phase paper plate, a cereal-box masjid, a Quran bookmark, a star window and Eid cards, each with a short talk-while-you-make line. Includes free printable craft templates.'),
 dict(name='crafts-huge', style='huge', slug='ramadan-crafts-for-kids', board='ramadan',
      head='The <span>4 pm</span> Ramadan fix', sub='One calm craft before iftar.',
      title='Ramadan Activities for Kids Before Iftar | Calm Craft Ideas',
      desc='Kids restless in the long hour before iftar? These simple Ramadan crafts turn the 4 pm slump into calm, shared time: paper plate moons, masjid collages and Eid cards made from things you already have, with free templates to print.'),
 dict(name='lunchbox-check', style='check', slug='halal-lunchbox-ideas-for-kids', board='printables', kick='FREE LUNCHBOX PLANNER',
      head='Halal Lunchbox<br>Ideas for Kids', sub='40 easy school lunches, no fuss', fs=52, gap=86,
      items=['Chicken and sweetcorn wrap', 'Pasta salad with cheese', 'Falafel and hummus pot', 'Egg muffins and fruit', 'Soup or curry in a flask', 'Two dates and a note'],
      title='Halal Lunchbox Ideas for Kids | 40 Easy School Lunch Ideas',
      desc='Forty easy halal lunchbox ideas for kids: wraps, no-sandwich lunches, warm flask meals and fruit and veg extras, with a simple five-part lunchbox formula, picky-eater swaps and a free printable weekly lunchbox planner.'),
 dict(name='lunchbox-huge', style='huge', slug='halal-lunchbox-ideas-for-kids', board='gentle',
      head='Same sandwich, <span>back home</span> again?', sub='Try the 5-box lunch formula.',
      title='School Lunch Ideas for Picky Eaters | Halal Lunchbox Formula',
      desc='Tired of the uneaten sandwich coming home? Use one simple formula, main, protein, fruit, veg and a small extra, to pack halal school lunches your kids will actually eat, plus gentle tips for picky eaters and a free planner.'),
 dict(name='hospitalbag-check', style='check', slug='hospital-bag-checklist-for-muslim-moms', board='mom', kick='PREGNANCY · NEW BABY',
      head='Hospital Bag<br>for Muslim Moms', sub='what to pack, from a mom who has been there', fs=52, gap=86,
      items=['Nursing hijab + instant hijab', 'Front-opening abaya', 'Soft dates for you and baby', 'Peri bottle for istinja', 'Du\u2019a card + Quran offline', 'Prayer mat for your husband'],
      title='Hospital Bag Checklist for Muslim Moms | What to Pack',
      desc='A hospital bag checklist for Muslim moms: modest clothes for a busy ward, a nursing hijab, dates for labour and tahneek, a du\u2019a card, what baby needs, your husband\u2019s bag and the mistakes to skip. Pack it by 36 weeks.'),
 dict(name='hospitalbag-huge', style='huge', slug='hospital-bag-checklist-for-muslim-moms', board='mom',
      head='Packing for birth? <span>Don\u2019t forget</span> these.', sub='The modest mom\u2019s hospital bag list.',
      title='What to Pack in Your Hospital Bag | Modest Muslim Mom List',
      desc='What do Muslim moms forget in the hospital bag? A nursing hijab, a front-opening abaya, soft dates, a peri bottle and a plan for staff knocking first. Here is the full modest hospital bag checklist for mom, baby and dad.'),
 dict(name='siblings-huge', style='huge', slug='sibling-rivalry-islamic-parenting', board='gentle',
      head='Your kids fight <span>all</span> day?', sub='Try this calm 5-step reset tonight.',
      title='Sibling Rivalry in Islam | What to Do When Kids Fight',
      desc='Sibling rivalry in Islam: what the story of Yusuf teaches parents, the Prophet’s ﷺ instruction about fairness, a five-step reset for the moment and a two-week plan for calmer siblings.'),
 dict(name='eid-collage', style='collage', slug='how-to-make-eid-special-for-kids', board='ramadan', kick='EID WITH KIDS',
      photos=['how-to-make-eid-special-for-kids', 'ramadan-gift-ideas-for-kids', 'ramadan-decoration-ideas-for-kids', 'ramadan-family-routine'],
      head='Make Eid Special for Kids', sub='a calm mom’s plan',
      title='How to Make Eid Special for Kids | Sunnah Traditions & Calm Plan',
      desc='How to make Eid special for kids: five Sunnah traditions, a calm Eid morning routine, ideas by age, a night-before setup and gifts and Eidi without tears, even when Eid feels small.'),
 dict(name='praying-band', style='band', slug='praying-with-kids-around-you', board='salah', kick='FOR BUSY MOMS',
      head='Praying With Kids Around You', sub='A calm salah routine, step by step',
      title='Praying With Kids Around You | Calm Salah Routine for Busy Moms',
      desc='Praying with kids around you feels hard, and that is normal. See what the Sunnah shows, a calm step-by-step salah routine, ideas by age and what to do when children talk or fight during your prayer.'),
 dict(name='mealplan-poster', style='poster', slug='ramadan-meal-plan-with-kids', board='ramadan', kick='RAMADAN WITH KIDS',
      head='Ramadan Meal Plan for Families', sub='Easy suhoor &amp; iftar ideas<br>+ a sample week',
      title='Ramadan Meal Plan for Families | Easy Suhoor and Iftar Ideas',
      desc='An easy Ramadan meal plan for families: four simple rules, slow-energy suhoor, a gentle iftar, a sample week that won’t wear you out, batch cooking tips and ways to get the kids involved.'),
 dict(name='bodysafety-editorial', style='editorial', slug='body-safety-for-muslim-kids', board='gentle', kick='A GENTLE ISLAMIC GUIDE',
      head='Body Safety for <b>Muslim Kids</b>', sub='Simple rules to teach by age, with scripts you can use',
      title='Body Safety for Muslim Kids | A Gentle Islamic Guide by Age',
      desc='Body safety for Muslim kids, taught gently: what Islam already gives us, simple rules by age, the one sentence every child needs to hear, scripts you can use and what to do if a child tells you something.'),
 dict(name='firstphone-scrap', style='scrap', slug='first-phone-social-media-for-teens', board='gentle',
      head='Your Teen’s <span>First Phone</span>', cap='readiness, not just age',
      items=['Write an agreement together', 'Protect the gaze, gently', 'Make it a means of good'],
      title='First Phone for Your Teen | An Islamic Guide to Screens',
      desc='Giving your teen a first phone? An Islamic guide to screens: readiness, not just age, a family agreement you write together, protecting the gaze without a siege and what to do when rules are broken.'),
 dict(name='guide-two', style='two', slug='islamic-parenting-guide', board='gentle',
      photos=['islamic-parenting-guide', 'gentle-parenting-in-islam'], num='5', head='Foundations of Islamic Parenting', sub='THE COMPLETE GUIDE FOR MUSLIM MOMS',
      title='Islamic Parenting Guide | 5 Foundations for Muslim Moms',
      desc='Islamic parenting, the complete guide for Muslim moms: five foundations, what to do at every age, daily habits that make the biggest difference and what to say when things go wrong.'),
 dict(name='sadaqah-check', style='check', slug='teach-kids-about-sadaqah-in-ramadan', board='ramadan', kick='FREE IDEAS · NO MONEY NEEDED',
      head='6 Ways Kids Can Give Sadaqah', sub='Every kind deed counts', fs=50, gap=82,
      items=['A smile for someone', 'Share a snack', 'Help set the iftar table', 'Drop a coin in the jar', 'Carry a food bag', 'One secret good deed'],
      title='6 Ways Kids Can Give Sadaqah in Ramadan (No Money Needed)',
      desc='Teach kids about sadaqah in Ramadan with 6 simple ways to give, from a smile and a shared snack to a sadaqah jar and a secret good deed. A gentle plan by age for Muslim moms.'),
 dict(name='sadaqah-band', style='band', slug='teach-kids-about-sadaqah-in-ramadan', board='ramadan', kick='RAMADAN WITH KIDS',
      head='How to Teach Kids About Sadaqah', sub='What to say by age + a 4-week plan',
      title='How to Teach Kids About Sadaqah in Ramadan | Plan by Age',
      desc='How to teach kids about sadaqah in Ramadan: what to say at each age, a simple four-week giving plan, a sadaqah jar you can make in ten minutes and scripts for when they say it is my money.'),
 dict(name='last10-huge', style='huge', slug='last-10-nights-of-ramadan-with-kids', board='ramadan',
      head='\u201cWhat if I\u2019m asleep and I <span>miss</span> it?\u201d', sub='What to say to your child about Laylatul Qadr.',
      title='How to Explain Laylatul Qadr to a Child Who Is Tired?',
      desc='How to explain Laylatul Qadr to a child, including the little one who is scared of sleeping through it. Simple words for ages 2 to 13+, a gentle script and one short du\u2019a to make together before bed.'),
 dict(name='gooddeeds-check', style='check', slug='ramadan-good-deeds-for-kids', board='ramadan', kick='FREE IDEAS · RAMADAN',
      head='30 Good Deeds<br>for Ramadan', sub='One small deed a day. Tick them off!',
      items=['Set the iftar table', 'Say salaam first', 'Take dates next door', 'Call a grandparent', 'Donate a toy', 'Help make iftar', 'Draw a card for a neighbour', 'Do one secret good deed', 'Forgive someone', 'Pray for the whole family'],
      title='30 Ramadan Good Deeds for Kids | A Day-by-Day Kindness List',
      desc='30 Ramadan good deeds for kids, one for every day: setting the iftar table, taking dates to a neighbour, donating a toy and one secret kindness. Easy ideas for ages 3 to 13 plus a good deeds jar to make tonight.'),
 dict(name='gooddeeds-band', style='band', slug='ramadan-good-deeds-for-kids', board='ramadan', kick='RAMADAN GOOD DEEDS',
      head='Ramadan Good Deeds for Kids', sub='30 easy ideas + a jar to make tonight',
      title='Ramadan Good Deeds for Kids: 30 Easy Kindness Ideas by Week',
      desc='Looking for Ramadan good deeds for kids? Here are 30 small kindness ideas grouped by week, from caring at home to giving quietly, with a ten-minute good deeds jar and gentle scripts for when kids resist.'),
]

def render(p, out, tmp):
    src = os.path.join(tmp, p['name'] + '.html')
    open(src, 'w', encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8">{FONTS}</head><body>{S[p["style"]](p)}</body></html>')
    png = os.path.join(tmp, p['name'] + '.png')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--virtual-time-budget=8000',
                    '--window-size=1000,1500', f'--screenshot={png}', 'file:///' + src.replace(os.sep, '/')], check=True, capture_output=True)
    Image.open(png).convert('RGB').save(os.path.join(out, p['name'] + '.jpg'), quality=86)

def queue():
    """Append new pins, spread so no link appears twice within 7 days (5 pins a day)."""
    path = os.path.join(ROOT, 'docs', 'pin-queue.json'); q = json.load(open(path, encoding='utf-8'))
    L = q['pins']; have = {e['title'] for e in L}
    for p in PINS:
        if p['title'] in have: continue
        link = f"{SITE}/{p['slug']}.html"
        d = p['desc'] + ' Save this pin and read the full guide at islamicparenting101.com.'
        e = {'board_id': None, 'board': p['board'], 'title': p['title'], 'image': f"{SITE}/pins/style/{p['name']}.jpg", 'link': link, 'description': d}
        L.append(e)
    B = {x['board']: x['board_id'] for x in L if x['board_id']}
    for e in L: e['board_id'] = e['board_id'] or B[e['board']]
    for i, e in enumerate(L, 1): e['n'] = i; e['day'] = (i - 1) // 5 + 1
    t = [e['title'] for e in L]; assert len(set(t)) == len(t), 'dup title'
    json.dump(q, open(path, 'w', encoding='utf-8'), indent=1); print(len(L), 'pins in queue')

if __name__ == '__main__':
    out = os.path.join(ROOT, 'pins', 'style'); os.makedirs(out, exist_ok=True)
    names = [a for a in sys.argv[1:] if not a.startswith('--')]
    with tempfile.TemporaryDirectory() as tmp:
        for p in PINS:
            if not names or p['name'] in names: render(p, out, tmp); print('wrote', p['name'])
    if '--queue' in sys.argv: queue()
