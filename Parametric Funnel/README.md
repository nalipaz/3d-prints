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

- **Opening diameter**, 6 to 60 mm. The only number you have to set; everything marked automatic follows it. The spout tapers, so it wedges in openings a little over or under this size.
- **Mouth width**. At 0 it is sized from the opening (35 mm for a 13 mm opening). Set a number to choose your own.
- **Cone angle**, 50 to 75 degrees from flat, 54 by default. The inside of the cone prints as an overhang, and below about 50 degrees it comes out rough. The cone height follows from the angle and the mouth width.
- Rib count and size, vent gap, rim height, label text and size, color.
- **Advanced**, all automatic at 0: spout depth (half the opening plus 3.5 mm, between 6 and 30), tip undersize (keeps the wedge angle of about 2.9 degrees a side), neck extra (0.3 of the spout depth) and wall thickness (1.2 mm, rising to 2 mm on mouths over 60 mm).

The automatic sizes are tuned so a 13 mm opening gives the funnel that was printed and tested. Other sizes have not been printed.

Settings that would not print are pulled back: the wall thins on very small spouts so the bore stays at least 2 mm, the vent gap and ribs shrink to fit, the mouth is always wider than the neck, and the label shrinks to fit the cone. OpenSCAD prints a note in the console when it changes a value.

## Rebuild

```bash
python3 cad/build_3mf.py
```

License: CC BY-NC-SA 4.0, see [LICENSE.md](../LICENSE.md).
