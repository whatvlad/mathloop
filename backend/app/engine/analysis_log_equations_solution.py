"""Reveal-time explanations for frozen logarithmic equation families."""

from __future__ import annotations

from fractions import Fraction
from math import isqrt, sqrt
from typing import TYPE_CHECKING, Any

from app.engine import practice as engine
from app.engine.codes import parse_code
from app.visuals.plot2d import validate_plot

if TYPE_CHECKING:
    from app.engine.generators._elementary_common import ElementaryParams

POWER = "elementary-log-equation-power-v1"
DIFFERENCE = "elementary-log-equation-difference-v1"
QUADRATIC = "elementary-log-equation-quadratic-v1"
VERSIONS = frozenset({POWER, DIFFERENCE, QUADRATIC})


def _fraction(value: Fraction) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    return rf"\frac{{{value.numerator}}}{{{value.denominator}}}"


def quadratic_candidates(a: int, b: int, power: int) -> tuple[int, list[tuple[str, float, bool]]]:
    disc = power * power - 4 * a * (power - b)
    if disc < 0:
        return disc, []
    perfect = isqrt(disc)
    exact_sqrt = str(perfect) if perfect * perfect == disc else rf"\sqrt{{{disc}}}"
    if disc == 0:
        return disc, [(_fraction(Fraction(power, 2)), power / 2, power > 2 * a)]
    threshold = 2 * a - power
    plus_ok = threshold < 0 or disc > threshold * threshold
    minus_threshold = power - 2 * a
    minus_ok = minus_threshold > 0 and minus_threshold * minus_threshold > disc

    def label(sign: str) -> str:
        if perfect * perfect == disc:
            return _fraction(Fraction(power + (perfect if sign == "+" else -perfect), 2))
        return rf"\frac{{{power}{sign}{exact_sqrt}}}{{2}}"

    return disc, [
        (label("-"), (power - sqrt(disc)) / 2, minus_ok),
        (label("+"), (power + sqrt(disc)) / 2, plus_ok),
    ]


def _solution_line(values: list[float]) -> dict[str, Any]:
    lo = min([0.0, *(x - 1 for x in values)]) if values else -2
    hi = max([2.0, *(x + 1 for x in values)]) if values else 2
    if not values:
        paths = [{"label": "Number line", "points": [[-1.75, 0], [1.75, 0]], "tone": "given"}]
        points: list[dict[str, object]] = []
        description = "No real solution satisfies the equation."
    else:
        paths = []
        points = [
            {"label": chr(65 + i), "x": value, "y": 0, "included": True, "tone": "active"}
            for i, value in enumerate(values)
        ]
        description = "Marked points are the solutions. Exact values are in the steps."
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Solutions on the number line",
            "description": description,
            "x": [lo, hi],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Solutions",
            "paths": paths,
            "points": points,
        }
    )


def explain_equation(version: str, p: ElementaryParams) -> list[dict[str, object]]:
    a, b, c, v = p.a, p.b, p.c, p.variant
    if version == POWER:
        base = b + 1
        number = (c + 1) ** b
        root_tex = str(number) if a == 1 else rf"\sqrt[{a}]{{{number}}}"
        root = (c + 1) ** (b / a)
        return [
            {
                "say": "The logarithm requires a positive input.",
                "latex": r"x>0",
                "rules": [
                    {
                        "title": "Logarithm domain",
                        "latex": r"\log_B u\text{ is real only if }u>0",
                        "explanation": "The base is positive and is not one.",
                    }
                ],
            },
            {
                "say": "Move the coefficient into the exponent.",
                "latex": rf"\log_{{{base}}}(x^{a})=\log_{{{base}}}({number})",
                "rules": [
                    {
                        "title": "Power rule",
                        "latex": r"k\log_B u=\log_B(u^k)\quad(u>0)",
                        "explanation": "Use the original condition x greater than zero.",
                    }
                ],
            },
            {
                "say": "Equal logarithms with the same base have equal inputs.",
                "latex": rf"x^{a}={number}",
                "rules": [
                    {
                        "title": "One-to-one logarithm",
                        "latex": r"\log_B u=\log_B v\iff u=v",
                        "explanation": "The base exceeds one and both inputs are positive.",
                    }
                ],
            },
            {"say": "Take the positive root because x is positive.", "latex": rf"x={root_tex}"},
            {
                "say": "The root satisfies the original condition.",
                "latex": rf"S=\{{{root_tex}\}}",
                "visual": _solution_line([root]),
            },
        ]
    if version == DIFFERENCE:
        base = c + 1
        power = base ** (v + 1)
        root = Fraction(a + b * power, power - 1)
        root_tex = _fraction(root)
        return [
            {
                "say": "Both original logarithm inputs must be positive.",
                "latex": rf"\begin{{aligned}}&x+{a}>0\\&x-{b}>0\end{{aligned}}",
            },
            {"say": "Intersect the conditions.", "latex": rf"x>{b}"},
            {
                "say": "Combine the logarithms as a quotient.",
                "latex": rf"\log_{{{base}}}\left(\frac{{x+{a}}}{{x-{b}}}\right)={v + 1}",
                "rules": [
                    {
                        "title": "Quotient rule",
                        "latex": r"\log_B u-\log_B v=\log_B(u/v)",
                        "explanation": "Both original arguments are positive on the domain.",
                    }
                ],
            },
            {
                "say": "Convert from logarithmic to exponential form.",
                "latex": rf"\frac{{x+{a}}}{{x-{b}}}={power}",
                "rules": [
                    {
                        "title": "Logarithm and exponent",
                        "latex": r"\log_B u=t\iff u=B^t",
                        "explanation": "The base is positive and is not one.",
                    }
                ],
            },
            {"say": "Multiply by the nonzero denominator.", "latex": rf"x+{a}={power}(x-{b})"},
            {"say": "Collect the x terms.", "latex": rf"{power - 1}x={a + b * power}"},
            {"say": "Divide by the positive coefficient.", "latex": rf"x={root_tex}"},
            {
                "say": "This value is greater than the excluded boundary.",
                "latex": rf"{root_tex}>{b}",
                "rules": [
                    {
                        "title": "Check the original domain",
                        "latex": rf"{root_tex}-{b}=\frac{{{a + b}}}{{{power - 1}}}>0",
                        "explanation": "Both original logarithm inputs are positive.",
                    }
                ],
            },
            {
                "say": "Write the solution set.",
                "latex": rf"S=\{{{root_tex}\}}",
                "visual": _solution_line([float(root)]),
            },
        ]
    if version == QUADRATIC:
        base = c + 1
        power = base**b
        disc, candidates = quadratic_candidates(a, b, power)
        steps: list[dict[str, object]] = [
            {
                "say": "Both original logarithm inputs must be positive.",
                "latex": rf"\begin{{aligned}}&x^2-{a * b}>0\\&x-{a}>0\end{{aligned}}",
            },
            {"say": "The second condition gives a necessary bound.", "latex": rf"x>{a}"},
            {
                "say": "Write the constant as a logarithm of a base power.",
                "latex": rf"{b}=\log_{{{base}}}({power})",
                "rules": [
                    {
                        "title": "Logarithm of a base power",
                        "latex": r"\log_B(B^n)=n",
                        "explanation": "The base is positive and is not one.",
                    }
                ],
            },
            {
                "say": "Combine the logarithms on the right.",
                "latex": rf"\log_{{{base}}}\left({power}(x-{a})\right)",
                "rules": [
                    {
                        "title": "Product rule",
                        "latex": r"\log_B u+\log_B v=\log_B(uv)",
                        "explanation": "On the original domain both arguments are positive.",
                    }
                ],
            },
            {"say": "Set the logarithm inputs equal.", "latex": rf"x^2-{a * b}={power}(x-{a})"},
            {"say": "Move all terms to one side.", "latex": rf"x^2-{power}x+({a * (power - b)})=0"},
            {
                "say": "Compute the discriminant.",
                "latex": rf"\Delta={disc}",
                "rules": [
                    {
                        "title": "Quadratic discriminant",
                        "latex": r"\Delta=B^2-4AC",
                        "explanation": "A negative discriminant gives no real roots.",
                    }
                ],
            },
        ]
        if disc < 0:
            steps.append(
                {
                    "say": "The discriminant is negative, so there are no real candidates.",
                    "latex": r"\Delta<0",
                }
            )
        else:
            steps.append(
                {
                    "say": "Apply the quadratic formula.",
                    "latex": rf"x=\frac{{{power}\pm\sqrt{{{disc}}}}}{{2}}",
                    "rules": [
                        {
                            "title": "Quadratic formula",
                            "latex": r"x=\frac{-B\pm\sqrt{\Delta}}{2A}",
                            "explanation": "For a zero discriminant, the two expressions coincide.",
                        }
                    ],
                }
            )
            for index, (tex, _value, valid) in enumerate(candidates, 1):
                steps.append(
                    {
                        "say": f"Check candidate {index} against the original domain.",
                        "latex": rf"x_{{{index}}}={tex}\quad{'>' if valid else r'\le'}{a}",
                        "rules": [
                            {
                                "title": "Check both logarithms",
                                "latex": rf"x^2-{a * b}={power}(x-{a})",
                                "explanation": "Above the boundary both inputs are positive.",
                            }
                        ],
                    }
                )
        accepted = [(tex, value) for tex, value, valid in candidates if valid]
        answer = (
            r"\varnothing" if not accepted else r"\{" + ",".join(tex for tex, _ in accepted) + r"\}"
        )
        steps.append(
            {
                "say": "Keep only candidates in the original domain.",
                "latex": rf"S={answer}",
                "visual": _solution_line([value for _, value in accepted]),
            }
        )
        return steps
    raise ValueError("Unknown logarithmic equation version")


def log_equation_steps(record: dict[str, object]) -> list[dict[str, object]] | None:
    version = record.get("generator_version")
    if not isinstance(version, str) or version not in VERSIONS:
        return None
    if set(record) != {"generator_version", "code"} or not isinstance(record["code"], str):
        raise ValueError("Invalid logarithmic equation record")
    registry = engine._registry()
    code = parse_code(record["code"], registry)
    generator = registry.get_code(code.prefix, code.version)
    if generator.version != version:
        raise ValueError("Logarithmic equation version differs from its code")
    return explain_equation(version, generator.draw(code.seed))
