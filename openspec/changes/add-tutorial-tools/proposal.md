## Why

The first ADK agent needs simple, deterministic tools that demonstrate typed inputs, return values, and error handling without relying on external services. Calculator, temperature conversion, and in-memory weather lookup give learners useful examples before introducing remote APIs.

## What Changes

- Add a calculator tool that performs an explicitly requested arithmetic operation on two numbers.
- Add a temperature conversion tool that converts between Celsius and Fahrenheit.
- Add a weather lookup tool backed by a documented in-code location-to-weather mapping.
- Add focused tests that define supported inputs, errors, and deterministic weather results.

## Capabilities

### New Capabilities
- `tutorial-tools`: Deterministic callable tools for arithmetic, temperature conversion, and local weather lookup.

### Modified Capabilities

None.

## Impact

- Adds a tutorial tool module and tests.
- Does not require credentials, network access, or additional runtime dependencies.
- These functions will be ready to pass to an ADK agent in a later tutorial step.