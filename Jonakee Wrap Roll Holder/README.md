# Jonakee Wrap Roll Holder

Replacement end holders for the Jonakee bamboo wrap dispenser, sized for a Costco (Kirkland) stretch wrap roll. The stock holders are too small to grip that roll's core, which measures 35.28 mm inside. These slide on the same rod and hold the core with three curved spring arms. Prints flange down with no supports.

- `cad/roll_holder.scad` the model, written for OpenSCAD and for MakerWorld's Parametric Model Maker
- `out/roll-holder-35mm.3mf` Bambu Studio project with a pair of holders (A1, 0.20 mm, PETG)
- `out/roll-holder-35mm.stl` the same pair as a bare mesh
- `out/previews/` renders
- `cad/build_3mf.py` rebuilds the `.3mf` and `.stl` from the `.scad` (needs OpenSCAD)
- `cad/project_settings.config` the print settings the build puts in the `.3mf`

## How it works

The arms are spirals in the flat plane, so each layer runs the full length of an arm and the arm bends without splitting along layer lines. Relaxed, the tips sit on a 37.28 mm circle; the core squeezes each one in by 1 mm. The top 5 mm of the arms taper so the core slides on.

Print it in PETG. The arms stay squeezed for as long as a roll is on, and PLA relaxes under a steady load.

## Measurements

Taken from the stock holder with calipers:

| What | Stock | Model |
|---|---|---|
| Flange diameter | 44.87 | 44.87 |
| Overall length | 28.36 | 28.36 |
| Rod hole | 10.38 | 10.6 |
| Key slot width | 5.17 | 5.4 |
| Across both key slots | 15.70 | 15.9 |
| Hub inside diameter, beyond the keyed ring | 17.53 | 17.6 |
| Hub outside diameter | 19.93 | 20.4 |
| Across the stock spring fingers | 27.70 | not used |

The holes are about 0.2 mm over the stock sizes for print clearance. The keyed ring is 3 mm thick, which is a guess: its thickness on the stock part was not measured.

## Parameters

- **Core diameter**. The inside of the cardboard core.
- **Squeeze**, 1 mm by default. Raise it if the roll slips, lower it if the roll is hard to push on.
- Arm count, thickness and height.
- Rod hole, key slots, keyed ring thickness and hub inside diameter, for the fit on the rod.
- Flange diameter and thickness, overall length, number of copies, color.

Not printed yet.

## Rebuild

```bash
python3 cad/build_3mf.py
```

License: CC BY-NC-SA 4.0, see [LICENSE.md](../LICENSE.md).
