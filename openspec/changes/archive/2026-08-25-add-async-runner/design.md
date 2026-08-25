## Context

The utility agent is currently run through the ADK CLI. ADK's `Runner.run_async` is an async generator that requires a session and a user message.

## Goals / Non-Goals

**Goals:** Show a compact async entry point that returns the agent's final text response.

**Non-Goals:** Persist sessions, stream a web response, or create another agent.

## Decisions

- Put the runnable script in `examples/run_async.py`.
- Use `InMemorySessionService` so the example leaves no persistent session state.
- Accept an optional query from the command line, with a calculator prompt as the default.
- Keep the event-loop helper testable by accepting an injected runner and session service.

## Risks / Trade-offs

- [The model request needs network access] -> Tests use a fake async runner and do not invoke the model.