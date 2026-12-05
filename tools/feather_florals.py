"""Feather the inner edges of the floral corner crops to transparent so they blend
into the pin background with no visible rectangle seam. Regenerate any time the
crops in img/pins/ are re-cropped: python tools/feather_florals.py"""
import os
from PIL import Image

D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'img', 'pins')
F = 60  # feather width in px

def feather(name, left, top):
    """left/top = True if that edge is INNER (fades to transparent)."""
    p = os.path.join(D, name)
    im = Image.open(p).convert('RGBA')
    w, h = im.size
    px = im.load()
    for y in range(h):
        for x in range(w):
            a = 255
            if left and x < F:
                a = min(a, int(255 * x / F))
            if not left and x > w - F:
                a = min(a, int(255 * (w - 1 - x) / F))
            if top and y < F:
                a = min(a, int(255 * y / F))
            if not top and y > h - F:
                a = min(a, int(255 * (h - 1 - y) / F))
            if a < 255:
                r, g, b, _ = px[x, y]
                px[x, y] = (r, g, b, a)
    im.save(p)
    print(name, 'feathered', im.size)

# tl: inner = right + bottom ; tr: inner = left + bottom
# bl: inner = right + top    ; br: inner = left + top
feather('floral-tl.png', left=False, top=False)
feather('floral-tr.png', left=True,  top=False)
feather('floral-bl.png', left=False, top=True)
feather('floral-br.png', left=True,  top=True)
