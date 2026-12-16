"""Checks for requirements/requirements.csv, on the model main.py builds."""
import csv
import math
from pathlib import Path

import cadbuildr.foundation as foundation

foundation.show = lambda *a, **k: None  # build the model without a viewer

import main  # noqa: E402
from quad import BATTERY_X, CAMERA_TILT, PARTS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
INCH = 25.4


def test_fpv_002_prop_fits_frame():
    assert main.props[0].diameter <= main.frame["spec"]["max_prop_in"] * INCH


def test_fpv_003_tip_clearance():
    # True-X frame: adjacent motors sit wheelbase / sqrt(2) apart.
    spacing = main.frame["spec"]["wheelbase"] / math.sqrt(2)
    assert spacing - main.props[0].diameter >= 20.0


def test_fpv_004_alternating_rotation():
    assert [p.rotation for p in main.props] == ["ccw", "cw", "ccw", "cw"]


def test_fpv_005_camera_tilt():
    assert 20.0 <= CAMERA_TILT <= 35.0


def test_fpv_006_stack_pattern():
    assert "30.5x30.5" in main.frame["spec"]["stacks"]
    assert PARTS["stack"] == "speedybee-f405-v4-55a"  # a 30.5 x 30.5 stack


def test_fpv_007_battery_forward():
    assert 0.0 <= BATTERY_X <= 10.0


def test_requirements_file_is_well_formed():
    with open(ROOT / "requirements" / "requirements.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    ids = [r["id"] for r in rows]
    assert len(ids) == len(set(ids))
    for r in rows:
        assert "shall" in r["statement"]
        assert r["method"] in {"test", "analysis", "inspection", "demonstration"}
        assert not r["parent"] or r["parent"] in ids
