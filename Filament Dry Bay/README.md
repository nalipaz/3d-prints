# Filament Dry Bay

A sealed dry storage bay for filament: a sleeve with a gasketed door on a yoke hinge, a base (fixed, freestanding, or one that hangs on an IKEA Skadis board or screws to a wall) and a vented wedge with a lid. A swatch tray for spare filament sample plates, with an optional lid, locks onto the top bay's roof or onto its own small base on a Skadis board or a wall, or slides as a drawer into a housing that bays stack on.

The Skadis base prints as two flat pieces, a shelf and a back plate, joined by tapered dovetails and locked with a small printed key. The shelf carries the bay on a hollow box that runs under the bay's floor between its feet. The Skadis base's hook clips take their sizes (hook width, depth and the gap for the board) from measuring ["AMS Lite wall mount for IKEA Skadis pegboard"](https://makerworld.com/en/models/722370-ams-lite-wall-mount-for-ikea-skadis-pegboard) by Westeros Designs, which fits the board here. Nothing else is taken from that model and none of its files are in this project.

- `cad/drybay.py` is the parametric model (`.venv/bin/python cad/drybay.py`); `cad/check.py` checks it; dependencies are in `requirements.txt`
- `cad/filament-sample-plate.scad` is the MakerWorld customizer for the filament sample plate that snaps into the door; `cad/build_sample_plate.py` builds its `.stl` and plate from it (needs `openscad`)
- `out/bay/` printable parts and plates
- `out/test-fit/` small test pieces for the seal and hinge
- `out/previews/` renders

License: CC BY-NC-SA 4.0, see [LICENSE.md](../LICENSE.md).
