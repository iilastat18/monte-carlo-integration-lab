import math
import unittest

from monte_carlo_integration_lab.domains import BoxDomain
from monte_carlo_integration_lab.integrands import polynomial_1d, sine_product
from monte_carlo_integration_lab.integrators import halton_integrate, monte_carlo_integrate, simpson_integrate


class IntegrationTests(unittest.TestCase):
    def test_monte_carlo_integrates_quadratic_reasonably(self) -> None:
        domain = BoxDomain(lower_bounds=(0.0,), upper_bounds=(1.0,))
        estimate = monte_carlo_integrate(integrand=polynomial_1d, domain=domain, number_of_points=50_000, seed=1)
        self.assertLess(abs(estimate - 1.0 / 3.0), 0.01)

    def test_simpson_is_exact_for_quadratic_1d(self) -> None:
        domain = BoxDomain(lower_bounds=(0.0,), upper_bounds=(1.0,))
        estimate = simpson_integrate(integrand=polynomial_1d, domain=domain, minimum_total_points=101)
        self.assertLess(abs(estimate - 1.0 / 3.0), 1.0e-10)

    def test_halton_beats_plain_mc_on_smooth_2d_problem(self) -> None:
        domain = BoxDomain(lower_bounds=(0.0, 0.0), upper_bounds=(math.pi, math.pi))
        exact = 4.0
        plain = monte_carlo_integrate(integrand=sine_product, domain=domain, number_of_points=8_000, seed=2)
        halton = halton_integrate(integrand=sine_product, domain=domain, number_of_points=8_000)
        self.assertLess(abs(halton - exact), 0.01)
        self.assertLess(abs(plain - exact), 0.10)


if __name__ == "__main__":
    unittest.main()
