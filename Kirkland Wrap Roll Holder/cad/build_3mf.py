#!/usr/bin/env python3
"""Build the printable files in out/ from roll_holder.scad: roll-holder-35mm (.3mf, .stl), the
pair of holders, and rod-stop (.3mf, .stl), the pair of rod stops.

Renders each part with OpenSCAD at the script's default settings and wraps the mesh in a
Bambu Studio project: one plate, the part in the middle of the bed. Print settings
come from project_settings.config next to this script (saved from Bambu Studio: A1,
0.20 mm Standard, Sunlu PETG, textured PEI plate), with the PETG settings in PETG_SETTINGS
written over them: nozzle and plate temperatures and a slower first layer.
Needs `openscad` on the PATH. Standard library only.

    python3 build_3mf.py
"""
import collections
import json
import os
import re
import shutil
import subprocess
import tempfile
import uuid
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
SCAD = os.path.join(HERE, "roll_holder.scad")
PRINT_SETTINGS = os.path.join(HERE, "project_settings.config")
OUT_DIR = os.path.normpath(os.path.join(HERE, "..", "out"))
TITLE = "Parametric Wrap Roll Holder for Any Core and Rod"
# name, OpenSCAD arguments, object name, profile title, profile description
PARTS = [
    ("roll-holder-35mm", [], "Roll holders", "0.2mm layer, 2 walls, PETG, no supports, pair",
     "Two holders at the default size, for a Kirkland roll (35.28 mm core) on a 10 mm rod, flange down on the plate. Standard 0.20 mm settings for the A1 with a "
     "0.4 mm nozzle on a textured PEI plate, 2 walls, 15% infill. No supports are needed. "
     "Use PETG: the spring arms stay squeezed while a roll is on, and PLA relaxes over time."),
    ("rod-stop", ["-D", 'part="stops"'], "Rod stops", "0.2mm layer, 2 walls, PETG, rod stops, pair",
     "Two rod stops at the default size, for the Jonakee dispenser's rod channel (35.82 mm from the rod to the rim, lid notch 9.76 mm, 10.96 mm wide, cut 4.5 mm into the wall) and a 10 mm rod, lying flat on the plate. "
     "They are optional: they keep the rod from rolling forward when the dispenser hangs on a wall. Standard 0.20 mm settings for the A1 with a "
     "0.4 mm nozzle on a textured PEI plate, 2 walls, 15% infill. No supports are needed."),
]
# The repo's PETG settings (see CLAUDE.md), written into every project file this script builds.
PETG_SETTINGS = {
    "nozzle_temperature_initial_layer": ["250"],
    "nozzle_temperature": ["245"],
    "textured_plate_temp_initial_layer": ["80"],
    "textured_plate_temp": ["80"],
    "initial_layer_speed": ["30"],
    "initial_layer_infill_speed": ["50"],
}
# Which of those differ from Bambu's own presets: process settings first, then filament settings.
CHANGED_PROCESS = "initial_layer_infill_speed;initial_layer_speed"
CHANGED_FILAMENT = "textured_plate_temp;textured_plate_temp_initial_layer"
BED_CENTER = (128, 128)
STUDIO = "02.09.02.65"  # Bambu Studio version the settings file was saved from

NS = ('xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
      'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
      'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p"')
CONTENT_TYPES = """<?xml version="1.0" encoding="UTF-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
 <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
 <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>
 <Default Extension="png" ContentType="image/png"/>
 <Default Extension="gcode" ContentType="text/x.gcode"/>
</Types>
"""
RELS = """<?xml version="1.0" encoding="UTF-8"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
 <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>
 <Relationship Target="/Metadata/plate_1.png" Id="rel-2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/thumbnail"/>
</Relationships>
"""
MODEL_RELS = """<?xml version="1.0" encoding="UTF-8"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
 <Relationship Target="/3D/Objects/object_1.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>
</Relationships>
"""
SLICE_INFO = """<?xml version="1.0" encoding="UTF-8"?>
<config>
  <header>
    <header_item key="X-BBL-Client-Type" value="slicer"/>
    <header_item key="X-BBL-Client-Version" value="%s"/>
  </header>
</config>
""" % STUDIO


def openscad(out, *extra):
    subprocess.run(["openscad", "--backend=manifold", *extra, "-o", out, SCAD],
                   check=True, cwd=HERE, capture_output=True)


def print_settings():
    with open(PRINT_SETTINGS) as f:
        cfg = json.load(f)
    for key, value in PETG_SETTINGS.items():
        if key not in cfg:
            raise SystemExit("%s has no setting named %s" % (PRINT_SETTINGS, key))
        cfg[key] = value
    cfg["different_settings_to_system"] = [CHANGED_PROCESS, CHANGED_FILAMENT, ""]
    return json.dumps(cfg, indent=4)


def read_mesh(path):
    with zipfile.ZipFile(path) as z:
        t = z.read("3D/3dmodel.model").decode()
    verts = [tuple(map(float, m)) for m in re.findall(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"', t)]
    tris = [tuple(map(int, m)) for m in re.findall(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"', t)]
    edges = collections.Counter()
    for a, b, c in tris:
        for u, v in ((a, b), (b, c), (c, a)):
            edges[(u, v)] += 1
    bad = sum(1 for (u, v), n in edges.items() if n != 1 or edges.get((v, u)) != 1)
    if bad or not tris:
        raise SystemExit("%s: mesh is not manifold (%d bad edges)" % (path, bad))
    return verts, tris


def build(NAME, ARGS, OBJECT, PROFILE_TITLE, PROFILE_DESCRIPTION):
    os.makedirs(OUT_DIR, exist_ok=True)
    tmp = tempfile.mkdtemp()
    try:
        openscad(os.path.join(OUT_DIR, NAME + ".stl"), *ARGS)
        raw = os.path.join(tmp, "raw.3mf")
        openscad(raw, *ARGS)
        verts, tris = read_mesh(raw)
        lo = [min(c) for c in zip(*verts)]
        hi = [max(c) for c in zip(*verts)]
        centre = [(a + b) / 2 for a, b in zip(lo, hi)]
        size = [b - a for a, b in zip(lo, hi)]

        vs = "".join('     <vertex x="%.6f" y="%.6f" z="%.6f"/>\n' % tuple(p - c for p, c in zip(v, centre)) for v in verts)
        ts = "".join('     <triangle v1="%d" v2="%d" v3="%d"/>\n' % t for t in tris)
        obj = ('<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" %s>\n'
               ' <metadata name="BambuStudio:3mfVersion">1</metadata>\n <resources>\n'
               '  <object id="1" p:UUID="%s" type="model">\n   <mesh>\n    <vertices>\n%s    </vertices>\n'
               '    <triangles>\n%s    </triangles>\n   </mesh>\n  </object>\n </resources>\n <build/>\n</model>\n'
               % (NS, uuid.uuid4(), vs, ts))

        z = size[2] / 2  # the mesh is centred, so this sits it on the bed
        meta = [("Application", "BambuStudio-" + STUDIO), ("BambuStudio:3mfVersion", "1"),
                ("ProfileDescription", PROFILE_DESCRIPTION), ("ProfileTitle", PROFILE_TITLE),
                ("Thumbnail_Middle", "/Metadata/plate_1.png"), ("Thumbnail_Small", "/Metadata/plate_1_small.png"),
                ("Title", TITLE)]
        model = ('<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" %s>\n' % NS
                 + "".join(' <metadata name="%s">%s</metadata>\n' % m for m in meta)
                 + ' <resources>\n  <object id="2" p:UUID="%s" type="model">\n   <components>\n'
                   '    <component p:path="/3D/Objects/object_1.model" objectid="1" p:UUID="%s" transform="1 0 0 0 1 0 0 0 1 0 0 0"/>\n'
                   '   </components>\n  </object>\n </resources>\n' % (uuid.uuid4(), uuid.uuid4())
                 + ' <build p:UUID="%s">\n  <item objectid="2" p:UUID="%s" transform="1 0 0 0 1 0 0 0 1 %g %g %.6f" printable="1"/>\n'
                   ' </build>\n</model>\n' % (uuid.uuid4(), uuid.uuid4(), BED_CENTER[0], BED_CENTER[1], z))

        settings = ('<?xml version="1.0" encoding="UTF-8"?>\n<config>\n  <object id="2">\n'
                    '    <metadata key="name" value="%s"/>\n    <metadata key="extruder" value="1"/>\n'
                    '    <metadata face_count="%d"/>\n'
                    '    <part id="1" subtype="normal_part">\n      <metadata key="name" value="%s"/>\n'
                    '      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>\n'
                    '      <metadata key="source_file" value="%s.stl"/>\n'
                    '      <metadata key="source_object_id" value="0"/>\n      <metadata key="source_volume_id" value="0"/>\n'
                    '      <metadata key="source_offset_x" value="%.6f"/>\n      <metadata key="source_offset_y" value="%.6f"/>\n'
                    '      <metadata key="source_offset_z" value="%.6f"/>\n      <metadata key="extruder" value="1"/>\n'
                    '      <mesh_stat face_count="%d" edges_fixed="0" degenerate_facets="0" facets_removed="0" facets_reversed="0" backwards_edges="0"/>\n'
                    '    </part>\n  </object>\n'
                    '  <plate>\n    <metadata key="plater_id" value="1"/>\n    <metadata key="plater_name" value="%s"/>\n'
                    '    <metadata key="locked" value="false"/>\n'
                    '    <metadata key="thumbnail_file" value="Metadata/plate_1.png"/>\n'
                    '    <model_instance>\n      <metadata key="object_id" value="2"/>\n      <metadata key="instance_id" value="0"/>\n'
                    '      <metadata key="identify_id" value="1002"/>\n    </model_instance>\n  </plate>\n'
                    '  <assemble>\n   <assemble_item object_id="2" instance_id="0" transform="1 0 0 0 1 0 0 0 1 0 0 %.6f" offset="0 0 0" />\n'
                    '  </assemble>\n</config>\n'
                    % (OBJECT, len(tris), OBJECT.lower(), NAME, centre[0], centre[1], centre[2], len(tris), OBJECT, z))

        thumb = os.path.join(tmp, "plate_1.png")
        small = os.path.join(tmp, "plate_1_small.png")
        openscad(thumb, *ARGS, "--render", "--viewall", "--autocenter", "--camera=0,0,0,60,0,30,0", "--imgsize=512,512")
        shutil.copyfile(thumb, small)
        if shutil.which("sips"):
            subprocess.run(["sips", "-z", "128", "128", thumb, "--out", small], check=True, capture_output=True)

        out = os.path.join(OUT_DIR, NAME + ".3mf")
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
            zf.writestr("[Content_Types].xml", CONTENT_TYPES)
            zf.writestr("3D/3dmodel.model", model)
            zf.writestr("3D/Objects/object_1.model", obj)
            zf.writestr("3D/_rels/3dmodel.model.rels", MODEL_RELS)
            zf.writestr("Metadata/model_settings.config", settings)
            zf.write(thumb, "Metadata/plate_1.png")
            zf.write(small, "Metadata/plate_1_small.png")
            zf.writestr("Metadata/project_settings.config", print_settings())
            zf.writestr("Metadata/slice_info.config", SLICE_INFO)
            zf.writestr("_rels/.rels", RELS)
        print("%d faces, %.1f x %.1f x %.1f mm" % (len(tris), *size))
        print("wrote", out)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    for part in PARTS:
        build(*part)


if __name__ == "__main__":
    main()
