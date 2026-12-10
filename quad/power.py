"""The LiPo on its pad, held by two straps."""

from cadbuildr.electronics.fpv import LipoPack, lipo_spec
from cadbuildr.robotics.drones import BatteryPad, BatteryStrap

from .electronics import battery_lead_back
from .parts import PAD_T, PARTS


def add_battery(quad, frame):
    """Pad on the top plate, pack on the pad, two straps through the plate's
    strap slots."""
    L, W, H = lipo_spec(PARTS["battery"])["size"]
    top = frame["top"]
    pad = BatteryPad((L + 1.0, W - 2.0), PAD_T)
    quad.connect(pad.interface("bottom"), top.interface("pad"))
    pack = LipoPack(PARTS["battery"], lead_back=battery_lead_back())
    quad.connect(pack.interface("bottom"), pad.interface("top"))
    for i in range(2):
        strap = BatteryStrap(W, H, PAD_T, frame["spec"]["top_t"])
        quad.connect(strap.interface("base"), top.interface(f"strap_{i}"))
    return pack
