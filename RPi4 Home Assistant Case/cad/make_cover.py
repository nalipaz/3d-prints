#!/usr/bin/env python3
"""Make the MakerWorld cover for the customizable case: a photo of the printed vented case
beside a panel that says it is customizable and lists the options.

Needs Pillow and the macOS system font Helvetica Neue.

Run:  python3 cad/make_cover.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
PHOTO = ROOT / "pictures" / "Vented 2-Plate" / "rpi4-home-assistant-case-vented-2-plate-3.jpeg"
OUT = ROOT / "out" / "Parametric" / "rpi4-home-assistant-case-parametric-cover.jpg"
FONT = "/System/Library/Fonts/HelveticaNeue.ttc"

W, H = 2400, 1800                     # 4:3, the shape MakerWorld shows covers in
PANEL = 1050                          # width of the text panel; the photo fills the rest
DARK, BLUE, WHITE, GREY = "#17222B", "#41BDF5", "#FFFFFF", "#B9C6CF"
OPTIONS = ["Snap-fit or screws", "Vents on or off", "25 to 50 mm fan", "Feet and wall mount", "Your colors"]


def font(size, bold=False):
    return ImageFont.truetype(FONT, size, index=1 if bold else 0)


cover = Image.new("RGB", (W, H), DARK)
photo = ImageOps.exif_transpose(Image.open(PHOTO)).convert("RGB")
cover.paste(ImageOps.fit(photo, (W - PANEL, H), Image.LANCZOS), (PANEL, 0))

d = ImageDraw.Draw(cover)
x = 90
head = 124
while d.textlength("CUSTOMIZABLE", font=font(head, bold=True)) > PANEL - 2 * x:    # keep it inside the panel
    head -= 2
d.text((x, 330 - 40 - head), "CUSTOMIZABLE", font=font(head, bold=True), fill=BLUE)
d.text((x, 330), "Raspberry Pi 4 Case", font=font(84, bold=True), fill=WHITE)
d.text((x, 440), "for Home Assistant", font=font(84), fill=WHITE)
d.rectangle((x, 600, x + 160, 608), fill=BLUE)
y = 690
for line in OPTIONS:
    d.ellipse((x, y + 30, x + 22, y + 52), fill=BLUE)
    d.text((x + 60, y), line, font=font(70), fill=WHITE)
    y += 128
d.text((x, H - 190), "Parametric. Set the options, then print.", font=font(46), fill=GREY)

OUT.parent.mkdir(parents=True, exist_ok=True)
cover.save(OUT, quality=90)           # saved without the photo's metadata
print("wrote", OUT, cover.size)
