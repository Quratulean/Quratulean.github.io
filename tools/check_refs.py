"""Reference checker. usage: python3 tools/check_refs.py posts/<slug>.md
- Quran: every "(Quran X:Y)" / "Quran X:Y-Z" is fetched from api.quran.com; prints Arabic length + English so a human can compare.
- Hadith: lists every collection mention with its sentence for the manual sunnah.com check (no public API)."""
import re, sys, json, urllib.request
def get(u):
    try:
        return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=20))
    except Exception as e:
        return {'error': str(e)}
for path in sys.argv[1:]:
    t = open(path, encoding='utf-8').read()
    print('==', path)
    seen = set()
    for m in re.finditer(r'Quran\s+(\d+):(\d+)(?:\s*[-–]\s*(\d+))?', t):
        s, a, b = int(m[1]), int(m[2]), int(m[3] or m[2]); key = (s, a, b)
        if key in seen: continue
        seen.add(key)
        for v in range(a, b + 1):
            d = get(f'https://api.quran.com/api/v4/verses/by_key/{s}:{v}?translations=20')
            tr = ((d.get('verse') or {}).get('translations') or [{}])[0].get('text', d.get('error', 'NOT FOUND'))
            print(f'  Quran {s}:{v} -> {re.sub("<[^>]+>", "", tr)[:140]}')
    for m in re.finditer(r'[^.\n]*(?:Sahih al-Bukhari|Sahih Muslim|Sunan Abi Dawud|Abu Dawud|Tirmidhi|Ibn Majah|Nasa.i|Musnad Ahmad)[^.\n]*', t):
        print('  HADITH (check on sunnah.com):', m[0].strip()[:170])
