#!/usr/bin/env python3

import json
import math
import re
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

import openmeteo_requests


GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

WEATHER_KEYWORDS = ("weather", "temperature", "temp")
TIME_KEYWORDS = ("time",)


class WeatherBotError(Exception):
    """Raised when the chatbot cannot complete a request."""


def is_weather_question(question):
    """Check whether the question is about weather or temperature."""
    words = re.findall(r"[a-z]+", question.lower())

    return any(keyword in words for keyword in WEATHER_KEYWORDS)


def is_time_question(question):
    """Check whether the question asks for local time."""
    words = re.findall(r"[a-z]+", question.lower())

    return any(keyword in words for keyword in TIME_KEYWORDS)


def extract_location(question):
    """Extract a location name from the user's question."""
    cleaned_question = question.strip().rstrip("?.!,;")

    pattern = r"\b(?:in|at|for)\s+(.+)$"
    match = re.search(pattern, cleaned_question, re.IGNORECASE)

    if not match:
        raise WeatherBotError(
            "I could not identify the location. "
            "Please include a city, for example: weather in Paris."
        )

    location = match.group(1).strip()

    location = re.sub(
        r"\b(right now|currently|today|tomorrow|now|please)\b",
        "",
        location,
        flags=re.IGNORECASE
    )

    location = re.sub(r"\s+", " ", location).strip(" ?.!,;")

    if len(location) < 2:
        raise WeatherBotError("Please enter a valid city name.")

    return location


def build_geocoding_url(location):
    """Build the Open-Meteo Geocoding API URL."""
    parameters = {
        "name": location,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    query_string = urllib.parse.urlencode(parameters)
    return f"{GEOCODING_URL}?{query_string}"


def get_location_data(location):
    """Send a Geocoding request and return location information."""
    url = build_geocoding_url(location)

    request = urllib.request.Request(
        url,
        headers={"Accept": "application/json"}
    )

    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            data = json.loads(response.read().decode("utf-8"))

    except urllib.error.HTTPError as error:
        raise WeatherBotError(
            f"Geocoding API returned HTTP error {error.code}."
        ) from error

    except (urllib.error.URLError, TimeoutError, OSError) as error:
        raise WeatherBotError(
            "Could not connect to the Geocoding API. "
            "Please check your internet connection."
        ) from error

    except json.JSONDecodeError as error:
        raise WeatherBotError(
            "The Geocoding API returned invalid data."
        ) from error

    results = data.get("results")

    if not results:
        raise WeatherBotError(
            "Location not found. Please enter another city name."
        )

    result = results[0]

    try:
        latitude = float(result["latitude"])
        longitude = float(result["longitude"])
    except (KeyError, TypeError, ValueError) as error:
        raise WeatherBotError(
            "Could not retrieve the location coordinates."
        ) from error

    if not math.isfinite(latitude) or not math.isfinite(longitude):
        raise WeatherBotError("The API returned invalid coordinates.")

    if not -90 <= latitude <= 90 or not -180 <= longitude <= 180:
        raise WeatherBotError("The API returned coordinates outside valid ranges.")

    return {
        "name": result.get("name", location),
        "latitude": latitude,
        "longitude": longitude,
        "timezone": result.get("timezone")
    }


def get_current_time(location_data):
    """Get the current local time in the selected location."""
    timezone = location_data.get("timezone")

    if not timezone:
        raise WeatherBotError(
            "The local timezone is not available for this location."
        )

    try:
        local_time = datetime.now(ZoneInfo(timezone))
    except (ZoneInfoNotFoundError, ValueError) as error:
        raise WeatherBotError(
            "Could not determine the local time for this location."
        ) from error

    return local_time.strftime("%H:%M:%S")


def create_weather_client():
    """Create an Open-Meteo client."""
    try:
        return openmeteo_requests.Client()
    except Exception as error:
        raise WeatherBotError(
            "Could not initialize the weather API client."
        ) from error


def build_weather_parameters(location_data):
    """Prepare the parameters for the Weather API request."""
    return {
        "latitude": location_data["latitude"],
        "longitude": location_data["longitude"],
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "cloud_cover",
            "wind_speed_10m"
        ]
    }


def get_weather_data(client, parameters):
    """Send the Weather API request and extract current conditions."""
    try:
        responses = client.weather_api(
            WEATHER_URL,
            params=parameters
        )

        if not responses:
            raise WeatherBotError(
                "The Weather API returned no response."
            )

        current = responses[0].Current()

        if current is None:
            raise WeatherBotError(
                "Current weather information is unavailable."
            )

        if current.VariablesLength() < 4:
            raise WeatherBotError(
                "The Weather API returned incomplete weather data."
            )

        weather = {
            "temperature": current.Variables(0).Value(),
            "humidity": current.Variables(1).Value(),
            "cloud": current.Variables(2).Value(),
            "wind": current.Variables(3).Value()
        }

    except WeatherBotError:
        raise

    except Exception as error:
        raise WeatherBotError(
            "Could not retrieve weather information. "
            "Please try again later."
        ) from error

    for name, value in weather.items():
        if not math.isfinite(value):
            raise WeatherBotError(
                f"The Weather API returned an invalid {name} value."
            )

    if not 0 <= weather["humidity"] <= 100:
        raise WeatherBotError("The API returned invalid humidity data.")

    if not 0 <= weather["cloud"] <= 100:
        raise WeatherBotError("The API returned invalid cloud data.")

    if weather["wind"] < 0:
        raise WeatherBotError("The API returned invalid wind data.")

    return weather


def format_number(value):
    """Format numbers without unnecessary decimal zeros."""
    return f"{value:.1f}".rstrip("0").rstrip(".")


def describe_clouds(cloud_cover):
    """Convert cloud percentage into a natural-language description."""
    if cloud_cover <= 5:
        return "there are no clouds in the sky"

    if cloud_cover >= 70:
        return "there are a lot of clouds in the sky"

    return "there are some clouds in the sky"


def display_weather(location_name, weather):
    """Display the weather as a natural chatbot response."""
    clouds_description = describe_clouds(weather["cloud"])

    print(
        f"The current weather in {location_name} is "
        f"a temperature of {format_number(weather['temperature'])} "
        f"degrees (C), a humidity of "
        f"{format_number(weather['humidity'])}%, "
        f"{clouds_description} and a wind of "
        f"{format_number(weather['wind'])}km/h."
    )


def answer_question(question, client):
    """Understand the question and provide the appropriate answer."""
    if is_weather_question(question):
        question_type = "weather"
    elif is_time_question(question):
        question_type = "time"
    else:
        raise WeatherBotError(
            "Sorry, I can only answer weather-related "
            "or local-time questions."
        )

    location = extract_location(question)
    location_data = get_location_data(location)

    if question_type == "time":
        local_time = get_current_time(location_data)
        print(
            f"The current local time in "
            f"{location_data['name']} is {local_time}."
        )
        return

    parameters = build_weather_parameters(location_data)
    weather = get_weather_data(client, parameters)

    display_weather(location_data["name"], weather)


def main():
    """Run the chatbot conversation."""
    print("Weather Chatbot")
    print("Ask me about the weather in any city.")
    print("You can also ask for the local time.")
    print("Type 'exit' or 'quit' to stop.\n")

    try:
        client = create_weather_client()
    except WeatherBotError as error:
        print(f"Error: {error}")
        return 1

    while True:
        try:
            question = input("Ask?: ").strip()

            if not question:
                print("Please enter a question.\n")
                continue

            if question.lower() in ("exit", "quit"):
                print("Goodbye!")
                break

            try:
                answer_question(question, client)
            except WeatherBotError as error:
                print(f"Error: {error}")

            print()

        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        except Exception as error:
            print(f"Error: An unexpected problem occurred: {error}\n")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
