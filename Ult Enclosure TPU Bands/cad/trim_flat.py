#!/usr/bin/env python3
"""Trim the underside of MattT's TPU lid strap so it prints flat on the plate.

As downloaded, the strap's 2 mm round cords sit 0.49 mm above the build plate
and only a 2 x 10 mm strip of the thick end touches it. This cuts CUT mm off
the bottom of every strap in the project, drops them back onto the plate and
removes the per-object support override. Print settings are left untouched.

    python3 cad/trim_flat.py [input.3mf] [output.3mf]

Defaults: cad/original/Lid_strap_1.3mf -> out/lid-strap-flat.3mf
"""
import re
import sys
import zipfile
from pathlib import Path

import manifold3d as m3
import numpy as np

CUT = 0.7  # mm removed from the bottom; leaves the cords a 1.2 mm wide flat

ROOT = Path(__file__).resolve().parent.parent
src = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "cad" / "original" / "Lid_strap_1.3mf"
dst = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "out" / "lid-strap-flat.3mf"

VERTEX = re.compile(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"/>')
TRIANGLE = re.compile(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"([^/]*)/>')

zin = zipfile.ZipFile(src)
changed = {}
old_drop = new_drop = None
old_faces = new_faces = None

for name in zin.namelist():
    if not re.fullmatch(r"3D/Objects/object_\d+\.model", name):
        continue
    xml = zin.read(name).decode()
    verts = np.array([[float(c) for c in v] for v in VERTEX.findall(xml)])
    found = TRIANGLE.findall(xml)
    tris = np.array([[int(c) for c in t[:3]] for t in found], dtype=np.uint32)
    attrs = {t[3] for t in found}  # filament paint, the same on every face
    assert len(attrs) == 1, attrs
    attr = attrs.pop()

    zmin = verts[:, 2].min()
    solid = m3.Manifold(m3.Mesh(vert_properties=verts.astype(np.float32), tri_verts=tris))
    assert solid.status() == m3.Error.NoError, solid.status()
    cut = solid.trim_by_plane((0, 0, 1), zmin + CUT)
    assert cut.status() == m3.Error.NoError and cut.genus() == solid.genus()
    mesh = cut.to_mesh()
    nv = np.array(mesh.vert_properties)[:, :3]
    nt = np.array(mesh.tri_verts)

    bottom = nv[:, 2].min()
    p, q, r = nv[nt[:, 0]], nv[nt[:, 1]], nv[nt[:, 2]]
    flat = (np.abs(p[:, 2] - bottom) < 1e-5) & (np.abs(q[:, 2] - bottom) < 1e-5) & (np.abs(r[:, 2] - bottom) < 1e-5)
    area = np.abs(np.cross(q - p, r - p)[:, 2])[flat].sum() / 2
    print(f"{name}: {len(tris)} -> {len(nt)} faces, {area:.0f} mm2 on the plate, {nv[:, 2].max() - bottom:.2f} mm tall")

    vx = "".join('     <vertex x="%.9g" y="%.9g" z="%.9g"/>\n' % tuple(v) for v in nv)
    tx = "".join('     <triangle v1="%d" v2="%d" v3="%d"%s/>\n' % (*t, attr) for t in nt)
    xml = re.sub(r"<vertices>.*</vertices>", lambda _: "<vertices>\n" + vx + "    </vertices>", xml, flags=re.S)
    xml = re.sub(r"<triangles>.*</triangles>", lambda _: "<triangles>\n" + tx + "    </triangles>", xml, flags=re.S)
    changed[name] = xml

    assert old_faces in (None, len(tris)) and new_faces in (None, len(nt))
    old_drop, new_drop = -float(zmin), -float(bottom)
    old_faces, new_faces = len(tris), len(nt)

assert changed, "no strap meshes found"

# Each strap's Z offset on the plate is the distance from its origin down to its bottom.
ITEM_Z = re.compile(r'(<item [^>]*transform="(?:[-\d.e]+ ){11})([-\d.e]+)(")')
xml = zin.read("3D/3dmodel.model").decode()
assert all(abs(float(m[2]) - old_drop) < 1e-4 for m in ITEM_Z.finditer(xml))
changed["3D/3dmodel.model"] = ITEM_Z.sub(lambda m: f"{m[1]}{new_drop:.8f}{m[3]}", xml)

ASSEMBLE_Z = re.compile(r'(<assemble_item [^>]*instance_id="\d+" transform="(?:[-\d.e]+ ){11})([-\d.e]+)(")')
xml = zin.read("Metadata/model_settings.config").decode()
xml = ASSEMBLE_Z.sub(lambda m: f"{m[1]}{new_drop:.8f}{m[3]}", xml)
xml = xml.replace(f'face_count="{old_faces}"', f'face_count="{new_faces}"')
xml = xml.replace('    <metadata key="enable_support" value="1"/>\n', "")
changed["Metadata/model_settings.config"] = xml

dst.parent.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
    for info in zin.infolist():
        data = changed[info.filename].encode() if info.filename in changed else zin.read(info.filename)
        zout.writestr(info, data, compress_type=info.compress_type)
print(f"wrote {dst}")
