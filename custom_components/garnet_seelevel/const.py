"""Constants for the Garnet SeeLevel integration."""

from __future__ import annotations

from enum import IntEnum

DOMAIN = "garnet_seelevel"

# Cypress Semiconductor company ID used by Garnet 709-BT hardware.
CYPRESS_COMPANY_ID = 305  # 0x0131

CONF_COACH_ID = "coach_id"
CONF_DEVICE_ADDRESS = "device_address"


class GarnetSensorType(IntEnum):
    """Sensor numbers broadcast by the Garnet 709-BT."""

    FRESH = 0
    BLACK = 1
    GRAY = 2
    LPG = 3
    LPG2 = 4
    GALLEY = 5
    GALLEY2 = 6
    TEMP = 7
    TEMP2 = 8
    TEMP3 = 9
    TEMP4 = 10
    CHEMICAL = 11
    CHEMICAL2 = 12
    BATTERY = 13


# Human-readable names for each sensor type.
SENSOR_NAMES: dict[GarnetSensorType, str] = {
    GarnetSensorType.FRESH: "Fresh Water",
    GarnetSensorType.BLACK: "Black Water",
    GarnetSensorType.GRAY: "Gray Water",
    GarnetSensorType.LPG: "LPG",
    GarnetSensorType.LPG2: "LPG 2",
    GarnetSensorType.GALLEY: "Galley",
    GarnetSensorType.GALLEY2: "Galley 2",
    GarnetSensorType.TEMP: "Temperature",
    GarnetSensorType.TEMP2: "Temperature 2",
    GarnetSensorType.TEMP3: "Temperature 3",
    GarnetSensorType.TEMP4: "Temperature 4",
    GarnetSensorType.CHEMICAL: "Chemical",
    GarnetSensorType.CHEMICAL2: "Chemical 2",
    GarnetSensorType.BATTERY: "Battery Voltage",
}

# Sensor types that represent tank fill levels (percentage).
TANK_SENSOR_TYPES: set[GarnetSensorType] = {
    GarnetSensorType.FRESH,
    GarnetSensorType.BLACK,
    GarnetSensorType.GRAY,
    GarnetSensorType.LPG,
    GarnetSensorType.LPG2,
    GarnetSensorType.GALLEY,
    GarnetSensorType.GALLEY2,
    GarnetSensorType.CHEMICAL,
    GarnetSensorType.CHEMICAL2,
}

# Sensor types that represent temperature readings.
TEMP_SENSOR_TYPES: set[GarnetSensorType] = {
    GarnetSensorType.TEMP,
    GarnetSensorType.TEMP2,
    GarnetSensorType.TEMP3,
    GarnetSensorType.TEMP4,
}
