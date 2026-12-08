#!/usr/bin/env python3
"""Local pre-push SEO meta check — same limits as the daily live checker
(aut_245e89e6b001RQ9k9aFYktJeXC): <title> <= 60 chars (entities decoded),
<meta description> <= 165, exactly one <h1> per indexable page.
Run from repo root: python3 tools/check_meta.py   (exit 1 = problems found)
"""
import glob, html, re, sys

TITLE_MAX, DESC_MAX = 60, 165
SKIP = re.compile(r'404|thank-you')  # checker exempts these from the h1 rule
bad = {'title': [], 'desc': [], 'h1': []}

for f in sorted(glob.glob('*.html')):
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<title>([^<]*)</title>', s, re.S)
    t = html.unescape(m.group(1)) if m else ''
    # live checker decodes these three; mirror it exactly
    t = t.replace('&#x27;', "'").replace('&#39;', "'").replace('&amp;', '&').replace('&quot;', '"')
    if not t:
        bad['title'].append(f + ' = MISSING')
    elif len(t) > TITLE_MAX:
        bad['title'].append(f'{f} = {len(t)}ch  "{t}"')
    m = re.search(r'<meta name="description" content="([^"]*)"', s)
    d = html.unescape(m.group(1)) if m else ''
    if d and len(d) > DESC_MAX:
        bad['desc'].append(f'{f} = {len(d)}ch  "{d}"')
    h1 = len(re.findall(r'<h1[\s>]', s))
    if h1 != 1 and not SKIP.search(f):
        bad['h1'].append(f'{f} = {h1}')

n = len(glob.glob('*.html'))
problems = sum(len(v) for v in bad.values())
for k, v in bad.items():
    if v:
        print(f'{k} ({len(v)}):')
        for x in v:
            print('  ' + x)
if problems:
    print(f'FAIL: {problems} problem(s) across {n} pages')
    sys.exit(1)
print(f'OK: {n} pages — titles <= {TITLE_MAX}ch, descriptions <= {DESC_MAX}ch, one h1 each')
