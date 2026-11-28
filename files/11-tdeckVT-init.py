rename_process("tdeck display init")
from drivers.tdeckVT import tdeckVT

pv[0]["consoles"]["tty1"] = tdeckVT()
if "bat" in be.devices.keys():  # hand the driver the mkbat battery device
    for bat_id in be.devices["bat"].keys():
        pv[0]["consoles"]["tty1"].battery = be.devices["bat"][bat_id]
        break
be.api.setvar("argj", "mknod DISPLAY")
be.api.subscript("/bin/mknod.py")
be.api.setvar("out", None)
be.devices["DISPLAY"][0] = be.devices["gpiochip"][0].pin("DISPLAY", force=True)
del tdeckVT
