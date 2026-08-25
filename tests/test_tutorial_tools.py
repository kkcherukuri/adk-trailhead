import json
from datetime import datetime
from typing import Self
from zoneinfo import ZoneInfo

import pytest

from adk_trailhead.tools import tutorial_tools
from adk_trailhead.tools.tutorial_tools import (
    calculate,
    convert_temperature,
    get_city_time,
    get_weather,
)


@pytest.mark.parametrize(
    ("first_number", "second_number", "operation", "expected"),
    [
        (2, 3, "add", 5),
        (5, 3, "subtract", 2),
        (2, 3, "multiply", 6),
        (2, 3, "*", 6),
        (9, 2, "divide", 4.5),
    ],
)
def test_calculate_supported_operations(
    first_number: float, second_number: float, operation: str, expected: float
) -> None:
    assert calculate(first_number, second_number, operation) == expected


def test_calculate_rejects_unsupported_operation() -> None:
    with pytest.raises(ValueError, match="Unsupported operation"):
        calculate(2, 3, "power")


def test_calculate_rejects_division_by_zero() -> None:
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        calculate(2, 0, "divide")


@pytest.mark.parametrize(
    ("temperature", "unit", "expected"),
    [
        (0, "celsius", 32),
        (212, "fahrenheit", 100),
        (100, "CELSIUS", 212),
    ],
)
def test_convert_temperature(
    temperature: float, unit: str, expected: float
) -> None:
    assert convert_temperature(temperature, unit) == expected


def test_convert_temperature_rejects_unsupported_unit() -> None:
    with pytest.raises(ValueError, match="Unsupported temperature unit"):
        convert_temperature(20, "kelvin")


class FakeResponse:
    def __init__(self, payload: dict[str, object]) -> None:
        self.payload = payload

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *_: object) -> None:
        return None

    def read(self, *_: object) -> bytes:
        return json.dumps(self.payload).encode()


def test_get_weather_returns_live_weather(monkeypatch: pytest.MonkeyPatch) -> None:
    responses = iter(
        [
            {"results": [{"name": "London", "latitude": 51.5, "longitude": -0.1}]},
            {"current": {"temperature_2m": 14.5, "weather_code": 3}},
        ]
    )
    monkeypatch.setattr(
        tutorial_tools, "urlopen", lambda *_args, **_kwargs: FakeResponse(next(responses))
    )

    assert get_weather("London") == "London: 14.5 C, Overcast"


def test_get_weather_rejects_unknown_location(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        tutorial_tools, "urlopen", lambda *_args, **_kwargs: FakeResponse({"results": []})
    )

    with pytest.raises(ValueError, match="Location not found"):
        get_weather("Paris")


def test_get_weather_rejects_api_failure(monkeypatch: pytest.MonkeyPatch) -> None:
    def failing_urlopen(*_: object, **__: object) -> None:
        raise OSError("offline")

    monkeypatch.setattr(tutorial_tools, "urlopen", failing_urlopen)

    with pytest.raises(ValueError, match="Weather lookup failed"):
        get_weather("London")


def test_get_city_time_returns_supported_city(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        tutorial_tools,
        "_now_in_zone",
        lambda _time_zone: datetime(2026, 8, 25, 9, 30, tzinfo=ZoneInfo("Europe/London")),
    )

    assert get_city_time("London") == "London: 2026-08-25 09:30 BST"


def test_get_city_time_normalizes_city(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        tutorial_tools,
        "_now_in_zone",
        lambda _time_zone: datetime(2026, 8, 25, 16, 30, tzinfo=ZoneInfo("Asia/Tokyo")),
    )

    assert get_city_time("  TOKYO  ") == "Tokyo: 2026-08-25 16:30 JST"


def test_get_city_time_returns_hyderabad_time(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        tutorial_tools,
        "_now_in_zone",
        lambda _time_zone: datetime(2026, 8, 25, 15, 0, tzinfo=ZoneInfo("Asia/Kolkata")),
    )

    assert get_city_time("Hyderabad") == "Hyderabad: 2026-08-25 15:00 IST"


@pytest.mark.parametrize(
    ("city", "time_zone", "hour", "expected"),
    [
        ("Los Angeles", "America/Los_Angeles", 6, "Los Angeles: 2026-08-25 06:00 PDT"),
        ("Sao Paulo", "America/Sao_Paulo", 10, "Sao Paulo: 2026-08-25 10:00 -03"),
        ("Paris", "Europe/Paris", 15, "Paris: 2026-08-25 15:00 CEST"),
        ("Cairo", "Africa/Cairo", 15, "Cairo: 2026-08-25 15:00 EEST"),
        ("Dubai", "Asia/Dubai", 16, "Dubai: 2026-08-25 16:00 +04"),
        ("Singapore", "Asia/Singapore", 20, "Singapore: 2026-08-25 20:00 +08"),
        ("Sydney", "Australia/Sydney", 22, "Sydney: 2026-08-25 22:00 AEST"),
    ],
)
def test_get_city_time_returns_added_city_time(
    monkeypatch: pytest.MonkeyPatch,
    city: str,
    time_zone: str,
    hour: int,
    expected: str,
) -> None:
    monkeypatch.setattr(
        tutorial_tools,
        "_now_in_zone",
        lambda _time_zone: datetime(2026, 8, 25, hour, 0, tzinfo=ZoneInfo(time_zone)),
    )

    assert get_city_time(city) == expected


def test_get_city_time_returns_supported_cities_for_unknown_city() -> None:
    assert get_city_time("Berlin") == (
        "I cannot provide the time for Berlin. "
        "Supported cities: cairo, dubai, hyderabad, london, los angeles, mexico city, "
        "new york, paris, sao paulo, singapore, sydney, tokyo."
    )