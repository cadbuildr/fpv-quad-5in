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

`main.py` is one line of model code:

```python
show(FPVQuad("5in", upto="battery"))
```

Change `upto` to stop after any build step: `frame`, `motors`, `props`,
`stack`, `radios`, `battery`.

## Built with

[`cadbuildr-robotics`](https://pypi.org/project/cadbuildr-robotics/) (frame, motors, quad assembly),
[`cadbuildr-electronics`](https://pypi.org/project/cadbuildr-electronics/) (flight stack, camera, VTX, receiver, LiPo),
[`cadbuildr-fluids`](https://pypi.org/project/cadbuildr-fluids/) (props) and
[`cadbuildr-foundation`](https://pypi.org/project/cadbuildr-foundation/).

MIT licensed.
