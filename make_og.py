#!/usr/bin/env python3
"""og.png for jibarito-latin-food — 1200x630, coffee/cream/creole/palm/mango palette,
no photography. Living-stone wordmark + hours band."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
INK = (43, 26, 14)        # coffee ink
CREAM = (253, 246, 231)   # paper
CREOLE = (168, 60, 34)
PALM = (36, 92, 55)
MANGO = (226, 154, 38)
SAND = (147, 118, 90)

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, 'public', 'og.png')


def font(names, size):
    for n in names:
        for base in ('/System/Library/Fonts', '/Library/Fonts', os.path.expanduser('~/Library/Fonts')):
            p = os.path.join(base, n)
            if os.path.exists(p):
                return ImageFont.truetype(p, size)
    return ImageFont.load_default()


serif = lambda s: font(['Iowan Old Style.ttc', 'Palatino.ttc', 'Georgia.ttf'], s)
sans = lambda s: font(['Helvetica.ttc', 'Arial.ttf'], s)


def center(d, y, text, f, fill, tracking=0):
    if tracking:
        widths = [d.textlength(c, font=f) for c in text]
        total = sum(widths) + tracking * (len(text) - 1)
        x = (W - total) / 2
        for c, w in zip(text, widths):
            d.text((x, y), c, font=f, fill=fill)
            x += w + tracking
    else:
        w = d.textlength(text, font=f)
        d.text(((W - w) / 2, y), text, font=f, fill=fill)


img = Image.new('RGB', (W, H), CREAM)
d = ImageDraw.Draw(img)

# top border stripe: palm with mango hairline
d.rectangle([0, 0, W, 14], fill=PALM)
d.rectangle([0, 14, W, 17], fill=MANGO)

# kicker
center(d, 92, 'REYNOLDSBURG, OHIO  ·  EAST LIVINGSTON AVENUE', sans(24), CREAM if False else SAND, tracking=4)

# wordmark — serif, creole
center(d, 150, 'Jibarito', serif(112), CREOLE)
center(d, 280, 'Latin Food', serif(60), PALM, tracking=10)

# divider dots
for i, cx in enumerate((W // 2 - 60, W // 2, W // 2 + 60)):
    d.ellipse([cx - 5, 380, cx + 5, 390], fill=CREOLE if i == 1 else MANGO)

# line: menu families
center(d, 420, 'EMPANADAS  ·  PERNIL  ·  MOFONGO  ·  YAROA', sans(26), INK, tracking=3)
center(d, 462, 'ALCAPURRIAS  ·  TOSTONES  ·  FRITURAS  ·  RICES', sans(26), INK, tracking=3)

# hours band
d.rectangle([330, 520, 870, 588], fill=PALM)
center(d, 541, 'TUE–SAT 11A–8P   ·   SUN 12P–6P', sans(28), CREAM, tracking=2)

img.save(OUT, optimize=True)
print('wrote', OUT, os.path.getsize(OUT), 'bytes')
