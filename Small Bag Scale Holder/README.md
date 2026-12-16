# Small Bag Scale Holder

A holder that stands on the pan of a milligram scale and holds a small zip bag upright with its mouth open. Tare the scale with the holder and bag on it, then fill the bag with both hands free.

![Render of the holder with the posts pushed down and set close together](out/previews/assembled.png)

Made for an AWS Gemini Pro 100 g scale, which has a round 35 mm pan, and for 1.5 x 2, 2 x 2 and 2 x 3 inch zip bags.

## Status

Not printed yet. The sliding fit of the blades, the click, the socket fit, the clip fit and the height of the strip above the zipper are first guesses to be checked on a print.

## Where it came from

The way the bag is held follows ["Adjustable Ziplock Bag Holder"](https://makerworld.com/en/models/1278672-adjustable-ziplock-bag-holder) by ProtoNovice on MakerWorld, which is for sandwich and gallon bags: an arm outside each wall of the bag and a clip that pinches the wall to the arm. This model is drawn from scratch in OpenSCAD and shares no geometry with it.

Two earlier versions were dropped before printing, and both are in the git history:

1. No clips. The bag was held by its two side edges in V grooves that leaned in and squeezed the sides together to open the mouth. The mouth of a bag this small does not open far, and the corners can tear when it is forced.
2. Two fixed posts with clips, 12 mm apart and 75 mm high, and a loose box to stand 2 inch bags on. It had one opening and one height.

## How a bag is held

![The posts pulled all the way up and moved out one socket](out/previews/extended.png)

- The bag stands on the bar across the base, between two posts, one outside the middle of each wall.
- The strip of each wall above the zipper is laid against the top of its post, and a clip is pushed down over both. The clip is 0.2 mm narrower than the blade, so its legs spring open and pinch the wall.
- The clip's legs are as long as the strip above the zipper, 5 mm. The zipper rib sits just under the clip, so the wall cannot be pulled down through it.
- Each clip is tied to its blade by a strap 22 mm long, 2.5 mm wide and 0.32 mm thick, printed in one piece with both, so the clips stay with the holder.
- The sides of the bag are free. The mouth is opened only as far as the posts are apart, so the corners are not forced.

## How it adjusts

![Side view with the posts pulled up](out/previews/side.png)

- Height: each post is a rail with a blade in a dovetail groove. The blade pulls up out of the rail and clicks into place every 2.5 mm: a springy tongue in the back of the rail has a bump that drops into notches on the blade. Pushed down, the top of the post is 50 mm above the bar, for a 2 inch bag. Pulled all the way up it is 75 mm, for a 3 inch bag, with 13 mm of blade still in the rail.
- Opening: each rail has a foot that plugs into one of three sockets on its side of the bar. With both rails in the same socket the posts are 8, 16.7 or 25.4 mm apart. Moving one rail only gives 12.35 and 21.05 mm, with the bag 2 mm off center.

Start a bag at 8 mm and move out only as far as the bag opens without strain.

## How it sits on the scale

A skirt drops over the pan, and a 45 degree cone inside it rests on the edge of the pan and centers the holder. The skirt reaches 2.5 mm below the edge of the pan. The holder is 37.8 mm across, but a 2 inch bag is wider than that, so the scale's clear cover has to come off.

On the scale, the base, two posts and two clips weigh about 9.5 g. The scale takes 100 g.

## Sizes

In mm, at the default settings:

| What | Size |
| --- | --- |
| Base | 37.8 across, 13.5 high |
| Height with the posts down, and up | 63.5, 88.5 |
| Pan it fits | 35.0 round |
| Inside of the skirt | 35.4 |
| Top of the bar above the pan | 11 |
| Top of the posts above the bar | 50 to 75, in steps of 2.5 |
| Between the posts | 8, 12.35, 16.7, 21.05 or 25.4 |
| Rail | 13 wide, 3 thick, 40 above the bar, foot 10 x 3 x 5.8 |
| Blade | 10 wide, 1.6 thick, 48 long |
| Clip | 8 long, 1.4 gap, legs 5 deep and 1.0 thick |

## Tuning

Settings in `cad/bag_holder.scad`:

- `short_bag_height`, `post_travel`, `click_step`: the height of the posts pushed down, how far they pull up, and the distance between clicks.
- `smallest_opening`, `sockets_per_side`: the closest the posts stand, and how many sockets there are.
- `slide_fit`: room around the blade in the rail. Raise it if the blade is hard to move.
- `click_depth`: how far the bump stands into the notches. Raise it if the blade does not stay up.
- `socket_fit`: room around the foot of the rail in its socket. Lower it if the posts rock.
- `lip_height`: the height of the strip of bag above the zipper. The clip's legs are this long. Measure it on the bags.
- `strap_length`, `strap_thickness`: the strap between a clip and its blade. `spare_clips` adds loose clips to the plate.
- `clip_grip`: how much narrower the clip is than the blade. Raise it if the bag slips, lower it if the clip is hard to push on.
- `pan_diameter`, `pan_fit`, `skirt_depth`: the fit on the pan. The skirt must not touch the scale under the pan.

## Printing

Print the parts as they lie in the `.3mf`: the base on its skirt, the two rails on their backs with the groove up, and the two blades on their wide face, each with its clip standing beside it at the end of its strap. No supports and no brim. The floor of the base bridges across the inside of the skirt. The strap is two layers thick at 0.16 mm; PETG will take more bending than PLA before it breaks.

The settings in the `.3mf` are A1, 0.4 mm nozzle, textured PEI plate, 0.16 mm layers, 3 walls, 15% gyroid infill, PLA. Bambu Studio 2.9.2 slices the plate at 45 minutes and 9.52 g.

Put a blade in each rail from the top, narrow face toward the open side of the groove and notches toward the back, and plug the rails into the base with the grooves facing each other.

## Files

- `cad/bag_holder.scad` the model, written for OpenSCAD and for MakerWorld's Parametric Model Maker
- `cad/build_3mf.py` rebuilds the `.3mf` and `.stl` from the `.scad` (needs OpenSCAD)
- `cad/project_settings.config` the print settings the build puts in the `.3mf`, copied from the LR44 AA Organizer project
- `out/small-bag-scale-holder.3mf` Bambu Studio project with the parts at the default settings
- `out/small-bag-scale-holder.stl` the same parts as a bare mesh
- `out/previews/` renders: `assembled.png`, `extended.png`, `side.png` and `plate.png`

## Rebuild

```bash
python3 cad/build_3mf.py
```

License: CC BY-NC-SA 4.0. See [LICENSE.md](../LICENSE.md).
