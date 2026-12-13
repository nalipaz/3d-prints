# Parametric Funnel

A small funnel that seats in a round opening. You give it the diameter of the opening and it sizes the rest. Guide ribs center the spout and leave an air gap so the opening can vent while you pour. Prints mouth down with no supports.

MakerWorld: https://makerworld.com/en/models/3814014-parametric-vented-funnel-for-any-opening-size

- `cad/funnel.scad` the model, written for OpenSCAD and for MakerWorld's Parametric Model Maker
- `out/funnel-13mm.3mf` Bambu Studio project with the 13 mm funnel (A1, 0.20 mm, PETG)
- `out/funnel-13mm.stl` the same funnel as a bare mesh
- `cad/build_3mf.py` rebuilds the `.3mf` and `.stl` from the `.scad` (needs OpenSCAD)
- `cad/project_settings.config` the print settings the build puts in the `.3mf`
- `pictures/` photos of the printed 13 mm funnel
- `makerworld-listing.md` the text of the MakerWorld listing

## Parameters

- **Opening diameter**, 6 to 60 mm. The spout tapers, so it wedges in openings a little over or under this size.
- **Mouth width**. At 0 it is sized from the opening (35 mm for a 13 mm opening). Set a number to choose your own.
- **Cone angle**, 50 to 75 degrees from flat, 54 by default. The inside of the cone prints as an overhang, and below about 50 degrees it comes out rough. The cone height follows from the angle and the mouth width.
- Spout depth and taper, wall thickness, rib count and size, vent gap, label text and color.

Settings that would not print are pulled back: the wall thins on very small spouts so the bore stays at least 2 mm, the vent gap and ribs shrink to fit, the mouth is always wider than the neck, and the label shrinks to fit the cone. OpenSCAD prints a note in the console when it changes a value.

## Rebuild

```bash
python3 cad/build_3mf.py
```

License: CC BY-NC-SA 4.0, see [LICENSE.md](../LICENSE.md).
