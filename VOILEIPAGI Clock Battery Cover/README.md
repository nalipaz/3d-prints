# VOILEIPAGI Clock Battery Cover

Replacement battery cover for the VOILEIPAGI digital travel alarm clock, a small square LCD clock with indoor temperature and humidity that runs on 3 AAA batteries. The cover has "PRC REG. NO. 201830524492.3" molded into it. Modeled from caliper measurements and photos of the cover from a second clock of the same kind. Prints inside face down with no supports.

MakerWorld: https://makerworld.com/en/models/3828519-battery-cover-for-voileipagi-363-alarm-clock

## The clock

From its Amazon listing:

| | |
| --- | --- |
| Brand and manufacturer | VOILEIPAGI |
| Model number | 363 |
| Manufacturer part number | 361 |
| ASIN | B0C5XBT57B |
| Listed as | Digital Travel Alarm Clocks Desk Clock with Indoor Temperature Humidity |
| Color | Acrylic White |
| Size | 4.64 x 4.64 in (118 x 118 mm), square |
| Screen | LCD, 3.93 in |
| Weight | 6.7 oz |
| Batteries | 3 AAA |

## Status

A first print came out 1 mm short in both length and width next to the original, and its clip was a square block where the original has a wedge. The sizes below include those corrections. The corrected version was printed and fits the clock (2026-12-15).

## Files

- `cad/cover.scad` the model, written for OpenSCAD and for MakerWorld's Parametric Model Maker
- `out/battery-cover.3mf` Bambu Studio project with the cover (A1, 0.20 mm, PETG settings)
- `out/battery-cover.stl` the same cover as a bare mesh
- `out/previews/` renders: `cover-outside.png`, and `clip-side.png`, the clip seen from the side
- `pictures/` photos of the clock, the original cover and the printed one, and the two MakerWorld covers cut from them
- `makerworld-listing.md` the text of the MakerWorld listing
- `cad/build_3mf.py` rebuilds the `.3mf` and `.stl` from the `.scad` (needs OpenSCAD)
- `cad/project_settings.config` the print settings the build puts in the `.3mf`

## Shape

A thin plate, 55 x 37.1 mm and 1 mm thick, with a raised panel on the outside face that brings the thickness to 2 mm. The panel runs the full width of the plate. A 9.2 mm wide tab on one short end goes into a slot in the clock; the outer 2 mm of the tab carries the clip, a triangular wedge on the outside face that starts 0.4 mm thick at the tip of the tab, almost a point as on the original, and rises to 1.4 mm toward the plate, ending in a straight drop 1 mm short of it. The inside face of the tab is flat and level with the plate. The thin strip on the other short end slides under the edge of the opening. The engraved arrow points the way the cover slides to open, away from the tab.

## Sizes

Measured with calipers on the original, in mm, then corrected against a first print:

| What | Original | Model |
| --- | --- | --- |
| Plate and tab together | 57.98, later 57.2 | 58.0 |
| Plate length without the tab | 55 (4 + 46 + 5) | 55.0 |
| Plate width | 1 more than the first print's 36.1 | 37.1 |
| Raised panel, along the length | 46 | 46.0 |
| Raised panel, across the width | full width, no lips | 37.1 |
| Thin lip at the tab end | 4 | 4.0 |
| Thin strip at the far end | 5, measured twice | 5.0 |
| Lip and tab together | 7 | 7.0 |
| Tab length | 3 (7 less 4) | 3.0 |
| Tab width | 9.2 | 9.2 |
| Clip wedge at the tip of the tab, length | 2 | 2.0 |
| Clip wedge, thickness at its high edge | 1.4 | 1.4 |
| Clip wedge, thickness at the tip | almost a point | 0.4 |
| Thin plate thickness | 0.95, 0.99 | 1.0 |
| Thickness at the raised panel | 1.93 | 2.0 |

The first print used a 54.0 x 36.1 plate, from readings of 53.98, 54.10 and 36.1. Held against the original it was 1 mm short both ways, so the plate is now 55.0 x 37.1. At 55.0 the lip, panel and strip readings fit exactly (4 + 46 + 5), and plate and tab together come to 58.0, the first caliper reading.

The tab on the first print also looked about 2 mm short. The model keeps the tab at the measured 3 mm, which with the longer plate puts its tip 0.8 mm further out than before; raise `tab_length` if it still falls short.

The thicknesses are rounded to whole 0.2 mm layers. The model takes 0.1 mm off each edge of the plate and each side of the tab so the print drops into the opening; set `fit_clearance` to change that. `clip_high_end` flips the wedge so its high edge is at the tip; a second print showed that was the wrong way round.

## Rebuild

```bash
python3 cad/build_3mf.py
```

License: CC BY-NC-SA 4.0, see [LICENSE.md](../LICENSE.md).
