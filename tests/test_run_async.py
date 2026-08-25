import asyncio
import importlib.util
from pathlib import Path
from types import SimpleNamespace


def load_async_example() -> object:
    script_path = Path(__file__).parents[1] / "examples" / "run_async.py"
    specification = importlib.util.spec_from_file_location("run_async", script_path)
    if specification is None or specification.loader is None:
        raise RuntimeError("Could not load the async example.")
    module = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


class FakeSessionService:
    async def create_session(self, **_: object) -> SimpleNamespace:
        return SimpleNamespace(id="test-session")


class FakeRunner:
    def __init__(self) -> None:
        self.arguments: dict[str, object] | None = None

    async def run_async(self, **arguments: object):
        self.arguments = arguments
        yield SimpleNamespace(
            content=SimpleNamespace(
                parts=[SimpleNamespace(text="42", function_call=None, function_response=None)]
            ),
            is_final_response=lambda: True,
        )


def test_run_query_returns_final_response() -> None:
    example = load_async_example()
    runner = FakeRunner()

    response = asyncio.run(
        example.run_query("What is 6 multiplied by 7?", runner, FakeSessionService())
    )

    assert response == "42"
    assert runner.arguments is not None
    assert runner.arguments["user_id"] == "tutorial_user"
    assert runner.arguments["session_id"] == "test-session"


class TraceRunner:
    async def run_async(self, **_: object):
        yield SimpleNamespace(
            content=SimpleNamespace(
                parts=[
                    SimpleNamespace(
                        text=None,
                        function_call=SimpleNamespace(
                            name="calculate", args={"first_number": 6, "second_number": 7}
                        ),
                        function_response=None,
                    )
                ]
            ),
            is_final_response=lambda: False,
        )
        yield SimpleNamespace(
            content=SimpleNamespace(
                parts=[
                    SimpleNamespace(
                        text=None,
                        function_call=None,
                        function_response=SimpleNamespace(
                            name="calculate", response={"result": 42}
                        ),
                    )
                ]
            ),
            is_final_response=lambda: False,
        )
        yield SimpleNamespace(
            content=SimpleNamespace(
                parts=[SimpleNamespace(text="42", function_call=None, function_response=None)]
            ),
            is_final_response=lambda: True,
        )


def test_run_query_traces_tool_events() -> None:
    example = load_async_example()
    trace_lines: list[str] = []

    response = asyncio.run(
        example.run_query(
            "What is 6 multiplied by 7?",
            TraceRunner(),
            FakeSessionService(),
            trace=True,
            trace_writer=trace_lines.append,
        )
    )

    assert response == "42"
    assert trace_lines == [
        "TOOL CALL: calculate arguments={'first_number': 6, 'second_number': 7}",
        "TOOL RESPONSE: calculate result={'result': 42}",
    ]