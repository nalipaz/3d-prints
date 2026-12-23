"""Filament dry bay: parametric model.

Bay coordinates (door closed):
  X  width, centred on 0
  Y  depth, 0 = sealing face of the sleeve mouth, +Y goes into the bay
  Z  up, 0 = bay floor

Run:  .venv/bin/python cad/drybay.py
Writes the seal-and-hinge test pieces to out/test-fit/.
"""
from dataclasses import dataclass
from pathlib import Path
import math

import numpy as np
import manifold3d as m3
from manifold3d import Manifold, CrossSection, JoinType

m3.set_circular_segments(72)


@dataclass
class P:
    # ---- spool and bay interior
    spool_d_max: float = 203.0   # largest spool diameter the bay accepts
    inner_w: float = 84.0        # bay interior width
    inner_h: float = 206.0       # bay interior height
    inner_d: float = 210.0       # bay interior depth
    r_in: float = 2.4            # interior corner radius

    # ---- sleeve
    wall: float = 4.0            # side, top and floor wall. Drawn solid and printed hollow: with 2 wall loops and
                                 # sparse infill the slicer makes it two 0.84 mm skins with infill between them,
                                 # which is many times stiffer than the same plastic in one solid wall.
    back: float = 1.6            # back wall (first layers of the print)
    flange: float = 3.85         # how far the mouth flange stands out from the wall (wall + flange = 7.85 sealing face).
                                 # Sized so that bays side by side sit 100 mm apart, which suits IKEA Skadis boards.
    flange_d: float = 5.0        # straight depth of the flange before its 45 degree chamfer
    lug_slope_deg: float = 60.0  # back faces of the hinge lugs and magnet ears, measured from the bed when the sleeve
                                 # prints mouth-up. At 45 the first lines of each lug, which start from nothing on
                                 # the wall, came out as loose strings on the first full sleeve.

    # ---- door
    door_t: float = 4.0          # door thickness round its edge: gasket groove, hinge and magnets
    panel_t: float = 2.0         # the door inside that edge band is a thinner panel
    door_gap: float = 0.6        # door face to sealing face when closed (gasket fin is squeezed into this)
    door_side_clear: float = 0.2 # door is this much narrower than the flange, each side

    # ---- gasket (printed TPU ring; groove also takes 3 mm soft cord)
    gasket_offset: float = 3.6   # groove centreline, measured outward from the bay interior
    gasket_r: float = 6.0        # corner radius of the groove centreline
    groove_w: float = 3.4
    groove_depth: float = 1.8
    gasket_base_w: float = 3.0
    gasket_base_h: float = 1.0   # low base, so the lip has room in the groove to fold down
    lip_t: float = 0.45          # one printed line: the lip seals by bending, not by being crushed
    lip_squeeze: float = 0.4     # how far the closed door presses the lip's tip down
    lip_root: float = -0.9       # lip centre at the base, across the groove (- = bay side); it leans 45 degrees outward

    # ---- hinge (a length of 1.75 mm filament is the pin)
    pin_hole: float = 2.1        # 2.2 left 0.45 mm of play and the open door could be swung side to side at its far end;
                                 # 2.0 ran well but the pin was hard to feed through a full sleeve and door
    pin_lead: float = 0.35       # funnel at each end of every pin hole: this deep, and this much wider all round
    knuckle: float = 4.6         # height of the hinge knuckles
    hinge_drop: float = 1.2      # gap between flange underside and top of the sleeve lugs
    heel: float = 8.0            # door extends this far below the pin; it is the open stop
    heel_pad: float = 1.3        # raises the heel's stop face; sets the open angle
    hinge_x_clear: float = 0.25  # knuckle to lug, each side. At 0.4 the door slid 0.8 mm along the pin
    hinge_bias: float = 0.35     # the sleeve's pin hole sits this far deeper than the door's. The pin has 0.35 mm
                                 # of play in its holes and the gasket lip pushes the door out through all of it,
                                 # so without this the bottom lip is barely pressed.
    tab_w: float = 14.2          # width of each of the three door knuckles
    lug_end_w: float = 11.7      # width of the sleeve lugs at the two outer ends

    # ---- magnets (6 x 2 mm discs), two at the top, inside the bay behind the seal.
    # The sleeve's pair sit in two tabs that hang from the roof just inside the mouth. The door's pair
    # sit in the top of the spool stop, which reaches into the bay and meets the tabs face to face.
    # A spool rolling in or out passes under the tabs: they hang between its flanges, where the
    # filament is at least spool_recess below the rims.
    mag_d: float = 6.2
    mag_depth: float = 2.3       # door pocket: a 2 mm magnet sits 0.3 below the door's face
    mag_t: float = 2.0           # magnet thickness
    mag_hair: float = 0.05       # the closed door lands on the tabs this much before the nominal door_gap
    mag_proud: float = 0.2       # the sleeve's magnets stand this far out of the tab, into the door's pocket
    mag_x: float = 14.0          # as far apart as lets the flanges of a 60 mm wide spool pass outside the tabs
    mag_tab_w: float = 9.0
    mag_tab_h: float = 9.5       # how far the tabs hang below the roof
    mag_tab_t: float = 4.0       # tab thickness before its sloped back face
    mag_y: float = 12.0          # the meeting faces: this far inside the sealing face
    mag_wall: float = 0.9        # plastic under the sleeve's pocket and over the door's
    mag_notch_clear: float = 0.6 # the door's stop is cut away round each tab by this much

    # ---- door inside features
    rib_h: float = 12.0          # side ribs: stiffen the door and act as side rails
    rib_t: float = 2.0
    rib_side_clear: float = 0.5
    stop_top_clear: float = 1.5  # gap between the ceiling and the top of the ribs and pull box
    ramp_len: float = 70.0       # ramp that bridges the drop from bay floor to open door
    ramp_w: float = 72.0
    rail_x: float = 10.0         # two stiffening rails down the middle, between any spool's flanges
    rail_t: float = 2.0
    # block across the top of the door, between the yoke arms. It holds the recessed finger
    # pull, its lower face is the stop the spool rolls up against when the door is open, and
    # the yoke arms pin into its ends.
    block_h: float = 37.2
    pull_w: float = 63.0         # width of the finger opening
    pull_depth: float = 12.6     # finger pull depth from the outer face; see stop_h
    pull_h: float = 29.2         # height of the finger pull including its walls
    pull_wall: float = 1.6
    stop_rise: float = 30.0      # top of the spool stop above the panel; about twice the drop the spool rolls down
    stop_r: float = 100.0        # the stop's face follows a spool of this radius resting against it
    stop_flat: float = 3.0       # flat crest on top of the stop
    pull_base: float = 8.0       # the arm pivots sit in the middle of the block's lowest band of this height
    hygro_bore: float = 42.4     # hole for a round mini hygrometer (same as the DryBox)
    hygro_z: float = 143.0       # bore centre: on the centre line, just under the handle block
    hygro_body: float = 12.0     # how deep the hygrometer reaches behind its bezel
    hygro_collar: float = 6.0    # collar round the bore on the inside, for a longer push fit
    hygro_collar_t: float = 2.0
    hygro_body_d: float = 41.35  # measured body of the round hygrometer; the bore leaves 0.5 mm of air all round it
    hygro_bezel_d: float = 45.35 # measured front bezel
    hseal_flange_t: float = 0.6  # TPU seal ring: flat flange squeezed between the bezel and the door's face
    hseal_wall: float = 0.45     # ... and a one-line sleeve that fills the air gap round the body
    hseal_h: float = 1.2         # how far that sleeve reaches into the bore. At 2.5 mm with a 0.5 wall it jammed and sat crooked
    hseal_grip: float = 0.1      # the ring's hole is this much smaller than the body, so it stretches on
    hygro_lead: float = 0.6      # 45 degree lead-in round the mouth of the bore, for the seal's sleeve to wedge into
    # filament sample plate: snaps into a pocket in the door's outer face, in front of the ramp where
    # the door is thickest. The plate itself is cad/filament-sample-plate.scad; these numbers match it.
    sample_w: float = 60.0       # pocket width
    sample_h: float = 28.0       # pocket height
    sample_z0: float = 8.0       # pocket's lower edge above the bay floor
    sample_t: float = 1.6        # plate thickness
    sample_sag: float = 0.2      # the pocket is this much deeper than the plate: its floor prints as a bridge and sags
    sample_lip: float = 0.45     # lip along the pocket's upper edge that the plate's two spring fingers click behind
    sample_nail: float = 12.0    # width of the fingernail scoop above the pocket
    spool_recess: float = 12.0   # a full spool's filament sits at least this far below the flange rims
    spool_flange_t: float = 3.5

    # ---- yoke: two flat arms pinned to the door and to the desiccant wedge
    arm_t: float = 1.8
    arm_h: float = 8.0
    arm_clear: float = 0.4       # arm to rib, and arm to pull box / wedge
    # The arm pivots are placed so the wedge never moves faster than the door gets out of the spool's
    # way: a pivot near the top of the door pulls the wedge into the spool and pinches it against the door.
    arm_pin_e: float = 7.0       # door pivot: distance into the bay from the hinge axis, door closed
    arm_pin_h: float = 98.0      # door pivot: height above the hinge axis
    pin_tab_t: float = 0.9       # tab on the door inboard of each arm: the pivot pin is held on both sides of the arm
    arm_end_t: float = 1.0       # the arm is thinned to this at its door end, which makes the room for that tab
    arm_end_r: float = 9.5       # ... within this distance of the door pivot
    ear_r: float = 4.0           # flat round the pivot hole on the door's pivot ears
    arm_hole: float = 2.0        # free-turning hole in the arm for 1.75 mm filament
    arm_pin_press: float = 2.0   # tight hole in the wedge (9.5 mm deep, so it grips)
    door_pin_press: float = 1.7  # tight hole in the door's rib and tab: only 2.9 mm of grip in all, so it is undersize
    arm_pin_depth: float = 8.0
    wedge_pin_y: float = 193.0   # wedge pivot with the door closed
    # The open door is held by the yoke, not by the hinge. Two bumps inside the sleeve stop the wedge
    # at the end of its travel, and the arms then hang the door from the wedge: their line of pull
    # passes 26 mm from the hinge pin. The heel stop under the hinge works on about 5 mm, so a 1 kg
    # spool put some 300 N through it and the first printed door sagged 17 degrees under the spool.
    open_stop_deg: float = 88.5  # door angle at which the wedge meets the bumps (the heel stop comes 3 degrees later)
    stop_z: tuple = (8.0, 23.0)  # height of the bumps' sloped face on the side walls
    stop_w: float = 2.4          # how far the bumps stand in from the wall: outboard of the arms
    skid_nose_z: float = 21.0    # top of the skid's nose, the part of the wedge that meets the bumps
    wedge_pin_z: float = 36.0
    wedge_h: float = 45.0
    wedge_wall: float = 0.84
    wedge_back_clear: float = 1.0
    wedge_spool_clear: float = 1.5
    wedge_floor_clear: float = 0.3
    lid_slot: float = 1.2        # vent slots in the wedge lid
    lid_snap: float = 0.75       # ridge inside the wedge's back wall that the lid clicks under
    lid_bump: float = 0.7        # bump on the lid skirt that clicks under that ridge (overlap = snap + bump - gap)
    lid_snap_gap: float = 0.85   # room between the lid's skirt and the back wall for that ridge
    lid_snap_w: float = 30.0     # the catch runs this far along the middle of the back wall
    arm_neck: float = 1.4        # the arm's wedge end is an open hook; its mouth is narrower than the 1.75 mm pin, so it snaps on
    hook_strap: float = 3.0      # extra height above the hook: the arm now hangs the open door, about 33 N of pull each
    door_hook_strap: float = 8.0 # the same at the door end, which is only 1 mm thick and so needs far more of it
    hook_finger: float = 1.0     # the door-side jaw of that hook is a spring finger this thick beside the hole
    keeper_gap: float = 0.6      # room between the arm's outer face and the keeper wall on the wedge
    hook_slit: float = 0.6       # relief slit behind the finger
    vent_slot: float = 1.2       # vent slots in the wedge's face and sides; narrow enough to hold 2 mm beads
    vent_bar: float = 2.0        # solid strip between slots
    vent_seg: float = 10.0       # longest slot on the sloped face; this puts one tie halfway up the lower slots
    vent_tie: float = 1.6        # solid tie across the face between one row of slots and the next
    vent_band: tuple = (24.0, 35.0)   # the face stays solid here, where the spool's rims press on it

    # ---- roof bin: a second desiccant container hanging under the roof at the back, above the spool.
    # It is open at the top and slides along two ledges in the sleeve's roof corners.
    bin_spool_clear: float = 3.0  # its sloped face stands this far off the largest spool resting on the door (1.5 off one against the wedge)
    bin_back_clear: float = 1.0
    bin_rim_gap: float = 0.7      # lid to roof: lets the bin lift over the detent
    bin_lid_t: float = 1.2        # its lid is a flat plate this thick on top of the rim
    bin_flange_t: float = 2.0     # the flanges along its top edges that ride on the ledges
    bin_side_clear: float = 0.4
    bin_ledge_w: float = 2.6      # ledges in the roof corners, where the roof holds the side walls straight
    bin_ledge_t: float = 1.6
    bin_front: float = 4.0        # height of the upright front wall left by cutting off the knife edge
    bin_bottom: float = 6.0       # width of the flat bottom left the same way
    bin_tab: float = 6.0          # finger tab hanging below the front wall
    bin_detent: float = 0.5       # ridge on each ledge that the bin drops over when it is home

    # ---- stacking
    col_gap: float = 0.3         # air gap between neighbouring flanges
    foot_x: tuple = (29.0, 33.0)
    foot_front: float = 6.8      # feet start this far behind the sealing face (clears the door heel)
    channel_h: float = 3.0       # ribs on the roof that locate the feet of the bay above
    channel_t: float = 1.8
    channel_clear: float = 0.4
    detent_y: float = 118.0
    side_rail_z: tuple = (60.0, 160.0)
    side_lip: float = 3.0
    side_rail_len: float = 60.0  # hook rails only run this far forward from the back wall
    foot_web: float = 0.84       # feet are hollow box ribs with walls this thick
    foot_sole: float = 1.4
    # drop-and-slide lock: dovetail lugs on the outer side of each foot slide forward under
    # lips on the roof below (or on a base). A low bump on the roof snaps into the foot at the end.
    lock_y: tuple = (22.0, 128.0)   # front edge of each lug / lip when locked
    lock_len: float = 10.0
    lock_slide: float = 16.0        # a bay is set down this far back, then pushed forward
    lock_w: float = 2.4             # how far a lug stands out from the foot
    lock_lug_h: float = 3.0
    lock_gap: float = 2.8           # foot to the outer channel rib
    lock_rib_h: float = 4.3
    lock_play: float = 0.3          # vertical play of a lug under its lip
    bump_h: float = 0.5
    # base for the bottom row
    base_t: float = 3.0
    base_back: float = 146.0        # rear edge (Y)
    base_reach: float = 100.0       # how far the free-standing base reaches in front of the mouth
    base_screw: float = 4.5         # clearance for a 4 mm / #8 countersunk screw
    # Skadis base: a base with a back plate that hangs on an IKEA Skadis board. Bays are 100 mm apart
    # and the board's slots are 40 mm apart in a row, with alternate rows shifted 20 mm, so the slots
    # land either at -40, 0 and +40 mm from a bay's centre or at -20 and +20. The plate has a socket
    # at each of the five places and loose hook clips go in the ones that line up. The hook's sizes
    # are those of a printed mount that fits the user's board.
    sk_x: tuple = (-40.0, -20.0, 0.0, 20.0, 40.0)
    sk_t0: float = 12.0             # back plate thickness below the bay's floor, where it bends most
    sk_t1: float = 6.0              # and at the sockets
    sk_hook_z: float = 105.0        # top of the sockets, above the base's top surface
    sk_clip_w: float = 4.5          # hook clip width, for a 5 mm slot
    sk_stem: float = 6.0            # height of the part that sits in the slot
    sk_tab: float = 7.0             # the tab hangs this far below the slot behind the board (slot is 15 tall: 6 + 7 goes through)
    sk_board: float = 5.5           # room for the 5 mm board between plate and tab
    sk_tab_t: float = 6.0
    sk_head: float = 3.0            # the clip's head: this thick, and this far past the socket above and below
    sk_fit: float = 0.15            # clip to socket, each side
    sk_grip: float = 0.5            # a ramp on one side of the clip's stem, rising to this at the head: the clip
                                    # wedges in the socket over its last millimetres, so it stays in the plate
    # A hollow box runs under the bay's floor between its feet, from the front edge back to the plate: deck, top
    # skin and thin walls around tunnels, like corrugated board. A closed box resists twisting and swaying far
    # better than open webs. It is as tall as the bay allows: 1.5 mm under the floor, and low at the front where
    # the mouth flange and the hinge pass over it.
    sk_core_front: float = 3.5      # the box stands this far above the deck at the front, under the mouth
    sk_core_ramp: tuple = (21.0, 42.0)  # where it climbs from that height to full height
    sk_core_n: int = 4              # tunnels side by side
    sk_core_wall: float = 0.86      # walls between tunnels: two lines of a 0.4 mm nozzle
    sk_core_skin: float = 1.0       # under the tunnels and over them: five layers
    sk_core_chamfer: float = 3.0    # the tunnels' top corners, so the top skin bridges only the middle
    sk_core_end: float = 8.0        # solid at the rear end, behind the tunnels, for the tongues
    # The Skadis base is two pieces, so that neither stands tall on the bed: the shelf the bay sits on, and the back
    # plate. Two dovetail tongues on the shelf's rear end go into pockets in the plate's front face and slide down
    # into slots that taper, so the joint tightens as it reaches home and the bay's weight keeps it there.
    sk_j_x: float = 12.0            # tongues at +-this
    sk_j_neck: float = 6.0          # half width of a tongue where it leaves the shelf
    sk_j_d: float = 5.0             # how far it reaches into the plate, widening 45 degrees each side
    sk_j_taper: float = 0.8         # each face of a tongue is this much smaller at its bottom than at its top
    sk_j_fit: float = 0.05          # tongue to slot at home, each face. Printed a little tight it wedges just short
                                    # of home and is tapped down the rest of the way
    sk_j_floor: float = 2.0         # plate left under the slots: the stop
    sk_j_wall: float = 6.0          # cross wall on the shelf's rear end that carries the tongues
    sk_j_wall_x: float = 23.5       # its half width: between the bay's feet
    sk_j_entry: float = 0.3         # tongue to entry pocket, each side
    # The lock is a printed key: a flat block tapped into the entry pocket above the tongues once they are down, so
    # they cannot come back up. Nothing has to line up for it to go in. Its two sides taper from front to back and
    # so do the pocket's, so it wedges tight as it goes in, like the tongues do.
    sk_key_short: float = 1.0       # the key is this much shorter than the space above the tongues, so it still goes in
                                    # with the shelf a little short of home
    sk_key_t: float = 4.0           # key thickness, front to back
    sk_key_taper: float = 0.6       # each side of the key comes in this much from its front face to its rear face
    sk_key_sink: float = 1.0        # at nominal size the key wedges with its front this far below the plate's face.
                                    # 0.1 mm of printing error each side moves that by 0.7 mm, so it stays below the face
    sk_key_pocket: float = 6.0      # depth of the pocket, with room behind the key for one that prints small
    sk_key_notch: tuple = (14.0, 2.5, 3.0)   # slot in the key's top front edge for a fingernail or screwdriver: width, depth, height
    sk_row: float = 260.0           # rows of bays on the board are this far apart
    # the same base screws straight to a wall: four countersunk holes, two each side. One side's pair
    # can go into a stud; the other side then takes wall anchors.
    sk_screw_x: float = 30.0        # either side of centre: between the sockets at 20 and 40, clear of the webs
    sk_screw_d: float = 4.6         # clearance for a #8 (4.2 mm) or M4 wood screw
    sk_screw_head: float = 9.0      # countersink, for a flat head up to 8.5 mm
    sk_screw_sink: float = 0.4      # the head sits this far below the face, clear of the bay's back wall
    # swatch tray: a slotted box for filament sample plates that are not on a door. It locks onto the
    # roof of the top bay the way a bay does, or onto its own small base on a Skadis board or a wall.
    sw_floor: float = 5.0           # top of the floor above the roof: over the roof's ribs
    sw_wall_h: float = 18.0         # side walls above the floor; a 28 mm plate stands 10 mm proud
    sw_pitch: float = 3.5           # slot to slot
    sw_rib: float = 1.3             # rib between slots; the 2.2 mm slot takes a plate with raised letters
    sw_rib_in: float = 2.5          # how far the ribs stand in from the side walls
    sw_side: float = 0.4            # plate to side wall, each side
    sw_front: float = 2.0           # front wall
    sw_plate_h: float = 29.3        # a sample plate standing on its lower edge, catches included
    sw_lid_t: float = 1.6           # lid: top and skirt thickness
    sw_lid_gap: float = 0.3         # lid skirt to the tray's walls, each side
    sw_lid_skirt: float = 6.0       # how far the skirt comes down outside the walls
    sw_lid_catch: float = 0.8       # ridge inside each long side of the skirt, snapping into a groove in the wall
    sw_lid_catch_len: float = 40.0
    # swatch housing: a low sleeve the tray slides into like a drawer, as wide and deep as a bay. It
    # locks onto a base or a roof as a bay does and has a bay's roof on top, so bays stack on it.
    swh_wall: float = 2.4           # floor, roof and back
    swh_side: float = 0.8           # tray's lugs to the side walls, each side
    swh_head: float = 0.8           # tray's lid to the ceiling
    swh_front: float = 1.0          # the lid's front edge sits this far inside the mouth
    swh_notch: tuple = (30.0, 14.0) # finger notch in the front edge of roof and floor: width, depth
    swb_sock_z: float = 3.5         # swatch base: bottom of the sockets above the shelf, a clip's head clear of it
    swb_cheek: float = 3.0          # thickness of the two cheeks beside the tray
    swb_cheek_len: float = 110.0    # how far forward they run from the back plate
    swb_screw_x: float = 30.0       # wall screws, either side of centre, between the sockets at 20 and 40
    swb_plate_half: float = 46.0    # half width of the back plate, wide enough for the five sockets at sk_x
    sk_screw_z0: float = 16.0       # lower hole: high enough that a drill chuck (40 mm) clears the webs below it

    # ---- derived
    @property
    def land(self):              # width of the sealing face
        return self.wall + self.flange

    @property
    def flange_half(self):       # half width across the mouth flange
        return self.inner_w / 2 + self.land

    @property
    def door_tabs(self):         # X ranges of the door's hinge knuckles; they follow the bay width
        c = self.hinge_x_clear
        o1 = self.flange_half - self.lug_end_w - c
        o0 = o1 - self.tab_w
        h = self.tab_w / 2 + c
        return ((-o1, -o0), (-h, h), (o0, o1))

    @property
    def sleeve_lugs(self):       # X ranges of the sleeve's hinge lugs, between and outside the knuckles
        c = self.hinge_x_clear
        (_, a1), (b0, b1), (c0, _) = self.door_tabs
        fh = self.flange_half
        return ((-fh, -fh + self.lug_end_w), (a1 + c, b0 - c), (b1 + c, c0 - c), (fh - self.lug_end_w, fh))

    @property
    def hinge_y(self):           # pin axis sits mid-thickness of the door
        return -(self.door_gap + self.door_t / 2)

    @property
    def hinge_z(self):
        return -(self.land + self.hinge_drop + self.knuckle / 2)

    @property
    def lug_bottom(self):
        return self.hinge_z - self.knuckle / 2

    @property
    def heel_bottom(self):
        return self.hinge_z - self.heel

    @property
    def row_gap(self):           # clear space needed between one bay's bottom flange and the next bay's top flange
        return -self.heel_bottom - self.land + 0.5      # room for the door's heel to swing

    @property
    def pitch_z(self):
        return self.inner_h + 2 * self.land + self.row_gap

    @property
    def pitch_x(self):
        return self.inner_w + 2 * self.land + self.col_gap

    @property
    def foot_h(self):            # feet reach from this bay's floor down to the roof of the bay below
        return 2 * self.flange + self.row_gap

    @property
    def rib_x1(self):            # outer face of the door's side ribs
        return self.inner_w / 2 - self.rib_side_clear

    @property
    def arm_x1(self):            # outer face of a yoke arm
        return self.rib_x1 - self.rib_t - self.arm_clear

    @property
    def arm_x0(self):
        return self.arm_x1 - self.arm_t

    @property
    def body_x(self):            # half width of the pull box and of the wedge body
        return self.arm_x0 - self.arm_clear

    @property
    def pull_z0(self):           # bottom of the block = the spool stop face
        return self.inner_h - self.stop_top_clear - self.block_h

    @property
    def panel_drop(self):        # the panel's inner face sits this far below the edge band's
        return self.door_t - self.panel_t

    @property
    def stop_h(self):            # how far the handle block stands above the panel the spool rolls on
        return self.pull_depth - self.panel_t + self.pull_wall

    @property
    def door_pin(self):          # (Y, Z) of the arm pivot on the door, door closed
        return (self.hinge_y + self.arm_pin_e, self.hinge_z + self.arm_pin_h)

    @property
    def wedge_pin(self):
        return (self.wedge_pin_y, self.wedge_pin_z)

    @property
    def arm_len(self):
        (y0, z0), (y1, z1) = self.door_pin, self.wedge_pin
        return math.hypot(y1 - y0, z1 - z0)


# ------------------------------------------------------------------ helpers

def rrect(x0, x1, z0, z1, r):
    """Rounded rectangle cross-section."""
    r = max(r, 0.01)
    cs = CrossSection.square([x1 - x0 - 2 * r, z1 - z0 - 2 * r]).translate([x0 + r, z0 + r])
    return cs.offset(r, JoinType.Round, 2.0, 96)


def _tf(mf, rows):
    return mf.transform(np.array(rows, dtype=float))


def prism_xz(cs, y0, y1):
    """Extrude an (X, Z) cross-section along Y from y0 to y1."""
    return _tf(Manifold.extrude(cs, y1 - y0), [[1, 0, 0, 0], [0, 0, -1, y1], [0, 1, 0, 0]])


def prism_yz(poly, x0, x1):
    """Extrude a (Y, Z) polygon along X from x0 to x1."""
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(poly, poly[1:] + poly[:1]))
    if area < 0:                          # manifold wants counter-clockwise outlines
        poly = poly[::-1]
    cs = CrossSection([poly])
    return _tf(Manifold.extrude(cs, x1 - x0), [[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, 0]])


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def cyl_x(d, x0, x1, y, z):
    return _tf(Manifold.cylinder(x1 - x0, d / 2), [[0, 0, 1, x0], [1, 0, 0, y], [0, 1, 0, z]])


def pin_leads(p, ranges, y, z):
    """Funnels at both ends of the pin hole in each lug or knuckle (X ranges), so the pin finds the next hole."""
    r, e = p.pin_hole / 2, p.pin_lead
    out = []
    for x0, x1 in ranges:
        out.append(_tf(Manifold.cylinder(e + 0.01, r + e + 0.01, r), [[0, 0, 1, x0 - 0.01], [1, 0, 0, y], [0, 1, 0, z]]))
        out.append(_tf(Manifold.cylinder(e + 0.01, r, r + e + 0.01), [[0, 0, 1, x1 - e], [1, 0, 0, y], [0, 1, 0, z]]))
    return union(out)


def cyl_y(d, y0, y1, x, z):
    return _tf(Manifold.cylinder(y1 - y0, d / 2), [[1, 0, 0, x], [0, 0, -1, y1], [0, 1, 0, z]])


def union(parts):
    out = parts[0]
    for q in parts[1:]:
        out = out + q
    return out


# ------------------------------------------------------------------ sleeve

def sleeve(p: P, depth=None):
    """The one-piece tub. depth=None gives the full sleeve with its back wall;
    a number gives just the first `depth` mm of the mouth (open-ended test ring)."""
    W, H, t, f = p.inner_w, p.inner_h, p.wall, p.flange
    wall_cs = rrect(-W / 2 - t, W / 2 + t, -t, H + t, p.r_in + t)
    flange_cs = rrect(-W / 2 - t - f, W / 2 + t + f, -t - f, H + t + f, p.r_in + t + f)
    cavity_cs = rrect(-W / 2, W / 2, 0, H, p.r_in)

    y_end = p.inner_d + p.back
    parts = [prism_xz(wall_cs, 0, y_end), prism_xz(flange_cs, 0, p.flange_d)]
    # 45 degree chamfer behind the flange so it prints mouth-up without supports
    parts.append(Manifold.batch_hull([
        prism_xz(flange_cs, p.flange_d - 0.01, p.flange_d),
        prism_xz(wall_cs, p.flange_d + f - 0.01, p.flange_d + f),
    ]))

    # hinge lugs hanging below the bottom flange
    front = -(p.door_gap + p.door_t)
    lb, lt = p.lug_bottom, p.lug_bottom + p.knuckle
    run = math.tan(math.radians(p.lug_slope_deg))   # how far back (up, in the print) a sloped face runs per mm it stands out
    back_y = p.flange_d + (-t - lb) * run  # where the lug's sloped back face meets the wall
    # the part in front of the sealing face is a round knuckle so the door edge can swing past it
    r = p.knuckle / 2
    hy = p.hinge_y + p.hinge_bias
    arc = [(hy + r * math.cos(a), p.hinge_z + r * math.sin(a))
           for a in np.linspace(math.pi / 2, 3 * math.pi / 2, 25)]
    lug_poly = [(p.flange_d, lb), (back_y, -t), (0, -t), (0, lt)] + arc
    for x0, x1 in p.sleeve_lugs:
        parts.append(prism_yz(lug_poly, x0, x1))
    # The two end lugs reach past the side wall and round the wall's corner, so with the sleeve mouth-up their
    # outer part started over nothing and printed as loose strings, whatever the slope of the back face. A ramp
    # under each grows out of the wall, corner and side included, at the same slope: at every height it is the
    # wall's outline offset by a growing amount, cut to the lug's width, so each layer rests on the one before.
    cx, cz = W / 2 - p.r_in, p.r_in
    # The hardest point to reach is the outer end of the line where the lug's back face leaves the wall: the ramp
    # has to be this far out already at that height, and stays that much ahead of the lug's face all the way up.
    lead = math.hypot(p.flange_half - cx, cz + t) - (p.r_in + t) + 0.2
    grow_y = back_y + lead * run
    need = (grow_y - p.flange_d) / run
    grown_cs = rrect(-W / 2 - t - need, W / 2 + t + need, -t - need, H + t + need, p.r_in + t + need)
    env = Manifold.batch_hull([prism_xz(wall_cs, grow_y - 0.01, grow_y),
                               prism_xz(grown_cs, p.flange_d - 0.01, p.flange_d)])
    for x0, x1 in (p.sleeve_lugs[0], p.sleeve_lugs[-1]):
        parts.append(env ^ box(x0, x1, p.flange_d - 0.01, grow_y, lb, cz))

    cuts = []
    if depth is None:
        stack_parts, cuts = stacking(p, y_end)
        parts += stack_parts

    s = union(parts)
    for c in cuts:
        s -= c
    s -= prism_xz(cavity_cs, -30, p.inner_d)
    s += union(mag_tabs(p))                # inside the cavity, so they go in after it is cut
    if depth is None:
        s += union(bin_ledges(p, y_end))
        s += union(wedge_stops(p))
    s -= cyl_x(p.pin_hole, -80, 80, p.hinge_y + p.hinge_bias, p.hinge_z)
    s -= pin_leads(p, p.sleeve_lugs, p.hinge_y + p.hinge_bias, p.hinge_z)
    yt = p.mag_y + p.mag_hair
    for sx in (-1, 1):
        s -= cyl_y(p.mag_d, yt - 0.01, yt + p.mag_t - p.mag_proud, sx * p.mag_x, mag_z(p))
    if depth is not None:
        s = s ^ box(-200, 200, -50, depth, -200, 500)
    return s


def stacking(p: P, y_end):
    """Feet, roof channels and side hook rails. Everything runs straight from the back wall
    towards the mouth, so it prints mouth-up without supports. Bays are assembled by
    lowering each one into place: feet drop into the channels of the bay below and the
    left-hand hook rail drops over the right-hand rail of the neighbour."""
    W, H, t, f = p.inner_w, p.inner_h, p.wall, p.flange
    parts, cuts = [], []
    zb = -t - p.foot_h                    # underside of the feet = roof of the bay below
    y0 = p.flange_d + f + 0.3
    # feet: the toe follows the chamfer of the flange below, which stops the bay sliding forward
    toe = y0 - p.foot_front
    foot_poly = [(p.foot_front, -t), (p.foot_front, zb + toe), (y0, zb), (y_end, zb), (y_end, -t)]
    dy, e = p.detent_y, 0.7
    # under the sole: a relief the roof bump travels in while the bay slides forward, a short
    # ridge it has to snap over, then the pocket it rests in when the bay is locked
    relief = [(dy - p.lock_slide - 1.4, zb - 0.01), (dy - p.lock_slide - 0.7, zb + e),
              (dy - 2.7, zb + e), (dy - 2.0, zb - 0.01)]
    pocket = [(dy - 0.4, zb - 0.01), (dy + 0.3, zb + e), (dy + 2.7, zb + e), (dy + 3.4, zb - 0.01)]
    for sx in (-1, 1):
        a, b = sorted((sx * p.foot_x[0], sx * p.foot_x[1]))
        eo = sx * p.foot_x[1]             # outer side of the foot
        parts.append(prism_yz(foot_poly, a, b))
        for cut in (relief, pocket):
            cuts.append(prism_yz(cut, a - 0.01, b + 0.01))
        # hollow the foot: open at the back (the bed side), closed at the toe
        cuts.append(box(a + p.foot_web, b - p.foot_web, y0 + 1.0, y_end + 1, zb + p.foot_sole, -t))
        for yl in p.lock_y:
            lug = [(-0.01, 0.0), (p.lock_w, 0.0), (p.lock_w, 0.6), (-0.01, p.lock_lug_h)]
            parts.append(_tapered(lug, eo, sx, zb, yl, p.lock_len, p.lock_w, (-0.01, 0.0)))
    parts += seat(p, H + t, y0 + 0.2, y_end)
    # side hook rails
    xw = W / 2 + t                        # outer face of the side wall
    gap = 2 * f + p.col_gap               # wall-to-wall distance between neighbours
    lip, web = p.side_lip, 2.0
    r0 = max(y0, y_end - p.side_rail_len)
    for z in p.side_rail_z:
        # right side: lip points up
        parts.append(box(xw - 0.01, xw + 6.5, r0, y_end, z - web, z))
        parts.append(box(xw + 4.5, xw + 6.5, r0, y_end, z - 0.01, z + lip))
        # left side: lip points down and hooks behind the neighbour's lip
        reach = gap - 2.0                 # its lip sits 2.0 from the neighbour's wall
        parts.append(box(-xw - reach, -xw + 0.01, r0, y_end, z + lip + 0.4, z + lip + 0.4 + web))
        parts.append(box(-xw - reach, -xw - reach + 2.0, r0, y_end, z + 0.4, z + lip + 0.41))
    return parts, cuts


def _xz(pts, y0, y1):
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))
    if area < 0:
        pts = pts[::-1]
    return prism_xz(CrossSection([pts]), y0, y1)


def _tapered(profile, x_ref, sx, z_ref, yl, length, taper, root_u):
    """A lug or lip: `profile` is (distance outward from x_ref, height above z_ref). It runs from
    yl for `length`, then tapers back to nothing over `taper` so that its rear end, which faces
    the bed when a sleeve is printed mouth-up, is a 45 degree slope."""
    pts = [(x_ref + sx * u, z_ref + z) for u, z in profile]
    zs = [z_ref + z for _, z in profile]
    xr = sorted((x_ref + sx * root_u[0], x_ref + sx * root_u[1]))
    if xr[1] - xr[0] < 0.01:
        xr[1] = xr[0] + 0.01
    sliver = box(xr[0], xr[1], yl + length + taper - 0.01, yl + length + taper, min(zs), max(zs))
    return Manifold.batch_hull([_xz(pts, yl, yl + length), sliver])


def seat(p: P, top, y_a, y_b):
    """What a bay's feet lock into, standing on a surface at Z = top: a low inner rib and a taller
    outer rib for each foot, hold-down lips on the outer rib, and the snap bump."""
    parts = []
    dy = p.detent_y
    bump = [(dy, top - 0.01), (dy + p.bump_h, top + p.bump_h), (dy + 3.0 - p.bump_h, top + p.bump_h), (dy + 3.0, top - 0.01)]
    lip0 = 0.6 + p.lock_play - (p.lock_gap - p.lock_w)      # lip underside height at the rib
    for sx in (-1, 1):
        ei, eo = sx * p.foot_x[0], sx * p.foot_x[1]
        xi = sorted((ei - sx * p.channel_clear, ei - sx * (p.channel_clear + p.channel_t)))
        xo = sorted((eo + sx * p.lock_gap, eo + sx * (p.lock_gap + p.channel_t)))
        parts.append(box(xi[0], xi[1], y_a, y_b, top - 0.01, top + p.channel_h))
        parts.append(box(xo[0], xo[1], y_a, y_b, top - 0.01, top + p.lock_rib_h))
        g = p.lock_gap + 0.01
        lip = [(g, lip0), (p.channel_clear, lip0 + g - p.channel_clear), (p.channel_clear, p.lock_rib_h), (g, p.lock_rib_h)]
        for yl in p.lock_y:
            parts.append(_tapered(lip, eo, sx, top, yl, p.lock_len, p.lock_gap - p.channel_clear, (p.lock_gap, g)))
        a, b = sorted((ei, eo))
        parts.append(prism_yz(bump, a + 0.5, b - 0.5))
    return parts


def base(p: P, reach=None):
    """Bottom-row base. The lowest bay locks onto it exactly as it would onto another bay. Flat
    underside for mounting tape, countersunk holes for screws. With `reach` it also runs forward
    under the open door so that a free-standing bay cannot tip when the spool rolls out."""
    top = -p.wall - p.foot_h
    z0 = top - p.base_t
    y0 = p.flange_d + p.flange + 0.3
    front = -reach if reach else -6.0
    back = p.base_back
    half = p.inner_w / 2 + p.land
    f = p.flange
    parts, ties = [], [front + 9.0, back - 9.0]
    if reach:
        ties.append(60.0)
    rail = (p.foot_x[0] - p.channel_clear - p.channel_t - 3.0, p.foot_x[1] + p.lock_gap + p.channel_t + 3.0)
    stop = [(0.0, top - 0.01), (0.0, top + f), (p.flange_d, top + f), (p.flange_d + f, top - 0.01)]
    for sx in (-1, 1):
        a, b = sorted((sx * rail[0], sx * rail[1]))
        parts.append(box(a, b, front, back, z0, top))
        parts.append(prism_yz(stop, a, b))          # stands in for the flange of a bay below
    for y in ties:
        parts.append(box(-half, half, y - 9.0, y + 9.0, z0, top))
    parts += seat(p, top, y0 + 0.2, back)
    m = union(parts)
    for y in ties:
        m -= Manifold.cylinder(p.base_t + 2, p.base_screw / 2).translate([0, y, z0 - 1])
        m -= Manifold.cylinder(2.3, p.base_screw / 2, p.base_screw / 2 + 2.3).translate([0, y, top - 2.29])
    return m


def sk_geom(p: P):
    """Shared positions for the Skadis base: front and rear faces of its back plate, top of the sockets."""
    top = -p.wall - p.foot_h
    yb0 = p.inner_d + p.back + p.lock_slide + 0.5     # a bay is set down lock_slide behind its place
    return top, yb0, yb0 + p.sk_t0, top + p.sk_hook_z


def _sk_whole(p: P):
    """The Skadis base as one solid, before it is cut into shelf and back plate. The bay locks onto it
    as onto any base. Two webs run under the bay's floor, in the space between its feet, and carry
    the load back to a plate that stands against the board behind the bay."""
    top, yb0, yb1, zt = sk_geom(p)
    z0 = top - p.base_t
    y0 = p.flange_d + p.flange + 0.3
    front = -6.0
    half = p.inner_w / 2 + p.land
    f = p.flange
    parts = []
    rail = (p.foot_x[0] - p.channel_clear - p.channel_t - 3.0, p.foot_x[1] + p.lock_gap + p.channel_t + 3.0)
    stop = [(0.0, top - 0.01), (0.0, top + f), (p.flange_d, top + f), (p.flange_d + f, top - 0.01)]
    for sx in (-1, 1):
        a, b = sorted((sx * rail[0], sx * rail[1]))
        parts.append(box(a, b, front, yb0 + 0.01, z0, top))
        parts.append(prism_yz(stop, a, b))
    for y in (front + 9.0, 90.0, 160.0):
        parts.append(box(-half, half, y - 9.0, y + 9.0, z0, top))
    parts += seat(p, top, y0 + 0.2, p.base_back)
    # the hollow box under the bay's floor
    bw = p.foot_x[0] - p.channel_clear - p.channel_t      # out to the inner seat ribs
    web_top = -p.wall - 1.5                           # 1.5 mm under the bay's floor
    zf = top + p.sk_core_front
    ya, yb = p.sk_core_ramp
    core = [(front, z0), (front, zf), (ya, zf), (yb, web_top), (yb0 + 0.01, web_top), (yb0 + 0.01, z0)]
    parts.append(prism_yz(core, -bw, bw))
    # back plate: thick up to the bay's floor, then thinning to the sockets
    ztop = zt + 8.0
    yf = yb1 - p.sk_t1
    plate_poly = [(yb0, z0), (yb1, z0), (yb1, ztop), (yf, ztop), (yf, zt - 24.0), (yb0, -p.wall + 6.0)]
    parts.append(prism_yz(plate_poly, -half, half))
    m = union(parts)
    # tunnels: straight sides, 45 degree corners under the top skin, and a short bridge between them
    n, tw, sk_ = p.sk_core_n, p.sk_core_wall, p.sk_core_skin
    w = (2 * bw - (n + 1) * tw) / max(n, 1)
    zb_, zp, c = z0 + sk_, web_top - sk_, min(p.sk_core_chamfer, w / 2)
    for i in range(n):
        xa = -bw + tw + i * (w + tw)
        house = [(xa, zb_), (xa + w, zb_), (xa + w, zp - c), (xa + w - c, zp), (xa + c, zp), (xa, zp - c)]
        m -= prism_xz(CrossSection([house]), yb + 2.0, yb0 - p.sk_core_end)
    hw = p.sk_clip_w / 2 + p.sk_fit
    hh = p.sk_stem + p.sk_tab + 2 * p.sk_fit
    for x in p.sk_x:
        m -= box(x - hw, x + hw, yf - 1.0, yb1 + 1.0, zt - hh, zt)
    for z in sk_screw_z(p):
        for sx in (-1, 1):
            m -= sk_screw_cut(p, z, sx * p.sk_screw_x)
    return m


def prism_xy(poly, z0, z1):
    """Extrude an (X, Y) polygon along Z from z0 to z1."""
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(poly, poly[1:] + poly[:1]))
    if area < 0:
        poly = poly[::-1]
    return Manifold.extrude(CrossSection([poly]), z1 - z0).translate([0, 0, z0])


def sk_joint(p: P):
    """Heights of the Skadis base's joint: underside, bottom of the slots, top of the tongues, top of the entry pockets."""
    top, yb0, yb1, zt = sk_geom(p)
    z0 = top - p.base_t
    zb, ztop = z0 + p.sk_j_floor, -p.wall - 1.5
    return z0, zb, ztop, ztop + (ztop - zb) + 1.5


def _sk_tongue(p: P, xc, grow=0.0, z_from=None):
    """One dovetail tongue (grow = 0) or the slot for it (grow = fit), tapering toward the bottom. In plan it is
    sk_j_neck either side of xc at the plate's front face and widens at 45 degrees to its rear face."""
    top, yb0, yb1, zt = sk_geom(p)
    z0, zb, ztop, _ = sk_joint(p)
    za = z0 if z_from is None else z_from

    def cut(z):
        g = grow - p.sk_j_taper * (ztop - z) / (ztop - z0)
        n, dd = p.sk_j_neck + g, p.sk_j_d + g
        return prism_xy([(xc - n, yb0 - 0.01), (xc + n, yb0 - 0.01), (xc + n + dd, yb0 + dd), (xc - n - dd, yb0 + dd)], z - 0.005, z + 0.005)
    return Manifold.batch_hull([cut(za), cut(ztop)])


def _arrow_down(xc, z_tip, length=16.0, head=8.0, shaft=3.0):
    """(X, Z) outline of an arrow pointing down, its tip at (xc, z_tip)."""
    zh = z_tip + head * 0.75
    return [(xc, z_tip), (xc + head / 2, zh), (xc + shaft / 2, zh), (xc + shaft / 2, z_tip + length),
            (xc - shaft / 2, z_tip + length), (xc - shaft / 2, zh), (xc - head / 2, zh)]


def skadis_shelf(p: P):
    """Front piece of the Skadis base: the shelf the bay locks onto, with the two webs under the bay's floor.
    A cross wall on its rear end carries two dovetail tongues that slide down into the back plate. Prints as
    modelled, underside on the bed, without supports: the tongues' undersides rise at 45 degrees from the wall.
    An arrow on the front of the cross wall points the way the shelf goes into the plate."""
    top, yb0, yb1, zt = sk_geom(p)
    z0, zb, ztop, _ = sk_joint(p)
    m = _sk_whole(p) ^ box(-200, 200, -100, yb0, -200, 400)
    m += box(-p.sk_j_wall_x, p.sk_j_wall_x, yb0 - p.sk_j_wall, yb0, z0, ztop)
    under = prism_yz([(yb0 - 0.02, zb), (yb0 + 20.0, zb + 20.02), (yb0 + 20.0, ztop + 1.0), (yb0 - 0.02, ztop + 1.0)], -100, 100)
    for sx in (-1, 1):
        m += _sk_tongue(p, sx * p.sk_j_x) ^ under
    yw = yb0 - p.sk_j_wall
    m -= prism_xz(CrossSection([_arrow_down(0.0, top + 1.5, ztop - top - 3.5, 7.0, 2.6)]), yw - 0.01, yw + 0.5)
    return m


def skadis_back(p: P):
    """Rear piece of the Skadis base: the plate that stands against the board, with the hook sockets and the
    wall-screw holes. Each of the shelf's tongues goes straight into a pocket in the front face and then slides
    down into a tapered dovetail slot that is closed at the bottom. Prints lying on its rear face. Two arrows on
    the front face point the way the shelf slides. The printed key, tapped into the tapered pocket above the tongues,
    keeps the shelf from sliding back up."""
    top, yb0, yb1, zt = sk_geom(p)
    z0, zb, ztop, z_entry = sk_joint(p)
    m = _sk_whole(p) ^ box(-200, 200, yb0, 400, -200, 400)
    e = p.sk_j_neck + p.sk_j_d + p.sk_j_fit + p.sk_j_entry
    for sx in (-1, 1):
        xc = sx * p.sk_j_x
        m -= _sk_tongue(p, xc, p.sk_j_fit, zb)
        m -= prism_xz(CrossSection([_arrow_down(sx * 37.0, z0 + 5.0)]), yb0 - 0.01, yb0 + 0.5)
    # one entry pocket for both tongues; the key fills it afterwards
    hr, k = sk_key_half(p)
    m -= prism_xy([(-hr - k * (p.sk_key_pocket + 0.01), yb0 - 0.01), (hr + k * (p.sk_key_pocket + 0.01), yb0 - 0.01),
                   (hr, yb0 + p.sk_key_pocket), (-hr, yb0 + p.sk_key_pocket)], ztop - 0.01, z_entry)
    return m


def sk_key_half(p: P):
    """Half width of the key's pocket at its floor (the tongues still pass), and how much it widens per mm toward the front."""
    return p.sk_j_x + p.sk_j_neck + p.sk_j_d + p.sk_j_fit + p.sk_j_entry, p.sk_key_taper / p.sk_key_t


def skadis_key(p: P, deeper=0.0):
    """The Skadis base's lock, in place: a flat block tapped into the entry pocket above the tongues. Its sides taper
    front to back like the pocket's, so it wedges; at nominal size it stops sk_key_sink below the plate's front
    face. A slot in its top front edge takes a small screwdriver to lever it out. Prints lying on its rear face."""
    top, yb0, yb1, zt = sk_geom(p)
    z0, zb, ztop, z_entry = sk_joint(p)
    hr, k = sk_key_half(p)
    yf = yb0 + p.sk_key_sink
    yr = yf + p.sk_key_t
    half = lambda y: hr + k * (yb0 + p.sk_key_pocket - y)
    zk = z_entry - p.sk_key_short
    m = prism_xy([(-half(yf), yf), (half(yf), yf), (half(yr), yr), (-half(yr), yr)], ztop + 0.02, zk)
    nw, nd, nh = p.sk_key_notch
    m -= box(-nw / 2, nw / 2, yf - 1.0, yf + nd, zk - nh, zk + 1.0)
    return m.translate([0, deeper, 0])


def base_skadis(p: P):
    """The Skadis base assembled: shelf and back plate, for the checks and previews."""
    return skadis_shelf(p) + skadis_back(p)


def sk_screw_z(p: P):
    """Heights of the two rows of wall-screw holes. The upper row sits just under the sockets, below
    the heads of the hook clips."""
    top, yb0, yb1, zt = sk_geom(p)
    hh = p.sk_stem + p.sk_tab + 2 * p.sk_fit
    return p.sk_screw_z0, zt - hh - p.sk_head - p.sk_screw_head / 2 - 2.5


def sk_front_y(p: P, z):
    """Front face of the Skadis base's back plate at height z (it thins toward the top)."""
    top, yb0, yb1, zt = sk_geom(p)
    yf = yb1 - p.sk_t1
    za, zb = -p.wall + 6.0, zt - 24.0
    return yb0 if z <= za else yf if z >= zb else yb0 + (yf - yb0) * (z - za) / (zb - za)


def sk_screw_cut(p: P, z, x=0.0):
    """A wall-screw hole through the back plate at height z: shank, 90 degree countersink, and room
    in front of it for the head."""
    top, yb0, yb1, zt = sk_geom(p)
    y = sk_front_y(p, z + p.sk_screw_head / 2) + p.sk_screw_sink     # deepest point of the face across the head
    r0, r1 = p.sk_screw_d / 2, p.sk_screw_head / 2
    cone = _tf(Manifold.cylinder(r1 - r0, r0, r1, 48), [[1, 0, 0, x], [0, 0, -1, y + (r1 - r0)], [0, 1, 0, z]])
    return cyl_y(p.sk_screw_d, yb0 - 1.0, yb1 + 1.0, x, z) + cone + cyl_y(p.sk_screw_head, yb0 - 1.0, y + 0.01, x, z)


def skadis_clip(p: P, x=0.0, grip=True):
    """Hook clip in place in a socket at X = x. It goes in from the front: the tab and stem pass
    through the socket and the head stops against the plate. Prints lying on its side. A ramp on the
    side that prints upward makes the stem wider than the socket next to the head, so the clip is
    pressed home and stays there; grip=False leaves it off, for the clearance checks."""
    top, yb0, yb1, zt = sk_geom(p)
    yf = yb1 - p.sk_t1
    zs = zt - p.sk_fit                                # top of the stem, just under the socket's ceiling
    h, st, tb = p.sk_head, p.sk_stem, p.sk_tab
    yt0 = yb1 + p.sk_board
    yt1 = yt0 + p.sk_tab_t
    c = 1.5
    prof = [(yf - h, zs + h), (yf, zs + h), (yf, zs), (yt1 - c, zs), (yt1, zs - c), (yt1, zs - st - tb + c),
            (yt1 - c, zs - st - tb), (yt0, zs - st - tb), (yt0, zs - st), (yf, zs - st),
            (yf, zs - st - tb - h), (yf - h, zs - st - tb - h)]
    clip = prism_yz(prof, x - p.sk_clip_w / 2, x + p.sk_clip_w / 2)
    if grip and p.sk_grip > 0:
        xs = x + p.sk_clip_w / 2
        clip += prism_xy([(xs - 0.01, yf), (xs + p.sk_grip, yf), (xs - 0.01, yb1)], zs - st + 0.6, zs - 0.6)
    return clip


def skadis_board(p: P, pattern=0, width=320.0, rows=(-2, 6)):
    """A piece of Skadis board behind a base, for the checks and previews: 5 mm thick with 5 x 15 mm
    slots. pattern 0 puts the hook row's slots at 0 and +-40 mm, pattern 1 at +-20 mm."""
    top, yb0, yb1, zt = sk_geom(p)
    zs0 = zt - p.sk_fit - p.sk_stem                   # the stem rests on the bottom of its slot
    b = box(-width / 2, width / 2, yb1, yb1 + 5.0, zs0 + rows[0] * 20.0 - 30.0, zs0 + rows[1] * 20.0 + 30.0)
    cuts = []
    for r in range(rows[0], rows[1] + 1):
        off = 20.0 * ((pattern + r) % 2)
        x = off - 40.0 * round(width / 80.0)
        while x < width / 2 - 5:
            if x > -width / 2 + 5:
                cuts.append(box(x - 2.5, x + 2.5, yb1 - 1, yb1 + 6, zs0 + r * 20.0, zs0 + r * 20.0 + 15.0))
            x += 40.0
    return b - union(cuts)


def sw_geom(p: P):
    """Shared positions for the swatch tray as it sits locked on a bay's roof: roof level, front and
    rear (Y) and half width."""
    # the tray is as long as fits inside a swatch housing, which is as deep as a sleeve
    yb = p.inner_d + p.back - p.swh_wall - 1.5 - p.sw_lid_gap - p.sw_lid_t - swh_shift(p)
    return p.inner_h + p.wall, p.flange_d + p.flange + 0.3, yb, p.foot_x[1]


def swh_shift(p: P):
    """How far forward the tray sits in a swatch housing compared with a tray locked on a roof."""
    return p.swh_front - (p.flange_d + p.flange + 0.3 - p.sw_lid_gap - p.sw_lid_t)


def sw_slots(p: P):
    """Y of the front face of each slot's leading rib."""
    R, y0, yb, hw = sw_geom(p)
    a, b = y0 + p.sw_front, yb - p.sw_front
    n = int((b - a - p.sw_rib) / p.sw_pitch)
    return [a + i * p.sw_pitch for i in range(n + 1)]       # n slots lie between n + 1 ribs


def swatch_tray(p: P):
    """Slotted tray for filament sample plates, modelled locked onto a bay's roof. Underneath it has
    a bay's feet, cut down to the height of the roof's ribs: two runners with the same lugs and the
    same snap pocket. It locks onto a roof or onto its own Skadis base. Prints as modelled,
    underside on the bed, without supports."""
    R, y0, yb, hw = sw_geom(p)
    fi, fo = p.foot_x
    zf = R + p.sw_floor
    ztop = zf + p.sw_wall_h
    body = box(-hw, hw, y0, yb, R, ztop)
    # underside: grooves for the roof's inner ribs, and the lugs that slide under its lips
    gi = fi - p.channel_clear - p.channel_t - 0.4
    dy, e = p.detent_y, 0.7
    relief = [(dy - p.lock_slide - 1.4, R - 0.01), (dy - p.lock_slide - 0.7, R + e), (dy - 2.7, R + e), (dy - 2.0, R - 0.01)]
    pocket = [(dy - 0.4, R - 0.01), (dy + 0.3, R + e), (dy + 2.7, R + e), (dy + 3.4, R - 0.01)]
    cuts, lugs = [], []
    for sx in (-1, 1):
        a, b = sorted((sx * gi, sx * fi))
        cuts.append(box(a, b, y0 - 1, yb + 1, R - 1, R + p.channel_h + 0.4))
        a, b = sorted((sx * fi, sx * fo))
        for cut in (relief, pocket):
            cuts.append(prism_yz(cut, a - 0.01, b + 0.01))
        for yl in p.lock_y:
            lug = [(-0.01, 0.0), (p.lock_w, 0.0), (p.lock_w, 0.6), (-0.01, p.lock_lug_h)]
            lugs.append(_tapered(lug, sx * fo, sx, R, yl, p.lock_len, p.lock_w, (-0.01, 0.0)))
    # the inside, then the ribs back in
    xi = 30.0 + p.sw_side
    assert hw - xi >= 2.0, "side walls too thin"
    cuts.append(box(-xi, xi, y0 + p.sw_front, yb - p.sw_front, zf, ztop + 1))
    m = union([body] + lugs) - union(cuts)
    ribs = []
    c = 0.8                                                   # lead-in at the top of each rib
    for y in sw_slots(p):
        prof = [(y, zf - 0.01), (y + p.sw_rib, zf - 0.01), (y + p.sw_rib, ztop - c), (y + p.sw_rib / 2 + 0.2, ztop),
                (y + p.sw_rib / 2 - 0.2, ztop), (y, ztop - c)]
        for sx in (-1, 1):
            a, b = sorted((sx * (xi + 0.01), sx * (xi - p.sw_rib_in)))
            ribs.append(prism_yz(prof, a, b))
    m += union(ribs)
    return m - union(sw_catch(p, 0.15))


def sw_catch(p: P, grow=0.0):
    """The lid's two snap ridges, in place on a closed lid. With `grow` they are the grooves they
    snap into, in the outside of the tray's long walls."""
    R, y0, yb, hw = sw_geom(p)
    zc = R + p.sw_floor + p.sw_wall_h - p.sw_lid_skirt + 2.0
    c, g = p.sw_lid_catch + grow, p.sw_lid_gap
    ym = (y0 + yb) / 2
    out = []
    for sx in (-1, 1):
        x = sx * (hw + g)
        pts = [(x + sx * 0.01, zc - c - grow), (x - sx * c, zc), (x + sx * 0.01, zc + c + grow)]
        out.append(_xz(pts, ym - p.sw_lid_catch_len / 2 - grow, ym + p.sw_lid_catch_len / 2 + grow))
    return out


def swatch_lid(p: P):
    """Optional lid for the swatch tray, modelled closed. It rests on top of the walls, a skirt comes
    down outside them, and a ridge inside each long side snaps into a groove in the wall. Prints
    upside down, its top on the bed, without supports."""
    R, y0, yb, hw = sw_geom(p)
    g, t = p.sw_lid_gap, p.sw_lid_t
    ztop = R + p.sw_floor + p.sw_wall_h
    zl = R + p.sw_floor + p.sw_plate_h + 1.0                  # underside of the lid's top, 1 mm over the plates
    m = box(-hw - g - t, hw + g + t, y0 - g - t, yb + g + t, ztop - p.sw_lid_skirt, zl + t)
    m -= box(-hw - g, hw + g, y0 - g, yb + g, ztop - p.sw_lid_skirt - 1, ztop)
    m -= box(-hw + 1.2, hw - 1.2, y0 + 1.2, yb - 1.2, ztop - 0.01, zl)
    return m + union(sw_catch(p))


def swh_geom(p: P):
    """Shared positions for the swatch housing standing on a roof at the tray's roof level: half
    width of its body, underside of the body, level of its inside floor, level of its roof (where
    a bay's feet stand), and how far forward the tray sits inside it compared with a tray locked
    on that roof."""
    R, y0, yb, hw = sw_geom(p)
    half = p.inner_w / 2 + p.wall                            # a sleeve's body; the flange stands out from it
    zb = R + p.foot_h
    zi = zb + p.swh_wall
    lid_top = p.sw_floor + p.sw_plate_h + 1.0 + p.sw_lid_t
    zt = zi + lid_top + p.swh_head + p.swh_wall
    return half, zb, zi, zt, swh_shift(p)


def swatch_housing(p: P):
    """Open-fronted housing for the swatch tray: a low sleeve, as wide and as deep as a bay's, with
    the same flange round its mouth, the same feet below and the same roof on top. It locks onto
    whatever a bay locks onto and a bay locks onto it. The tray, with or without its lid, slides in
    from the front on its flat underside and snaps over a bump in the floor. Prints standing on its
    back, mouth up, like a sleeve, without supports."""
    R, y0, yb, hw = sw_geom(p)
    half, zb, zi, zt, shift = swh_geom(p)
    fi, fo = p.foot_x
    w, f = p.swh_wall, p.flange
    y_end = p.inner_d + p.back
    cw = fo + p.lock_w + p.swh_side                           # half width of the inside
    parts = [box(-half, half, 0.0, y_end, zb, zt), box(-half - f, half + f, 0.0, p.flange_d, zb - f, zt + f)]
    # 45 degree chamfer behind the flange, as on a sleeve
    parts.append(Manifold.batch_hull([box(-half - f, half + f, p.flange_d - 0.01, p.flange_d, zb - f, zt + f),
                                      box(-half, half, p.flange_d + f - 0.01, p.flange_d + f, zb, zt)]))
    # a bay's feet
    toe = y0 - p.foot_front
    foot_poly = [(p.foot_front, zb), (p.foot_front, R + toe), (y0, R), (y_end, R), (y_end, zb)]
    dy, e = p.detent_y, 0.7
    relief = [(dy - p.lock_slide - 1.4, R - 0.01), (dy - p.lock_slide - 0.7, R + e), (dy - 2.7, R + e), (dy - 2.0, R - 0.01)]
    pocket = [(dy - 0.4, R - 0.01), (dy + 0.3, R + e), (dy + 2.7, R + e), (dy + 3.4, R - 0.01)]
    cuts = []
    for sx in (-1, 1):
        a, b = sorted((sx * fi, sx * fo))
        parts.append(prism_yz(foot_poly, a, b))
        for cut in (relief, pocket):
            cuts.append(prism_yz(cut, a - 0.01, b + 0.01))
        cuts.append(box(a + p.foot_web, b - p.foot_web, y0 + 1.0, y_end + 1, R + p.foot_sole, zb))
        for yl in p.lock_y:
            lug = [(-0.01, 0.0), (p.lock_w, 0.0), (p.lock_w, 0.6), (-0.01, p.lock_lug_h)]
            parts.append(_tapered(lug, sx * fo, sx, R, yl, p.lock_len, p.lock_w, (-0.01, 0.0)))
    parts += seat(p, zt, y0 + 0.2, y_end)
    cuts.append(box(-cw, cw, -1.0, y_end - w, zi, zt - w))
    nw, nd = p.swh_notch
    cuts.append(Manifold.cylinder(zt - zb + 2 * f + 2, nw / 2, nw / 2, 64).scale([1, nd / (nw / 2), 1]).translate([0, 0, zb - f - 1]))
    m = union(parts) - union(cuts)
    # bumps the tray's own snap pockets drop over when it is home
    td = dy + shift
    bump = [(td, zi - 0.01), (td + p.bump_h, zi + p.bump_h), (td + 3.0 - p.bump_h, zi + p.bump_h), (td + 3.0, zi - 0.01)]
    for sx in (-1, 1):
        a, b = sorted((sx * (fi + 0.5), sx * (fo - 0.5)))
        m += prism_yz(bump, a, b)
    return m



def swb_geom(p: P):
    """Shared positions for the swatch tray's Skadis base, in the tray's coordinates: half width,
    front and rear faces of its back plate, the bottom of its sockets, socket height."""
    R, y0, yb, hw = sw_geom(p)
    half = p.swb_plate_half                                   # the cheeks stand outside the hooks at +-40
    assert half - p.swb_cheek >= max(p.sk_x) + p.sk_clip_w / 2 + 0.7
    # the tray is set down lock_slide behind its place, in front of the heads of the hook clips
    yf = yb + p.lock_slide + p.sk_head + 1.0 + p.sw_lid_gap + p.sw_lid_t
    hh = p.sk_stem + p.sk_tab + 2 * p.sk_fit
    return half, yf, yf + p.sk_t1, R + p.swb_sock_z, hh


def swatch_base(p: P):
    """A small shelf for the swatch tray that hangs on a Skadis board or screws to a wall. The tray
    locks onto it as onto a bay's roof. A low back plate stands against the board behind the tray,
    with the same five hook sockets as the bay's Skadis base, so it hangs on either row of slots:
    three hooks at 0 and +-40 mm, or two at +-20. Two cheeks beside the tray carry the shelf back to the plate.
    Prints as modelled, underside on the bed, without supports."""
    R, y0, yb, hw = sw_geom(p)
    half, yf, yr, zs, hh = swb_geom(p)
    z0 = R - p.base_t
    f = p.flange
    front = -6.0
    ztop = zs + hh + p.sk_head + 2.5
    parts = []
    rail = p.foot_x[0] - p.channel_clear - p.channel_t - 3.0
    stop = [(0.0, R - 0.01), (0.0, R + f), (p.flange_d, R + f), (p.flange_d + f, R - 0.01)]
    cheek = [(yf - p.swb_cheek_len, R - 0.01), (yf + 0.01, R - 0.01), (yf + 0.01, ztop), (yf - 6.0, ztop)]
    for sx in (-1, 1):
        a, b = sorted((sx * rail, sx * half))
        parts.append(box(a, b, front, yf + 0.01, z0, R))
        parts.append(prism_yz(stop, a, b))                    # stands in for the flange of a bay
        a, b = sorted((sx * (half - p.swb_cheek), sx * half))
        parts.append(prism_yz(cheek, a, b))
    for y in (front + 9.0, 75.0, 150.0, yf - 9.0):
        parts.append(box(-half, half, y - 9.0, y + 9.0, z0, R))
    parts += seat(p, R, y0 + 0.2, yb)
    parts.append(box(-p.swb_plate_half, p.swb_plate_half, yf, yr, z0, ztop))
    m = union(parts)
    hwk = p.sk_clip_w / 2 + p.sk_fit
    for x in p.sk_x:
        m -= box(x - hwk, x + hwk, yf - 1.0, yr + 1.0, zs, zs + hh)
    # two wall screws, outside the sockets
    r0, r1 = p.sk_screw_d / 2, p.sk_screw_head / 2
    for sx in (-1, 1):
        x, z, y = sx * p.swb_screw_x, zs + hh / 2, yf + p.sk_screw_sink
        m -= cyl_y(p.sk_screw_d, yf - 1.0, yr + 1.0, x, z)
        m -= _tf(Manifold.cylinder(r1 - r0, r0, r1, 48), [[1, 0, 0, x], [0, 0, -1, y + (r1 - r0)], [0, 1, 0, z]])
        m -= cyl_y(p.sk_screw_head, yf - 1.0, y + 0.01, x, z)
    return m


def swatch_clip(p: P, x, grip=False):
    """A Skadis hook clip in one of the swatch base's sockets."""
    top, yb0, yb1, zt = sk_geom(p)
    half, yf, yr, zs, hh = swb_geom(p)
    return skadis_clip(p, x, grip).translate([0, yr - yb1, zs + hh - zt])


def swatch_board(p: P, pattern=0):
    """A piece of Skadis board behind the swatch base, placed so that the sockets meet a row of
    slots. pattern 0 puts that row's slots at 0 and +-40 mm, pattern 1 at +-20 mm."""
    top, yb0, yb1, zt = sk_geom(p)
    half, yf, yr, zs, hh = swb_geom(p)
    return skadis_board(p, pattern, 200.0, (-3, 3)).translate([0, yr - yb1, zs + hh - zt])



def mag_z(p: P):
    # magnet centre: mag_wall above the bottom of the sleeve's tab, and the same below the top of the door's stop
    return p.inner_h - p.mag_tab_h + p.mag_wall + p.mag_d / 2


def mag_tabs(p: P):
    """Two tabs hanging from the roof inside the mouth, each with a magnet pocket in the face that
    looks out at the door. That face is the stop the closed door lands on. The back of each tab
    slopes at lug_slope_deg, so it prints mouth-up without supports."""
    H = p.inner_h
    y0 = p.mag_y + p.mag_hair
    run = math.tan(math.radians(p.lug_slope_deg))
    poly = [(y0, H + 0.01), (y0, H - p.mag_tab_h), (y0 + p.mag_tab_t, H - p.mag_tab_h),
            (y0 + p.mag_tab_t + p.mag_tab_h * run, H + 0.01)]
    return [prism_yz(poly, sx * p.mag_x - p.mag_tab_w / 2, sx * p.mag_x + p.mag_tab_w / 2) for sx in (-1, 1)]


# ------------------------------------------------------------------ door

def gasket_path(p: P, half_w, shift=0.0):
    """Ring cross-section following the gasket centreline (moved outward by shift), 2*half_w wide."""
    o = p.gasket_offset + shift
    x0, x1, z0, z1 = -p.inner_w / 2 - o, p.inner_w / 2 + o, -o, p.inner_h + o
    outer = rrect(x0 - half_w, x1 + half_w, z0 - half_w, z1 + half_w, p.gasket_r + shift + half_w)
    inner = rrect(x0 + half_w, x1 - half_w, z0 + half_w, z1 - half_w, p.gasket_r + shift - half_w)
    return outer - inner


def door(p: P):
    W, H = p.inner_w, p.inner_h
    yi = -p.door_gap                      # inner face
    yo = -(p.door_gap + p.door_t)         # outer face
    half = p.inner_w / 2 + p.land - p.door_side_clear
    top = H + p.land
    plate_bottom = -p.land - 0.5

    outline = rrect(-half, half, plate_bottom, top, p.r_in + p.land)
    for x0, x1 in p.door_tabs:            # hinge knuckles with the stop heel below
        outline += CrossSection.square([x1 - x0, plate_bottom + 1 - p.heel_bottom]).translate([x0, p.heel_bottom])
    d = prism_xz(outline, yo, yi)
    # Inside the edge band the door is a thin panel. A thick slab curls off the bed as its upper
    # layers shrink; a thin one bends with the bed and stays stuck, and the ribs added below make
    # it stiff again. The spool rolls on this panel when the door is open.
    yp = yi - p.panel_drop
    inset = p.rib_side_clear + p.rib_t    # the panel runs out to the inner faces of the side ribs
    d -= prism_xz(rrect(-W / 2 + inset, W / 2 - inset, inset, H - inset, 2.0), yp, yi + 1)

    # the sleeve lugs need the door cut away in front of them
    for x0, x1 in p.sleeve_lugs:
        d -= box(x0 - p.hinge_x_clear, x1 + p.hinge_x_clear, yo - 1, yi + 1,
                 p.heel_bottom - 1, p.lug_bottom + p.knuckle + 0.7)

    add = []
    # heel pad: the face that meets the flange underside when the door is open
    for x0, x1 in p.door_tabs:
        add.append(box(x0, x1, yi - 0.01, yi + p.heel_pad, p.heel_bottom, p.hinge_z - 1.0))
    # side ribs
    rx1 = p.rib_x1
    rib_top = H - p.stop_top_clear
    for sx in (-1, 1):
        a, b = sorted((sx * rx1, sx * (rx1 - p.rib_t)))
        add.append(box(a, b, yi - 0.01, yi + p.rib_h, 1.0, rib_top))
    # ramp near the hinge
    drop = open_surface_drop(p)
    add.append(prism_yz([(yp - 0.01, 0.6), (yi + drop, 0.6), (yp - 0.01, p.ramp_len)],
                        -p.ramp_w / 2, p.ramp_w / 2))
    # box behind the finger pull
    pz1 = rib_top
    pz0 = pz1 - p.pull_h
    bx = p.body_x
    add.append(box(-bx, bx, yp - 0.01, yp + p.stop_h, p.pull_z0, pz1))
    # spool stop on top of the block. The spool arrives with the energy of its roll down from the bay
    # floor, so a stop no taller than that drop gets rolled over. Its face is the outline of a spool
    # at rest, so the rims land on a curve instead of a corner.
    R = p.stop_r
    zc = p.pull_z0 - math.sqrt(R ** 2 - (R - p.stop_h) ** 2)
    z_top = zc + math.sqrt(R ** 2 - (R - p.stop_rise) ** 2)
    face = [(yp + R - math.sqrt(R ** 2 - (z - zc) ** 2), z) for z in np.linspace(p.pull_z0, z_top, 24)]
    add.append(prism_yz([(yp + p.stop_h - 0.01, p.pull_z0)] + face
                        + [(yp + p.stop_rise, z_top + p.stop_flat), (yp + p.stop_h - 0.01, pz1)], -bx, bx))
    # two rails down the middle join the ramp to the hygrometer collar; they are as tall as the collar
    for sx in (-1, 1):
        a, b = sorted((sx * (p.rail_x - p.rail_t / 2), sx * (p.rail_x + p.rail_t / 2)))
        add.append(box(a, b, yp - 0.01, yi + p.hygro_collar, 10.0, p.hygro_z - 15.0))
    d = d + union(add)

    # finger pull: opens on the outer face, undercut at 45 degrees along its upper edge
    cav_back = yo + p.pull_depth
    cz0, cz1 = pz0 + p.pull_wall, pz1 - p.pull_wall
    under = 8.0
    fx0, fx1 = -p.pull_w / 2, p.pull_w / 2
    d -= prism_yz([(yo - 1, cz0), (cav_back, cz0), (cav_back, cz1), (yo + under, cz1), (yo - 1, cz1 - under - 1)],
                  fx0, fx1)
    # hygrometer: pushed in from the front, sensing the bay through the open back of the bore
    d += cyl_y(p.hygro_bore + 2 * p.hygro_collar_t, yp - 0.01, yi + p.hygro_collar, 0, p.hygro_z)
    d -= cyl_y(p.hygro_bore, yo - 1, yi + 30, 0, p.hygro_z)
    d -= _tf(Manifold.cylinder(p.hygro_lead + 0.01, p.hygro_bore / 2 + p.hygro_lead + 0.01, p.hygro_bore / 2, circular_segments=180),
             [[1, 0, 0, 0], [0, 0, 1, yo - 0.01], [0, -1, 0, p.hygro_z]])
    # Sample plate pocket. The lower edge is undercut at 45 degrees and takes the plate's bevelled toe;
    # the upper edge has a small lip at the face that the plate's spring fingers click behind. With the
    # door printed face down both are shapes that only step back as they rise, so neither needs support.
    D = p.sample_t + p.sample_sag
    zb, zt, lp = p.sample_z0, p.sample_z0 + p.sample_h, p.sample_lip
    d -= prism_yz([(yo - 1, zb), (yo, zb), (yo + D, zb - D), (yo + D, zt), (yo + 0.4 + lp, zt),
                   (yo + 0.4, zt - lp), (yo - 1, zt - lp)], -p.sample_w / 2, p.sample_w / 2)
    # fingernail scoop above the middle of the pocket: as deep as the pocket, sloping out to the face
    d -= prism_yz([(yo - 1, zt - lp - 0.01), (yo + D, zt - lp - 0.01), (yo + D, zt + 3.0), (yo, zt + 3.0 + D),
                   (yo - 1, zt + 3.0 + D)], -p.sample_nail / 2, p.sample_nail / 2)
    # gasket groove
    d -= prism_xz(gasket_path(p, p.groove_w / 2), yi - p.groove_depth, yi + 1)
    # yoke arm pivots: a filament pin goes in through the rib, through the arm, into the pull box
    py, pz = p.door_pin
    # The pin is pressed into the side rib on one side of the arm and into a thin tab on the other,
    # so the arm cannot slide off it. The tab stands outboard of the handle block's side face, in
    # space made by thinning the arm's end, so it takes nothing from the spool's side play. A pivot
    # set further into the bay than the rib is tall gets an ear that grows out of the rib.
    y_rib = yi + p.rib_h
    half = p.ear_r + (py + p.ear_r - y_rib)
    ear = [(y_rib - 0.01, pz - half), (py + p.ear_r, pz - p.ear_r), (py + p.ear_r, pz + p.ear_r), (y_rib - 0.01, pz + half)]
    for sx in (-1, 1):
        a, b = sorted((sx * (rx1 - p.rib_t), sx * rx1))
        if py + p.ear_r > y_rib:
            d += prism_yz(ear, a, b)
        d -= cyl_x(p.door_pin_press, a - 0.1, b + 0.1, py, pz)
        a, b = sorted((sx * bx, sx * (bx + p.pin_tab_t)))
        d += prism_yz([(yp - 0.01, pz - 6.0), (py + 1.5, pz - 6.0), (py + 4.0, pz - 3.5), (py + 4.0, pz + 3.5),
                       (py + 1.5, pz + 6.0), (yp - 0.01, pz + 6.0)], a, b)
        d -= cyl_x(p.door_pin_press, a - 0.1, b + 0.1, py, pz)
    # Magnets, in the top of the spool stop. Each sits in a flat face that looks into the bay and
    # meets one of the sleeve's roof tabs. The stop's sloping top is filled in up to that face and
    # cut away beyond it, down to the level of the stop's crest, so the door swings clear of the tab.
    assert p.mag_y - p.mag_depth >= cav_back + 1.5, "magnet pocket too close to the finger pull"
    assert mag_z(p) + p.mag_d / 2 + 0.8 <= pz1 + 0.01, "magnet pocket too close to the top of the stop"
    hw = p.mag_tab_w / 2 + p.mag_notch_clear
    for sx in (-1, 1):
        x0, x1 = sx * p.mag_x - hw, sx * p.mag_x + hw
        d += box(x0, x1, yp + p.stop_h - 0.5, p.mag_y, z_top, pz1)
        d -= box(x0, x1, p.mag_y, yp + p.stop_rise + 5.0, z_top + p.stop_flat + 0.2, H + 5.0)
        d -= cyl_y(p.mag_d, p.mag_y - p.mag_depth, p.mag_y + 1, sx * p.mag_x, mag_z(p))
    d -= cyl_x(p.pin_hole, -80, 80, p.hinge_y, p.hinge_z)
    d -= pin_leads(p, p.door_tabs, p.hinge_y, p.hinge_z)
    return d


def open_surface_drop(p: P):
    """How far below the bay floor the door's inner face sits when open 90 degrees."""
    return -(p.hinge_z + (-p.door_gap - p.hinge_y))


def gasket(p: P):
    yi = -p.door_gap
    floor = yi - p.groove_depth
    base = prism_xz(gasket_path(p, p.gasket_base_w / 2), floor, floor + p.gasket_base_h)
    # A thin lip leaning 45 degrees outward. A solid upright fin has to be crushed to close the door,
    # which takes far more force than two small magnets give and bows the door between them; a
    # leaning lip only has to bend. It is built in thin steps, the way it prints.
    y0 = floor + p.gasket_base_h
    rise = (yi - y0) + p.door_gap + p.lip_squeeze
    n = max(1, round(rise / 0.1))
    dy = rise / n
    half = p.lip_t / math.sin(math.radians(45)) / 2
    lip = [prism_xz(gasket_path(p, half, p.lip_root + (i + 0.5) * dy), y0 + i * dy - 0.01, y0 + (i + 1) * dy)
           for i in range(n)]
    return base + union(lip)


def hygro_seal(p: P):
    """TPU ring for the hygrometer, in print position: flange on the bed, sleeve standing up.
    Stretch it over the body up to the bezel, then push the hygrometer into the door."""
    ri = (p.hygro_body_d - p.hseal_grip) / 2
    flange = Manifold.cylinder(p.hseal_flange_t, p.hygro_bezel_d / 2, circular_segments=180)
    sleeve_ = Manifold.cylinder(p.hseal_flange_t + p.hseal_h, ri + p.hseal_wall, circular_segments=180)
    return flange + sleeve_ - Manifold.cylinder(20, ri, circular_segments=180).translate([0, 0, -1])


# ------------------------------------------------------------------ yoke

def arm(p: P, a, b, side=1):
    """One flat arm between pivot points a and b (each a (Y, Z) pair). side=+1 is the +X arm."""
    (y0, z0), (y1, z1) = a, b
    ang = math.atan2(z1 - z0, y1 - y0)
    r = p.arm_h / 2
    pts = [(y1 + r * math.cos(t), z1 + r * math.sin(t)) for t in np.linspace(ang - math.pi / 2, ang + math.pi / 2, 19)]
    pts += [(y0 + r * math.cos(t), z0 + r * math.sin(t)) for t in np.linspace(ang + math.pi / 2, ang + 3 * math.pi / 2, 19)]
    x0, x1 = sorted((side * p.arm_x0, side * p.arm_x1))
    m = prism_yz(pts, x0, x1)
    # Both ends are open hooks: a mouth runs from the hole out through the arm's lower edge, so the
    # arm lifts off its two pins. The wedge comes out for refilling, and a broken arm can be swapped
    # without touching the pins (which are glued into the door). With the door open the arms carry
    # its weight and the spool's, pulling along their length. A hook opens under that pull, because
    # the load has to go round the hole through the strip above it, so that strip is made taller at
    # both ends: a little at the wedge, much more at the door, where the arm is only 1 mm thick.
    # The straps are on the upper edge, which faces away from the door all through the swing.
    dy, dz = math.sin(ang), -math.cos(ang)            # square to the arm, towards its lower edge
    for (yc, zc), sgn, hs in ((b, 1.0, p.hook_strap), (a, -1.0, p.door_hook_strap)):
        strap = [(-12.0 - hs, -r + 0.01), (-9.0, -r - hs), (1.5, -r - hs), (r - 0.2, -1.5), (r - 0.2, 0.0), (-12.0 - hs, 0.0)]
        pts2 = [(yc + sgn * math.cos(ang) * u + dy * v, zc + sgn * math.sin(ang) * u + dz * v) for u, v in strap]
        m += prism_yz(pts2 if sgn > 0 else pts2[::-1], x0, x1)
    for y, z in (a, b):
        m -= cyl_x(p.arm_hole, x0 - 1, x1 + 1, y, z)
    # the door end is thinner on its inboard face, to pass between the side rib and the door's pivot tab
    ring = [(y0 + p.arm_end_r * math.cos(t), z0 + p.arm_end_r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 49)[:-1]]
    c0, c1 = sorted((side * (p.arm_x0 - 0.5), side * (p.arm_x1 - p.arm_end_t)))
    m -= prism_yz(ring, c0, c1)
    n = p.arm_neck / 2
    far = r + 1.0
    for (yc, zc), sgn in ((b, 1.0), (a, -1.0)):       # sgn: +1 at the wedge end, -1 at the door end
        ty, tz = sgn * math.cos(ang), sgn * math.sin(ang)   # u points at the arm's tip, away from its middle

        def local(uv):                                # u along the arm from the pin, v towards the lower edge
            pts = [(yc + ty * u + dy * v, zc + tz * u + dz * v) for u, v in uv]
            return pts if sgn > 0 else pts[::-1]

        # mouth, with a lead-in at the edge so the pin finds it
        m -= prism_yz(local([(-n, 0), (n, 0), (n, r - 1.2), (n + 0.6, r + 0.01), (n + 0.6, far),
                             (-n - 0.6, far), (-n - 0.6, r + 0.01), (-n, r - 1.2)]), x0 - 1, x1 + 1)
        # The mouth is narrower than the pin, so the jaw towards the middle of the arm is cut free as
        # a spring finger by a slit behind it: it bends into the slit as the pin snaps past. Opening
        # the door pulls on the solid jaws at the arm's two tips; the fingers only carry the light
        # push that slides the wedge home.
        u1 = -(p.arm_hole / 2 + p.hook_finger)
        m -= prism_yz(local([(u1 - p.hook_slit, -2.5), (u1, -2.5), (u1, far), (u1 - p.hook_slit, far)]), x0 - 1, x1 + 1)
    return m


def wedge_stops(p: P):
    """Bumps on the side walls that stop the wedge when the door is open. Their rear face is the
    45 degree plane Z = Y - k - 1, parallel to the wedge's own face and 1 mm under it, so it prints
    mouth-up without supports and presses the wedge down onto the floor as well as back."""
    _, k = wedge_profile(p)
    kf = k + yoke_at(p, p.open_stop_deg)[2] + 1.0
    z0, z1 = p.stop_z
    tri = [(kf + z0, z0), (kf + z1, z1), (kf + z0, z1)]
    xw = p.inner_w / 2
    return [prism_yz(tri, *sorted((sx * (xw - p.stop_w), sx * (xw + 0.01)))) for sx in (-1, 1)]


def wedge_profile(p: P):
    """(Y, Z) outline of the wedge with the door closed. Its sloped face is a 45 degree plane
    that sits just behind the largest spool."""
    R = p.spool_d_max / 2
    yc, zc = -p.door_gap + R, R           # spool centre when it rests against the door
    k = yc - zc + math.sqrt(2) * (R + p.wedge_spool_clear)   # face is the line Z = Y - k
    back = p.inner_d - p.wedge_back_clear
    zf = p.wedge_floor_clear
    toe = 2.0
    return [(k + toe, zf), (back, zf), (back, p.wedge_h), (k + p.wedge_h, p.wedge_h), (k + toe, toe)], k


def wedge(p: P):
    """Desiccant box that sits in the back-bottom corner and pushes the spool out."""
    prof, k = wedge_profile(p)
    bx, w = p.body_x, p.wedge_wall
    back = p.inner_d - p.wedge_back_clear
    zf = p.wedge_floor_clear
    body = prism_yz(prof, -bx, bx)
    # cavity: same shape set in by the wall thickness, open at the top
    kin = k + w * math.sqrt(2)
    cav = [(kin + zf + w, zf + w), (back - w, zf + w), (back - w, p.wedge_h + 1),
           (kin + p.wedge_h + 1, p.wedge_h + 1)]
    wy, wz = p.wedge_pin
    m = body - prism_yz(cav, -bx + w, bx - w)
    for sx in (-1, 1):
        # solid boss for the arm pin
        a, b = sorted((sx * (bx - p.arm_pin_depth - 1.5), sx * (bx - 0.01)))
        boss = prism_yz([(wy - 6, zf), (wy + 6, zf), (wy + 6, wz + 6), (wy - 6, wz + 6)], a, b) ^ body
        m += boss
        # the pin hole goes right through the boss, so a pin that snaps off flush can be pushed
        # on into the wedge with the next piece of filament
        a, b = sorted((sx * (bx - p.arm_pin_depth - 1.6), sx * (bx + 0.1)))
        m -= cyl_x(p.arm_pin_press, a, b, wy, wz)
        # skid below the arm keeps the wedge centred between the walls; it starts behind the sloped face
        # (45 degree underside: clears the rounded floor corner and prints without supports)
        xo = p.inner_w / 2 - 0.4
        pts = [(bx - 0.01, zf), (xo, zf + xo - bx), (xo, 17.0), (bx - 0.01, 17.0)]
        pts = [(sx * x, z) for x, z in pts]
        if sx < 0:
            pts = pts[::-1]
        m += prism_xz(CrossSection([pts]), k + 17.0 + 1.0, back)
        # nose: the front of the skid runs forward and up to a face on the plane Z = Y - k - 1, which
        # is what lands on the sleeve's stop bumps when the door is open
        nose = [(bx - 0.01, zf), (xo, zf + xo - bx), (xo, p.skid_nose_z), (bx - 0.01, p.skid_nose_z)]
        nose = [(sx * x, z) for x, z in nose]
        if sx < 0:
            nose = nose[::-1]
        a, b = sorted((sx * (bx - 0.02), sx * (xo + 0.01)))
        under = prism_yz([(k + 1.0, 0.0), (k + 1.0 + p.skid_nose_z + 1.0, p.skid_nose_z + 1.0), (k + 40.0, p.skid_nose_z + 1.0), (k + 40.0, 0.0)], a, b)
        m += prism_xz(CrossSection([nose]), k + 1.0, k + 30.0) ^ under
        # keeper: a wall standing on the skid outboard of the arm, so the arm's hook sits in a slot
        # and cannot slide off the end of the pin. The pin goes in from outside, through the keeper,
        # across the slot and into the boss, so it is held at both ends. The slot is open at the top:
        # the arm still lifts off the pin through its hook.
        a, b = sorted((sx * (p.arm_x1 + p.keeper_gap), sx * xo))
        m += prism_yz([(wy - 6, 17.0 - 0.01), (wy + 6, 17.0 - 0.01), (wy + 6, wz + 3.0), (wy + 3, wz + 6.0),
                       (wy - 3, wz + 6.0), (wy - 6, wz + 3.0)], a, b)
        a, b = sorted((sx * (bx - 0.1), sx * (xo + 0.1)))
        m -= cyl_x(p.arm_pin_press, a, b, wy, wz)
    # Vents. The sloped face looks straight at the spool, so most of the openings go there: slots
    # running up the slope, so each one closes with a bridge only as wide as the slot.
    s, pitch = p.vent_slot, p.vent_slot + p.vent_bar
    toe = prof[-1][1]
    xmax = bx - p.arm_pin_depth - 3.0
    n = int((2 * xmax + p.vent_bar) // pitch)
    x0 = -(n * pitch - p.vent_bar) / 2
    cuts = []
    rows = []
    for za, zb in ((toe + 2.0, p.vent_band[0]), (p.vent_band[1], p.wedge_h - 4.0)):
        nr = max(1, round((zb - za + p.vent_tie) / (p.vent_seg + p.vent_tie)))
        seg = (zb - za - (nr - 1) * p.vent_tie) / nr
        rows += [(za + j * (seg + p.vent_tie), za + j * (seg + p.vent_tie) + seg) for j in range(nr)]
    for za, zb in rows:
        slab = [(k + za - 0.3, za), (kin + za + 0.3, za), (kin + zb + 0.3, zb), (k + zb - 0.3, zb)]
        cuts += [prism_yz(slab, x0 + i * pitch, x0 + i * pitch + s) for i in range(n)]
    # upright slots in both side walls, above the arms and skids
    y = kin + 22.0 + 6.0
    while y + s < back - w - 2.0:
        zt = min(p.wedge_h - 4.0, y - kin - 1.5)
        if wy - 6.5 < y + s and y < wy + 6.5:
            y += pitch                     # no slots over the solid pin boss: they would only be blind
            continue                       # grooves, and one of them ran straight across the pin hole
        for sx in (-1, 1):
            a, b = sorted((sx * (bx - w - 0.3), sx * (bx + 0.3)))
            cuts.append(box(a, b, y, y + s, 22.0, zt))
        y += pitch
    m = m - union(cuts)
    # lid catch: a small ridge inside the back wall (45 degree underside, prints without supports),
    # and a notch beside it in the top of the wall to get a fingernail under the lid
    top, yw = p.wedge_h, back - w
    ridge = [(yw + 0.01, top - 0.2), (yw - p.lid_snap, top - 0.2 - p.lid_snap), (yw - p.lid_snap, top - 0.4 - p.lid_snap),
             (yw + 0.01, top - 0.4 - 2 * p.lid_snap)]
    m += prism_yz(ridge, -p.lid_snap_w / 2, p.lid_snap_w / 2)
    m -= box(p.lid_snap_w / 2 + 5.0, p.lid_snap_w / 2 + 17.0, yw - 0.01, back + 0.01, top - 1.6, top + 1)
    return m


def bin_profile(p: P):
    """(Y, Z) outline of the roof bin and k, where its sloped face is the plane Z = k - Y: the
    mirror image of the wedge's face, just above the largest spool resting against the door."""
    R = p.spool_d_max / 2
    yc, zc = -p.door_gap + R, R
    k = yc + zc + math.sqrt(2) * (R + p.bin_spool_clear)
    top, back = p.inner_h - p.bin_rim_gap - p.bin_lid_t, p.inner_d - p.bin_back_clear
    yf = k - top + p.bin_front             # upright front wall
    zb = k - back + p.bin_bottom           # flat bottom
    return [(yf, top), (back, top), (back, zb), (k - zb, zb), (yf, k - yf)], k


def bin_half(p: P):
    """Half width of the roof bin's body; the flanges stand out from it over the ledges."""
    return p.inner_w / 2 - p.bin_ledge_w - 0.5


def bin_ledges(p: P, y_end):
    """Two ledges in the sleeve's roof corners. They run front to back, so with the sleeve printed
    mouth up they are plain upright strips on the side walls."""
    prof, k = bin_profile(p)
    W, lt = p.inner_w, p.bin_ledge_t
    z1 = prof[0][1] - p.bin_flange_t
    y0 = prof[0][0] - 3.0
    yr = prof[0][0] + 6.0                  # detent ridge, ramped both ways
    d = p.bin_detent
    parts = []
    for sx in (-1, 1):
        a, b = sorted((sx * (W / 2 - p.bin_ledge_w), sx * (W / 2 + 0.01)))
        parts.append(box(a, b, y0, y_end, z1 - lt, z1))
        parts.append(prism_yz([(yr - 0.5 - d, z1 - 0.01), (yr - 0.5, z1 + d), (yr + 0.5, z1 + d), (yr + 0.5 + d, z1 - 0.01)], a, b))
    return parts


def roof_bin(p: P):
    """Second desiccant container, for the back corner under the roof. Fill it, click its lid on,
    then slide it back along the ledges until it drops over the detents; hook a finger behind the
    tab under its front edge to pull it out."""
    prof, k = bin_profile(p)
    hx, w = bin_half(p), p.wedge_wall
    top, back = prof[0][1], prof[1][0]
    yf, zb = prof[0][0], prof[2][1]
    kin = k + w * math.sqrt(2)             # inner side of the sloped wall
    m = prism_yz(prof, -hx, hx)
    m -= prism_yz([(yf + w, top + 1), (back - w, top + 1), (back - w, zb + w), (kin - zb - w, zb + w), (yf + w, kin - yf - w)],
                  -hx + w, hx - w)
    xo, ft = p.inner_w / 2 - p.bin_side_clear, p.bin_flange_t
    zf = top - ft
    yr = yf + 6.0
    c = 0.15
    for sx in (-1, 1):
        # flange, its top outer corner cut back to clear the sleeve's rounded roof corner
        pts = [(hx - 0.01, top), (xo - 1.4, top), (xo, top - 1.4), (xo, zf), (hx - 0.01, zf)]
        pts = [(sx * x, z) for x, z in pts]
        if sx > 0:
            pts = pts[::-1]
        fl = prism_xz(CrossSection([pts]), yf, back)
        a, b = sorted((sx * (hx - 0.02), sx * (xo + 0.1)))
        d = p.bin_detent + c
        fl -= prism_yz([(yr - 0.5 - c - d, zf - 0.01), (yr - 0.5 - c, zf + d), (yr + 0.5 + c, zf + d), (yr + 0.5 + c + d, zf - 0.01)], a, b)
        # the rear end is bevelled underneath so it rides up over the detent on the way in
        fl -= prism_yz([(back - 1.0, zf - 0.01), (back + 0.01, zf - 0.01), (back + 0.01, zf + 1.0)], a, b)
        m += fl
    # finger tab under the front wall
    m += box(-15.0, 15.0, yf, yf + 1.2, top - p.bin_front - p.bin_tab, top - p.bin_front + 0.01)
    # vents: slots running up the sloped face, as on the wedge
    s_, pitch = p.vent_slot, p.vent_slot + p.vent_bar
    n = int((2 * (hx - 4.0) + p.vent_bar) // pitch)
    x0 = -(n * pitch - p.vent_bar) / 2
    za, z_end = zb + 3.0, top - p.bin_front - 3.0
    nr = max(1, round((z_end - za + p.vent_tie) / (p.vent_seg + p.vent_tie)))
    seg = (z_end - za - (nr - 1) * p.vent_tie) / nr
    cuts = []
    for j in range(nr):
        z0 = za + j * (seg + p.vent_tie)
        z1 = z0 + seg
        slab = [(k - z0 - 0.3, z0), (kin - z0 + 0.3, z0), (kin - z1 + 0.3, z1), (k - z1 - 0.3, z1)]
        cuts += [prism_yz(slab, x0 + i * pitch, x0 + i * pitch + s_) for i in range(n)]
    m = m - union(cuts)
    # lid catches: a ridge inside the front wall and one inside the back wall, 45 degrees on both
    # faces so they print either way up, and a notch in the back wall to get a fingernail under the lid
    sn, hw = p.lid_snap, p.lid_snap_w / 2
    for yw, sg in ((yf + w, 1), (back - w, -1)):
        m += prism_yz([(yw - sg * 0.01, top - 0.2), (yw + sg * sn, top - 0.2 - sn), (yw + sg * sn, top - 0.4 - sn),
                       (yw - sg * 0.01, top - 0.4 - 2 * sn)], -hw, hw)
    m -= box(hw + 5.0, hw + 17.0, back - w - 0.01, back + 0.01, top - 1.6, top + 1)
    return m


def bin_lid(p: P):
    """Lid for the roof bin: a solid plate on the rim with a skirt inside it. A bump on the front of
    the skirt hooks under the front ridge; one on the back clicks under the back ridge."""
    prof, k = bin_profile(p)
    hx, w = bin_half(p), p.wedge_wall
    top, back, yf = prof[0][1], prof[1][0], prof[0][0]
    c, g, b = 0.25, p.lid_snap_gap, p.lid_bump
    sy0, sy1 = yf + w + g, back - w - g
    m = box(-hx, hx, yf, back, top, top + p.bin_lid_t)
    m += box(-hx + w + c, hx - w - c, sy0, sy1, top - 3.0, top + 0.01) \
        - box(-hx + w + c + 1.2, hx - w - c - 1.2, sy0 + 1.2, sy1 - 1.2, top - 4.0, top + 0.02)
    zb = top + g - 0.4 - 2 * p.lid_snap - 0.15     # 0.15 mm under the ridge's sloped underside when seated
    hw = p.lid_snap_w / 2 - 2.0
    for ys, sg in ((sy0, -1), (sy1, 1)):
        m += prism_yz([(ys - sg * 0.01, zb), (ys + sg * b, zb - b), (ys + sg * b, zb - b - 0.25),
                       (ys - sg * 0.01, zb - 2 * b - 0.25)], -hw, hw)
    return m


def to_print_bin_lid(p: P, m):
    """Plate down, skirt up."""
    top = bin_profile(p)[0][0][1] + p.bin_lid_t
    return _tf(m, [[1, 0, 0, 0], [0, -1, 0, 0], [0, 0, -1, top]])


def to_print_bin(p: P, m):
    """Upside down: the open rim and its flanges on the bed, the sloped face leaning inward."""
    top = bin_profile(p)[0][0][1]
    return _tf(m, [[1, 0, 0, 0], [0, -1, 0, 0], [0, 0, -1, top]])


def wedge_lid(p: P):
    """Vented lid: a plate that rests on the wedge's flat top with a skirt that drops inside."""
    prof, k = wedge_profile(p)
    bx, w = p.body_x, p.wedge_wall
    back = p.inner_d - p.wedge_back_clear
    y0 = k + p.wedge_h                     # front edge of the flat top
    top = p.wedge_h
    plate = box(-bx, bx, y0, back, top, top + 1.2)
    c = 0.25
    kin = k + w * math.sqrt(2)
    sy0, sy1 = kin + top + c + 0.6, back - w - p.lid_snap_gap
    skirt = box(-bx + w + c, bx - w - c, sy0, sy1, top - 3.0, top + 0.01) \
        - box(-bx + w + c + 1.2, bx - w - c - 1.2, sy0 + 1.2, sy1 - 1.2, top - 4.0, top + 0.02)
    m = plate + skirt
    # Holding the lid on: a toe along the front of the skirt tucks under the sloped wall, and a bump
    # on the back of the skirt clicks under the ridge in the wedge's back wall. Fit it toe first,
    # then press the back down; lift the back at the notch to open it.
    tip = kin + top - 2.6
    m += prism_yz([(sy0 + 0.01, top - 3.0), (tip, top - 3.0), (sy0 + 0.01, top - 3.0 + (sy0 - tip))],
                  -bx + w + c + 4.0, bx - w - c - 4.0)
    b = p.lid_bump
    zb = top + p.lid_snap_gap - 0.4 - 2 * p.lid_snap - 0.15   # 0.15 mm under the ridge's sloped underside when seated
    bump = [(sy1 - 0.01, zb), (sy1 + b, zb - b), (sy1 + b, zb - b - 0.25), (sy1 - 0.01, zb - 2 * b - 0.25)]
    m += prism_yz(bump, -p.lid_snap_w / 2 + 2.0, p.lid_snap_w / 2 - 2.0)
    x = -bx + w + 4.0
    while x + p.lid_slot < bx - w - 4.0:
        m -= box(x, x + p.lid_slot, sy0 + 2.2, sy1 - 2.2, top - 1, top + 2)
        x += p.lid_slot + 2.4
    return m


def yoke_at(p: P, deg):
    """Where the yoke sits for a given door angle: returns (door pin, wedge pin, wedge shift along Y)."""
    py, pz = p.door_pin
    u, v = py - p.hinge_y, pz - p.hinge_z
    a = math.radians(deg)
    dy = p.hinge_y + u * math.cos(a) - v * math.sin(a)
    dz = p.hinge_z + u * math.sin(a) + v * math.cos(a)
    wz = p.wedge_pin_z
    wy = dy + math.sqrt(p.arm_len ** 2 - (wz - dz) ** 2)
    return (dy, dz), (wy, wz), wy - p.wedge_pin_y


# ------------------------------------------------------------------ motion and print placement

def swing(part, p: P, deg):
    """Rotate a door-mounted part about the hinge pin. Positive opens the door."""
    return part.translate([0, -p.hinge_y, -p.hinge_z]).rotate([deg, 0, 0]).translate([0, p.hinge_y, p.hinge_z])


def to_print_sleeve(s, depth):
    # mouth up, cut face (or back wall) on the bed
    return _tf(s, [[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, depth]])


def to_print_flat(d, y_bed):
    # the face at Y = y_bed goes on the bed, inner features point up
    return _tf(d, [[-1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, -y_bed]])


def save_stl(mf, path):
    import trimesh
    mesh = mf.to_mesh()
    tm = trimesh.Trimesh(vertices=np.asarray(mesh.vert_properties)[:, :3],
                         faces=np.asarray(mesh.tri_verts), process=False)
    path.parent.mkdir(parents=True, exist_ok=True)
    tm.export(path)
    return tm


def size(mf):
    b = mf.bounding_box()
    return tuple(round(b[i + 3] - b[i], 1) for i in range(3))


def plate(columns, path, gap=8.0, bed=256.0, inside=()):
    """Lay parts out on one plate and save as 3MF. `columns` is a list of columns, left to right;
    each column is a list of (name, part) stacked front to back. The layout is centred on a
    square bed of side `bed` whose origin is its front left corner, as Bambu Studio expects.
    `inside` is a list of (name, part, column) or (name, part, column, dy): small flat parts placed
    at the centre of that column, dy further back, for a column that is an open ring or frame."""
    import trimesh
    scene = trimesh.Scene()
    widths = [max(m.bounding_box()[3] - m.bounding_box()[0] for _, m in col) for col in columns]
    total = sum(widths) + gap * (len(columns) - 1)
    depth = 0.0
    x = bed / 2 - total / 2
    for col, w in zip(columns, widths):
        col_depth = sum(m.bounding_box()[4] - m.bounding_box()[1] for _, m in col) + gap * (len(col) - 1)
        depth = max(depth, col_depth)
        y = bed / 2 - col_depth / 2
        for name, mf in col:
            b = mf.bounding_box()
            placed = mf.translate([x - b[0], y - b[1], -b[2]])
            mesh = placed.to_mesh()
            scene.add_geometry(trimesh.Trimesh(np.asarray(mesh.vert_properties)[:, :3],
                                               np.asarray(mesh.tri_verts), process=False), geom_name=name)
            y += (b[4] - b[1]) + gap
        for name, mf, ci, *off in inside:
            if columns[ci] is col:
                b = mf.bounding_box()
                placed = mf.translate([x + w / 2 - (b[0] + b[3]) / 2, bed / 2 - (b[1] + b[4]) / 2 + (off[0] if off else 0.0), -b[2]])
                mesh = placed.to_mesh()
                scene.add_geometry(trimesh.Trimesh(np.asarray(mesh.vert_properties)[:, :3],
                                                   np.asarray(mesh.tri_verts), process=False), geom_name=name)
        x += w + gap
    path.parent.mkdir(parents=True, exist_ok=True)
    scene.export(path)
    return round(total, 1), round(depth, 1)


def to_print_arm(p: P, side=1):
    """An arm lying flat, outboard face on the bed. The two arms are mirror images (side=+1 is the
    +X arm): each is thinned at its door end on the face that looks at the spool."""
    a = arm(p, (0.0, 0.0), (p.arm_len, 0.0), side=side).translate([-side * p.arm_x1, 0, 0])
    return _tf(a, [[0, 0, side, 0], [0, 1, 0, 0], [-side, 0, 0, 0]])   # length along the bed's Y


def to_print_lid(p: P, m):
    return _tf(m, [[1, 0, 0, 0], [0, -1, 0, 0], [0, 0, -1, p.wedge_h + 1.2]])   # plate down, skirt up


if __name__ == "__main__":
    p = P()
    root = Path(__file__).resolve().parent.parent / "out"
    y_end = p.inner_d + p.back

    # --- seal-and-hinge test pieces
    ring_depth = 30.0
    test = {
        "test-sleeve-mouth": to_print_sleeve(sleeve(p, ring_depth), ring_depth),
        "test-door": to_print_flat(door(p), -(p.door_gap + p.door_t)),
        "test-gasket-tpu": to_print_flat(gasket(p), -(p.door_gap + p.groove_depth)),
    }
    # lid-catch test: just the top 7 mm of the wedge, to try the lid's toe and click before printing a whole wedge
    cut = p.wedge_h - 7.0
    test["test-wedge-top"] = (wedge(p) ^ box(-60, 60, 0, p.inner_d, cut, p.wedge_h + 2)).translate([0, 0, -cut])
    # sample pocket test: the patch of door round the pocket, 3 mm thick, to try a sample plate's fit
    # and click without printing a door
    yo = -(p.door_gap + p.door_t)
    patch = door(p) ^ box(-p.sample_w / 2 - 5, p.sample_w / 2 + 5, yo, yo + 3.0, p.sample_z0 - 4.5, p.sample_z0 + p.sample_h + 9)
    test["test-sample-pocket"] = to_print_flat(patch, yo)
    for name, mf in test.items():
        save_stl(mf, root / "test-fit" / f"{name}.stl")
    plate([[("test-sample-pocket", test["test-sample-pocket"])]], root / "test-fit" / "test-sample-pocket-plate.3mf")
    print("sample pocket test piece:", size(test["test-sample-pocket"]), "mm")
    plate([[("test-wedge-top", test["test-wedge-top"]), ("wedge-lid", to_print_lid(p, wedge_lid(p)))]],
          root / "test-fit" / "test-lid-catch-plate.3mf", 10.0)
    # the test plate also carries a filament sample plate, lying in the middle of the open ring.
    # It is the customizer script's default plate, built by cad/build_sample_plate.py.
    import trimesh
    from manifold3d import Mesh
    tm = trimesh.load(root / "bay" / "filament-sample-plate.stl", process=True)
    label = Manifold(Mesh(vert_properties=np.asarray(tm.vertices, dtype=np.float32),
                          tri_verts=np.asarray(tm.faces, dtype=np.uint32)))
    assert label.status().name == "NoError" and label.volume() > 0
    plate([[(n, test[n])] for n in ("test-sleeve-mouth", "test-door")], root / "test-fit" / "test-fit-petg-plate.3mf", 10.0,
          inside=[("filament-sample-plate", label, 0)])

    # --- full bay
    bay = {
        "sleeve": to_print_sleeve(sleeve(p), y_end),
        "door": test["test-door"],
        "yoke-arm-right": to_print_arm(p, 1),
        "yoke-arm-left": to_print_arm(p, -1),
        "wedge": wedge(p),
        "wedge-lid": to_print_lid(p, wedge_lid(p)),
        "gasket-tpu": test["test-gasket-tpu"],
    }
    bay["roof-bin"] = to_print_bin(p, roof_bin(p))
    bay["roof-bin-lid"] = to_print_bin_lid(p, bin_lid(p))
    bay["hygrometer-seal-tpu"] = hygro_seal(p)
    bay["base-freestanding"] = base(p, p.base_reach)
    bay["base-fixed"] = base(p)
    top_, yb0_, yb1_, _ = sk_geom(p)
    bay["base-skadis-shelf"] = skadis_shelf(p)
    bay["base-skadis-back"] = to_print_sleeve(skadis_back(p), yb1_)     # lying on its rear face, front up
    bay["base-skadis-key"] = to_print_sleeve(skadis_key(p), yb0_ + p.sk_key_sink + p.sk_key_t)
    bay["skadis-clip"] = _tf(skadis_clip(p), [[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, 0]])    # on its side
    R, sy0, syb, shw = sw_geom(p)
    bay["swatch-tray"] = swatch_tray(p).translate([0, -sy0, -R])
    bay["swatch-base"] = swatch_base(p).translate([0, 0, -R + p.base_t])
    bay["swatch-housing"] = to_print_sleeve(swatch_housing(p), y_end)
    bay["swatch-lid"] = _tf(swatch_lid(p), [[1, 0, 0, 0], [0, -1, 0, 0], [0, 0, -1, 0]])       # top on the bed
    for name, mf in bay.items():
        save_stl(mf, root / "bay" / f"{name}.stl")
        print(f"{name}: {size(mf)} mm, solid volume {mf.volume() / 1000:.1f} cm3, status {mf.status()}")
    print("plate 1 footprint", plate([[("sleeve", bay["sleeve"])]], root / "bay" / "plate-1-sleeve.3mf"))
    # one material per plate: PETG door, PLA yoke parts, TPU gasket
    print("plate 2 footprint", plate([[("door", bay["door"])]], root / "bay" / "plate-2-door.3mf"))
    print("plate 4 footprint", plate(
        [[("yoke-arm-right", bay["yoke-arm-right"])], [("yoke-arm-left", bay["yoke-arm-left"])],
         [("wedge", bay["wedge"]), ("wedge-lid", bay["wedge-lid"])]],
        root / "bay" / "plate-4-yoke-and-wedge.3mf"))
    # both TPU parts on one plate: the door gasket and the seal ring for the hygrometer
    print("plate 5 footprint", plate([[("gasket-tpu", bay["gasket-tpu"])], [("hygrometer-seal-tpu", bay["hygrometer-seal-tpu"])]],
                                     root / "bay" / "plate-5-gasket-tpu.3mf"))
    print("hygrometer seal:", size(bay["hygrometer-seal-tpu"]), "mm; sleeve outer diameter %.2f in a %.1f bore"
          % (p.hygro_body_d - p.hseal_grip + 2 * p.hseal_wall, p.hygro_bore))
    print("plate 7 footprint", plate([[("roof-bin", bay["roof-bin"]), ("roof-bin-lid", bay["roof-bin-lid"])]], root / "bay" / "plate-7-roof-bin.3mf"))
    prof, k = bin_profile(p)
    w = p.wedge_wall
    inner = prism_yz([(prof[0][0] + w, prof[0][1]), (prof[1][0] - w, prof[1][1]), (prof[2][0] - w, prof[2][1] + w),
                      (k + w * math.sqrt(2) - prof[2][1] - w, prof[2][1] + w),
                      (prof[0][0] + w, k + w * math.sqrt(2) - prof[0][0] - w)], -bin_half(p) + w, bin_half(p) - w)
    print("roof bin holds %.0f cm3 to the brim" % (inner.volume() / 1000))
    print("plate 3 footprint", plate([[("base-freestanding", bay["base-freestanding"])]],
                                     root / "bay" / "plate-3-base-freestanding.3mf"))
    plate([[("base-fixed", bay["base-fixed"])]], root / "bay" / "plate-3-base-fixed.3mf")
    print("Skadis base plate footprint", plate(
        [[(f"skadis-clip-{i + 1}", bay["skadis-clip"]) for i in range(4)] + [("base-skadis-back", bay["base-skadis-back"])],
         [("base-skadis-shelf", bay["base-skadis-shelf"])]],
        root / "bay" / "plate-3-base-skadis.3mf", inside=[("base-skadis-key", bay["base-skadis-key"], 0, -68.0)]))
    # combined plates, for fewer print starts: the door beside each base (PETG), and the roof bin
    # beside the arms and wedge (PLA). The single plates above stay, for printing one part again.
    # The Skadis base has no combined plate: its shelf, back plate and clips fill a plate of their own.
    for kind in ("freestanding", "fixed"):
        fp = plate([[("door", bay["door"])], [(f"base-{kind}", bay[f"base-{kind}"])]],
                   root / "bay" / f"combo-door-and-base-{kind}.3mf")
        assert fp[0] <= 240 and fp[1] <= 250, (kind, fp)
        print(f"combined door and {kind} base footprint", fp)
    # the long arms go on the right, away from the purge corner
    fp = plate([[("roof-bin", bay["roof-bin"]), ("roof-bin-lid", bay["roof-bin-lid"])],
                [("wedge", bay["wedge"]), ("wedge-lid", bay["wedge-lid"])],
                [("yoke-arm-left", bay["yoke-arm-left"])], [("yoke-arm-right", bay["yoke-arm-right"])]],
               root / "bay" / "combo-yoke-wedge-and-roof-bin.3mf")
    assert fp[0] <= 240 and fp[1] <= 250, fp
    print("combined arms, wedge and roof bin footprint", fp)
    fp = plate([[("swatch-lid", bay["swatch-lid"])], [("swatch-tray", bay["swatch-tray"])]], root / "bay" / "plate-8-swatch-tray.3mf")
    print("plate 8 footprint", fp, "; slots:", len(sw_slots(p)) - 1)
    # the base is a frame: its two hook clips lie in one of its openings
    fp = plate([[("swatch-base", bay["swatch-base"])]], root / "bay" / "plate-10-swatch-base.3mf",
               inside=[("skadis-clip-1", bay["skadis-clip"], 0, -17.2), ("skadis-clip-2", bay["skadis-clip"], 0, 8.2),
                       ("skadis-clip-3", bay["skadis-clip"], 0, 62.0)])
    assert fp[1] <= 250, fp
    print("plate 10 footprint", fp)
    print("plate 9 footprint", plate([[("swatch-housing", bay["swatch-housing"])]], root / "bay" / "plate-9-swatch-housing.3mf"))
    print(f"row pitch {p.pitch_z:.1f} mm, column pitch {p.pitch_x:.1f} mm, arm pin-to-pin {p.arm_len:.1f} mm")
