# Tutorial Tools

## Purpose

Define the reusable calculator, temperature conversion, and live weather tools used by tutorial agents.

## Requirements

### Requirement: Calculator tool performs supported arithmetic
The system SHALL provide a callable calculator tool that accepts two numeric values and an operation name. It MUST support `add`, `subtract`, `multiply`, and `divide`.

#### Scenario: Addition succeeds
- **WHEN** the calculator receives `2`, `3`, and `add`
- **THEN** it returns `5`

#### Scenario: Unsupported operation is rejected
- **WHEN** the calculator receives an operation other than `add`, `subtract`, `multiply`, or `divide`
- **THEN** it raises `ValueError`

#### Scenario: Division by zero is rejected
- **WHEN** the calculator receives `divide` with a second value of zero
- **THEN** it raises `ValueError`

### Requirement: Temperature conversion tool converts between supported scales
The system SHALL provide a callable temperature conversion tool that accepts a numeric temperature and an input unit. It MUST convert Celsius to Fahrenheit and Fahrenheit to Celsius, accepting supported unit names case-insensitively.

#### Scenario: Celsius converts to Fahrenheit
- **WHEN** the conversion tool receives `0` and `celsius`
- **THEN** it returns `32`

#### Scenario: Fahrenheit converts to Celsius
- **WHEN** the conversion tool receives `212` and `fahrenheit`
- **THEN** it returns `100`

#### Scenario: Unsupported unit is rejected
- **WHEN** the conversion tool receives a unit other than Celsius or Fahrenheit
- **THEN** it raises `ValueError`

### Requirement: Weather tool returns live location data
The system SHALL provide a callable weather lookup tool that resolves locations with Open-Meteo and returns current weather data. It MUST reject locations that cannot be resolved and failures from the public API.

#### Scenario: Live weather lookup succeeds
- **WHEN** a location resolves and Open-Meteo returns current weather data
- **THEN** the tool returns the resolved location, Celsius temperature, and decoded weather condition

#### Scenario: Live weather lookup fails
- **WHEN** the location cannot be resolved or the API request fails
- **THEN** the tool raises `ValueError`