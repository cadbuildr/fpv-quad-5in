"""A complete, flyable 5-inch FPV quad, built from real parts.

Every part mimics a real SKU at its published dimensions:

- Frame: TBS Source One V5, 226 mm wheelbase, 6 mm carbon arms
- Motors: 4x T-Motor F60 Pro V 2207, with bells, magnets, windings and prop nuts
- Props: 4x HQ 5x4.3x3 V1S tri-blades, alternating CW / CCW
- Flight stack: SpeedyBee F405 V4 flight controller + BLS 55A 4-in-1 ESC
- Camera: Caddx Ratel 2 between the side plates
- Video: TBS Unify Pro32 HV VTX + Foxeer Lollipop 4 Plus antenna
- Receiver: RadioMaster RP1 ELRS with its T antenna
- Battery: Tattu R-Line V3 6S 1300 mAh LiPo on a pad with two straps, XT60

The parts come from the CADbuildr libraries; this file and the ``quad/``
package put them together. The SKUs are in ``quad/parts.py``.

Change ``UPTO`` to stop after any build step: frame, motors, props, stack,
radios, battery.

Run it with Play in CADbuildr Prototype, or ``python main.py``.
"""

from cadbuildr.foundation import Assembly, show
from cadbuildr.robotics import add_frame

from quad import (
    BATTERY_X,
    CAMERA_TILT,
    PARTS,
    STEPS,
    add_battery,
    add_motors,
    add_props,
    add_radios,
    add_stack,
)

UPTO = "battery"


def reached(step):
    return STEPS.index(step) <= STEPS.index(UPTO)


drone = Assembly()

# Frame kit: plates, arms, standoffs, camera plates and screws. The top
# plate's battery pad position follows the pack.
frame = add_frame(drone, PARTS["frame"], CAMERA_TILT, pad_x=BATTERY_X)

if reached("motors"):
    motors = add_motors(drone, frame, with_props=reached("props"))
if reached("props"):
    props = add_props(drone, motors)
if reached("stack"):
    stack = add_stack(drone, frame)
if reached("radios"):
    radios = add_radios(drone, frame)
if reached("battery"):
    battery = add_battery(drone, frame)

show(drone)
