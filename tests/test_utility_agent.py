import pytest

from adk_trailhead.agents.utility_agent.agent import (
    create_utility_agent,
    get_model_name,
)


def test_utility_agent_uses_requested_model() -> None:
    agent = create_utility_agent("test-model")

    assert agent.model == "test-model"


def test_utility_agent_registers_tutorial_tools() -> None:
    agent = create_utility_agent("test-model")

    assert {tool.__name__ for tool in agent.tools} == {
        "calculate",
        "convert_temperature",
        "get_weather",
        "get_city_time",
    }


def test_utility_agent_instruction_has_optional_user_name() -> None:
    agent = create_utility_agent("test-model")

    assert "address {user:name?} by name" in agent.instruction


def test_get_model_name_rejects_missing_configuration(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.delenv("ADK_MODEL", raising=False)

    with pytest.raises(RuntimeError, match="ADK_MODEL"):
        get_model_name()