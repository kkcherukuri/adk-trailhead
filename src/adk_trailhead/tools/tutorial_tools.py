"""Small calculator, conversion, weather, and time tools for ADK tutorials."""

import json
from datetime import datetime
from typing import Any
from urllib.parse import urlencode
from urllib.request import urlopen
from zoneinfo import ZoneInfo

CITY_TIME_ZONES = {
    "cairo": "Africa/Cairo",
    "dubai": "Asia/Dubai",
    "hyderabad": "Asia/Kolkata",
    "london": "Europe/London",
    "los angeles": "America/Los_Angeles",
    "mexico city": "America/Mexico_City",
    "new york": "America/New_York",
    "paris": "Europe/Paris",
    "sao paulo": "America/Sao_Paulo",
    "singapore": "Asia/Singapore",
    "sydney": "Australia/Sydney",
    "tokyo": "Asia/Tokyo",
}

WMO_WEATHER_CONDITIONS = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snow",
    73: "Moderate snow",
    75: "Heavy snow",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    95: "Thunderstorm",
}


def calculate(first_number: float, second_number: float, operation: str) -> float:
    """Apply a supported arithmetic operation to two numbers."""
    normalized_operation = operation.strip().casefold()
    if normalized_operation in {"add", "+"}:
        return first_number + second_number
    if normalized_operation in {"subtract", "-"}:
        return first_number - second_number
    if normalized_operation in {"multiply", "*", "x"}:
        return first_number * second_number
    if normalized_operation in {"divide", "/"}:
        if second_number == 0:
            raise ValueError("Cannot divide by zero.")
        return first_number / second_number
    raise ValueError(f"Unsupported operation: {operation}")


def convert_temperature(temperature: float, unit: str) -> float:
    """Convert a Celsius or Fahrenheit temperature to the other scale."""
    normalized_unit = unit.strip().casefold()
    if normalized_unit == "celsius":
        return temperature * 9 / 5 + 32
    if normalized_unit == "fahrenheit":
        return (temperature - 32) * 5 / 9
    raise ValueError(f"Unsupported temperature unit: {unit}")


def _fetch_json(url: str) -> dict[str, Any]:
    try:
        with urlopen(url, timeout=10) as response:
            return json.load(response)
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError("Weather lookup failed.") from error


def get_weather(location: str) -> str:
    """Return current weather from Open-Meteo for a requested location."""
    geocoding_query = urlencode({"name": location, "count": 1})
    geocoding_data = _fetch_json(
        f"https://geocoding-api.open-meteo.com/v1/search?{geocoding_query}"
    )
    try:
        result = geocoding_data["results"][0]
        latitude = result["latitude"]
        longitude = result["longitude"]
        resolved_location = result["name"]
    except (KeyError, IndexError, TypeError) as error:
        raise ValueError(f"Location not found: {location}") from error

    weather_query = urlencode(
        {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,weather_code",
        }
    )
    weather_data = _fetch_json(f"https://api.open-meteo.com/v1/forecast?{weather_query}")
    try:
        current_weather = weather_data["current"]
        temperature = current_weather["temperature_2m"]
        weather_code = current_weather["weather_code"]
    except (KeyError, TypeError) as error:
        raise ValueError("Weather data was unavailable.") from error

    condition = WMO_WEATHER_CONDITIONS.get(weather_code, "Unknown condition")
    return f"{resolved_location}: {temperature} C, {condition}"


def _now_in_zone(time_zone: ZoneInfo) -> datetime:
    return datetime.now(time_zone)


def get_city_time(city: str) -> str:
    """Return the current local time for a city from the supported list."""
    normalized_city = city.strip().casefold()
    try:
        time_zone = ZoneInfo(CITY_TIME_ZONES[normalized_city])
    except KeyError:
        supported_cities = ", ".join(CITY_TIME_ZONES)
        return f"I cannot provide the time for {city}. Supported cities: {supported_cities}."

    local_time = _now_in_zone(time_zone)
    return f"{city.strip().title()}: {local_time.strftime('%Y-%m-%d %H:%M %Z')}"