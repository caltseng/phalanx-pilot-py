"""Number helpers."""

import statistics
from collections.abc import Iterable


def clamp(value: float, low: float, high: float) -> float:
    """Limit ``value`` to the inclusive range ``low``..``high``.

    Raise ValueError if any argument is NaN or if ``low`` exceeds ``high``.
    """
    # NaN is unequal to itself; comparing directly avoids coercing large ints.
    if value != value or low != low or high != high:
        raise ValueError("value, low and high must not be NaN")
    if low > high:
        raise ValueError("low must not be greater than high")
    return max(low, min(value, high))


def mean(values: Iterable[float]) -> float:
    """Return the arithmetic mean of ``values``; raise ValueError if empty."""
    return statistics.mean(values)


def median(values: Iterable[float]) -> float:
    """Return the median of ``values``; raise ValueError if empty."""
    return statistics.median(values)
