# City Time

## Purpose

Define local-time lookup behavior for the in-code list of supported cities.

## Requirements

### Requirement: City time tool uses the supported city list
The system SHALL provide a city-time tool backed by an in-code mapping of supported city names to IANA time zones. It MUST return a helpful message that names the supported cities when a requested city is absent from the mapping.

#### Scenario: Supported city returns local time
- **WHEN** the city-time tool receives a supported city name
- **THEN** it returns the city name and its current local time

#### Scenario: City matching ignores case and surrounding whitespace
- **WHEN** the city-time tool receives a supported city name with different case or surrounding whitespace
- **THEN** it returns that city's local time

#### Scenario: Unknown city returns supported choices
- **WHEN** the city-time tool receives a city outside the mapping
- **THEN** it returns a message that identifies the requested city as unsupported and lists supported cities