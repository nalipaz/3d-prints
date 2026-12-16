# LR44 AA Organizer

An AA-sized holder for six LR44 / AG13 button cells that clips each cell in place. It is the size of an AA battery, so it goes wherever AA batteries are stored.

A remix of ["LR44 / AG13 Button Cell Battery Organizer-AA Sized"](https://makerworld.com/en/models/1095005-lr44-ag13-button-cell-battery-organizer-aa-sized) by j3Dh on MakerWorld (CC BY-NC-SA). The AA size and the six-cell layout are the original's. The model was redrawn in OpenSCAD around a clip for each cell.

Button cells are dangerous to small children if swallowed. Keep the holder out of their reach.

## Status

The clip version is not printed yet (2026-12-15). Its grip is calculated, not tested. The default build slices in Bambu Studio without errors, and the walls come out separate from the dividers and from each other.

Two earlier versions were printed and did not hold well enough. They kept the original's shape, open on both sides, and added a spring tongue under each cell that pushed it into a shallow seat:

1. Tongue 0.52 mm thick: the cells clicked in, but the hold was light.
2. Tongue 0.68 mm thick: looser still, the cells wanted to fall out.

A tongue that fits inside one pocket is about 5 mm long. To push with any force over the 0.5 mm it has to move, it bends close to the limit of the plastic, and the likely cause of the second result is that the thicker tongue bent for good the first time a cell went in. That design is in the git history.

## Why

A print of the original held the cells loosely: they could slide out of the open sides if the holder was not handled with care. Measured from the original file, each pocket is 11.7 mm between the two rails and 5.3 mm between dividers. The cells here measure 11.43 mm across and 5.3 mm high. The rails are flat, so a cell that is not squeezed between the dividers has nothing holding it.

## How a cell is held

![A cell clipped into the first pocket, with the end cap cut away](out/previews/clip-cutaway.png)

- Each pocket is a trough with two thin side walls, like a broom clip. The trough is 0.13 mm narrower than the cell, and the walls wrap 12 degrees past the widest point of the cell.
- A cell is pushed in from the open top. The walls spring apart 0.19 mm each to let it past, then close over it. Seated, each wall is still held open about 0.08 mm, so the cell is squeezed from both sides and pressed down onto the floor of the trough.
- Cuts between the pockets and at the end caps let each pocket's walls move on their own. The dividers are discs that stand clear of the walls.
- A slot in the back of each pocket, 5 x 3.6 mm, is for pushing a cell out. The cell has to be lifted about 1.2 mm to come free, so it takes a fingernail, a pen or a key, not a fingertip.

By a beam calculation each wall pushes on a seated cell with about 1.2 N and bends 0.3% at its root, 0.7% while a cell passes. The spring tongues of the earlier versions needed 1.4% to 1.8%.

## Sizes

In mm, at the default settings:

| What | Original | This model |
| --- | --- | --- |
| Length with the button | 49.95 | 49.95 |
| Diameter | 14.03 | 14.2 at the end caps, 13.0 at the walls |
| Gap between dividers | 5.3 | 5.25 |
| Dividers | 2.0 | 2.0 |
| Width a cell sits in | 11.7 | 11.3 |
| Mouth the cell is pushed through | 11.7 | 11.05 |
| Wall thickness | | 0.84 |

The cells are 5.3 mm high and were slightly loose in the 5.3 mm gap of the earlier prints, so the gap is now 5.25 mm. If the cells do not go in between the dividers, raise `pocket_height` to 5.3.

## Tuning

Settings in `cad/lr44_organizer.scad` that change the grip:

- `cell_diameter`: the measured diameter of the cells. Everything else follows from it.
- `squeeze`: how much narrower the trough is than the cell. Raise it for a firmer hold on a seated cell.
- `wrap_angle`: how far the walls wrap past the widest point. Raise it for a harder snap; the cell then has to be lifted further to come out.
- `wall`: thickness of the walls. The push goes up fast with thickness: 1.0 gives nearly twice the force of 0.84.
- `pocket_height`: the gap between dividers.
- `slot_length`, `slot_width`: the push-out slot. A longer slot is easier to push through and makes the holder weaker.

## Printing

Print it as it lies in the `.3mf`, on its flat with the pockets facing up, with no supports. The settings are the ones from the original's print profile: A1, 0.4 mm nozzle, 0.16 mm layers, 3 walls, 15% gyroid infill, PLA. The layer height does not matter to the fit, so 0.20 mm works as well.

## Files

- `cad/lr44_organizer.scad` the model, written for OpenSCAD and for MakerWorld's Parametric Model Maker
- `cad/build_3mf.py` rebuilds the `.3mf` and `.stl` from the `.scad` (needs OpenSCAD)
- `cad/project_settings.config` the print settings the build puts in the `.3mf`, taken from the original's print profile
- `cad/original/LR44_Holder.3mf` j3Dh's original, as downloaded from MakerWorld
- `out/lr44-aa-organizer.3mf` Bambu Studio project with the organizer at the default settings
- `out/lr44-aa-organizer.stl` the same organizer as a bare mesh
- `out/previews/` renders: `organizer.png`, `underside.png` with the push-out slots, and `clip-cutaway.png`

## Rebuild

```bash
python3 cad/build_3mf.py
```

License: CC BY-NC-SA 4.0, the same as the original. See [LICENSE.md](../LICENSE.md).
