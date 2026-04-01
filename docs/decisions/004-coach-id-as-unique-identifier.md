# ADR-004: Use Coach ID as Unique Device Identifier

## Status

Accepted

## Context

Each Garnet 709-BT device broadcasts a 3-byte Coach ID (bytes 0–2 of the manufacturer data) that is hardware-assigned and unique to each unit. The BLE MAC address is also available but can change on some BLE devices or across firmware updates.

## Decision

Use the Coach ID (formatted as uppercase hex, e.g., `"A1B2C3"`) as the primary device identifier for config entry unique IDs and entity unique IDs. The BLE MAC address is stored for Bluetooth scanning coordination but is not used as the primary key.

## Consequences

- Config entries keyed by `garnet_{coach_id}` prevent duplicate setups even if the BLE MAC changes.
- Entity unique IDs are stable across hardware address changes.
- If two physical devices ever share a Coach ID (manufacturing defect), they would conflict — considered extremely unlikely.
