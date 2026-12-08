"""Find a hadith by meaning (word-overlap scoring) and print collection + number + text + grades, to verify citations.
Data: fawazahmed0/hadith-api (numbers follow sunnah.com). Always read the printed text before quoting.
usage: python3 tools/find_hadith.py "bukhari,muslim" "hear a child crying shorten prayer mother"
collections: bukhari muslim abudawud tirmidhi ibnmajah"""
import os, sys, json, re, urllib.request
C = os.path.expanduser('~/.cache/hadith'); os.makedirs(C, exist_ok=True)
def load(e):
    p = f'{C}/{e}.json'
    if not os.path.exists(p):
        urllib.request.urlretrieve(f'https://raw.githubusercontent.com/fawazahmed0/hadith-api/1/editions/eng-{e}.json', p)
    return json.load(open(p))['hadiths']
STOP = set('the a an of to and in is it was that for with on as by he she his her they them i you we be are were at from this which who has have had not or but'.split())
def toks(s): return {w for w in re.findall(r"[a-z']+", s.lower()) if w not in STOP and len(w) > 2}
def search(cols, query, top=2):
    q = toks(query); res = []
    for col in cols:
        for h in load(col):
            sc = len(q & toks(h['text'][:700]))
            if sc: res.append((sc / (len(q) ** .5), col, h))
    res.sort(key=lambda x: -x[0]); return res[:top]
if __name__ == '__main__':
    cols = sys.argv[1].split(','); 
    for sc, col, h in search(cols, sys.argv[2]):
        g = '; '.join(f"{x['name'][:12]}:{x['grade']}" for x in h.get('grades', []))
        print(f"[{col} {h['hadithnumber']}] ({sc:.1f}) {h['text'][:420]} {{{g}}}\n")
