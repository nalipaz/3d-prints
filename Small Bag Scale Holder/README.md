# Small Bag Scale Holder

A holder that stands on the pan of a milligram scale and holds a small zip bag upright with its mouth open. Tare the scale with the holder and bag on it, then fill the bag with both hands free.

![Render of the holder with the posts pushed down and set close together](out/previews/assembled.png)

Made for an AWS Gemini Pro 100 g scale, which has a round 35 mm pan, and for 1.5 x 2, 2 x 2 and 2 x 3 inch zip bags.

## Status

Printed twice in PETG. The first print had the rails on their sides and they failed. The second, with the rails on their backs, went together, but showed two faults: the posts stood upright and too close together, so the two inner sockets were of little use, and the blades did not stay up when lifted. Both are changed in the current files, which are not printed yet: the posts now lean outward, and the click is deeper and shaped to hold. The hook and the socket fit are still to be checked with a bag.

## Where it came from

The idea of an arm outside each wall of the bag that grips the wall near its top edge follows ["Adjustable Ziplock Bag Holder"](https://makerworld.com/en/models/1278672-adjustable-ziplock-bag-holder) by ProtoNovice on MakerWorld, which is for sandwich and gallon bags. This model is drawn from scratch in OpenSCAD and shares no geometry with it.

Earlier versions were dropped before printing, and all are in the git history:

1. No clips. The bag was held by its two side edges in V grooves that leaned in and squeezed the sides together to open the mouth. The mouth of a bag this small does not open far, and the corners can tear when it is forced.
2. Two fixed posts with loose clips, 12 mm apart and 75 mm high, and a loose box to stand 2 inch bags on. It had one opening and one height.
3. Adjustable posts with loose clips, then with each clip tied to its post by a printed strap. The clips were extra parts to lose or to break off.

## How a bag is held

![Section through the tops of the two posts](out/previews/hook.png)

- The bag stands on the bar across the base, between two posts, one outside the middle of each wall.
- The top of each post is a hook. It turns over the top edge of the bag wall and comes back down inside the bag as a springy finger, 0.8 mm thick.
- A nib at the end of the finger leaves a gap of 0.3 mm to the post. The bag film passes through that gap. One wall's half of the zipper does not.
- The top edge of the wall and its half of the zipper sit in the pocket above the nib. The nib is flat on top, so the wall hangs by its zipper and cannot be pulled down or in toward the middle.
- The nib is sloped underneath. To put a bag in, slide it in from the side with its top edges in the two pockets, or pull the posts up, hold the bag in place and push each post down over a wall until the zipper snaps past the nib. To take it out, slide it out sideways.
- The sides of the bag are free. The mouth is opened only as far as the posts are apart, so the corners are not forced.

The hold does not depend on a clip squeezing the film, so it does not depend on the printer making an exact pinch.

## How it adjusts

![The posts pulled all the way up and moved out one socket](out/previews/extended.png)

- Height: each post is a rail with a blade that slides in it. The blade pulls up out of the rail and clicks into place every 2.5 mm: a springy tongue in the back of the rail has a bump that drops into notches on the blade. The bump stands 0.8 mm into the notches and is steep on its upper side and gentle on its lower side, so the blade pulls up easily and takes a firm push to go down. The notches are a little shallower than the bump, so the tongue always presses on the blade. Pushed down, the inside of the hook is 50 mm above the bar, for a 2 inch bag. Pulled all the way up it is 75 mm, for a 3 inch bag, with 11 mm of blade still in the rail.
- Opening: each rail has a foot that plugs into one of two sockets on its side of the bar. The sockets lean outward by 6 degrees, so the posts spread toward the top, the way a flat bag does when its mouth is open. With the posts pushed down that holds the two walls 14 mm, 19.55 mm (one rail moved out) or 25.1 mm apart at the hooks. Each 2.5 mm a pair of posts is pulled up adds about 0.5 mm, up to 5.2 mm more at full height.

At 14 mm there is about 9 mm between the two fingers. They are 10 mm wide, and the mouth is clear on both sides of them.

## How it sits on the scale

A skirt drops over the pan, and a 45 degree cone inside it rests on the edge of the pan and centers the holder. The skirt reaches 2.5 mm below the edge of the pan. The holder is 37.8 mm across, but a 2 inch bag is wider than that, so the scale's clear cover has to come off.

All five parts go on the scale and weigh about 10.3 g together. The scale takes 100 g.

## Sizes

In mm, at the default settings:

| What | Size |
| --- | --- |
| Base | 37.8 across, 13.5 high |
| Height with the posts down, and up | 64, 89 |
| Pan it fits | 35.0 round |
| Inside of the skirt | 35.4 |
| Top of the bar above the pan | 11 |
| Inside of the hooks above the bar | 50 to 75, in steps of 2.5 |
| Between the bag walls at the hooks, posts down | 14, 19.55 or 25.1 |
| Lean of the posts | 6 degrees outward |
| Rail | 16.4 wide, 4.2 thick, 38 above the bar, foot 10 x 4.2 x 5.8 |
| Blade | 10 wide, 2 thick, 49 long |
| Hook | pocket 1.5 deep and 9 high, nib gap 0.3, finger 0.8 thick |

## Tuning

Settings in `cad/bag_holder.scad`:

- `lip_height`, `zipper_height`: the height of the strip of bag above the zipper, and of the zipper rib. Together they set how far down the nib is. Measure them on the bags.
- `nib_gap`: the gap the film passes through. Lower it if the zipper pulls through, raise it if the gap prints closed.
- `pocket`, `finger`: the room for the zipper above the nib, and the thickness of the finger.
- `short_bag_height`, `post_travel`, `click_step`: the height of the hooks with the posts pushed down, how far the posts pull up, and the distance between clicks.
- `smallest_opening`, `sockets_per_side`: the closest the walls are held, and how many sockets there are.
- `slide_fit`: room around the blade in the rail. Raise it if the blade is hard to move.
- `click_depth`: how far the bump stands into the notches. Raise it if the blade does not stay up.
- `post_lean`: how far the posts lean outward. `smallest_opening` is measured at the hooks, so more lean moves the sockets closer together.
- `socket_fit`: room around the foot of the rail in its socket. Lower it if the posts rock.
- `pan_diameter`, `pan_fit`, `skirt_depth`: the fit on the pan. The skirt must not touch the scale under the pan.

## Printing

Print the parts as they lie in the `.3mf`: the base on its skirt, the two rails on their backs with the channel up, and the two blades on their sides. No supports and no brim. The floor of the base bridges across the inside of the skirt. The channel in each rail is a dovetail, with sides that lean in at 45 degrees over the front corners of the blade, so nothing in it prints in the air. On its side, the hook of the blade prints as an outline on the bed, which is what makes it springy and keeps the nib gap open.

The first test print, in PETG, had the rails on their sides. One wall of the channel and the click tongue then hung in the air and came out as loose strands. The base and the blades printed cleanly.

The settings in the `.3mf` are A1, 0.4 mm nozzle, textured PEI plate, 0.16 mm layers, 3 walls, 15% gyroid infill, SUNLU PETG. The five parts are separate objects, so any of them can be printed alone. Bambu Studio 2.9.2 slices the plate at 55 minutes and 10.25 g.

Put a blade in each rail from the top, hook toward the open side of the rail, and plug the rails into the base with the hooks facing each other.

## Files

- `cad/bag_holder.scad` the model, written for OpenSCAD and for MakerWorld's Parametric Model Maker
- `cad/build_3mf.py` rebuilds the `.3mf` and `.stl` from the `.scad` (needs OpenSCAD)
- `cad/project_settings.config` the print settings the build puts in the `.3mf`, copied from the LR44 AA Organizer project
- `out/small-bag-scale-holder.3mf` Bambu Studio project with the parts at the default settings
- `out/small-bag-scale-holder.stl` the same parts as a bare mesh
- `out/previews/` renders: `assembled.png`, `extended.png`, `side.png`, `hook.png` and `plate.png`

## Rebuild

```bash
python3 cad/build_3mf.py
```

License: CC BY-NC-SA 4.0. See [LICENSE.md](../LICENSE.md).
