## Why

The tutorial tools are ready but not yet available to an ADK model. A first utility agent demonstrates how to configure an ADK agent from local environment settings and provide existing functions as tools.

## What Changes

- Add an ADK utility agent entry point exposing `root_agent`.
- Load `ADK_MODEL` from the ignored local environment file.
- Register calculator, temperature, weather, and city-time tools.

## Capabilities

### New Capabilities
- `utility-agent`: An ADK agent configured from the local model environment and existing tutorial tools.

### Modified Capabilities

None.

## Impact

- Adds agent source code and construction tests.
- Uses existing `google-adk` and `python-dotenv` dependencies.