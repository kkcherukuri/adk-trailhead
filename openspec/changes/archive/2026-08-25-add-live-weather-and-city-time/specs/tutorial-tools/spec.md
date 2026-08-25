## MODIFIED Requirements

### Requirement: Weather tool returns live location data
The system SHALL provide a callable weather lookup tool that resolves locations with Open-Meteo and returns current weather data. It MUST reject locations that cannot be resolved and failures from the public API.

#### Scenario: Live weather lookup succeeds
- **WHEN** a location resolves and Open-Meteo returns current weather data
- **THEN** the tool returns the resolved location, Celsius temperature, and decoded weather condition

#### Scenario: Live weather lookup fails
- **WHEN** the location cannot be resolved or the API request fails
- **THEN** the tool raises `ValueError`