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

### Requirement: Utility agent supports an optional user name
The system SHALL include the optional ADK state placeholder `{user:name?}` in the utility-agent instruction.

#### Scenario: User name state is absent
- **WHEN** the utility agent runs without a `user:name` state value
- **THEN** the optional placeholder does not prevent the agent from running

#### Scenario: User name state is present
- **WHEN** the utility agent receives a `user:name` state value
- **THEN** ADK can resolve the placeholder and the agent addresses the user by name in its final response

### Requirement: Async example accepts an optional user name
The system SHALL allow the asynchronous utility-agent example to accept `--name <name>` and create its session with `user:name` state.

#### Scenario: Async example receives a name
- **WHEN** the async example runs with `--name Krishna`
- **THEN** it creates the ADK session with `{"user:name": "Krishna"}`