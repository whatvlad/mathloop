"""Reveal-time derivation for the frozen restricted-quadratic inverse exercise."""

from __future__ import annotations

from typing import Any

import sympy as sp

from app.engine import practice as engine
from app.engine.codes import parse_code
from app.engine.generators._elementary_common import ElementaryParams
from app.visuals.plot2d import validate_plot

VERSION = "elementary-inverse-quadratic-branch-v1"
MIDDLE_VERSION = "elementary-inverse-quadratic-scaled-branch-v1"
ADVANCED_VERSION = "elementary-inverse-quadratic-general-branch-v1"
VERSIONS = frozenset({VERSION, MIDDLE_VERSION, ADVANCED_VERSION})


def _resolve(record: dict[str, object]) -> tuple[str, ElementaryParams] | None:
    version = record.get("generator_version")
    if version not in VERSIONS:
        return None
    if set(record) != {"generator_version", "code"} or not isinstance(record["code"], str):
        raise ValueError("Invalid inverse-quadratic problem record")
    registry = engine._registry()
    code = parse_code(record["code"], registry)
    generator = registry.get_code(code.prefix, code.version)
    if generator.version != version:
        raise ValueError("Inverse-quadratic version differs from its code")
    return str(version), generator.draw(code.seed)


def _direction(params: ElementaryParams) -> int:
    return 1 if params.variant % 2 else -1


def _shape(version: str, params: ElementaryParams) -> tuple[sp.Expr, sp.Expr, sp.Expr]:
    if version == MIDDLE_VERSION:
        return sp.Integer(params.a), sp.Integer(params.b), sp.Integer(-params.c)
    coefficient = sp.Integer(params.a)
    vertex = -sp.Rational(params.b, 2 * params.a)
    minimum = sp.Rational(4 * params.a * params.c - params.b**2, 4 * params.a)
    return coefficient, vertex, minimum


def _extended_plot(
    version: str, params: ElementaryParams, *, include_inverse: bool
) -> dict[str, Any]:
    coefficient, vertex, minimum = _shape(version, params)
    direction = _direction(params)
    h, k, a = float(vertex), float(minimum), float(coefficient)
    ts = [3 * index / 48 for index in range(49)]
    branch = [[h + direction * t, a * t * t + k] for t in ts]
    extent = max(9.0, abs(h) + 4, abs(k) + 9 * a + 4)
    paths: list[dict[str, object]] = [
        {"label": "Given quadratic branch", "points": branch, "tone": "given", "arrow": True}
    ]
    if include_inverse:
        paths.extend(
            [
                {"label": "y = x", "points": [[v, v] for v in (-extent, extent)]},
                {
                    "label": "Inverse branch",
                    "points": [[y, x] for x, y in branch],
                    "tone": "active",
                    "arrow": True,
                },
            ]
        )
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "title": "Given restricted quadratic"
            if not include_inverse
            else "Function and inverse",
            "description": (
                f"Vertex ({sp.sstr(vertex)}, {sp.sstr(minimum)}). "
                f"The selected branch is {'right' if direction > 0 else 'left'} of the vertex."
            ),
            "x": [-extent, extent],
            "y": [-extent, extent],
            "xLabel": "x",
            "yLabel": "y",
            "paths": paths,
            "points": [
                {
                    "label": f"({sp.sstr(vertex)},{sp.sstr(minimum)})",
                    "x": h,
                    "y": k,
                    "included": True,
                }
            ],
        }
    )


def _extended_range_line(version: str, params: ElementaryParams) -> dict[str, Any]:
    _, _, endpoint = _shape(version, params)
    value = float(endpoint)
    lo, hi = value - 2, value + 7
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Range and inverse domain",
            "description": (
                f"The included endpoint is {sp.sstr(endpoint)}. Larger values are allowed."
            ),
            "x": [lo, hi],
            "y": [-1, 1],
            "xLabel": "y (range of f and domain of inverse)",
            "yLabel": "0",
            "paths": [
                {
                    "label": "Allowed values",
                    "points": [[value, 0], [hi - 0.25, 0]],
                    "tone": "domain",
                    "arrow": True,
                }
            ],
            "points": [{"label": sp.sstr(endpoint), "x": value, "y": 0, "included": True}],
        }
    )


def prompt_visual(record: dict[str, object]) -> dict[str, Any] | None:
    """Show only the given restricted function before the inverse is revealed."""
    resolved = _resolve(record)
    if resolved is None:
        return None
    version, params = resolved
    if version != VERSION:
        return _extended_plot(version, params, include_inverse=False)
    a, b, direction = params.a, params.b, _direction(params)
    side = "right" if direction > 0 else "left"
    extent = float(max(9, a + 5, b + 5))
    ts = [3 * i / 48 for i in range(49)]
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "title": "Given restricted quadratic",
            "description": f"Restricted {side} branch. Arrow shows continuation.",
            "x": [-extent, extent],
            "y": [-extent, extent],
            "xLabel": "x",
            "yLabel": "f(x)",
            "paths": [
                {
                    "label": f"Given {side} branch",
                    "points": [[a + direction * t, t * t - b] for t in ts],
                    "tone": "given",
                    "arrow": True,
                }
            ],
        }
    )


def _inverse_graph(params: ElementaryParams) -> dict[str, Any]:
    a, b, direction = params.a, params.b, _direction(params)
    extent = float(max(9, a + 5, b + 5))
    ts = [3 * i / 48 for i in range(49)]
    diagonal = [[-extent + 2 * extent * i / 48, -extent + 2 * extent * i / 48] for i in range(49)]
    branch = [[a + direction * t, t * t - b] for t in ts]
    inverse = [[t * t - b, a + direction * t] for t in ts]
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "title": "Function and inverse",
            "description": (
                "Reflection across y = x. "
                f"Function vertex ({a},{-b}). Inverse vertex ({-b},{a}). Both are included."
            ),
            "x": [-extent, extent],
            "y": [-extent, extent],
            "xLabel": "x",
            "yLabel": "y",
            "paths": [
                {"label": "Given function", "points": branch, "tone": "given", "arrow": True},
                {"label": "y = x", "points": diagonal},
                {"label": "Inverse function", "points": inverse, "tone": "active", "arrow": True},
            ],
            "points": [
                {
                    "label": f"({a},-{b})",
                    "x": a,
                    "y": -b,
                    "included": True,
                },
                {
                    "label": f"(-{b},{a})",
                    "x": -b,
                    "y": a,
                    "included": True,
                },
            ],
        }
    )


def _range_line(params: ElementaryParams) -> dict[str, Any]:
    endpoint = -params.b
    lo, hi = float(endpoint - 2), float(endpoint + 6)
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Range of f and domain of its inverse",
            "description": (
                f"Allowed output values y start at the included endpoint {endpoint} "
                "and continue to the right."
            ),
            "x": [lo, hi],
            "y": [-1, 1],
            "xLabel": "y",
            "yLabel": "Range",
            "paths": [
                {
                    "label": "Range of f / domain of inverse",
                    "points": [[endpoint, 0], [hi - 0.25, 0]],
                    "tone": "domain",
                    "arrow": True,
                }
            ],
            "points": [
                {
                    "label": str(endpoint),
                    "x": endpoint,
                    "y": 0,
                    "included": True,
                    "tone": "domain",
                }
            ],
        }
    )


def _extended_steps(version: str, params: ElementaryParams) -> list[dict[str, object]]:
    coefficient, vertex, minimum = _shape(version, params)
    direction = _direction(params)
    branch = "+" if direction > 0 else "-"
    relation = r"\ge" if direction > 0 else r"\le"
    h, k, a = sp.latex(vertex), sp.latex(minimum), sp.latex(coefficient)
    domain = rf"[{h},\infty)" if direction > 0 else rf"(-\infty,{h}]"
    original = (
        rf"{params.a}\left(x-{params.b}\right)^2-{params.c}"
        if version == MIDDLE_VERSION
        else rf"{params.a}x^2+{params.b}x+{params.c}"
    )
    if version == MIDDLE_VERSION:
        root_y = rf"{params.b}{branch}\sqrt{{\frac{{y+{params.c}}}{{{params.a}}}}}"
        inverse = rf"{params.b}{branch}\sqrt{{\frac{{x+{params.c}}}{{{params.a}}}}}"
        solved = rf"y={original}\Longrightarrow(x-{params.b})^2=\frac{{y+{params.c}}}{{{params.a}}}"
        chosen = (
            rf"x-{params.b} {relation} 0\Longrightarrow"
            rf"x={params.b}{branch}\sqrt{{\frac{{y+{params.c}}}{{{params.a}}}}}"
        )
        range_proof = (
            rf"(x-{params.b})^2\ge0\Longrightarrow y\ge-{params.c};"
            rf"\quad x={params.b}{branch}\sqrt{{\frac{{y+{params.c}}}{{{params.a}}}}}"
        )
        identity = (
            rf"f^{{-1}}(f(x))={params.b}{branch}|x-{params.b}|=x"
            rf"\quad(x\in D_f)"
        )
        solve_say = "Divide by the positive leading coefficient before taking roots."
        solve_rule = {
            "title": "Divide by a positive coefficient",
            "latex": r"a(x-b)^2=y+c,\quad a>0\Longrightarrow(x-b)^2=\frac{y+c}{a}",
            "explanation": (
                "Division preserves the inequality and gives the quantity under the square root."
            ),
        }
    else:
        root_y = rf"{h}{branch}\sqrt{{\frac{{y-({k})}}{{{a}}}}}"
        inverse = rf"{h}{branch}\sqrt{{\frac{{x-({k})}}{{{a}}}}}"
        solved = (
            rf"y={params.a}x^2+{params.b}x+{params.c}"
            rf"\Longrightarrow y={params.a}(x-({h}))^2+({k})"
        )
        chosen = rf"x-{h} {relation} 0\Longrightarrow x={root_y}"
        range_proof = (
            rf"{params.a}(x-({h}))^2\ge0\Longrightarrow y\ge {k};"
            rf"\quad x={h}{branch}\sqrt{{\frac{{y-({k})}}{{{a}}}}}"
        )
        identity = rf"f^{{-1}}(f(x))={h}{branch}|x-({h})|=x\quad(x\in D_f)"
        solve_say = "Complete the square, then isolate the squared term."
        solve_rule = {
            "title": "Vertex form",
            "latex": r"ax^2+bx+c=a\left(x+\frac{b}{2a}\right)^2+c-\frac{b^2}{4a}",
            "explanation": (
                "The vertex is the turning point. Restricting to one side makes "
                "the quadratic one-to-one."
            ),
        }
    return [
        {
            "say": "Read the quadratic and its chosen monotone half-line.",
            "latex": rf"f(x)={original},\quad D_f={domain}",
            "visual": _extended_plot(version, params, include_inverse=False),
        },
        {"say": solve_say, "latex": solved, "rules": [solve_rule]},
        {
            "say": "Take both algebraic square-root branches.",
            "latex": (
                rf"x-{params.b}=\pm\sqrt{{\frac{{y+{params.c}}}{{{params.a}}}}}"
                if version == MIDDLE_VERSION
                else rf"x-{h}=\pm\sqrt{{\frac{{y-({k})}}{{{a}}}}}"
            ),
            "rules": [
                {
                    "title": "A square equation has two roots",
                    "latex": r"z^2=t,\quad t\ge0\Longrightarrow z=\pm\sqrt t",
                    "explanation": (
                        "Both signs solve the squared equation; the stated domain selects one."
                    ),
                }
            ],
        },
        {
            "say": "Use the stated half-line to choose one sign.",
            "latex": chosen,
            "rules": [
                {
                    "title": "Branch selection",
                    "latex": rf"x-{h} {relation} 0",
                    "explanation": (
                        "On the right half-line choose plus. On the left half-line choose minus."
                    ),
                }
            ],
        },
        {
            "say": "Read and verify the full range.",
            "latex": rf"R_f=[{k},\infty),\quad {range_proof}",
        },
        {
            "say": "Swap input and output to write the inverse.",
            "latex": rf"f^{{-1}}(x)={inverse},\quad D_{{f^{{-1}}}}=[{k},\infty)",
            "visual": _extended_plot(version, params, include_inverse=True),
        },
        {
            "say": "Read the inverse range from the original domain.",
            "latex": rf"R_{{f^{{-1}}}}=D_f={domain}",
            "visual": _extended_range_line(version, params),
        },
        {
            "say": "Check both inverse identities on their domains.",
            "latex": rf"f(f^{{-1}}(x))=x\quad(x\ge {k}),\qquad {identity}",
            "rules": [
                {
                    "title": "Why the identities hold",
                    "latex": r"f(f^{-1}(y))=y\quad\text{and}\quad f^{-1}(f(x))=x",
                    "explanation": (
                        "The first uses the inverse formula. The second uses the "
                        "selected sign on D_f."
                    ),
                }
            ],
        },
    ]


def inverse_quadratic_steps(record: dict[str, object]) -> list[dict[str, object]] | None:
    """Explain range attainment, branch selection, and both inverse identities."""
    resolved = _resolve(record)
    if resolved is None:
        return None
    version, params = resolved
    if version != VERSION:
        return _extended_steps(version, params)
    a, b, direction = params.a, params.b, _direction(params)
    branch = "+" if direction > 0 else "-"
    domain = rf"[{a},\infty)" if direction > 0 else rf"(-\infty,{a}]"
    branch_relation = r"\ge" if direction > 0 else r"\le"
    return [
        {
            "say": "Use the stated half-line branch.",
            "latex": rf"D_f={domain},\qquad f(x)=(x-{a})^2-{b}",
            "rules": [
                {
                    "title": "A restricted quadratic is one-to-one",
                    "latex": rf"|x_1-{a}|=|x_2-{a}|\quad\text{{on }}D_f\Longrightarrow x_1=x_2",
                    "explanation": (
                        "If f(x₁) = f(x₂), then (x₁ - a)² = (x₂ - a)², so "
                        "|x₁ - a| = |x₂ - a|. On the stated half-line, both differences "
                        "have the same sign or are zero, so x₁ = x₂. Each output has one input."
                    ),
                }
            ],
        },
        {
            "say": "Find the least output value.",
            "latex": rf"(x-{a})^2\ge0\quad\Longrightarrow\quad f(x)\ge-{b},\quad f({a})=-{b}",
            "rules": [
                {
                    "title": "A square is nonnegative",
                    "latex": r"u^2\ge0,\quad u^2=0\text{ exactly when }u=0",
                    "explanation": (
                        "Both half-lines contain x = a, so the lower bound is attained."
                    ),
                }
            ],
        },
        {
            "say": "Solve for the original input.",
            "latex": (
                rf"y=(x-{a})^2-{b}\Longrightarrow |x-{a}|=\sqrt{{y+{b}}}"
                rf"\Longrightarrow x={a}\pm\sqrt{{y+{b}}}"
            ),
            "rules": [
                {
                    "title": "Solutions of a square equation",
                    "latex": r"u^2=t,\quad t\ge0\quad\Longrightarrow\quad u=\pm\sqrt{t}",
                    "explanation": (
                        "Both signs solve the equation before the domain restriction is applied."
                    ),
                }
            ],
        },
        {
            "say": "Choose the root that stays on the branch.",
            "latex": (
                rf"x-{a} {branch_relation} 0\quad\Longrightarrow\quad "
                rf"x={a}{branch}\sqrt{{y+{b}}}"
            ),
            "rules": [
                {
                    "title": "Use the original domain",
                    "latex": rf"x\in D_f\quad\Longrightarrow\quad x-{a} {branch_relation} 0",
                    "explanation": (
                        "This selects plus on the right branch and minus on the left. "
                        "At y = -b both roots meet at x = a."
                    ),
                }
            ],
        },
        {
            "say": "Show that every larger output occurs.",
            "latex": (
                rf"y\ge-{b}\Longrightarrow x={a}{branch}\sqrt{{y+{b}}}\in D_f\quad "
                rf"f\left({a}{branch}\sqrt{{y+{b}}}\right)=y"
            ),
            "rules": [
                {
                    "title": "Verify the range bound",
                    "latex": rf"y\ge-{b}\Longrightarrow y+{b}\ge0",
                    "explanation": (
                        "The square root is real; the chosen input lies on the branch, "
                        "and substitution gives exactly y."
                    ),
                }
            ],
        },
        {
            "say": "Swap the input and output variables.",
            "latex": rf"f^{{-1}}(x)={a}{branch}\sqrt{{x+{b}}}",
            "visual": _inverse_graph(params),
        },
        {
            "say": "Read the inverse domain and range.",
            "latex": rf"D_{{f^{{-1}}}}=R_f=[-{b},\infty),\quad R_{{f^{{-1}}}}=D_f={domain}",
            "visual": _range_line(params),
        },
        {
            "say": "Check both inverse identities.",
            "latex": (
                rf"f(f^{{-1}}(x))=x\quad(x\ge-{b}),\qquad "
                rf"f^{{-1}}(f(x))={a}{branch}|x-{a}|=x\quad(x\in D_f)"
            ),
            "rules": [
                {
                    "title": "Inverse identities",
                    "latex": r"f(f^{-1}(x))=x\quad\text{and}\quad f^{-1}(f(x))=x",
                    "explanation": (
                        "The first identity holds on the inverse domain. For the second, "
                        "the branch condition gives the correct sign of x - a."
                    ),
                }
            ],
        },
    ]
