"""Preview renders of the current buckle (notched body, phrase plate, clip-on frame).

The body, phrase plate and frame come straight from cad/buckle.scad. The jaws and pins are
placed by cad/buckle.py, exported to a temporary folder and imported into the scene.

Run:  ../Filament Dry Bay/.venv/bin/python cad/previews.py
Needs the openscad command (snapshot build with the manifold backend).
"""
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from buckle import P, jaw, place_jaw, pin, save_stl

OUT = HERE.parent / "out" / "previews"
FONT = "Georgia:style=Bold Italic"      # local stand-in for the customizer's Lora Bold Italic

SCENE = r'''
include <%(scad)s>
font = "%(font)s";
view = "";
T = "%(tmp)s/";
module jw(s, open = false) color(c_jaw) import(str(T, "jaw_", s, open ? "_open" : "", ".stl"));
module pn(s) color("#F5C542") import(str(T, "pin_", s, ".stl"));
module front() { translate([xc, -H / 2, 0]) rotate([0, 180, 0]) children(); }
module whole(open = false) {
    color(c_body) body();
    jw("l", open); jw("r", open); pn("l"); pn("r");
    phrase_plate_colored(); frame_colored();
}
if (view == "front") front() whole();
if (view == "back") whole();
if (view == "back-open") whole(true);
if (view == "pins") { color(c_body) body(); jw("l"); jw("r"); translate([0, 34, 0]) { pn("l"); pn("r"); } }
if (view == "exploded") front() { color(c_body) body(); jw("l"); jw("r"); pn("l"); pn("r");
                                  translate([0, 0, -12]) phrase_plate_colored(); translate([0, 0, -26]) frame_colored(); }
module cut_y() { intersection() { children(); translate([-50, H / 2 - 200, -50]) cube([200, 200, 100]); } }
module cut_x() { intersection() { children(); translate([xc + tab_w / 2 + tab_gap + arm_w / 2 - 200, -50, -50]) cube([200, 200, 100]); } }
if (view == "section") { color(c_body) cut_y() body(); color("#F5C542") cut_y() { pn("l"); pn("r"); }
                         color("#7FD6A8") cut_y() { jw("l"); jw("r"); }
                         color(c_text) cut_y() { phrase_piece_plate(); phrase_piece_text(); } color(c_frame) cut_y() frame_body(); }
if (view == "clip-section") { color(c_body) cut_x() body(); color(c_text) cut_x() { phrase_piece_plate(); phrase_piece_text(); }
                              color(c_frame) cut_x() frame_body(); }
if (view == "jaw") color(c_jaw) jaw_print();
if (view == "pin") color("#F5C542") pin_print();
'''

# name, view, camera rotation, extra -D settings, orthographic
VIEWS = [
    ("front", "front", "0,0,0", {}, True),
    ("worn-front", "front", "28,0,18", {}, False),
    ("front-new-years", "front", "28,0,18", {"theme": "newyear"}, False),
    ("front-new-years-stars", "front", "28,0,18", {"theme": "newyear", "frame": "stars"}, False),
    ("exploded", "exploded", "62,0,25", {}, False),
    ("back", "back", "55,0,205", {}, False),
    ("back-open", "back-open", "55,0,205", {}, False),
    ("pins", "pins", "55,0,205", {}, False),
    ("section", "section", "90,0,180", {}, True),
    ("clip-section", "clip-section", "90,0,90", {}, True),
    ("jaw", "jaw", "55,0,35", {}, False),
    ("pin", "pin", "60,0,35", {}, False),
]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    p = P()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        j = jaw(p)
        for side in "lr":
            x, z = (p.x_pivot_l, p.z_pivot_l) if side == "l" else (p.x_pivot_r, p.z_pivot_r)
            save_stl(place_jaw(p, j, side), tmp / f"jaw_{side}.stl")
            save_stl(place_jaw(p, j, side, open_deg=35), tmp / f"jaw_{side}_open.stl")
            save_stl(pin(p).translate([x, 0, z]), tmp / f"pin_{side}.stl")
        scene = tmp / "scene.scad"
        scene.write_text(SCENE % {"scad": HERE / "buckle.scad", "font": FONT, "tmp": tmp})
        for name, view, rot, extra, ortho in VIEWS:
            cmd = ["openscad", "--backend=manifold", "-D", f'view="{view}"']
            for k, v in extra.items():
                cmd += ["-D", f'{k}="{v}"']
            if "section" in view:
                cmd.append("--render")          # full render, so cut faces keep each part's colour
            cmd += [f"--camera=0,0,0,{rot},200", "--viewall", "--autocenter", "--projection=" + ("o" if ortho else "p"),
                    "--imgsize=1600,1100", "--colorscheme=Tomorrow Night", "-o", str(OUT / f"{name}.png"), str(scene)]
            r = subprocess.run(cmd, capture_output=True, text=True)
            bad = [ln for ln in r.stderr.splitlines() if "WARNING" in ln or "ERROR" in ln]
            print(name, "ok" if r.returncode == 0 and not bad else bad[:3])


if __name__ == "__main__":
    main()
