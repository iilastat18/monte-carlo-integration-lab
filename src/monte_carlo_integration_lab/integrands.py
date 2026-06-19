from __future__ import annotations

import math


def sine_product(point: tuple[float, ...]) -> float:
    out = 1.0
    for coordinate in point:
        out *= math.sin(coordinate)
    return out


def quarter_circle_indicator(point: tuple[float, ...]) -> float:
    x, y = point
    return 1.0 if x * x + y * y <= 1.0 else 0.0


def polynomial_1d(point: tuple[float, ...]) -> float:
    x = point[0]
    return x * x
