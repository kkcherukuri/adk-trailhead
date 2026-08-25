# Async Agent Runner

## Purpose

Define the asynchronous in-memory runner example for the utility agent.

## Requirements

### Requirement: Async example runs the utility agent
The system SHALL provide a runnable asynchronous Python example that creates an in-memory ADK session and invokes the utility agent with `Runner.run_async`.

#### Scenario: Query produces a final response
- **WHEN** the async example receives a query
- **THEN** it prints the final text response from the utility agent

#### Scenario: No query is supplied
- **WHEN** the async example runs without command-line arguments
- **THEN** it uses its documented default query

### Requirement: Async flow is testable without a model request
The system SHALL allow the async helper to receive test doubles for the runner and session service.

#### Scenario: Fake runner yields a final event
- **WHEN** a fake runner yields a final text event
- **THEN** the helper returns that text without invoking a model