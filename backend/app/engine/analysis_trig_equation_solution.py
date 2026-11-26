"""Private steps and staged function graphs for Basic trigonometric equations."""

from __future__ import annotations

import math
from typing import Any

import sympy as sp

from app.engine import practice as engine
from app.engine.codes import parse_code
from app.engine.generators.analysis_trig_equation_levels import (
    VERSION,
    TrigEquationParams,
    equation_data,
)
from app.visuals.plot2d import validate_plot


def _pi_label(value: sp.Expr) -> str:
    ratio = sp.simplify(value / sp.pi)
    if ratio == 0:
        return "0"
    if not ratio.is_Rational:
        return str(value)
    numerator, denominator = int(ratio.p), int(ratio.q)
    sign = "−" if numerator < 0 else ""
    magnitude = abs(numerator)
    top = "π" if magnitude == 1 else f"{magnitude}π"
    return sign + top if denominator == 1 else f"{sign}{top}/{denominator}"


def _record_params(record: dict[str, object]) -> TrigEquationParams | None:
    if record.get("generator_version") != VERSION:
        return None
    raw_code = record.get("code")
    if set(record) != {"generator_version", "code"} or not isinstance(raw_code, str):
        raise ValueError("Invalid trigonometric-equation problem record")
    registry = engine._registry()
    code = parse_code(raw_code, registry)
    generator = registry.get_code(code.prefix, code.version)
    if generator.version != VERSION:
        raise ValueError("Trigonometric-equation version differs from its code")
    params = generator.draw(code.seed)
    if not isinstance(params, TrigEquationParams):
        raise ValueError("Trigonometric-equation code resolved to unexpected parameters")
    return params


def _curve_plot(
    name: str,
    target: sp.Expr,
    x_start: float,
    x_end: float,
    evaluate: Any,
    *,
    x_label: str,
    target_label: str,
    points: tuple[tuple[sp.Expr, str], ...] = (),
) -> dict[str, Any]:
    count = 81
    xs = [x_start + (x_end - x_start) * index / (count - 1) for index in range(count)]
    curve = [[x, evaluate(x)] for x in xs]
    level = float(target)
    graph = {
        "kind": "plot2d",
        "version": 1,
        "title": "Trigonometric equation over one period",
        "description": "The graph shows the function and the target level.",
        "x": [x_start, x_end],
        "y": [-1.25, 1.25],
        "xLabel": x_label,
        "yLabel": "y",
        "paths": [
            {"label": f"Given {name} function", "points": curve, "tone": "given"},
            {
                "label": target_label,
                "points": [[x_start, level], [x_end, level]],
                "tone": "given-secondary",
            },
        ],
        "points": [
            {
                "label": label,
                "x": float(x),
                "y": level,
                "tone": "active",
                "labelOffset": [0, offset],
            }
            for index, (x, label) in enumerate(points)
            for offset in ((-22 if index % 2 == 0 else 22),)
        ],
    }
    return validate_plot(graph)


def prompt_visual(record: dict[str, object]) -> dict[str, Any] | None:
    """Public prompt graph contains only the given curve and target line."""
    params = _record_params(record)
    if params is None:
        return None
    name, target, phase, _, _, period, _ = equation_data(params)
    evaluate = math.sin if name == "sin" else math.cos
    return _curve_plot(
        name,
        target,
        0.0,
        float(2 / params.b),
        lambda x: evaluate(params.b * math.pi * x + float(phase)),
        x_label="x/pi",
        target_label="Target level",
    )


def explain(params: TrigEquationParams) -> list[dict[str, object]]:
    name, target, phase, alpha, partner, period, base = equation_data(params)
    function_latex = rf"\{name}"
    is_sine = name == "sin"
    arc_name = "arcsine" if is_sine else "arccosine"
    coefficient = "" if params.b == 1 else str(params.b)
    argument = rf"{coefficient}x+{sp.latex(phase)}"
    plain_argument = (coefficient + "x" if coefficient else "x") + " + " + _pi_label(phase)
    u_partner = sp.simplify(sp.Mod(partner, 2 * sp.pi))
    unit_roots = (
        (
            sp.simplify(sp.Mod(alpha, 2 * sp.pi)) / sp.pi,
            "u/pi = " + str(sp.simplify(sp.Mod(alpha, 2 * sp.pi) / sp.pi)),
        ),
        (u_partner / sp.pi, "u/pi = " + str(sp.simplify(u_partner / sp.pi))),
    )
    unit_graph = _curve_plot(
        name,
        target,
        0.0,
        2.0,
        lambda x: (math.sin if is_sine else math.cos)(math.pi * x),
        x_label="u/pi",
        target_label="Target level",
        points=unit_roots,
    )
    x_roots = tuple(
        (sp.simplify(value / sp.pi), "x/pi = " + str(sp.simplify(value / sp.pi)))
        for value in sorted(base, key=sp.default_sort_key)
    )
    x_graph = _curve_plot(
        name,
        target,
        0.0,
        float(2 / params.b),
        lambda x: (math.sin if is_sine else math.cos)(params.b * math.pi * x + float(phase)),
        x_label="x/pi",
        target_label="Target level",
        points=x_roots,
    )
    first_partner = r"\pi-\alpha" if is_sine else r"-\alpha"
    principal_range = r"\alpha\in[-\pi/2,\pi/2]" if is_sine else r"\alpha\in[0,\pi]"
    symmetry = (
        r"\sin u=s\Rightarrow u=\alpha\text{ or }\pi-\alpha\pmod{2\pi}"
        if is_sine
        else r"\cos u=s\Rightarrow u=\alpha\text{ or }-\alpha\pmod{2\pi}"
    )
    branch_formula = rf"u=\alpha+2\pi k\quad\text{{or}}\quad u={first_partner}+2\pi k"
    first_numerator = rf"\alpha-({sp.latex(phase)})"
    second_numerator = rf"({sp.latex(partner)})-({sp.latex(phase)})"
    first_base = first_numerator if params.b == 1 else rf"\frac{{{first_numerator}}}{{{params.b}}}"
    second_base = (
        second_numerator if params.b == 1 else rf"\frac{{{second_numerator}}}{{{params.b}}}"
    )
    if params.b == 1:
        x_formula = (
            rf"x={first_numerator}+2\pi k\quad\text{{or}}\quad "
            rf"x={second_numerator}+2\pi k"
        )
        period_formula = r"T=2\pi"
    else:
        x_formula = (
            rf"x=\frac{{{first_numerator}+2\pi k}}{{{params.b}}}\quad\text{{or}}\quad "
            rf"x=\frac{{{second_numerator}+2\pi k}}{{{params.b}}}"
        )
        period_formula = rf"T=\frac{{2\pi}}{{{params.b}}}"
    base_latex = sp.latex(base)
    inverse_name = r"\arcsin" if is_sine else r"\arccos"
    target_label = {
        sp.Rational(1, 2): "1/2",
        sp.Rational(-1, 2): "−1/2",
        sp.sqrt(2) / 2: "√2/2",
        -sp.sqrt(2) / 2: "−√2/2",
        sp.sqrt(3) / 2: "√3/2",
        -sp.sqrt(3) / 2: "−√3/2",
    }[target]
    return [
        {
            "say": (
                f"Set u = {coefficient}x + {_pi_label(phase)}. "
                f"The equation is now {name}(u) = {target_label}."
            ),
            "latex": rf"u={argument},\quad {function_latex}(u)={sp.latex(target)}",
        },
        {
            "say": (
                f"Use the principal {arc_name} value, then the second intersection in one period."
            ),
            "latex": (
                rf"\alpha={inverse_name}({sp.latex(target)})={sp.latex(alpha)},\quad "
                rf"u\equiv\alpha\text{{ or }}{sp.latex(u_partner)}\pmod{{2\pi}}"
            ),
            "rules": [
                {
                    "title": "Principal value and symmetry",
                    "latex": rf"{principal_range},\quad {symmetry}",
                    "explanation": (
                        f"The principal {arc_name} value is {_pi_label(alpha)}. "
                        "The graph meets the target level twice in one 2π period. "
                        "Symmetry gives the second angle."
                    ),
                }
            ],
            "visual": unit_graph,
        },
        {
            "say": "Write both branches with the period of sine and cosine.",
            "latex": branch_formula + r",\quad k\in\mathbb{Z}",
        },
        {
            "say": (
                f"Return to x by solving u = {plain_argument}. "
                f"The period in x is {_pi_label(period)}."
            ),
            "latex": x_formula + rf",\quad {period_formula}",
        },
        {
            "say": (
                "Reduce both representatives modulo T into the half-open cell [0,T). "
                "The graph now marks the two base solutions."
            ),
            "latex": (
                rf"B=\left\{{({first_base})\bmod T, ({second_base})\bmod T\right\}}="
                rf"{base_latex}"
            ),
            "visual": x_graph,
        },
        {
            "say": "The complete solution repeats these two base points every T.",
            "latex": (
                rf"T={sp.latex(period)},\quad B={base_latex},\quad "
                r"x\in B+Tk,\ k\in\mathbb{Z}"
            ),
        },
    ]


def trig_equation_steps(record: dict[str, object]) -> list[dict[str, object]] | None:
    """Reveal the bounded derivation for this version without rebuilding its task."""
    params = _record_params(record)
    return None if params is None else explain(params)
