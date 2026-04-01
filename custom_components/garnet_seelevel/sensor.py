"""Sensor platform for Garnet SeeLevel integration."""

from __future__ import annotations

import logging

from homeassistant.components.bluetooth import (
    BluetoothScanningMode,
    BluetoothServiceInfoBleak,
)
from homeassistant.components.bluetooth.passive_update_processor import (
    PassiveBluetoothDataProcessor,
    PassiveBluetoothDataUpdate,
    PassiveBluetoothEntityKey,
    PassiveBluetoothProcessorCoordinator,
    PassiveBluetoothProcessorEntity,
)
from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorEntityDescription,
    SensorStateClass,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import (
    PERCENTAGE,
    UnitOfElectricPotential,
    UnitOfTemperature,
)
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .bluetooth import GarnetSensorReading, parse_manufacturer_data
from .const import (
    CONF_COACH_ID,
    DOMAIN,
    SENSOR_NAMES,
    TANK_SENSOR_TYPES,
    TEMP_SENSOR_TYPES,
    GarnetSensorType,
)

_LOGGER = logging.getLogger(__name__)


def _sensor_description(
    sensor_type: GarnetSensorType,
) -> SensorEntityDescription:
    """Build a SensorEntityDescription for a given Garnet sensor type."""
    name = SENSOR_NAMES[sensor_type]
    key = sensor_type.name.lower()

    if sensor_type == GarnetSensorType.BATTERY:
        return SensorEntityDescription(
            key=key,
            name=name,
            device_class=SensorDeviceClass.VOLTAGE,
            state_class=SensorStateClass.MEASUREMENT,
            native_unit_of_measurement=UnitOfElectricPotential.VOLT,
        )

    if sensor_type in TEMP_SENSOR_TYPES:
        return SensorEntityDescription(
            key=key,
            name=name,
            device_class=SensorDeviceClass.TEMPERATURE,
            state_class=SensorStateClass.MEASUREMENT,
            native_unit_of_measurement=UnitOfTemperature.FAHRENHEIT,
        )

    # Tank / level sensors.
    return SensorEntityDescription(
        key=key,
        name=name,
        state_class=SensorStateClass.MEASUREMENT,
        native_unit_of_measurement=PERCENTAGE,
        icon="mdi:water-percent",
    )


def _sensor_update_to_bluetooth_data_update(
    reading: GarnetSensorReading,
) -> PassiveBluetoothDataUpdate:
    """Convert a parsed sensor reading into a PassiveBluetoothDataUpdate."""
    description = _sensor_description(reading.sensor_type)
    entity_key = PassiveBluetoothEntityKey(
        key=description.key, device_id=reading.coach_id
    )
    return PassiveBluetoothDataUpdate(
        devices={},
        entity_descriptions={entity_key: description},
        entity_data={entity_key: reading.value},
        entity_names={entity_key: description.name},
    )


def _process_service_info(
    service_info: BluetoothServiceInfoBleak,
) -> PassiveBluetoothDataUpdate:
    """Process a Bluetooth service info into a data update."""
    reading = parse_manufacturer_data(
        service_info.advertisement.manufacturer_data
    )
    if reading is None:
        return PassiveBluetoothDataUpdate(
            devices={},
            entity_descriptions={},
            entity_data={},
            entity_names={},
        )
    return _sensor_update_to_bluetooth_data_update(reading)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up Garnet SeeLevel sensors from a config entry."""
    coordinator: PassiveBluetoothProcessorCoordinator = hass.data[DOMAIN][
        entry.entry_id
    ]
    processor = PassiveBluetoothDataProcessor(_process_service_info)

    entry.async_on_unload(
        processor.async_add_entities_listener(
            GarnetSeeLevelSensor, async_add_entities
        )
    )
    entry.async_on_unload(coordinator.async_register_processor(processor))


class GarnetSeeLevelSensor(PassiveBluetoothProcessorEntity, SensorEntity):
    """Representation of a Garnet SeeLevel sensor."""

    @property
    def native_value(self) -> float | None:
        """Return the sensor value."""
        return self.processor.entity_data.get(self.entity_key)  # type: ignore[return-value]
