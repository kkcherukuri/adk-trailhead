# Agent Guidance

## Project

- This is a Python tutorial project managed with `uv`.
- Run commands from the repository root.
- Use `uv add` for runtime dependencies and `uv add --dev` for development dependencies.
- Run Python through `uv run` and synchronize the environment with `uv sync`.

## Changes

- Keep tutorial examples small, runnable, and focused on one concept.
- Keep `README.md`, `SETUP.md`, and relevant ADRs current when user-facing workflows, configuration, or documented project structure changes.
- Treat `openspec/specs/` as the current behavioral source of truth.
- For every planned behavior change, create or update an OpenSpec change with proposal, design, specifications, and tasks before implementation.
- Validate completed changes with `openspec validate <change> --strict`, sync their capability specs into `openspec/specs/`, then archive them under `openspec/changes/archive/`.
- Do not commit secrets, `.env` files, virtual environments, or generated caches.

## Validation

- Run the narrowest relevant check after a change.
- At minimum, verify examples with `uv run python <file>`.
