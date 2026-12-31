"""A small weather app that loads its API key safely."""

from config import CITY, WEATHER_API_KEY


def get_weather(city, api_key):
    """Return demo weather for a city, or an error if there is no API key."""
    # A real app would send the key to a weather service here.
    if not api_key:
        return "Error: WEATHER_API_KEY is not set."
    return f"Weather for {city}: 31C and sunny (demo data)"


if __name__ == "__main__":
    print(get_weather(CITY, WEATHER_API_KEY))
