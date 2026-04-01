"""Config flow for Garnet SeeLevel integration."""

from __future__ import annotations

import logging
from typing import Any

import voluptuous as vol
from homeassistant.components.bluetooth import (
    BluetoothServiceInfoBleak,
    async_discovered_service_info,
)
from homeassistant.config_entries import ConfigFlow, ConfigFlowResult
from homeassistant.const import CONF_ADDRESS

from .bluetooth import parse_manufacturer_data
from .const import CONF_COACH_ID, DOMAIN

_LOGGER = logging.getLogger(__name__)


class GarnetSeeLevelConfigFlow(ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Garnet SeeLevel."""

    VERSION = 1

    def __init__(self) -> None:
        """Initialise the config flow."""
        self._discovered_coaches: dict[str, BluetoothServiceInfoBleak] = {}
        self._coach_id: str | None = None
        self._address: str | None = None

    async def async_step_bluetooth(
        self, discovery_info: BluetoothServiceInfoBleak
    ) -> ConfigFlowResult:
        """Handle a Bluetooth discovery."""
        reading = parse_manufacturer_data(
            discovery_info.advertisement.manufacturer_data
        )
        if reading is None:
            return self.async_abort(reason="not_garnet_device")

        self._coach_id = reading.coach_id
        self._address = discovery_info.address

        # Prevent duplicate config entries for the same coach.
        await self.async_set_unique_id(f"garnet_{self._coach_id}")
        self._abort_if_unique_id_configured()

        self.context["title_placeholders"] = {"name": f"Garnet {self._coach_id}"}
        return await self.async_step_bluetooth_confirm()

    async def async_step_bluetooth_confirm(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Confirm Bluetooth discovery."""
        assert self._coach_id is not None
        assert self._address is not None

        if user_input is not None:
            return self.async_create_entry(
                title=f"Garnet {self._coach_id}",
                data={
                    CONF_COACH_ID: self._coach_id,
                    CONF_ADDRESS: self._address,
                },
            )

        return self.async_show_form(
            step_id="bluetooth_confirm",
            description_placeholders={"name": f"Garnet {self._coach_id}"},
        )

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Handle the user-initiated config flow (manual add)."""
        if user_input is not None:
            coach_id = user_input[CONF_COACH_ID]
            info = self._discovered_coaches.get(coach_id)
            if info is None:
                return self.async_abort(reason="device_not_found")

            await self.async_set_unique_id(f"garnet_{coach_id}")
            self._abort_if_unique_id_configured()

            return self.async_create_entry(
                title=f"Garnet {coach_id}",
                data={
                    CONF_COACH_ID: coach_id,
                    CONF_ADDRESS: info.address,
                },
            )

        # Scan for nearby Garnet devices.
        self._discovered_coaches = {}
        for info in async_discovered_service_info(self.hass):
            reading = parse_manufacturer_data(info.advertisement.manufacturer_data)
            if reading is not None:
                self._discovered_coaches[reading.coach_id] = info

        if not self._discovered_coaches:
            return self.async_abort(reason="no_devices_found")

        coach_options = {
            cid: f"Garnet {cid}" for cid in self._discovered_coaches
        }

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema(
                {vol.Required(CONF_COACH_ID): vol.In(coach_options)}
            ),
        )
