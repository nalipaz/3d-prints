# Capsule Filler, size 00, round base

A funnel, pusher and holder for filling size 00 capsules one at a time. The holder is round so it sits on the plate of a small milligram scale.

MakerWorld: https://makerworld.com/en/models/3812763-size-00-capsule-filler-with-round-scale-base

![Funnel seated in the round holder with the pusher resting in it](pictures/Capsule%20Filler%2000-4.jpeg)

Changes from the kit it is based on:

- scaled for size 00 capsules (8.45 mm bore for the 8.18 mm capsule body)
- round 28 mm holder instead of a square block
- steeper funnel (54 degrees) with a thin 1.2 mm cone wall, so the inside prints smooth with the mouth on the bed
- longer pusher to match the taller funnel
- "00" marked on every part

Files:

- `out/CapsuleFiller00-Round.3mf` Bambu Studio project with all three parts (A1, 0.20 mm, PETG)
- `out/Filler.stl`, `out/Stuffer.stl`, `out/Holder_Round_00.stl` the parts on their own
- `cad/capsule_filler_00_round.scad` the model; sizes, funnel angle and labels are parameters at the top
- `cad/build_3mf.py` rebuilds the `.3mf` from the `.scad` (needs OpenSCAD)
- `cad/project_settings.config` the print settings the build puts in the `.3mf`
- `pictures/` photos of the printed parts
- `makerworld-listing.md` title, description and print profile text for MakerWorld
- `cad/original/` the source kit: its Bambu Studio project and the three meshes extracted from it

## Credit and license

This is a remix of ["Size 0 Capsule Filling Kit"](https://makerworld.com/en/models/1904166-size-0-capsule-filling-kit) by EDW_Blambu on MakerWorld, which is a remix of ["Capsule filler for cap sizes #2 and #3"](https://makerworld.com/models/412022-capsule-filler-for-cap-sizes-2-and-3) by sammyb.

Licensed [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), the same as on its MakerWorld page. The originals are [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Non-commercial use only.
