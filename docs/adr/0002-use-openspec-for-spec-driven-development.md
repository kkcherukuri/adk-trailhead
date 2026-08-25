# ADR 0002: Use OpenSpec for Spec-Driven Development

## Status

Accepted

## Context

ADK Trailhead is a tutorial project that will grow through small, teachable changes. The project needs a durable record of intended behavior, design decisions, implementation tasks, and validated outcomes so examples remain coherent as the agent and tools evolve.

## Decision

Use OpenSpec as the required workflow for planned behavior changes. Before implementation, create or update the relevant OpenSpec change artifacts. Validate the change after implementation, sync completed capability specs into `openspec/specs`, and archive completed changes under `openspec/changes/archive`.

## Consequences

- The main specs in `openspec/specs` are the current behavioral source of truth.
- Active changes must describe their proposal, design, specifications, and tasks before implementation.
- Completed changes must have their tasks marked complete and pass strict OpenSpec validation before archival.
- Documentation and ADRs must be updated when a change affects user-facing workflows, configuration, or architecture.

## Alternatives Considered

- Documentation-only planning: simpler, but does not provide a structured, validated behavior history.
- Issue-only planning: useful for discussion, but insufficient as a durable specification catalog.