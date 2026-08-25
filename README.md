# ADK Trailhead

Python tutorials for building agents with the Google Agent Development Kit (ADK).

## Configuration

Copy `.env.example` to `.env` and supply the local API key before running an agent:

```powershell
Copy-Item .env.example .env
```

`.env` is intentionally ignored by Git. Set `ADK_MODEL` to the model available
through your configured Gemini endpoint. For deployed environments, store
credentials in the platform's secret manager and inject them as environment
variables instead of distributing `.env` files.

## Development

```powershell
uv sync
uv run ruff check .
uv run pytest
```

## Project Layout

- `src/adk_trailhead/tools/`: reusable tool functions for agents.
- `src/adk_trailhead/agents/`: ADK agent definitions.
- `tests/`: automated tests.
- `openspec/changes/`: completed and in-progress specification changes.

## Utility Agent

The first ADK agent uses the configured `ADK_MODEL` and the calculator, temperature,
live weather, and city-time tools. Run it with:

```powershell
uv run adk run src/adk_trailhead/agents/utility_agent
```

Run one prompt without entering interactive mode:

```powershell
uv run adk run src/adk_trailhead/agents/utility_agent "What is 12 multiplied by 7?"
```

The calculator accepts named operations such as `multiply` and common symbols such
as `*`.

The city-time tool supports Cairo, Dubai, Hyderabad, London, Los Angeles, Mexico
City, New York, Paris, Sao Paulo, Singapore, Sydney, and Tokyo. For an unsupported
city, it returns the supported choices for the agent to relay.
