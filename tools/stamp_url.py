"""Adds a terracotta band with islamicparenting101.com under pins that lack the site link (extends canvas by 90px)."""
import sys, glob, os
from PIL import Image, ImageDraw, ImageFont
FILES = sys.argv[1:] or sorted(glob.glob('pins/product-*.jpg') + glob.glob('pins/canva-*.jpg'))
font = next((f for f in glob.glob('/usr/share/fonts/**/*Lato*Bold*.ttf', recursive=True) + glob.glob('/usr/share/fonts/**/*Bold*.ttf', recursive=True)), None)
for p in FILES:
    im = Image.open(p).convert('RGB')
    if im.height > 1520: print('skip (already stamped?)', p); continue
    w, h = im.size; band = 90
    out = Image.new('RGB', (w, h + band), '#A8553F'); out.paste(im, (0, 0))
    d = ImageDraw.Draw(out); f = ImageFont.truetype(font, 34) if font else ImageFont.load_default()
    t = 'I S L A M I C P A R E N T I N G 1 0 1 . C O M'
    tw = d.textlength(t, font=f); d.text(((w - tw) / 2, h + 26), t, fill='#FBF5EC', font=f)
    out.save(p, quality=93); print('stamped', p, out.size)
