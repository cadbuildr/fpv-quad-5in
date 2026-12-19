"""The quad is the 5in-freestyle member of the FPV frame family: its frame
matches the family preset and the family's checks pass on that preset."""
import math

import cadbuildr.foundation as foundation

foundation.show = lambda *a, **k: None  # build the model without a viewer

import main  # noqa: E402
from cadbuildr.fluids.drones import Multirotor, preset  # noqa: E402
from quad import BATTERY_X, CAMERA_TILT, FAMILY  # noqa: E402

INCH = 25.4


def test_frame_matches_the_family_preset():
    spec = main.frame["spec"]
    assert spec["wheelbase"] == FAMILY["wheelbase"]
    assert FAMILY["stack"] in spec["stacks"]
    assert math.isclose(main.props[0].diameter, float(FAMILY["prop"].split("x")[0]) * INCH)
    assert (CAMERA_TILT, BATTERY_X) == (FAMILY["uptilt"], FAMILY["battery_offset"])


def test_family_checks_pass():
    quad = Multirotor(**preset("5in-freestyle"))
    bad = [m for m in quad.check() if m["severity"] in ("error", "warning")]
    assert bad == []
    assert quad.thrust_to_weight()["ratio"] >= 8.0
