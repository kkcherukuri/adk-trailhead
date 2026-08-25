# Utility Agent

## Purpose

Define the environment-configured ADK agent that exposes the tutorial utility tools.

## Requirements

### Requirement: Utility agent is configured from the environment
The system SHALL provide an ADK `root_agent` that uses the non-empty `ADK_MODEL` environment variable after loading local dotenv configuration.

#### Scenario: Configured model creates the agent
- **WHEN** `ADK_MODEL` has a non-empty value
- **THEN** the utility agent uses that model value

#### Scenario: Model configuration is absent
- **WHEN** `ADK_MODEL` is absent or empty
- **THEN** agent construction raises `RuntimeError`

### Requirement: Utility agent registers tutorial tools
The system SHALL register calculator, temperature conversion, live weather, and city-time callables with the utility agent.

#### Scenario: Agent initializes
- **WHEN** the utility agent is constructed
- **THEN** all four tutorial tool callables are present

### Requirement: Utility agent supports common arithmetic notation
The system SHALL allow calculator tool calls to use the named operations and the common symbols `+`, `-`, `*`, and `/`.

#### Scenario: Model sends a multiplication symbol
- **WHEN** the utility agent invokes the calculator with `*`
- **THEN** the calculator returns the multiplication result