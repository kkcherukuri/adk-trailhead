"""Run the utility agent from an asynchronous Python application."""

import argparse
import asyncio
import sys
from collections.abc import Callable
from typing import Any

from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from adk_trailhead.agents.utility_agent.agent import root_agent

APP_NAME = "utility_agent"
USER_ID = "tutorial_user"
DEFAULT_QUERY = "What is 12 multiplied by 7? Use a tool."


def parse_arguments(command_line_arguments: list[str]) -> argparse.Namespace:
    """Parse the query and optional local tracing and user-name settings."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--name", help="Optional name stored as user:name state.")
    parser.add_argument("--trace", action="store_true", help="Print tool execution events.")
    parser.add_argument("query", nargs="*", help="Question to send to the utility agent.")
    return parser.parse_args(command_line_arguments)


def format_tool_events(event: Any) -> list[str]:
    """Format tool calls and responses from an ADK event for local tracing."""
    if not event.content or not event.content.parts:
        return []

    trace_lines = []
    for part in event.content.parts:
        function_call = getattr(part, "function_call", None)
        if function_call:
            trace_lines.append(
                f"TOOL CALL: {function_call.name} arguments={function_call.args}"
            )

        function_response = getattr(part, "function_response", None)
        if function_response:
            trace_lines.append(
                f"TOOL RESPONSE: {function_response.name} result={function_response.response}"
            )

    return trace_lines


async def run_query(
    query: str,
    runner: Any,
    session_service: Any,
    trace: bool = False,
    trace_writer: Callable[[str], None] | None = None,
    user_name: str | None = None,
) -> str:
    """Send a query to a runner and return its final text response."""
    state = {"user:name": user_name} if user_name else None
    session = await session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        state=state,
    )
    message = types.Content(
        role="user",
        parts=[types.Part(text=query)],
    )

    final_response = "The agent did not return a final response."
    async for event in runner.run_async(
        user_id=USER_ID,
        session_id=session.id,
        new_message=message,
    ):
        if trace and trace_writer:
            for trace_line in format_tool_events(event):
                trace_writer(trace_line)

        if event.is_final_response() and event.content:
            final_response = "".join(part.text or "" for part in event.content.parts)

    return final_response


async def main() -> None:
    """Create in-memory ADK services and run the utility agent."""
    arguments = parse_arguments(sys.argv[1:])
    query = " ".join(arguments.query) or DEFAULT_QUERY
    session_service = InMemorySessionService()
    runner = Runner(
        app_name=APP_NAME,
        agent=root_agent,
        session_service=session_service,
    )
    print(
        await run_query(
            query,
            runner,
            session_service,
            trace=arguments.trace,
            trace_writer=print,
            user_name=arguments.name,
        )
    )


if __name__ == "__main__":
    asyncio.run(main())