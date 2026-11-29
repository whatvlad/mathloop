"""Reveal-time derivation for the frozen restricted-semicircle inverse exercise."""

from __future__ import annotations

import math
from typing import Any

from app.engine import practice as engine
from app.engine.codes import parse_code
from app.engine.generators._elementary_common import ElementaryParams
from app.visuals.plot2d import validate_plot

VERSION = "elementary-inverse-semicircle-branch-v1"
MIDDLE_VERSION = "elementary-inverse-semicircle-shifted-right-branch-v1"
ADVANCED_VERSION = "elementary-inverse-semicircle-scaled-left-branch-v1"
VERSIONS = frozenset({VERSION, MIDDLE_VERSION, ADVANCED_VERSION})


def _resolve(record: dict[str, object]) -> tuple[str, ElementaryParams] | None:
    version = record.get("generator_version")
    if version not in VERSIONS:
        return None
    if set(record) != {"generator_version", "code"} or not isinstance(record["code"], str):
        raise ValueError("Invalid inverse-semicircle problem record")
    registry = engine._registry()
    code = parse_code(record["code"], registry)
    generator = registry.get_code(code.prefix, code.version)
    if generator.version != version:
        raise ValueError("Inverse-semicircle version differs from its code")
    return str(version), generator.draw(code.seed)


def _arc(params: ElementaryParams) -> list[list[float]]:
    a, b = params.a, params.b
    return [
        [-a * math.cos(math.pi * i / 96), b - a * math.sin(math.pi * i / 96)] for i in range(49)
    ]


def _extended_shape(version: str, params: ElementaryParams) -> tuple[int, int, int, int]:
    direction = 1 if version == MIDDLE_VERSION else -1
    scale = 1 if version == MIDDLE_VERSION else 2 + params.variant % 3
    return params.a, params.b, params.c, direction * scale


def _extended_arc(version: str, params: ElementaryParams) -> list[list[float]]:
    radius, center, height, signed_scale = _extended_shape(version, params)
    direction = 1 if signed_scale > 0 else -1
    scale = abs(signed_scale)
    return [
        [
            center + direction * radius * i / 48,
            height - scale * radius * math.sqrt(max(0.0, 1 - (i / 48) ** 2)),
        ]
        for i in range(49)
    ]


def _extended_plot(
    version: str, params: ElementaryParams, *, include_inverse: bool
) -> dict[str, Any]:
    radius, center, height, signed_scale = _extended_shape(version, params)
    scale = abs(signed_scale)
    arc = _extended_arc(version, params)
    points = [arc[0], arc[-1]]
    extent = float(max(abs(center) + radius, abs(height) + scale * radius, radius) + 1)
    paths: list[dict[str, object]] = [{"label": "Given function", "points": arc, "tone": "given"}]
    if include_inverse:
        paths.extend(
            [
                {"label": "y = x", "points": [[-extent, -extent], [extent, extent]]},
                {
                    "label": "Inverse function",
                    "points": [[y, x] for x, y in arc],
                    "tone": "active",
                },
            ]
        )
        points += [[y, x] for x, y in points]
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "title": "Given restricted semicircle arc"
            if not include_inverse
            else "Function and inverse",
            "description": (
                f"Included endpoints ({points[0][0]}, {points[0][1]}) and "
                f"({points[1][0]}, {points[1][1]}). Reflection uses y = x."
            ),
            "x": [-extent, extent],
            "y": [-extent, extent],
            "xLabel": "x",
            "yLabel": "y",
            "paths": paths,
            "points": [
                {"label": f"({x:g},{y:g})", "x": x, "y": y, "included": True} for x, y in points
            ],
        }
    )


def _extended_domain_line(version: str, params: ElementaryParams) -> dict[str, Any]:
    radius, _center, height, signed_scale = _extended_shape(version, params)
    lower, upper = height - abs(signed_scale) * radius, height
    padding = 1.0
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Range and inverse domain",
            "description": f"Included values run from {lower} to {upper}.",
            "x": [float(lower - padding), float(upper + padding)],
            "y": [-1, 1],
            "xLabel": "x (domain of inverse)",
            "yLabel": "0",
            "paths": [
                {
                    "label": "Range of f / domain of inverse",
                    "points": [[lower, 0], [upper, 0]],
                    "tone": "domain",
                }
            ],
            "points": [
                {"label": str(lower), "x": lower, "y": 0, "included": True},
                {"label": str(upper), "x": upper, "y": 0, "included": True},
            ],
        }
    )


def prompt_visual(record: dict[str, object]) -> dict[str, Any] | None:
    """Show the given quarter-circle arc without revealing its inverse."""
    resolved = _resolve(record)
    if resolved is None:
        return None
    version, params = resolved
    if version != VERSION:
        return _extended_plot(version, params, include_inverse=False)
    a, b = params.a, params.b
    lower_bound, upper_bound = float(-a - 1), float(b + 1)
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "title": "Given restricted semicircle arc",
            "description": (
                f"Given arc. Included endpoints are ({-a},{b}) and (0,{b - a}). "
                "Axes show x and f(x)."
            ),
            "x": [lower_bound, upper_bound],
            "y": [lower_bound, upper_bound],
            "xLabel": "x",
            "yLabel": "f(x)",
            "paths": [
                {
                    "label": "Given function",
                    "points": _arc(params),
                    "tone": "given",
                }
            ],
            "points": [
                {"label": f"({-a},{b})", "x": -a, "y": b, "included": True},
                {"label": f"(0,{b - a})", "x": 0, "y": b - a, "included": True},
            ],
        }
    )


def _inverse_graph(params: ElementaryParams) -> dict[str, Any]:
    a, b = params.a, params.b
    lower_bound, upper_bound = float(-a - 1), float(b + 1)
    arc = _arc(params)
    diagonal = [[lower_bound + (upper_bound - lower_bound) * i / 48] * 2 for i in range(49)]
    inverse = [[y, x] for x, y in arc]
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "title": "Function and inverse",
            "description": (
                "Reflection across y = x. "
                f"Function endpoints ({-a},{b}) and (0,{b - a}). "
                f"Inverse endpoints ({b},{-a}) and ({b - a},0). All are included."
            ),
            "x": [lower_bound, upper_bound],
            "y": [lower_bound, upper_bound],
            "xLabel": "x",
            "yLabel": "y",
            "paths": [
                {"label": "Given function", "points": arc, "tone": "given"},
                {"label": "y = x", "points": diagonal},
                {"label": "Inverse function", "points": inverse, "tone": "active"},
            ],
            "points": [
                {"label": f"({x},{y})", "x": x, "y": y, "included": True}
                for x, y in dict.fromkeys(((-a, b), (0, b - a), (b, -a), (b - a, 0)))
            ],
        }
    )


def _inverse_domain_line(params: ElementaryParams) -> dict[str, Any]:
    lower, upper = params.b - params.a, params.b
    padding = max(1.0, params.a / 3)
    lo, hi = lower - padding, upper + padding
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Range of f and domain of its inverse",
            "description": (
                f"Allowed inverse inputs x run from the included endpoint {lower} "
                f"to the included endpoint {upper}."
            ),
            "x": [lo, hi],
            "y": [-1, 1],
            "xLabel": "x (domain of inverse)",
            "yLabel": "0",
            "paths": [
                {
                    "label": "Range of f / domain of inverse",
                    "points": [[lower, 0], [upper, 0]],
                    "tone": "domain",
                }
            ],
            "points": [
                {"label": str(lower), "x": lower, "y": 0, "included": True},
                {"label": str(upper), "x": upper, "y": 0, "included": True},
            ],
        }
    )


def _extended_steps(version: str, params: ElementaryParams) -> list[dict[str, object]]:
    radius, center, height, signed_scale = _extended_shape(version, params)
    direction, scale = (1 if signed_scale > 0 else -1), abs(signed_scale)
    lower, upper = height - scale * radius, height
    source = rf"[{center},{center + radius}]" if direction > 0 else rf"[{center - radius},{center}]"
    original = (
        rf"{height}-\sqrt{{{radius**2}-(x-{center})^2}}"
        if scale == 1
        else rf"{height}-{scale}\sqrt{{{radius**2}-(x-{center})^2}}"
    )
    inverse = (
        rf"{center}+\sqrt{{{radius**2}-({height}-x)^2}}"
        if direction > 0
        else rf"{center}-\sqrt{{{radius**2}-\left(\frac{{{height}-x}}{{{scale}}}\right)^2}}"
    )
    if direction > 0:
        range_rule = {
            "title": "Range from endpoint values",
            "latex": rf"f({center})={lower},\quad f({center + radius})={upper}",
            "explanation": (
                "The arc is continuous, so it takes every value between its endpoint values."
            ),
        }
        isolate = (
            rf"y={height}-\sqrt{{{radius**2}-(x-{center})^2}}"
            rf"\Longrightarrow\sqrt{{{radius**2}-(x-{center})^2}}={height}-y\ge0"
        )
        both_roots = (
            rf"(x-{center})^2={radius**2}-({height}-y)^2"
            rf"\Longrightarrow x={center}\pm\sqrt{{{radius**2}-({height}-y)^2}}"
        )
        selected = rf"x\ge{center}\Longrightarrow x={center}+\sqrt{{{radius**2}-({height}-y)^2}}"
        identity = rf"f^{{-1}}(f(x))={center}+|x-{center}|=x\quad(x\in D_f)"
        branch_rule = {
            "title": "Select the right branch",
            "latex": rf"x\in[{center},{center + radius}]\Longrightarrow x-{center}\ge0",
            "explanation": (
                "The input is at or to the right of the circle's center, so "
                "choose the positive root."
            ),
        }
    else:
        range_rule = {
            "title": "Range from endpoint values",
            "latex": rf"f({center})={lower},\quad f({center - radius})={upper}",
            "explanation": (
                "The arc is continuous, so it takes every value between its endpoint values."
            ),
        }
        isolate = (
            rf"y={height}-{scale}\sqrt{{{radius**2}-(x-{center})^2}}"
            rf"\Longrightarrow\sqrt{{{radius**2}-(x-{center})^2}}="
            rf"\frac{{{height}-y}}{{{scale}}}\ge0"
        )
        both_roots = (
            rf"(x-{center})^2={radius**2}-\left(\frac{{{height}-y}}{{{scale}}}\right)^2"
            rf"\Longrightarrow x={center}\pm\sqrt{{{radius**2}-"
            rf"\left(\frac{{{height}-y}}{{{scale}}}\right)^2}}"
        )
        selected = (
            rf"x\le{center}\Longrightarrow"
            rf"x={center}-\sqrt{{{radius**2}-\left(\frac{{{height}-y}}{{{scale}}}\right)^2}}"
        )
        identity = rf"f^{{-1}}(f(x))={center}-|x-{center}|=x\quad(x\in D_f)"
        branch_rule = {
            "title": "Select the left branch",
            "latex": rf"x\in[{center - radius},{center}]\Longrightarrow x-{center}\le0",
            "explanation": (
                "The input is at or to the left of the circle's center, so "
                "choose the negative root."
            ),
        }
    return [
        {
            "say": "Read the shifted arc and its stated interval.",
            "latex": rf"f(x)={original},\quad D_f={source}",
            "visual": _extended_plot(version, params, include_inverse=False),
        },
        {
            "say": "Find the range from the square-root bounds.",
            "latex": (
                rf"0\le{scale}\sqrt{{{radius**2}-(x-{center})^2}}"
                rf"\le{scale * radius}\Longrightarrow R_f=[{lower},{upper}]"
            ),
            "rules": [range_rule],
        },
        {
            "say": "Isolate the radical and keep its sign condition.",
            "latex": isolate,
            "rules": [
                {
                    "title": "Square-root condition",
                    "latex": rf"{height}-y\ge0\Longrightarrow y\le{height}",
                    "explanation": (
                        "A square root is nonnegative. This condition is required before squaring."
                    ),
                }
            ],
        },
        {
            "say": "Square and solve for both possible inputs.",
            "latex": both_roots,
            "rules": [
                {
                    "title": "Check after squaring",
                    "latex": r"z^2=t\Longrightarrow z=\pm\sqrt{t}",
                    "explanation": (
                        "Squaring gives two algebraic roots. Only one lies on the stated interval."
                    ),
                }
            ],
        },
        {
            "say": "Choose the root on the original interval.",
            "latex": selected,
            "rules": [branch_rule],
            "visual": _extended_plot(version, params, include_inverse=True),
        },
        {
            "say": "Swap input and output to write the inverse.",
            "latex": rf"f^{{-1}}(x)={inverse}",
        },
        {
            "say": "Read the inverse domain and range.",
            "latex": rf"D_{{f^{{-1}}}}=R_f=[{lower},{upper}],\quad R_{{f^{{-1}}}}=D_f={source}",
            "visual": _extended_domain_line(version, params),
        },
        {
            "say": "Check both inverse identities on their domains.",
            "latex": rf"f(f^{{-1}}(x))=x\quad(x\in[{lower},{upper}]),\quad {identity}",
            "rules": [
                {
                    "title": "Inverse identities",
                    "latex": r"f(f^{-1}(y))=y\quad\text{and}\quad f^{-1}(f(x))=x",
                    "explanation": (
                        "The first follows by substitution. The branch condition "
                        "gives the sign needed for the second."
                    ),
                }
            ],
        },
    ]


def inverse_semicircle_steps(record: dict[str, object]) -> list[dict[str, object]] | None:
    """Derive the full range, correct inverse branch and both identities."""
    resolved = _resolve(record)
    if resolved is None:
        return None
    version, params = resolved
    if version != VERSION:
        return _extended_steps(version, params)
    a, b = params.a, params.b
    lower = b - a
    return [
        {
            "say": "Use the stated quarter-circle arc.",
            "latex": rf"D_f=[-{a},0],\quad f(x)={b}-\sqrt{{{a**2}-x^2}}",
            "rules": [
                {
                    "title": "The branch is one-to-one",
                    "latex": (
                        r"f(x)=b-\sqrt{a^2-x^2},\quad a>0,\quad D_f=[-a,0],\quad "
                        r"x_1<x_2\le0\Longrightarrow x_1^2>x_2^2\Longrightarrow f(x_1)>f(x_2)"
                    ),
                    "explanation": (
                        "For f(x) = b - sqrt(a^2 - x^2), the square root increases from "
                        "0 to a as x moves from -a to 0. Therefore f decreases from "
                        "b to b - a, so each output has one input."
                    ),
                }
            ],
        },
        {
            "say": "Find the full range.",
            "latex": (
                rf"0\le\sqrt{{{a**2}-x^2}}\le{a}\quad\Longrightarrow\quad "
                rf"{lower}\le f(x)\le{b},\quad f(-{a})={b},\quad f(0)={lower}"
            ),
            "rules": [
                {
                    "title": "Bounds and attained endpoints",
                    "latex": rf"-{a}\le x\le0\Longrightarrow0\le{a**2}-x^2\le{a**2}",
                    "explanation": (
                        f"Both endpoint values occur: x = -{a} gives {b}, and x = 0 gives {lower}."
                    ),
                }
            ],
        },
        {
            "say": "Show that every value in the interval occurs.",
            "latex": (
                rf"{lower}\le y\le{b}\Longrightarrow t={b}-y\in[0,{a}],\quad "
                rf"x=-\sqrt{{{a**2}-t^2}}\in[-{a},0],\quad f(x)={b}-t=y"
            ),
            "rules": [
                {
                    "title": "Construct an input for each output",
                    "latex": (
                        rf"0\le t\le{a}\Longrightarrow0\le{a**2}-t^2\le{a**2},\quad "
                        rf"{a**2}-x^2=t^2"
                    ),
                    "explanation": (
                        "Since t is nonnegative, sqrt(t^2) = t. Thus x is real and "
                        f"in [-{a},0]; substitution gives {b} - t = y."
                    ),
                }
            ],
        },
        {
            "say": "Solve for the original input.",
            "latex": (
                rf"y={b}-\sqrt{{{a**2}-x^2}}\Longrightarrow"
                rf"{b}-y=\sqrt{{{a**2}-x^2}}\ge0\Longrightarrow"
                rf"x^2={a**2}-({b}-y)^2"
            ),
            "rules": [
                {
                    "title": "Keep the square-root condition",
                    "latex": rf"{b}-y\ge0,\quad {a**2}-({b}-y)^2\ge0",
                    "explanation": f"These conditions give {lower} ≤ y ≤ {b}. "
                    "The square equation alone does not yet select the original input.",
                }
            ],
        },
        {
            "say": "Choose the root on the original interval.",
            "latex": rf"x\le0\quad\Longrightarrow\quad x=-\sqrt{{{a**2}-({b}-y)^2}}",
            "rules": [
                {
                    "title": "Use the original domain",
                    "latex": rf"x\in[-{a},0]\Longrightarrow x\le0",
                    "explanation": (
                        "The positive root is outside the domain except at x = 0. "
                        "The negative root stays on the stated branch."
                    ),
                }
            ],
            "visual": _inverse_graph(params),
        },
        {
            "say": "Read the inverse domain and range.",
            "latex": (
                rf"f^{{-1}}(x)=-\sqrt{{{a**2}-({b}-x)^2}},\quad "
                rf"D_{{f^{{-1}}}}=R_f=[{lower},{b}],\quad "
                rf"R_{{f^{{-1}}}}=D_f=[-{a},0]"
            ),
            "visual": _inverse_domain_line(params),
        },
        {
            "say": "Check both inverse identities.",
            "latex": (
                rf"f(f^{{-1}}(x))=x\quad(x\in[{lower},{b}]),\quad "
                rf"f^{{-1}}(f(x))=-|x|=x\quad(x\in[-{a},0])"
            ),
            "rules": [
                {
                    "title": "Inverse identities on their domains",
                    "latex": (
                        rf"\sqrt{{({b}-x)^2}}={b}-x\quad\text{{and}}\quad"
                        r"-\sqrt{x^2}=x\quad(x\le0)"
                    ),
                    "explanation": (
                        f"On the inverse domain x ≤ {b}, so the first square root equals "
                        f"{b} - x. "
                        "On the original domain x ≤ 0, so -|x| = x."
                    ),
                }
            ],
        },
    ]
