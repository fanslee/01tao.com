# -*- coding: utf-8 -*-
"""Render the contact email as a PNG so scrapers cannot harvest it.

Run: python tools/make_email_image.py
Out: assets/img/contact-email.png  (600x112, displayed at 300x56)
"""

import os

from PIL import Image, ImageDraw, ImageFont

EMAIL = "hello@01tao.com"
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "assets", "img", "contact-email.png")

SCALE = 3                      # render at 3x, then downsample for crisp edges
W, H = 300 * SCALE, 56 * SCALE
INK = (30, 20, 24)
PAPER = (255, 253, 251)

img = Image.new("RGB", (W, H), PAPER)
draw = ImageDraw.Draw(img)

size = 22 * SCALE
font = None
for path in (r"C:\Windows\Fonts\georgia.ttf", r"C:\Windows\Fonts\pala.ttf",
             r"C:\Windows\Fonts\times.ttf"):
    if os.path.exists(path):
        font = ImageFont.truetype(path, size)
        break
if font is None:
    font = ImageFont.load_default()

left, top, right, bottom = draw.textbbox((0, 0), EMAIL, font=font)
draw.text(((W - (right - left)) / 2 - left, (H - (bottom - top)) / 2 - top), EMAIL,
          font=font, fill=INK)

img = img.resize((W // SCALE * 2, H // SCALE * 2), Image.LANCZOS)
img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, img.size)
