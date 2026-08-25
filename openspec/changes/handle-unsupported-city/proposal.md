## Why

An unsupported city is expected user input, not an application failure. Raising a Python exception causes ADK to display a tool error instead of giving the model information it can relay helpfully.

## What Changes

- Return a clear supported-city message when city-time receives an unknown city.
- Preserve exceptions for unexpected runtime failures.
- Update the city-time test contract.

## Capabilities

### New Capabilities

None.

### Modified Capabilities
- `city-time`: Unknown city requests return a helpful result instead of raising an exception.

## Impact

- Updates the city-time tool and its test.
- Lets the ADK agent respond conversationally to unsupported city requests.