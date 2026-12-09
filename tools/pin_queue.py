"""Builds docs/pin-queue.json: the ordered Pinterest queue (5 pins/day). Run after featured.py + pin_variants.py.
Pin images are pins/<slug>[-b|-c].jpg (article pins) and pins/product-*-{a,b,c}.jpg."""
import os, re, json, glob, sys
sys.path.insert(0, os.path.dirname(__file__))
import featured as F, pin_variants as V
SITE = 'https://islamicparenting101.com'
B = {'gentle': '943504259375085221', 'dua': '943504259374433341', 'mom': '943504259375085223', 'salah': '943504259375085220',
     'ideas': '943504259374149626', 'ramadan': '943504259375085218', 'printables': '943504259375085219', 'book': '943504259375085225'}
BOARD = {'gentle-parenting-in-islam': 'gentle', 'how-to-stop-yelling-at-your-kids': 'gentle', 'how-to-discipline-a-child-in-islam': 'gentle',
 'toddler-tantrums-islamic-parenting': 'gentle', 'phrases-every-child-needs-to-hear': 'gentle', 'daily-duas-for-kids': 'dua',
 'muslim-mom-burnout': 'mom', 'praying-with-kids-around-you': 'salah', 'teaching-salah-by-age': 'salah', 'get-kids-up-for-fajr': 'salah',
 'teach-quran-to-kids-at-home': 'salah', 'teach-kids-about-allah': 'ideas', 'islamic-parenting-guide': 'ideas',
 'how-much-sleep-does-my-child-need': 'ideas', 'ramadan-with-kids': 'ramadan', 'teach-kids-to-fast-ramadan': 'ramadan',
 'ramadan-planner-for-kids': 'ramadan', 'ramadan-activities-for-muslim-kids': 'ramadan', 'ramadan-family-routine': 'ramadan', 'ramadan-gift-ideas-for-kids': 'ramadan'}
TAGS = {'gentle': '#islamicparenting #gentleparenting #muslimmom #muslimkids', 'dua': '#duasforkids #islamicparenting #muslimkids #teachkidsdua',
 'mom': '#muslimmom #momlife #islamicreminders #selfcareforMuslimmoms', 'salah': '#teachkidssalah #islamicparenting #muslimmom #quranforkids',
 'ideas': '#islamicparenting #muslimmom #muslimkids #tarbiyah', 'ramadan': '#ramadanwithkids #ramadan2027 #ramadanactivities #muslimmom'}
def meta(slug):
    return {k.strip(): v.strip() for k, v in F.meta_of(f'posts/{slug}.md').items()}
def article_pin(slug, v):
    m = meta(slug); ph, sub = F.PIN[slug]; b = BOARD[slug]
    img = f'{SITE}/pins/{slug}' + ('' if v == 'a' else '-' + v) + '.jpg'
    base = V.HOOK_D[slug] + ' | ' + ph if v == 'd' else {'a': m['title'], 'b': V.HOOK[slug] + ' | ' + ph, 'c': ph + ': ' + sub}[v]
    title = base[:100]
    return {'board_id': B[b], 'board': b, 'title': title, 'image': img, 'link': f'{SITE}/{slug}.html',
            'description': f"{m['description']} {TAGS[b]}"}
PRODUCT = {
 'planner': ('product-planner', f'{SITE}/ramadan-planner.html', 'printables', 'Ramadan Family Planner & Kids Activity Pack: 19 printable pages with a good-deeds calendar, fasting and salah trackers, Quran tracker, duas and Islamic worksheets like a word search. Just $7. #ramadanplanner #muslimplanner #islamicworksheets #ramadan2027'),
 'book': ('product-book', f'{SITE}/book.html', 'book', 'Hearts Before Habits by Tabasum Majeed: a calm, Sunnah-based Islamic parenting guide for Muslim moms. Heart first, habit second. Available on Amazon Kindle and paperback. #islamicparentingbook #heartsbeforehabits #muslimmom #islamicparenting'),
}
def product_pin(kind, v):
    slug, link, b, desc = PRODUCT[kind]; ph, sub = F.PIN[slug]
    t = {'a': ph + ': ' + sub, 'b': V.HOOK[slug] + ' | ' + ph, 'c': ph + ' (save for later)', 'd': V.HOOK_D[slug] + ' | ' + ph}[v][:100]
    return {'board_id': B[b], 'board': b, 'title': t, 'image': f'{SITE}/pins/{slug}-{v}.jpg', 'link': link, 'description': desc}
SEO_FROM = 40  # pins n<=40 may already be live; changing their title would make the daily task re-post them (it dedups by title)
CTA = ' Save this pin and read the full guide at islamicparenting101.com.'


FIX = {  # titles the auto-trim cut mid-phrase
    'Pray With Kids Around You: A calm routine for busy Muslim': 'Pray With Kids Around You: A Calm Salah Routine',
    'Fajr Without a Fight: Simple steps for kids who hate': 'Fajr Without a Fight: Wake Kids Up Gently',
    'Sleep Needs by Age: Hours your child needs, and a calm': 'Sleep Needs by Age: Hours Your Child Needs',
    'Gentle Discipline That Works | Discipline With Mercy, Not': 'Gentle Discipline With Mercy | Muslim Parenting',
    '9 Gentle Ways to Recover | Tired Muslim Mom? Rest Without': '9 Gentle Ways to Recover | Muslim Mom Burnout',
    'Ramadan Gift Ideas by Age | Gifts That Build Faith, Not': 'Ramadan Gift Ideas by Age | Faith-Building Gifts',
    'Calm Through Tantrums: What to say and do, from the Sunnah': 'Calm Through Tantrums: What to Say, From the Sunnah',
    'Gentle Discipline That Works': 'Discipline a Child in Islam: Firm, Fair, Kind',
}


def _trim(t):
    t = t[:60].rsplit(' ', 1)[0] if len(t) > 60 else t
    while t.split(' ')[-1].lower() in ('a', 'the', 'in', 'of', 'and', 'to', 'with', 'for', 'by', 'your', 'from', 'that', 'is'):
        t = t.rsplit(' ', 1)[0]
    return t.rstrip(' |:,-')


def seo(e, seen):
    """Keyword-first title <=60, description 200-350 chars with CTA, max 3 hashtags (docs/pin-seo.md)."""
    t = e['title']
    if ' | ' in t:
        a, b = t.split(' | ', 1)
        if len(a) > len(b) or '?' in a or a.endswith('.'):
            t = f'{b} | {a}'   # keyword phrase first, hook second
    cands = [t] if len(t) <= 60 else []
    if len(t) > 60:
        pre = t.split(':')[0].split(' | ')[0]
        if 28 <= len(pre) <= 60: cands.append(pre)
    cands += [_trim(t), _trim(e['title'])]
    e['title'] = next((c for c in cands if c not in seen), cands[-1])
    f = FIX.get(e['title'])
    if f and f not in seen: e['title'] = f
    seen.add(e['title'])
    d, _, tags = e['description'].partition(' #')
    tags = ('#' + tags).split() if tags else []
    d = d.rstrip()
    if 'islamicparenting101.com' not in d:
        d += ('' if d.endswith(('.', '!', '?')) else '.') + CTA
    e['description'] = (d + ' ' + ' '.join(tags[:3])).strip()
    return e


def build():
    new_r = ['ramadan-planner-for-kids', 'ramadan-activities-for-muslim-kids', 'ramadan-family-routine', 'ramadan-gift-ideas-for-kids']
    old_r = ['ramadan-with-kids', 'teach-kids-to-fast-ramadan']
    rest = [s for s in BOARD if s not in new_r + old_r]
    art = [article_pin(s, 'a') for s in new_r]
    for v in 'bc':
        art += [article_pin(s, v) for s in new_r + old_r] if v == 'b' else [article_pin(s, v) for s in new_r + old_r]
    art += [article_pin(s, 'b') for s in rest] + [article_pin(s, 'c') for s in rest]
    art += [article_pin(s, 'd') for s in sorted(V.HOOK_D) if not s.startswith('product-')]
    prod = []
    for v in 'abc':
        prod += [product_pin('planner', v), product_pin('book', v)]
    prod += [product_pin('planner', 'd'), product_pin('book', 'd')]
    q = []
    ai = pi = 0
    while ai < len(art) or pi < len(prod):
        for _ in range(4):
            if ai < len(art): q.append(art[ai]); ai += 1
        if pi < len(prod): q.append(prod[pi]); pi += 1
        elif ai < len(art): q.append(art[ai]); ai += 1
    seen = set()
    for i, e in enumerate(q, 1):
        e['n'] = i; e['day'] = (i - 1) // 5 + 1
        if i > SEO_FROM: seo(e, seen)
        else: seen.add(e['title'])
    json.dump({'per_day': 5, 'generated': '2026-12-02', 'pins': q}, open('docs/pin-queue.json', 'w'), indent=1)
    print(len(q), 'pins,', (len(q) + 4) // 5, 'days')
    import collections; d = [t for t, c in collections.Counter(e['title'] for e in q).items() if c > 1]; assert not d, d
if __name__ == '__main__':
    build()
