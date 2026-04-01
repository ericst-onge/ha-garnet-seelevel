# ADR-001: Use Passive BLE Scanning Only

## Status

Accepted

## Context

The Garnet 709-BT is a BLE Broadcaster — it advertises sensor data without requiring a connection. Home Assistant supports both active (connect-to-device) and passive (listen-for-advertisements) BLE scanning modes.

## Decision

Use `BluetoothScanningMode.PASSIVE` exclusively. The integration will never attempt to connect to the Garnet device.

## Consequences

- Lower power consumption on both the HA host and the Garnet hardware.
- Simpler code — no connection management, retry logic, or GATT service handling.
- Data arrives as the device cycles through its sensors; the integration must accumulate readings over multiple advertisement packets to build a complete picture.
- No ability to configure or command the device (not needed for this hardware).
