# Garnet SeeLevel II Integration for Home Assistant

A Home Assistant custom integration for the **Garnet SeeLevel II 709-BTP3/BTP7** RV tank monitor.

Reads BLE advertisement packets (passive scanning — no pairing required) and exposes tank levels, battery voltage, and LPG readings as Home Assistant sensors.

## Supported Hardware

- Garnet SeeLevel II 709-BTP3
- Garnet SeeLevel II 709-BTP7

## Features

- Passive BLE scanning — no connection or pairing needed
- Auto-discovery of nearby Garnet devices
- Tank level sensors (Fresh, Black, Gray, Galley, Chemical) as percentage
- LPG level sensors
- Battery voltage sensor
- Temperature sensors
- Support for multiple coaches (multiple 709-BT devices)
- UI-based configuration via Home Assistant config flow

## Installation

1. Copy the `custom_components/garnet_seelevel/` folder into your Home Assistant `custom_components/` directory.
2. Restart Home Assistant.
3. Go to **Settings → Devices & Services → Add Integration** and search for **Garnet SeeLevel**.
4. Select the discovered coach to begin monitoring.

## Sensor Types

| Sensor # | Type       | Unit | Notes                  |
|----------|------------|------|------------------------|
| 0        | Fresh      | %    | Fresh water tank       |
| 1        | Black      | %    | Black water tank       |
| 2        | Gray       | %    | Gray water tank        |
| 3        | LPG        | %    | Propane tank           |
| 4        | LPG 2      | %    | Second propane tank    |
| 5        | Galley     | %    | Galley tank            |
| 6        | Galley 2   | %    | Second galley tank     |
| 7        | Temp       | °F   | Temperature sensor     |
| 8        | Temp 2     | °F   | Temperature sensor 2   |
| 9        | Temp 3     | °F   | Temperature sensor 3   |
| 10       | Temp 4     | °F   | Temperature sensor 4   |
| 11       | Chemical   | %    | Chemical tank          |
| 12       | Chemical 2 | %    | Second chemical tank   |
| 13       | Battery    | V    | Battery voltage (÷10)  |

## How It Works

The Garnet 709-BT is a BLE Broadcaster that transmits advertisement packets using Manufacturer Specific Data with Company ID `0x0131` (305 — Cypress Semiconductor). Each packet contains data for one sensor. The device continuously cycles through its connected sensors, so the integration collects packets over time to build the full picture of all tanks.

## License

MIT
