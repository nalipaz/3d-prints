#!/usr/bin/env python3
"""Build the printable files in out/ from roll_holder.scad: roll-holder-35mm.3mf, a Bambu Studio
project with the pair of holders and the pair of rod stops on one plate as two objects, and
an STL of each (roll-holder-35mm.stl, rod-stop.stl).

Renders each part with OpenSCAD at the script's default settings and lays the two out as the
script does: holders behind, stops in front. Print settings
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
NAME = "roll-holder-35mm"
PROFILE_TITLE = "0.2mm layer, 2 walls, PETG, no supports"
PROFILE_DESCRIPTION = (
    "Two holders at the default size, for a Kirkland roll (35.28 mm core) on a 10 mm rod, flange down, and two "
    "rod stops for the Jonakee dispenser's rod channel (35.82 mm from the rod to the rim, lid notch 9.76 mm, "
    "10.96 mm wide, cut 4.5 mm into the wall), lying flat. The stops keep the rod from rolling forward when the "
    "dispenser hangs on a wall. They are a separate object: delete it in the slicer if you do not need them. Standard 0.20 mm settings for the A1 with a "
    "0.4 mm nozzle on a textured PEI plate, 2 walls, 15% infill. No supports are needed. "
    "Use PETG: the spring arms stay squeezed while a roll is on, and PLA relaxes over time.")
# object name, the script's "part" value, STL name. Each is its own object on the one plate.
OBJECTS = [
    ("Roll holders", "holders", "roll-holder-35mm"),
    ("Rod stops", "stops", "rod-stop"),
]
ROW_GAP = 6  # mm between the two rows, as in the script's own layout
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
HEAD = ('<?xml version="1.0" encoding="UTF-8"?>\n'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n')
REL_MODEL = "http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"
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


def build():
    os.makedirs(OUT_DIR, exist_ok=True)
    tmp = tempfile.mkdtemp()
    files, resources, items, settings, instances, assemble = {}, [], [], [], [], []
    try:
        meshes = []
        for n, (object_name, part, stl) in enumerate(OBJECTS, start=1):
            args = ["-D", 'part="%s"' % part]
            openscad(os.path.join(OUT_DIR, stl + ".stl"), *args)
            raw = os.path.join(tmp, "raw%d.3mf" % n)
            openscad(raw, *args)
            verts, tris = read_mesh(raw)
            lo = [min(c) for c in zip(*verts)]
            hi = [max(c) for c in zip(*verts)]
            meshes.append((verts, tris, [(a + b) / 2 for a, b in zip(lo, hi)], [b - a for a, b in zip(lo, hi)]))
        depth = sum(m[3][1] for m in meshes) + ROW_GAP * (len(meshes) - 1)
        back = BED_CENTER[1] + depth / 2
        for n, ((object_name, part, stl), (verts, tris, centre, size)) in enumerate(zip(OBJECTS, meshes), start=1):
            mid, oid = 2 * n - 1, 2 * n
            path = "/3D/Objects/object_%d.model" % n

            vs = "".join('     <vertex x="%.6f" y="%.6f" z="%.6f"/>\n' % tuple(p - c for p, c in zip(v, centre)) for v in verts)
            ts = "".join('     <triangle v1="%d" v2="%d" v3="%d"/>\n' % t for t in tris)
            files[path.lstrip("/")] = (
                '<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" %s>\n'
                ' <metadata name="BambuStudio:3mfVersion">1</metadata>\n <resources>\n'
                '  <object id="%d" p:UUID="%s" type="model">\n   <mesh>\n    <vertices>\n%s    </vertices>\n'
                '    <triangles>\n%s    </triangles>\n   </mesh>\n  </object>\n </resources>\n <build/>\n</model>\n'
                % (NS, mid, uuid.uuid4(), vs, ts))

            x, y, z = BED_CENTER[0], back - size[1] / 2, size[2] / 2  # the mesh is centred, so z sits it on the bed
            back -= size[1] + ROW_GAP
            resources.append('  <object id="%d" p:UUID="%s" type="model">\n   <components>\n'
                             '    <component p:path="%s" objectid="%d" p:UUID="%s" transform="1 0 0 0 1 0 0 0 1 0 0 0"/>\n'
                             '   </components>\n  </object>\n' % (oid, uuid.uuid4(), path, mid, uuid.uuid4()))
            items.append('  <item objectid="%d" p:UUID="%s" transform="1 0 0 0 1 0 0 0 1 %.6f %.6f %.6f" printable="1"/>\n'
                         % (oid, uuid.uuid4(), x, y, z))
            settings.append(
                '  <object id="%d">\n'
                '    <metadata key="name" value="%s"/>\n    <metadata key="extruder" value="1"/>\n'
                '    <metadata face_count="%d"/>\n'
                '    <part id="%d" subtype="normal_part">\n      <metadata key="name" value="%s"/>\n'
                '      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>\n'
                '      <metadata key="source_file" value="%s.stl"/>\n'
                '      <metadata key="source_object_id" value="0"/>\n      <metadata key="source_volume_id" value="0"/>\n'
                '      <metadata key="source_offset_x" value="%.6f"/>\n      <metadata key="source_offset_y" value="%.6f"/>\n'
                '      <metadata key="source_offset_z" value="%.6f"/>\n      <metadata key="extruder" value="1"/>\n'
                '      <mesh_stat face_count="%d" edges_fixed="0" degenerate_facets="0" facets_removed="0" facets_reversed="0" backwards_edges="0"/>\n'
                '    </part>\n  </object>\n'
                % (oid, object_name, len(tris), mid, object_name.lower(), stl, centre[0], centre[1], centre[2], len(tris)))
            instances.append(
                '    <model_instance>\n      <metadata key="object_id" value="%d"/>\n      <metadata key="instance_id" value="0"/>\n'
                '      <metadata key="identify_id" value="%d"/>\n    </model_instance>\n' % (oid, 1000 + oid))
            assemble.append('   <assemble_item object_id="%d" instance_id="0" transform="1 0 0 0 1 0 0 0 1 %.1f 0 %.6f" offset="0 0 0" />\n'
                            % (oid, (n - 1) * 120, z))

            print("%s: %d faces, %.1f x %.1f x %.1f mm" % (object_name, len(tris), *size))

        thumb = os.path.join(tmp, "plate_1.png")
        small = os.path.join(tmp, "plate_1_small.png")
        openscad(thumb, "--render", "--viewall", "--autocenter", "--camera=0,0,0,60,0,30,0", "--imgsize=512,512")
        shutil.copyfile(thumb, small)
        if shutil.which("sips"):
            subprocess.run(["sips", "-z", "128", "128", thumb, "--out", small], check=True, capture_output=True)
        thumbs = [(thumb, "Metadata/plate_1.png"), (small, "Metadata/plate_1_small.png")]
        plates_xml = [
            '  <plate>\n    <metadata key="plater_id" value="1"/>\n    <metadata key="plater_name" value="Roll holders and rod stops"/>\n'
            '    <metadata key="locked" value="false"/>\n'
            '    <metadata key="thumbnail_file" value="Metadata/plate_1.png"/>\n%s  </plate>\n' % "".join(instances)]

        meta = [("Application", "BambuStudio-" + STUDIO), ("BambuStudio:3mfVersion", "1"),
                ("ProfileDescription", PROFILE_DESCRIPTION), ("ProfileTitle", PROFILE_TITLE),
                ("Thumbnail_Middle", "/Metadata/plate_1.png"), ("Thumbnail_Small", "/Metadata/plate_1_small.png"),
                ("Title", TITLE)]
        files["3D/3dmodel.model"] = (
            '<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" %s>\n' % NS
            + "".join(' <metadata name="%s">%s</metadata>\n' % m for m in meta)
            + ' <resources>\n%s </resources>\n <build p:UUID="%s">\n%s </build>\n</model>\n'
            % ("".join(resources), uuid.uuid4(), "".join(items)))
        files["3D/_rels/3dmodel.model.rels"] = HEAD + "".join(
            ' <Relationship Target="/3D/Objects/object_%d.model" Id="rel-%d" Type="%s"/>\n' % (k, k, REL_MODEL)
            for k in range(1, len(OBJECTS) + 1)) + "</Relationships>\n"
        files["_rels/.rels"] = (
            HEAD + ' <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="%s"/>\n' % REL_MODEL
            + ' <Relationship Target="/Metadata/plate_1.png" Id="rel-2" '
              'Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/thumbnail"/>\n</Relationships>\n')
        files["Metadata/model_settings.config"] = (
            '<?xml version="1.0" encoding="UTF-8"?>\n<config>\n%s%s  <assemble>\n%s  </assemble>\n</config>\n'
            % ("".join(settings), "".join(plates_xml), "".join(assemble)))
        files["[Content_Types].xml"] = CONTENT_TYPES
        files["Metadata/project_settings.config"] = print_settings()
        files["Metadata/slice_info.config"] = SLICE_INFO

        out = os.path.join(OUT_DIR, NAME + ".3mf")
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
            for name, text in files.items():
                zf.writestr(name, text)
            for src, name in thumbs:
                zf.write(src, name)
        print("wrote", out)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    build()
