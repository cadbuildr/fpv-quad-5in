"""Write bom/bom.csv from the model: one line per bought product or made part.

Bought sub-assemblies (a motor, the flight stack, the camera...) count as one
line each, whatever the library models inside them. Run after a design change:

    python bom/make_bom.py
"""
import csv
import io
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import cadbuildr.foundation as _foundation  # noqa: E402

_foundation.show = lambda *a, **k: None  # build the model without a viewer
from cadbuildr.bom import build_bom  # noqa: E402

from main import drone  # noqa: E402

COLUMNS = ["find_number", "part_number", "description", "quantity", "unit", "make", "standard", "notes"]

#: Sub-assembly (by path name, without its instance number) -> one product.
PRODUCTS = {
    "brushless_motor": ("T-Motor F60 Pro V 2207 brushless motor, with prop nut", "buy"),
    "flight_stack": ("SpeedyBee F405 V4 flight controller + BLS 55A 4-in-1 ESC stack, with capacitor, XT60 pigtail and grommets", "buy"),
    "micro_camera": ("Caddx Ratel 2 FPV camera", "buy"),
    "video_transmitter": ("TBS Unify Pro32 HV video transmitter", "buy"),
    "lollipop_antenna": ("Foxeer Lollipop 4 Plus antenna, MMCX", "buy"),
    "receiver": ("RadioMaster RP1 ELRS receiver", "buy"),
    "lipo_pack": ("Tattu R-Line V3 6S 1300 mAh LiPo battery, XT60", "buy"),
}

#: Frame kit parts: all come in the TBS Source One V5 kit.
FRAME_KIT = {"frame_plate", "frame_arm", "camera_side_plate", "round_standoff"}

#: Loose parts, by name -> (description, make).
DESCRIBED = {
    "propeller": ("HQ 5x4.3x3 V1S tri-blade propeller (CW / CCW)", "buy"),
    "battery_pad": ("Battery pad, 3.2 mm anti-slip", "buy"),
    "battery_strap": ("Battery strap, 20 mm", "buy"),
    "rx_antenna_tube": ("Receiver antenna tube, zip-tie mount", "buy"),
    "antenna_mount": ("VTX antenna mount, printed TPU", "make"),
}


def _base(name: str) -> str:
    return re.sub(r"_\d+$", "", name)


def rows() -> list[dict]:
    lines: dict[tuple, dict] = {}
    products: dict[str, int] = {}

    def add(description, quantity, make, standard="", notes=""):
        line = lines.setdefault(
            (description, standard),
            {"description": description, "quantity": 0, "unit": "ea", "make": make, "standard": standard, "notes": notes},
        )
        line["quantity"] += quantity

    kit = False
    for row in build_bom(drone).rows:
        parts = row.example_path.split("/")
        sub = _base(parts[1]) if len(parts) > 2 else None
        if sub in PRODUCTS:
            # One product per sub-assembly instance; the library's parts inside
            # (bell, stator, grommets, nuts...) come with it.
            # The fewest of any part inside is the number of instances
            # (a motor has 4 screws but one bell).
            products[sub] = min(products.get(sub, row.quantity), row.quantity)
            continue
        if row.name in FRAME_KIT:
            kit = True
            continue
        if row.part_number or (row.standard and row.designation):
            add(row.designation if not row.part_number else row.part_number.replace("ISO4762-", "Socket head cap screw ISO 4762 "),
                row.quantity, "buy", row.standard or "")
        elif row.name in DESCRIBED:
            description, make = DESCRIBED[row.name]
            add(description, row.quantity, make)
        else:
            add(row.name.replace("_", " "), row.quantity, "make", notes="not described yet")
    for sub, count in products.items():
        description, make = PRODUCTS[sub]
        add(description, count, make)
    if kit:
        add("TBS Source One V5 frame kit, 5 inch, 6 mm arms (plates, arms, camera plates, standoffs)", 1, "buy")
    out = sorted(lines.values(), key=lambda r: (r["make"], r["standard"] != "", r["description"]))
    for i, r in enumerate(out, start=1):
        r["find_number"] = i
        r["part_number"] = f"FPV-{i:03d}"
    return out


def render() -> str:
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=COLUMNS, lineterminator="\n")
    writer.writeheader()
    for r in rows():
        writer.writerow({k: r.get(k, "") for k in COLUMNS})
    return buf.getvalue()


if __name__ == "__main__":
    (ROOT / "bom" / "bom.csv").write_text(render())
    print("wrote bom/bom.csv")
