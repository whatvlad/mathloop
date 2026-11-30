"""Reveal-time steps for the existing exponential inequality families."""

from __future__ import annotations

from fractions import Fraction
from math import log, sqrt
from typing import TYPE_CHECKING, Any

from app.engine import practice as engine
from app.engine.analysis_log_equations_solution import _fraction
from app.engine.codes import parse_code
from app.visuals.plot2d import validate_plot

if TYPE_CHECKING:
    from app.engine.generators._elementary_common import ElementaryParams

PRODUCT = "elementary-exponential-product-inequality-v1"
RECIPROCAL = "elementary-exponential-reciprocal-exponent-v1"
SUBSTITUTION = "elementary-exponential-reciprocal-substitution-v1"
RATIONAL = "elementary-exponential-rational-inequality-v1"
VERSIONS = frozenset({PRODUCT, RECIPROCAL, SUBSTITUTION, RATIONAL})


def _line(left: float | None, right: float | None) -> dict[str, Any]:
    if left is None:
        if right is None:
            raise ValueError("A finite endpoint is required")
        lo, hi = right - 3, right + 1
        path = [[right, 0], [right - 2.75, 0]]
        endpoints = [right]
    elif right is None:
        lo, hi = left - 1, left + 3
        path = [[left, 0], [left + 2.75, 0]]
        endpoints = [left]
    else:
        margin = (right - left) / 2
        lo, hi = left - margin, right + margin
        path = [[left, 0], [right, 0]]
        endpoints = [left, right]
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Solutions on the number line",
            "description": (
                "The hatched region marks solutions. Open points are excluded. "
                "Exact endpoints are in the steps."
            ),
            "x": [lo, hi],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Solutions",
            "paths": [
                {
                    "label": "Solutions",
                    "points": path,
                    "tone": "domain",
                    "arrow": left is None or right is None,
                }
            ],
            "points": [
                {"label": chr(65 + i), "x": x, "y": 0, "included": False, "tone": "domain"}
                for i, x in enumerate(endpoints)
            ],
        }
    )


def explain_inequality(version: str, p: ElementaryParams) -> list[dict[str, object]]:
    a, b, c = p.a, p.b, p.c
    if version == PRODUCT:
        first, second = a + 1, b + 1
        bound = c * log(second) / log(first * second)
        exact = rf"\frac{{{c}\ln {second}}}{{\ln {first * second}}}"
        return [
            {
                "say": "Expand the shifted power and combine the bases.",
                "latex": rf"({first * second})^x {second}^{c}<({first * second})^{{2x}}",
                "rules": [
                    {
                        "title": "Power laws",
                        "latex": r"B^{u+v}=B^uB^v,\quad B^uC^u=(BC)^u",
                        "explanation": "Both bases are positive.",
                    }
                ],
            },
            {
                "say": "Divide by the positive power.",
                "latex": rf"{second}^{c}<({first * second})^x",
            },
            {
                "say": "Take logarithms. The natural logarithm is increasing.",
                "latex": rf"{c}\ln {second}<x\ln {first * second}",
            },
            {"say": "Divide by the positive coefficient.", "latex": rf"x>{exact}"},
            {
                "say": "The endpoint is excluded.",
                "latex": rf"S=({exact},\infty)",
                "visual": _line(bound, None),
            },
        ]
    if version == RECIPROCAL:
        base = a + 1
        numerator = str(b) if c == 1 else rf"{b}-{'x' if c == 2 else f'{c - 1}x'}"
        steps: list[dict[str, object]] = [
            {"say": "The exponent requires a nonzero denominator.", "latex": r"x\ne0"},
            {
                "say": "The base is between zero and one, so reverse the inequality.",
                "latex": rf"\frac{{x+{b}}}{{x}}>{c}",
                "rules": [
                    {
                        "title": "Decreasing exponential",
                        "latex": r"0<B<1:\quad B^u<B^v\iff u>v",
                        "explanation": "A smaller power has the larger exponent.",
                    }
                ],
            },
            {"say": "Move all terms to one side.", "latex": rf"\frac{{{numerator}}}{{x}}>0"},
        ]
        if c == 1:
            steps.extend(
                [
                    {"say": "The numerator is positive, so x must be positive.", "latex": r"x>0"},
                    {
                        "say": "Zero is excluded by the original denominator.",
                        "latex": r"S=(0,\infty)",
                        "visual": _line(0.0, None),
                    },
                ]
            )
        else:
            rational_bound = Fraction(b, c - 1)
            steps.extend(
                [
                    {
                        "say": "The fraction is positive between its critical points.",
                        "latex": rf"0<x<{_fraction(rational_bound)}",
                    },
                    {
                        "say": "Both boundary points are excluded.",
                        "latex": rf"S=(0,{_fraction(rational_bound)})",
                        "visual": _line(0.0, float(rational_bound)),
                    },
                ]
            )
        return steps
    if version == SUBSTITUTION:
        base = a + 1
        linear_term = "t" if c == 1 else rf"{c}t"
        root = (c + sqrt(c * c + 4)) / 2
        exact = rf"\frac{{{c}+\sqrt{{{c * c + 4}}}}}{{2}}"
        bound = log(root) / log(base)
        return [
            {
                "say": "Substitute the positive exponential expression.",
                "latex": rf"t={base}^x>0,\quad {base}^{{-x}}=\frac1t",
                "rules": [
                    {
                        "title": "Reciprocal power",
                        "latex": r"B^{-x}=1/B^x",
                        "explanation": "The substitution is positive for every real x.",
                    }
                ],
            },
            {
                "say": "Multiply by positive t; the inequality direction stays the same.",
                "latex": rf"t^2-{linear_term}-1>0",
            },
            {
                "say": "Find the two roots of the quadratic.",
                "latex": rf"t_\pm=\frac{{{c}\pm\sqrt{{{c * c + 4}}}}}{{2}}",
            },
            {
                "say": "The negative branch is excluded because t is positive.",
                "latex": rf"t>{exact}",
            },
            {
                "say": "Convert the bound back to x; the base exceeds one.",
                "latex": rf"S=(\log_{{{base}}}\left({exact}\right),\infty)",
                "visual": _line(bound, None),
            },
        ]
    if version == RATIONAL:
        base = b + 1
        exact = rf"\log_{{{base}}}({a})"
        numerator = "t" if a == 1 else rf"t+{a - 1}"
        return [
            {
                "say": "Substitute the positive exponential expression.",
                "latex": rf"t={base}^x>0",
                "rules": [
                    {
                        "title": "Exponential substitution",
                        "latex": r"B^{2x}=(B^x)^2",
                        "explanation": "The substitution is positive and the base exceeds one.",
                    }
                ],
            },
            {
                "say": "The original denominators exclude t equal to the parameter.",
                "latex": rf"t\ne {a}",
            },
            {
                "say": "Move the right side left and factor its denominator.",
                "latex": rf"\frac{{{numerator}}}{{(t-{a})(t+{a})}}<0",
            },
            {
                "say": "The numerator and t plus the parameter are positive. "
                "The remaining factor must be negative.",
                "latex": rf"0<t<{a}",
            },
            {
                "say": "Convert back to x. The original pole is excluded.",
                "latex": rf"S=(-\infty,{exact})",
                "visual": _line(None, log(a) / log(base)),
            },
        ]
    raise ValueError("Unknown exponential inequality version")


def exponential_inequality_steps(record: dict[str, object]) -> list[dict[str, object]] | None:
    version = record.get("generator_version")
    if not isinstance(version, str) or version not in VERSIONS:
        return None
    if set(record) != {"generator_version", "code"} or not isinstance(record["code"], str):
        raise ValueError("Invalid exponential inequality record")
    registry = engine._registry()
    code = parse_code(record["code"], registry)
    generator = registry.get_code(code.prefix, code.version)
    if generator.version != version:
        raise ValueError("Exponential inequality version differs from its code")
    return explain_inequality(version, generator.draw(code.seed))
