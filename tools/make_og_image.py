# -*- coding: utf-8 -*-
"""Render the social share card (Open Graph image).

Run: python tools/make_og_image.py
Out: assets/img/og.png  (1200x630, the standard Open Graph size)
"""

import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "assets", "img", "og.png")

SCALE = 2
W, H = 1200 * SCALE, 630 * SCALE
PAPER = (253, 249, 245)
INK = (30, 20, 24)
MUTED = (125, 111, 116)
ROSE = (163, 64, 86)
GOLD = (169, 138, 92)

SERIF_CANDIDATES = (r"C:\Windows\Fonts\georgia.ttf", r"C:\Windows\Fonts\pala.ttf",
                   r"C:\Windows\Fonts\times.ttf")
SANS_CANDIDATES = (r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\arial.ttf")


def load(candidates, size):
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size * SCALE)
    return ImageFont.load_default()


f_word = load(SERIF_CANDIDATES, 46)
f_lead = load(SERIF_CANDIDATES, 74)
f_small = load(SANS_CANDIDATES, 20)
f_tiny = load(SANS_CANDIDATES, 17)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

M = 96 * SCALE  # outer margin

# wordmark
d.text((M, 78 * SCALE), "01tao", font=f_word, fill=INK)
d.text((M + 130 * SCALE, 92 * SCALE), "SEXUAL HEALTH, IN ORDER", font=f_tiny, fill=MUTED)

# gold rule
d.line([(M, 168 * SCALE), (W - M, 168 * SCALE)], fill=GOLD, width=2 * SCALE)

# lead line, two lines by hand
lead = ["A way of learning the body", "that starts at zero."]
y = 236 * SCALE
for line in lead:
    d.text((M, y), line, font=f_lead, fill=INK)
    y += 92 * SCALE

# sequence line at the bottom
seq = "0 GROUND    1 SELF    2 PAIR    3 THIRD    10,000 WORLD"
d.line([(M, 500 * SCALE), (W - M, 500 * SCALE)], fill=(232, 221, 215), width=2 * SCALE)
d.text((M, 528 * SCALE), seq, font=f_small, fill=ROSE)
d.text((W - M - 190 * SCALE, 528 * SCALE), "01tao.com", font=f_small, fill=MUTED)

img = img.resize((W // SCALE, H // SCALE), Image.LANCZOS)
img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, img.size)
