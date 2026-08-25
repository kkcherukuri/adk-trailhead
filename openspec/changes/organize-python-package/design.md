## Context

The repository has a single reusable module at its root. The tutorial will grow to include tools, agents, and runnable examples, so application code needs a stable package boundary while tests remain separate.

## Goals / Non-Goals

**Goals:**

- Adopt a standard `src/adk_trailhead/` package.
- Separate reusable tools, future agents, and future examples by responsibility.
- Keep the existing tutorial tool behavior unchanged.

**Non-Goals:**

- Publishing the package to PyPI.
- Adding an ADK agent in this structural change.
- Supporting the former root-level `tutorial_tools` import.

## Decisions

- Use `src/adk_trailhead/` to prevent accidental imports from the repository root and make installed-package behavior explicit.
- Move the current tool module to `src/adk_trailhead/tools/tutorial_tools.py` and expose it through an explicit `tools` subpackage.
- Reserve `src/adk_trailhead/agents/` for agent definitions and `examples/` for runnable tutorial scripts. Empty placeholder directories are not created until they contain code.
- Configure pytest with `pythonpath = ["src"]`, then update tests to use the package import path.

## Risks / Trade-offs

- [Existing imports break] -> This uncommitted tutorial project has one test import, which is updated and tested in the same change.
- [More directories for a small project] -> The structure uses only one package and one subpackage; additional directories are deferred until needed.