#!/usr/bin/env python3
"""Build out/small-bag-scale-holder.3mf and out/small-bag-scale-holder.stl from bag_holder.scad.

Renders the parts with OpenSCAD at the script's default settings and wraps the mesh in a
Bambu Studio project: one plate with the base standing on its skirt and the two rails and two
blades lying down, as five separate objects in the middle of the bed, so any of them can be
printed alone. Print settings come from project_settings.config next to this script, saved from
Bambu Studio (A1, 0.16 mm High Quality, 3 walls, 15% gyroid infill, SUNLU PETG, textured PEI
plate).
Needs `openscad` on the PATH. Standard library only.

    python3 build_3mf.py
"""
import collections
import os
import re
import shutil
import subprocess
import tempfile
import uuid
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
SCAD = os.path.join(HERE, "bag_holder.scad")
PRINT_SETTINGS = os.path.join(HERE, "project_settings.config")
OUT_DIR = os.path.normpath(os.path.join(HERE, "..", "out"))
NAME = "small-bag-scale-holder"
TITLE = "Small Zip Bag Holder for a Milligram Scale"
PROFILE_TITLE = "0.16mm layer, 3 walls, 15% infill, no supports"
PROFILE_DESCRIPTION = ("Base, two rails and two blades on one plate as five objects, as modeled. Do not turn them. "
                       "0.16 mm High Quality settings for the A1 with a 0.4 mm nozzle on a textured PEI "
                       "plate, 3 walls, 15% gyroid infill, no brim. No supports are needed. Settings are for PETG.")
BED_CENTER = (128, 128)
PARTS = [("base", "Base"), ("rail1", "Rail 1"), ("rail2", "Rail 2"), ("blade1", "Blade 1"), ("blade2", "Blade 2")]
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


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    tmp = tempfile.mkdtemp()
    try:
        openscad(os.path.join(OUT_DIR, NAME + ".stl"), "--export-format=binstl")
        meshes = []
        for key, label in PARTS:
            raw = os.path.join(tmp, key + ".3mf")
            openscad(raw, "-D", 'part="%s"' % key)
            verts, tris = read_mesh(raw)
            lo = [min(c) for c in zip(*verts)]
            hi = [max(c) for c in zip(*verts)]
            meshes.append((label, verts, tris, lo, hi))
        plo = [min(m[3][k] for m in meshes) for k in range(3)]
        phi = [max(m[4][k] for m in meshes) for k in range(3)]
        pc = [(a + b) / 2 for a, b in zip(plo, phi)]
        size = [b - a for a, b in zip(plo, phi)]
        n_tris = sum(len(m[2]) for m in meshes)

        objs, resources, items, settings_objs, instances, assemble = [], [], [], [], [], []
        for n, (label, verts, tris, lo, hi) in enumerate(meshes, 1):
            centre = [(a + b) / 2 for a, b in zip(lo, hi)]
            oid = len(meshes) + n  # id of the object in the main model; n is its mesh in object_1.model
            # each mesh is centred on itself and placed where it lies on the plate
            pos = (BED_CENTER[0] + centre[0] - pc[0], BED_CENTER[1] + centre[1] - pc[1], (hi[2] - lo[2]) / 2)
            vs = "".join('     <vertex x="%.6f" y="%.6f" z="%.6f"/>\n' % tuple(p - c for p, c in zip(v, centre)) for v in verts)
            ts = "".join('     <triangle v1="%d" v2="%d" v3="%d"/>\n' % t for t in tris)
            objs.append('  <object id="%d" p:UUID="%s" type="model">\n   <mesh>\n    <vertices>\n%s    </vertices>\n'
                        '    <triangles>\n%s    </triangles>\n   </mesh>\n  </object>\n' % (n, uuid.uuid4(), vs, ts))
            resources.append('  <object id="%d" p:UUID="%s" type="model">\n   <components>\n'
                             '    <component p:path="/3D/Objects/object_1.model" objectid="%d" p:UUID="%s" transform="1 0 0 0 1 0 0 0 1 0 0 0"/>\n'
                             '   </components>\n  </object>\n' % (oid, uuid.uuid4(), n, uuid.uuid4()))
            items.append('  <item objectid="%d" p:UUID="%s" transform="1 0 0 0 1 0 0 0 1 %.6f %.6f %.6f" printable="1"/>\n'
                         % (oid, uuid.uuid4(), *pos))
            settings_objs.append(
                '  <object id="%d">\n    <metadata key="name" value="%s"/>\n    <metadata key="extruder" value="1"/>\n'
                '    <metadata face_count="%d"/>\n'
                '    <part id="%d" subtype="normal_part">\n      <metadata key="name" value="%s"/>\n'
                '      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>\n'
                '      <metadata key="source_file" value="%s.stl"/>\n'
                '      <metadata key="source_object_id" value="0"/>\n      <metadata key="source_volume_id" value="0"/>\n'
                '      <metadata key="source_offset_x" value="%.6f"/>\n      <metadata key="source_offset_y" value="%.6f"/>\n'
                '      <metadata key="source_offset_z" value="%.6f"/>\n      <metadata key="extruder" value="1"/>\n'
                '      <mesh_stat face_count="%d" edges_fixed="0" degenerate_facets="0" facets_removed="0" facets_reversed="0" backwards_edges="0"/>\n'
                '    </part>\n  </object>\n'
                % (oid, label, len(tris), n, label, NAME, centre[0], centre[1], centre[2], len(tris)))
            instances.append('    <model_instance>\n      <metadata key="object_id" value="%d"/>\n      <metadata key="instance_id" value="0"/>\n'
                             '      <metadata key="identify_id" value="%d"/>\n    </model_instance>\n' % (oid, 1000 + oid))
            assemble.append('   <assemble_item object_id="%d" instance_id="0" transform="1 0 0 0 1 0 0 0 1 %.6f %.6f %.6f" offset="0 0 0" />\n'
                            % (oid, *pos))

        obj = ('<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" %s>\n'
               ' <metadata name="BambuStudio:3mfVersion">1</metadata>\n <resources>\n%s </resources>\n <build/>\n</model>\n'
               % (NS, "".join(objs)))
        meta = [("Application", "BambuStudio-" + STUDIO), ("BambuStudio:3mfVersion", "1"),
                ("ProfileDescription", PROFILE_DESCRIPTION), ("ProfileTitle", PROFILE_TITLE),
                ("Thumbnail_Middle", "/Metadata/plate_1.png"), ("Thumbnail_Small", "/Metadata/plate_1_small.png"),
                ("Title", TITLE)]
        model = ('<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" %s>\n' % NS
                 + "".join(' <metadata name="%s">%s</metadata>\n' % m for m in meta)
                 + ' <resources>\n' + "".join(resources) + ' </resources>\n'
                 + ' <build p:UUID="%s">\n' % uuid.uuid4() + "".join(items) + ' </build>\n</model>\n')
        settings = ('<?xml version="1.0" encoding="UTF-8"?>\n<config>\n' + "".join(settings_objs)
                    + '  <plate>\n    <metadata key="plater_id" value="1"/>\n    <metadata key="plater_name" value="Holder"/>\n'
                      '    <metadata key="locked" value="false"/>\n'
                      '    <metadata key="thumbnail_file" value="Metadata/plate_1.png"/>\n'
                    + "".join(instances) + '  </plate>\n  <assemble>\n' + "".join(assemble) + '  </assemble>\n</config>\n')

        thumb = os.path.join(tmp, "plate_1.png")
        small = os.path.join(tmp, "plate_1_small.png")
        openscad(thumb, "--render", "--viewall", "--autocenter", "--camera=0,0,0,60,0,30,0", "--imgsize=512,512")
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
            zf.write(PRINT_SETTINGS, "Metadata/project_settings.config")
            zf.writestr("Metadata/slice_info.config", SLICE_INFO)
            zf.writestr("_rels/.rels", RELS)
        print("%d objects, %d faces, %.1f x %.1f x %.1f mm" % (len(meshes), n_tris, *size))
        print("wrote", out)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
