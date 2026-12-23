import sys


def get_thresholds():
    if len(sys.argv) != 3:
        print(
            "Usage: python3 expert_system.py <heating_threshold> <cooling_threshold>",
            file=sys.stderr
        )
        sys.exit(1)

    try:
        heating_threshold = float(sys.argv[1])
        cooling_threshold = float(sys.argv[2])
    except ValueError:
        print("Error: Thresholds must be numbers.", file=sys.stderr)
        sys.exit(1)

    if heating_threshold >= cooling_threshold:
        print(
            "Error: Heating threshold must be lower than cooling threshold.",
            file=sys.stderr
        )
        sys.exit(1)

    return heating_threshold, cooling_threshold


def move_towards_outside(indoor, outside):
    if indoor < outside:
        indoor = min(indoor + 0.25, outside)
    elif indoor > outside:
        indoor = max(indoor - 0.25, outside)

    return indoor


def process_temperature(outside, indoor, heating_threshold, cooling_threshold):
    if indoor < heating_threshold:
        action = "heating"
        indoor += 0.5

    elif indoor > cooling_threshold:
        action = "cooling"
        indoor -= 0.5

    else:
        action = "nothing"
        indoor = move_towards_outside(indoor, outside)

    print(f"{outside:.1f} - {action} - {indoor:.2f}", flush=True)

    return indoor


def main():
    heating_threshold, cooling_threshold = get_thresholds()

    indoor_temperature = None

    for line in sys.stdin:
        line = line.strip()

        if not line:
            continue

        try:
            outside_temperature = float(line)
        except ValueError:
            print(
                f"Error: Invalid temperature input: {line}",
                file=sys.stderr
            )
            sys.exit(1)

        if indoor_temperature is None:
            indoor_temperature = outside_temperature

        indoor_temperature = process_temperature(
            outside_temperature,
            indoor_temperature,
            heating_threshold,
            cooling_threshold
        )


if __name__ == "__main__":
    main()
