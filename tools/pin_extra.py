"""Extra pins (recipes + ramadan vision board) -> pins/extra/*.jpg ; python3 tools/pin_extra.py"""
import os, sys, json, tempfile, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import pin_creative as C, pin_photo as P, pin_vision as V
STK = C.S
def ph(url, fn, *a, pos='55% 22%'): return P.with_photo(url, fn, *a, pos=pos)
PINS = {
 'recipes-iftar-collage': C.collage([3984721, 6210207, 8189424], 'RAMADAN RECIPES', '4', 'Easy Iftar Dishes', ['Red lentil soup', 'One-tray chicken', 'Chickpea curry', 'Veggie pasta bake'], 'Get the recipes →'),
 'recipes-suhoor-top': ph(STK(6481574), P.photo_top, 'EASY SUHOOR IDEAS', 'Suhoor in 5 Minutes', ['Overnight oats, made ahead', 'Egg and veggie muffins', 'Yoghurt, dates and nut butter'], 'Get the recipes →', pos='50% 50%'),
 'vision-ramadan-ideas': V.board([2233416, 11514336, 2291592, 31035062, 7869444, 29632033, 3984721], 'RAMADAN 2027', 'Ramadan<br>Vision<br>Board', ['Light', 'Worship', 'Iftar', 'A page a day', 'Craft together', 'Give', 'Bake together'], 'Make yours →'),

 'decor-lantern': C.lantern('RAMADAN DECOR', 'Easy Ramadan<br>Decorations<br>Kids Can Make', 'Paper lanterns, string lights and a dua wall', 'Get the DIY ideas →', photo=2233416),
 'decor-collage': C.collage([8613071, 6941092, 2291592], 'RAMADAN DECOR', '4', 'Cheap Ramadan Decor Ideas', ['Paper lanterns', 'Fairy lights in a jar', 'Crescent garland', 'Good-deeds tree'], 'Get the DIY ideas →'),
 'screenfree-collage': C.collage([8035110, 6941078, 7869444], 'SCREEN-FREE KIDS', '40', 'Screen-Free Activities', ['By age, toddler to teen', 'A salah-anchored routine', 'What to say when they protest'], 'Get the 40 ideas →'),
 'screenfree-scrapbook': C.scrapbook(6941092, 'SCREEN-FREE', 'Boredom Box Ideas', ['Play dough and crayons', 'A blanket fort', 'A treasure hunt', 'Bake together'], 'Read the full list →'),
}
if __name__ == '__main__':
    d = tempfile.mkdtemp(); os.makedirs(os.path.join(C.ROOT, 'pins', 'extra'), exist_ok=True); jobs = []
    for n, h in PINS.items():
        src = os.path.join(d, n + '.html'); open(src, 'w', encoding='utf-8').write(h)
        jobs.append({'src': src, 'out': os.path.join(C.ROOT, 'pins', 'extra', n + '.jpg'), 'w': 1000, 'h': 1500})
    json.dump(jobs, open(os.path.join(d, 'j.json'), 'w'))
    subprocess.run(['node', os.path.join(C.ROOT, 'tools/render_images.js'), os.path.join(d, 'j.json')], check=True)
