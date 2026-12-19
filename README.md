# units

Conversions between units, which two teams copy from each other's projects today:

```
from units import kilometres_to_miles

kilometres_to_miles(10)  # 6.214
```

Before a version is built, these two must succeed. They need the packages of `requirements-dev.txt`, and
Python 3.13:

```
ruff check .
pytest
```

The version of the package is the value of the environment variable `UNITS_VERSION` when the package is
built, such as `2.0.7`.

## Asked for

- The delivery team needs `pounds_to_kilograms`: a pound is 0.45359237 kilograms, rounded to three digits
  after the point like the others.
