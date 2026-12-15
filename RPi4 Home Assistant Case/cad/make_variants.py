#!/usr/bin/env python3
"""Write the two files that go on MakerWorld from cad/case.scad.

MakerWorld's customizer cannot hide a field that does not apply, but a listing can carry
several .scad files and the visitor picks one. So the menu is split in two:

    out/Parametric/RPi 4 Case without Fan.scad     no fan fields; logo inlay
    out/Parametric/RPi 4 Case with Fan.scad   fan fields; no logo inlay fields

Each is case.scad with the fields that do not apply moved out of the menu and fixed.
Edit case.scad, then run:  python3 cad/make_variants.py
"""
import re
from pathlib import Path

CAD = Path(__file__).resolve().parent
OUT = CAD.parent / "out" / "Parametric"
HIDDEN = "/* [Hidden] */\n"

HEADER = {
    "without Fan": "// Raspberry Pi 4 case for Home Assistant, without a fan. Customizable version for\n"
              "// MakerWorld's Parametric Model Maker: snap-fit or screws, vents, feet, wall-mount holes.\n"
              "// For a fan, use RPi 4 Case with Fan.scad from the same listing.\n",
    "with Fan": "// Raspberry Pi 4 case for Home Assistant, with a 25 to 50 mm fan in the lid. Customizable\n"
                "// version for MakerWorld's Parametric Model Maker: snap-fit or screws, vents, feet,\n"
                "// wall-mount holes. Without a fan, use RPi 4 Case without Fan.scad from the same listing.\n",
}


def cut(text, pattern):
    """Remove the one piece of text the pattern matches, and return what is left."""
    out, n = re.subn(pattern, "", text, count=1, flags=re.S | re.M)
    assert n == 1, pattern
    return out


def swap(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)


def variant(src, name):
    # the first two comment lines describe the full menu; each file gets its own
    text = HEADER[name] + src.split("\n", 2)[2]
    text = swap(text, "//\n// A rebuild", "//\n// Generated from cad/case.scad by cad/make_variants.py; edit that file, not this one.\n// A rebuild")
    if name == "without Fan":
        text = cut(text, r"/\* \[Fan\] \*/\n.*?\n\n(?=/\* \[Logo and colors\] \*/)")
        text = swap(text, " (a fan adds its own thickness)", "")
        text = swap(text, " (not used when a fan is fitted)", "")
        fixed = 'fan = 0;\nfan_thickness = 7;\nfan_mount = "clips";\nfan_grill = "logo";\n'
    else:
        text = swap(text, "fan = 0; // [0:No fan, 25:25 mm,", "fan = 30; // [25:25 mm,")
        text = cut(text, r"^// Home Assistant logo inlaid[^\n]*\nlogo = true;\n")
        text = cut(text, r'^logo_color = "#FFFFFF"; // color\n')
        text = swap(text, "/* [Logo and colors] */", "/* [Colors] */")
        text = swap(text, "(a fan adds its own thickness)", "(the fan's thickness is added on top of this)")
        fixed = 'logo = false;\nlogo_color = "#FFFFFF";\n'
    return swap(text, HIDDEN, HIDDEN + fixed)


def build():
    src = (CAD / "case.scad").read_text()
    return {f"RPi 4 Case {name}.scad": variant(src, name) for name in HEADER}


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for filename, text in build().items():
        (OUT / filename).write_text(text)
        print("wrote", OUT / filename)
