# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- Initial integration scaffold for Garnet SeeLevel II 709-BTP3/BTP7.
- Passive BLE advertisement parsing for Company ID 305 (Cypress Semiconductor).
- Config flow with auto-discovery of nearby Garnet coaches.
- Sensor entities for all 14 sensor types: Fresh, Black, Gray, LPG, LPG 2, Galley, Galley 2, Temp 1–4, Chemical, Chemical 2, and Battery.
- Battery voltage sensor with raw-value ÷ 10 conversion.
- Tank level sensors reported as percentage (0–100%).
- Temperature sensors reported in °F.
- Support for multiple coaches via separate config entries.
- Decision records in `docs/decisions/`.
