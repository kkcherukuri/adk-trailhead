# Python Package Layout

## Purpose

Define the importable source-package structure for reusable ADK Trailhead tutorial code.

## Requirements

### Requirement: Tutorial code uses an importable source package
The system SHALL place reusable tutorial Python code under `src/adk_trailhead/`. Reusable tool modules MUST be organized under the `adk_trailhead.tools` package.

#### Scenario: Tutorial tools import from the package
- **WHEN** tests import the calculator, temperature conversion, and weather lookup functions
- **THEN** they import them from `adk_trailhead.tools.tutorial_tools`

### Requirement: Existing tutorial tool behavior is preserved
The system SHALL preserve the calculator, temperature conversion, and weather lookup behavior after the source layout migration.

#### Scenario: Tool test suite runs from the source layout
- **WHEN** the project test suite runs
- **THEN** all tutorial tool tests pass using the source package import path