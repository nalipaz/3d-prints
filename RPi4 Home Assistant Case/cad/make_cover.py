#!/usr/bin/env python3
"""Make the two MakerWorld covers for the customizable case from a photo of the printed
vented case, with text saying it is customizable and listing the options.

MakerWorld takes a 4:3 cover (required, web and app) and a 3:4 cover (shown larger in the app):

    pictures/Parametric/rpi4-home-assistant-case-parametric-cover.jpg       4:3
    pictures/Parametric/rpi4-home-assistant-case-parametric-cover-3x4.jpg   3:4

Needs Pillow and the macOS system font Helvetica Neue.

Run:  python3 cad/make_cover.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
PHOTO = ROOT / "pictures" / "Vented 2-Plate" / "rpi4-home-assistant-case-vented-2-plate-3.jpeg"
OUT = ROOT / "pictures" / "Parametric"
FONT = "/System/Library/Fonts/HelveticaNeue.ttc"

DARK, BLUE, WHITE, GREY = "#17222B", "#41BDF5", "#FFFFFF", "#B9C6CF"
HEAD = "CUSTOMIZABLE"
OPTIONS = ["Snap-fit or screws", "Vents on or off", "25 to 50 mm fan", "Feet and wall mount", "Your colors"]
FOOT = "Parametric. Set the options, then print."


def font(size, bold=False):
    return ImageFont.truetype(FONT, size, index=1 if bold else 0)


def fitted(d, text, size, width, bold=True):
    """The largest font up to size that keeps text within width."""
    while d.textlength(text, font=font(size, bold)) > width:
        size -= 2
    return font(size, bold)


def bullet(d, x, y, text, size):
    r = size * 0.16
    d.ellipse((x, y + size * 0.6 - r, x + 2 * r, y + size * 0.6 + r), fill=BLUE)
    d.text((x + size * 0.85, y), text, font=font(size), fill=WHITE)


def photo(size, centering=(0.5, 0.5)):
    im = ImageOps.exif_transpose(Image.open(PHOTO)).convert("RGB")
    return ImageOps.fit(im, size, Image.LANCZOS, centering=centering)


def landscape():
    """4:3. Text panel on the left, the whole portrait photo on the right."""
    w, h, panel, x = 2400, 1800, 1050, 90
    cover = Image.new("RGB", (w, h), DARK)
    cover.paste(photo((w - panel, h)), (panel, 0))
    d = ImageDraw.Draw(cover)
    head = fitted(d, HEAD, 124, panel - 2 * x)
    d.text((x, 290 - head.size), HEAD, font=head, fill=BLUE)
    d.text((x, 330), "Raspberry Pi 4 Case", font=font(84, bold=True), fill=WHITE)
    d.text((x, 440), "for Home Assistant", font=font(84), fill=WHITE)
    d.rectangle((x, 600, x + 160, 608), fill=BLUE)
    for i, line in enumerate(OPTIONS):
        bullet(d, x, 690 + 128 * i, line, 70)
    d.text((x, h - 190), FOOT, font=font(46), fill=GREY)
    return cover


def portrait():
    """3:4. Title band on top, the photo in the middle, the options in a band below."""
    w, h, top, bottom, x = 1800, 2400, 400, 520, 90
    cover = Image.new("RGB", (w, h), DARK)
    cover.paste(photo((w, h - top - bottom), centering=(0.5, 0.47)), (0, top))
    d = ImageDraw.Draw(cover)
    head = fitted(d, HEAD, 190, w - 2 * x)
    d.text((x, 45), HEAD, font=head, fill=BLUE)
    d.text((x, 65 + head.size), "Raspberry Pi 4 Case", font=font(84, bold=True), fill=WHITE)
    d.text((x + d.textlength("Raspberry Pi 4 Case ", font=font(84, bold=True)), 65 + head.size),
           "for Home Assistant", font=font(84), fill=WHITE)
    y0 = h - bottom + 50
    for i, line in enumerate(OPTIONS):
        bullet(d, x + (w // 2 - 40) * (i % 2), y0 + 100 * (i // 2), line, 62)
    d.text((x, h - 110), FOOT, font=font(44), fill=GREY)
    return cover


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, cover in (("cover", landscape()), ("cover-3x4", portrait())):
        path = OUT / f"rpi4-home-assistant-case-parametric-{name}.jpg"
        cover.save(path, quality=90)          # saved without the photo's metadata
        print("wrote", path, cover.size)
