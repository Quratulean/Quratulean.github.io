"""Top-and-bottom pins: a photo on top, a photo at the bottom, big click headline in the middle.
Photos: img/stack/<name>-top.jpg (1000x580) and <name>-bot.jpg (1000x560), cut from one stacked free Google Flow image. Output: pins/stack/<name>.jpg
usage: python tools/pin_stack.py [name ...]   (renders with local Google Chrome)"""
import sys, os, html, subprocess, tempfile
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = 'https://islamicparenting101.com/'
PINS = [
 dict(name='whycant', num='', head='"Why can\'t I, <em>Mama?"</em> Do you know what to say?', sub='Not "because I said so."', btn='Get the words', link=S+'raising-muslim-kids-in-the-west.html', title='"Why Can\'t I, Mama?" Do You Know What to Say to a Muslim Child Who Feels Different?'),
 dict(name='taraweeh6', num='6', head='steps for taraweeh with a <em>toddler</em>', sub='No. 6 is the one that frees you.', btn='See all 6', link=S+'taraweeh-with-toddlers.html', title='6 Steps for Taraweeh With a Toddler (Without the Guilt)'),
 dict(name='dadboard', num='', head='How to get your husband <em>on board</em>', sub='One short message. No nagging.', btn='Copy the message', link=S+'gentle-parenting-for-muslim-dads.html', title='How to Get Your Husband on Board With Gentle Parenting'),
 dict(name='tantrum', num='6', head='things you <em>MUST</em> do in a tantrum', sub='No. 4 is the hardest.', btn='See all 6', link=S+'toddler-tantrums-islamic-parenting.html', title='6 Things You MUST Do When Your Toddler Has a Tantrum'),
 dict(name='siblings', num='5', head='steps when your kids <em>fight again</em>', sub='Before you pick a side, read this.', btn='Show me the 5 steps', link=S+'sibling-rivalry-islamic-parenting.html', title='Kids Fighting Again? 5 Steps Before You Pick a Side'),
 dict(name='duas', num='12', head='duas every <em>Muslim child</em> should know', sub='How many does yours know?', btn='See all 12 duas', link=S+'daily-duas-for-kids.html', title='12 Duas Every Muslim Child Should Know. How Many Does Yours Know?'),
 dict(name='bored', num='40', head='things to do when they say <em>I\'m bored</em>', sub='Not one of them needs a screen.', btn='See all 40', link=S+'screen-free-activities-for-muslim-kids.html', title='40 Things to Do When Your Child Says "I\'m Bored" (No Screens)'),
 dict(name='fajr', num='', head='Do you know how to get them <em>up for Fajr?</em>', sub='7 gentle steps. No shouting.', btn='See the 7 steps', link=S+'get-kids-up-for-fajr.html', title='Do You Know How to Get Kids Up for Fajr Without Shouting?'),
 dict(name='777wrong', num='6', head='ways the <em>7-7-7 rule</em> goes wrong', sub='Are you doing No. 4?', btn='See all 6', link=S+'7-7-7-rule-of-parenting-in-islam.html', title='6 Ways the 7-7-7 Parenting Rule Goes Wrong for Muslim Moms'),
 dict(name='traditions', num='', head='Do you know what to do <em>before Ramadan starts?</em>', sub='Small rituals your kids will ask for.', btn='See the traditions', link=S+'ramadan-traditions-for-kids.html', title='Do You Know These Ramadan Traditions to Start With Kids?'),
 dict(name='strict', num='8', head='signs you\'re <em>too strict</em>', sub='And 3 that you\'re too soft.', btn='See all the signs', link=S+'how-strict-should-muslim-parents-be.html', title='8 Signs You\'re Too Strict (and 3 That You\'re Too Soft)'),
 dict(name='newbornfirst', num='', head='Do you know the <em>first Sunnah</em> for a newborn?', sub='It takes one date.', btn='See what to do', link=S+'welcoming-a-newborn-in-islam.html', title='Do You Know the First Sunnah for a Newborn? Welcoming a Baby in Islam'),
 dict(name='eid5', num='5', head='Sunnah Eid traditions kids <em>remember</em>', sub='No. 5 is the easiest.', btn='See all 5', link=S+'how-to-make-eid-special-for-kids.html', title='5 Sunnah Eid Traditions Your Kids Will Remember for Life'),
 dict(name='visionpics', num='', head='Vision board? Don\'t start with <em>pictures</em>', sub='Answer 5 questions first.', btn='Get the 5 questions', link=S+'ramadan-vision-board.html', title='Ramadan Vision Board With Kids: Do Not Start With Pictures'),
 dict(name='goalsfeb', num='', head='Why do your goals <em>die by February?</em>', sub='It is not weak imaan, Mama.', btn='See why, and the fix', link=S+'new-year-goals-for-muslim-moms.html', title='Why Do Your Mom Goals Fail by February? Here Is the Fix'),
 dict(name='xmasstack', num='6', head='mistakes when kids ask about <em>Christmas</em>', sub='Are you doing No. 1?', btn='See all 6', link=S+'muslim-child-asks-about-christmas.html', title='6 Mistakes Muslim Moms Make When Kids Ask About Christmas'),
 dict(name='winter25', num='25', head='things to do with kids <em>this winter break</em>', sub='Have you ever tried No. 13?', btn='See all 25', link=S+'winter-break-activities-for-muslim-kids.html', title='25 Winter Break Activities for Muslim Kids at Home'),
 dict(name='screenage', num='', head='How much screen time <em>at every age?</em>', sub='The limits, and what to say at “time\'s up.”', btn='See the chart', link=S+'screen-time-for-muslim-kids.html', title='How Much Screen Time for Muslim Kids? Limits by Age'),
 dict(name='quranwhy', num='', head='“My tummy hurts.” <em>Every Quran class.</em>', sub='What is your child really telling you?', btn='Read what to say', link=S+'child-refuses-quran-class.html', title='"My Tummy Hurts" Before Every Quran Class? What to Say'),
 dict(name='bookpick', num='6', head='Islamic parenting books, <em>matched to you</em>', sub='Toddlers, teens or just tired?', btn='See all 6', link=S+'best-islamic-parenting-books.html', title='6 Best Islamic Parenting Books, Matched to What You Need'),
 dict(name='sleephours', num='', head='Cranky all day? Check their <em>sleep hours</em>', sub='The right number changes with age.', btn='See the age chart', link=S+'how-much-sleep-does-my-child-need.html', title='Cranky All Day? Check Your Child\'s Sleep Hours by Age'),
 dict(name='suhoor15', num='15', head='suhoor foods even <em>picky kids</em> will eat', sub='No. 13 isn\'t breakfast food.', btn='See all 15', link=S+'suhoor-ideas-for-picky-kids.html', title='15 Suhoor Foods Even Picky Kids Will Eat'),
 dict(name='vision5', num='5', head='Ramadan vision board <em>mistakes</em>', sub='No. 4 is the one that brings guilt.', btn='See all 5', link=S+'ramadan-vision-board.html', title='5 Ramadan Vision Board Mistakes to Avoid With Your Family'),
 dict(name='shopputback', num='', head='Stop saying <em style="white-space:nowrap">“Put it back!”</em>', sub='Say this in the shop instead.', btn='Get the exact words', link=S+'ramadan-shopping-list-for-families.html', title='Stop Saying "Put It Back!" Say This on Your Ramadan Shop'),
 dict(name='decor8', num='8', head='Ramadan decorations <em>kids can make</em>', sub='No. 7 grows with every kind act.', btn='See all 8', link=S+'ramadan-decoration-ideas-for-kids.html', title='8 Ramadan Decorations Kids Can Make With You at Home'),
 dict(name='eid15', num='15', head='Eid activities for <em style="white-space:nowrap">kids at home</em>', sub='Which 3 will yours pick?', btn='See all 15', link=S+'how-to-make-eid-special-for-kids.html', title='15 Eid Activities for Kids at Home. Which 3 Will Yours Pick?'),
 dict(name='eidoff', num='', head='Do you know how to ask for <em>Eid off?</em>', sub='Even when nobody knows the date yet.', btn='Copy the note', link=S+'ramadan-letter-to-teacher.html', title='Do You Know How to Ask School for Eid Off? Copy This Note'),
]
CHROME = r'C:/Program Files/Google/Chrome/Application/chrome.exe'
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Lato:wght@700;900&display=swap" rel="stylesheet">'
def page(p, base):
    num = f'<div class="num">{p["num"]}</div>' if p['num'] else ''
    return f'''<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>
*{{margin:0;box-sizing:border-box}}html,body{{width:1000px;height:1500px;overflow:hidden}}
body{{position:relative;background:#FBF5EC;text-align:center;color:#3B2A20}}
img{{position:absolute;left:0;width:1000px}}
.mid{{position:absolute;left:0;right:0;top:570px;height:390px;background:#FBF5EC;border-top:8px solid #A8553F;border-bottom:8px solid #A8553F;display:flex;flex-direction:column;justify-content:center;padding:{'58px' if p['num'] else '10px'} 28px 6px}}
.num{{position:absolute;left:50%;top:-96px;transform:translateX(-50%);width:178px;height:178px;border-radius:50%;background:#D9A94A;border:9px solid #FBF5EC;font:700 110px/158px Oswald,sans-serif;box-shadow:0 8px 20px rgba(59,42,32,.35)}}
h1{{font:700 86px/1.23 Oswald,sans-serif;text-transform:uppercase}}
em{{font-style:normal;color:#FBF5EC;background:#A8553F;padding:0 12px;border-radius:12px;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
p{{font:900 39px/1.2 Lato,sans-serif;margin-top:10px;color:#4F7358}}
.b{{position:absolute;left:0;right:0;bottom:52px}}
.b span{{display:inline-block;background:#A8553F;color:#FBF5EC;border:5px solid #FBF5EC;border-radius:99px;padding:18px 44px;font:900 39px Lato,sans-serif;box-shadow:0 8px 24px rgba(59,42,32,.5)}}
.url{{position:absolute;left:0;right:0;bottom:13px;font:700 21px Lato,sans-serif;letter-spacing:.18em;color:#fff;text-shadow:0 2px 10px rgba(0,0,0,.9)}}
</style></head><body><img src="file:///{base}-top.jpg" style="top:0"><img src="file:///{base}-bot.jpg" style="top:940px">
<div class="mid">{num}<h1>{p['head']}</h1><p>{html.escape(p['sub'])}</p></div>
<div class="b"><span>{html.escape(p['btn'])} →</span></div><div class="url">ISLAMICPARENTING101.COM</div></body></html>'''
if __name__ == '__main__':
    out = os.path.join(ROOT, 'pins', 'stack'); os.makedirs(out, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for p in PINS:
            if sys.argv[1:] and p['name'] not in sys.argv[1:]: continue
            base = os.path.join(ROOT, 'img', 'stack', p['name']).replace(os.sep, '/')
            src = os.path.join(tmp, p['name'] + '.html'); open(src, 'w', encoding='utf-8').write(page(p, base))
            png = os.path.join(tmp, p['name'] + '.png')
            subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--virtual-time-budget=8000',
                            '--window-size=1000,1500', f'--screenshot={png}', 'file:///' + src.replace(os.sep, '/')], check=True, capture_output=True)
            with Image.open(png) as im: im.convert('RGB').save(os.path.join(out, p['name'] + '.jpg'), quality=86)
            print('ok', p['name'])
