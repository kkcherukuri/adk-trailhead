## ADDED Requirements

### Requirement: City time tool uses the supported city list
The system SHALL provide a city-time tool backed by an in-code mapping of supported city names to IANA time zones.

#### Scenario: Supported city returns local time
- **WHEN** the city-time tool receives a supported city name
- **THEN** it returns the city name and its current local time

#### Scenario: City matching ignores case and surrounding whitespace
- **WHEN** the city-time tool receives a supported city name with different case or surrounding whitespace
- **THEN** it returns that city's local time

#### Scenario: Unknown city is rejected
- **WHEN** the city-time tool receives a city outside the mapping
- **THEN** it raises `ValueError`