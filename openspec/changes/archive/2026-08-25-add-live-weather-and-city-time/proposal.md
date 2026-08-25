## Why

Static weather text does not demonstrate how an agent tool safely obtains current information. A public weather API and a separate city-time tool introduce external data and time zones while keeping the tutorial credential-free.

## What Changes

- Replace the in-code weather mapping with an Open-Meteo geocoding and current-weather lookup.
- Add a city-time tool using a fixed, documented city-to-IANA-time-zone mapping.
- Add mocked network tests and deterministic time tests.

## Capabilities

### New Capabilities
- `live-weather`: Current weather lookup through Open-Meteo.
- `city-time`: Current local time for a supported in-code city list.

### Modified Capabilities
- `tutorial-tools`: Weather lookup changes from static mapping to live public API data.

## Impact

- Updates the tools module and tests.
- Adds network dependency at runtime only for weather; no API key or new package is required.