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
    def __init__(self) -> None:
        self.arguments: dict[str, object] | None = None

    async def create_session(self, **arguments: object) -> SimpleNamespace:
        self.arguments = arguments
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
    session_service = FakeSessionService()

    response = asyncio.run(
        example.run_query("What is 6 multiplied by 7?", runner, session_service)
    )

    assert response == "42"
    assert runner.arguments is not None
    assert runner.arguments["user_id"] == "tutorial_user"
    assert runner.arguments["session_id"] == "test-session"
    assert session_service.arguments is not None
    assert session_service.arguments["state"] is None


def test_run_query_passes_optional_user_name_to_session() -> None:
    example = load_async_example()
    session_service = FakeSessionService()

    asyncio.run(
        example.run_query(
            "What is 6 multiplied by 7?",
            FakeRunner(),
            session_service,
            user_name="Krishna",
        )
    )

    assert session_service.arguments is not None
    assert session_service.arguments["state"] == {"user:name": "Krishna"}


def test_parse_arguments_accepts_name_and_trace() -> None:
    example = load_async_example()

    arguments = example.parse_arguments(
        ["--name", "Krishna", "--trace", "What time is it in Tokyo?"]
    )

    assert arguments.name == "Krishna"
    assert arguments.trace is True
    assert arguments.query == ["What time is it in Tokyo?"]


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