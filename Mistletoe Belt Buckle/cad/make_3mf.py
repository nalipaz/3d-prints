"""Build the Bambu Studio project (3MF) for the swappable-phrase buckle.

Takes the printer, process and filament settings from an existing Bambu Studio project and
replaces the geometry with one plate per printable set:

  1  buckle: blank body, two jaws, two pins
  2  phrase plate (engraved "Merry Christmas")
  3  plain frame          4  candy cane frame     5  holly frame
  6  snowflake frame      7  string lights frame
  8  New Year's phrase plate ("Kiss Me at Midnight")
  9  fireworks frame     10  stars frame

The meshes come from the STL files that cad/buckle.scad and cad/buckle.py export.

Run:  ../Filament Dry Bay/.venv/bin/python cad/make_3mf.py <settings-from.3mf> <output.3mf>
"""
from pathlib import Path
import json
import math
import sys
import uuid
import zipfile

import numpy as np
import trimesh

ROOT = Path(__file__).resolve().parent.parent / "out"
SW = ROOT / "swappable"
BED = 256.0
STRIDE = BED * 1.2            # Bambu Studio's spacing between plates

# filament slots (1-based), as set in FILAMENTS below
GOLD, RED, WHITE, GREEN, BLACK = 1, 2, 3, 4, 5
FILAMENTS = {GOLD: "#EDB826", RED: "#F72323", WHITE: "#FFFFFF", GREEN: "#00AE42", BLACK: "#161616"}
# purge volumes for the added black slot: into black from slots 1-4, and out of black into them
FLUSH_TO_BLACK = [150, 150, 150, 150]
FLUSH_FROM_BLACK = [600, 500, 650, 500]
TOWER = (110, 175)            # wipe tower corner on every plate

# plate name, [object name, (x, y) on the plate, [(stl, part name, filament)]]
JAW = ROOT / "mistletoe-buckle-39mm-3-jaw-print-two.stl"
PIN = ROOT / "mistletoe-buckle-39mm-4-pin-print-two.stl"
PLATES = [
    ("Buckle", [
        ("Buckle body", (98, 128), [(SW / "buckle-39mm-blank-body.stl", "body", GREEN)]),
        ("Jaw 1", (162, 128), [(JAW, "jaw", GREEN)]),
        ("Jaw 2", (186, 128), [(JAW, "jaw", GREEN)]),
        ("Pin 1", (206, 128), [(PIN, "pin", GREEN)]),
        ("Pin 2", (216, 128), [(PIN, "pin", GREEN)]),
    ]),
    ("Phrase plate", [
        ("Phrase plate - Merry Christmas", (128, 128), [
            (SW / "phrase-plate-merry-christmas-1-face.stl", "face", GREEN),
            (SW / "phrase-plate-merry-christmas-2-back-red.stl", "back (text color)", RED)]),
    ]),
    ("Frame - plain", [
        ("Frame - plain", (128, 128), [(SW / "frame-0-plain.stl", "frame", WHITE)]),
    ]),
    ("Frame - candy cane", [
        ("Frame - candy cane", (128, 128), [
            (SW / "frame-1-candy-cane-base.stl", "frame", WHITE),
            (SW / "frame-1-candy-cane-red-stripes.stl", "stripes", RED)]),
    ]),
    ("Frame - holly", [
        ("Frame - holly", (128, 128), [
            (SW / "frame-2-holly-base.stl", "frame", WHITE),
            (SW / "frame-2-holly-red-berries.stl", "berries", RED),
            (SW / "frame-2-holly-green-leaves.stl", "leaves", GREEN)]),
    ]),
    ("Frame - snowflakes", [
        ("Frame - snowflakes", (128, 128), [
            (SW / "frame-3-snowflakes-base.stl", "frame", RED),
            (SW / "frame-3-snowflakes-snow.stl", "snow", WHITE)]),
    ]),
    ("Frame - string lights", [
        ("Frame - string lights", (128, 128), [
            (SW / "frame-4-string-lights-base.stl", "frame", GREEN),
            (SW / "frame-4-string-lights-red-bulbs.stl", "bulbs A", RED),
            (SW / "frame-4-string-lights-gold-bulbs.stl", "bulbs B", GOLD),
            (SW / "frame-4-string-lights-wire.stl", "wire", WHITE)]),
    ]),
    ("New Year's phrase plate", [
        ("Phrase plate - Kiss Me at Midnight", (128, 128), [
            (SW / "phrase-plate-kiss-me-at-midnight-1-face.stl", "face", BLACK),
            (SW / "phrase-plate-kiss-me-at-midnight-2-back-gold.stl", "back (text color)", GOLD)]),
    ]),
    ("New Year's frame - fireworks", [
        ("Frame - fireworks", (128, 128), [
            (SW / "frame-5-fireworks-base.stl", "frame", BLACK),
            (SW / "frame-5-fireworks-gold-bursts.stl", "large bursts", GOLD),
            (SW / "frame-5-fireworks-white-bursts.stl", "small bursts", WHITE)]),
    ]),
    ("New Year's frame - stars", [
        ("Frame - stars", (128, 128), [
            (SW / "frame-6-stars-base.stl", "frame", BLACK),
            (SW / "frame-6-stars-gold-stars.stl", "large stars", GOLD),
            (SW / "frame-6-stars-white-stars.stl", "small stars", WHITE)]),
    ]),
]

NS = ('xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
      'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
      'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p"')


def load(path):
    m = trimesh.load(path)
    m.merge_vertices()
    return np.asarray(m.vertices, dtype=float), np.asarray(m.faces, dtype=int)


def plate_origin(i, n):
    root = math.sqrt(n)
    cols = int(round(root) + 1 if root > round(root) else round(root))
    return (i % cols) * STRIDE, -(i // cols) * STRIDE


def add_filament_slot(project):
    """Grow a four-filament Bambu Studio project to five by copying slot 4's settings."""
    n = len(project["filament_colour"])
    assert n == 4, "expected the four-filament project this script was written for"
    counts = {}
    for i, entry in enumerate(project.get("filament_dev_value_count", [])):
        key, c = entry.split(":")
        c = c.split(",")
        counts[key] = int(c[-1])
        project["filament_dev_value_count"][i] = key + ":" + ",".join(c + [c[-1]])
    m = project["flush_volumes_matrix"]
    rows = [m[r * n:(r + 1) * n] + [str(FLUSH_TO_BLACK[r])] for r in range(n)]
    rows.append([str(v) for v in FLUSH_FROM_BLACK] + ["0"])
    project["flush_volumes_matrix"] = [v for row in rows for v in row]
    project["flush_volumes_vector"] = project["flush_volumes_vector"] + project["flush_volumes_vector"][-2:]
    skip = {"printable_area", "head_wrap_detect_zone", "flush_volumes_matrix", "flush_volumes_vector", "filament_dev_value_count"}
    for key, v in project.items():
        if not isinstance(v, list) or key in skip:
            continue
        if key in counts:
            project[key] = v + v[-counts[key]:]
        elif len(v) == n:
            project[key] = v + v[-1:]
    project["filament_self_index"] = [str(i + 1) for i in range(n + 1)]


def build(settings_from: Path, out: Path):
    src = zipfile.ZipFile(settings_from)
    project = json.loads(src.read("Metadata/project_settings.config"))
    add_filament_slot(project)
    for slot, colour in FILAMENTS.items():
        project["filament_colour"][slot - 1] = colour
    # One wipe tower position per plate. Left to its default the tower sits against the back
    # edge, and the four-colour plate's tower runs off the bed. Every part here stays below
    # y = 160, so a tower starting at y = 175 clears the parts and ends well inside the bed.
    project["wipe_tower_x"] = [str(TOWER[0])] * len(PLATES)
    project["wipe_tower_y"] = [str(TOWER[1])] * len(PLATES)

    next_id = [0]

    def new_id():
        next_id[0] += 1
        return next_id[0]

    files, resources, items, settings, plates_xml, assemble, n_obj = {}, [], [], [], [], [], 0
    for pi, (pname, objects) in enumerate(PLATES):
        ox, oy = plate_origin(pi, len(PLATES))
        instances = []
        for oname, (px, py), parts in objects:
            meshes = [load(stl) for stl, _, _ in parts]
            allv = np.concatenate([v for v, _ in meshes])
            lo, hi = allv.min(axis=0), allv.max(axis=0)
            centre = (lo + hi) / 2
            n_obj += 1
            path = f"/3D/Objects/object_{n_obj}.model"
            mesh_xml, comps, part_xml, faces_total = [], [], [], 0
            for (v, f), (stl, part_name, filament) in zip(meshes, parts):
                mid = new_id()
                vs = "".join('     <vertex x="%.6f" y="%.6f" z="%.6f"/>\n' % tuple(p) for p in v - centre)
                ts = "".join('     <triangle v1="%d" v2="%d" v3="%d"/>\n' % tuple(t) for t in f)
                mesh_xml.append(f'  <object id="{mid}" p:UUID="{uuid.uuid4()}" type="model">\n   <mesh>\n    <vertices>\n{vs}'
                                f'    </vertices>\n    <triangles>\n{ts}    </triangles>\n   </mesh>\n  </object>\n')
                comps.append(f'    <component p:path="{path}" objectid="{mid}" p:UUID="{uuid.uuid4()}" transform="1 0 0 0 1 0 0 0 1 0 0 0"/>\n')
                part_xml.append(
                    f'    <part id="{mid}" subtype="normal_part" uuid="{uuid.uuid4()}">\n'
                    f'      <metadata key="name" value="{part_name}"/>\n'
                    f'      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>\n'
                    f'      <metadata key="source_file" value="{Path(stl).name}"/>\n'
                    f'      <metadata key="source_object_id" value="0"/>\n      <metadata key="source_volume_id" value="0"/>\n'
                    f'      <metadata key="source_offset_x" value="{centre[0]:.6f}"/>\n      <metadata key="source_offset_y" value="{centre[1]:.6f}"/>\n'
                    f'      <metadata key="source_offset_z" value="{centre[2]:.6f}"/>\n'
                    f'      <metadata key="extruder" value="{filament}"/>\n'
                    f'      <mesh_stat face_count="{len(f)}" edges_fixed="0" degenerate_facets="0" facets_removed="0" facets_reversed="0" backwards_edges="0"/>\n'
                    f'    </part>\n')
                faces_total += len(f)
            files[path.lstrip("/")] = (f'<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" {NS}>\n'
                                       f' <metadata name="BambuStudio:3mfVersion">1</metadata>\n <resources>\n{"".join(mesh_xml)} </resources>\n <build/>\n</model>\n')
            oid = new_id()
            resources.append(f'  <object id="{oid}" p:UUID="{uuid.uuid4()}" type="model">\n   <components>\n{"".join(comps)}   </components>\n  </object>\n')
            z = (hi[2] - lo[2]) / 2                      # mesh is centred, so this puts it on the bed
            items.append(f'  <item objectid="{oid}" p:UUID="{uuid.uuid4()}" transform="1 0 0 0 1 0 0 0 1 {ox + px:.6f} {oy + py:.6f} {z:.6f}" printable="1"/>\n')
            settings.append(f'  <object id="{oid}">\n    <metadata key="name" value="{oname}"/>\n'
                            f'    <metadata key="extruder" value="{parts[0][2]}"/>\n    <metadata face_count="{faces_total}"/>\n{"".join(part_xml)}  </object>\n')
            instances.append(f'    <model_instance>\n      <metadata key="object_id" value="{oid}"/>\n      <metadata key="instance_id" value="0"/>\n'
                             f'      <metadata key="identify_id" value="{1000 + oid}"/>\n    </model_instance>\n')
            assemble.append(f'   <assemble_item object_id="{oid}" instance_id="0" transform="1 0 0 0 1 0 0 0 1 {n_obj * 100:.1f} 0 {z:.6f}" offset="0 0 0" />\n')
        plates_xml.append(f'  <plate>\n    <metadata key="plater_id" value="{pi + 1}"/>\n    <metadata key="plater_name" value="{pname}"/>\n'
                          f'    <metadata key="locked" value="false"/>\n{"".join(instances)}  </plate>\n')

    model = (f'<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" {NS}>\n'
             f' <metadata name="Application">BambuStudio-02.09.02.65</metadata>\n <metadata name="BambuStudio:3mfVersion">1</metadata>\n'
             f' <metadata name="Title">Mistletoe Belt Buckle</metadata>\n'
             f' <resources>\n{"".join(resources)} </resources>\n <build p:UUID="{uuid.uuid4()}">\n{"".join(items)} </build>\n</model>\n')
    rels = "".join(f' <Relationship Target="/3D/Objects/object_{k}.model" Id="rel-{k}" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n'
                   for k in range(1, n_obj + 1))
    files["3D/3dmodel.model"] = model
    files["3D/_rels/3dmodel.model.rels"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
                                            f'{rels}</Relationships>\n')
    files["_rels/.rels"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
                            ' <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n</Relationships>\n')
    files["[Content_Types].xml"] = src.read("[Content_Types].xml").decode()
    files["Metadata/model_settings.config"] = (f'<?xml version="1.0" encoding="UTF-8"?>\n<config>\n{"".join(settings)}{"".join(plates_xml)}'
                                               f'  <assemble>\n{"".join(assemble)}  </assemble>\n</config>\n')
    files["Metadata/project_settings.config"] = json.dumps(project, indent=4)
    files["Metadata/slice_info.config"] = src.read("Metadata/slice_info.config").decode()

    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for name, text in files.items():
            z.writestr(name, text)
    print("wrote", out, "plates", len(PLATES), "objects", n_obj, "size %.1f MB" % (out.stat().st_size / 1e6))


if __name__ == "__main__":
    build(Path(sys.argv[1]), Path(sys.argv[2]))
