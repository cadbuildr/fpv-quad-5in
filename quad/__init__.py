"""The 5-inch quad's assembly, one module per sub-system."""

from .electronics import add_radios, add_stack
from .parts import BATTERY_X, CAMERA_TILT, FAMILY, PARTS, STEPS
from .power import add_battery
from .propulsion import add_motors, add_props

__all__ = [
    "BATTERY_X",
    "CAMERA_TILT",
    "FAMILY",
    "PARTS",
    "STEPS",
    "add_battery",
    "add_motors",
    "add_props",
    "add_radios",
    "add_stack",
]
