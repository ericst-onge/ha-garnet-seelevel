"""BLE advertisement parsing for Garnet SeeLevel 709-BT devices."""

from __future__ import annotations

import logging
from dataclasses import dataclass

from .const import CYPRESS_COMPANY_ID, GarnetSensorType

_LOGGER = logging.getLogger(__name__)

# Minimum expected manufacturer data length:
# 3 (coach ID) + 1 (sensor number) + 3 (sensor data) = 7 bytes.
_MIN_MFR_DATA_LEN = 7


@dataclass(frozen=True)
class GarnetSensorReading:
    """A single parsed sensor reading from a Garnet BLE advertisement."""

    coach_id: str
    sensor_type: GarnetSensorType
    raw_value: str
    value: float | None


def parse_coach_id(data: bytes) -> str:
    """Extract the 3-byte Coach ID as a hex string."""
    return data[0:3].hex().upper()


def parse_manufacturer_data(
    manufacturer_data: dict[int, bytes],
) -> GarnetSensorReading | None:
    """Parse Garnet manufacturer-specific data from a BLE advertisement.

    Returns a GarnetSensorReading if the data is valid, or None otherwise.
    """
    raw = manufacturer_data.get(CYPRESS_COMPANY_ID)
    if raw is None:
        return None

    if len(raw) < _MIN_MFR_DATA_LEN:
        _LOGGER.debug(
            "Garnet manufacturer data too short: %d bytes (need %d)",
            len(raw),
            _MIN_MFR_DATA_LEN,
        )
        return None

    coach_id = parse_coach_id(raw)

    sensor_number = raw[3]
    try:
        sensor_type = GarnetSensorType(sensor_number)
    except ValueError:
        _LOGGER.debug("Unknown Garnet sensor number: %d", sensor_number)
        return None

    # Bytes 4-6 are ASCII characters representing the sensor value.
    raw_value = raw[4:7].decode("ascii", errors="replace").strip()

    value = _decode_value(sensor_type, raw_value)

    return GarnetSensorReading(
        coach_id=coach_id,
        sensor_type=sensor_type,
        raw_value=raw_value,
        value=value,
    )


def _decode_value(sensor_type: GarnetSensorType, raw_value: str) -> float | None:
    """Decode the raw ASCII value into a float, applying sensor-specific scaling."""
    try:
        numeric = float(raw_value)
    except ValueError:
        _LOGGER.debug(
            "Could not parse numeric value from %r for sensor %s",
            raw_value,
            sensor_type.name,
        )
        return None

    if sensor_type == GarnetSensorType.BATTERY:
        # Battery is transmitted as voltage × 10.
        return round(numeric / 10.0, 1)

    return numeric
