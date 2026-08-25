## Context

The project has four callable tools and local environment configuration, but no ADK agent. ADK discovers an `agent.py` entry point through its `root_agent` symbol.

## Goals / Non-Goals

**Goals:** Create a directly runnable ADK utility agent that reads `ADK_MODEL` and exposes all existing tools.

**Non-Goals:** Execute model requests in tests, add memory, or add tool-specific prompts beyond clear instructions.

## Decisions

- Place the entry point at `src/adk_trailhead/agents/utility_agent/agent.py` with a module-level `root_agent`.
- Call `load_dotenv()` before reading `ADK_MODEL`; reject a missing value with a clear runtime error.
- Use a small `create_utility_agent(model_name)` factory to make construction testable without module reloads.
- Accept common arithmetic symbols in the calculator tool because models can emit `*` instead of the documented `multiply` name.
- Test names and model selection only; tests never invoke the network or a model.

## Risks / Trade-offs

- [Missing `.env`] -> The agent reports that `ADK_MODEL` must be configured.
- [Live weather can fail] -> The agent receives the tool's existing clear `ValueError`.