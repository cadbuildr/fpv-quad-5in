"""Motors on the arm ends, props on the motors."""

import math

from cadbuildr.fluids import Propeller
from cadbuildr.robotics import BrushlessMotor, brushless_spec

from .parts import PARTS, PROP_COLOR, PROP_HUB

#: Diagonal pairs turn the same way, props in: motor k gets ROTATION[k].
ROTATION = ("ccw", "cw", "ccw", "cw")
#: Radius where the motor leads reach the frame body, mm (drawn).
BODY_R = 40.0


def add_motors(quad, frame, with_props=True):
    """One motor on each arm. The leads run from the motor base to the
    frame body, so their length follows from the wheelbase."""
    spec = frame["spec"]
    base_d = brushless_spec(PARTS["motor"])["base_d_EST"]
    lead = spec["wheelbase"] / 2.0 - base_d / 2.0 + 1.5 - BODY_R
    motors = []
    for arm in frame["arms"]:
        motor = BrushlessMotor(
            PARTS["motor"],
            arm_t=spec["arm_t"],
            lead_length=lead,
            prop_hub_h=PROP_HUB[1] if with_props else 0,
        )
        quad.connect(motor.interface("mount"), arm.interface("motor"))
        motors.append(motor)
    return motors


def add_props(quad, motors):
    """A prop on each motor shaft, alternating CW / CCW, each clocked 30
    degrees further so the blades don't all line up."""
    hub_d, hub_h = PROP_HUB
    props = []
    for k, motor in enumerate(motors):
        prop = Propeller.from_sku(
            PARTS["prop"], rotation=ROTATION[k], hub_d=hub_d, hub_h=hub_h
        )
        prop.paint(PROP_COLOR)
        quad.connect(
            prop.interface("bore"),
            motor.interface("prop_shaft"),
            offset=0.0,
            angle=math.radians(30.0 * k),
        )
        props.append(prop)
    return props
