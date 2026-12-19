"""Conversions between units, each rounded to three digits after the point."""


def kilometres_to_miles(kilometres: float) -> float:
    return round(kilometres / 1.609344, 3)


def celsius_to_fahrenheit(degrees: float) -> float:
    return round(degrees * 9 / 5 + 32, 3)


def pounds_to_kilograms(pounds: float) -> float:
    return round(pounds * 0.45359237, 3)

