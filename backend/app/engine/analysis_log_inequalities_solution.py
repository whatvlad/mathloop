"""Reveal-time exact explanations for frozen logarithmic inequalities."""

from __future__ import annotations

from fractions import Fraction
from typing import TYPE_CHECKING, Any

from app.engine import practice as engine
from app.engine.codes import parse_code
from app.visuals.plot2d import validate_plot

if TYPE_CHECKING:
    from app.engine.generators._elementary_common import ElementaryParams

LINEAR = "elementary-log-inequality-linear-v1"
DIFFERENCE = "elementary-log-inequality-difference-v1"
OPPOSITE = "elementary-log-inequality-opposite-bases-v1"
VERSIONS = frozenset({LINEAR, DIFFERENCE, OPPOSITE})


def _tex(value: Fraction) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    sign = "-" if value < 0 else ""
    return rf"{sign}\frac{{{abs(value.numerator)}}}{{{value.denominator}}}"


def _line(left: Fraction | None, right: Fraction | None, empty: bool = False) -> dict[str, Any]:
    paths: list[dict[str, object]] = []
    points: list[dict[str, object]] = []
    if empty:
        lo, hi = -2.0, 2.0
        paths = [{"label": "Number line", "points": [[-1.75, 0], [1.75, 0]], "tone": "given"}]
        description = "No x value satisfies all conditions. The solution set is empty."
    elif left is None and right is not None:
        r = float(right)
        lo, hi = r - 3, r + 1
        paths = [
            {
                "label": "Solutions",
                "points": [[r, 0], [r - 2.75, 0]],
                "tone": "domain",
                "arrow": True,
            }
        ]
        points = [{"label": "R", "x": r, "y": 0, "included": False, "tone": "domain"}]
        description = f"Values below R = {right}. The open endpoint is excluded."
    elif left is not None and right is None:
        left_x = float(left)
        lo, hi = left_x - 1, left_x + 3
        paths = [
            {
                "label": "Solutions",
                "points": [[left_x, 0], [left_x + 2.75, 0]],
                "tone": "domain",
                "arrow": True,
            }
        ]
        points = [{"label": "L", "x": left_x, "y": 0, "included": False, "tone": "domain"}]
        description = f"Values above L = {left}. The open endpoint is excluded."
    elif left is not None and right is not None and left < right:
        left_x, right_x = float(left), float(right)
        margin = (right_x - left_x) / 2
        lo, hi = left_x - margin, right_x + margin
        paths = [{"label": "Solutions", "points": [[left_x, 0], [right_x, 0]], "tone": "domain"}]
        points = [
            {"label": "L", "x": left_x, "y": 0, "included": False, "tone": "domain"},
            {"label": "R", "x": right_x, "y": 0, "included": False, "tone": "domain"},
        ]
        description = f"From L = {left} to R = {right}. Both open endpoints are excluded."
    else:
        raise ValueError("Invalid solution interval")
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


def _final(left: Fraction | None, right: Fraction | None, empty: bool = False) -> dict[str, object]:
    if empty:
        answer = r"\varnothing"
    else:
        left_tex = r"-\infty" if left is None else _tex(left)
        right_tex = r"\infty" if right is None else _tex(right)
        answer = rf"({left_tex},{right_tex})"
    return {
        "say": "Intersect the conditions and write the solution set.",
        "latex": rf"S={answer}",
        "visual": _line(left, right, empty),
    }


def explain_inequality(version: str, p: ElementaryParams) -> list[dict[str, object]]:
    a, b, c, v = p.a, p.b, p.c, p.variant
    if version == LINEAR:
        reciprocal = bool(v % 2)
        base = b + 1
        threshold = Fraction(1, base**a) if reciprocal else Fraction(base**a)
        domain_bound = Fraction(a, c)
        bound = (Fraction(a) - threshold) / c
        base_tex = rf"\frac{{1}}{{{base}}}" if reciprocal else str(base)
        direction = "<" if reciprocal else ">"
        rule = (
            "A logarithm with base between zero and one is decreasing."
            if reciprocal
            else "A logarithm with base greater than one is increasing."
        )
        steps: list[dict[str, object]] = [
            {
                "say": "The original logarithm input must be positive.",
                "latex": rf"{a}-{c}x>0",
                "rules": [
                    {
                        "title": "Logarithm domain",
                        "latex": r"\log_B(u)\text{ requires }u>0",
                        "explanation": "The base must also be positive and not one.",
                    }
                ],
            },
            {"say": "Solve the domain condition.", "latex": rf"x<{_tex(domain_bound)}"},
            {
                "say": "Convert the logarithmic inequality.",
                "latex": rf"{a}-{c}x{direction}{_tex(threshold)}",
                "rules": [
                    {
                        "title": "Logarithm monotonicity",
                        "latex": rf"B={base_tex}",
                        "explanation": rule,
                    }
                ],
            },
            {
                "say": "Solve the resulting inequality.",
                "latex": rf"x{'>' if reciprocal else '<'}{_tex(bound)}",
                "rules": [
                    {
                        "title": "Multiplying an inequality",
                        "latex": rf"-{c}<0",
                        "explanation": "Dividing by a negative number reverses the inequality.",
                    }
                ],
            },
        ]
        if reciprocal:
            steps.append(
                {
                    "say": "Keep both strict conditions.",
                    "latex": rf"{_tex(bound)}<x<{_tex(domain_bound)}",
                }
            )
            steps.append(_final(bound, domain_bound))
        else:
            steps.append(
                {
                    "say": "This condition already makes the logarithm input positive.",
                    "latex": rf"{a}-{c}x>{_tex(threshold)}>0",
                }
            )
            steps.append(_final(None, bound))
        return steps
    if version == DIFFERENCE:
        coefficient, ratio = a + 1, v + 1
        lower = max(Fraction(c), Fraction(b, coefficient))
        slope, constant = coefficient - ratio, b - ratio * c
        steps = [
            {
                "say": "Both original logarithm inputs must be positive.",
                "latex": rf"\begin{{aligned}}&{coefficient}x-{b}>0\\&x-{c}>0\end{{aligned}}",
            },
            {"say": "Intersect the domain conditions.", "latex": rf"x>{_tex(lower)}"},
            {
                "say": "Combine the logarithms as a quotient.",
                "latex": rf"\log\left(\frac{{{coefficient}x-{b}}}{{x-{c}}}\right)>\log({ratio})",
                "rules": [
                    {
                        "title": "Quotient rule",
                        "latex": r"\log u-\log v=\log(u/v)",
                        "explanation": "Both original inputs are positive on the domain.",
                    }
                ],
            },
            {
                "say": "The logarithm is increasing, so compare its positive inputs.",
                "latex": rf"\frac{{{coefficient}x-{b}}}{{x-{c}}}>{ratio}",
            },
            {
                "say": "Multiply by the positive denominator on the domain.",
                "latex": rf"{coefficient}x-{b}>{ratio}(x-{c})",
            },
            {"say": "Collect the x terms.", "latex": rf"({slope})x>{constant}"},
        ]
        if slope == 0:
            valid = constant < 0
            steps.append(
                {
                    "say": "Check the constant inequality.",
                    "latex": rf"0>{constant}\quad\text{{{'true' if valid else 'false'}}}",
                }
            )
            steps.append(_final(lower, None, not valid))
        elif slope > 0:
            bound = Fraction(constant, slope)
            steps.append(
                {"say": "Divide by the positive coefficient.", "latex": rf"x>{_tex(bound)}"}
            )
            steps.append(_final(max(lower, bound), None))
        else:
            bound = Fraction(constant, slope)
            steps.append(
                {
                    "say": "Divide by a negative coefficient and reverse the inequality.",
                    "latex": rf"x<{_tex(bound)}",
                    "rules": [
                        {
                            "title": "Negative divisor",
                            "latex": r"u>v\iff -u<-v",
                            "explanation": "A negative factor reverses the inequality.",
                        }
                    ],
                }
            )
            steps.append(_final(lower, bound, bound <= lower))
        return steps
    if version == OPPOSITE:
        base = c + 1
        power = base**v
        lower = max(Fraction(a), Fraction(b, 2))
        upper = Fraction(a - power * b, 1 - 2 * power)
        steps = [
            {
                "say": "Both original logarithm inputs must be positive.",
                "latex": rf"\begin{{aligned}}&x-{a}>0\\&2x-{b}>0\end{{aligned}}",
            },
            {"say": "Intersect the domain conditions.", "latex": rf"x>{_tex(lower)}"},
            {
                "say": "Rewrite the reciprocal-base logarithm.",
                "latex": rf"\log_{{1/{base}}}(2x-{b})=-\log_{{{base}}}(2x-{b})",
                "rules": [
                    {
                        "title": "Reciprocal base",
                        "latex": r"\log_{1/B}u=-\log_B u",
                        "explanation": "The argument is positive on the original domain.",
                    }
                ],
            },
            {
                "say": "Combine the difference as a quotient.",
                "latex": rf"\log_{{{base}}}\left(\frac{{x-{a}}}{{2x-{b}}}\right)>{v}",
            },
            {
                "say": "The base is greater than one, so compare the inputs.",
                "latex": rf"\frac{{x-{a}}}{{2x-{b}}}>{power}",
                "rules": [
                    {
                        "title": "Increasing logarithm",
                        "latex": rf"{base}>1",
                        "explanation": "An increasing function preserves the inequality direction.",
                    }
                ],
            },
            {"say": "Multiply by the positive denominator.", "latex": rf"x-{a}>{power}(2x-{b})"},
            {"say": "Collect the x terms.", "latex": rf"({1 - 2 * power})x>{a - power * b}"},
            {
                "say": "Divide by the negative coefficient and reverse the sign.",
                "latex": rf"x<{_tex(upper)}",
            },
            _final(lower, upper, upper <= lower),
        ]
        return steps
    raise ValueError("Unknown logarithmic inequality version")


def log_inequality_steps(record: dict[str, object]) -> list[dict[str, object]] | None:
    version = record.get("generator_version")
    if not isinstance(version, str) or version not in VERSIONS:
        return None
    if set(record) != {"generator_version", "code"} or not isinstance(record["code"], str):
        raise ValueError("Invalid logarithmic inequality record")
    registry = engine._registry()
    code = parse_code(record["code"], registry)
    generator = registry.get_code(code.prefix, code.version)
    if generator.version != version:
        raise ValueError("Logarithmic inequality version differs from its code")
    return explain_inequality(version, generator.draw(code.seed))
