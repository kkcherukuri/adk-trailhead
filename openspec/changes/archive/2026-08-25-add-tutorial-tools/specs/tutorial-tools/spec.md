## ADDED Requirements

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

### Requirement: Weather tool returns in-code location data
The system SHALL provide a callable weather lookup tool backed by an in-code mapping of locations to weather descriptions. It MUST match supported location names case-insensitively and reject unknown locations.

#### Scenario: Known location returns its weather
- **WHEN** the weather tool receives a supported location name
- **THEN** it returns the corresponding mapped weather description

#### Scenario: Location matching ignores case and surrounding whitespace
- **WHEN** the weather tool receives a supported location name with different letter case or surrounding whitespace
- **THEN** it returns the corresponding mapped weather description

#### Scenario: Unknown location is rejected
- **WHEN** the weather tool receives a location absent from the mapping
- **THEN** it raises `ValueError`