"""Image pass, run last by tools/site.py.
- gives every local <img> its real width and height, so pages do not jump while loading
- adds small WebP copies (img/w/) of the 1200 px photos through srcset, so phones download less
The original JPG stays as src: Pinterest, sharing previews and search data keep using it.
Copies are remade only when the photo itself changes (img/w/index.json holds a fingerprint)."""
import glob, hashlib, json, os, re
from PIL import Image
OUT, WIDTHS = 'img/w', (480, 800, 1200)
_size = {}

def size(src):
    if src not in _size:
        with Image.open(src) as im: _size[src] = im.size
    return _size[src]

def copies(src, index):
    name = os.path.splitext(src[len('img/'):])[0].replace('/', '-')
    with open(src, 'rb') as fh: mark = hashlib.md5(fh.read()).hexdigest()[:12]
    files = [(w, f'{OUT}/{name}-{w}.webp') for w in WIDTHS if w <= size(src)[0]]
    if index.get(src) != mark or not all(os.path.exists(f) for _, f in files):
        os.makedirs(OUT, exist_ok=True)
        with Image.open(src) as im:
            im = im.convert('RGB')
            for w, f in files:
                im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(f, 'WEBP', quality=76, method=5)
        index[src] = mark
    return ', '.join(f'{f} {w}w' for w, f in files)

def run():
    path = f'{OUT}/index.json'
    index = json.load(open(path, encoding='utf-8')) if os.path.exists(path) else {}
    done, changed = {}, 0
    for page in sorted(glob.glob('*.html')):
        old = s = open(page, encoding='utf-8').read()
        pre = '/' if page == '404.html' else ''
        def fix(m):
            tag = re.sub(r' (?:srcset|sizes)="[^"]*"', '', m.group(0))
            src = re.search(r' src="/?(img/[^"?]+)"', tag)
            if not src or not os.path.exists(src.group(1)): return tag
            src = src.group(1); w, h = size(src)
            if ' width=' not in tag and ' height=' not in tag:
                tag = tag.replace('<img', f'<img width="{w}" height="{h}"', 1)
            elif ' height=' not in tag:
                n = int(re.search(r' width="(\d+)"', tag).group(1))
                tag = tag.replace(f' width="{n}"', f' width="{n}" height="{round(n * h / w)}"', 1)
            if w == 1200 and src.lower().endswith(('.jpg', '.jpeg', '.png')):
                if src not in done: done[src] = copies(src, index)
                before = s[max(0, m.start() - 60):m.start()]
                wide = 'class="feature"' in before or 'class="cover"' in tag
                sizes = '(max-width:820px) 96vw, 760px' if wide else '(max-width:700px) 92vw, 400px'
                srcset = done[src].replace('img/w/', pre + 'img/w/')
                tag = tag.replace('<img', f'<img srcset="{srcset}" sizes="{sizes}"', 1)
            return tag
        s = re.sub(r'<img\b[^>]*>', fix, s)
        if s != old:
            open(page, 'w', encoding='utf-8').write(s); changed += 1
    if done:
        json.dump(dict(sorted(index.items())), open(path, 'w', encoding='utf-8'), indent=0)
    print(f'images: {len(done)} photos with small copies, {changed} pages updated')

if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); run()
