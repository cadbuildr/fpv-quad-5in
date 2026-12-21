# 5-inch FPV quad

A complete, flyable 5-inch freestyle quad, built from real parts as parametric
CADbuildr code. Every part mimics a real product at its published dimensions,
and everything is placed by connecting anchors, not by typed-in coordinates.

![The complete quad](images/iso.png)

[Open in CADbuildr](https://hub.cadbuildr.com/prototype?repo=cadbuildr/fpv-quad-5in@main) ·
[Project on the Hub](https://hub.cadbuildr.com/projects/cadbuildr/fpv-quad-5in)

## What's in it

| Part | Modelled on | Qty |
|---|---|---|
| Frame | TBS Source One V5, 226 mm wheelbase, 6 mm carbon arms | 1 |
| Motors | T-Motor F60 Pro V 2207: bell with cooling cut-outs, magnets, windings, prop nut | 4 |
| Props | HQ 5x4.3x3 V1S tri-blades, alternating CW / CCW | 4 |
| Flight controller + ESC | SpeedyBee F405 V4 + BLS 55A 4-in-1, capacitor, XT60 pigtail | 1 stack |
| Camera | Caddx Ratel 2, between the side plates | 1 |
| Video transmitter | TBS Unify Pro32 HV + Foxeer Lollipop 4 Plus antenna in a TPU mount | 1 |
| Receiver | RadioMaster RP1 ELRS, T antenna in zip-tie tubes | 1 |
| Battery | Tattu R-Line V3 6S 1300 mAh LiPo, on a pad with two straps | 1 |

| Top | Front |
|---|---|
| ![Top view](images/top.png) | ![Front view](images/front.png) |

![The flight stack up close](images/detail.png)

## Run it

Open the project in CADbuildr Prototype and press Play, or locally:

```bash
pip install -e .
python main.py
```

Change `UPTO` in `main.py` to stop after any build step: `frame`, `motors`,
`props`, `stack`, `radios`, `battery`.

## How it's built

The assembly lives in this repo. The libraries supply the parts, and this
project decides where each one goes and how they fit together.

- `main.py` builds the quad step by step: frame, motors, props, stack,
  radios, battery.
- `quad/parts.py` is the parts list: one real SKU per slot, plus the prop
  hub size. The quad is the `5in-freestyle` member of the FPV frame family
  in `cadbuildr.fluids.drones.FRAME_PRESETS`: wheelbase, prop, stack hole
  square, camera tilt and battery offset come from that preset, and
  `tests/test_family.py` runs the family's clearance, weight and
  thrust-to-weight checks on it.
- `quad/propulsion.py` puts a motor on each arm, sizes the motor leads to
  reach the frame body, and fits the props with CW / CCW on diagonal pairs.
- `quad/electronics.py` mounts the flight stack and sizes its XT60 pigtail so
  the plug meets the battery's XT60. It also picks the shortest stock M3
  screw that clamps the stack, and fits the camera, VTX, antenna and receiver.
- `quad/power.py` puts the battery pad, the LiPo and the two straps on the
  top plate.

Library blocks it uses:

| Block | Library |
|---|---|
| `add_frame` (TBS Source One V5 kit), `BrushlessMotor`, `brushless_spec`, `BatteryPad`, `BatteryStrap`, `AntennaMount` | `cadbuildr-robotics` |
| `FlightStack`, `MicroCamera`, `VideoTransmitter`, `LollipopAntenna`, `Receiver`, `RxAntennaTube`, `LipoPack` | `cadbuildr-electronics` (`cadbuildr.electronics.fpv`) |
| `Propeller.from_sku`, `FRAME_PRESETS` / `Multirotor` (family preset and checks) | `cadbuildr-fluids` |
| `DIN912Screw` (stack screws) | `cadbuildr-stdlib` |

## Built with

[`cadbuildr-robotics`](https://pypi.org/project/cadbuildr-robotics/) (frame kit, motors),
[`cadbuildr-electronics`](https://pypi.org/project/cadbuildr-electronics/) (flight stack, camera, VTX, receiver, LiPo),
[`cadbuildr-fluids`](https://pypi.org/project/cadbuildr-fluids/) (props), [`cadbuildr-stdlib`](https://pypi.org/project/cadbuildr-stdlib/) (screws) and
[`cadbuildr-foundation`](https://pypi.org/project/cadbuildr-foundation/).

MIT licensed.
