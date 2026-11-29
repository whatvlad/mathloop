"""Reveal-time steps for the frozen elementary inverse-trig values exercise."""

from __future__ import annotations

from fractions import Fraction
from math import lcm
from typing import TYPE_CHECKING

from app.engine import practice as engine
from app.engine.codes import parse_code

if TYPE_CHECKING:
    from app.engine.generators._elementary_common import ElementaryParams

VERSION = "elementary-inverse-trig-values-v1"
# These are the six inputs of the frozen generator, with principal angles in units of pi.
VALUES = (
    "0",
    r"\frac{1}{2}",
    r"\frac{\sqrt{2}}{2}",
    r"\frac{\sqrt{3}}{2}",
    "1",
    r"- \frac{\sqrt{3}}{2}",
)
ASIN = tuple(Fraction(n, d) for n, d in ((0, 1), (1, 6), (1, 4), (1, 3), (1, 2), (-1, 3)))
ACOS = tuple(Fraction(n, d) for n, d in ((1, 2), (1, 3), (1, 4), (1, 6), (0, 1), (5, 6)))


def _pi(value: Fraction) -> str:
    if not value:
        return "0"
    sign = "- " if value < 0 else ""
    numerator, denominator = abs(value.numerator), value.denominator
    term = r"\pi" if numerator == 1 else rf"{numerator} \pi"
    return sign + (term if denominator == 1 else rf"\frac{{{term}}}{{{denominator}}}")


def _rational(value: Fraction) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    sign = "- " if value < 0 else ""
    return sign + rf"\frac{{{abs(value.numerator)}}}{{{value.denominator}}}"


def _angle_step(function: str, value: str, angle: Fraction, position: str) -> dict[str, object]:
    inverse = "arcsin" if function == "sin" else "arccos"
    name = "sine" if function == "sin" else "cosine"
    interval = r"[-\pi/2,\pi/2]" if function == "sin" else r"[0,\pi]"
    return {
        "say": f"Find the {position} principal angle.",
        "latex": rf"\{inverse}\left({value}\right)={_pi(angle)}",
        "rules": [
            {
                "title": f"Principal range of {inverse}",
                "latex": interval,
                "explanation": (
                    f"Inputs range from -1 to 1. Choose the angle with the given {name} "
                    "in the stated range."
                ),
            },
            {
                "title": "Check this angle",
                "latex": rf"\{function}\left({_pi(angle)}\right)={value}",
                "explanation": "This angle is in the principal range.",
            },
        ],
    }


def explain(params: ElementaryParams) -> list[dict[str, object]]:
    """Use exact bounded fractions; no symbolic computation runs on a reveal request."""
    a, b, variant = params.a, params.b, params.variant
    value = VALUES[variant]
    first = ASIN[variant]
    is_sum = variant < 3
    other_index = (variant + b) % len(VALUES) if is_sum else 4
    other = VALUES[other_index]
    second = ACOS[other_index] if is_sum else ASIN[other_index]
    first_expression = rf"\arcsin\left({value}\right)"
    second_expression = rf"\{'arccos' if is_sum else 'arcsin'}\left({other}\right)"
    if is_sum:
        given = (
            r"\begin{aligned}"
            rf"&{a}{first_expression}\\&+{b}{second_expression}"
            r"\end{aligned}"
        )
        substituted = (
            r"\begin{aligned}"
            rf"&{a}\left({_pi(first)}\right)\\&+{b}\left({_pi(second)}\right)"
            r"\end{aligned}"
        )
    else:
        given = rf"\frac{{{a}{first_expression}}}{{{b}{second_expression}}}"
        substituted = rf"\frac{{{a}\left({_pi(first)}\right)}}{{{b}\left({_pi(second)}\right)}}"
    first_term, second_term = a * first, b * second
    steps: list[dict[str, object]] = [
        {"say": "Write the given expression.", "latex": given},
        _angle_step("sin", value, first, "first"),
        _angle_step("cos" if is_sum else "sin", other, second, "second"),
        {"say": "Substitute both angles.", "latex": substituted},
        {
            "say": "Multiply the coefficients.",
            "latex": rf"{_pi(first_term)}+{_pi(second_term)}"
            if is_sum
            else rf"\frac{{{_pi(first_term)}}}{{{_pi(second_term)}}}",
        },
    ]
    if is_sum:
        result = first_term + second_term
        if first_term and second_term and first_term.denominator != second_term.denominator:
            denominator = lcm(first_term.denominator, second_term.denominator)
            first_num = first_term.numerator * (denominator // first_term.denominator)
            second_num = second_term.numerator * (denominator // second_term.denominator)
            first_numerator = r"\pi" if first_num == 1 else rf"{first_num}\pi"
            second_numerator = r"\pi" if second_num == 1 else rf"{second_num}\pi"
            steps.append(
                {
                    "say": "Use a common denominator.",
                    "latex": rf"\frac{{{first_numerator}}}{{{denominator}}}"
                    rf"+\frac{{{second_numerator}}}{{{denominator}}}",
                }
            )
        final = _pi(result)
    else:
        result = first_term / second_term
        final = _rational(result)
        steps.append(
            {
                "say": "Cancel the common factor of pi.",
                "latex": final,
                "rules": [
                    {
                        "title": "Cancel a nonzero factor",
                        "latex": r"\frac{A\pi}{B\pi}=\frac{A}{B},\quad B\ne0",
                        "explanation": "The denominator is nonzero, so cancelling pi is valid.",
                    }
                ],
            }
        )
    steps.append({"say": "Write the exact result.", "latex": final})
    return steps


def inverse_trig_steps(record: dict[str, object]) -> list[dict[str, object]] | None:
    """Explain the same problem only at reveal, leaving its stored steps untouched."""
    if record.get("generator_version") != VERSION:
        return None
    if set(record) != {"generator_version", "code"} or not isinstance(record["code"], str):
        raise ValueError("Invalid inverse-trigonometric problem record")
    registry = engine._registry()
    code = parse_code(record["code"], registry)
    generator = registry.get_code(code.prefix, code.version)
    if generator.version != VERSION:
        raise ValueError("Inverse-trigonometric version differs from its code")
    return explain(generator.draw(code.seed))
