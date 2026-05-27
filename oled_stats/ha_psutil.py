import os
import socket
import time

import psutil as PS
from PIL import Image, ImageDraw, ImageFont
from luma.core.interface.serial import i2c
from luma.oled.device import ssd1306

MB = 1024 * 1024
GB = MB * 1024

WIDTH = 128
HEIGHT = 64
FONTSIZE = 16
LOOPTIME = 1.0


def get_ipv4():
    for key, iface in PS.net_if_addrs().items():
        if key != "lo":
            for addr in iface:
                if addr.family is socket.AddressFamily.AF_INET:
                    return "IP {0}".format(addr.address)
    return "IP ?"


rotation = int(os.environ.get("OLED_ROTATION", "1"))
serial = i2c(port=1, address=0x3C)
oled = ssd1306(serial, width=WIDTH, height=HEIGHT, rotate=2 if rotation == 2 else 0)

font = ImageFont.truetype('/app/PixelOperator.ttf', FONTSIZE)

while True:
    image = Image.new('1', (WIDTH, HEIGHT))
    draw = ImageDraw.Draw(image)

    IP = get_ipv4()
    CPU = "CPU {:.1f}%".format(round(PS.cpu_percent(), 1))

    temps = PS.sensors_temperatures()
    TEMP = "{:.1f}°C".format(round(temps['cpu_thermal'][0].current, 1))

    mem = PS.virtual_memory()
    MemUsage = "Mem {:5d}/{:5d}MB".format(
        round((mem.used + MB - 1) / MB),
        round((mem.total + MB - 1) / MB)
    )

    root = PS.disk_usage("/")
    Disk = "Disk {:4d}/{:4d}GB".format(
        round((root.used + GB - 1) / GB),
        round((root.total + GB - 1) / GB)
    )

    draw.text((0,            0), IP,       font=font, fill=255)
    draw.text((0,       FONTSIZE), CPU,      font=font, fill=255)
    draw.text((80,      FONTSIZE), TEMP,     font=font, fill=255)
    draw.text((0, 2 * FONTSIZE), MemUsage, font=font, fill=255)
    draw.text((0, 3 * FONTSIZE), Disk,     font=font, fill=255)

    oled.display(image)
    time.sleep(LOOPTIME)
