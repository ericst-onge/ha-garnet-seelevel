# ADR-002: Match on Cypress Semiconductor Company ID 305

## Status

Accepted

## Context

Garnet 709-BT devices transmit BLE advertisements using Manufacturer Specific Data with Company ID 305 (0x0131), which is registered to Cypress Semiconductor. This company ID is not exclusive to Garnet — other Cypress-based BLE devices may also use it.

## Decision

Use Company ID 305 in `manifest.json` for Bluetooth discovery matching. Further validation (minimum payload length, valid sensor number range) is performed in the parsing layer to reject non-Garnet advertisements.

## Consequences

- Home Assistant will route all Company ID 305 advertisements to this integration for inspection.
- The parser must gracefully reject non-Garnet payloads (e.g., unknown sensor numbers, short data) without logging errors.
- If another integration also matches on Company ID 305, HA will present both during discovery and the user chooses which to configure.
