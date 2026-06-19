from __future__ import annotations

from itertools import product
import math

from .domains import BoxDomain
from .sequences import halton_points, pseudo_random_points


def monte_carlo_integrate(
    *,
    integrand,
    domain: BoxDomain,
    number_of_points: int,
    seed: int,
) -> float:
    points = pseudo_random_points(dimension=domain.dimension, number_of_points=number_of_points, seed=seed)
    total = 0.0
    for unit_point in points:
        total += integrand(domain.transform(unit_point)) * domain.jacobian
    return total / number_of_points


def halton_integrate(
    *,
    integrand,
    domain: BoxDomain,
    number_of_points: int,
) -> float:
    points = halton_points(dimension=domain.dimension, number_of_points=number_of_points)
    total = 0.0
    for unit_point in points:
        total += integrand(domain.transform(unit_point)) * domain.jacobian
    return total / number_of_points


def simpson_integrate(
    *,
    integrand,
    domain: BoxDomain,
    minimum_total_points: int,
) -> float:
    dimension = domain.dimension
    points_per_dimension = 2 * (math.ceil(minimum_total_points ** (1.0 / dimension) / 2)) + 1
    step = 1.0 / (points_per_dimension - 1)
    weighted_sum = 0.0

    for multi_index in product(range(points_per_dimension), repeat=dimension):
        unit_point = tuple(index * step for index in multi_index)
        weight = 1
        for index in multi_index:
            if index == 0 or index == points_per_dimension - 1:
                weight *= 1
            elif index % 2 == 1:
                weight *= 4
            else:
                weight *= 2
        weighted_sum += weight * integrand(domain.transform(unit_point)) * domain.jacobian

    return weighted_sum * ((step / 3.0) ** dimension)
