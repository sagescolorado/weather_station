# Off-Grid Solar Weather Station

**Status:** Working · **Category:** Home Automation

Pi Zero 2 W weather station with wind, rain and environmental sensors, publishing to Adafruit IO and the website.

## Hardware
- Raspberry Pi Zero 2 W
- Pimoroni Enviro Weather HAT
- Anemometer + rain gauge (RJ-11)
- Camera Module 3
- 12 V 15 Ah LiFePO4, 100 W panel, 30 A MPPT

## Software
- Python (weatherhat library)
- Adafruit IO client
- JSON feed for sagescolorado.com

## Features
- Temperature, humidity, pressure, light, wind speed/direction, rain
- Readings in F and bar
- Website weather refreshes every ~60 s

## Code
Source runs on: **Pi Zero 2 W**. Push updates from that machine with [`sync-to-github.sh`](https://github.com/sagescolorado/sagescolorado.github.io/blob/main/tools/sync-to-github.sh):

```bash
./sync-to-github.sh weather_station /path/to/project
```

## Secrets
Wi-Fi, MQTT, API keys and tokens live in a git-ignored `.env` (see `.env.example`) — never in committed code.

---
Part of the [Sages Colorado project portfolio](https://sagescolorado.github.io/).
