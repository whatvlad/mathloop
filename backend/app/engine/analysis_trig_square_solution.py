"""Reveal-time steps for the frozen trigonometric-square reduction exercise."""

from __future__ import annotations

from fractions import Fraction
from typing import TYPE_CHECKING

from app.engine import practice as engine
from app.engine.codes import parse_code

if TYPE_CHECKING:
    from app.engine.generators._elementary_common import ElementaryParams

VERSION = "elementary-trig-linearization-square-v1"


def _fraction(value: Fraction) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    return rf"\frac{{{value.numerator}}}{{{value.denominator}}}"


def explain(params: ElementaryParams) -> list[dict[str, object]]:
    """Format exact bounded rational transformations without symbolic request-time work."""
    a, b, c = params.a, params.b, params.c
    cosine = bool(params.variant % 2)
    function, sign = ("cos", "+") if cosine else ("sin", "-")
    name = "cosine" if cosine else "sine"
    argument = "x" if b == 1 else f"{b}x"
    doubled = f"{2 * b}x"
    coefficient = "" if a == 1 else str(a)
    half = Fraction(a, 2)
    half_text = _fraction(half)
    cosine_coefficient = "" if half == 1 else half_text
    cosine_term = rf"\cos\left({doubled}\right)"
    constant = _fraction(Fraction(a + 2 * c, 2))
    given = rf"{coefficient}\{function}^2\left({argument}\right)+{c}"
    identity = (
        r"\begin{aligned}"
        rf"&\{function}^2(u)\\&=\frac{{1{sign}\cos(2u)}}{{2}}"
        r"\end{aligned}"
    )
    double_angle_rhs = r"2\cos^2(u)-1" if cosine else r"1-2\sin^2(u)"
    double_angle = r"\begin{aligned}&\cos(2u)\\&=" + double_angle_rhs + r"\end{aligned}"
    numerator = rf"1{sign}{cosine_term}" if a == 1 else rf"{a}\left(1{sign}{cosine_term}\right)"
    substitution = r"\begin{aligned}" + rf"&\frac{{{numerator}}}{{2}}\\&+{c}" + r"\end{aligned}"
    distributed = (
        r"\begin{aligned}"
        rf"&{half_text}\\&{sign}{cosine_coefficient}{cosine_term}\\&+{c}"
        r"\end{aligned}"
    )
    result = (
        r"\begin{aligned}"
        rf"&{constant}\\&{sign}{cosine_coefficient}{cosine_term}"
        r"\end{aligned}"
    )
    return [
        {"say": "Write the given expression.", "latex": given},
        {
            "say": "Apply the power-reduction identity.",
            "latex": identity,
            "rules": [
                {
                    "title": "Double-angle identity",
                    "latex": double_angle,
                    "explanation": f"Rearrange this identity to isolate the square of {name}.",
                }
            ],
        },
        {"say": "Set the angle.", "latex": rf"u={argument}"},
        {"say": "Substitute the angle.", "latex": substitution},
        {"say": "Distribute the coefficient.", "latex": distributed},
        {"say": "Combine the constants and write the result.", "latex": result},
    ]


def trig_square_steps(record: dict[str, object]) -> list[dict[str, object]] | None:
    """Explain the frozen problem only at reveal; leave stored steps untouched."""
    if record.get("generator_version") != VERSION:
        return None
    if set(record) != {"generator_version", "code"} or not isinstance(record["code"], str):
        raise ValueError("Invalid trigonometric-square problem record")
    registry = engine._registry()
    code = parse_code(record["code"], registry)
    generator = registry.get_code(code.prefix, code.version)
    if generator.version != VERSION:
        raise ValueError("Trigonometric-square version differs from its code")
    return explain(generator.draw(code.seed))
