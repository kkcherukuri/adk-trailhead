## Why

The async example returns only the final response, which hides tool selection and tool results from learners. An opt-in trace makes the agent execution flow visible without adding a debugger.

## What Changes

- Add a `--trace` option to the async example.
- Print tool call names and arguments plus tool response data.
- Keep the default output limited to the final response.

## Capabilities

### New Capabilities
- `async-agent-tracing`: Opt-in tool execution tracing for the asynchronous utility-agent example.

### Modified Capabilities

None.

## Impact

- Updates the async example, tests, and usage documentation.