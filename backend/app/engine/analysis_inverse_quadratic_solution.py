"""Reveal-time derivation for the frozen restricted-quadratic inverse exercise."""

from __future__ import annotations

from typing import Any, cast

from app.engine import practice as engine
from app.engine.codes import parse_code
from app.engine.generators._elementary_common import ElementaryParams
from app.visuals.plot2d import validate_plot

VERSION = "elementary-inverse-quadratic-branch-v1"


def _params(record: dict[str, object]) -> ElementaryParams | None:
    if record.get("generator_version") != VERSION:
        return None
    if set(record) != {"generator_version", "code"} or not isinstance(record["code"], str):
        raise ValueError("Invalid inverse-quadratic problem record")
    registry = engine._registry()
    code = parse_code(record["code"], registry)
    generator = registry.get_code(code.prefix, code.version)
    if generator.version != VERSION:
        raise ValueError("Inverse-quadratic version differs from its code")
    return cast(ElementaryParams, generator.draw(code.seed))


def _direction(params: ElementaryParams) -> int:
    return 1 if params.variant % 2 else -1


def prompt_visual(record: dict[str, object]) -> dict[str, Any] | None:
    """Show only the given restricted function before the inverse is revealed."""
    params = _params(record)
    if params is None:
        return None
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


def inverse_quadratic_steps(record: dict[str, object]) -> list[dict[str, object]] | None:
    """Explain range attainment, branch selection, and both inverse identities."""
    params = _params(record)
    if params is None:
        return None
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
