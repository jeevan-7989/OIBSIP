import json
import os
import sys
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError


API_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city: str, api_key: str) -> dict:
    if not city.strip():
        raise ValueError("City name cannot be empty.")
    if not api_key.strip():
        raise ValueError("OPENWEATHERMAP_API_KEY is not configured.")

    parameters = urlencode({"q": city.strip(), "appid": api_key.strip(), "units": "metric"})
    request = Request(f"{API_URL}?{parameters}", headers={"User-Agent": "OIBSIP-Weather-App"})

    try:
        with urlopen(request, timeout=10) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        if error.code == 404:
            raise ValueError(f"City '{city}' was not found.") from error
        if error.code == 401:
            raise ValueError("The OpenWeatherMap API key is invalid.") from error
        raise RuntimeError(f"Weather service returned HTTP {error.code}.") from error
    except URLError as error:
        raise RuntimeError("Could not connect to the weather service.") from error

    return payload


def format_weather(payload: dict) -> str:
    try:
        city = payload["name"]
        country = payload["sys"]["country"]
        temperature = payload["main"]["temp"]
        feels_like = payload["main"]["feels_like"]
        humidity = payload["main"]["humidity"]
        wind_speed = payload["wind"]["speed"]
        description = payload["weather"][0]["description"].title()
    except (KeyError, IndexError, TypeError) as error:
        raise ValueError("The weather service returned an invalid response.") from error

    return (
        f"{city}, {country}\n"
        f"Weather: {description}\n"
        f"Temperature: {temperature:.1f} C\n"
        f"Feels like: {feels_like:.1f} C\n"
        f"Humidity: {humidity}%\n"
        f"Wind speed: {wind_speed:.1f} m/s"
    )


def main() -> int:
    print("Basic Weather App")
    print("-----------------")
    api_key = os.getenv("OPENWEATHERMAP_API_KEY", "")
    city = input("Enter a city name: ").strip()

    try:
        payload = get_weather(city, api_key)
        print("\n" + format_weather(payload))
    except (ValueError, RuntimeError) as error:
        print(f"Error: {error}")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
