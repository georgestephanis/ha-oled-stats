# OLED Stats Display

> **Credit:** This add-on is based on [mklements/OLED_Stats](https://github.com/mklements/OLED_Stats). The Home Assistant OS adaptation was worked out by [@4ngel2769](https://github.com/4ngel2769) and [@Macleykun](https://github.com/Macleykun) in [issue #28](https://github.com/mklements/OLED_Stats/issues/28). This repository packages their work as an installable HA add-on.

Displays system stats on a 128×64 SSD1306 OLED connected to your Home Assistant Pi via I2C.

Shows: IP address · CPU load · RAM usage · disk usage · CPU temperature

Three display layouts are available via the `script` option:

| `script` | Layout |
|----------|--------|
| `monitor` (default) | Icon + text, two columns |
| `stats` | Text-only, single column |
| `psutil` | Text-only, uses psutil instead of shell commands |

## Hardware requirements

- Raspberry Pi running Home Assistant OS
- SSD1306-based 128×64 OLED (not SH1106)
- OLED connected via I2C (SDA → GPIO 2, SCL → GPIO 3, typically)

## I2C setup

I2C is not enabled on HAOS by default. SSH into the **host root shell** (port 22222, not the SSH add-on on port 22):

```sh
ssh root@homeassistant.local -p 22222
```

Enable I2C:

```sh
sed -i 's/^#dtparam=i2c_arm=on/dtparam=i2c_arm=on/' /mnt/boot/config.txt
echo 'i2c-dev' > /etc/modules-load.d/i2c-dev.conf
reboot
```

After reboot, verify the display is detected:

```sh
ssh root@homeassistant.local -p 22222
ls /dev/i2c*          # should show /dev/i2c-1
i2cdetect -y 1        # should show 0x3c
```

## Options

| Option | Default | Description |
|--------|---------|-------------|
| `script` | `monitor` | Display layout: `monitor`, `stats`, or `psutil` |
| `rotation` | `1` | `1` = normal, `2` = 180° (upside-down mount) |

To change options after install, edit `/mnt/data/supervisor/addons/data/local_oled_stats/options.json` on the host and restart the add-on:

```sh
printf '{"script":"monitor","rotation":2}\n' \
  > /mnt/data/supervisor/addons/data/local_oled_stats/options.json
ha apps restart local_oled_stats
```

## Notes

- Uses `luma.oled` (not the Adafruit CircuitPython stack, which fails inside Docker containers due to platform detection).
- Temperature is read from `/sys/class/thermal/thermal_zone0/temp`.
- `host_network: true` is required so the container reports the Pi's real IP address rather than the Docker bridge address.
- The add-on starts automatically on every HA reboot (`boot: auto`).
