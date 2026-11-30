"""Reveal-time exact explanations for frozen logarithm-value problems."""

from __future__ import annotations

from fractions import Fraction
from math import log
from typing import TYPE_CHECKING, Any

from app.engine import practice as engine
from app.engine.codes import parse_code
from app.visuals.plot2d import validate_plot

if TYPE_CHECKING:
    from app.engine.generators._elementary_common import ElementaryParams

PRODUCT = "elementary-log-value-product-v1"
CHANGE = "elementary-log-value-change-base-v1"
ROOT = "elementary-log-value-root-v1"
RATIO = "elementary-log-value-ratio-v1"
VERSIONS = frozenset({PRODUCT, CHANGE, ROOT, RATIO})


def _fraction(value: Fraction) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    return rf"\frac{{{value.numerator}}}{{{value.denominator}}}"


def _log_graph(base: int) -> dict[str, Any]:
    points = []
    for index in range(65):
        x = 0.3 + (base + 0.7) * index / 64
        points.append([round(x, 5), round(log(x, base), 5)])
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "title": "Logarithm and its base",
            "description": f"Log base {base} of x. The marked point is ({base}, 1).",
            "x": [-0.3, base + 1.2],
            "y": [-2.1, 2],
            "xLabel": "x",
            "yLabel": "y",
            "paths": [{"label": "Logarithm", "points": points, "tone": "given"}],
            "points": [{"label": f"({base}, 1)", "x": base, "y": 1, "tone": "active"}],
        }
    )


def explain_value(version: str, p: ElementaryParams) -> list[dict[str, object]]:
    base, other, a, b, c = p.a + 1, p.b + 1, p.a, p.b, p.c
    steps: list[dict[str, object]] = [
        {
            "say": f"The base {base} is positive and greater than 1.",
            "latex": rf"\log_{{{base}}}({base})=1",
            "visual": _log_graph(base),
            "rules": [
                {
                    "title": "Meaning of a logarithm",
                    "latex": r"\log_B(B^t)=t\quad(B>0,\ B\ne1)",
                    "explanation": "A logarithm gives the exponent of the base.",
                }
            ],
        }
    ]
    if version == PRODUCT:
        if p.variant % 2:
            first = _fraction(Fraction(base**b, c))
            steps.extend(
                [
                    {
                        "say": "Combine the sum as one logarithm.",
                        "latex": rf"\log_{{{base}}}\left({first}\cdot {c}\right)",
                        "rules": [
                            {
                                "title": "Product rule",
                                "latex": r"\log_B u+\log_B v=\log_B(uv)",
                                "explanation": "The arguments u and v must be positive.",
                            }
                        ],
                    },
                    {"say": "Multiply the arguments.", "latex": rf"\log_{{{base}}}({base**b})"},
                ]
            )
        else:
            steps.extend(
                [
                    {
                        "say": "Combine the difference as one logarithm.",
                        "latex": rf"\log_{{{base}}}\left(\frac{{{base**b * c}}}{{{c}}}\right)",
                        "rules": [
                            {
                                "title": "Quotient rule",
                                "latex": r"\log_B u-\log_B v=\log_B(u/v)",
                                "explanation": "The arguments u and v must be positive.",
                            }
                        ],
                    },
                    {"say": "Divide the arguments.", "latex": rf"\log_{{{base}}}({base**b})"},
                ]
            )
        steps.extend(
            [
                {
                    "say": "Write the argument as a power of the base.",
                    "latex": rf"\log_{{{base}}}({base}^{b})",
                },
                {"say": "Read the exponent.", "latex": rf"{b}"},
            ]
        )
    elif version == CHANGE:
        steps.extend(
            [
                {
                    "say": "Bring the power out of the second logarithm.",
                    "latex": rf"{c}\log_{{{base}}}({other})\log_{{{other}}}({base})",
                    "rules": [
                        {
                            "title": "Power rule",
                            "latex": r"\log_B(u^r)=r\log_B u",
                            "explanation": "Arguments and bases are positive. Neither base is one.",
                        }
                    ],
                },
                {
                    "say": "The two logarithms are reciprocals.",
                    "latex": rf"\log_{{{base}}}({other})\log_{{{other}}}({base})=1",
                    "rules": [
                        {
                            "title": "Change of base",
                            "latex": r"\log_B C=\frac{\log C}{\log B}",
                            "explanation": "Swapping the valid bases gives reciprocal values.",
                        }
                    ],
                },
                {"say": "Multiply by the remaining coefficient.", "latex": rf"{c}\cdot1={c}"},
            ]
        )
    elif version == ROOT:
        exponent = _fraction(Fraction(b, c))
        steps.extend(
            [
                {
                    "say": "Write the argument as a power of the base.",
                    "latex": rf"{base}^{{{exponent}}}",
                },
                {
                    "say": "Apply the inverse relationship.",
                    "latex": rf"\log_{{{base}}}\left({base}^{{{exponent}}}\right)={exponent}",
                    "rules": [
                        {
                            "title": "Logarithm of a power",
                            "latex": r"\log_B(B^r)=r",
                            "explanation": "The exponent can be rational.",
                        }
                    ],
                },
                {"say": "Write the exact value.", "latex": exponent},
            ]
        )
    elif version == RATIO:
        answer = _fraction(Fraction(a, c))
        steps.extend(
            [
                {
                    "say": "Evaluate the powers in the numerator.",
                    "latex": rf"({a + b})-{b}={a}",
                    "rules": [
                        {
                            "title": "Logarithm of a base power",
                            "latex": r"\log_B(B^r)=r",
                            "explanation": "Apply the rule to each logarithm separately.",
                        }
                    ],
                },
                {"say": "Evaluate the powers in the denominator.", "latex": rf"({b + c})-{b}={c}"},
                {"say": "The denominator is nonzero.", "latex": rf"{c}>0"},
                {"say": "Divide the two values.", "latex": rf"\frac{{{a}}}{{{c}}}={answer}"},
            ]
        )
    else:
        raise ValueError("Unknown logarithm-value version")
    return steps


def log_value_steps(record: dict[str, object]) -> list[dict[str, object]] | None:
    version = record.get("generator_version")
    if not isinstance(version, str) or version not in VERSIONS:
        return None
    if set(record) != {"generator_version", "code"} or not isinstance(record["code"], str):
        raise ValueError("Invalid logarithm problem record")
    registry = engine._registry()
    code = parse_code(record["code"], registry)
    generator = registry.get_code(code.prefix, code.version)
    if generator.version != version:
        raise ValueError("Logarithm problem version differs from its code")
    return explain_value(version, generator.draw(code.seed))
