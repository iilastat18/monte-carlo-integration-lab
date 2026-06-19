from __future__ import annotations

from pathlib import Path

from .experiments import nonsmooth_function_records, smooth_function_records, write_results_bundle


def main() -> None:
    output_root = Path(__file__).resolve().parents[2] / "results"
    write_results_bundle(output_root=output_root)

    print("Smooth sine-product benchmark:")
    for row in smooth_function_records():
        print(
            f"  {row['problem']}: plain_error={row['plain_mc_abs_error']}, "
            f"halton_error={row['halton_mc_abs_error']}, simpson_error={row['simpson_abs_error']}"
        )

    print("\nNon-smooth quarter-circle benchmark:")
    row = nonsmooth_function_records()[0]
    print(
        f"  {row['problem']}: plain_error={row['plain_mc_abs_error']}, "
        f"halton_error={row['halton_mc_abs_error']}, simpson_error={row['simpson_abs_error']}"
    )

    print(f"\nResults written to: {output_root}")


if __name__ == "__main__":
    main()
