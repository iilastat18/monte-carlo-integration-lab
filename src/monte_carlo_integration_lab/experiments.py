from __future__ import annotations

import csv
import json
import math
from pathlib import Path

from .charts import write_grouped_error_chart_svg
from .domains import BoxDomain
from .integrands import polynomial_1d, quarter_circle_indicator, sine_product
from .integrators import halton_integrate, monte_carlo_integrate, simpson_integrate


def smooth_function_records() -> list[dict[str, str]]:
    rows = []
    for dimension in (1, 2, 4):
        domain = BoxDomain(lower_bounds=tuple(0.0 for _ in range(dimension)), upper_bounds=tuple(math.pi for _ in range(dimension)))
        exact = 2.0 ** dimension
        plain = monte_carlo_integrate(integrand=sine_product, domain=domain, number_of_points=16_384, seed=42 + dimension)
        halton = halton_integrate(integrand=sine_product, domain=domain, number_of_points=16_384)
        simpson = simpson_integrate(integrand=sine_product, domain=domain, minimum_total_points=8_000)
        rows.append(
            {
                "problem": f"sine_product_dim_{dimension}",
                "exact_value": f"{exact:.8f}",
                "plain_mc": f"{plain:.8f}",
                "halton_mc": f"{halton:.8f}",
                "simpson": f"{simpson:.8f}",
                "plain_mc_abs_error": f"{abs(plain - exact):.8f}",
                "halton_mc_abs_error": f"{abs(halton - exact):.8f}",
                "simpson_abs_error": f"{abs(simpson - exact):.8f}",
            }
        )
    return rows


def nonsmooth_function_records() -> list[dict[str, str]]:
    domain = BoxDomain(lower_bounds=(0.0, 0.0), upper_bounds=(1.0, 1.0))
    exact = math.pi / 4.0
    plain = monte_carlo_integrate(integrand=quarter_circle_indicator, domain=domain, number_of_points=20_000, seed=77)
    halton = halton_integrate(integrand=quarter_circle_indicator, domain=domain, number_of_points=20_000)
    simpson = simpson_integrate(integrand=quarter_circle_indicator, domain=domain, minimum_total_points=8_000)
    return [
        {
            "problem": "quarter_circle_indicator",
            "exact_value": f"{exact:.8f}",
            "plain_mc": f"{plain:.8f}",
            "halton_mc": f"{halton:.8f}",
            "simpson": f"{simpson:.8f}",
            "plain_mc_abs_error": f"{abs(plain - exact):.8f}",
            "halton_mc_abs_error": f"{abs(halton - exact):.8f}",
            "simpson_abs_error": f"{abs(simpson - exact):.8f}",
        }
    ]


def write_results_bundle(*, output_root: Path) -> None:
    output_root.mkdir(parents=True, exist_ok=True)
    smooth_rows = smooth_function_records()
    nonsmooth_rows = nonsmooth_function_records()

    _write_csv(output_root / "smooth_function_results.csv", smooth_rows)
    _write_csv(output_root / "nonsmooth_function_results.csv", nonsmooth_rows)
    (output_root / "smooth_function_results.json").write_text(json.dumps(smooth_rows, indent=2), encoding="utf-8")
    (output_root / "nonsmooth_function_results.json").write_text(json.dumps(nonsmooth_rows, indent=2), encoding="utf-8")

    write_grouped_error_chart_svg(
        title="Smooth Function Error Comparison",
        subtitle="On the smooth sine-product problem, quasi-Monte Carlo and Simpson's rule both outperform plain pseudo-random sampling.",
        categories=["1D", "2D", "4D"],
        series={
            "Plain MC": [float(row["plain_mc_abs_error"]) for row in smooth_rows],
            "Halton MC": [float(row["halton_mc_abs_error"]) for row in smooth_rows],
            "Simpson": [float(row["simpson_abs_error"]) for row in smooth_rows],
        },
        output_path=output_root / "smooth_function_comparison.svg",
    )
    write_grouped_error_chart_svg(
        title="Non-Smooth Function Error Comparison",
        subtitle="For the quarter-circle indicator, deterministic quadrature loses part of its smooth-function edge while Monte Carlo remains robust.",
        categories=["Quarter circle"],
        series={
            "Plain MC": [float(nonsmooth_rows[0]["plain_mc_abs_error"])],
            "Halton MC": [float(nonsmooth_rows[0]["halton_mc_abs_error"])],
            "Simpson": [float(nonsmooth_rows[0]["simpson_abs_error"])],
        },
        output_path=output_root / "nonsmooth_function_comparison.svg",
    )


def _write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
