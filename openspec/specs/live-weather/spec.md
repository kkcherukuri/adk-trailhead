# Live Weather

## Purpose

Define current weather lookup behavior backed by the public Open-Meteo API.

## Requirements

### Requirement: Weather tool retrieves current public API data
The system SHALL provide a weather tool that resolves a requested location through Open-Meteo and returns its current Celsius temperature and decoded weather condition.

#### Scenario: Known location returns current weather
- **WHEN** Open-Meteo returns a geocoding result and current weather data
- **THEN** the tool returns the resolved location, temperature, and condition

#### Scenario: Location is absent from geocoding results
- **WHEN** Open-Meteo returns no matching location
- **THEN** the tool raises `ValueError`

#### Scenario: Public API request fails
- **WHEN** an Open-Meteo request fails
- **THEN** the tool raises `ValueError`