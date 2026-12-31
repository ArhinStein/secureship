"""Load settings from environment variables or a local .env file."""

import os

from dotenv import load_dotenv

load_dotenv()

WEATHER_API_KEY = os.environ.get("WEATHER_API_KEY")
CITY = os.environ.get("CITY", "Accra")
