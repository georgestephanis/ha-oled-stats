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

while True:
    image = Image.new('1', (WIDTH, HEIGHT))
    draw = ImageDraw.Draw(image)

    IP = get_ip()

    cmd = "top -bn1 | grep load | awk '{printf \"CPU: %.2f\", $(NF-2)}'"
    CPU = subprocess.check_output(cmd, shell=True).decode('utf-8')

    cmd = "free -m | awk 'NR==2{printf \"%.1f %.1f %.1f\", $3/1024,$2/1024,($3/$2)*100}'"
    mem_parts = subprocess.check_output(cmd, shell=True).decode('utf-8').strip().split()
    mem_display = f"Mem: {mem_parts[0]}/{mem_parts[1]}GB {mem_parts[2]}%"

    cmd = "df -h | awk '$NF==\"/\"{printf \"Disk: %d/%dGB %s\", $3,$2,$5}'"
    Disk = subprocess.check_output(cmd, shell=True).decode('utf-8')

    cmd = "cat /sys/class/thermal/thermal_zone0/temp | awk '{printf \"%.1f°C\", $1/1000}'"
    Temp = subprocess.check_output(cmd, shell=True).decode('utf-8')

    draw.text((0,  0),  "IP: " + IP,   font=font, fill=255)
    draw.text((0,  16), CPU + "LA",    font=font, fill=255)
    draw.text((80, 16), Temp,          font=font, fill=255)
    draw.text((0,  32), mem_display,   font=font, fill=255)
    draw.text((0,  48), Disk,          font=font, fill=255)

    oled.display(image)
    time.sleep(LOOPTIME)
