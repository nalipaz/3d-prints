# Sentinel Action Figure

A fit fix for ["SENTINEL Action Figure - Easy Assembly No Support"](https://makerworld.com/en/models/3385759-sentinel-action-figure-easy-assembly-no-support) by ELANTRA on MakerWorld, printed as a gift.

The model files are not in this repository. The original is under MakerWorld's Standard Digital File License, which does not allow sharing it elsewhere, so they are kept in a private repo, linked here as the git submodule `private/`. `cad/original` and `out` in this folder are links into it, and lead nowhere for anyone without access to that repo. Only the build script and this README are in this repository.

MakerWorld remix page: not shared yet. Add the link here once it is.

## What changes

Only the two elbow sleeves (`MAKA.stl_19` in the project, one per arm). The slot the upper-arm bar slides through is opened up:

| | Bar | Slot | Clearance per side |
|---|---|---|---|
| Original | 9.20 x 5.00 mm | 9.20 x 5.17 mm | 0.00 long side, 0.085 short side |
| Eased | 9.20 x 5.00 mm | 9.43 x 5.35 mm | 0.115 long side, 0.175 short side |

Every other part, both plates and all print settings are copied through as downloaded.

Not printed yet, so the new fit is untested.

## Known problems left alone

- **Wrist armor** (`MAKA.stl_18`): the four prongs are 1.26 mm thick and print standing up, so they snap easily. Printing these two in PETG should help.
- **Shoulder armor** (`MAKA.stl_20`): reported to fall off. How it seats on the arm is not clear from the files or the assembly guide, so it is unchanged until one arm has been printed and checked.

## Build

Download the print profile's 3MF from the model page ("Download 3MF"), save it as `cad/original/MAKA.3mf`, then:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python cad/build.py
```

This writes two files:

- `out/sentinel-eased-sleeves.3mf`: the whole figure.
- `out/sentinel-arm-test.3mf`: one arm only, to check the fit before printing the figure. Plate 1 has the skeleton parts (PETG): one upper-arm bar, forearm bone, elbow clip and hand. Plate 2 has the armor (PLA): both elbow sleeves, both shoulder armors (the two copies are mirror images) and one wrist armor.

The copies of both files kept in the private repo were saved again from Bambu Studio 2.9.2 on 2026-12-14 and 2026-12-15, so they are not the script's raw output. Running `build.py` writes over them.

The assembly guide PDF is inside the downloaded 3MF, under `Auxiliaries/Assembly Guide/`.

## Credit and license

Design by ELANTRA, under MakerWorld's Standard Digital File License. The build script in `cad/` is my own and falls under this repository's license.
