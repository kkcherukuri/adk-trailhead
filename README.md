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
- `openspec/specs/`: current behavioral specifications.
- `openspec/changes/`: active changes; completed change history is in `openspec/changes/archive/`.

## Spec-Driven Workflow

Plan behavior changes in OpenSpec before implementation. After implementation,
validate the change, sync its capability specs into the main catalog, and archive
the completed change. The main specifications in `openspec/specs/` describe the
current behavior.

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

### Async Python Script

Run the asynchronous Python example with its default query:

```powershell
uv run python examples/run_async.py
```

Pass a custom query as command-line arguments:

```powershell
uv run python examples/run_async.py "What time is it in Tokyo?"
```

Pass a user name as optional ADK session state:

```powershell
uv run python examples/run_async.py --name Krishna "What time is it in Tokyo?"
```

Print calculator, weather, and city-time tool calls and results while the async
example runs:

```powershell
uv run python examples/run_async.py --trace "What is 12 multiplied by 7?"
```

Combine `--name` and `--trace` when needed:

```powershell
uv run python examples/run_async.py --name Krishna --trace "What time is it in Tokyo?"
```

### Web Interface

Start the local ADK web interface:

```powershell
uv run adk web src/adk_trailhead/agents/utility_agent --port 8000
```

Open `http://127.0.0.1:8000` in a browser and select `utility_agent`. The web
server is for local development and has no authentication, so do not expose it
to an untrusted or public network.

The calculator accepts named operations such as `multiply` and common symbols such
as `*`.

The utility-agent instruction includes the optional ADK state placeholder
`{user:name?}`. A caller can supply `user:name` to personalize the instruction,
but the agent runs normally when the state value is absent. When a name is
supplied, the agent addresses that person by name in its final response.

The city-time tool supports Cairo, Dubai, Hyderabad, London, Los Angeles, Mexico
City, New York, Paris, Sao Paulo, Singapore, Sydney, and Tokyo. For an unsupported
city, it returns the supported choices for the agent to relay.
