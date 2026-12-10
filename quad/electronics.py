"""Flight stack, camera, video transmitter and receiver."""

from cadbuildr.electronics.fpv import (
    LEAD_BACK_EST,
    FlightStack,
    LipoPack,
    LollipopAntenna,
    MicroCamera,
    Receiver,
    RxAntennaTube,
    VideoTransmitter,
)
from cadbuildr.robotics.drones import AntennaMount
from cadbuildr.stdlib.fasteners.screws_and_bolts.din912_part import DIN912Screw

from .parts import BATTERY_X, PAD_T, PARTS

#: XT60 body length, mm.
XT60_L = 21.6
#: M3 screw lengths you can buy, mm.
STACK_SCREWS = (20, 25, 30, 35, 40)


def battery_lead_back():
    """How far the pack's lead sticks out behind it: longer for a forward
    pack, so its XT60 still ends behind the top plate."""
    return LEAD_BACK_EST + BATTERY_X


def add_stack(quad, frame):
    """The FC / ESC stack on the middle plate. Its XT60 pigtail is sized so
    the plug meets the battery's XT60 behind the frame."""
    levels = frame["levels"]
    probe = LipoPack(PARTS["battery"], lead_back=battery_lead_back())
    lead_x, lead_z = probe.lead_end  # in the pack's frame
    lead_x += BATTERY_X
    mouth_z = levels["top"] + PAD_T + lead_z - XT60_L
    pigtail_back = mouth_z - XT60_L
    pad_x, pad_z = FlightStack(PARTS["stack"]).pad_lead
    stack = FlightStack(
        PARTS["stack"],
        pigtail_run=pad_x - lead_x,
        pigtail_rise=(pigtail_back - levels["deck"]) - pad_z,
    )
    quad.connect(stack.interface("bottom"), frame["middle"].interface("stack"))
    add_stack_screws(quad, frame, stack)
    return stack


def add_stack_screws(quad, frame, stack):
    """Four M3 cap screws from under the bottom plate up through the stack:
    the shortest stocked length that reaches the top nut."""
    need = frame["levels"]["deck"] + stack.screw_top
    length = next(L for L in STACK_SCREWS if L >= need - 1.0)
    for i in range(4):
        screw = DIN912Screw("M3", length, with_thread=False)
        screw.paint("#202020")
        quad.connect(
            screw.interface("head_seat"),
            frame["bottom"].interface(f"stack_screw_{i}"),
        )
    return length


def add_radios(quad, frame):
    """Camera between the side plates, VTX under the top plate with its
    antenna on a rear standoff, receiver with a V of antenna tubes."""
    top = frame["top"]
    camera = MicroCamera(PARTS["camera"])
    quad.connect(
        camera.interface("side_left"),
        frame["cam_plates"]["left"].interface("camera_neg"),
    )
    vtx = VideoTransmitter(PARTS["vtx"])
    quad.connect(vtx.interface("back"), top.interface("vtx"))
    mount = AntennaMount(standoff_y=frame["spec"]["standoffs_EST"][-1][1])
    quad.connect(mount.interface("bottom"), top.interface("antenna"))
    antenna = LollipopAntenna(PARTS["antenna"])
    quad.connect(antenna.interface("mount"), mount.interface("antenna"))
    rx = Receiver(PARTS["receiver"])
    quad.connect(rx.interface("back"), frame["middle"].interface("rx"))
    tubes = []
    for i in range(2):  # zip-tied to the rear standoffs
        tube = RxAntennaTube(PARTS["receiver"])
        quad.connect(tube.interface("base"), top.interface(f"rx_tube_{i}"))
        tubes.append(tube)
    return dict(camera=camera, vtx=vtx, antenna=antenna, receiver=rx, rx_tubes=tubes)
