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

A thin plate, 54 x 36.1 mm and 1 mm thick, with a raised panel on the outside face that brings the thickness to 2 mm. The panel runs the full width of the plate. A 9.2 mm wide tab on one short end goes into a slot in the clock; the outer 2 mm of the tab is a raised clip. The thin strip on the other short end slides under the edge of the opening. The engraved arrow points the way the cover slides to open, away from the tab.

## Sizes

All measured with calipers on the original, in mm:

| What | Original | Model |
| --- | --- | --- |
| Plate and tab together | 57.2 | 57.2 |
| Plate length without the tab | 53.98, 54.10 | 54.0 |
| Plate width | 36.1 | 36.1 |
| Raised panel, along the length | 46 | 45.5 |
| Raised panel, across the width | full width, no lips | 36.1 |
| Thin lip at the tab end | 4 | 3.5 |
| Thin strip at the far end | 5, measured twice | 5.0 |
| Lip and tab together | 7 | 6.7 |
| Tab length | 3 (7 less 4), 3.2 (57.2 less 54.0) | 3.2 |
| Tab width | 9.2 | 9.2 |
| Raised clip at the tip of the tab, length | 2 | 2.0 |
| Raised clip, thickness | 1.4 | 1.4 |
| Thin plate thickness | 0.95, 0.99 | 1.0 |
| Thickness at the raised panel | 1.93 | 2.0 |

The lip, panel and strip readings add up to 55 mm (4 + 46 + 5), and the plate is 54 mm. The model keeps the plate at 54.0 and the strip at 5.0, and takes 0.5 mm off the lip and 0.5 mm off the panel. The panel is whatever is left between the lip and the strip, so change `lip_tab_end` to move its edge at the tab end.

The thicknesses are rounded to whole 0.2 mm layers. The model takes 0.1 mm off each edge of the plate and each side of the tab so the print drops into the opening; set `fit_clearance` to change that.

An earlier reading of 57.98 over plate and tab and one of 10.06 for the tab width were replaced by 57.2 and 9.2.

## Rebuild

```bash
python3 cad/build_3mf.py
```

License: CC BY-NC-SA 4.0, see [LICENSE.md](../LICENSE.md).
