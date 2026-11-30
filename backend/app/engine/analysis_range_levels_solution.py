"""Prompt graphs and reveal steps for the leveled function-range exercises."""

from __future__ import annotations

import math
import re
from typing import Any

import sympy as sp

from app.engine import practice as engine
from app.engine.codes import parse_code
from app.engine.generators.analysis_range_levels import (
    EXPONENTIAL,
    GAP,
    PARABOLA_DOWN,
    PARABOLA_UP,
    RECIPROCAL,
    ROOT,
    TOUCH,
    RangeLevelParams,
    X,
    advanced_range,
    basic_expr,
    basic_range,
    branches,
    first_image,
    second_image,
    shape,
)
from app.visuals.plot2d import validate_plot

VERSIONS = frozenset({"analysis-function-range-1-v2", "analysis-function-range-3-v2"})


def _tex(value: sp.Basic) -> str:
    return str(sp.latex(value))


def _parts(result: sp.Set) -> tuple[sp.Interval, ...]:
    return tuple(result.args) if isinstance(result, sp.Union) else (result,)


def _set_tex(result: sp.Set) -> str:
    pieces = []
    for part in _parts(result):
        left = "(" if part.left_open else "["
        right = ")" if part.right_open else "]"
        pieces.append(rf"{left}{_tex(part.start)},{_tex(part.end)}{right}")
    return r"\cup".join(pieces)


def _point_label(value: sp.Expr) -> str:
    """Exact label when it fits the plot label alphabet, otherwise two decimals."""
    text = str(value)
    if "**" in text:
        return f"{float(value):.2f}"
    return text.replace("*", "")


def range_rows(name: str, result: sp.Set, tex: Any = None) -> str:
    """name = set, one union part per row; long parts go below the name for narrow screens."""
    render = tex or (lambda v: str(sp.latex(v)))
    pieces = []
    for part in _parts(result):
        left = "(" if part.left_open else "["
        right = ")" if part.right_open else "]"
        pieces.append(rf"{left}{render(part.start)},{render(part.end)}{right}")
    long = any(visual_width(piece) > 10 for piece in pieces)
    if any(visual_width(piece) > 12 for piece in pieces):
        pieces = [piece.replace(",", r",\\&\quad", 1) for piece in pieces]
    head = rf"{name}&=\\&" if long else rf"{name}&="
    return r"\begin{aligned}" + head + r"\\&\cup".join(pieces) + r"\end{aligned}"


def visual_width(tex: str) -> int:
    """Rough on-screen width in characters: a fraction counts as its wider part."""
    text = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", lambda m: "x" * max(map(len, m.groups())), tex)
    text = re.sub(r"\\(left|right|quad|,|\\|&)", "", text)
    text = re.sub(r"\\(sqrt|log|infty)", "xx", text)
    text = re.sub(r"\^\{([^{}]*)\}", lambda m: "x" * max(1, len(m.group(1)) // 2), text)
    return len(re.sub(r"[\s{}]", "", text))


def range_line(result: sp.Set, description: str) -> dict[str, Any]:
    """Hatch the range on a y-number-line with open and filled endpoints."""
    finite = sorted(
        {float(v) for part in _parts(result) for v in (part.start, part.end) if v.is_finite}
    )
    bounded = all(part.start.is_finite and part.end.is_finite for part in _parts(result))
    pad = min(3.0, max((finite[-1] - finite[0]) * 1.5, 0.25)) if bounded else 3.0
    lo, hi = finite[0] - pad, finite[-1] + pad
    paths: list[dict[str, Any]] = []
    points: dict[float, dict[str, Any]] = {}
    for i, part in enumerate(_parts(result)):
        start, end = part.start, part.end
        if start == -sp.oo:
            line = [[float(end), 0], [lo + 0.25, 0]]
        elif end == sp.oo:
            line = [[float(start), 0], [hi - 0.25, 0]]
        else:
            line = [[float(start), 0], [float(end), 0]]
        paths.append(
            {
                "label": f"Part {i + 1} of the range",
                "points": line,
                "tone": "domain",
                "arrow": not (start.is_finite and end.is_finite),
            }
        )
        for value, included in ((start, not part.left_open), (end, not part.right_open)):
            if value.is_finite:
                key = float(value)
                old = points.get(key)
                points[key] = {
                    "label": _point_label(value),
                    "x": key,
                    "y": 0,
                    "included": included or bool(old and old["included"]),
                    "tone": "domain",
                }
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Range on the number line",
            "description": description,
            "x": [lo, hi],
            "y": [-1, 1],
            "xLabel": "y",
            "yLabel": "Range",
            "paths": paths,
            "points": [points[key] for key in sorted(points)],
        }
    )


def _sample(expr: sp.Expr, a: float, b: float, top: float, bottom: float) -> list[list[float]]:
    f = sp.lambdify(X, expr, "math")
    out = []
    for i in range(65):
        x = a + (b - a) * i / 64
        try:
            y = float(f(x))
        except (ValueError, ZeroDivisionError, OverflowError):
            continue
        if math.isfinite(y) and bottom <= y <= top:
            out.append([x, y])
    return out


def _finish_at_edge(points: list[list[float]], x: float, y: float) -> list[list[float]]:
    if points and math.isclose(points[-1][0], x, abs_tol=1e-9):
        points[-1] = [x, y]
    else:
        points.append([x, y])
    return points


def _start_at_edge(points: list[list[float]], x: float, y: float) -> list[list[float]]:
    if points and math.isclose(points[0][0], x, abs_tol=1e-9):
        points[0] = [x, y]
    else:
        points.insert(0, [x, y])
    return points


def _two_ended_paths(
    points: list[list[float]], left_label: str, right_label: str
) -> list[dict[str, Any]]:
    middle = len(points) // 2
    return [
        {
            "label": left_label,
            "points": list(reversed(points[: middle + 1])),
            "tone": "given",
            "arrow": True,
        },
        {"label": right_label, "points": points[middle:], "tone": "given", "arrow": True},
    ]


def prompt_graph(
    level: int,
    p: RangeLevelParams,
    *,
    reveal: bool = False,
    active_branch: int | None = None,
) -> dict[str, Any]:
    h, k = p.h, p.k
    points: list[dict[str, Any]] = []
    paths: list[dict[str, Any]]
    if level == 1:
        expr = basic_expr(p)
        bottom, top = k - 5, k + 5
        if p.kind in (PARABOLA_UP, PARABOLA_DOWN):
            extent = math.sqrt(5)
            edge_y = top if p.kind == PARABOLA_UP else bottom
            left = _finish_at_edge(_sample(expr, h, h - extent, top, bottom), h - extent, edge_y)
            right = _finish_at_edge(_sample(expr, h, h + extent, top, bottom), h + extent, edge_y)
            paths = [
                {"label": "Function left side", "points": left, "tone": "given", "arrow": True},
                {"label": "Function right side", "points": right, "tone": "given", "arrow": True},
            ]
        elif p.kind == RECIPROCAL:
            left = _finish_at_edge(_sample(expr, h - 4, h - 0.2, top, bottom), h - 0.2, bottom)
            right = _start_at_edge(_sample(expr, h + 0.2, h + 4, top, bottom), h + 0.2, top)
            left_labels = (
                ("Left branch toward horizontal asymptote", "Left branch toward vertical asymptote")
                if reveal
                else ("Left branch, left end", "Left branch, right end")
            )
            right_labels = (
                (
                    "Right branch toward vertical asymptote",
                    "Right branch toward horizontal asymptote",
                )
                if reveal
                else ("Right branch, left end", "Right branch, right end")
            )
            paths = _two_ended_paths(
                left,
                *left_labels,
            ) + _two_ended_paths(
                right,
                *right_labels,
            )
        else:
            start = h if p.kind == ROOT else h - 4
            end = h + 4 if p.kind == ROOT else h + math.log(5)
            points_in_view = _sample(expr, start, end, top, bottom)
            if p.kind == EXPONENTIAL:
                points_in_view = _finish_at_edge(points_in_view, end, top)
                paths = _two_ended_paths(
                    points_in_view,
                    "Function toward horizontal asymptote" if reveal else "Function, left half",
                    "Function toward upper edge" if reveal else "Function, right half",
                )
            else:
                paths = [
                    {
                        "label": "Function",
                        "points": points_in_view,
                        "tone": "given",
                        "arrow": True,
                    }
                ]
        if reveal and p.kind in (EXPONENTIAL, RECIPROCAL):
            horizontal_asymptote = {
                "label": f"Horizontal asymptote y = {k}",
                "points": [[h - 4, k], [h + 4, k]],
                "tone": "active",
            }
            if p.kind == RECIPROCAL:
                vertical_asymptote = {
                    "label": f"Vertical asymptote x = {h}",
                    "points": [[h, bottom], [h, top]],
                    "tone": "active",
                }
                paths.extend([vertical_asymptote, horizontal_asymptote])
            else:
                paths.append(horizontal_asymptote)
        if reveal and p.kind in (PARABOLA_UP, PARABOLA_DOWN, ROOT):
            points = [
                {
                    "label": "Minimum" if p.kind == ROOT else "Vertex",
                    "x": h,
                    "y": k,
                    "included": True,
                    "tone": "given",
                }
            ]
        x_window = [h - 4, h + 4]
        description = (
            "Only a finite window of the function is shown. It continues beyond the frame."
        )
    else:
        first, second, c2 = branches(p)
        c1 = p.k
        start_first = c1 - 2 if not p.falling else c1
        end_first = c1 if not p.falling else c1 - 2
        if active_branch not in (None, 1, 2):
            raise ValueError("Active branch must be 1, 2, or None")
        first_tone = "active" if reveal and active_branch == 1 else "given"
        second_tone = "active" if reveal and active_branch == 2 else "given"
        paths = [
            {
                "label": "First branch",
                "points": [[h - 2, start_first], [h, end_first]],
                "tone": first_tone,
            },
            {
                "label": "Second branch",
                "points": _sample(second, h, h + 2, 100, -100),
                "tone": second_tone,
            },
        ]
        points = [
            {"label": "A", "x": h - 2, "y": start_first, "included": True, "tone": first_tone},
            {"label": "B", "x": h, "y": end_first, "included": False, "tone": first_tone},
            {"label": "C", "x": h, "y": int(c2) + 1, "included": True, "tone": second_tone},
            {"label": "D", "x": h + 2, "y": int(c2) + 1, "included": True, "tone": second_tone},
        ]
        if reveal and active_branch == 1:
            paths, points = paths[:1], points[:2]
        elif reveal and active_branch == 2:
            paths, points = paths[1:], points[2:]
        bottom, top = min(c1 - 2, int(c2)) - 1, max(c1, int(c2) + 1) + 1
        x_window = [h - 3, h + 3]
        description = (
            f"Only the {('first' if active_branch == 1 else 'second')} branch is shown. "
            "Open points are excluded."
            if reveal and active_branch is not None
            else "Open points are excluded. Filled points belong to the graph."
        )
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "title": (
                f"{('First' if active_branch == 1 else 'Second')} branch"
                if level == 3 and reveal and active_branch is not None
                else "Given function"
            ),
            "description": description,
            "x": x_window,
            "y": [bottom, top],
            "xLabel": "x",
            "yLabel": "y",
            "paths": paths,
            "points": points,
        }
    )


def _basic_steps(p: RangeLevelParams) -> list[dict[str, object]]:
    h, k = p.h, p.k
    u = _tex(X - h)
    y = sp.Symbol("y", real=True)
    result = basic_range(p)
    if p.kind in (PARABOLA_UP, PARABOLA_DOWN):
        up = p.kind == PARABOLA_UP
        sign = r"\ge" if up else r"\le"
        square = rf"\left({u}\right)^2" if h else r"x^2"
        witness = h + sp.sqrt(y - k) if up else h + sp.sqrt(k - y)
        witness_condition = (
            "For any y in the stated range, the expression under the square root is nonnegative."
        )
        steps: list[dict[str, object]] = [
            {
                "say": f"A square is never negative, and it is 0 only at x = {h}.",
                "latex": rf"{square}\ge0",
                "rules": [
                    {
                        "title": "Square is nonnegative",
                        "latex": r"\begin{aligned}&u^2\ge0\\&u^2=0\iff u=0\end{aligned}",
                        "explanation": "Every real square is zero or positive.",
                    }
                ],
            },
            {
                "say": (
                    f"So f(x) is {'at least' if up else 'at most'} {k}. "
                    f"The value {k} is reached at x = {h}."
                ),
                "latex": rf"\begin{{aligned}}&f(x){sign}{k}\\&f({h})={k}\end{{aligned}}",
                "visual": prompt_graph(1, p, reveal=True),
            },
            {
                "say": (
                    "The square takes every nonnegative value, so f reaches every value "
                    f"{'above' if up else 'below'} {k} too."
                ),
                "latex": range_rows("R_f", result),
            },
        ]
    elif p.kind == ROOT:
        witness = h + (y - k) ** 2
        difference = _tex(y - k)
        witness_condition = (
            f"For any y ≥ {k}, {difference} is nonnegative. The chosen input is in the domain, "
            f"and the square root returns {difference}."
        )
        steps = [
            {
                "say": f"The square root needs x ≥ {h}. Its value is never negative.",
                "latex": rf"\begin{{aligned}}&\sqrt{{{u}}}\ge0\\&x\ge{h}\end{{aligned}}",
                "rules": [
                    {
                        "title": "Square root",
                        "latex": r"\sqrt{u}\ge0\ \text{for}\ u\ge0",
                        "explanation": "A square root takes every value from 0 upward.",
                    }
                ],
            },
            {
                "say": f"At x = {h} the root is 0, so f reaches its smallest value {k}.",
                "latex": rf"f({h})={k}",
                "visual": prompt_graph(1, p, reveal=True),
            },
            {
                "say": (
                    "The root grows without bound, so f takes every value from this minimum upward."
                ),
                "latex": range_rows("R_f", result),
            },
        ]
    elif p.kind == EXPONENTIAL:
        witness = h + sp.log(y - k)
        difference = _tex(y - k)
        witness_condition = (
            f"Since y > {k}, {difference} is positive. Its natural logarithm exists, "
            "and substitution returns y."
        )
        steps = [
            {
                "say": "An exponential is always positive, but it is never 0.",
                "latex": rf"e^{{{u}}}>0",
                "rules": [
                    {
                        "title": "Exponential function",
                        "latex": r"\begin{aligned}&e^{u}>0\\&\text{for every real } u\end{aligned}",
                        "explanation": "e^u takes every positive value and no other value.",
                    }
                ],
            },
            {
                "say": (
                    f"So f(x) > {k}. As x decreases, f(x) comes close to {k} but never reaches it. "
                    f"The line y = {k} is a horizontal asymptote."
                ),
                "latex": (
                    rf"\begin{{aligned}}&f(x)>{k}\\&\lim_{{x\to-\infty}}f(x)={k}\end{{aligned}}"
                ),
                "visual": prompt_graph(1, p, reveal=True),
            },
            {
                "say": (
                    f"The exponential takes every positive value, so f takes every value above {k}."
                ),
                "latex": range_rows("R_f", result),
            },
        ]
    else:
        witness = h + 1 / (y - k)
        difference = _tex(y - k)
        witness_condition = (
            f"Since y ≠ {k}, {difference} is nonzero. The chosen input is therefore not {h}, "
            "and substitution returns y."
        )
        steps = [
            {
                "say": f"x = {h} is excluded. For every other x, the fraction is not 0.",
                "latex": rf"\frac{{1}}{{{u}}}\ne0",
                "rules": [
                    {
                        "title": "Reciprocal function",
                        "latex": (
                            r"\begin{aligned}&\frac{1}{u}=t\\"
                            r"&\iff u=\frac{1}{t},\ t\ne0\end{aligned}"
                        ),
                        "explanation": "1/u takes every real value except 0.",
                    }
                ],
            },
            {
                "say": (f"So f(x) never equals {k}. The graph has asymptotes y = {k} and x = {h}."),
                "latex": rf"f(x)\ne{k}",
                "visual": prompt_graph(1, p, reveal=True),
            },
            {
                "say": (
                    f"For any y ≠ {k}, solving f(x) = y gives a valid x. "
                    f"The range is every real number except {k}."
                ),
                "latex": rf"R_f=\mathbb{{R}}\setminus\{{{k}\}}",
            },
        ]
    witness_latex = _tex(witness).replace(r"\log", r"\ln")
    steps.insert(
        -1,
        {
            "say": "Choose an input for any allowed output.",
            "latex": rf"x={witness_latex}",
            "rules": [
                {
                    "title": "Verify the output",
                    "latex": r"f(x)=y",
                    "explanation": witness_condition,
                }
            ],
        },
    )
    steps[-1]["visual"] = range_line(
        result, "Hatching marks attained output values. Open points are excluded."
    )
    return steps


def _advanced_steps(p: RangeLevelParams) -> list[dict[str, object]]:
    h, c1 = p.h, p.k
    first, second, c2 = branches(p)
    one, two, result = first_image(p), second_image(p), advanced_range(p)
    if p.falling:
        first_say = (
            f"The first branch decreases on [{h - 2}, {h}). Its largest value {c1} is reached "
            f"at x = {h - 2}; near x = {h} it approaches {c1 - 2}, "
            "but this branch never reaches it."
        )
    else:
        first_say = (
            f"The first branch increases on [{h - 2}, {h}). Its smallest value {c1 - 2} is reached "
            f"at x = {h - 2}; near x = {h} it approaches {c1}, "
            "but this branch never reaches it."
        )
    meet = shape(p)
    if meet == GAP:
        union_say = (
            f"The gap is ({c1}, {c2}); both endpoints are reached."
            if p.falling
            else f"The first branch does not reach {c1}; the second starts at {c2}. "
            f"So every value in [{c1}, {c2}) is missing."
        )
    elif meet == TOUCH:
        if p.falling:
            union_say = (
                f"The images touch at {c2}. The first branch still does not reach {c1 - 2}, "
                "so the union has an open lower end."
            )
        else:
            union_say = (
                f"The first branch approaches {c1} but does not reach it. "
                f"The second branch reaches {c2} at x = {h + 1}, so the images join."
            )
    elif p.falling:
        union_say = f"The second image lies inside the first. The value {c1 - 2} stays excluded."
    else:
        union_say = (
            f"The images overlap. The first branch misses {c1}, but the second branch reaches "
            f"it at x = {h} and x = {h + 2}. The union is one closed interval."
        )
    return [
        {
            "say": first_say,
            "latex": (
                rf"\begin{{aligned}}&y={_tex(first)}\\&{h - 2}\le x<{h}\\"
                rf"&\Rightarrow y\in{_set_tex(one)}\end{{aligned}}"
            ),
            "visual": prompt_graph(3, p, reveal=True, active_branch=1),
        },
        {
            "say": (
                f"In the second branch, set u = {X - h - 1}. Then u runs over [-1, 1], "
                "so u² runs over [0, 1]. Both ends are reached: "
                f"u = 0 at x = {h + 1}, and u² = 1 at x = {h} and x = {h + 2}."
            ),
            "latex": (
                rf"\begin{{aligned}}&y={_tex(second)}\\&{h}\le x\le{h + 2}\\"
                rf"&\Rightarrow y\in{_set_tex(two)}\end{{aligned}}"
            ),
            "rules": [
                {
                    "title": "Square on a symmetric interval",
                    "latex": r"\begin{aligned}&-1\le u\le1\\&\Rightarrow 0\le u^2\le1\end{aligned}",
                    "explanation": "The square is smallest at u = 0 and largest at u = ±1.",
                }
            ],
            "visual": prompt_graph(3, p, reveal=True, active_branch=2),
        },
        {
            "say": f"The range is the union of both images. {union_say}",
            "latex": (
                range_rows("R_f", result)
                if len(_parts(result)) == 2
                else rf"\begin{{aligned}}R_f&={_set_tex(one)}\\&\quad\cup{_set_tex(two)}"
                rf"\\&={_set_tex(result)}\end{{aligned}}"
            ),
            "visual": range_line(
                result, "Hatching marks attained output values. Open points are excluded."
            ),
        },
    ]


def leveled_range_params(record: dict[str, object]) -> tuple[int, RangeLevelParams] | None:
    version = record.get("generator_version")
    if not isinstance(version, str) or version not in VERSIONS:
        return None
    if set(record) != {"generator_version", "code"} or not isinstance(record["code"], str):
        raise ValueError("Invalid range problem record")
    registry = engine._registry()
    code = parse_code(record["code"], registry)
    generator = registry.get_code(code.prefix, code.version)
    if generator.version != version:
        raise ValueError("Range version differs from its code")
    return (1 if version.endswith("1-v2") else 3), generator.draw(code.seed)


def leveled_range_steps(record: dict[str, object]) -> list[dict[str, object]] | None:
    data = leveled_range_params(record)
    if data is None:
        return None
    level, params = data
    return _basic_steps(params) if level == 1 else _advanced_steps(params)


def leveled_range_prompt(record: dict[str, object]) -> dict[str, Any] | None:
    data = leveled_range_params(record)
    return None if data is None else prompt_graph(*data)
