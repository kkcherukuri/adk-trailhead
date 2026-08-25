"""ADK utility agent configured with the tutorial tools."""

import os

from dotenv import load_dotenv
from google.adk.agents import Agent

from adk_trailhead.tools.tutorial_tools import (
    calculate,
    convert_temperature,
    get_city_time,
    get_weather,
)

load_dotenv()


def get_model_name() -> str:
    """Return the required model name from local environment configuration."""
    model_name = os.getenv("ADK_MODEL", "").strip()
    if not model_name:
        raise RuntimeError("ADK_MODEL must be configured in the environment.")
    return model_name


def create_utility_agent(model_name: str) -> Agent:
    """Create an ADK agent with all tutorial utility tools."""
    return Agent(
        name="utility_agent",
        model=model_name,
        description="Answers utility questions using calculator, weather, and time tools.",
        instruction=(
            "When a user name is available, address {user:name?} by name in every "
            "final response. "
            "Use the available tools whenever a request needs arithmetic, temperature "
            "conversion, current weather, or the time in a supported city. "
            "State tool errors clearly instead of guessing."
        ),
        tools=[calculate, convert_temperature, get_weather, get_city_time],
    )


root_agent = create_utility_agent(get_model_name())