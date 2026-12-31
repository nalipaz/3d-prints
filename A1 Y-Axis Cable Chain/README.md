# A1 Y-Axis Cable Chain

A cable chain for the heated bed cable at the back of a Bambu Lab A1. The model is ["Bambu A1 Y-Axis Cable Chain - Bed Cable Chain - Rear Cable Chain - Angled Twist Version"](https://makerworld.com/en/models/1389125-bambu-a1-y-axis-cable-chain-bed-cable-chain-rear-c) by MingtaoYe on MakerWorld. A base clips on at the power socket and holds the chain at the angle the cable already leaves the printer, so the chain needs less room behind the printer than an upright one. A second part fastens the other end under the heated bed.

The model files are not in this repository. The original is under MakerWorld's Standard Digital File License, which does not allow redistribution, so they are kept in a private repo, linked here as the git submodule `private/`. `out` in this folder is a link into it, and leads nowhere for anyone without access to that repo. Nothing in the model is changed, and only this README is in this repository.

MakerWorld remix page: none. This has not been shared as a remix.

## The plate

The file is the designer's newest print profile, ["v1.2.2a Strength optimization, slightly increased the upward tilt angle of the power end base"](https://makerworld.com/en/models/1389125-bambu-a1-y-axis-cable-chain-bed-cable-chain-rear-c#profileId-1798276), from 2025-08-13. Everything is on one plate:

| Parts | Count |
|---|---|
| `dragchain RV3 (9mm)` link and `dragchain clip RV3 (9mm)` cover | 18 of each |
| `dragchain RV3 (9mm) +4mm` link and its clip | 1 of each |
| `dragchain RV3 (9mm) -4mm` link and its clip | 1 of each |
| `Z轴拖链倾斜底座`, the angled base at the power socket | 1 |
| `实体1`, which by its settings is the fastener under the heated bed | 1 |

The links have the same names as the ones in the [A1 Side Drag Chain](../A1%20Side%20Drag%20Chain/).

In this version the designer tilted the base further up, to keep the chain from sagging onto the bed, made the bed fastener thicker with longer ribs, and countersank its screw holes. A base from v1.0 or v1.1 collides with the bed fastener, so the two are printed together from this file.

## Also needed

- M3 hex socket screws for the bed fastener, which take the place of the screws already under the heated bed. The designer gives M3x12 mm. Two people in the comments found 12 mm too short, and one of them used M3x14 mm.

After fitting it, the designer says to move the bed by hand through its whole travel and watch for anything that touches, and then run the printer's calibration.

## Print settings

The file is set up for an A1 with a 0.4 mm nozzle:

- 0.20mm Standard process with 2 walls, 5 top and 3 bottom layers, and 15% gyroid infill
- variable layer height on every part, from 0.08 to 0.28 mm
- `实体1` alone has 65% infill and an outer brim. The description says the infill is 65% overall, but in the file it is set on this one part.
- supports on, tree (auto), with a 30° threshold
- brim on auto, 5 mm wide
- textured PEI plate
- first layer speed 35 mm/s and first layer infill 75 mm/s

The designer's profile is for PETG, and says not to print the bed fastener in PLA. The model page gives 5.8 hours and 81 g. The saved file has the filament preset "SUNLU PETG @BBL A1 - Proper Temps": nozzle 250 °C on the first layer and 245 °C after, plate at 80 °C. The first layer speeds are the profile's own, slower than the process defaults but not the 30 and 50 mm/s that the other PETG files in this repository use.

Sliced on 2026-12-31 with Bambu Studio 2.9.2 as a check: 79.3 g and 5.9 hours, with no warnings.

## Private files

- `out/拓竹A1热床拖链-Y轴拖链-弯曲_v1.2.2a.3mf` the designer's print profile, downloaded and saved from Bambu Studio 2.9.2 with the PETG filament on 2026-12-31.

To get it again, open the print profile linked above on the model page and download its 3MF ("Download 3MF").

## Credit and license

Design by MingtaoYe, under MakerWorld's Standard Digital File License.
