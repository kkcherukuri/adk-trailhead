## Why

The command-line agent runner is useful interactively, but learners also need a minimal example of calling an ADK agent from an asynchronous Python application.

## What Changes

- Add a runnable async example using `Runner.run_async`.
- Use an in-memory ADK session for the example.
- Document the async example command.

## Capabilities

### New Capabilities
- `async-agent-runner`: A runnable asynchronous Python entry point for the utility agent.

### Modified Capabilities

None.

## Impact

- Adds a Python example and focused tests.
- Reuses the existing utility agent and ADK dependency.