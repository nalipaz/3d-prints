# LED Clock Battery Cover

Replacement battery cover for a small square LED alarm clock with a temperature display and a 3 x AAA compartment. The brand is unknown. The cover has "PRC REG. NO. 201830524492.3" molded into it. Modeled from caliper measurements and photos of the cover from a second clock of the same kind. Prints inside face down with no supports.

Not printed or test-fitted yet.

- `cad/cover.scad` the model, written for OpenSCAD and for MakerWorld's Parametric Model Maker
- `out/battery-cover.3mf` Bambu Studio project with the cover (A1, 0.20 mm, PETG settings)
- `out/battery-cover.stl` the same cover as a bare mesh
- `out/previews/cover-outside.png` render of the outside face
- `cad/build_3mf.py` rebuilds the `.3mf` and `.stl` from the `.scad` (needs OpenSCAD)
- `cad/project_settings.config` the print settings the build puts in the `.3mf`

## Shape

A thin plate, 54 x 36 mm and 1 mm thick, with a raised panel on the outside face that brings the thickness to 2 mm. A 10 mm wide tab on one short end goes into a slot in the clock. The thin strip on the other short end slides under the edge of the opening. The engraved arrow points the way the cover slides to open, away from the tab.

## Sizes

Measured with calipers on the original:

| What | Original | Model |
| --- | --- | --- |
| Plate length without the tab | 53.98, 54.10 | 54.0 |
| Plate width | 35.99 | 36.0 |
| Thin plate thickness | 0.95, 0.99 | 1.0 |
| Thickness at the raised panel | 1.93 | 2.0 |
| Tab width | 10.06 | 10.0 |
| Tab thickness at its thickest | 1.37 | 1.4 |

The thicknesses are rounded to whole 0.2 mm layers. The model takes 0.1 mm off each edge of the plate and each side of the tab so the print drops into the opening; set `fit_clearance` to change that.

Scaled from a photo, so they may be off by a few tenths of a millimeter:

| What | Model |
| --- | --- |
| Tab length | 3.2 |
| Raised tip of the tab, length | 1.5 |
| Thin lip between the tab end and the panel | 3.3 |
| Thin strip at the far end | 7.0 |
| Thin lip on the long edge above the arrow (tab on the left) | 0.3 |
| Thin lip on the other long edge | 1.3 |

A caliper reading of 57.98 mm over the plate and tab was taken with the cover at an angle in the jaws. It would make the tab 4.0 mm long. The photo gives 3.2 mm, and the model uses that.

The tab is modeled 1 mm thick with a raised tip, 1.4 mm thick. This is a reading of the photos and has not been confirmed on the part.

## Rebuild

```bash
python3 cad/build_3mf.py
```

License: CC BY-NC-SA 4.0, see [LICENSE.md](../LICENSE.md).
