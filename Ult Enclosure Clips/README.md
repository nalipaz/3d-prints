# Ult Enclosure Clips

Clips that pull the two halves of a filament spool enclosure together between its three clamps, where the edges bow and leave a gap. The model is ["Clip for Ultimate Filament Spool Enclosure"](https://makerworld.com/en/models/1901393-clip-for-ultimate-filament-spool-enclosure) by GreenHaro on MakerWorld, made for the ["Ultimate Filament Spool Enclosure - Type 01"](https://makerworld.com/en/models/486153-ultimate-filament-spool-enclosure-type-01). Two clips hook over opposite sides of the enclosure and a band between their hooks pulls them toward each other.

The designer uses rubber bands. Here the clips are used with the TPU bands in [Ult Enclosure TPU Bands](../Ult%20Enclosure%20TPU%20Bands/), which were made for these clips.

The model files are not in this repository. The original is under MakerWorld's Standard Digital File License, which does not allow redistribution, so they are kept in a private repo, linked here as the git submodule `private/`. `out` in this folder is a link into it, and leads nowhere for anyone without access to that repo. Nothing in the model is changed, and only this README is in this repository.

## The two plates

Both plates hold the same C-shaped clip, 89 x 108 mm and 10 mm thick, lying flat. The plates differ in the length of the arm opposite the hook.

| Plate | Part | Clips | Arm opposite the hook |
|---|---|---|---|
| 1 | `enclosure clip V2` | 8 | about 60 mm, ending in a 2 mm thick tongue |
| 2 | `enclosure clip V3` | 4 | about 30 mm, cut off square |

The short clip on plate 2 is for the bottom of an enclosure that sits on a vertical stand, where the long arm does not fit. Without a stand, plate 1 is the only one needed.

## Print settings

The designer's profile is "0.2mm layer, 4 walls, 20% infill" for an A1 with a 0.4 mm nozzle:

- 0.20mm Standard process with 4 walls and 20% gyroid infill
- no supports
- textured PEI plate
- 4.8 hours and 165 g of PLA for both plates, as given on the model page

Every clip is assigned to filament 3, which the file has as eSUN PLA+ at 220 °C. To print in Bambu PLA Basic, assign the clips to filament 1, which is already Bambu PLA Basic, and set its color. The other four filaments in the file are not used and can be deleted.

## Private files

- `out/Ultimate+Enclosure+Clip+V3.3mf` the designer's print profile with both plates, as downloaded on 2026-12-17.

To get it again, download the print profile's 3MF from the model page ("Download 3MF").

## Credit and license

Design by GreenHaro, under MakerWorld's Standard Digital File License.
