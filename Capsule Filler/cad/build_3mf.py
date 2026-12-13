#!/usr/bin/env python3
"""Build out/CapsuleFiller00-Round.3mf from capsule_filler_00_round.scad.

Renders the three parts with OpenSCAD, then drops their meshes into a copy of the
source Bambu Studio project (original/CapsuleFiller0.3mf). Print settings come from
project_settings.config next to this script (saved from Bambu Studio: A1, 0.20 mm, PETG).
Needs `openscad` on the PATH. Standard library only.

    python3 build_3mf.py
"""
import collections
import os
import re
import shutil
import subprocess
import tempfile
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
SCAD = os.path.join(HERE, "capsule_filler_00_round.scad")
BASE = os.path.join(HERE, "original", "CapsuleFiller0.3mf")
PRINT_SETTINGS = os.path.join(HERE, "project_settings.config")
PROFILE_TITLE = "0.2mm layer, 2 walls, 15% infill, PETG, no supports"
PROFILE_DESCRIPTION = ("All three parts on one plate, oriented as they should print: funnel mouth down, "
                       "pusher handle down, holder upright. Standard 0.20 mm A1 settings, 0.4 mm nozzle, "
                       "textured PEI plate, 2 walls, 15% grid infill. No supports needed. Printed in PETG.")
OUT = os.path.join(HERE, "..", "out", "CapsuleFiller00-Round.3mf")

BASE_SCALE = 1.17  # scale the source project applies to the original meshes
# part -> (mesh file inside the 3mf, object id in the build section, face count in the source project, plate x, plate y)
PARTS = {
    "filler": ("object_2", 2, 38728, 148, 128),
    "stuffer": ("object_3", 4, 17178, 110, 141),
    "holder": ("object_9", 6, 19510, 110, 115),
}


def openscad(part, out, *extra):
    subprocess.run(["openscad", "--backend=manifold", "-D", 'part="%s"' % part, *extra, "-o", out, SCAD],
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
    if bad:
        raise SystemExit("%s: mesh is not manifold (%d bad edges)" % (path, bad))
    return verts, tris


def main():
    s = float(re.search(r"^capsule_scale\s*=\s*([\d.]+)", open(SCAD).read(), re.M).group(1))
    tmp = tempfile.mkdtemp()
    try:
        work = os.path.join(tmp, "3mf")
        with zipfile.ZipFile(BASE) as z:
            z.extractall(work)
        settings_path = os.path.join(work, "Metadata", "model_settings.config")
        settings = open(settings_path).read()
        model_path = os.path.join(work, "3D", "3dmodel.model")
        model = open(model_path).read()

        for part, (obj, build_id, old_faces, px, py) in PARTS.items():
            raw = os.path.join(tmp, part + ".3mf")
            openscad(part + "_raw", raw)
            verts, tris = read_mesh(raw)
            zs = [v[2] for v in verts]
            # meshes stay in the original kit's units; the build transform scales them
            p = os.path.join(work, "3D", "Objects", obj + ".model")
            m = open(p).read()
            a, b = m.index("<vertices>"), m.index("</triangles>")
            body = "<vertices>\n" + "".join('     <vertex x="%.6f" y="%.6f" z="%.6f"/>\n' % v for v in verts)
            body += "    </vertices>\n    <triangles>\n"
            body += "".join('     <triangle v1="%d" v2="%d" v3="%d"/>\n' % t for t in tris) + "    "
            open(p, "w").write(m[:a] + body + m[b:])
            assert settings.count('face_count="%d"' % old_faces) == 2
            settings = settings.replace('face_count="%d"' % old_faces, 'face_count="%d"' % len(tris))
            if part == "holder":   # prints upright
                tf = "%g 0 0 0 %g 0 0 0 %g %g %g %.6f" % (s, s, s, px, py, -min(zs) * s)
            else:                  # funnel and stuffer print flipped, wide end on the bed
                tf = "%g 0 0 0 -%g 0 0 0 -%g %g %g %.6f" % (s, s, s, px, py, max(zs) * s)
            model, n = re.subn(r'(<item objectid="%d" [^>]*transform=")[^"]*' % build_id,
                               lambda mo: mo.group(1) + tf, model)
            assert n == 1
            print("%-8s %6d faces, %.1f x %.1f x %.1f mm" % (
                part, len(tris), *[(max(c) - min(c)) * s for c in zip(*verts)]))

        model, n = re.subn(r'(<metadata name="Title">)[^<]*', r"\1Size 00 Capsule Filling Kit, Round Base", model)
        assert n == 1
        for key, value in (("ProfileTitle", PROFILE_TITLE), ("ProfileDescription", PROFILE_DESCRIPTION)):
            model, n = re.subn(r'(<metadata name="%s">)[^<]*' % key, lambda mo: mo.group(1) + value, model)
            assert n == 1
        open(model_path, "w").write(model)
        shutil.copyfile(PRINT_SETTINGS, os.path.join(work, "Metadata", "project_settings.config"))

        settings = settings.replace('"Holder_OG"', '"Holder_Round_00"')

        def rescale(mo):
            f = lambda g: " ".join("%.9g" % (float(x) * s / BASE_SCALE) for x in g.split())
            return mo.group(1) + f(mo.group(2)) + mo.group(3) + f(mo.group(4)) + '"'
        settings, n = re.subn(r'(instance_id="0" transform=")([^"]*)(" offset=")([^"]*)"', rescale, settings)
        assert n == 3
        open(settings_path, "w").write(settings)

        # plate thumbnail
        thumb = os.path.join(work, "Metadata", "plate_1.png")
        openscad("plate", thumb, "--render", "--camera=0,0,14,55,0,200,240", "--imgsize=512,512")
        if shutil.which("sips"):
            subprocess.run(["sips", "-z", "128", "128", thumb, "--out",
                            os.path.join(work, "Metadata", "plate_1_small.png")], check=True, capture_output=True)

        names = []
        for d, _, files in os.walk(work):
            names += [os.path.relpath(os.path.join(d, f), work) for f in files]
        names.sort(key=lambda n: (n != "[Content_Types].xml", n))
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
            for n in names:
                z.write(os.path.join(work, n), n)
        print("wrote", os.path.normpath(OUT))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
