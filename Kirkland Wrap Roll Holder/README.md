# Kirkland Wrap Roll Holder

End holders that mount a Kirkland (Costco) cling wrap roll on a 10 mm rod. The Kirkland roll has a wider core than most rolls, 35.28 mm inside. These were made for a Jonakee bamboo wrap dispenser, whose listing gives 28 mm as the largest core it takes and whose own holders are too small to grip the Kirkland core. They grip the 10 mm rod with a split sleeve so they stay put, and hold the core with three curved spring arms. The dispenser is the Jonakee 15 inch model (Amazon ASIN B0F1KCL5MY): a bamboo box 17 x 3.5 x 3.5 inches with a stainless steel rod along its length and a plastic holder at each end of the roll. It was listed as unavailable on Amazon on 2026-12-15; the holders should work in any dispenser that carries the roll on a 10 mm rod, but the Jonakee is the only one tried. Prints flange down with no supports.

- `cad/roll_holder.scad` the model, written for OpenSCAD and for MakerWorld's Parametric Model Maker
- `out/roll-holder-35mm.3mf` Bambu Studio project with a pair of holders (A1, 0.20 mm, PETG)
- `out/roll-holder-35mm.stl` the same pair as a bare mesh
- `out/previews/` renders, and `how-it-works.png`, a drawing of the roll and holders in the box
- `pictures/` photos of the printed holders in the dispenser, and the two MakerWorld covers cut from one of them
- `cad/how-it-works.svg` the source of that drawing. To make the picture, open it in Chrome at 1664 x 1248 and take a screenshot.
- `makerworld-listing.md` the text for the MakerWorld listing
- `cad/build_3mf.py` rebuilds the `.3mf` and `.stl` from the `.scad` (needs OpenSCAD)
- `cad/project_settings.config` the print settings the build puts in the `.3mf`

![A printed holder on the rod, pushed into the end of the roll](pictures/cover-4x3.jpeg)

## How it works

![The roll on the rod in the box, with one end enlarged](out/previews/how-it-works.png)

The arms are spirals in the flat plane, so each layer runs the full length of an arm and the arm bends without splitting along layer lines. Relaxed, the tips sit on a 37.88 mm circle; the core squeezes each one in by 1.3 mm. The top 5 mm of the arms taper so the core slides on.

Inside the hub a split sleeve grips the rod. The hole at the flange end is 10.3 mm, a sliding fit on the 10 mm rod. The sleeve narrows to 9.4 mm at its top, 12 mm further in, so its four fingers spring open by 0.3 mm each when the rod goes through. Push the rod in from the flange side. `out/previews/section.png` shows the sleeve in a cutaway.

Print it in PETG. The arms stay squeezed for as long as a roll is on, and PLA relaxes under a steady load.

## Measurements

Taken from the Jonakee holder with calipers:

| What | Stock | Model |
|---|---|---|
| Flange diameter | 44.87 | 44.87 |
| Overall length | 28.36 | 28.36 |
| Rod hole | 10.38 | 10.3, closing to 9.4 at the grip fingers |
| Key slot width | 5.17 | left out |
| Across both key slots | 15.70 | left out |
| Hub inside diameter, beyond the keyed ring | 17.53 | 17.6 |
| Hub outside diameter | 19.93 | 20.4 |
| Across the stock spring fingers | 27.70 | not used |

The rod is 10 mm. The stock holder's two key slots are left out because a round rod has nothing to fit them; set `key_width` to bring them back. The ring the rod passes through at the flange end is 3 mm thick, which is a guess: its thickness on the stock part was not measured.

## Parameters

- **Core diameter**. The inside of the cardboard core.
- **Squeeze**, 1.3 mm by default. Raise it if the roll slips, lower it if the roll is hard to push on.
- Arm count, thickness and height.
- **Rod diameter** and **rod grip**, 0.6 mm by default. Raise the grip if the holder slides on the rod, lower it if the rod is hard to push through.
- Grip finger length, hole clearance, key slots, ring thickness and hub inside diameter.
- Flange diameter and thickness, overall length, number of copies, color.

Printed in PETG with a squeeze of 1 mm: the holders gripped the rod and held the roll, with the roll a little looser than wanted. The default squeeze is now 1.3 mm, and that setting has not been printed yet.

## Rebuild

```bash
python3 cad/build_3mf.py
```

License: CC BY-NC-SA 4.0, see [LICENSE.md](../LICENSE.md).
