"""Builds the NEW-style pin batch (photo-led, mixed layouts) -> pins/new/*.jpg and docs/pin-queue.json (unposted part only).
usage: python3 tools/pin_batch.py [--queue]   (--queue rewrites docs/pin-queue.json: keeps posted n<=KEEP untouched, replaces the rest)"""
import os, sys, json, tempfile, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import pin_creative as C, pin_photo as P
import pin_queue as Q
ROOT = C.ROOT; SITE = Q.SITE
SH = 'file:///' + os.path.join(ROOT, 'img', 'shop', 'ramadan-planner-pages.jpg')
CV = 'file:///' + os.path.join(ROOT, 'img', 'stock', 'cover-sq.jpg')
STK = lambda n: C.S(n)
# name: (article slug or product, board, html, SEO title <=60, hook sentence for description)
def ph(url, fn, *a, pos='55% 22%'): return P.with_photo(url, fn, *a, pos=pos)
SPECS = [
 ('lantern-ramadan-plan', 'ramadan-planner-for-kids', C.lantern('RAMADAN IS COMING', 'Ramadan Is Coming.<br>Do You Have a Plan?', 'A calm, joyful Ramadan with kids starts now', 'Get the free Ramadan guide →'), 'Ramadan Planner for Kids | Plan a Calm Month'),
 ('versus-yelling', 'how-to-stop-yelling-at-your-kids', C.versus(6157226, '50% 55%', 'GENTLE PARENTING', 'Instead of Yelling…', [('"Stop it right now!"', 'Get low, say it calmly'), ('Counting to three', 'Offer two choices'), ('Shouting from the kitchen', 'Walk over and connect')], 'Read the 7 Sunnah steps →'), 'How to Stop Yelling at Your Kids | 7 Sunnah Steps'),
 ('collage-phrases', 'phrases-every-child-needs-to-hear', C.collage([5608541, 7494475, 6157226], 'EVERY MUSLIM CHILD', '4', 'Phrases to Say Tonight', ['"I love you"', '"I\'m proud of you"', '"I\'m sorry. Let\'s fix it"', '"Allah loves you"'], 'Read all 10 phrases →'), '10 Phrases Every Child Needs to Hear | Say Tonight'),
 ('scrapbook-fajr', 'get-kids-up-for-fajr', C.scrapbook(9579261, 'CALM MORNING', 'A Calm Fajr Morning', ['Clothes ready the night before', 'Wake gently, no shouting', 'Pray together, 2 minutes', 'Praise the effort'], 'Read the gentle fajr plan →'), 'Get Kids Up for Fajr Without a Fight | Gentle Plan'),
 ('quran-at-home', 'teach-quran-to-kids-at-home', ph(STK(33488815), P.photo_top, 'TEACH QURAN AT HOME', 'Teach Quran at Home', ['Start with 10 calm minutes', 'A daily habit, not a fight', 'Praise effort, not perfection'], 'Read the gentle routine →', pos='50% 92%'), 'Teach Quran to Kids at Home | A Calm Daily Routine'),
 ('ramadan-routine', 'ramadan-family-routine', ph(STK(20488301), P.photo_top, 'RAMADAN WITH KIDS', 'Ramadan Routine That Works', ['Plan suhoor and iftar ahead', 'Keep the days gentle and short', 'Make it joyful for the kids'], 'Get the free Ramadan guide →'), 'Ramadan Family Routine | A Realistic Daily Schedule'),
 ('arch-salah', 'teaching-salah-by-age', ph(STK(11514336), P.arch, 'TEACH SALAH BY AGE', 'A Gentle Salah Plan', ['1-3: they watch you pray', '4-6: short, joyful practice', '7+: a calm daily routine'], 'Read the free guide →', pos='50% 40%'), 'Teaching Salah by Age | A Gentle, No-Yelling Roadmap'),
 ('burnout-full', 'muslim-mom-burnout', ph(STK(36511421), P.photo_full, 'MUSLIM MOM BURNOUT', 'Tired Muslim Mom?<br>You Are Not Failing.', 'Rest without guilt. 9 gentle ways to recover', 'Read the guide →', pos='50% 50%'), 'Muslim Mom Burnout | Rest Without Guilt'),
 ('collage-ramadan-activities', 'ramadan-activities-for-muslim-kids', C.collage([7494475, 5608541, 20488448], 'RAMADAN WITH KIDS', '5', 'Ramadan Activities Kids Love', ['Ramadan lantern craft', 'Kindness jar for good deeds', 'Dua wall to decorate', 'Cook iftar together', 'Countdown calendar'], 'Get all 30 ideas →'), '30 Ramadan Activities for Kids | Simple Ideas by Age'),
 ('scrapbook-gifts', 'ramadan-gift-ideas-for-kids', C.scrapbook(29632033, 'GIFT IDEAS', 'Gifts That Build Faith', ['A children\'s Quran', 'A dua journal', 'A prayer mat set', 'A charity box'], 'See gift ideas by age →'), 'Ramadan Gift Ideas for Kids | Gifts That Build Faith'),
 ('lantern-duas', 'daily-duas-for-kids', C.lantern('MUSLIM KIDS', 'Can Your Child<br>Say These<br>12 Duas?', 'Short, authentic and easy to teach', 'Get the 12 duas →', photo=2233399), 'Daily Duas for Kids | 12 Easy Duas Every Child Can Learn'),
 ('versus-tantrums', 'toddler-tantrums-islamic-parenting', C.versus(5608541, '50% 40%', 'TODDLER TANTRUMS', 'Meltdown? Try This', [('"Stop crying!"', 'Name the feeling'), ('Ignoring it', 'Sit close and stay calm'), ('Giving in', 'Hold the limit, kindly')], 'Read the calm plan →'), 'Toddler Tantrums in Islam | A Calm Step-by-Step Plan'),
 ('top-gentle-parenting', 'gentle-parenting-in-islam', ph(STK(9579261), P.photo_top, 'ISLAMIC PARENTING', 'Gentle Parenting in Islam', ['Mercy first, then boundaries', 'Connect before you correct', 'Follow the Prophet’s ﷺ example'], 'Read the complete guide →', pos='50% 60%'), 'Gentle Parenting in Islam | The Complete Guide'),
 ('arch-fasting', 'teach-kids-to-fast-ramadan', ph(STK(20488448), P.arch, 'TEACH KIDS TO FAST', 'A Gentle Fasting Plan', ['Ages 5-7: half-day practice', 'Ages 8-10: a few full days', 'Teens: full fasts, with support'], 'Read the gentle plan →', pos='50% 50%'), 'Teach Kids to Fast in Ramadan | A Gentle Plan by Age'),
 ('full-ramadan-kids', 'ramadan-with-kids', ph(STK(20488301), P.photo_full, 'RAMADAN WITH KIDS', 'Ramadan,<br>Without the Stress', 'Simple traditions, fasting tips and a month-long plan', 'Read the guide →', pos='50% 50%'), 'Ramadan with Kids | Without the Stress'),
 ('scrapbook-planner', 'PLANNER', C.scrapbook(SH, 'PRINTABLE', 'Ramadan Planner', ['19 printable pages', 'Good-deeds calendar', 'Kids activity pack'], 'Just $7: get the planner →'), 'Ramadan Planner Printable | Muslim Planner for Kids'),
 ('scrapbook-book', 'BOOK', C.scrapbook(CV, 'NEW BOOK', 'Hearts Before Habits', ['Calm, Sunnah-based', 'For Muslim moms', 'Kindle $4.99'], 'Get the book on Amazon →'), 'Hearts Before Habits | Islamic Parenting Book for Moms'),
]
def build_images():
    d = tempfile.mkdtemp(); os.makedirs(os.path.join(ROOT, 'pins', 'new'), exist_ok=True); jobs = []
    for name, _, html, _ in SPECS:
        src = os.path.join(d, name + '.html'); open(src, 'w', encoding='utf-8').write(html)
        jobs.append({'src': src, 'out': os.path.join(ROOT, 'pins', 'new', name + '.jpg'), 'w': 1000, 'h': 1500})
    json.dump(jobs, open(os.path.join(d, 'j.json'), 'w'))
    subprocess.run(['node', os.path.join(ROOT, 'tools/render_images.js'), os.path.join(d, 'j.json')], check=True)
CTA = ' Save this pin and read the full guide at islamicparenting101.com.'
def entries():
    out = []
    for name, slug, _, title in SPECS:
        if slug == 'PLANNER': b, link, desc = 'printables', f'{SITE}/ramadan-planner.html', 'Ramadan planner printable and Muslim planner for kids and families: 19 pages with a good-deeds calendar, fasting and salah trackers, a Quran tracker, duas and Islamic worksheets like a word search. Just $7. Save this pin and get the planner at islamicparenting101.com. #ramadanplanner #muslimplanner #islamicworksheets'
        elif slug == 'BOOK': b, link, desc = 'book', f'{SITE}/book.html', 'Hearts Before Habits by Tabasum Majeed: a calm, Sunnah-based Islamic parenting guide for Muslim moms. Heart first, habit second. On Amazon Kindle and paperback. #islamicparentingbook #muslimmom #heartsbeforehabits'
        else:
            b = Q.BOARD[slug]; link = f'{SITE}/{slug}.html'; m = Q.meta(slug)
            desc = m['description'].rstrip() + ('' if m['description'].rstrip()[-1] in '.!?' else '.') + CTA + ' ' + ' '.join(Q.TAGS[b].split()[:3])
        out.append({'board_id': Q.B[b], 'board': b, 'title': title[:100], 'image': f'{SITE}/pins/new/{name}.jpg', 'link': link, 'description': desc})
    return out
if __name__ == '__main__':
    build_images()
    if '--queue' in sys.argv:
        q = json.load(open(os.path.join(ROOT, 'docs', 'pin-queue.json')))
        KEEP = 23  # n<=23 are already posted
        pins = q['pins'][:KEEP] + entries()
        titles = [e['title'] for e in pins]; assert len(set(titles)) == len(titles), 'dup title'
        for i, e in enumerate(pins, 1): e['n'] = i; e['day'] = (i - 1) // 5 + 1
        q['pins'] = pins; q['generated'] = '2026-12-07'
        json.dump(q, open(os.path.join(ROOT, 'docs', 'pin-queue.json'), 'w'), indent=1)
        print(len(pins), 'pins in queue')
