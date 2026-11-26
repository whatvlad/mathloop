"""Reveal-time derivation and graphs for the frozen single-composition task."""

from __future__ import annotations

import math
from typing import Any, cast

import sympy as sp

from app.engine import practice as engine
from app.engine.answers.computational import OrderedAnswer, RealSetAnswer
from app.engine.answers.domain_formula import DomainFormulaAnswer
from app.engine.codes import parse_code
from app.engine.generators._elementary_common import ElementaryParams
from app.engine.generators.analysis_one import AnalysisOneParams
from app.engine.generators.elementary import build_form
from app.visuals.plot2d import validate_plot

VERSION = "analysis1-composition-v1"
ADVANCED_VERSION = "elementary-composition-three-function-v1"
MIDDLE_TEMPLATES = {
    "elementary-composition-reciprocal-square-v1": "composition-reciprocal-square",
    "elementary-composition-root-power-v1": "composition-root-power",
}
X = sp.Symbol("x", real=True)


def _signed_tex(value: int) -> str:
    return rf"+{value}" if value > 0 else rf"-{abs(value)}" if value < 0 else ""


def _params(record: dict[str, object]) -> AnalysisOneParams | None:
    if record.get("generator_version") != VERSION:
        return None
    if set(record) != {"generator_version", "code"} or not isinstance(record["code"], str):
        raise ValueError("Invalid composition problem record")
    registry = engine._registry()
    code = parse_code(record["code"], registry)
    generator = registry.get_code(code.prefix, code.version)
    if generator.version != VERSION:
        raise ValueError("Composition version differs from its code")
    return cast(AnalysisOneParams, generator.draw(code.seed))


def _middle_params(record: dict[str, object]) -> tuple[str, ElementaryParams] | None:
    version = record.get("generator_version")
    if version not in MIDDLE_TEMPLATES:
        return None
    if set(record) != {"generator_version", "code"} or not isinstance(record["code"], str):
        raise ValueError("Invalid composition problem record")
    registry = engine._registry()
    code = parse_code(record["code"], registry)
    generator = registry.get_code(code.prefix, code.version)
    if generator.version != version:
        raise ValueError("Composition version differs from its code")
    return str(version), cast(ElementaryParams, generator.draw(code.seed))


def _advanced_params(record: dict[str, object]) -> ElementaryParams | None:
    if record.get("generator_version") != ADVANCED_VERSION:
        return None
    if set(record) != {"generator_version", "code"} or not isinstance(record["code"], str):
        raise ValueError("Invalid composition problem record")
    registry = engine._registry()
    code = parse_code(record["code"], registry)
    generator = registry.get_code(code.prefix, code.version)
    if generator.version != ADVANCED_VERSION:
        raise ValueError("Composition version differs from its code")
    return cast(ElementaryParams, generator.draw(code.seed))


def _middle_functions(template: str, params: ElementaryParams) -> tuple[sp.Expr, sp.Expr]:
    a, b, variant = params.a, params.b, params.variant
    if template == "composition-reciprocal-square":
        shift = (variant % 3 - 1) * b
        return sp.Integer(a) / X, X**2 + shift
    return sp.sqrt(a * X), b * X**4


def _middle_graph(template: str, params: ElementaryParams) -> dict[str, Any]:
    a, b, variant = params.a, params.b, params.variant
    if template == "composition-reciprocal-square":
        shift = (variant % 3 - 1) * b
        y_limit = max(12, 9 + abs(shift))
        magnitudes = [3 * (index / 60) ** 2 for index in range(1, 61)]
        left = [[-x, -a / x] for x in magnitudes if a / x <= y_limit]
        right = [[x, a / x] for x in magnitudes if a / x <= y_limit]
        inner = [[x / 10, (x / 10) ** 2 + shift] for x in range(-30, 31)]
        y_range = [-y_limit, y_limit]
        paths = [
            {"label": "Given f left branch", "points": left, "tone": "given"},
            {"label": "Given f right branch", "points": right, "tone": "given"},
            {"label": "Given g(x)", "points": inner, "tone": "given-secondary"},
        ]
    else:
        outer = [[x / 10, math.sqrt(a * (x / 10))] for x in range(0, 16)]
        inner = [[x / 10, b * (x / 10) ** 4] for x in range(-15, 16) if b * (x / 10) ** 4 <= 6]
        y_range = [0, 6]
        paths = [
            {"label": "Given f(x)", "points": outer, "tone": "given"},
            {"label": "Given g(x)", "points": inner, "tone": "given-secondary"},
        ]
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "title": "Given functions f and g",
            "description": (
                "Labels identify the given f and g graphs. Axes show x and function values."
            ),
            "x": [-1.5, 1.5] if template == "composition-root-power" else [-3, 3],
            "y": y_range,
            "xLabel": "x",
            "yLabel": "Function value",
            "paths": paths,
            "points": [],
        }
    )


def _advanced_prompt_graph(params: ElementaryParams) -> dict[str, Any]:
    a, b, c = params.a, params.b, params.c
    d = a + params.variant % 2
    f_left: list[list[float]] = []
    f_right: list[list[float]] = []
    for index in range(-40, 41):
        value = index * 0.15
        if abs(value - d) < 0.15:
            continue
        y = 1 / (value - d)
        if -8 <= y <= 8:
            (f_left if value < d else f_right).append([value, y])
    g_path = [[index / 10, math.sqrt(b * index / 10)] for index in range(0, 51)]
    h_path = [[index / 10, (index / 10) ** 2 - c] for index in range(-30, 31)]
    paths = [
        {"label": "Given f(v) left branch", "points": f_left, "tone": "given"},
        {"label": "Given f(v) right branch", "points": f_right, "tone": "given"},
        {"label": "Given g(u)", "points": g_path, "tone": "given-secondary"},
        {"label": "Given h(x)", "points": h_path, "tone": "given-tertiary"},
    ]
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "title": "Given functions f, g and h",
            "description": "Each curve is given. Inputs are v for f, u for g and x for h.",
            "x": [-6, 6],
            "y": [-8, 8],
            "xLabel": "Input (v, u or x)",
            "yLabel": "Function value",
            "paths": paths,
            "points": [],
        }
    )


def _advanced_composite_graph(params: ElementaryParams) -> dict[str, Any]:
    a, b, c = params.a, params.b, params.c
    d = a + params.variant % 2
    boundary = math.sqrt(c)
    excluded = math.sqrt(c + d**2 / b)
    gap = min(0.04, (excluded - boundary) / 4)
    lo, hi = -6.0, 6.0
    intervals = (
        (lo, -excluded - gap),
        (-excluded + gap, -boundary),
        (boundary, excluded - gap),
        (excluded + gap, hi),
    )
    paths = []
    for index, (start, end) in enumerate(intervals, 1):
        points = []
        samples = min(43, max(2, math.ceil((end - start) / 0.08)))
        for step in range(samples + 1):
            x = start + (end - start) * step / samples
            radicand = x * x - c
            if radicand < 0:
                continue
            y = 1 / (math.sqrt(b * radicand) - d)
            if -8 <= y <= 8:
                points.append([x, y])
        if len(points) >= 2:
            paths.append(
                {
                    "label": (
                        f"F(x) {'left' if index == 1 else 'right'} outer branch"
                        if index in {1, 4}
                        else f"F(x) {'left' if index == 2 else 'right'} inner branch"
                    ),
                    "points": points,
                    "tone": "active",
                }
            )
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "title": "Constructed function F(x)",
            "description": (
                "F(x)=f(g(h(x))). Gaps show excluded inputs and the square-root boundary."
            ),
            "x": [-6, 6],
            "y": [-8, 8],
            "xLabel": "x",
            "yLabel": "F(x)",
            "paths": paths,
            "points": [
                {
                    "label": f"-{sp.sqrt(c)}",
                    "x": -boundary,
                    "y": -1 / d,
                    "included": True,
                    "tone": "active",
                },
                {
                    "label": str(sp.sqrt(c)),
                    "x": boundary,
                    "y": -1 / d,
                    "included": True,
                    "tone": "active",
                },
            ],
        }
    )


def _advanced_domain_line(params: ElementaryParams) -> dict[str, Any]:
    d = params.a + params.variant % 2
    boundary = math.sqrt(params.c)
    excluded_sq = sp.Rational(params.c * params.b + d**2, params.b)
    excluded = float(sp.sqrt(excluded_sq))
    label_limit = excluded + 0.3
    lo, hi = -label_limit, label_limit
    root_c_label = (
        str(math.isqrt(params.c)) if math.isqrt(params.c) ** 2 == params.c else f"sqrt({params.c})"
    )
    root_total_label = str(sp.sqrt(excluded_sq)).replace("*", "")
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Domain of F(x)",
            "description": (
                "Allowed x-values are shaded. Filled boundaries count. Open poles are excluded."
            ),
            "x": [lo, hi],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Allowed inputs",
            "paths": [
                {
                    "label": "Allowed x-values",
                    "points": [[-excluded, 0], [lo, 0]],
                    "tone": "domain",
                    "arrow": True,
                },
                {
                    "label": "Allowed x-values",
                    "points": [[-excluded, 0], [-boundary, 0]],
                    "tone": "domain",
                },
                {
                    "label": "Allowed x-values",
                    "points": [[boundary, 0], [excluded, 0]],
                    "tone": "domain",
                },
                {
                    "label": "Allowed x-values",
                    "points": [[excluded, 0], [hi, 0]],
                    "tone": "domain",
                    "arrow": True,
                },
            ],
            "points": [
                {
                    "label": f"-{root_c_label}",
                    "x": -boundary,
                    "y": 0,
                    "included": True,
                    "tone": "domain",
                    "labelOffset": [7, -42],
                },
                {
                    "label": f"-{root_total_label}",
                    "x": -excluded,
                    "y": 0,
                    "included": False,
                    "tone": "domain",
                    "labelOffset": [7, -7],
                },
                {
                    "label": root_c_label,
                    "x": boundary,
                    "y": 0,
                    "included": True,
                    "tone": "domain",
                    "labelOffset": [7, -42],
                },
                {
                    "label": root_total_label,
                    "x": excluded,
                    "y": 0,
                    "included": False,
                    "tone": "domain",
                    "labelOffset": [7, -7],
                },
            ],
        }
    )


def _advanced_steps(params: ElementaryParams) -> list[dict[str, Any]]:
    task = build_form("composition-three-function", params.a, params.b, params.c, params.variant)
    answer = cast(OrderedAnswer, task.answer)
    a, b, c = params.a, params.b, params.c
    d = a + params.variant % 2
    b_tex = "" if b == 1 else str(b)
    radicand = rf"{b_tex}(x^2-{c})" if b != 1 else rf"x^2-{c}"
    root_c = sp.latex(sp.sqrt(c))
    root_total = sp.latex(sp.sqrt(sp.Rational(c * b + d**2, b)))
    return [
        {
            "say": "Apply the functions from the inside outward.",
            "latex": rf"h(x)=x^2-{c},\quad g(u)=\sqrt{{{b_tex}u}},\quad f(v)=\frac{{1}}{{v-{d}}}",
            "rules": [
                {
                    "title": "Composition order",
                    "latex": r"f(g(h(x)))",
                    "explanation": (
                        "Start with h at x, pass that result to g, then pass the result to f."
                    ),
                }
            ],
        },
        {
            "say": "Build the inner two-function composition.",
            "latex": rf"g(h(x))=\sqrt{{{radicand}}}",
            "rules": [
                {
                    "title": "Square-root condition",
                    "latex": rf"{radicand}\ge0\iff x\le-{root_c}\text{{ or }}x\ge{root_c}",
                    "explanation": (
                        f"The input of g must be nonnegative. Since {b} is positive, "
                        "x lies on one of the two outer rays."
                    ),
                }
            ],
        },
        {
            "say": "Substitute that result into the outer function.",
            "latex": rf"F(x)=f(g(h(x)))=\frac{{1}}{{\sqrt{{{radicand}}}-{d}}}",
            "rules": [
                {
                    "title": "Keep the denominator restriction",
                    "latex": rf"\sqrt{{{radicand}}}-{d}\ne0",
                    "explanation": (
                        f"The reciprocal function is undefined when its input equals {d}."
                    ),
                }
            ],
        },
        {
            "say": "Find and remove the inputs that make the denominator zero.",
            "latex": (
                rf"\sqrt{{{radicand}}}={d}\iff "
                rf"x^2={sp.latex(sp.Rational(c * b + d**2, b))}\iff x=\pm {root_total}"
            ),
            "rules": [
                {
                    "title": "Solve only on the square-root domain",
                    "latex": rf"x=\pm {root_total};\quad |x|\ge {root_c}",
                    "explanation": (
                        "Both excluded values satisfy the square-root condition, "
                        "so remove them from the allowed rays."
                    ),
                }
            ],
            "visual": _advanced_composite_graph(params),
        },
        {
            "say": "Mark the included boundaries and excluded poles.",
            "latex": (
                rf"D_F=(-\infty,-{root_c}]\cup[{root_c},\infty)"
                rf"\setminus\{{-{root_total},{root_total}\}}"
            ),
            "visual": _advanced_domain_line(params),
        },
        {"say": "Record the composite and its complete domain.", "latex": answer.latex()},
    ]


def _middle_domain_explanation(template: str, params: ElementaryParams, label: str) -> str:
    if template == "composition-reciprocal-square":
        shift = (params.variant % 3 - 1) * params.b
        if label == "FF":
            return (
                f"The inner reciprocal requires x ≠ 0. Its value {params.a}/x is never zero, "
                "so the outer reciprocal adds no new exclusion."
            )
        if label == "FG":
            if shift > 0:
                return f"The denominator x² + {shift} is positive for every real x."
            magnitude = -shift
            root = math.isqrt(magnitude)
            root_text = str(root) if root * root == magnitude else f"√{magnitude}"
            denominator = "x²" if shift == 0 else f"x² - {magnitude}"
            roots = "x = 0" if shift == 0 else f"x = ±{root_text}"
            return f"Require {denominator} ≠ 0, so exclude {roots}."
        if label == "GF":
            return (
                "The inner reciprocal requires x ≠ 0. "
                "The outer function g accepts every real input."
            )
        return "The outer function g accepts every real input, so all real x are allowed."
    if label in {"FF", "GF"}:
        return (
            (
                "The inner square root requires x ≥ 0. Its output is nonnegative, so the "
                "outer square root is also defined."
            )
            if label == "FF"
            else (
                "The inner square root requires x ≥ 0; the outer fourth power accepts every "
                "real input."
            )
        )
    if label == "FG":
        return (
            "The inner fourth power is nonnegative, so the outer square root accepts every real x."
        )
    return "Both fourth powers accept every real input, so all real x are allowed."


def _middle_domain_diagram(template: str, params: ElementaryParams) -> dict[str, Any]:
    lo, hi = -6.0, 6.0
    rows = {"FF": 4.0, "FG": 3.0, "GF": 2.0, "GG": 1.0}
    if template == "composition-reciprocal-square":
        shift = (params.variant % 3 - 1) * params.b
        roots = math.sqrt(-shift) if shift < 0 else 0.0
        domains: dict[str, list[tuple[float | None, float | None, bool, bool]]] = {
            "FF": [(None, 0.0, True, True), (0.0, None, True, True)],
            "FG": (
                [(None, -roots, True, True), (-roots, roots, True, True), (roots, None, True, True)]
                if shift < 0
                else [(None, 0.0, True, True), (0.0, None, True, True)]
                if shift == 0
                else [(None, None, True, True)]
            ),
            "GF": [(None, 0.0, True, True), (0.0, None, True, True)],
            "GG": [(None, None, True, True)],
        }
    else:
        domains = {
            "FF": [(0.0, None, False, True)],
            "FG": [(None, None, True, True)],
            "GF": [(0.0, None, False, True)],
            "GG": [(None, None, True, True)],
        }
    paths: list[dict[str, Any]] = []
    points: list[dict[str, Any]] = []
    for name, intervals in domains.items():
        y = rows[name]
        if intervals == [(None, None, True, True)]:
            paths.append(
                {"label": f"{name} all real x", "points": [[lo, y], [hi, y]], "tone": "active"}
            )
            continue
        for start, end, left_open, right_open in intervals:
            x1 = lo if start is None else start
            x2 = hi if end is None else end
            left_infinite, right_infinite = start is None, end is None
            label = (
                f"{name} left ray"
                if left_infinite
                else f"{name} right ray"
                if right_infinite
                else f"{name} middle interval"
            )
            vertices = [[x1, y], [x2, y]]
            if left_infinite:
                vertices.reverse()
            paths.append(
                {
                    "label": label,
                    "points": vertices,
                    "tone": "active",
                    "arrow": left_infinite or right_infinite,
                }
            )
            for value, included in (
                (start, not left_open),
                (end, not right_open),
            ):
                if value is None:
                    continue
                key = (name, float(value), included)
                if any((p["row"], p["x"], p["included"]) == key for p in points):
                    continue
                if abs(float(value)) < 1e-12:
                    value_label = "0"
                elif template == "composition-reciprocal-square" and name == "FG" and shift < 0:
                    root = math.isqrt(-shift)
                    text_value = str(root) if root * root == -shift else f"sqrt({-shift})"
                    value_label = f"{'-' if value < 0 else ''}{text_value}"
                else:
                    value_label = str(int(value)) if float(value).is_integer() else f"{value:.3g}"
                points.append(
                    {
                        "row": name,
                        "label": f"{name} {value_label}",
                        "x": float(value),
                        "y": y,
                        "included": included,
                        "tone": "domain",
                    }
                )
    for point in points:
        point.pop("row")
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "title": "Allowed inputs for each composition",
            "description": (
                "Rows 4 to 1 are FF, FG, GF and GG. Filled dots count and open dots do not. "
                "Arrows mark rays. Full rows mean all real x."
            ),
            "x": [lo, hi],
            "y": [0.0, 5.0],
            "xLabel": "x",
            "yLabel": "Composition",
            "paths": paths,
            "points": points,
        }
    )


def _middle_steps(version: str, params: ElementaryParams) -> list[dict[str, Any]]:
    template = MIDDLE_TEMPLATES[version]
    f, g = _middle_functions(template, params)
    labels = ("FF", "FG", "GF", "GG")
    built = build_form(template, params.a, params.b, params.c, params.variant)
    answer = cast(OrderedAnswer, built.answer)
    formula_answers = cast(tuple[DomainFormulaAnswer, ...], answer.components[::2])
    domains = cast(tuple[RealSetAnswer, ...], answer.components[1::2])
    if template == "composition-reciprocal-square":
        shift = (params.variant % 3 - 1) * params.b
        inner_tex = sp.latex(X**2 + shift)
        substitutions = [
            rf"FF(x)=f(f(x))=\frac{{{params.a}}}{{\frac{{{params.a}}}{{x}}}}",
            rf"FG(x)=f(g(x))=\frac{{{params.a}}}{{{inner_tex}}}",
            rf"GF(x)=g(f(x))=\left(\frac{{{params.a}}}{{x}}\right)^2{_signed_tex(shift)}",
            rf"GG(x)=g(g(x))=\left({inner_tex}\right)^2{_signed_tex(shift)}",
        ]
    else:
        a_scale_tex = "" if params.a == 1 else sp.latex(sp.sqrt(params.a))
        b_tex = "" if params.b == 1 else str(params.b)
        inner_root_tex = rf"{a_scale_tex}\sqrt{{x}}" if a_scale_tex else r"\sqrt{x}"
        inner_power_tex = rf"{b_tex}x^4" if b_tex else r"x^4"

        def apply_f(inner: str) -> str:
            return rf"{a_scale_tex}\sqrt{{{inner}}}" if a_scale_tex else rf"\sqrt{{{inner}}}"

        def apply_g(inner: str) -> str:
            return rf"{b_tex}\left({inner}\right)^4" if b_tex else rf"\left({inner}\right)^4"

        substitutions = [
            rf"FF(x)=f(f(x))={apply_f(inner_root_tex)}",
            rf"FG(x)=f(g(x))={apply_f(inner_power_tex)}",
            rf"GF(x)=g(f(x))={apply_g(inner_root_tex)}",
            rf"GG(x)=g(g(x))={apply_g(inner_power_tex)}",
        ]
    definitions = rf"f(x)={sp.latex(f)},\quad g(x)={sp.latex(g)}"
    simplified = [
        rf"{name}(x)={sp.latex(component.expected)}"
        for name, component in zip(labels, formula_answers, strict=True)
    ]
    domain_rows = [
        rf"D_{{{name}}}={sp.latex(domain.expected)}"
        for name, domain in zip(labels, domains, strict=True)
    ]
    domain_visual = _middle_domain_diagram(template, params)
    return [
        {
            "say": "Identify the functions and the composition order.",
            "latex": definitions,
            "rules": [
                {
                    "title": "Order in a composition",
                    "latex": r"(f\circ g)(x)=f(g(x))",
                    "explanation": "Apply the function nearest x first, then move outward.",
                }
            ],
        },
        {
            "say": "Substitute the full inner expression in each composition.",
            "latex": r"\begin{aligned}" + r"\\".join(substitutions) + r"\end{aligned}",
            "rules": [
                {
                    "title": f"Composition order: {name}",
                    "latex": substitutions[index],
                    "explanation": (
                        "Replace the outer function's input with the complete inner "
                        f"expression for {name}."
                    ),
                }
                for index, name in enumerate(labels)
            ],
        },
        {
            "say": "Simplify each expression, but keep its original restrictions.",
            "latex": r"\begin{aligned}" + r"\\".join(simplified) + r"\end{aligned}",
            "rules": [
                {
                    "title": "Simplify without changing the domain",
                    "latex": r"D_{f\circ g}=\{x\in D_g:g(x)\in D_f\}",
                    "explanation": (
                        "A simplification can hide a value excluded by an earlier denominator "
                        "or square-root condition. Keep those restrictions."
                    ),
                }
            ],
        },
        {
            "say": "Apply the domain conditions in the same order.",
            "latex": r"\begin{aligned}" + r"\\".join(domain_rows) + r"\end{aligned}",
            "rules": [
                {
                    "title": f"Domain of {name}",
                    "latex": rf"D_{{{name}}}={sp.latex(domain.expected)}",
                    "explanation": _middle_domain_explanation(template, params, name),
                }
                for name, domain in zip(labels, domains, strict=True)
            ],
            "visual": domain_visual,
        },
        {
            "say": "Record every expression with its full domain.",
            "latex": answer.latex(),
        },
    ]


def _inner_path(c: int) -> list[list[float]]:
    return [[x / 10, (x / 10) ** 2 + c] for x in range(-30, 31)]


def composition_prompt_visual(record: dict[str, object]) -> dict[str, Any] | None:
    """Show the given functions without revealing any composite result."""
    params = _params(record)
    if params is not None:
        c = params.form.c
        return validate_plot(
            {
                "kind": "plot2d",
                "version": 1,
                "title": "Given inner function",
                "description": "Given inner function g(x). Axes show x and g(x).",
                "x": [-3, 3],
                "y": [-1, c + 10],
                "xLabel": "x",
                "yLabel": "g(x)",
                "paths": [
                    {
                        "label": "Given inner function g(x)",
                        "points": _inner_path(c),
                        "tone": "given",
                    }
                ],
                "points": [],
            }
        )
    middle = _middle_params(record)
    if middle is not None:
        return _middle_graph(MIDDLE_TEMPLATES[middle[0]], middle[1])
    advanced = _advanced_params(record)
    return None if advanced is None else _advanced_prompt_graph(advanced)


def _composition_visual(params: AnalysisOneParams) -> dict[str, Any]:
    a, b, c = params.form.a, params.form.b, params.form.c
    inner = _inner_path(c)
    composite = [[x, a * y + b] for x, y in inner]
    high = max(c + 9, a * (c + 9) + b) + 1
    vertices = [
        {"label": "g", "x": 0, "y": c, "included": True, "tone": "given"},
        {
            "label": "f(g)",
            "x": 0,
            "y": a * c + b,
            "included": True,
            "tone": "active",
        },
    ]
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "title": "Inner and composed functions",
            "description": "The curves are g and f(g). Marked points are their vertices.",
            "x": [-3, 3],
            "y": [-1, high],
            "xLabel": "x",
            "yLabel": "Function value",
            "paths": [
                {"label": "Given inner function g(x)", "points": inner, "tone": "given"},
                {"label": "Composite f(g(x))", "points": composite, "tone": "active"},
            ],
            "points": vertices,
        }
    )


def composition_steps(record: dict[str, object]) -> list[dict[str, Any]] | None:
    """Reveal complete compositions while preserving their exact domains."""
    params = _params(record)
    if params is None:
        middle = _middle_params(record)
        if middle is not None:
            return _middle_steps(*middle)
        advanced = _advanced_params(record)
        return None if advanced is None else _advanced_steps(advanced)
    a, b, c = params.form.a, params.form.b, params.form.c
    coefficient = "" if a == 1 else str(a)
    expanded = rf"x^2+{a * c + b}" if a == 1 else rf"{a}x^2+{a * c + b}"
    return [
        {
            "say": "Apply the inner function first.",
            "latex": r"(f\circ g)(x)=f(g(x))",
            "rules": [
                {
                    "title": "Order in a composition",
                    "latex": r"u=g(x)\quad\longmapsto\quad f(u)",
                    "explanation": "Evaluate g at x, then use that output as the input to f.",
                }
            ],
        },
        {
            "say": "Substitute into the outer function.",
            "latex": (
                rf"\begin{{gathered}}f(g(x))={coefficient}g(x)+{b}\\"
                rf"={coefficient}(x^2+{c})+{b}\end{{gathered}}"
            ),
            "rules": [
                {
                    "title": "Replace the input of f with all of g(x)",
                    "latex": r"f(u)=au+b,\quad u=g(x)=x^2+c\Longrightarrow f(g(x))=a g(x)+b",
                    "explanation": (
                        "The complete expression g(x) replaces the input variable of the outer "
                        "function."
                    ),
                }
            ],
        },
        {
            "say": "Expand and simplify.",
            "latex": rf"f(g(x))={expanded}",
            "rules": [
                {
                    "title": "Distribute the coefficient",
                    "latex": r"a(x^2+c)+b=ax^2+ac+b",
                    "explanation": (
                        "The coefficient is 1, so the quadratic term stays x squared. "
                        f"Then combine {a * c} and {b}."
                        if a == 1
                        else f"Distribute {a}, then combine the constants {a * c} and {b}."
                    ),
                }
            ],
            "visual": _composition_visual(params),
        },
        {
            "say": "State the composite domain.",
            "latex": r"D_{f\circ g}=\mathbb R",
            "rules": [
                {
                    "title": "Domain of a composition",
                    "latex": r"D_{f\circ g}=\{x\in D_g:g(x)\in D_f\}",
                    "explanation": (
                        "Here g is defined for every real x, and f accepts every real input. "
                        "Therefore every real x is allowed."
                    ),
                }
            ],
        },
    ]
