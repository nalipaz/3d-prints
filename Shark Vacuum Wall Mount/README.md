# Shark Vacuum Wall Mount

A wall mount for the Shark Cordless Pro stick vacuum (UZ565HV5) that holds the charger's plug in a fixed place, so setting the vacuum in the mount pushes the battery's charge port onto the plug. Our own design.

Status: in progress. The mount is drafted with some sizes estimated from photos; the plug seat test piece is ready to print.

## How it works

One printed part, screwed to the wall with three screws.

- A plate sits on the wall behind the battery.
- At the plate's left end a block holds the charger plug, with the barrel pointing right, parallel to the wall.
- An arm runs from the block to the right, in front of the battery and through the handle opening. It keeps the battery against the wall.
- A trough under the battery's left end lines the port up with the plug.

The vacuum stays fully assembled with the floor nozzle on the floor, battery back to the wall. To park it, set the battery against the wall about 45 mm to the right of its final place and move it left. The battery goes in between the plate and the arm, and the port in its left end face meets the plug. Pull it to the right to take it out.

The plug pushes into its seat from the battery side, before the vacuum is there. A wall behind it takes the push from the vacuum. A small lip at the mouth of the seat and a narrowing in the cable slot hold it when the vacuum pulls away. The cable leaves through a slot in the bottom of the block.

![Draft of the mount](out/previews/mount-draft.png)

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

Not measured yet. The draft uses these estimates, marked in `cad/mount.py`:

| What | Estimate, mm |
|---|---|
| Battery thickness, back face to front face | 26 |
| Battery height | 95 |
| Port centre from the battery's back face | 13 |
| Port centre above the battery's bottom edge | 12 |
| Free space under the battery's left end | 3 |
| Battery's bottom edge up to the underside of the neck | 38 or more |
| Cable strain relief, diameter | 6 |
| Strain relief's centre from the plug body's rear face | 4.5 |

From Shark's IZ500 Series owner's guide: the battery slides into the back of the handheld, the charge port is on the battery and works with the battery in the vacuum, and the vacuum will not turn on while the charger is connected.

## Test piece: plug seat

`out/test-fit/plug-seat-test.3mf` is the block around the plug, cut out of the mount: 19 x 18 x 24 mm, about 5 cm3. Print it in PETG as it lies, slot side on the bed, no supports.

1. Push the plug into the round opening, cable in the slot, until it stops. It should take a firm push past the lip and then sit without rattling.
2. Pull on the barrel. The plug should stay in at the force it takes to unplug it from the battery, and still come out with a harder pull.
3. Check that the collar at the base of the barrel stands a little proud of the block's face.

![Plug seat test piece](out/previews/plug-seat-test.png)

## Files

- `cad/mount.py` builds the parts with manifold3d and writes `out/`. All sizes are in the `P` dataclass at the top.
- `cad/check.py` checks the mount: the battery clears it along the whole slide, cannot lift straight off the wall when home, and is fully guided before the barrel's tip reaches the port; the arm fits inside the handle opening; the plug seat holds the plug both ways; every screw can be reached.
- `out/draft/mount-draft.stl` is the whole mount with the estimated sizes. Do not print it until they are measured.
- `cad/preview.py` renders `out/previews/`.

```
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python cad/mount.py && .venv/bin/python cad/check.py
```

## License

Our own design, under the repo's license (see `LICENSE.md`).
