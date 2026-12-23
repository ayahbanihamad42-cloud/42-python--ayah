
import sys
import math
import random
import time


SEASONS = {
    "winter": {"average": 9, "amplitude": 5},
    "spring": {"average": 17, "amplitude": 6},
    "summer": {"average": 29, "amplitude": 5},
    "autumn": {"average": 20, "amplitude": 6}
}


def get_season():
    if len(sys.argv) != 2:
        print(
            "Usage: python3 environment.py <season>",
            file=sys.stderr
        )
        sys.exit(1)

    season = sys.argv[1].lower()

    season_numbers = {
        "1": "winter",
        "2": "spring",
        "3": "summer",
        "4": "autumn"
    }

    season = season_numbers.get(season, season)

    if season not in SEASONS:
        print("Error: Invalid season.", file=sys.stderr)
        sys.exit(1)

    return season


def calculate_temperature(hour, season):
    average = SEASONS[season]["average"]
    amplitude = SEASONS[season]["amplitude"]

    daily_variation = amplitude * math.sin(
        2 * math.pi * (hour - 9) / 24
    )

    random_variation = random.uniform(-0.4, 0.4)

    return average + daily_variation + random_variation


def simulate_day(season):
    for step in range(48):
        hour = step * 0.5

        temperature = calculate_temperature(hour, season)

        print(f"{temperature:.2f}", flush=True)

        time.sleep(1)


def main():
    season = get_season()
    simulate_day(season)


if __name__ == "__main__":
    main()
