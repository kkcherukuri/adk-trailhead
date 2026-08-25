# Agent Guidance

## Project

- This is a Python tutorial project managed with `uv`.
- Run commands from the repository root.
- Use `uv add` for runtime dependencies and `uv add --dev` for development dependencies.
- Run Python through `uv run` and synchronize the environment with `uv sync`.

## Changes

- Keep tutorial examples small, runnable, and focused on one concept.
- Update `README.md` when a user-facing workflow changes.
- Use OpenSpec artifacts for planned behavior changes before implementation.
- Do not commit secrets, `.env` files, virtual environments, or generated caches.

## Validation

- Run the narrowest relevant check after a change.
- At minimum, verify examples with `uv run python <file>`.
