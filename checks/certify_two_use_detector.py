#!/usr/bin/env python3
"""Certify the fixed two-use detector rate and its advantage over counting."""

from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import json
from math import isqrt
from pathlib import Path

from certify_product_capacity import (
    A, B, C, Interval, certificate, display_interval, log2_bounds,
)


Q = Fraction(1, 2)
SQUARE_ROOT_SCALE = 10**24


def sqrt_bounds(value: Fraction) -> Interval:
    scaled = (value.numerator * SQUARE_ROOT_SCALE**2) // value.denominator
    floor = isqrt(scaled)
    return Interval(
        Fraction(floor, SQUARE_ROOT_SCALE),
        Fraction(floor + 1, SQUARE_ROOT_SCALE),
    )


def entropy_term(value: Fraction) -> Interval:
    if value == 0:
        return Interval(Fraction(0), Fraction(0))
    return log2_bounds(value).scale(-value)


def entropy_bounds(eigenvalue: Interval) -> Interval:
    # For this example every eigenvalue is below 1/3 < 1/e, on the
    # increasing branch of -x log_2(x).
    if not 0 <= eigenvalue.lower <= eigenvalue.upper <= Fraction(1, 3):
        raise ArithmeticError("Eigenvalue outside the certified monotonic interval")
    return Interval(
        entropy_term(eigenvalue.lower).lower,
        entropy_term(eigenvalue.upper).upper,
    )


def corner_eigenvalues(u: Fraction, v: Fraction, click: Fraction) -> tuple[Interval, Interval]:
    diagonal_0 = u**2 + click**2
    diagonal_1 = v**2
    trace = diagonal_0 + diagonal_1
    separation = sqrt_bounds((diagonal_0 - diagonal_1)**2 + 4 * (click * v)**2)
    return (
        Interval((trace - separation.upper) / 4, (trace - separation.lower) / 4),
        Interval((trace + separation.lower) / 4, (trace + separation.upper) / 4),
    )


def representative_branch_entropies(fraction: Fraction) -> Interval:
    click = C * Q
    v = fraction * Q
    u = 1 - click - v
    low, high = corner_eigenvalues(u, v, click)
    # The two Bell outcomes have the same spectra. The two single-click
    # outcomes also have the same spectra. Each pair contributes twice its
    # representative entropy, canceled by division by two original uses.
    return (
        entropy_bounds(low)
        + entropy_bounds(high)
        + entropy_term(u * v / 2).scale(2)
        + entropy_term(click * u)
        + entropy_term(click * v)
    )


def two_use_certificate() -> dict[str, object]:
    rate = representative_branch_entropies(A) - representative_branch_entropies(B)
    counting = certificate()["product_capacity_bits_per_use"]
    counting_interval = Interval(Fraction(counting["lower"]), Fraction(counting["upper"]))
    gain = rate - counting_interval
    if not (Fraction("0.19382309") < rate.lower <= rate.upper < Fraction("0.19382310")):
        raise ArithmeticError("The two-use rate is outside the advertised interval")
    if gain.lower <= Fraction("0.00761264"):
        raise ArithmeticError("The two-use rate advantage was not certified")
    return {
        "status": "PASS",
        "example": {"a": str(A), "b": str(B), "c": str(C), "q": str(Q)},
        "two_use_rate_bits_per_original_use": display_interval(rate),
        "counting_capacity_bits_per_original_use": display_interval(counting_interval),
        "two_use_minus_counting_bits_per_original_use": display_interval(gain),
        "scope": "Rational evaluation at one parameter point and one product input.",
        "analytical_dependency": "science/separable_helper.md",
        "certificate_source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Optional new JSON evidence file.")
    args = parser.parse_args()
    result = json.dumps(two_use_certificate(), indent=2, sort_keys=True) + "\n"
    if args.output is not None:
        with args.output.open("x", encoding="utf-8") as stream:
            stream.write(result)
    print(result, end="")


if __name__ == "__main__":
    main()
