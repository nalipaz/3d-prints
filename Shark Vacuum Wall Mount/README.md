# Shark Vacuum Wall Mount

A wall mount for the Shark Cordless Pro stick vacuum (UZ565HV5) that holds the charger's plug in a fixed place, so setting the vacuum in the mount pushes the battery's charge port onto the plug. Our own design.

Status: in progress. The mount is modelled to caliper measurements and passes its checks; nothing has been printed yet. Print the plug seat test piece first.

## How it works

One printed part, screwed to the wall with three screws.

- A plate sits on the wall behind the battery.
- At the plate's left end a block holds the charger plug low down, with the barrel pointing right, parallel to the wall.
- Higher up, an arm runs from the block to the right, through the handle opening, in front of the housing the battery slots into. It keeps the battery against the wall.
- A ledge under the battery's rounded bottom-back corner sets the height, so the port lines up with the plug.

The vacuum stays fully assembled with the floor nozzle on the floor, battery back to the wall. To park it, set the battery against the wall about 32 mm to the right of its final place and move it left. The battery goes in between the plate and the arm, and the port in its left end face meets the plug. Pull it to the right to take it out.

The plug pushes into its seat from the battery side, before the vacuum is there. A wall behind it takes the push from the vacuum. A small lip at the mouth of the seat and a narrowing in the cable slot hold it when the vacuum pulls away. The cable leaves through a slot in the bottom of the block.

The dust cup sits directly under and in front of the battery, so below the handle opening the mount stays within 22 mm of the wall.

![The mount](out/previews/mount.png)

## Fitting it to the wall

The screw holes are vertical slots with 3 mm of travel each way. Put the plug in its seat, stand the vacuum where it will live, hold the mount on the battery with the plug in the port and the ledge touching the battery's bottom corner, and mark the slots. Screw it on lightly, park the vacuum a few times, and tighten once the port meets the plug without lifting or dropping.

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
| Battery's back face to the front of the housing it slots into | 45.08 |
| Port centre from the battery's back face | 12.98 |
| Port centre above the battery's bottom edge | 14.39 |
| Battery's bottom edge up to the underside of the handle's neck | 122.79 |
| Height of the opening inside the handle | 48.19 |
| Battery height (tape measure, to a few mm; the mount does not depend on it) | about 166 |

Estimated from photos, not measured, and marked as such in `cad/mount.py`:

| What | Estimate, mm |
|---|---|
| Cable strain relief, diameter | 6 |
| Strain relief's centre from the plug body's rear face | 4.5 |
| Metal barrel's length past the collar | 9.5 |
| Dust cup's rim, in front of the battery's back face | 5 |

The battery's end face is taken as a stadium 25.96 mm thick, twice the port's distance from the back, with the port on its centre line.

From Shark's IZ500 Series owner's guide: the battery slides into the back of the handheld, the charge port is on the battery and works with the battery in the vacuum, and the vacuum will not turn on while the charger is connected.

## Test piece: plug seat

`out/test-fit/plug-seat-test.3mf` is the block around the plug, cut out of the mount: 25 x 18 x 19 mm, about 6 cm3. Print it in PETG as it lies, round opening facing up, no supports.

1. Push the plug into the round opening, cable in the slot, until it stops. It should take a firm push past the lip and then sit without rattling.
2. Pull on the barrel. The plug should stay in at the force it takes to unplug it from the battery, and still come out with a harder pull.
3. Check that the collar at the base of the barrel stands a little proud of the block's face.

![Plug seat test piece](out/previews/plug-seat-test.png)

## Files

- `cad/mount.py` builds the parts with manifold3d and writes `out/`. All sizes are in the `P` dataclass at the top.
- `cad/check.py` checks the mount: the battery clears it along the whole slide, cannot lift straight off the wall when home, rests on the ledge, and is fully guided before the barrel's tip reaches the port; the arm stays inside the handle opening over the whole height adjustment; nothing reaches forward into the dust cup's space; the plug seat holds the plug both ways; every screw can be reached.
- `out/shark-wall-mount.3mf` is the mount, standing on the plug block's outer face as it prints: 123 x 57 mm on the bed, 66 mm tall, about 105 cm3 solid. PETG, no supports.
- `cad/preview.py` renders `out/previews/`.

```
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python cad/mount.py && .venv/bin/python cad/check.py
```

## License

Our own design, under the repo's license (see `LICENSE.md`).
