# LR44 AA Organizer

An AA-sized holder for six LR44 / AG13 button cells that clips each cell in place. It is the size of an AA battery, so it goes wherever AA batteries are stored.

![The printed holder with six cells clipped in](pictures/cover-4x3.jpeg)

Button cells are dangerous to small children if swallowed. Keep the holder out of their reach.

MakerWorld: https://makerworld.com/en/models/3835401-lr44-ag13-button-cell-holder-aa-size-clip-in. The listing text is in [makerworld-listing.md](makerworld-listing.md).

## Status

Printed on 2026-12-15 in red PLA on a Bambu Lab A1, at the default settings, and it holds the cells well. Four have been printed and are in use in a battery case.

## Where it came from

Holders for button cells in the shape of a larger battery are a common idea, and there are several on MakerWorld. The one printed first here was ["LR44 / AG13 Button Cell Battery Organizer-AA Sized"](https://makerworld.com/en/models/1095005-lr44-ag13-button-cell-battery-organizer-aa-sized) by j3Dh. It held the cells loosely: its pockets are 11.7 mm between two flat rails, and the cells measure 11.43 mm across, so nothing gripped them.

Two attempts to fix it kept that layout, open on both sides, and added a spring tongue under each cell. Neither held:

1. Tongue 0.52 mm thick: the cells clicked in, but the hold was light.
2. Tongue 0.68 mm thick: looser still, the cells wanted to fall out.

A tongue that fits inside one pocket is about 5 mm long. To push with any force it bends close to the limit of the plastic, and the likely cause of the second result is that the thicker tongue bent for good the first time a cell went in. Those two versions are in the git history.

This model is a different design, drawn from scratch in OpenSCAD. It shares the AA size with j3Dh's model and none of its geometry.

## How a cell is held

![A cell clipped into the first pocket, with the end cap cut away](out/previews/clip-cutaway.png)

- Each pocket is a trough with two thin side walls, like a broom clip. The trough is 0.13 mm narrower than the cell, and the walls wrap 12 degrees past the widest point of the cell.
- A cell is pushed in from the open top. The walls spring apart 0.19 mm each to let it past, then close over it. Seated, each wall is still held open about 0.08 mm, so the cell is squeezed from both sides and pressed down onto the floor of the trough.
- Cuts between the pockets and at the end caps let each pocket's walls move on their own. The dividers are discs that stand clear of the walls.
- A slot in the back of each pocket, 5 x 3.6 mm, is for pushing a cell out. The cell has to be lifted about 1.2 mm to come free, so it takes a fingernail, a pen or a key, not a fingertip.

By a beam calculation each wall pushes on a seated cell with about 1.2 N and bends 0.3% at its root, 0.7% while a cell passes.

## Sizes

In mm, at the default settings:

| What | Size |
| --- | --- |
| Length with the button | 49.95 |
| Diameter | 14.2 at the end caps, 13.0 at the walls |
| Cells it was made for | 11.43 across, 5.3 high |
| Gap between dividers | 5.25 |
| Dividers | 2.0 |
| Width a cell sits in | 11.3 |
| Mouth the cell is pushed through | 11.05 |
| Wall thickness | 0.84 |

The gap between dividers is 0.05 mm less than the height of the cells, so they are held lengthwise too. If your cells do not go in between the dividers, raise `pocket_height` to 5.3.

## Tuning

Settings in `cad/lr44_organizer.scad` that change the grip:

- `cell_diameter`: the measured diameter of the cells. Everything else follows from it.
- `squeeze`: how much narrower the trough is than the cell. Raise it for a firmer hold on a seated cell.
- `wrap_angle`: how far the walls wrap past the widest point. Raise it for a harder snap; the cell then has to be lifted further to come out.
- `wall`: thickness of the walls. The push goes up fast with thickness: 1.0 gives nearly twice the force of 0.84.
- `pocket_height`: the gap between dividers.
- `slot_length`, `slot_width`: the push-out slot. A longer slot is easier to push through and makes the holder weaker.

Only the default settings have been printed.

## Printing

Print it as it lies in the `.3mf`, on its flat with the pockets facing up, with no supports and no brim. The settings are the ones it was printed with: A1, 0.4 mm nozzle, textured PEI plate, 0.16 mm High Quality, 3 walls, 15% gyroid infill, PLA. Bambu Studio 2.9.2 slices it at 29 minutes and 3.42 g.

The fit does not depend on the layer height, so 0.20 mm should work as well. That has not been printed.

## Files

- `cad/lr44_organizer.scad` the model, written for OpenSCAD and for MakerWorld's Parametric Model Maker
- `cad/build_3mf.py` rebuilds the `.3mf` and `.stl` from the `.scad` (needs OpenSCAD)
- `cad/project_settings.config` the print settings the build puts in the `.3mf`, saved from the Bambu Studio project the first one was printed from
- `out/lr44-aa-organizer.3mf` Bambu Studio project with the organizer at the default settings
- `out/lr44-aa-organizer.stl` the same organizer as a bare mesh
- `out/previews/` renders: `organizer.png`, `underside.png` with the push-out slots, and `clip-cutaway.png`
- `pictures/` photos of the print, and the two MakerWorld covers cut from `IMG_2403.jpeg`

## Rebuild

```bash
python3 cad/build_3mf.py
```

License: CC BY-NC-SA 4.0. See [LICENSE.md](../LICENSE.md).
