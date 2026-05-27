# ha-oled-stats

> **Credit:** This is primarily the work of [@mklements](https://github.com/mklements) and contributors to [mklements/OLED_Stats](https://github.com/mklements/OLED_Stats). The Home Assistant OS adaptation was worked out by [@4ngel2769](https://github.com/4ngel2769) and [@Macleykun](https://github.com/Macleykun) in [mklements/OLED_Stats#28](https://github.com/mklements/OLED_Stats/issues/28) — @4ngel2769 diagnosed the HAOS-specific problems and provided the setup directions, and @Macleykun helped follow up on the solution. This repository just packages that work as an installable Home Assistant add-on to make it easier to deploy.

---

Home Assistant add-on repository: display system stats on a 128×64 SSD1306 OLED connected via I2C to your Home Assistant Pi.

## Add-ons

### [OLED Stats Display](oled_stats/)

Shows CPU load, RAM usage, disk usage, temperature, and IP address on a 128×64 SSD1306 OLED. Three display layouts available: icon+text, text-only, and a psutil-based variant.

## Installation

1. In Home Assistant, go to **Settings → Add-ons → Add-on Store**.
2. Click the three-dot menu (⋮) in the top right and choose **Repositories**.
3. Add this URL:
   ```
   https://github.com/georgestephanis/ha-oled-stats
   ```
4. The **OLED Stats Display** add-on will appear in the store. Click it, then **Install**.

See the [add-on README](oled_stats/README.md) for hardware setup, I2C configuration, and options.
