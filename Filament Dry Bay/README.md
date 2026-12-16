# Filament Dry Bay

A sealed dry storage bay for filament: a sleeve with a gasketed door on a yoke hinge, a base (fixed or freestanding) and a vented wedge with a lid.

- `cad/drybay.py` is the parametric model (`.venv/bin/python cad/drybay.py`); `cad/check.py` checks it; dependencies are in `requirements.txt`
- `cad/filament-sample-plate.scad` is the MakerWorld customizer for the filament sample plate that snaps into the door; `cad/build_sample_plate.py` builds its `.stl` and plate from it (needs `openscad`)
- `out/bay/` printable parts and plates
- `out/test-fit/` small test pieces for the seal and hinge
- `out/previews/` renders

License: CC BY-NC-SA 4.0, see [LICENSE.md](../LICENSE.md).
