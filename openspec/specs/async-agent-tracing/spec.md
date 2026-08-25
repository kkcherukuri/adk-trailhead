# Async Agent Tracing

## Purpose

Define opt-in local tracing for tool execution in the asynchronous agent example.

## Requirements

### Requirement: Async example can trace tool execution
The system SHALL support a `--trace` option for the asynchronous example. When enabled, it MUST print each tool call name and arguments and each tool response result.

#### Scenario: Tool call event is received
- **WHEN** the async runner emits a function-call event with tracing enabled
- **THEN** the example prints the tool name and arguments

#### Scenario: Tool response event is received
- **WHEN** the async runner emits a function-response event with tracing enabled
- **THEN** the example prints the tool name and response result

### Requirement: Default async output remains concise
The system SHALL print only the final agent response when `--trace` is not provided.

#### Scenario: Trace option is absent
- **WHEN** the async example runs without `--trace`
- **THEN** it does not print intermediate tool events