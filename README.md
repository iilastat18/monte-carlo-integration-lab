<div align="center">
  <h1>Monte Carlo Integration Lab</h1>
  <p><strong>A public-facing numerical-methods project comparing pseudo-random Monte Carlo, Halton quasi-Monte Carlo, and composite Simpson integration across smooth and non-smooth problems.</strong></p>
  <p>Built as an independent portfolio project inspired by integration coursework, but rewritten around method comparison, error analysis, and public-facing visualization.</p>
</div>

<p align="center">
  <code>python</code>
  <code>numerical methods</code>
  <code>monte carlo</code>
  <code>halton sequence</code>
  <code>simpson rule</code>
  <code>integration error</code>
</p>

![Monte Carlo Integration Lab cover](assets/cover.svg)

## At A Glance

| Surface | Purpose |
| --- | --- |
| Domain layer | Maps the unit cube into integration domains |
| Sequence layer | Generates pseudo-random and Halton low-discrepancy points |
| Integrator layer | Runs plain MC, Halton MC, and composite Simpson methods |
| Benchmark problems | Compares methods on smooth sine-product and non-smooth indicator integrals |
| Output layer | Exports CSV, JSON, and SVG error charts for GitHub-ready presentation |

## Overview

This project studies a practical numerical-methods question: no integration method dominates all problems.

The repo compares:

- plain pseudo-random Monte Carlo
- quasi-Monte Carlo using a Halton sequence
- composite Simpson quadrature

on two contrasting benchmarks:

- a smooth sine-product integral on `[0, π]^d`
- a non-smooth quarter-circle indicator on `[0,1]^2`

That contrast makes the point immediately visible: smoothness and dimension both matter when choosing a numerical integration method.

## What It Shows

- reusable box-domain transformation
- pseudo-random vs low-discrepancy sampling
- deterministic tensor-product Simpson integration
- error comparison against exact benchmark values
- method trade-offs across different problem structures

## Quick Start

```bash
python3 -m pip install -e .
python3 -m monte_carlo_integration_lab
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## Generated Outputs

- `results/smooth_function_results.csv`
- `results/smooth_function_results.json`
- `results/nonsmooth_function_results.csv`
- `results/nonsmooth_function_results.json`
- `results/smooth_function_comparison.svg`
- `results/nonsmooth_function_comparison.svg`
- `results/smooth_error_profile.svg`
- `results/nonsmooth_error_profile.svg`

## Preview

<p align="center">
  <img src="results/smooth_function_comparison.svg" width="49%" alt="Smooth function comparison" />
  <img src="results/smooth_error_profile.svg" width="49%" alt="Smooth error profile" />
</p>
<p align="center">
  <img src="results/nonsmooth_function_comparison.svg" width="49%" alt="Non-smooth function comparison" />
  <img src="results/nonsmooth_error_profile.svg" width="49%" alt="Non-smooth error profile" />
</p>

## Why This Project Is Useful

- It shows numerical-methods thinking beyond one product or one market use case.
- It demonstrates that you can compare algorithms, not just implement them.
- It complements your pricing repos by making the approximation story explicit.

## Project Structure

```text
monte-carlo-integration-lab/
├── pyproject.toml
├── README.md
├── assets/
│   └── cover.svg
├── results/
├── src/monte_carlo_integration_lab/
│   ├── __init__.py
│   ├── __main__.py
│   ├── charts.py
│   ├── domains.py
│   ├── experiments.py
│   ├── integrands.py
│   ├── integrators.py
│   └── sequences.py
└── tests/
    └── test_integration.py
```

## Notes

- This is an independent public rebuild, not a classroom repository mirror.
- The code intentionally keeps the abstractions small so the numerical comparison stays easy to read.
- The point is not to crown a universal winner, but to make the trade-offs concrete.
