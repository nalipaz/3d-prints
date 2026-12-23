# Shark Vacuum Wall Mount

A wall mount for the Shark Cordless Pro stick vacuum (UZ565HV5) that holds the charger's plug in a fixed place, so setting the vacuum in the mount pushes the battery's charge port onto the plug. Our own design.

Status: in progress. The plug seat test piece has been printed and fits: the plug slides in, turns and locks, and the cable passes through its slot. With the plug in the battery's port, the test piece's front face measured 31.66 mm from the battery's back face, against 31.80 mm in the model, so the plug's distance from the wall is right to 0.14 mm. The full mount has not been printed.

## How it works

One printed part, a channel that the battery's left end slides into, screwed to the wall with three screws.

- A plate sits on the wall behind the battery.
- At the plate's left end a block holds the charger plug, with the barrel pointing right, parallel to the wall. The block surrounds the plug's body above, below and behind, with a wall behind its rear end, so the plug cannot be bent or knocked out of line.
- A lip returns from the block across the front of the battery's left edge and keeps the battery against the wall. The housing the battery slots onto is narrower than the battery (51.43 against 77.95 mm), which leaves 13 mm of the battery's front free on each side; the lip uses 11.5 mm of it.
- Wedges under the battery's rounded bottom corners set the height, so the port lines up with the plug.

The vacuum stays fully assembled with the floor nozzle on the floor, battery back to the wall. To park it, set the battery against the wall about 14 mm to the right of its final place and move it left until the port in its left end face is on the plug. Pull it to the right to take it out.

The plug's flange is a disc with two flats: 12.4 mm along the cable's direction and 7.4 mm across it. The seat uses it as a quarter-turn lock.

1. With the vacuum away, hold the plug with its cable pointing toward you. The flange is then on its narrow side.
2. Slide it into the block from the front. The body goes into a trough, the groove behind the flange rides on a fork 1.3 mm thick, and the flange passes along a channel 8 mm high in front of the fork.
3. At the end of the slot the channel opens into a round pocket. Turn the cable down a quarter turn; it swings down through a slot in the trough's floor. The flange's long side now stands across the channel, so the plug cannot come back out, and across the fork's slot, so the vacuum's push cannot move it. The body's shoulder behind the fork holds it when the vacuum pulls away.

The slot and channel have parallel sides and a closed top. The cable's weight keeps the plug turned. The lip has a gap 7 mm high at the plug's height for the barrel to pass on its way in. The battery's end stops against the block's face, with the barrel's tip 0.15 mm short of the bottom of the port.

The mount's bottom edge is 0.8 mm above the battery's bottom edge, so it stays above the dust cup's rim.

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
| Plug's plastic body, diameter, and the flange along the cable's direction | 12.39, 12.41 |
| Flange across the cable's direction, between its flats | 7.45, 7.40 |
| Plug body's rear end to the flange's front face | 16.39 |
| Plug body's rear end to the barrel's tip | 27.80 |
| Plug body's rear end to the groove | 12.64 |
| Flange, thickness (our reading of which photo is which) | 2.13 |
| Groove between flange and body, width | 1.78, 1.85 |
| Metal barrel, diameter | 5.49 |
| Metal barrel, length past the flange (27.80 less 16.39) | 11.41 |
| Battery alone, back face to front face, on the bare body | 26.30 |
| Same at the rubber pad on its back near the top edge (above the mount) | 27.33 |
| Battery's back face to the front of the housing it slots onto | 45.08 |
| Width of that housing, battery off | 51.43 |
| Dust cup's rim, in front of the battery's back face | 10.48 |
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
| Neck inside the groove, diameter (no wider than the flange's short side) | 7 |

The plug's lengths do not quite add up (12.64 + 1.85 + 2.13 is 16.62, against 16.39 measured overall), so the groove may be as narrow as 1.62 mm; the fork is 1.3 mm to fit either way.

Two things are assumed: the housing is centred on the battery's width, and the flange's two ends are arcs of the body's diameter, so it can turn inside a round pocket 13.2 mm across. The user reports the corners are very slightly squarer than that and the plastic soft enough to turn anyway. The battery's top edge is about 50 mm above the top of the handle opening and about 90 mm above its bottom (by eye).

From Shark's IZ500 Series owner's guide: the battery slides into the back of the handheld, the charge port is on the battery and works with the battery in the vacuum, and the vacuum will not turn on while the charger is connected.

## Test piece: plug seat

`out/test-fit/plug-seat-test.3mf` is the block around the plug, cut out of the mount: 20 x 25 mm on the bed and 30 mm tall, about 9 cm3. Print it in PETG as it lies, open trough facing up, no supports.

1. Hold the plug with the cable pointing up out of the trough and lower it in, groove onto the thin fork. The body should go into the trough and the flange along its channel without force.
2. At the bottom, turn the cable a quarter turn toward the slotted side. The flange should turn in the round pocket.
3. Try to lift the plug back out without turning it. It should not move.
4. Push and pull on the barrel along its length. The plug should not move more than about half a millimetre.
5. Check that the cable's strain relief passes through the slot. Its size is still an estimate.

Result, 2026-12-23: printed in PETG, the plug fits and locks. Front face to the battery's back with the plug in the port: 31.66 mm measured, 31.80 mm modelled.

![Plug seat test piece](out/previews/plug-seat-test.png)

## Files

- `cad/mount.py` builds the parts with manifold3d and writes `out/`. All sizes are in the `P` dataclass at the top.
- `cad/check.py` checks the mount: the battery clears it along the whole slide, cannot lift straight off the wall when home, rests on the wedges, and is on the height wedge before the barrel's tip reaches the port; the lip stops short of the housing; the mount stays below the handle's neck and above the dust cup's rim; the plug slides into its seat from the front, turns a quarter turn, and is then held in every direction; the surround backs the plug's body; the lip is the only overhang; every screw can be reached.
- `out/shark-wall-mount.3mf` is the mount, lying on its back as it prints, wall side on the bed: 56 x 99 mm on the bed, 36 mm tall, about 84 cm3 solid. It needs supports under the lip only (about 12 x 99 mm, standing on the plate); the plug seat opens upward and needs none. PETG.
- `cad/preview.py` renders `out/previews/`.

```
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python cad/mount.py && .venv/bin/python cad/check.py
```

## License

Our own design, under the repo's license (see `LICENSE.md`).
