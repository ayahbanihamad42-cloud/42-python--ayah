#!/usr/bin/env python3

import json
import math
import urllib.error
import urllib.parse
import urllib.request

import openmeteo_requests


GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


class WeatherError(Exception):
    """Custom exception for weather-related errors."""


def get_location_name():
    """Ask the user for a location name."""

    location = input("Location?: ").strip()

    if not location:
        raise ValueError("Location cannot be empty.")

    if len(location) < 2:
        raise ValueError("Location name must contain at least 2 characters.")

    return location


def build_geocoding_url(location):
    """Build the URL for the Geocoding API request."""

    parameters = {
        "name": location,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    query_string = urllib.parse.urlencode(parameters)

    return f"{GEOCODING_URL}?{query_string}"


def send_geocoding_request(url):
    """Send an HTTP request and receive the Geocoding API response."""

    request = urllib.request.Request(
        url,
        headers={"Accept": "application/json"}
    )

    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            if response.status != 200:
                raise WeatherError(
                    f"Geocoding API returned HTTP status {response.status}."
                )

            response_data = response.read()

        try:
            return json.loads(response_data.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as error:
            raise WeatherError(
                "Geocoding API returned invalid JSON data."
            ) from error

    except urllib.error.HTTPError as error:
        raise WeatherError(
            f"Geocoding API HTTP error: {error.code}."
        ) from error

    except urllib.error.URLError as error:
        raise WeatherError(
            "Could not connect to the Geocoding API. "
            "Check your internet connection."
        ) from error

    except TimeoutError as error:
        raise WeatherError(
            "Geocoding API request timed out."
        ) from error


def extract_location_data(data):
    """Extract the location name and geographic coordinates."""

    if not isinstance(data, dict):
        raise WeatherError("Invalid Geocoding API response.")

    if data.get("error"):
        reason = data.get("reason", "Unknown API error.")
        raise WeatherError(f"Geocoding API error: {reason}")

    results = data.get("results")

    if not isinstance(results, list) or not results:
        raise WeatherError(
            "Location not found. Please enter another city name."
        )

    location = results[0]

    if not isinstance(location, dict):
        raise WeatherError("Invalid location information.")

    name = location.get("name")
    latitude = location.get("latitude")
    longitude = location.get("longitude")

    if not isinstance(name, str) or not name.strip():
        raise WeatherError("The API returned an invalid location name.")

    try:
        latitude = float(latitude)
        longitude = float(longitude)
    except (TypeError, ValueError):
        raise WeatherError(
            "The API returned invalid geographic coordinates."
        )

    if not math.isfinite(latitude) or not -90 <= latitude <= 90:
        raise WeatherError("The API returned an invalid latitude.")

    if not math.isfinite(longitude) or not -180 <= longitude <= 180:
        raise WeatherError("The API returned an invalid longitude.")

    return {
        "name": name.strip(),
        "latitude": latitude,
        "longitude": longitude
    }


def create_weather_client():
    """Create the Open-Meteo Weather API client."""

    try:
        return openmeteo_requests.Client()
    except Exception as error:
        raise WeatherError(
            "Could not initialize the weather API client."
        ) from error


def build_weather_parameters(latitude, longitude):
    """Prepare the parameters for the Weather API request."""

    return {
        "latitude": latitude,
        "longitude": longitude,
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "cloud_cover",
            "wind_speed_10m"
        ],
        "temperature_unit": "celsius",
        "wind_speed_unit": "kmh"
    }


def send_weather_request(client, parameters):
    """Send the Weather API request and receive its response."""

    try:
        responses = client.weather_api(
            WEATHER_URL,
            params=parameters
        )

        if not responses:
            raise WeatherError(
                "The Weather API returned an empty response."
            )

        return responses[0]

    except WeatherError:
        raise

    except Exception as error:
        raise WeatherError(
            "Unable to retrieve weather information. "
            "Check your internet connection and try again."
        ) from error


def extract_weather_data(response):
    """Extract and validate current weather information."""

    try:
        current = response.Current()

        if current is None:
            raise WeatherError(
                "Current weather information is unavailable."
            )

        if current.VariablesLength() < 4:
            raise WeatherError(
                "The Weather API returned incomplete information."
            )

        values = []

        for index in range(4):
            variable = current.Variables(index)

            if variable is None:
                raise WeatherError("A weather variable is missing.")

            value = variable.Value()

            if not isinstance(value, (int, float)):
                raise WeatherError("Invalid weather value received.")

            if not math.isfinite(value):
                raise WeatherError(
                    "The Weather API returned a missing or invalid value."
                )

            values.append(value)

        temperature, humidity, cloud, wind = values

        if not 0 <= humidity <= 100:
            raise WeatherError("Invalid humidity value.")

        if not 0 <= cloud <= 100:
            raise WeatherError("Invalid cloud cover value.")

        if wind < 0:
            raise WeatherError("Invalid wind speed value.")

        return {
            "temperature": temperature,
            "humidity": humidity,
            "cloud": cloud,
            "wind": wind
        }

    except WeatherError:
        raise

    except Exception as error:
        raise WeatherError(
            "Could not process the Weather API response."
        ) from error


def display_weather(location_name, weather):
    """Display the current weather for the selected location."""

    print(f"The current weather in {location_name} is:")
    print(f"- temperature(C): {weather['temperature']:g}")
    print(f"- humidity: {weather['humidity']:g}%")
    print(f"- cloud: {weather['cloud']:g}%")
    print(f"- wind: {weather['wind']:g}km/h")


def main():
    """Run the complete geolocation weather application."""

    try:
        # 1. Get the location name from the user
        location_name = get_location_name()

        # 2. Build the Geocoding API request URL
        geocoding_url = build_geocoding_url(location_name)

        # 3. Send the request and receive the response
        geocoding_data = send_geocoding_request(geocoding_url)

        # 4. Extract the location name and coordinates
        location = extract_location_data(geocoding_data)

        # 5. Create the Weather API client
        client = create_weather_client()

        # 6. Prepare the Weather API request parameters
        parameters = build_weather_parameters(
            location["latitude"],
            location["longitude"]
        )

        # 7. Send the Weather API request
        weather_response = send_weather_request(client, parameters)

        # 8. Extract and validate the current weather
        weather = extract_weather_data(weather_response)

        # 9. Display the weather information
        display_weather(location["name"], weather)

        return 0

    except (ValueError, WeatherError) as error:
        print(f"Error: {error}")
        return 1

    except EOFError:
        print("\nError: No input was provided.")
        return 1

    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        return 1

    except Exception:
        print("Error: An unexpected problem occurred.")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
