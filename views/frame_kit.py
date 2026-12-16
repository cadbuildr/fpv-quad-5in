"""3D view: the TBS Source One V5 frame kit alone: plates, arms, camera plates, standoffs and screws."""
from cadbuildr.foundation import Assembly, show
from cadbuildr.robotics import add_frame

from quad import BATTERY_X, CAMERA_TILT, PARTS

kit = Assembly()
add_frame(kit, PARTS["frame"], CAMERA_TILT, pad_x=BATTERY_X)
show(kit)
