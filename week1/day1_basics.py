"""Day 1 - Variables, types, arithmetic, input/output."""


def celsius_to_fahrenheit(c: float) -> float:
    return c * 9 / 5 + 32


def area_of_circle(radius: float) -> float:
    import math
    if radius < 0:
        raise ValueError("radius must be non-negative")
    return math.pi * radius ** 2


def swap(a, b):
    """Return (b, a) without a temp variable."""
    return b, a


def simple_interest(principal: float, rate_pct: float, years: float) -> float:
    return principal * rate_pct * years / 100


if __name__ == "__main__":
    print("25C =", celsius_to_fahrenheit(25), "F")
    print("Circle r=3 area:", round(area_of_circle(3), 2))
