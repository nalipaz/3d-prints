# Capsule Filler, size 00, round base

A funnel, pusher and holder for filling size 00 capsules one at a time. The holder is round so it sits on the plate of a small milligram scale.

Changes from the kit it is based on:

- scaled for size 00 capsules (8.45 mm bore for the 8.18 mm capsule body)
- round 28 mm holder instead of a square block
- steeper funnel (54 degrees) with a thin 1.2 mm cone wall, so the inside prints smooth with the mouth on the bed
- longer pusher to match the taller funnel
- "00" marked on every part

Files:

- `out/CapsuleFiller00-Round.3mf` Bambu Studio project with all three parts
- `cad/capsule_filler_00_round.scad` the model; sizes, funnel angle and labels are parameters at the top
- `cad/build_3mf.py` rebuilds the `.3mf` from the `.scad` (needs OpenSCAD)
- `makerworld-listing.md` title, description and print profile text for MakerWorld
- `cad/original/` the source kit: its Bambu Studio project and the three meshes extracted from it

## Credit and license

This is a remix of "Size 0 Capsule Filling Kit" by EDW_Blambu on MakerWorld, which is a remix of ["Capsule filler for cap sizes #2 and #3"](https://makerworld.com/models/412022-capsule-filler-for-cap-sizes-2-and-3) by sammyb.

Licensed [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/), the license of the originals. Non-commercial use only.
