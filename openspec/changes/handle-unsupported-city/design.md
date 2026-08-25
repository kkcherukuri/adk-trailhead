## Context

`get_city_time` currently raises `ValueError` for city names absent from its fixed mapping. ADK reports this as a tool execution error, which is inappropriate for expected conversational input.

## Goals / Non-Goals

**Goals:** Return a concise supported-city message for unsupported city names.

**Non-Goals:** Add location geocoding, infer a city, or suppress genuine system errors.

## Decisions

- Return a string naming the unsupported city and the available cities.
- Keep the existing formatted string result for supported cities.
- Update the unit test from an exception assertion to a result assertion.

## Risks / Trade-offs

- [Model repeats the message verbatim] -> The message is already suitable for a user-facing response.