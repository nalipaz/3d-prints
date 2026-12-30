# A1 X-Axis Cable Chain

A cable chain for the print head cable of a Bambu Lab A1. The model is ["Bambu Lab A1 X-axis cable chain"](https://makerworld.com/en/models/985154-bambu-lab-a1-x-axis-cable-chain) by Victory on MakerWorld. A rail carries the chain along the X axis, and a bracket holds its end at the print head.

The model files are not in this repository. The original is under MakerWorld's Standard Digital File License, which does not allow redistribution, so they are kept in a private repo, linked here as the git submodule `private/`. `out` in this folder is a link into it, and leads nowhere for anyone without access to that repo. Nothing in the model is changed, and only this README is in this repository.

MakerWorld remix page: none. This has not been shared as a remix.

## The two plates

The file is the designer's first print profile, ["0.16mm layer, 3 walls, 15% infill"](https://makerworld.com/en/models/985154-bambu-lab-a1-x-axis-cable-chain#profileId-2331502), in which the top part snaps into place.

| Plate | Parts |
|---|---|
| 1 | the rail and one shorter bar |
| 2 | the bracket and 25 chain links, 13 of one kind and 12 of the other |

The designer has a second profile with the same name for printers that have a filament holder mounted on top. It is not saved here.

## Also needed

- two M3 screws with 10 mm of thread, to fasten the rail

The designer's assembly video: https://www.youtube.com/watch?v=yY_boLQOyMI

## Print settings

The file is set up for an A1 with a 0.4 mm nozzle:

- 0.16mm High Quality process with 3 walls, 3 top and 3 bottom layers, and 15% gyroid infill
- supports on, normal (manual)
- brim ears, 3 mm wide
- textured PEI plate

The designer's profile is for PLA, and the model page gives 5.4 hours and 99 g for both plates. The saved file has PETG instead, with the filament preset "SUNLU PETG @BBL A1 - Proper Temps": nozzle 250 °C on the first layer and 245 °C after, plate at 80 °C. The first layer speeds are still the process defaults, 50 mm/s and 105 mm/s for infill, not the 30 and 50 mm/s that the other PETG files in this repository use.

## Private files

- `out/Bambu_kette_v24.3mf` the designer's print profile with both plates, downloaded and saved from Bambu Studio 2.9.2 with the PETG filament on 2026-12-30.

To get it again, open the print profile linked above on the model page and download its 3MF ("Download 3MF").

## Credit and license

Design by Victory, under MakerWorld's Standard Digital File License.
