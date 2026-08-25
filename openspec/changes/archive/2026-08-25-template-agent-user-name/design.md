## Context

ADK resolves state placeholders in agent instructions. The optional placeholder syntax `{user:name?}` allows an instruction to reference a user name when present while continuing to run when it is absent.

## Goals / Non-Goals

**Goals:** Add the exact optional user-name placeholder to the utility-agent instruction.

**Non-Goals:** Persist user state, require a user name, or alter tool behavior.

## Decisions

- Add a short introductory instruction sentence containing `{user:name?}`.
- Retain the current instructions to use tools and report errors clearly.
- Assert the placeholder in a construction test instead of invoking a model.

## Risks / Trade-offs

- [No name is supplied] -> The optional marker keeps the instruction valid without a value.