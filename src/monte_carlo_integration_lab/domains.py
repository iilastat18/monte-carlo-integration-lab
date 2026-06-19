from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class BoxDomain:
    lower_bounds: tuple[float, ...]
    upper_bounds: tuple[float, ...]

    def __post_init__(self) -> None:
        if len(self.lower_bounds) != len(self.upper_bounds) or not self.lower_bounds:
            raise ValueError("Bounds must have the same positive dimension.")
        for lower, upper in zip(self.lower_bounds, self.upper_bounds):
            if upper <= lower:
                raise ValueError("Each upper bound must exceed the lower bound.")

    @property
    def dimension(self) -> int:
        return len(self.lower_bounds)

    @property
    def jacobian(self) -> float:
        out = 1.0
        for lower, upper in zip(self.lower_bounds, self.upper_bounds):
            out *= upper - lower
        return out

    def transform(self, unit_point: tuple[float, ...]) -> tuple[float, ...]:
        if len(unit_point) != self.dimension:
            raise ValueError("Point dimension does not match domain dimension.")
        return tuple(
            lower + coordinate * (upper - lower)
            for coordinate, lower, upper in zip(unit_point, self.lower_bounds, self.upper_bounds)
        )
