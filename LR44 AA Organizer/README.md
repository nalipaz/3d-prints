# LR44 AA Organizer

An AA-sized holder for six LR44 / AG13 button cells, with a spring under each cell so the cells click in and stay in. It is the size of an AA battery, so it goes wherever AA batteries are stored.

A remix of ["LR44 / AG13 Button Cell Battery Organizer-AA Sized"](https://makerworld.com/en/models/1095005-lr44-ag13-button-cell-battery-organizer-aa-sized) by j3Dh on MakerWorld (CC BY-NC-SA). The outside shape, the pocket layout and the print orientation are the original's. The model was redrawn in OpenSCAD to add the grip.

Button cells are dangerous to small children if swallowed. Keep the holder out of their reach.

## Status

A first print with 0.52 mm tongues worked: the cells clicked in, but the hold was lighter than wanted (2026-12-15). The tongues are now 0.68 mm thick, which makes the springs about 2.2 times as stiff. That version is not printed yet. It slices in Bambu Studio without errors, and the tongues come out as separate pieces from the first layer.

## Why

A print of the original held the cells loosely: they could slide out of the open sides if the holder was not handled with care. Measured from the original file, each pocket is 11.7 mm between the two rails and 5.3 mm between dividers. An LR44 is at most 11.6 mm across and 5.4 mm high, and most are a little under. The rails are flat, so a cell that is not squeezed between the dividers has nothing holding it.

Making the pockets smaller would not fix that for long. Cells differ by a few tenths of a millimeter between brands, and a rigid pocket that grips one brand jams or cracks on the next.

## How a cell is held

![Cutaway with a cell in the first pocket](out/previews/spring-cutaway.png)

- The rail that lies on the bed has one spring tongue per pocket, cut free by a U-shaped slit. The tongue starts under the divider before its pocket and has a rounded bump near its tip.
- The top rail has a shallow seat, 0.2 mm deep, with the same curve as the cell.
- The bump pushes the cell up into the seat. To go in or out, the cell has to push the tongue down far enough to clear the edges of the seat. Cells go in and come out through either open side, as on the original.

The defaults are set for cells measured with calipers at 11.43 mm across and 5.3 mm high. Such a cell pushes the tongue down 0.23 mm once seated, and 0.2 mm more while it passes the edge of the seat. For the 0.68 mm thick tongue that is a strain of about 1.8% at the root at most, and 1.0% at rest, with a push of about 1.2 N on the seated cell. PLA should take that. PETG will hold its spring longer. The grip range is 11.35 to 11.5 mm; a cell at the 11.6 mm limit still goes in, with a harder push.

## Sizes

In mm, at the default settings:

| What | Original | This model |
| --- | --- | --- |
| Length with the button | 49.95 | 49.95 |
| Diameter | 14.03 | 14.2 |
| Height lying on its flat | 13.87 | 13.8 |
| Flat on the bed, width | 3.0 | 4.7 |
| Gap between dividers | 5.3 | 5.3 |
| Dividers | 2.0 | 2.0 |
| Opening between the rails | 11.7 | 11.7, with the spring bump in it |
| Seat to spring bump, no cell in | none | 11.2 |
| Cells gripped | | 11.35 to 11.5 across |

The gap between dividers is the same 5.3 mm as the original's. The measured cells are also 5.3 mm high and were slightly loose in the printed original, so the gap is left alone: a smaller one may not let them in. The spring keeps a cell from moving along the length. If the cells still shift in a print, lower `pocket_height` by 0.05 at a time.

## Tuning

Settings in `cad/lr44_organizer.scad` that change the grip:

- `cell_diameter_min`, `cell_diameter_max`: the range of cells to hold. Measure a few cells and set these if the grip is too light or too hard.
- `spring_preload`: how far the smallest cell pushes the spring down once seated. Raise it for a firmer hold.
- `seat_depth`: how deep the click is. 0.2 is about one layer at 0.16 mm.
- `tongue_thickness`: 0.68 is four layers at 0.16 mm with a 0.2 mm first layer. Each layer more or less changes the hold a lot: 0.52 gave less than half the push. Use 0.6 or 0.8 for 0.2 mm layers.
- `pocket_height`: the gap between dividers.

## Printing

Print it as it lies in the `.3mf`, on its flat, with no supports. The tongues have to be on the plate. The settings are the ones from the original's print profile: A1, 0.4 mm nozzle, 0.16 mm layers, 3 walls, 15% gyroid infill, PLA.

## Files

- `cad/lr44_organizer.scad` the model, written for OpenSCAD and for MakerWorld's Parametric Model Maker
- `cad/build_3mf.py` rebuilds the `.3mf` and `.stl` from the `.scad` (needs OpenSCAD)
- `cad/project_settings.config` the print settings the build puts in the `.3mf`, taken from the original's print profile
- `cad/original/LR44_Holder.3mf` j3Dh's original, as downloaded from MakerWorld
- `out/lr44-aa-organizer.3mf` Bambu Studio project with the organizer at the default settings
- `out/lr44-aa-organizer.stl` the same organizer as a bare mesh
- `out/previews/` renders: `organizer.png`, `underside.png` with the spring tongues, and `spring-cutaway.png`

## Rebuild

```bash
python3 cad/build_3mf.py
```

License: CC BY-NC-SA 4.0, the same as the original. See [LICENSE.md](../LICENSE.md).
