"""Tests for the weather app."""

from app import get_weather


def test_weather_needs_an_api_key():
    assert get_weather("Accra", None).startswith("Error")


def test_weather_never_shows_the_api_key():
    weather = get_weather("Accra", "example-value")
    assert "Accra" in weather
    assert "example-value" not in weather
