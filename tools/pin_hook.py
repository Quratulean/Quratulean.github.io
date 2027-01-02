"""Click pins: photo + a headline that holds the answer back + a button that says what is waiting on the site.
Photos: img/hook/<name>.jpg (free Google Flow, 1000x1500). Output: pins/hook/<name>.jpg
usage: python tools/pin_hook.py [name ...]   (renders with local Google Chrome)"""
import sys, os, html, subprocess, tempfile
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = 'https://islamicparenting101.com/'
PINS = [
 dict(name='westhook', kick='MUSLIM KIDS IN THE WEST', head='Your child feels <em>different</em> at school.', sub='Here is exactly what to say.', btn='Get the 7 sentences', link=S+'raising-muslim-kids-in-the-west.html', title='Your Muslim Child Feels Different at School? Here Is What to Say'),
 dict(name='dadsujood', f1=27, f2=37, kick='FOR MUSLIM DADS', head='Toddler on your back in <em>sujood?</em>', sub='You\'re in very good company.', btn='Read what he ﷺ did', link=S+'gentle-parenting-for-muslim-dads.html', title='Toddler Climbing on Dad in Sujood? Read This First'),
 dict(name='say', kick='WHEN THEY WON\'T PRAY', head='Stop saying <em>“Go and pray!”</em>', sub='Say this instead.', btn='Get the exact words', link=S+'teaching-salah-by-age.html', title='Stop Saying "Go and Pray!" Say This to Your Child Instead'),
 dict(name='first', f1=27, f2=35, kick='TEACHING KIDS SALAH', head='Which prayer do you teach <em>first?</em>', sub='(It isn\'t Fajr.)', btn='See which one', link=S+'teaching-salah-by-age.html', title='Which Prayer Should You Teach Your Child First? (Not Fajr)'),
 dict(name='eleven', kick='LITTLE ONES & SALAH', head='They prayed for <em>11 seconds.</em>', sub='Then asked for a snack. Now what?', btn='What to do at every age', link=S+'teaching-salah-by-age.html', title='My Child Prays for 11 Seconds. What Do I Do Now?'),
 dict(name='tracker', kick='FREE PRINTABLE', head='Tired of <em>reminding</em> them to pray?', sub='Put this on your fridge instead.', btn='Get the free Salah Tracker', link=S+'free-salah-tracker.html', title='Tired of Reminding Them to Pray? Free 30-Day Salah Tracker'),
 dict(name='planner', f1=31, f2=41, kick='FAMILY RAMADAN PLANNER', head='Make this the Ramadan they pray <em>with you.</em>', sub='19 printable pages for your family, $7.', btn='See inside the planner', link=S+'ramadan-planner.html', title='Help Your Kids Pray With You This Ramadan | Family Planner'),
 dict(name='lanternplan', kick='FAMILY RAMADAN PLANNER', head='Plan Ramadan <em>before</em> you are too tired to', sub='19 printable pages for your family, $7.', btn='See inside the planner', link=S+'ramadan-planner.html', title='Plan Ramadan With Your Kids Before It Starts | $7 Planner'),
 dict(name='tradbox', f1=30, f2=42, kick='RAMADAN WITH KIDS', head='What goes in your <em>Ramadan box?</em>', sub='Pack it once. Open it every year.', btn='Start this tradition', link=S+'ramadan-traditions-for-kids.html', title='A Ramadan Box: The Family Tradition Kids Wait For'),
 dict(name='starterkit', kick='FREE PRINTABLES', head='Don\'t know where to <em>start?</em>', sub='4 cards for your fridge, free.', btn='Get the free starter kit', link=S+'free-starter-kit.html', title='Free Muslim Parenting Starter Kit: 4 Printable Cards'),
 dict(name='777late', kick='ISLAMIC PARENTING BY AGE', head='Did you miss their <em>first 7 years?</em>', sub='There is a 2-week way back.', btn='Get the 14-day plan', link=S+'7-7-7-rule-of-parenting-in-islam.html', title='Your Child Is Already 12. Did You Miss the First 7 Years?'),
 dict(name='strictline', kick='MUSLIM PARENTING', head='Too strict,<br>or <em>too soft?</em>', sub='Which rules should never bend?', btn='See the table', link=S+'how-strict-should-muslim-parents-be.html', title='Too Strict or Too Soft? How a Muslim Mom Can Tell'),
 dict(name='newbornaqiqah', kick='NEW BABY IN THE HOUSE', head='Must you do the aqiqah on <em>day 7?</em>', sub='The honest answer may ease your mind.', btn='Get the honest answer', link=S+'welcoming-a-newborn-in-islam.html', title='Must You Do the Aqiqah on Day 7? The Honest Answer for New Muslim Moms'),
 dict(name='bigsigns', kick='NEW YEAR GOALS', head='Are your goals <em>too big,</em> Mama?', sub='5 signs. Is No. 5 you?', btn='Check all 5 signs', link=S+'new-year-goals-for-muslim-moms.html', title='5 Signs Your New Year Goals Are Too Big, Mama'),
 dict(name='xmashook', kick='WHEN THEY ASK ABOUT CHRISTMAS', head='Stop saying <em>“Because we don\'t!”</em>', sub='Say this instead.', btn='Get the scripts by age', link=S+'muslim-child-asks-about-christmas.html', title='Stop Saying "Because We Don\'t." Say This When Your Child Asks'),
 dict(name='trackerboxes', kick='FREE PRINTABLE', head='How many boxes would <em>your child</em> colour?', sub='30 days of salah on one page.', btn='Get the free tracker', link=S+'free-salah-tracker.html', title='Free Salah Tracker for Kids: How Many Boxes Would Yours Colour?'),
 dict(name='wintergifts', kick='WINTER BREAK, MUSLIM KIDS', head='“Everyone else is getting <em>presents.”</em>', sub='Do you know what to say back?', btn='Get the exact words', link=S+'winter-break-activities-for-muslim-kids.html', title='"Everyone Else Is Getting Presents." What to Tell Muslim Kids'),
 dict(name='screenrules', kick='SCREEN TIME, MUSLIM KIDS', head='“Just five<br><em>more minutes!”</em>', sub='Do you know what to say back?', btn='Get the exact words', link=S+'screen-time-for-muslim-kids.html', title='"Just Five More Minutes!" What to Say at Screen Time'),
 dict(name='quranno', kick='BEFORE QURAN CLASS', head='“I don’t<br>want <em>to go!”</em>', sub='Say this at the door instead of “hurry up.”', btn='Get the words', link=S+'child-refuses-quran-class.html', title='"I Don’t Want to Go to Quran Class!" What to Say'),
 dict(name='onebook', kick='FOR TIRED MUSLIM MOMS', head='Eleven tabs open. <em>One book</em> to read.', sub='Which one is for you, this year?', btn='Find your book', link=S+'best-islamic-parenting-books.html', title='Which Islamic Parenting Book Should You Read First?'),
 dict(name='printsix', kick='FREE PRINTABLES', head='Bored kids and <em>no plan?</em>', sub='6 free PDFs to print at home.', btn='Pick one to print', link=S+'printables.html', title='Bored Kids and No Plan? 6 Free Islamic Printables'),
 dict(name='suhoornothing', kick='SUHOOR WITH PICKY KIDS', head='“I’m not <em>hungry!”</em>', sub='What do you say at 4 am?', btn='Get the words', link=S+'suhoor-ideas-for-picky-kids.html', title='"I’m Not Hungry!" What to Say When Kids Won’t Eat Suhoor'),
 dict(name='visionblank', kick='RAMADAN VISION BOARD', head='Staring at a <em style="white-space:nowrap">blank board?</em>', sub='Copy ours. We planned every corner.', btn='See the sample board', link=S+'ramadan-vision-board.html', title='Ramadan Vision Board Ideas: Copy Our Sample Family Board'),
 dict(name='prayedyet', kick='SALAH WITHOUT THE FIBS', head='Stop asking <em>“Have you prayed?”</em>', sub='Say this instead.', btn='Get the exact words', link=S+'teaching-salah-by-age.html', title='Stop Asking "Have You Prayed?" Say This to Your Child Instead'),
 dict(name='whereallah', kick='LITTLE KIDS, BIG QUESTIONS', head='“Mama, where <em>is Allah?”</em>', sub='Do you know what to say?', btn='Get gentle answers', link=S+'teach-kids-about-allah.html', title='"Mama, Where Is Allah?" Gentle Answers for Little Kids'),
 dict(name='howmanydates', kick='RAMADAN SHOPPING LIST', head='How many <em>dates</em> do you really need?', sub='We did the sums for a family of four.', btn='See the amounts', link=S+'ramadan-shopping-list-for-families.html', title='How Many Dates Do You Need for Ramadan? A Family of Four'),
 dict(name='kissuncle', kick='BODY SAFETY FOR KIDS', head='“Go on, kiss <em style="white-space:nowrap">your uncle!”</em>', sub='She doesn’t want to. What do you say?', btn='Get the exact words', link=S+'body-safety-for-muslim-kids.html', title='"Go On, Kiss Your Uncle!" What to Say When She Says No'),
 dict(name='last10ask', kick='THE LAST 10 NIGHTS', head='“What if it’s tonight and <em style="white-space:nowrap">I miss it?”</em>', sub='What to tell a worried child.', btn='Get the exact words', link=S+'last-10-nights-of-ramadan-with-kids.html', title='"What If It\'s Tonight and I Miss It?" What to Tell Your Child'),
 dict(name='penote', f1=31, f2=41, kick='FASTING AT SCHOOL', head='Stop writing <em>“Please excuse him from PE”</em>', sub='Write this instead.', btn='Copy the PE note', link=S+'ramadan-letter-to-teacher.html', title='Fasting at School? Stop Writing "Please Excuse Him From PE"'),
]
CHROME = r'C:/Program Files/Google/Chrome/Application/chrome.exe'
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,800;1,800&family=Lato:wght@700;900&display=swap" rel="stylesheet">'
def page(p, photo):
    return f'''<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>
*{{margin:0;box-sizing:border-box}}html,body{{width:1000px;height:1500px;overflow:hidden}}
body{{position:relative;background:#FBF5EC url(file:///{photo}) center/cover;text-align:center;color:#3B2A20}}
.fade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(251,245,236,.95) 0%,rgba(251,245,236,.78) {p.get("f1",28)}%,rgba(251,245,236,0) {p.get("f2",39)}%)}}
.t{{position:absolute;left:60px;right:60px;top:64px}}
.kick{{display:inline-block;background:#F3D9CF;border-radius:99px;padding:12px 30px;font:900 26px Lato,sans-serif;letter-spacing:.16em}}
h1{{font:800 98px/1.04 "Playfair Display",serif;margin-top:28px}}em{{color:#A8553F}}
p{{font:700 43px/1.25 Lato,sans-serif;margin-top:26px}}
.b{{position:absolute;left:0;right:0;bottom:92px}}
.b span{{display:inline-block;background:#A8553F;color:#FBF5EC;border-radius:99px;padding:28px 52px;font:900 43px Lato,sans-serif;box-shadow:0 8px 24px rgba(59,42,32,.35)}}
.url{{position:absolute;left:0;right:0;bottom:32px;font:700 23px Lato,sans-serif;letter-spacing:.18em;color:#fff;text-shadow:0 2px 10px rgba(0,0,0,.8)}}
</style></head><body><div class="fade"></div><div class="t"><span class="kick">{html.escape(p['kick'])}</span>
<h1>{p['head']}</h1><p>{html.escape(p['sub'])}</p></div>
<div class="b"><span>{html.escape(p['btn'])} →</span></div><div class="url">ISLAMICPARENTING101.COM</div></body></html>'''
if __name__ == '__main__':
    out = os.path.join(ROOT, 'pins', 'hook'); os.makedirs(out, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for p in PINS:
            if sys.argv[1:] and p['name'] not in sys.argv[1:]: continue
            photo = os.path.join(ROOT, 'img', 'hook', p['name'] + '.jpg').replace(os.sep, '/')
            src = os.path.join(tmp, p['name'] + '.html'); open(src, 'w', encoding='utf-8').write(page(p, photo))
            png = os.path.join(tmp, p['name'] + '.png')
            subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--virtual-time-budget=8000',
                            '--window-size=1000,1500', f'--screenshot={png}', 'file:///' + src.replace(os.sep, '/')], check=True, capture_output=True)
            with Image.open(png) as im: im.convert('RGB').save(os.path.join(out, p['name'] + '.jpg'), quality=86)
            print('ok', p['name'])
