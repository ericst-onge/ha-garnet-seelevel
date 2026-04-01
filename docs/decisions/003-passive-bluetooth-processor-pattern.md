# ADR-003: Use PassiveBluetoothProcessorCoordinator Pattern

## Status

Accepted

## Context

Home Assistant provides several patterns for BLE integrations. The `PassiveBluetoothProcessorCoordinator` + `PassiveBluetoothDataProcessor` pattern (used by integrations like `mopeka` and `sensorpush`) is designed specifically for broadcast-only BLE devices that send data via advertisements.

## Decision

Adopt the `PassiveBluetoothProcessorCoordinator` / `PassiveBluetoothDataProcessor` / `PassiveBluetoothProcessorEntity` pattern for this integration.

## Consequences

- Automatic entity creation as new sensor types are discovered in advertisements.
- Built-in handling of availability (entity goes unavailable if advertisements stop).
- Each advertisement is processed independently — fits the Garnet cycling broadcast model where each packet carries one sensor reading.
- Reduces boilerplate compared to manually managing a `DataUpdateCoordinator`.
