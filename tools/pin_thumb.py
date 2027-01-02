"""Thumbnail pins: two photos side by side (one AI diptych from free Google Flow), big curiosity headline in the middle, click button at the bottom.
Photos: img/thumb/<name>.jpg (1000x1500). Output: pins/thumb/<name>.jpg
usage: python tools/pin_thumb.py [name ...]   (renders with local Google Chrome)"""
import sys, os, html, subprocess, tempfile
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = 'https://islamicparenting101.com/'
PINS = [
 dict(name='westwhy', num='7', head='things to say when your child <em>feels different</em>', sub='No. 3 comes straight from the Quran.', btn='See all 7', link=S+'raising-muslim-kids-in-the-west.html', title='7 Things to Say When Your Muslim Child Feels Different'),
 dict(name='plannerside', num='', head='Plan Ramadan <em>before</em> you are too tired', sub='19 printable pages for your family. $7.', btn='See inside the planner', link=S+'ramadan-planner.html', title='Ramadan Family Planner | 19 Printable Pages for Kids and Parents'),
 dict(name='dadhabits', num='7', head='Sunnah habits of a <em>gentle</em> dad', sub='No. 3 only takes ten minutes.', btn='See all 7', link=S+'gentle-parenting-for-muslim-dads.html', title='7 Sunnah Habits of a Gentle Muslim Dad'),
 dict(name='phrases', num='10', head='sentences your child <em>MUST</em> hear', sub='How many did you say today?', btn='See all 10', link=S+'phrases-every-child-needs-to-hear.html', title='10 Sentences Your Child MUST Hear From You'),
 dict(name='burnout', num='', head='Signs you\'re a <em>burnt-out</em> Muslim mom', sub='Don\'t ignore these.', btn='Check the signs', link=S+'muslim-mom-burnout.html', title='Signs You\'re a Burnt-Out Muslim Mom (Don\'t Ignore These)'),
 dict(name='teen', num='5', head='reasons your teen <em>stopped praying</em>', sub='The most common one isn\'t their imaan.', btn='See the real reason', link=S+'when-your-teen-stops-praying.html', title='5 Reasons Your Teen Stopped Praying (It May Not Be Imaan)'),
 dict(name='yelling', num='', head='Do you know the <em>Sunnah way</em> to stop yelling?', sub='7 steps, before you say a word you regret.', btn='Show me the 7 steps', link=S+'how-to-stop-yelling-at-your-kids.html', title='Do You Know the Sunnah Way to Stop Yelling at Your Kids?'),
 dict(name='mistakes', num='6', head='mistakes that make kids <em>hate salah</em>', sub='Are you doing No. 2?', btn='See the 6 mistakes', link=S+'teaching-salah-by-age.html', title='6 Mistakes That Can Push Kids Away From Salah'),
 dict(name='phonerules', num='7', head='rules to agree <em>before</em> they get a phone', sub='No. 6 is for you, Mama.', btn='See all 7 rules', link=S+'first-phone-social-media-for-teens.html', title='7 Rules to Agree on Before Your Muslim Teen Gets a Phone'),
 dict(name='traditions', num='20', head='Ramadan traditions they will <em>never forget</em>', sub='No. 2 is just one box.', btn='See all 20', link=S+'ramadan-traditions-for-kids.html', title='20 Ramadan Traditions Your Kids Will Never Forget'),
 dict(name='bodysafe', num='4', head='body safety rules your child <em>MUST</em> know', sub='Does yours know the secret rule?', btn='See all 4 rules', link=S+'body-safety-for-muslim-kids.html', title='4 Body Safety Rules Every Muslim Child MUST Know'),
 dict(name='777', num='', head='Do you know the <em style="white-space:nowrap">7-7-7 rule?</em>', sub='And is it really a hadith?', btn='Read the honest answer', link=S+'7-7-7-rule-of-parenting-in-islam.html', title='Do You Know the 7-7-7 Rule? And Is It Really a Hadith?'),
 dict(name='saidso', num='', head='Stop saying <em>“Because I said so”</em>', sub='Say this instead.', btn='Get the exact words', link=S+'how-strict-should-muslim-parents-be.html', title='Stop Saying "Because I Said So." Say This Instead'),
 dict(name='newborn7', num='7', head='things to know <em>before</em> your baby\'s 7th day', sub='No. 6 is for you, Mama.', btn='See all 7', link=S+'welcoming-a-newborn-in-islam.html', title='7 Things to Know Before Your Newborn\'s 7th Day in Islam'),
 dict(name='printablesfree', num='', head='Free printables for <em>tired</em> Muslim moms', sub='Trackers, planners and checklists.', btn='Grab yours', link=S+'printables.html', title='Free Printables for Muslim Moms: Trackers, Planners and Checklists'),
 dict(name='plannermom', num='', head='Will your kids <em>remember</em> this Ramadan?', sub='19 printable pages to plan it together.', btn='See inside the planner', link=S+'ramadan-planner.html', title='Will Your Kids Remember This Ramadan? $7 Family Planner'),
 dict(name='habits7', num='7', head='small habits a tired mom can <em>actually keep</em>', sub='Which one would you do first?', btn='See all 7', link=S+'new-year-goals-for-muslim-moms.html', title='New Year Goals for Muslim Moms: 7 Small Habits to Keep'),
 dict(name='xmasside', num='', head='“Why don\'t we have <em>Christmas,</em> Mama?”', sub='Do you know what to say?', btn='Get the words', link=S+'muslim-child-asks-about-christmas.html', title='"Why Don\'t We Have Christmas, Mama?" Do You Know What to Say?'),
 dict(name='praytoddler', num='6', head='steps to pray with a <em>toddler</em> around', sub='Have you tried No. 3?', btn='See all 6', link=S+'praying-with-kids-around-you.html', title='6 Steps to Pray in Peace With a Toddler Around You'),
 dict(name='winterbored', num='', head='Stop saying <em style="white-space:nowrap">“Go and play!”</em>', sub='Say this when they\'re bored this winter.', btn='Get the words', link=S+'winter-break-activities-for-muslim-kids.html', title='Bored Kids on Winter Break? Stop Saying "Go and Play!"'),
 dict(name='screentime', num='7', head='screen rules that <em style="white-space:nowrap">actually hold</em>', sub='No. 7 is the one we parents break.', btn='See all 7', link=S+'screen-time-for-muslim-kids.html', title='7 Screen Time Rules for Muslim Kids That Actually Hold'),
 dict(name='quranclass', num='8', head='reasons kids <em>refuse</em> Quran class', sub='None of them is “a bad child.”', btn='Find yours', link=S+'child-refuses-quran-class.html', title='8 Reasons Your Child Refuses Quran Class'),
 dict(name='pbooks', num='', head='Too many books? <em style="white-space:nowrap">Pick just one.</em>', sub='Which one fits your hardest hour?', btn='Find your book', link=S+'best-islamic-parenting-books.html', title='Too Many Islamic Parenting Books? How to Pick Just One'),
 dict(name='suhoorwords', num='', head='Stop saying <em style="white-space:nowrap">“Just eat it!”</em>', sub='Say this at suhoor instead.', btn='Get the exact words', link=S+'suhoor-ideas-for-picky-kids.html', title='Stop Saying "Just Eat It!" at Suhoor. Try This Instead'),
 dict(name='vision30', num='30', head='minutes to a Ramadan board <em>with your kids</em>', sub='5 steps, and the first one is a snack.', btn='See the 5 steps', link=S+'ramadan-vision-board.html', title='Ramadan Vision Board With Kids in 30 Minutes: 5 Easy Steps'),
 dict(name='eidall', num='', head='“That’s all?” <em style="white-space:nowrap">on Eid day</em>', sub='Do you know what to say back?', btn='Get the exact words', link=S+'how-to-make-eid-special-for-kids.html', title='"That’s All?" What to Say When Your Child Dislikes an Eid Gift'),
 dict(name='gooddeeds7', num='7', head='good deeds kids can <em>tick off today</em>', sub='Which one would yours pick first?', btn='Get the free page', link=S+'free-good-deeds-checklist.html', title='7 Good Deeds Kids Can Tick Off Every Day | Free Printable'),
 dict(name='shop30', num='30', head='things to buy <em>before Ramadan</em>', sub='No. 24 is the one we all forget.', btn='See all 30', link=S+'ramadan-shopping-list-for-families.html', title='30 Things to Buy Before Ramadan, So You Can Rest in It'),
 dict(name='raisevoice7', num='7', head='steps before you <em>raise your voice</em>', sub='From the Sunnah, on one free card.', btn='Get the free card', link=S+'free-starter-kit.html', title='7 Sunnah Steps Before You Raise Your Voice | Free Card'),
 dict(name='gift5', num='5', head='gift mistakes to avoid <em>this Ramadan</em>', sub='No. 1 is about fasting.', btn='See all 5', link=S+'ramadan-gift-ideas-for-kids.html', title='5 Ramadan Gift Mistakes to Avoid With Your Kids'),
 dict(name='begood', num='', head='Stop saying <em style="white-space:nowrap">“Be good!”</em>', sub='Give them 7 small deeds to try.', btn='Print the free checklist', link=S+'free-good-deeds-checklist.html', title='Stop Saying "Be Good!" Give Kids This Free Checklist'),
 dict(name='teacher7', num='7', head='Ramadan notes to send the <em>teacher</em>', sub='No. 7 is for when school says no.', btn='See all 7', link=S+'ramadan-letter-to-teacher.html', title='7 Ramadan Notes to Send Your Child\'s Teacher (Copy Them)'),
]
CHROME = r'C:/Program Files/Google/Chrome/Application/chrome.exe'
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Lato:wght@700;900&display=swap" rel="stylesheet">'
def page(p, photo):
    num = f'<div class="num">{p["num"]}</div>' if p['num'] else ''
    return f'''<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>
*{{margin:0;box-sizing:border-box}}html,body{{width:1000px;height:1500px;overflow:hidden}}
body{{position:relative;background:#FBF5EC url(file:///{photo}) center/cover;text-align:center;color:#3B2A20}}
.mid{{position:absolute;left:34px;right:34px;top:770px;background:#FBF5EC;border:7px solid #A8553F;border-radius:34px;padding:{'80px' if p['num'] else '30px'} 30px 30px;box-shadow:0 16px 40px rgba(59,42,32,.4);transform:rotate(-1.5deg)}}
.num{{position:absolute;left:50%;top:-118px;transform:translateX(-50%);width:204px;height:204px;border-radius:50%;background:#D9A94A;border:9px solid #FBF5EC;font:700 130px/184px Oswald,sans-serif;box-shadow:0 8px 20px rgba(59,42,32,.35)}}
h1{{font:700 90px/1.24 Oswald,sans-serif;text-transform:uppercase}}
em{{font-style:normal;color:#FBF5EC;background:#A8553F;padding:0 12px;border-radius:12px;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
p{{font:900 39px/1.25 Lato,sans-serif;margin-top:12px;color:#4F7358}}
.b{{position:absolute;left:0;right:0;bottom:76px}}
.b span{{display:inline-block;background:#A8553F;color:#FBF5EC;border:5px solid #FBF5EC;border-radius:99px;padding:24px 50px;font:900 44px Lato,sans-serif;box-shadow:0 8px 24px rgba(59,42,32,.5)}}
.url{{position:absolute;left:0;right:0;bottom:24px;font:700 23px Lato,sans-serif;letter-spacing:.18em;color:#fff;text-shadow:0 2px 10px rgba(0,0,0,.85)}}
</style></head><body><div class="mid">{num}<h1>{p['head']}</h1><p>{html.escape(p['sub'])}</p></div>
<div class="b"><span>{html.escape(p['btn'])} →</span></div><div class="url">ISLAMICPARENTING101.COM</div></body></html>'''
if __name__ == '__main__':
    out = os.path.join(ROOT, 'pins', 'thumb'); os.makedirs(out, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for p in PINS:
            if sys.argv[1:] and p['name'] not in sys.argv[1:]: continue
            photo = os.path.join(ROOT, 'img', 'thumb', p['name'] + '.jpg').replace(os.sep, '/')
            src = os.path.join(tmp, p['name'] + '.html'); open(src, 'w', encoding='utf-8').write(page(p, photo))
            png = os.path.join(tmp, p['name'] + '.png')
            subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--virtual-time-budget=8000',
                            '--window-size=1000,1500', f'--screenshot={png}', 'file:///' + src.replace(os.sep, '/')], check=True, capture_output=True)
            with Image.open(png) as im: im.convert('RGB').save(os.path.join(out, p['name'] + '.jpg'), quality=86)
            print('ok', p['name'])
