# Shark Vacuum Wall Mount

A wall mount for the Shark Cordless Pro stick vacuum (UZ565HV5) that holds the charger's plug in a fixed place, so setting the vacuum in the mount pushes the battery's charge port onto the plug. Our own design.

Status: in progress. Only the plug clip test piece exists so far.

## How the vacuum sits

- The vacuum stays fully assembled, with the floor nozzle on the floor.
- The battery's back face is against the wall and the front of the vacuum faces out.
- The charge port is in the battery's left end face, near the lower end of that face. The plug goes in from the left, parallel to the wall, so the vacuum meets it by moving to the left along the wall.

## Measurements

Caliper readings, 2026-12-23:

| What | mm |
|---|---|
| Battery width, left to right | 77.95 |
| Battery plus the plug pushed home | 94.45 |
| Plug reach out of the battery (the difference) | 16.50 |
| Plug's plastic body, diameter | 12.39 |
| Collar at the base of the barrel, diameter | 7.45 |
| Collar length | 1.78 |
| Metal barrel, diameter | 5.49 |
| Inside of the handle grip to the battery's back face | 45.73 |
| Height of the opening inside the handle | 48.19 |

Estimated from photos, not measured: the cable strain relief is about 6 mm across and leaves the plug body about 4.5 mm from its rear face. The test piece checks both.

From Shark's IZ500 Series owner's guide: the battery slides into the back of the handheld, the charge port is on the battery and works with the battery in the vacuum, and the vacuum will not turn on while the charger is connected.

## Test piece: plug clip

`out/test-fit/plug-clip-test.3mf` is a 17 x 17 x 12 mm clip, about 2 cm3 of filament. Print it in PETG as it lies, back face on the bed, no supports.

1. Press the plug into the clip from the open side, with the cable leaving through the slot.
2. Check that the plug snaps in, does not rattle, and can be pulled out again by hand.
3. Push on the barrel's tip and pull on it. The plug should not slide in the clip either way.
4. Plug it into the battery with the vacuum in its place on the wall, the clip's flat back toward the wall. Measure the gap between the clip's back and the wall. The barrel's axis is 9.29 mm above the clip's back, so the gap plus 9.29 mm is the port's distance from the wall.

## Files

- `cad/mount.py` builds the parts with manifold3d and writes `out/`. All sizes are in the `P` dataclass at the top.
- `cad/check.py` checks the clip: the seated plug clears it, the lips grip on the way in, and the snap strain is low enough for arms that bend across the layers.
- `cad/preview.py` renders `out/previews/`.

```
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python cad/mount.py && .venv/bin/python cad/check.py
```

## License

Our own design, under the repo's license (see `LICENSE.md`).
