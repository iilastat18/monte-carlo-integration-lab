from __future__ import annotations

import random


def pseudo_random_points(*, dimension: int, number_of_points: int, seed: int) -> list[tuple[float, ...]]:
    rng = random.Random(seed)
    return [tuple(rng.random() for _ in range(dimension)) for _ in range(number_of_points)]


def halton_points(*, dimension: int, number_of_points: int, start_index: int = 1) -> list[tuple[float, ...]]:
    primes = _first_primes(dimension)
    return [
        tuple(_radical_inverse(index, base) for base in primes)
        for index in range(start_index, start_index + number_of_points)
    ]


def _radical_inverse(index: int, base: int) -> float:
    inverse = 0.0
    denominator = 1.0
    current = index
    while current > 0:
        current, remainder = divmod(current, base)
        denominator *= base
        inverse += remainder / denominator
    return inverse


def _first_primes(count: int) -> list[int]:
    primes: list[int] = []
    candidate = 2
    while len(primes) < count:
        is_prime = True
        for prime in primes:
            if prime * prime > candidate:
                break
            if candidate % prime == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(candidate)
        candidate += 1
    return primes
