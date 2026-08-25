## Context

ADK emits event content parts for function calls and function responses during `Runner.run_async`. The current example already consumes all events but discards intermediate steps.

## Goals / Non-Goals

**Goals:** Print readable tool calls and responses when explicitly requested.

**Non-Goals:** Persist traces, expose hidden model reasoning, or replace ADK telemetry.

## Decisions

- Parse a `--trace` command-line flag from the async example arguments.
- Inspect `function_call` and `function_response` fields on event content parts.
- Use a callback supplied to `run_query` so tests can capture trace output without redirecting standard output.
- Do not print model thoughts or partial text content.

## Risks / Trade-offs

- [Tool arguments can include sensitive data] -> The trace is opt-in and intended only for local development.