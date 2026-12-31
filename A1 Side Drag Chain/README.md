# A1 Side Drag Chain

A drag chain for the cable on the side of a Bambu Lab A1, the one that runs from the base up to the X axis. The model is ["A1 side drag chain, cable chain"](https://makerworld.com/en/models/1069516-a1-side-drag-chain-cable-chain) by Kar Fai on MakerWorld. A mount at the base and a mount at the top hold the two ends of the chain, and each link has a clip-on cover.

The model files are not in this repository. The original is under MakerWorld's Standard Digital File License, which does not allow redistribution, so they are kept in a private repo, linked here as the git submodule `private/`. `out` in this folder is a link into it, and leads nowhere for anyone without access to that repo. Nothing in the model is changed, and only this README is in this repository.

MakerWorld remix page: none. This has not been shared as a remix.

## The plate

The file is not the designer's own print profile. It is ["3 in 1: improved profile, pivot -30°, no-wobble-bottom"](https://makerworld.com/en/models/1069516-a1-side-drag-chain-cable-chain#profileId-2411365) by Rintxy, uploaded under the same model. Its description says it combines three things from other users of the model:

- the print settings of MikeR's profile, for a better surface
- parts changed by PixelFanLabs so that the arm at the base can pivot all the way down, which keeps the top and bottom parts from pressing on each other when the Z axis is at its lowest
- a foot (`Body1`) changed after technokul's model, so that the base sits at the right height and the printer does not rock on it

Everything is on one plate:

| Parts | Count |
|---|---|
| `A1 chain` link and `A1 chain clip` cover | 14 of each |
| `A1 chain +4mm` link and its clip | 1 of each |
| `A1 chain -4mm` link and its clip | 1 of each |
| `Body1`, `Body2` and `New Arm`, the mount at the base | 1 of each |
| `A1 top mount test fit V21`, the mount at the top | 1 |

The designer's parts list calls for 13 links. Add or leave out links to set the slack in the cable, and use the +4 mm or -4 mm link where a whole link is too much.

The designer's installation video: https://youtu.be/O6PP7UpuYjM

## Installing it

Printed in PETG and installed on 2026-12-31. One thing was not in the video: the ferrite core clipped around the cable sat where the chain runs, and the chain does not fit over it. The cable's wrap holds the core in place, so the fix was to cut a slit in the wrap, unclip the core, and clip it back on further down the cable, where it sits under the base mount.

## Print settings

The file is set up for an A1 with a 0.4 mm nozzle:

- process "A1 - 0.2mm Layer, 3 Wall, 20% Cubic, Outer 1st, 250mmps": 0.2 mm layers, 3 walls, 5 top and 3 bottom layers, 20% cubic infill
- supports on, tree (auto)
- brim on auto, with a 3 mm outer brim set on each clip
- textured PEI plate

The model page gives 4.5 hours for this profile. The saved file has PETG, with the filament preset "SUNLU PETG @BBL A1 - Proper Temps": nozzle 250 °C on the first layer and 245 °C after, plate at 80 °C. The first layer speeds are still the process defaults, 50 mm/s and 105 mm/s for infill, not the 30 and 50 mm/s that the other PETG files in this repository use.

## Private files

- `out/A1+side+drag+chain+V2.1.3mf` Rintxy's print profile, downloaded and saved from Bambu Studio 2.9.2 with the PETG filament on 2026-12-30.

To get it again, open the print profile linked above on the model page and download its 3MF ("Download 3MF").

## Credit and license

Design by Kar Fai, under MakerWorld's Standard Digital File License. Print profile by Rintxy, with parts and settings from PixelFanLabs, technokul and MikeR.
