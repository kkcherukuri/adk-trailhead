## Context

The existing tool module returns weather from a local mapping. Open-Meteo provides keyless geocoding and current-weather endpoints. City time can use Python's standard `zoneinfo` database with a small in-code mapping.

## Goals / Non-Goals

**Goals:** live current weather, clear failures for missing locations or network errors, and local time for predefined cities.

**Non-Goals:** forecasts, arbitrary global time-zone search, API keys, or persistent weather caching.

## Decisions

- Use `urllib.request.urlopen` with a timeout to avoid another direct dependency.
- Call Open-Meteo geocoding first, then its forecast endpoint with `current=temperature_2m,weather_code`.
- Return a concise string containing the resolved location, Celsius temperature, and decoded WMO weather description.
- Use a `CITY_TIME_ZONES` mapping and `datetime.now(ZoneInfo(...))`; normalize city names case-insensitively.
- Inject HTTP opening and current-time functions as optional keyword-only collaborators for deterministic tests.

## Risks / Trade-offs

- [Public API unavailable] -> Raise a clear `ValueError` that the weather lookup failed.
- [City name ambiguity] -> Geocoding selects Open-Meteo's first result and reports its resolved name.
- [Limited time cities] -> Reject unknown cities with the supported city names in the error.