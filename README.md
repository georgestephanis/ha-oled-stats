# ha-oled-stats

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
