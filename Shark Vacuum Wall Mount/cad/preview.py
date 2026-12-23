"""Render out/previews/. Run: .venv/bin/python cad/preview.py"""
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mount import P, plug_clip, plug  # noqa: E402

LIGHT = np.array([0.4, -0.5, 0.75]) / np.linalg.norm([0.4, -0.5, 0.75])


def add(ax, mf, rgb):
    m = mf.to_mesh()
    v, t = np.asarray(m.vert_properties)[:, :3], np.asarray(m.tri_verts)
    tri = v[t]
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    n /= np.linalg.norm(n, axis=1)[:, None] + 1e-12
    shade = 0.45 + 0.55 * np.clip(n @ LIGHT, 0, 1)
    ax.add_collection3d(Poly3DCollection(tri, facecolors=np.outer(shade, rgb), edgecolor="none"))


p = P()
fig = plt.figure(figsize=(11, 5))
for i, (parts, title) in enumerate((([(plug_clip(p), (0.72, 0.74, 0.77))], "Clip as printed (back face on the bed)"),
                                    ([(plug_clip(p), (0.72, 0.74, 0.77)), (plug(p), (0.25, 0.25, 0.27))],
                                     "Plug seated; barrel points at the battery"))):
    ax = fig.add_subplot(1, 2, i + 1, projection="3d")
    for mf, rgb in parts:
        add(ax, mf, np.array(rgb))
    ax.set_xlim(-6, 28); ax.set_ylim(-20, 14); ax.set_zlim(-10, 24)
    ax.set_box_aspect((1, 1, 1)); ax.view_init(32, -55); ax.set_axis_off(); ax.set_title(title, fontsize=10)
out = Path(__file__).resolve().parent.parent / "out" / "previews"
out.mkdir(parents=True, exist_ok=True)
fig.savefig(out / "plug-clip-test.png", dpi=130, bbox_inches="tight")
