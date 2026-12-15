#!/usr/bin/env python3
"""Build the print profile for the customizable case: a Bambu Studio project (3MF) of
cad/case.scad at its default settings.

MakerWorld wants a print profile on every listing, customizable ones included. This renders
the lid, the logo inlay and the base with OpenSCAD and puts them on two plates:

  1  Lid (logo inlay in a second color), printed top face down
  2  Base

Printer, process and filament settings are taken from the Vented 2-Plate project, which was
saved from Bambu Studio. Needs OpenSCAD on the PATH and the packages in requirements.txt.

Run from the Parametric folder:  python3 cad/build_3mf.py
"""
from pathlib import Path
import subprocess
import tempfile
import uuid
import zipfile

import numpy as np
import trimesh

ROOT = Path(__file__).resolve().parent.parent
SCAD = ROOT / "cad" / "case.scad"
SETTINGS_FROM = ROOT.parent / "Vented 2-Plate" / "out" / "rpi4-home-assistant-case-vented-2-plate.3mf"
OUT = ROOT / "out" / "rpi4-home-assistant-case-parametric-default.3mf"
STRIDE = 256.0 * 1.2          # Bambu Studio's spacing between plates

WHITE, BLUE = 2, 4            # filament slots in the settings project
# plate name, object name, [(part rendered from case.scad, part name, filament)]
PLATES = [
    ("Lid (blue + white logo)", "Lid", [("lid", "lid", BLUE), ("inlay", "logo", WHITE)]),
    ("Base (white)", "Base", [("base", "base", WHITE)]),
]

NS = ('xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
      'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
      'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p"')


def render(part, tmp):
    stl = Path(tmp) / f"{part}.stl"
    subprocess.run(["openscad", "--backend=manifold", "--export-format", "binstl",
                    "-D", f'check="{part}"', "-o", str(stl), str(SCAD)], check=True, capture_output=True)
    m = trimesh.load(stl)
    m.merge_vertices()
    return np.asarray(m.vertices, dtype=float), np.asarray(m.faces, dtype=int)


def build():
    src = zipfile.ZipFile(SETTINGS_FROM)
    files, resources, items, settings, plates_xml, assemble = {}, [], [], [], [], []
    ids = iter(range(1, 100))
    with tempfile.TemporaryDirectory() as tmp:
        for n, (plate_name, object_name, parts) in enumerate(PLATES, start=1):
            meshes = [render(part, tmp) for part, _, _ in parts]
            allv = np.concatenate([v for v, _ in meshes])
            lo, hi = allv.min(axis=0), allv.max(axis=0)
            centre = (lo + hi) / 2
            path = f"/3D/Objects/object_{n}.model"
            mesh_xml, comps, part_xml, faces_total = [], [], [], 0
            for (v, f), (part, part_name, filament) in zip(meshes, parts):
                mid = next(ids)
                vs = "".join('     <vertex x="%.6f" y="%.6f" z="%.6f"/>\n' % tuple(p) for p in v - centre)
                ts = "".join('     <triangle v1="%d" v2="%d" v3="%d"/>\n' % tuple(t) for t in f)
                mesh_xml.append(f'  <object id="{mid}" p:UUID="{uuid.uuid4()}" type="model">\n   <mesh>\n    <vertices>\n{vs}'
                                f'    </vertices>\n    <triangles>\n{ts}    </triangles>\n   </mesh>\n  </object>\n')
                comps.append(f'    <component p:path="{path}" objectid="{mid}" p:UUID="{uuid.uuid4()}" transform="1 0 0 0 1 0 0 0 1 0 0 0"/>\n')
                part_xml.append(
                    f'    <part id="{mid}" subtype="normal_part" uuid="{uuid.uuid4()}">\n'
                    f'      <metadata key="name" value="{part_name}"/>\n'
                    f'      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>\n'
                    f'      <metadata key="source_file" value="case.scad"/>\n'
                    f'      <metadata key="source_object_id" value="0"/>\n      <metadata key="source_volume_id" value="0"/>\n'
                    f'      <metadata key="source_offset_x" value="{centre[0]:.6f}"/>\n      <metadata key="source_offset_y" value="{centre[1]:.6f}"/>\n'
                    f'      <metadata key="source_offset_z" value="{centre[2]:.6f}"/>\n'
                    f'      <metadata key="extruder" value="{filament}"/>\n'
                    f'      <mesh_stat face_count="{len(f)}" edges_fixed="0" degenerate_facets="0" facets_removed="0" facets_reversed="0" backwards_edges="0"/>\n'
                    f'    </part>\n')
                faces_total += len(f)
            files[path.lstrip("/")] = (f'<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" {NS}>\n'
                                       f' <metadata name="BambuStudio:3mfVersion">1</metadata>\n <resources>\n{"".join(mesh_xml)} </resources>\n <build/>\n</model>\n')
            oid = next(ids)
            x, y, z = (n - 1) * STRIDE + 128, 128, (hi[2] - lo[2]) / 2     # the mesh is centred, so this sets it on the bed
            resources.append(f'  <object id="{oid}" p:UUID="{uuid.uuid4()}" type="model">\n   <components>\n{"".join(comps)}   </components>\n  </object>\n')
            items.append(f'  <item objectid="{oid}" p:UUID="{uuid.uuid4()}" transform="1 0 0 0 1 0 0 0 1 {x:.6f} {y:.6f} {z:.6f}" printable="1"/>\n')
            settings.append(f'  <object id="{oid}">\n    <metadata key="name" value="{object_name}"/>\n'
                            f'    <metadata key="extruder" value="{parts[0][2]}"/>\n    <metadata face_count="{faces_total}"/>\n{"".join(part_xml)}  </object>\n')
            plates_xml.append(f'  <plate>\n    <metadata key="plater_id" value="{n}"/>\n    <metadata key="plater_name" value="{plate_name}"/>\n'
                              f'    <metadata key="locked" value="false"/>\n    <model_instance>\n      <metadata key="object_id" value="{oid}"/>\n'
                              f'      <metadata key="instance_id" value="0"/>\n      <metadata key="identify_id" value="{1000 + oid}"/>\n    </model_instance>\n  </plate>\n')
            assemble.append(f'   <assemble_item object_id="{oid}" instance_id="0" transform="1 0 0 0 1 0 0 0 1 {n * 120:.1f} 0 {z:.6f}" offset="0 0 0" />\n')

    files["3D/3dmodel.model"] = (
        f'<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" {NS}>\n'
        f' <metadata name="Application">BambuStudio-02.09.02.62</metadata>\n <metadata name="BambuStudio:3mfVersion">1</metadata>\n'
        f' <metadata name="Title">HomeAssistant RPi 4 Case, Customizable Remix</metadata>\n'
        f' <resources>\n{"".join(resources)} </resources>\n <build p:UUID="{uuid.uuid4()}">\n{"".join(items)} </build>\n</model>\n')
    rels = "".join(f' <Relationship Target="/3D/Objects/object_{k}.model" Id="rel-{k}" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n'
                   for k in range(1, len(PLATES) + 1))
    head = '<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
    files["3D/_rels/3dmodel.model.rels"] = head + rels + "</Relationships>\n"
    files["_rels/.rels"] = head + ' <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n</Relationships>\n'
    files["Metadata/model_settings.config"] = (f'<?xml version="1.0" encoding="UTF-8"?>\n<config>\n{"".join(settings)}{"".join(plates_xml)}'
                                               f'  <assemble>\n{"".join(assemble)}  </assemble>\n</config>\n')
    for name in ("[Content_Types].xml", "Metadata/project_settings.config", "Metadata/slice_info.config"):
        files[name] = src.read(name).decode()

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        for name, text in files.items():
            z.writestr(name, text)
    print("wrote", OUT, "%.1f MB" % (OUT.stat().st_size / 1e6))


if __name__ == "__main__":
    build()
