# ADR 0001: Use Google ADK for Tutorial Agents

## Status

Accepted

## Context

This repository teaches how to build Python agents. It needs an agent framework that supports a clear progression from a basic agent to tools, multi-agent workflows, and evaluation.

## Decision

Use the Google Agent Development Kit (ADK) as the framework for the tutorial agents. Manage the ADK dependency and any supporting packages with `uv`.

## Consequences

- Examples will use ADK concepts and conventions.
- Each tutorial agent should be independently runnable with `uv run`.
- Framework-specific credentials must remain in local environment files and never be committed.
- Larger behavior changes should begin with an OpenSpec proposal.

## Alternatives Considered

- A custom agent loop: smaller dependency surface, but distracts from the tutorial's agent concepts.
- Another agent framework: viable, but would dilute the repository's focus on ADK.