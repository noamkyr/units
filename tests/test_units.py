from units import celsius_to_fahrenheit, kilometres_to_miles


def test_kilometres_to_miles():
    assert kilometres_to_miles(10) == 6.214


def test_celsius_to_fahrenheit():
    assert celsius_to_fahrenheit(20) == 68
