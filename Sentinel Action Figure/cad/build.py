#!/usr/bin/env python3
"""Build the eased Sentinel 3MF from ELANTRA's original.

Reads cad/original/MAKA.3mf (the print profile as downloaded from MakerWorld,
kept in the private submodule) and writes out/sentinel-eased-sleeves.3mf. Only the two elbow sleeves
change: the slot the upper-arm bar slides through is opened up, because the
original has no clearance on its long side. Everything else in the project,
plates and print settings included, is copied through untouched.

Also writes out/sentinel-arm-test.3mf: the same project with only the parts
of one arm left on the plates, to check the fit before printing the figure.
Plate 1 holds the skeleton parts (PETG), plate 2 the armor (PLA).

Usage: python3 cad/build.py
"""
import re
import zipfile
from pathlib import Path
import xml.etree.ElementTree as ET

import numpy as np
import trimesh
from shapely import affinity
from shapely.geometry import Polygon
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
SRC = HERE / "original" / "MAKA.3mf"
OUT = HERE.parent / "out" / "sentinel-eased-sleeves.3mf"
TEST_OUT = HERE.parent / "out" / "sentinel-arm-test.3mf"

SLEEVE = "MAKA.stl_19"   # elbow sleeve, armor, two copies (left and right)
BAR = "MAKA.stl_16"      # upper-arm bar, skeleton, two copies

# Clearance added per side, in mm. The original slot is 9.20 x 5.17 for a
# 9.20 x 5.00 bar, so the long side gets more than the short side.
# The result is a 9.43 x 5.35 slot: 0.115 per side long, 0.175 per side short.
GROW_LONG = 0.12         # along the sleeve's Y axis
GROW_SHORT = 0.06        # along the sleeve's X axis
BAR_MARGIN = 0.12        # room kept around the seated bar, socket bulge included

# Parts of the one-arm test print and how many copies of each to keep. Both
# sleeves and both shoulder armors stay because the copies are mirror images.
ARM_TEST = {
    BAR: 1,                                           # plate 1, skeleton
    "허벅지 (1) (1) (1) (3) (1) (1) (1) (2).stl": 1,   # forearm bone
    "MAKA.stl_3": 1,                                  # elbow clip
    "HAND (2).stl": 1,
    SLEEVE: 2,                                        # plate 2, armor
    "MAKA.stl_20": 2,                                 # shoulder armor
    "MAKA.stl_18": 1,                                 # wrist armor
}

CORE = "{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}"
PROD = "{http://schemas.microsoft.com/3dmanufacturing/production/2015/06}"


def matrix(text):
    m = np.eye(4)
    if text:
        v = [float(x) for x in text.split()]
        m[:3, :3] = np.array(v[:9]).reshape(3, 3).T
        m[:3, 3] = v[9:]
    return m


def read_project(z):
    """Return the build items: name, mesh file, and local-to-plate transform."""
    root = ET.fromstring(z.read("3D/3dmodel.model"))
    comps = {}
    for obj in root.iter(CORE + "object"):
        c = obj.find(f"{CORE}components/{CORE}component")
        if c is not None:
            comps[obj.get("id")] = (c.get(PROD + "path").lstrip("/"),
                                    c.get("objectid"), matrix(c.get("transform")))
    cfg = z.read("Metadata/model_settings.config").decode()
    names = dict(re.findall(r'<object id="(\d+)">\s*<metadata key="name" value="([^"]*)"', cfg))
    items = []
    for it in root.find(CORE + "build"):
        oid = it.get("objectid")
        path, sub, ct = comps[oid]
        items.append(dict(id=oid, name=names.get(oid, ""), path=path, sub=sub,
                          to_plate=matrix(it.get("transform")) @ ct))
    return items


def read_mesh(z, path, sub):
    root = ET.fromstring(z.read(path))
    for obj in root.iter(CORE + "object"):
        if obj.get("id") == sub:
            mesh = obj.find(CORE + "mesh")
            v = np.array([[float(e.get(a)) for a in "xyz"] for e in mesh.find(CORE + "vertices")])
            f = np.array([[int(e.get(a)) for a in ("v1", "v2", "v3")] for e in mesh.find(CORE + "triangles")])
            return trimesh.Trimesh(v, f, process=True)
    raise KeyError(f"{path} has no object {sub}")


def placed(z, item):
    """The part as it sits on the plate, moved so its bounding box starts at 0."""
    m = read_mesh(z, item["path"], item["sub"])
    m.apply_transform(item["to_plate"])
    origin = m.bounds[0].copy()
    m.apply_translation(-origin)
    return m, origin


def sections(mesh, axis, heights):
    u, v = [i for i in range(3) if i != axis]
    for h in heights:
        n = np.zeros(3)
        n[axis] = 1
        s = mesh.section(plane_origin=n * h, plane_normal=n)
        if s is not None:
            yield [Polygon(e[:, [u, v]]).buffer(0) for e in s.discrete if len(e) > 3]


def sleeve_hole(sleeve):
    """The opening that runs the full closed height of the sleeve, seen from above."""
    hole = None
    for polys in sections(sleeve, 2, np.arange(0.2, sleeve.extents[2], 0.2)):
        polys.sort(key=lambda p: -p.area)
        inner = [p for p in polys[1:] if p.area > 5 and polys[0].contains(p)]
        if not inner:
            continue   # near the top the sleeve is open walls, with no closed hole
        here = unary_union(inner)
        hole = here if hole is None else hole.intersection(here)
    return hole


def bar_profile(bar):
    """Outline of the wide upper half of the bar, seen along its length."""
    wide = [p for polys in sections(bar, 1, np.arange(0.1, bar.extents[1], 0.1))
            for p in polys if p.bounds[2] - p.bounds[0] > 9.0]
    return unary_union(wide)


def seat(profile, hole):
    """Turn and place the bar outline in the hole where it overlaps the walls least."""
    slot = max(hole.bounds[2], 0), hole.bounds[3]
    best = None
    for rot in (90, 270):
        for flip in (1, -1):
            p = affinity.rotate(affinity.scale(profile, xfact=flip, origin=(0, 0)), rot, origin=(0, 0))
            for corner in ((hole.bounds[2], hole.bounds[3], 2, 3), (hole.bounds[0], hole.bounds[3], 0, 3),
                           (hole.bounds[2], hole.bounds[1], 2, 1), (hole.bounds[0], hole.bounds[1], 0, 1)):
                t = affinity.translate(p, corner[0] - p.bounds[corner[2]], corner[1] - p.bounds[corner[3]])
                clash = t.difference(hole).area
                if best is None or clash < best[0]:
                    best = (clash, t)
    return best


def grow(hole):
    wider = hole.buffer(GROW_SHORT, join_style=2)
    extra = GROW_LONG - GROW_SHORT
    steps = np.linspace(-extra, extra, 9)
    return unary_union([affinity.translate(wider, 0, dy) for dy in steps])


def ease_sleeve(z, sleeve_item, bar_item):
    sleeve, origin = placed(z, sleeve_item)
    bar, _ = placed(z, bar_item)
    hole = sleeve_hole(sleeve)
    clash, bar_at = seat(bar_profile(bar), hole)
    cut_shape = unary_union([grow(hole), bar_at.buffer(BAR_MARGIN, join_style=1)]).buffer(0).simplify(0.005)
    cutter = trimesh.creation.extrude_polygon(cut_shape, sleeve.extents[2] + 2)
    cutter.apply_translation([0, 0, -1])
    cutter.merge_vertices()
    if not cutter.is_volume:
        raise RuntimeError("cutter is not a closed volume")
    eased = trimesh.boolean.difference([sleeve, cutter], engine="manifold")
    if not eased.is_watertight:
        raise RuntimeError("eased sleeve is not watertight")
    report = dict(id=sleeve_item["id"],
                  slot_before=(hole.bounds[2] - hole.bounds[0], hole.bounds[3] - hole.bounds[1]),
                  clash_before=clash,
                  clash_after=bar_at.difference(sleeve_hole(eased)).area,
                  gap_after=bar_at.distance(sleeve_hole(eased).exterior),
                  volume=(sleeve.volume, eased.volume))
    eased.apply_translation(origin)
    eased.apply_transform(np.linalg.inv(sleeve_item["to_plate"]))
    return eased, report


def mesh_xml(original, mesh):
    verts = "\n".join(f'     <vertex x="{x:.6f}" y="{y:.6f}" z="{zz:.6f}"/>' for x, y, zz in mesh.vertices)
    tris = "\n".join(f'     <triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in mesh.faces)
    text = re.sub(r"<vertices>.*?</vertices>", lambda _: f"<vertices>\n{verts}\n    </vertices>", original, flags=re.S)
    return re.sub(r"<triangles>.*?</triangles>", lambda _: f"<triangles>\n{tris}\n    </triangles>", text, flags=re.S)


def arm_test_ids(items):
    keep = set()
    for name, count in ARM_TEST.items():
        ids = [i["id"] for i in items if i["name"] == name]
        if len(ids) < count:
            raise SystemExit(f"expected {count} x {name}; the source file has changed")
        keep.update(ids[:count])
    return keep


def only_objects(filename, text, keep):
    """Drop every placed object that is not in keep from a project file."""
    def kept(pattern):
        return lambda m: m.group(0) if re.search(pattern, m.group(0)).group(1) in keep else ""
    if filename == "3D/3dmodel.model":
        return re.sub(r"[ \t]*<item [^>]*/>[ \t]*\r?\n", kept(r'objectid="(\d+)"'), text)
    if filename == "Metadata/model_settings.config":
        text = re.sub(r"[ \t]*<object id=.*?</object>[ \t]*\r?\n", kept(r'<object id="(\d+)"'), text, flags=re.S)
        text = re.sub(r"[ \t]*<model_instance>.*?</model_instance>[ \t]*\r?\n", kept(r'"object_id" value="(\d+)"'), text, flags=re.S)
        return re.sub(r"[ \t]*<assemble_item [^>]*/>[ \t]*\r?\n", kept(r'object_id="(\d+)"'), text)
    return text


def write(z, path, replaced, keep=None):
    path.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as out:
        for info in z.infolist():
            data = replaced[info.filename].encode() if info.filename in replaced else z.read(info.filename)
            if keep is not None:
                if re.match(r"Metadata/(plate|top|pick)_.*\.(png|json)$", info.filename):
                    continue   # previews and slice data of the full plates
                if info.filename in ("3D/3dmodel.model", "Metadata/model_settings.config"):
                    data = only_objects(info.filename, data.decode(), keep).encode()
            out.writestr(info.filename, data)
    print(f"wrote {path.relative_to(HERE.parent)}")


def main():
    with zipfile.ZipFile(SRC) as z:
        items = read_project(z)
        sleeves = [i for i in items if i["name"] == SLEEVE]
        bars = [i for i in items if i["name"] == BAR]
        if len(sleeves) != 2 or not bars:
            raise SystemExit(f"expected 2 x {SLEEVE} and {BAR}; the source file has changed")
        replaced = {}
        for s in sleeves:
            eased, r = ease_sleeve(z, s, bars[0])
            replaced[s["path"]] = mesh_xml(z.read(s["path"]).decode(), eased)
            print(f"sleeve {r['id']}: slot was {r['slot_before'][0]:.2f} x {r['slot_before'][1]:.2f} mm, "
                  f"bar overlap {r['clash_before']:.3f} -> {r['clash_after']:.3f} mm2, "
                  f"smallest gap now {r['gap_after']:.3f} mm, "
                  f"volume {r['volume'][0]:.1f} -> {r['volume'][1]:.1f} mm3")
        write(z, OUT, replaced)
        write(z, TEST_OUT, replaced, keep=arm_test_ids(items))


if __name__ == "__main__":
    main()
