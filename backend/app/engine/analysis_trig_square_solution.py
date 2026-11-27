"""Reveal-time steps for the frozen trigonometric-square reduction exercise."""

from __future__ import annotations

import math
from fractions import Fraction
from typing import TYPE_CHECKING

from app.engine import practice as engine
from app.engine.codes import parse_code
from app.visuals.plot2d import validate_plot

if TYPE_CHECKING:
    from app.engine.generators._elementary_common import ElementaryParams

VERSION = "elementary-trig-linearization-square-v1"
MIDDLE_VERSION = "elementary-trig-linearization-mixed-square-v1"
ADVANCED_VERSION = "elementary-trig-linearization-product-square-v1"
VERSIONS = frozenset({VERSION, MIDDLE_VERSION, ADVANCED_VERSION})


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


def _explain_mixed(params: ElementaryParams) -> list[dict[str, object]]:
    a, b, c = params.a, params.b, params.c
    argument = "x" if b == 1 else f"{b}x"
    doubled = f"{2 * b}x"
    expression = rf"{a}\sin^2\left({argument}\right)+{c}\cos^2\left({argument}\right)"
    result = rf"\frac{{{a + c}}}{{2}}+\frac{{{c - a}}}{{2}}\cos\left({doubled}\right)"
    return [
        {"say": "Write the two given square terms.", "latex": rf"f(x)={expression}"},
        {"say": "Set the common angle.", "latex": rf"u={argument}"},
        {
            "say": "Replace each square with its double-angle identity.",
            "latex": (rf"{a}\frac{{1-\cos(2u)}}{{2}}+{c}\frac{{1+\cos(2u)}}{{2}}"),
            "rules": [
                {
                    "title": "Power-reduction identities",
                    "latex": r"\sin^2u=\frac{1-\cos(2u)}{2},\quad\cos^2u=\frac{1+\cos(2u)}{2}",
                    "explanation": (
                        "The sine identity has a minus sign. The cosine identity has a plus sign."
                    ),
                }
            ],
        },
        {
            "say": "Collect the constant terms.",
            "latex": rf"\frac{{{a}}}{{2}}+\frac{{{c}}}{{2}}=\frac{{{a + c}}}{{2}}",
        },
        {
            "say": "Collect the coefficients of cos(2u).",
            "latex": rf"-\frac{{{a}}}{{2}}+\frac{{{c}}}{{2}}=\frac{{{c - a}}}{{2}}",
        },
        {"say": "Write the reduced expression.", "latex": rf"{expression}={result}"},
    ]


def _explain_product(params: ElementaryParams) -> list[dict[str, object]]:
    a, b, c = params.a, params.b, params.c
    argument = "x" if b == 1 else f"{b}x"
    doubled = f"{2 * b}x"
    quadrupled = f"{4 * b}x"
    expression = (
        rf"{a}\sin^2\left({argument}\right)+{c}\cos^2\left({argument}\right)"
        rf"+{b}\sin^2\left({argument}\right)\cos^2\left({argument}\right)"
    )
    return [
        {"say": "Write both square terms and their product.", "latex": rf"f(x)={expression}"},
        {"say": "Set the common angle.", "latex": rf"u={argument}"},
        {
            "say": "Reduce each square and the product of squares.",
            "latex": (
                r"\sin^2u=\frac{1-\cos(2u)}{2},\quad"
                r"\cos^2u=\frac{1+\cos(2u)}{2},\quad"
                r"\sin^2u\cos^2u=\frac{1-\cos(4u)}{8}"
            ),
            "rules": [
                {
                    "title": "Product identity",
                    "latex": (
                        r"\sin(2u)=2\sin u\cos u\Longrightarrow"
                        r"\sin^2u\cos^2u=\frac{1-\cos(4u)}{8}"
                    ),
                    "explanation": (
                        "Square the double-angle identity, then use sin²(2u) = (1 - cos(4u))/2."
                    ),
                }
            ],
        },
        {
            "say": "Substitute the identities and keep like terms together.",
            "latex": (
                rf"{a}\frac{{1-\cos(2u)}}{{2}}"
                rf"+{c}\frac{{1+\cos(2u)}}{{2}}"
                rf"+{b}\frac{{1-\cos(4u)}}{{8}}"
            ),
        },
        {
            "say": "Combine the constant terms.",
            "latex": rf"\frac{{{4 * a + 4 * c + b}}}{{8}}",
        },
        {
            "say": "Combine the cos(2u) terms and keep the cos(4u) term.",
            "latex": rf"\frac{{{c - a}}}{{2}}\cos(2u)-\frac{{{b}}}{{8}}\cos(4u)",
        },
        {
            "say": "Return from u to x and write the reduced expression.",
            "latex": (
                rf"f(x)=\frac{{{4 * a + 4 * c + b}}}{{8}}"
                rf"+\frac{{{c - a}}}{{2}}\cos\left({doubled}\right)"
                rf"-\frac{{{b}}}{{8}}\cos\left({quadrupled}\right)"
            ),
        },
    ]


def _resolve(record: dict[str, object]) -> tuple[str, ElementaryParams] | None:
    version = record.get("generator_version")
    if version not in VERSIONS:
        return None
    if set(record) != {"generator_version", "code"} or not isinstance(record["code"], str):
        raise ValueError("Invalid trigonometric-square problem record")
    registry = engine._registry()
    code = parse_code(record["code"], registry)
    generator = registry.get_code(code.prefix, code.version)
    if generator.version != version:
        raise ValueError("Trigonometric-square version differs from its code")
    return str(version), generator.draw(code.seed)


def _function_plot(
    version: str,
    params: ElementaryParams,
    *,
    components: bool,
) -> dict[str, object]:
    """Sample the given curve and, only on reveal, its exact Fourier terms."""
    a, b, c = params.a, params.b, params.c
    points = 37
    x_start, x_end = -1 / b, 1 / b  # x is measured in units of pi.
    constant = (
        (4 * a + 4 * c + b) / 8
        if version == ADVANCED_VERSION
        else ((a + c) / 2 if version == MIDDLE_VERSION else c + a / 2)
    )
    cosine_two = (c - a) / 2 if version != VERSION else (a / 2 if params.variant % 2 else -a / 2)
    cosine_four = -b / 8 if version == ADVANCED_VERSION else 0
    paths: list[dict[str, object]] = []
    original: list[list[float]] = []
    constant_path: list[list[float]] = []
    second_harmonic: list[list[float]] = []
    fourth_harmonic: list[list[float]] = []
    is_cosine = version == VERSION and bool(params.variant % 2)
    for index in range(points):
        x_pi = x_start + (x_end - x_start) * index / (points - 1)
        u = math.pi * b * x_pi
        sine, cosine = math.sin(u), math.cos(u)
        if version == VERSION:
            given = a * (cosine if is_cosine else sine) ** 2 + c
        else:
            given = a * sine**2 + c * cosine**2
            if version == ADVANCED_VERSION:
                given += b * sine**2 * cosine**2
        original.append([x_pi, given])
        constant_path.append([x_pi, constant])
        second_harmonic.append([x_pi, cosine_two * math.cos(2 * u)])
        fourth_harmonic.append([x_pi, cosine_four * math.cos(4 * u)])
    paths.append(
        {
            "label": "Given function = reduced sum" if components else "Given function",
            "points": original,
            "tone": "given",
        }
    )
    if components:
        paths.extend(
            [
                {"label": "Constant term", "points": constant_path, "tone": "given-secondary"},
                {
                    "label": "cos(2u) contribution",
                    "points": second_harmonic,
                    "tone": "given-tertiary",
                },
            ]
        )
        if cosine_four:
            paths.append(
                {
                    "label": "cos(4u) contribution",
                    "points": fourth_harmonic,
                    "tone": "active",
                }
            )
    size = constant + abs(cosine_two) + abs(cosine_four)
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "title": "Trig expression and Fourier components"
            if components
            else "Given trigonometric function",
            "description": (
                "The given curve equals the sum of its labeled constant and harmonic components."
                if components
                else "The curve shows the given trigonometric expression over two periods."
            ),
            "x": [x_start, x_end],
            "y": [-1.15 * size, 1.15 * size],
            "xLabel": "x/pi",
            "yLabel": "y",
            "paths": paths,
            "points": [],
        }
    )


def prompt_visual(record: dict[str, object]) -> dict[str, object] | None:
    """Show only the given function before the student asks for a solution."""
    resolved = _resolve(record)
    if resolved is None:
        return None
    version, params = resolved
    return _function_plot(version, params, components=False)


def trig_square_steps(record: dict[str, object]) -> list[dict[str, object]] | None:
    """Explain the frozen problem only at reveal; leave stored steps untouched."""
    resolved = _resolve(record)
    if resolved is None:
        return None
    version, params = resolved
    steps = (
        explain(params)
        if version == VERSION
        else _explain_mixed(params)
        if version == MIDDLE_VERSION
        else _explain_product(params)
    )
    steps[-1] = {
        **steps[-1],
        "visual": _function_plot(version, params, components=True),
    }
    return steps
