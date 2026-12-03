"""Convert a Celsius temperature to Fahrenheit."""

import argparse


def celsius_to_fahrenheit(celsius: float) -> float:
    return celsius * 9 / 5 + 32


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("celsius", type=float, help="temperature in degrees Celsius")
    args = parser.parse_args()
    print(f"{celsius_to_fahrenheit(args.celsius):g} °F")
