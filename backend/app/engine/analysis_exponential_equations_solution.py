"""Reveal-time explanations for existing exponential equation families."""

from __future__ import annotations

from fractions import Fraction
from math import log
from typing import TYPE_CHECKING

from app.engine import practice as engine
from app.engine.analysis_log_equations_solution import _fraction, _solution_line
from app.engine.codes import parse_code

if TYPE_CHECKING:
    from app.engine.generators._elementary_common import ElementaryParams

LINEAR = "elementary-exponential-linear-v1"
MIXED = "elementary-exponential-mixed-bases-v1"
SUBSTITUTION = "elementary-exponential-substitution-v1"
VERSIONS = frozenset({LINEAR, MIXED, SUBSTITUTION})


def explain_equation(version: str, p: ElementaryParams) -> list[dict[str, object]]:
    a, b, c, v = p.a, p.b, p.c, p.variant
    if version == LINEAR:
        base = a + 1
        root = Fraction(c + v + 1, b)
        return [
            {
                "say": "Write both sides with the same base.",
                "latex": rf"{base}^{{{b}x-{c}}}={base}^{{{v + 1}}}",
            },
            {
                "say": "Equate the exponents.",
                "latex": rf"{b}x-{c}={v + 1}",
                "rules": [
                    {
                        "title": "Equal powers",
                        "latex": r"B^u=B^v\iff u=v\quad(B>0,\ B\ne1)",
                        "explanation": "An exponential function with this base is one-to-one.",
                    }
                ],
            },
            {"say": "Isolate x.", "latex": rf"{b}x={c + v + 1}"},
            {
                "say": "The point is the solution.",
                "latex": rf"S=\{{{_fraction(root)}\}}",
                "visual": _solution_line([float(root)]),
            },
        ]
    if version == MIXED:
        first, second = a + 1, c + 1
        steps: list[dict[str, object]] = [
            {
                "say": "Take the natural logarithm of both positive sides.",
                "latex": rf"(x+{b})\ln {first}=(2x+{c})\ln {second}",
                "rules": [
                    {
                        "title": "Logarithm of a power",
                        "latex": r"\ln(B^u)=u\ln B\quad(B>0)",
                        "explanation": "Natural logarithm is one-to-one on positive numbers.",
                    }
                ],
            },
            {
                "say": "Collect the terms with x.",
                "latex": rf"x(\ln {first}-2\ln {second})={c}\ln {second}-{b}\ln {first}",
            },
        ]
        if first == second**2:
            steps += [
                {
                    "say": "The coefficient of x is zero.",
                    "latex": rf"0=({c - 2 * b})\ln {second}",
                },
                {
                    "say": "The right side is nonzero, so no x satisfies the equation.",
                    "latex": r"S=\varnothing",
                    "visual": _solution_line([]),
                },
            ]
        else:
            mixed_root = (c * log(second) - b * log(first)) / (log(first) - 2 * log(second))
            formula = rf"\frac{{{c}\ln {second}-{b}\ln {first}}}{{\ln {first}-2\ln {second}}}"
            steps += [
                {"say": "The coefficient of x is nonzero. Divide by it.", "latex": rf"x={formula}"},
                {
                    "say": "This point is the unique solution; its exact value is above.",
                    "latex": rf"S=\left\{{{formula}\right\}}",
                    "visual": _solution_line([mixed_root]),
                },
            ]
        return steps
    if version == SUBSTITUTION:
        base = c + 1
        roots = sorted({Fraction(a, base), Fraction(b, base)})
        labels = [rf"\log_{{{base}}}\left({_fraction(root)}\right)" for root in roots]
        return [
            {
                "say": "Substitute the positive exponential expression.",
                "latex": rf"t={base}^x>0",
                "rules": [
                    {
                        "title": "Exponential substitution",
                        "latex": r"B^{2x}=(B^x)^2\quad\text{and}\quad B^x>0",
                        "explanation": "The substitution turns the equation into a quadratic.",
                    }
                ],
            },
            {
                "say": "Rewrite the equation in t.",
                "latex": rf"{base * base}t^2-{base * (a + b)}t+{a * b}=0",
            },
            {"say": "Factor the quadratic.", "latex": rf"({base}t-{a})({base}t-{b})=0"},
            {
                "say": "Both candidates are positive, so they are admissible.",
                "latex": r"t\in\{" + ",".join(_fraction(root) for root in roots) + r"\}",
            },
            {
                "say": "Convert each candidate back to x.",
                "latex": r"S=\{" + ",".join(labels) + r"\}",
                "rules": [
                    {
                        "title": "Inverse exponential",
                        "latex": r"B^x=t\iff x=\log_B t\quad(t>0)",
                        "explanation": "Each positive candidate gives exactly one real solution.",
                    }
                ],
                "visual": _solution_line([log(float(root)) / log(base) for root in roots]),
            },
        ]
    raise ValueError("Unknown exponential equation version")


def exponential_equation_steps(record: dict[str, object]) -> list[dict[str, object]] | None:
    version = record.get("generator_version")
    if not isinstance(version, str) or version not in VERSIONS:
        return None
    if set(record) != {"generator_version", "code"} or not isinstance(record["code"], str):
        raise ValueError("Invalid exponential equation record")
    registry = engine._registry()
    code = parse_code(record["code"], registry)
    generator = registry.get_code(code.prefix, code.version)
    if generator.version != version:
        raise ValueError("Exponential equation version differs from its code")
    return explain_equation(version, generator.draw(code.seed))
