# Small Bag Scale Holder

A holder that stands on the pan of a milligram scale and holds a small zip bag upright with its mouth open. Tare the scale with the holder and bag on it, then fill the bag with both hands free.

![Render of the holder with the clips on and the riser in place](out/previews/assembled.png)

Made for an AWS Gemini Pro 100 g scale, which has a round 35 mm pan, and for 1.5 x 2, 2 x 2 and 2 x 3 inch zip bags.

## Status

Not printed yet. The clip fit, the height of the strip above the zipper and the mouth opening are first guesses to be checked on a print.

## Where it came from

The way the bag is held follows ["Adjustable Ziplock Bag Holder"](https://makerworld.com/en/models/1278672-adjustable-ziplock-bag-holder) by ProtoNovice on MakerWorld, which is for sandwich and gallon bags: an arm outside each wall of the bag and a clip that pinches the wall to the arm. This model is drawn from scratch in OpenSCAD and shares no geometry with it.

A first version here had no clips. It held the bag by its two side edges in V grooves that leaned in and squeezed the sides together to open the mouth. It was dropped before printing, because the mouth of a bag this small does not open far and the corners can tear when it is forced. That version is in the git history.

## How a bag is held

![Side view: the two posts, a clip on each, and the riser between them](out/previews/side.png)

- The bag stands between two flat posts, one outside the middle of each wall.
- The strip of each wall above the zipper is laid against the top of its post, and a clip is pushed down over both. The clip is 0.2 mm narrower than the post, so its legs spring open and pinch the wall.
- The clip's legs are as long as the strip above the zipper, 5 mm. The zipper rib sits just under the clip, so the wall cannot be pulled down through it.
- The posts are 12 mm apart, and that is how far the mouth is opened. The sides of the bag are free, so the corners are not forced. At 12 mm each corner of a 2 inch bag opens to about 27 degrees, and of a 1.5 inch bag to about 35 degrees.
- The posts are 75 mm high, so a 3 inch bag stands on the floor. For a 2 inch bag the riser, a 25 mm box, lies on the floor between the posts and the bag stands on that.

## How it sits on the scale

A skirt drops over the pan, and a 45 degree cone inside it rests on the edge of the pan and centers the holder. The skirt reaches 2.5 mm below the edge of the pan. The holder is 37.8 mm across, but a 2 inch bag is wider than that, so the scale's clear cover has to come off.

On the scale, the holder and two clips weigh about 7 g, and about 10 g with the riser. The scale takes 100 g.

## Sizes

In mm, at the default settings:

| What | Size |
| --- | --- |
| Holder | 37.8 across, 82.5 high |
| Pan it fits | 35.0 round |
| Inside of the skirt | 35.4 |
| Bag floor above the pan | 5 |
| Between the posts | 12 |
| Posts | 10 wide, 1.6 thick, 75 above the floor |
| Clip | 8 long, 1.4 gap, legs 5 deep and 1.0 thick |
| Riser | 31.8 x 11 x 25 high |

## Tuning

Settings in `cad/bag_holder.scad`:

- `mouth_opening`: the distance between the posts. Raise it for a wider mouth, as far as the bags take without strain.
- `lip_height`: the height of the strip of bag above the zipper. The clip's legs are this long. Measure it on the bags.
- `clip_grip`: how much narrower the clip is than the post. Raise it if the bag slips, lower it if the clip is hard to push on.
- `tall_bag_height`, `short_bag_height`: the heights of the bags. The posts follow the tall one and the riser makes up the difference. Set `short_bag_height` to 0 for no riser.
- `pan_diameter`, `pan_fit`, `skirt_depth`: the fit on the pan. The skirt must not touch the scale under the pan.

## Printing

Print the parts as they lie in the `.3mf`: the holder on its skirt with the posts up, three clips on their side and the riser on end. No supports and no brim. The floor bridges across the inside of the skirt. Two clips are used; the third is a spare.

The settings in the `.3mf` are A1, 0.4 mm nozzle, textured PEI plate, 0.16 mm layers, 3 walls, 15% gyroid infill, PLA. Bambu Studio 2.9.2 slices the plate at 86 minutes and 10.02 g.

## Files

- `cad/bag_holder.scad` the model, written for OpenSCAD and for MakerWorld's Parametric Model Maker
- `cad/build_3mf.py` rebuilds the `.3mf` and `.stl` from the `.scad` (needs OpenSCAD)
- `cad/project_settings.config` the print settings the build puts in the `.3mf`, copied from the LR44 AA Organizer project
- `out/small-bag-scale-holder.3mf` Bambu Studio project with the parts at the default settings
- `out/small-bag-scale-holder.stl` the same parts as a bare mesh
- `out/previews/` renders: `assembled.png`, `side.png`, `plate.png` and `underside.png`

## Rebuild

```bash
python3 cad/build_3mf.py
```

License: CC BY-NC-SA 4.0. See [LICENSE.md](../LICENSE.md).
