#!/usr/bin/env python3

import math
import openmeteo_requests


API_URL = "https://api.open-meteo.com/v1/forecast"


class WeatherError(Exception):
    """Custom exception for weather-related errors."""


def validate_coordinate(value, coordinate_name, minimum, maximum):
    """Validate a geographic coordinate."""

    try:
        coordinate = float(value)
    except (ValueError, TypeError):
        raise ValueError(
            f"{coordinate_name} must be a valid number."
        )

    if not math.isfinite(coordinate):
        raise ValueError(
            f"{coordinate_name} must be a finite number."
        )

    if not minimum <= coordinate <= maximum:
        raise ValueError(
            f"{coordinate_name} must be between "
            f"{minimum} and {maximum}."
        )

    return coordinate


def get_coordinates():
    """Get and validate latitude and longitude from the user."""

    latitude_input = input("Latitude?: ")
    latitude = validate_coordinate(
        latitude_input, "Latitude", -90, 90
    )

    longitude_input = input("Longitude?: ")
    longitude = validate_coordinate(
        longitude_input, "Longitude", -180, 180
    )

    return latitude, longitude


def create_api_client():
    """Create an Open-Meteo API client."""

    try:
        return openmeteo_requests.Client()
    except Exception as error:
        raise WeatherError(
            "Could not initialize the weather API client."
        ) from error


def build_request_parameters(latitude, longitude):
    """Prepare the parameters required by the Weather API."""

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


def send_api_request(client, parameters):
    """Send the request and receive the API response."""

    try:
        responses = client.weather_api(
            API_URL,
            params=parameters
        )

        if not responses:
            raise WeatherError(
                "The weather API returned an empty response."
            )

        return responses[0]

    except WeatherError:
        raise

    except Exception as error:
        raise WeatherError(
            "Unable to connect to the weather API. "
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
                "The API returned incomplete weather information."
            )

        weather_values = []

        for index in range(4):
            variable = current.Variables(index)

            if variable is None:
                raise WeatherError(
                    "A weather variable is missing."
                )

            value = variable.Value()

            if not isinstance(value, (int, float)):
                raise WeatherError(
                    "The API returned an invalid weather value."
                )

            if not math.isfinite(value):
                raise WeatherError(
                    "The API returned a missing or invalid value."
                )

            weather_values.append(value)

        temperature, humidity, cloud, wind = weather_values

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
            "Could not process the weather API response."
        ) from error


def display_weather(weather):
    """Display the current weather information."""

    print("The current weather for this location is:")
    print(f"- temperature(C): {weather['temperature']:g}")
    print(f"- humidity: {weather['humidity']:g}%")
    print(f"- cloud: {weather['cloud']:g}%")
    print(f"- wind: {weather['wind']:g}km/h")


def main():
    """Execute the complete weather application."""

    try:
        # 1. Get user coordinates
        latitude, longitude = get_coordinates()

        # 2. Create API client
        client = create_api_client()

        # 3. Prepare API request
        parameters = build_request_parameters(
            latitude, longitude
        )

        # 4. Send request and receive response
        response = send_api_request(client, parameters)

        # 5. Extract and validate weather data
        weather = extract_weather_data(response)

        # 6. Display weather information
        display_weather(weather)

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
