import os
import socket
import subprocess
import time

from PIL import Image, ImageDraw, ImageFont
from luma.core.interface.serial import i2c
from luma.oled.device import ssd1306

WIDTH = 128
HEIGHT = 64
LOOPTIME = 1.0


def get_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    except Exception:
        return "?.?.?.?"


rotation = int(os.environ.get("OLED_ROTATION", "1"))
serial = i2c(port=1, address=0x3C)
oled = ssd1306(serial, width=WIDTH, height=HEIGHT, rotate=2 if rotation == 2 else 0)

font = ImageFont.truetype('/app/PixelOperator.ttf', 16)
icon_font = ImageFont.truetype('/app/lineawesome-webfont.ttf', 18)

padding = -2
top = padding
x = 0

while True:
    image = Image.new('1', (WIDTH, HEIGHT))
    draw = ImageDraw.Draw(image)

    IP = get_ip()

    cmd = "top -bn1 | grep load | awk '{printf \"%.2fLA\", $(NF-2)}'"
    CPU = subprocess.check_output(cmd, shell=True).decode('utf-8')

    cmd = "free -m | awk 'NR==2{printf \"%.2f%%\", $3*100/$2 }'"
    MemUsage = subprocess.check_output(cmd, shell=True).decode('utf-8')

    cmd = "df -h | awk '$NF==\"/\"{printf \"%d/%dGB\", $3,$2}'"
    Disk = subprocess.check_output(cmd, shell=True).decode('utf-8')

    cmd = "cat /sys/class/thermal/thermal_zone0/temp | awk '{printf \"%.1f°C\", $1/1000}'"
    Temperature = subprocess.check_output(cmd, shell=True).decode('utf-8')

    draw.text((x,       top + 5),  chr(62609), font=icon_font, fill=255)
    draw.text((x + 65,  top + 5),  chr(62776), font=icon_font, fill=255)
    draw.text((x,       top + 25), chr(63426), font=icon_font, fill=255)
    draw.text((x + 65,  top + 25), chr(62171), font=icon_font, fill=255)
    draw.text((x,       top + 45), chr(61931), font=icon_font, fill=255)

    draw.text((x + 19,  top + 5),  Temperature, font=font, fill=255)
    draw.text((x + 87,  top + 5),  MemUsage,    font=font, fill=255)
    draw.text((x + 19,  top + 25), Disk,        font=font, fill=255)
    draw.text((x + 87,  top + 25), CPU,         font=font, fill=255)
    draw.text((x + 19,  top + 45), IP,          font=font, fill=255)

    oled.display(image)
    time.sleep(LOOPTIME)
