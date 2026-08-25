## Why

The utility agent currently has no access to optional user identity in its instruction. An ADK state template allows the agent to personalize behavior when a name is supplied without requiring it for normal use.

## What Changes

- Add the optional `{user:name?}` placeholder to the utility-agent instruction.
- Preserve the existing tool-use guidance.
- Test that the instruction retains the optional placeholder.

## Capabilities

### New Capabilities

None.

### Modified Capabilities
- `utility-agent`: The agent instruction supports an optional user-name state value.

## Impact

- Updates the utility agent instruction and construction tests.
- Does not change the model, tools, or required environment variables.