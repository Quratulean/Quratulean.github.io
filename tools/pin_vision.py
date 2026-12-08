"""Vision-board style pins: mosaic of stock photos (no people from the owner) with word labels.
usage: python3 tools/pin_vision.py   -> pins/vision/<name>.jpg"""
import os, sys, json, tempfile, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import pin_creative as C
S, E, BR, TE, MU, SA, BL, CR, BASE, ROOT = C.S, C.E, C.BR, C.TE, C.MU, C.SA, C.BL, C.CR, C.BASE, C.ROOT

# tile slots (x, y, w, h, rotation) for a 1000x1500 board; 7 tiles around a centre title card
SLOTS = [(40, 40, 440, 380, -2.5), (510, 60, 450, 300, 2), (40, 450, 300, 420, 2), (660, 390, 300, 360, -2),
         (40, 900, 440, 330, 1.5), (510, 790, 450, 300, -1.5), (510, 1095, 450, 205, 2)]
TAGS = [TE, SA, MU, '#4E7388', TE, SA, MU]

def board(photos, kicker, title, words, cta, pos=None):
    pos = pos or ['50% 50%'] * len(photos)
    tiles = ''
    for i, (p, (x, y, w, h, r)) in enumerate(zip(photos, SLOTS)):
        lab = E(words[i]) if i < len(words) else ''
        tiles += (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({r}deg);background:#fff;padding:12px 12px 0;border-radius:10px;box-shadow:0 12px 26px rgba(60,35,20,.28)">'
                  f'<div style="width:100%;height:calc(100% - 64px);background:url({S(p)}) {pos[i]}/cover;border-radius:4px"></div>'
                  f'<div style="height:64px;display:flex;align-items:center;justify-content:center"><span style="font:900 {34 if w>=440 else 26}px Lato;white-space:nowrap;letter-spacing:.05em;text-transform:uppercase;color:{TAGS[i]}">{lab}</span></div></div>')
    card = (f'<div style="position:absolute;left:350px;top:470px;width:290px;height:300px;transform:rotate(-1deg);background:{TE};border-radius:18px;box-shadow:0 12px 26px rgba(60,35,20,.35);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:16px;z-index:3">'
            f'<div style="font:900 22px Lato;letter-spacing:.18em;color:{MU}">{E(kicker)}</div>'
            f'<h1 style="font-size:60px;line-height:1;color:#fff;margin-top:10px">{title}</h1></div>')
    foot = (f'<div class="btn" style="position:absolute;left:150px;right:150px;bottom:92px;background:{SA};color:#fff;font-size:40px;padding:20px;z-index:3">{E(cta)}</div>'
            f'<div class="url" style="position:absolute;left:0;right:0;bottom:30px;font-size:26px;color:{TE}">islamicparenting101.com</div>')
    return BASE % (tiles + card + foot)

PINS = {
 'vision-muslim-mom-2027': board([35372789, 6481574, 11514336, 30234376, 6941078, 2233416, 2291592], 'MUSLIM MOM', '2027<br>Vision<br>Board', ['Calm home', 'Cooking together', 'Quran time', 'Rest', 'Creative play', 'Ramadan joy', 'Shared iftar'], 'Plan your calm year →'),
 'vision-ramadan-family': board([2233399, 20488448, 6210207, 31035062, 6941092, 11514340, 29632033], 'RAMADAN 2027', 'Family<br>Vision<br>Board', ['Light', 'Iftar together', 'Bake together', 'Quran', 'Craft nights', 'Dua', 'Small gifts'], 'Plan your Ramadan →'),
 'vision-gentle-parenting': board([21787638, 9794718, 8613071, 35372789, 28699941, 33488815, 30234376], 'GENTLE PARENTING', 'Heart<br>First<br>Board', ['Hold hands', 'Kind words', 'Create together', 'Slow mornings', 'Gratitude', 'Dua for them', 'Rest too'], 'Read the gentle guide →'),
 'vision-quran-home': board([33488815, 10336482, 31035062, 35187268, 8522562, 11860823, 5608541], 'QURAN AT HOME', 'Our Quran<br>Vision<br>Board', ['Begin gently', 'Daily page', 'Beads & du\'a', 'Our corner', 'Quiet time', 'Prayer space', 'Read aloud'], 'Start this week →'),
}
if __name__ == '__main__':
    d = tempfile.mkdtemp(); os.makedirs(os.path.join(ROOT, 'pins', 'vision'), exist_ok=True); jobs = []
    for n, h in PINS.items():
        src = os.path.join(d, n + '.html'); open(src, 'w', encoding='utf-8').write(h)
        jobs.append({'src': src, 'out': os.path.join(ROOT, 'pins', 'vision', n + '.jpg'), 'w': 1000, 'h': 1500})
    json.dump(jobs, open(os.path.join(d, 'j.json'), 'w'))
    subprocess.run(['node', os.path.join(ROOT, 'tools/render_images.js'), os.path.join(d, 'j.json')], check=True)
