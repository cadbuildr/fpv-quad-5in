"""The parts list: which real product each slot of the quad is.

The quad is the ``5in-freestyle`` member of the FPV frame family
(``cadbuildr.fluids.drones.FRAME_PRESETS``): wheelbase, prop, stack hole
square, camera uptilt and battery offset come from that preset, and
``tests/test_family.py`` runs the family checks on it.
"""

from cadbuildr.fluids.drones import FRAME_PRESETS

#: The family preset this quad is built to.
FAMILY = FRAME_PRESETS["5in-freestyle"]

#: One SKU per part. Every key is a catalogue entry in a CADbuildr library.
PARTS = dict(
    frame="tbs-source-one-v5",  # cadbuildr.robotics FREESTYLE_FRAMES
    motor="tmotor-f60-pro-v",  # cadbuildr.robotics BRUSHLESS
    prop="hq-5x4.3x3",  # cadbuildr.fluids PROP_SKUS
    stack="speedybee-f405-v4-55a",  # cadbuildr.electronics.fpv
    camera="caddx-ratel-2",
    vtx="tbs-unify-pro32-hv",
    antenna="foxeer-lollipop-4-plus-mmcx",
    receiver="radiomaster-rp1",
    battery="tattu-r-line-v3-6s-1300",
)

#: HQ V1S prop hub: outer diameter x height, mm.
PROP_HUB = (13.2, 7.1)
#: HQ "light green".
PROP_COLOR = "#7fd34e"

#: Camera uptilt, degrees (the family's freestyle setting).
CAMERA_TILT = float(FAMILY["uptilt"])
#: Battery centre ahead of the frame centre, mm: the pack sits a little
#: forward to balance the VTX and antenna at the back.
BATTERY_X = float(FAMILY["battery_offset"])
#: Battery pad thickness, mm.
PAD_T = 3.2

#: Build steps, in assembly order.
STEPS = ("frame", "motors", "props", "stack", "radios", "battery")
