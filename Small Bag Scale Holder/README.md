# Small Bag Scale Holder

A holder that stands on the pan of a milligram scale and holds a small zip bag upright with its mouth open. Tare the scale with the holder and bag on it, then fill the bag with both hands free.

![Render of the holder](out/previews/holder.png)

Made for an AWS Gemini Pro 100 g scale, which has a round 35 mm pan, and for 1.5 x 2, 2 x 2 and 2 x 3 inch zip bags.

## Status

Not printed yet. The bag widths, the pan fit and the amount of squeeze are first guesses to be checked on a print.

## How a bag is held

- Each bag width has a pair of posts with a V groove facing the middle. The bag is pushed down between them with its two side edges in the grooves, until the bottom seam rests on the floor.
- At the floor the grooves are 1 mm further apart than the bag is wide, so the bottom seam lies flat.
- The posts lean in. At the top the grooves are 82% of the bag width apart, which pushes the sides of the bag toward each other and makes the mouth open into an eye shape. For a 2 inch bag that is an opening of about 42 x 25 mm by geometry. Nothing sits inside the bag.
- The two pairs of posts are at right angles. The long pair takes 2 inch wide bags (2 x 2 and 2 x 3), the short pair takes 1.5 inch wide bags.
- The posts are 46 mm high, so they reach nearly to the zipper of a 2 inch high bag. A 2 x 3 bag stands about 30 mm above them.

## How it sits on the scale

![Underside, showing the skirt and the seat](out/previews/underside.png)

A skirt drops over the pan, and a 45 degree cone inside it rests on the edge of the pan and centers the holder. The skirt reaches 2.5 mm below the edge of the pan. The wide pair of posts overhangs the pan, 56 mm across, so the scale's clear cover has to come off.

The holder weighs about 6 g, which leaves about 94 g of the scale's 100 g.

## Sizes

In mm, at the default settings:

| What | Size |
| --- | --- |
| Overall | 56.3 x 43.3 x 53.5 high |
| Pan it fits | 35.0 round |
| Inside of the skirt | 35.4 |
| Bag floor above the pan | 5 |
| Wide bag | 51 across; grooves 52 apart at the floor, 41.8 at the top |
| Narrow bag | 38 across; grooves 39 apart at the floor, 31.2 at the top |
| Post height | 46 |
| Walls | 1.2 |

## Tuning

Settings in `cad/bag_holder.scad`:

- `bag_a_width`, `bag_b_width`: the width of each bag, measured flat across the outside. Set `bag_b_width` to 0 for one pair of posts only.
- `squeeze`: the gap between the grooves at the top, as a share of the bag width. Lower it to open the mouth wider.
- `post_height`: raise it to hold a 3 inch high bag nearer its mouth.
- `pan_diameter`, `pan_fit`, `skirt_depth`: the fit on the pan. The skirt must not touch the scale under the pan.
- `floor_height`: how high the bag floor is above the pan. Raise it if the wide posts have to clear something around the pan.

## Printing

Print it as it stands in the `.3mf`, skirt on the bed and posts up, with no supports and no brim. The floor bridges across the inside of the skirt. The settings in the `.3mf` are A1, 0.4 mm nozzle, textured PEI plate, 0.16 mm layers, 3 walls, 15% gyroid infill, PLA. Bambu Studio 2.9.2 slices it at 64 minutes and 6.25 g.

## Files

- `cad/bag_holder.scad` the model, written for OpenSCAD and for MakerWorld's Parametric Model Maker
- `cad/build_3mf.py` rebuilds the `.3mf` and `.stl` from the `.scad` (needs OpenSCAD)
- `cad/project_settings.config` the print settings the build puts in the `.3mf`, copied from the LR44 AA Organizer project
- `out/small-bag-scale-holder.3mf` Bambu Studio project with the holder at the default settings
- `out/small-bag-scale-holder.stl` the same holder as a bare mesh
- `out/previews/` renders: `holder.png`, `underside.png` and `top.png`

## Rebuild

```bash
python3 cad/build_3mf.py
```

License: CC BY-NC-SA 4.0. See [LICENSE.md](../LICENSE.md).
