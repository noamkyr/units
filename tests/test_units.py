from units import celsius_to_fahrenheit, kilometres_to_miles, pounds_to_kilograms


def test_kilometres_to_miles():
    assert kilometres_to_miles(10) == 6.214


def test_celsius_to_fahrenheit():
    assert celsius_to_fahrenheit(20) == 68


def test_pounds_to_kilograms():
    assert pounds_to_kilograms(10) == 4.536

