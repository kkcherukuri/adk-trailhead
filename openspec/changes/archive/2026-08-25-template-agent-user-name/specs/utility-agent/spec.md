## ADDED Requirements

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