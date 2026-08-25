## Context

The project is an ADK tutorial with no agent implementation yet. The first tools need to be small enough to read in one sitting, deterministic enough to test without credentials, and shaped as regular Python callables that an ADK agent can accept later.

## Goals / Non-Goals

**Goals:**

- Provide typed Python functions for arithmetic, temperature conversion, and weather lookup.
- Keep weather data in a clearly named module-level mapping with no network dependency.
- Return simple values and raise `ValueError` for unsupported requests.
- Cover each documented behavior with `pytest` tests.

**Non-Goals:**

- Creating an ADK agent or tool wrapper in this change.
- Calling a live weather service.
- Supporting every mathematical operation, temperature scale, or location.

## Decisions

- Place functions in `tutorial_tools.py` at the repository root so the first tutorial code has a flat, approachable import path. A package structure is unnecessary until additional modules justify it.
- Use `float` inputs and outputs for arithmetic and conversion. This supports integer and decimal examples without separate overloads.
- Accept only `add`, `subtract`, `multiply`, and `divide` calculator operations. Raise `ValueError` for unsupported operations and division by zero so tool failures are clear to an agent and learner.
- Accept only `celsius` and `fahrenheit` units, case-insensitively. Convert from the input unit to the other supported unit.
- Normalize weather lookup keys with surrounding-whitespace removal and case folding. Store static weather descriptions in an in-code dictionary, raising `ValueError` when a location is absent.

## Risks / Trade-offs

- [Static weather becomes stale] -> The module documents it as demonstration data; a later change can replace the mapping with a provider-backed tool.
- [String operation and unit names are misspelled] -> Strict validation and tests make supported vocabulary explicit.
- [Root-level module does not scale] -> Move to a package only when multiple tutorial modules need shared structure.