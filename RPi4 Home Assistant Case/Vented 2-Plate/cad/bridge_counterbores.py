#!/usr/bin/env python3
"""Make the base's screw counterbores printable without supports.

The base prints outer face down. Each of its four screw holes is a 5.8 mm
counterbore through the 2 mm floor, with the standoff and its 2.9 mm hole
sitting right on top, so the standoff's first layer is a ring printed over air.

This cuts two extra 0.2 mm steps above each counterbore:
  layer 1: a 3 mm slot across the counterbore, so the layer is straight bridges
  layer 2: a 3 mm square, bridged across the slot at 90 degrees
The round 2.9 mm hole then starts on the square. Run on a project .3mf:

    python3 cad/bridge_counterbores.py out/<name>.3mf      (from the Vented 2-Plate folder)

It rewrites the .3mf in place and writes the base and assembly STLs beside it.
Running it again changes nothing.
"""
import re
import sys
import zipfile
from pathlib import Path

import numpy as np
import trimesh

BASE_MODEL = "3D/Objects/object_7.model"   # the base mesh inside the .3mf
BASE_OBJECT_ID = "2"                        # its id in model_settings.config
# Base placement on the plate (from 3D/3dmodel.model): turned 180 deg about Z.
PLACE = np.array([[-1, 0, 0, 435.2], [0, -1, 0, 128], [0, 0, 1, 2.2], [0, 0, 0, 1]])

HOLES = [(20.1, 22.95), (-37.9, 22.95), (20.1, -26.05), (-37.9, -26.05)]  # mesh coords
CEILING_Z = -0.2      # counterbore ceiling in mesh coords (2.0 mm above the plate)
BORE_R = 2.9          # counterbore radius
STEP = 0.2            # layer height
GAP = 3.0             # slot / square width, just clear of the 2.9 mm hole


def cutter(cx, cy):
    bore = trimesh.creation.cylinder(radius=BORE_R, height=STEP + 0.1, sections=128)
    bore.apply_translation([cx, cy, CEILING_Z + (STEP - 0.1) / 2])
    slot = trimesh.creation.box([2 * BORE_R + 1, GAP, STEP + 0.1])
    slot.apply_translation([cx, cy, CEILING_Z + (STEP - 0.1) / 2])
    layer1 = trimesh.boolean.intersection([bore, slot], engine="manifold")
    layer2 = trimesh.creation.box([GAP, GAP, 2 * STEP + 0.1])
    layer2.apply_translation([cx, cy, CEILING_Z + (2 * STEP - 0.1) / 2])
    return trimesh.boolean.union([layer1, layer2], engine="manifold")


def main(path):
    path = Path(path)
    with zipfile.ZipFile(path) as z:
        entries = [(i, z.read(i.filename)) for i in z.infolist()]
    files = {i.filename: d for i, d in entries}

    xml = files[BASE_MODEL].decode()
    verts = np.array(re.findall(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"/>', xml), float)
    faces = np.array(re.findall(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"/>', xml), int)
    base = trimesh.Trimesh(verts, faces, process=False)

    cut = trimesh.boolean.difference([base] + [cutter(*h) for h in HOLES], engine="manifold")
    assert cut.is_watertight and cut.body_count == 1
    print(f"removed {base.volume - cut.volume:.2f} mm3, faces {len(base.faces)} -> {len(cut.faces)}")

    head, tail = xml.split("<vertices>")[0], xml.split("</triangles>")[1]
    body = ["<vertices>"]
    body += [f'     <vertex x="{x:.9g}" y="{y:.9g}" z="{z:.9g}"/>' for x, y, z in cut.vertices]
    body += ["    </vertices>", "    <triangles>"]
    body += [f'     <triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in cut.faces]
    files[BASE_MODEL] = (head + "\n".join(body) + "\n    </triangles>" + tail).encode()

    cfg = files["Metadata/model_settings.config"].decode()
    block = re.search(rf'<object id="{BASE_OBJECT_ID}">.*?</object>', cfg, re.S).group(0)
    files["Metadata/model_settings.config"] = cfg.replace(
        block, re.sub(r'face_count="\d+"', f'face_count="{len(cut.faces)}"', block)).encode()

    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for info, _ in entries:
            z.writestr(info, files[info.filename], zipfile.ZIP_DEFLATED)

    stem = path.with_suffix("")
    placed = cut.copy()
    placed.apply_transform(PLACE)
    placed.export(f"{stem}-bottom.stl")
    lid = Path(f"{stem}-lid.stl")
    if lid.exists():
        trimesh.util.concatenate([trimesh.load(lid), placed]).export(f"{stem}-assembly.stl")


if __name__ == "__main__":
    main(sys.argv[1])
