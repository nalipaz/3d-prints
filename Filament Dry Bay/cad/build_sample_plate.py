#!/usr/bin/env python3
"""Build the filament sample plate from filament-sample-plate.scad at its default settings:
out/bay/filament-sample-plate.stl and out/bay/plate-6-filament-sample-plate.3mf.

The .3mf is bare geometry in the middle of the bed. Open it in Bambu Studio, pick the filament
and save; this script overwrites that save, so only run it when the .scad changes.
Needs `openscad` on the PATH.

    .venv/bin/python cad/build_sample_plate.py
"""
import subprocess
from pathlib import Path

import numpy as np
import trimesh
from manifold3d import Manifold, Mesh

from drybay import plate, size

HERE = Path(__file__).resolve().parent
SCAD = HERE / "filament-sample-plate.scad"
OUT = HERE.parent / "out" / "bay"


def load(path):
    tm = trimesh.load(path, process=True)
    return Manifold(Mesh(vert_properties=np.asarray(tm.vertices, dtype=np.float32),
                         tri_verts=np.asarray(tm.faces, dtype=np.uint32)))


if __name__ == "__main__":
    stl = OUT / "filament-sample-plate.stl"
    subprocess.run(["openscad", "--backend=manifold", "-o", str(stl), str(SCAD)], check=True, capture_output=True)
    m = load(stl)
    assert m.status().name == "NoError" and m.volume() > 0, m.status()
    print("sample plate:", size(m), "mm, %.2f cm3" % (m.volume() / 1000))
    print("plate 6 footprint", plate([[("filament-sample-plate", m)]], OUT / "plate-6-filament-sample-plate.3mf"))
