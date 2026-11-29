"""Graphs and reveal-time teaching steps for range exercises."""

from __future__ import annotations

from typing import Any

import sympy as sp

from app.engine import practice as engine
from app.engine.codes import parse_code
from app.engine.generators.analysis_function_range import RangeParams
from app.visuals.plot2d import validate_plot

VERSIONS = frozenset(f"analysis-function-range-{level}-v1" for level in (1, 2, 3))
ABSOLUTE_VERSIONS = frozenset(f"analysis-absolute-range-{i}-v1" for i in (1, 2, 3))
COMPOSED_VERSIONS = frozenset(f"analysis-composed-range-{i}-v1" for i in (1, 2, 3))
ALL_RANGE_VERSIONS = VERSIONS | ABSOLUTE_VERSIONS | COMPOSED_VERSIONS


def range_graph(level: int, p: RangeParams) -> dict[str, Any]:
    k, n, h = p.shift, p.size, p.variant
    points: list[dict[str, object]] = []
    if level == 1:
        xs = [h - 3 + 6 * i / 64 for i in range(65)]
        paths = [
            {"label": "Function", "points": [[x, (x - h) ** 2 + k] for x in xs], "tone": "given"}
        ]
        lo, hi, top = h - 3, h + 3, k + 9
    elif level == 2:
        xs = [h - n + (n + 1) * i / 64 for i in range(65)]
        paths = [
            {"label": "Function", "points": [[x, (x - h) ** 2 + k] for x in xs], "tone": "given"}
        ]
        points = [
            {
                "label": "A",
                "x": h - n,
                "y": k + n * n,
                "included": False,
                "tone": "given",
            },
            {"label": "B", "x": h + 1, "y": k + 1, "included": True, "tone": "given"},
        ]
        lo, hi, top = h - n, h + 1, k + n * n
    else:
        xs = [h + 2 * i / 64 for i in range(65)]
        paths = [
            {"label": "First branch", "points": [[h - n, k], [h, k + n]], "tone": "given"},
            {
                "label": "Second branch",
                "points": [[x, (x - h - 1) ** 2 + k + n + 1] for x in xs],
                "tone": "active",
            },
        ]
        points = [
            {"label": "A", "x": h - n, "y": k, "included": True, "tone": "given"},
            {"label": "B", "x": h, "y": k + n, "included": False, "tone": "given"},
            {"label": "C", "x": h, "y": k + n + 2, "included": False, "tone": "active"},
            {"label": "D", "x": h + 2, "y": k + n + 2, "included": True, "tone": "active"},
        ]
        lo, hi, top = h - n, h + 2, k + n + 2
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "title": "Given function",
            "description": (
                "The graph shows the function within the visible window. Open points are excluded."
            ),
            "x": [min(lo - 1, -1), max(hi + 1, 1)],
            "y": [min(k - 1, -1), max(top + 1, 1)],
            "xLabel": "x",
            "yLabel": "y",
            "paths": paths,
            "points": points,
        }
    )


def _range_line(level: int, p: RangeParams) -> dict[str, Any]:
    k, n = p.shift, p.size
    if level == 1:
        end = k + 5
        segments = [(k, end)]
        values = [(k, True)]
    elif level == 2:
        end = k + n * n
        segments = [(k, end)]
        values = [(k, True), (end, False)]
    else:
        end = k + n + 2
        segments = [(k, k + n), (k + n + 1, end)]
        values = [(k, True), (k + n, False), (k + n + 1, True), (end, True)]
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Range on the number line",
            "description": "Hatching marks attained output values. Open points are excluded.",
            "x": [k - 1, end + 1],
            "y": [-1, 1],
            "xLabel": "y",
            "yLabel": "Range",
            "paths": [
                {
                    "label": "First interval"
                    if len(segments) > 1 and i == 0
                    else "Second interval"
                    if len(segments) > 1
                    else "Range",
                    "points": [[a, 0], [b, 0]],
                    "tone": "domain",
                    "arrow": level == 1,
                }
                for i, (a, b) in enumerate(segments)
            ],
            "points": [
                {"label": chr(65 + i), "x": x, "y": 0, "included": included, "tone": "domain"}
                for i, (x, included) in enumerate(values)
            ],
        }
    )


def explain_range(level: int, p: RangeParams) -> list[dict[str, object]]:
    k, n, h = p.shift, p.size, p.variant
    steps: list[dict[str, object]]
    square_rule = {
        "title": "Square is nonnegative",
        "latex": r"u^2\ge0",
        "explanation": "Equality holds exactly when u is zero.",
    }
    if level == 1:
        steps = [
            {
                "say": "A square is never negative.",
                "latex": rf"(x-{h})^2\ge0",
                "rules": [square_rule],
            },
            {"say": "Add the vertical shift.", "latex": rf"f(x)\ge {k}"},
            {"say": "The minimum is reached at the vertex.", "latex": rf"f({h})={k}"},
            {
                "say": "The function grows without bound on both sides.",
                "latex": rf"R_f=[{k},\infty)",
                "visual": _range_line(level, p),
            },
        ]
    elif level == 2:
        steps = [
            {"say": "The vertex lies in the given interval.", "latex": rf"{h - n}<{h}\le {h + 1}"},
            {
                "say": "The square is nonnegative and zero at the vertex.",
                "latex": rf"f({h})={k}",
                "rules": [square_rule],
            },
            {
                "say": "The left end is farther from the vertex, but is excluded.",
                "latex": rf"\lim_{{x\to({h - n})^+}}f(x)={k + n * n}",
            },
            {
                "say": "The right end is closer, so it does not attain that upper bound.",
                "latex": rf"f({h + 1})={k + 1}<{k + n * n}",
            },
            {
                "say": "The distance from the vertex is less than at the left end.",
                "latex": rf"0\le(x-{h})^2<{n * n}",
            },
            {
                "say": "Continuity gives every value from the minimum up to the excluded bound.",
                "latex": rf"R_f=[{k},{k + n * n})",
                "rules": [
                    {
                        "title": "Intermediate values",
                        "latex": r"f\text{ continuous on an interval}",
                        "explanation": "All values between two attained values are attained.",
                    }
                ],
                "visual": _range_line(level, p),
            },
        ]
    else:
        steps = [
            {
                "say": "Find the first branch values at its included start and excluded end.",
                "latex": rf"f({h - n})={k},\quad\lim_{{x\to {h}^-}}f(x)={k + n}",
            },
            {
                "say": "The first branch is increasing on its interval.",
                "latex": rf"R_1=[{k},{k + n})",
            },
            {
                "say": "The second branch has its vertex inside the domain.",
                "latex": rf"f({h + 1})={k + n + 1}",
                "rules": [square_rule],
            },
            {
                "say": "The left endpoint of the second branch is excluded.",
                "latex": rf"\lim_{{x\to {h}^+}}f(x)={k + n + 2}",
            },
            {
                "say": "The same upper value is attained at the included right endpoint.",
                "latex": rf"f({h + 2})={k + n + 2}",
            },
            {
                "say": "The continuous second branch reaches all values between its bounds.",
                "latex": rf"R_2=[{k + n + 1},{k + n + 2}]",
            },
            {
                "say": "Join both branch ranges.",
                "latex": rf"R_f=[{k},{k + n})\cup[{k + n + 1},{k + n + 2}]",
                "visual": _range_line(level, p),
            },
        ]
    return steps


def range_params(record: dict[str, object]) -> tuple[int, RangeParams] | None:
    version = record.get("generator_version")
    if not isinstance(version, str) or version not in VERSIONS:
        return None
    if set(record) != {"generator_version", "code"} or not isinstance(record["code"], str):
        raise ValueError("Invalid range record")
    registry = engine._registry()
    code = parse_code(record["code"], registry)
    generator = registry.get_code(code.prefix, code.version)
    if generator.version != version:
        raise ValueError("Range version differs from its code")
    return int(version.rsplit("-", 2)[1]), generator.draw(code.seed)


def _original_range_steps(record: dict[str, object]) -> list[dict[str, object]] | None:
    parameters = range_params(record)
    return None if parameters is None else explain_range(*parameters)


def family_params(record: dict[str, object]) -> tuple[str, int, RangeParams] | None:
    version = record.get("generator_version")
    if not isinstance(version, str) or version not in (ABSOLUTE_VERSIONS | COMPOSED_VERSIONS):
        return None
    if set(record) != {"generator_version", "code"} or not isinstance(record["code"], str):
        raise ValueError("Invalid range record")
    registry = engine._registry()
    code = parse_code(record["code"], registry)
    generator = registry.get_code(code.prefix, code.version)
    if generator.version != version:
        raise ValueError("Range version differs from its code")
    parts = version.split("-")
    return parts[1], int(parts[3][0]), generator.draw(code.seed)


def family_graph(family: str, level: int, p: RangeParams) -> dict[str, Any]:
    k, n, h = p.shift, p.size, p.variant
    if family == "absolute":
        if level == 1:
            lo, hi = h - 3, h + 3
            points = [[h, k]]
            paths = [[[x, abs(x - h) + k] for x in [lo + (hi - lo) * i / 64 for i in range(65)]]]
        elif level == 2:
            lo, hi = h - n, h + 1
            points = [[lo, n + k, False], [h, k, True], [hi, n + k, True]]
            paths = [[[x, abs(x - h) + k] for x in [lo + (hi - lo) * i / 64 for i in range(65)]]]
        else:
            lo, hi = h - n, h + n
            points = [[h, k, False], [lo, n + k, True], [hi, n + k, True]]
            paths = [[[x, abs(x - h) + k] for x in [lo + (hi - lo) * i / 64 for i in range(65)]]]
    else:
        q = k + n * n
        if level == 1:
            lo, hi = -3, 3
            points = [[0, k + h * h, True]]
            paths = [[[x, (h + abs(x)) ** 2 + k] for x in [lo + 6 * i / 64 for i in range(65)]]]
        elif level == 2:
            lo, hi = -3, 3
            points = [[0, (q + h * h) ** 0.5, True]]
            paths = [
                [[x, ((h + abs(x)) ** 2 + q) ** 0.5] for x in [lo + 6 * i / 64 for i in range(65)]]
            ]
        else:
            lo, hi = -n, n
            points = [
                [-n, ((h + n) ** 2 + q) ** 0.5, True],
                [0, (h * h + q) ** 0.5, True],
                [n, ((h + n) ** 2 + q) ** 0.5, True],
            ]
            paths = [
                [
                    [x, ((h + abs(x)) ** 2 + q) ** 0.5]
                    for x in [lo + 2 * n * i / 64 for i in range(65)]
                ]
            ]
    labeled = []
    for path in paths:
        labeled.append({"label": "Function", "points": path, "tone": "given"})
    marks = [
        {"label": chr(65 + i), "x": x, "y": y, "included": included, "tone": "given"}
        for i, (x, y, *rest) in enumerate(points)
        for included in ([rest[0]] if rest else [True])
    ]
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "title": "Given function",
            "description": "Graph of the specified function on its domain.",
            "x": [min(lo - 1, -1), max(hi + 1, 1)],
            "y": [min(k - 1, -1), max(max(y for path in paths for _, y in path) + 1, 1)],
            "xLabel": "x",
            "yLabel": "f(x)",
            "paths": labeled,
            "points": marks,
        }
    )


def family_steps(family: str, level: int, p: RangeParams) -> list[dict[str, object]]:
    k, n, h = p.shift, p.size, p.variant
    if family == "absolute":
        if level == 1:
            out = sp.Interval(k, sp.oo)
            calculation = [
                ("Split at the vertex.", rf"|x-{h}|\ge0"),
                ("The vertex attains the minimum.", rf"f({h})={k}"),
                ("The graph grows without bound.", rf"R_f=[{k},\infty)"),
            ]
        elif level == 2:
            out = sp.Interval(k, k + n)
            calculation = [
                ("The vertex is inside the interval.", rf"{h - n}\le{h}\le{h + 1}"),
                ("The minimum is attained at the vertex.", rf"f({h})={k}"),
                (
                    "The left endpoint is farthest from the vertex.",
                    rf"f({h - n})={k + n}>f({h + 1})={k + 1}",
                ),
                ("Both extrema are attained.", rf"R_f=[{k},{k + n}]"),
            ]
        else:
            out = sp.Interval.Lopen(k, k + n)
            calculation = [
                (
                    "The vertex is excluded, so the lower value is only approached.",
                    rf"\lim_{{x\to{h}}}f(x)={k}",
                ),
                (
                    "The two included outer endpoints have the same largest distance.",
                    rf"f({h - n})=f({h + n})={k + n}",
                ),
                ("Every intermediate distance occurs on either side.", rf"0<|x-{h}|\le{n}"),
                ("The lower end is open and the upper end is included.", rf"R_f=({k},{k + n}]"),
            ]
    else:
        q = k + n * n
        if level == 1:
            out = sp.Interval(k + h * h, sp.oo)
            calculation = [
                ("The inner expression satisfies |x|≥0.", r"u=|x|\ge0"),
                ("Adding h and squaring preserves order because h≥0.", r"(h+u)^2\ge h^2"),
                ("The minimum occurs at x=0.", rf"f(0)={k + h * h}"),
                ("The values grow without bound.", rf"R_f=[{k + h * h},\infty)"),
            ]
        elif level == 2:
            out = sp.Interval(sp.sqrt(q + h * h), sp.oo)
            calculation = [
                ("The radicand is positive.", rf"q={q}>0"),
                ("Since |x|≥0, the radicand is at least q+h².", r"(h+|x|)^2+q\ge h^2+q"),
                ("The minimum is attained at x=0.", rf"f(0)=\sqrt{{{q + h * h}}}"),
                (
                    "As |x| increases, f(x) grows without bound.",
                    rf"R_f=[\sqrt{{{q + h * h}}},\infty)",
                ),
            ]
        else:
            out = sp.Interval(sp.sqrt(q + h * h), sp.sqrt(q + (h + n) ** 2))
            calculation = [
                ("On [-n,n], |x| ranges from 0 to n.", rf"|x|\in[0,{n}]"),
                ("Adding h preserves the interval.", rf"h+|x|\in[{h},{h + n}]"),
                (
                    "Squaring and then taking the root are increasing here.",
                    r"f(x)=\sqrt{(h+|x|)^2+q}",
                ),
                (
                    "Both extrema are attained.",
                    rf"R_f=[\sqrt{{{q + h * h}}},\sqrt{{{q + (h + n) ** 2}}}]",
                ),
            ]
    result: list[dict[str, object]] = [{"say": say, "latex": latex} for say, latex in calculation]
    result[-1] = {**result[-1], "visual": _family_line(out)}
    result[0]["rules"] = [
        {
            "title": "Absolute value",
            "latex": r"|x|\ge0\quad\text{and}\quad |x|=0\iff x=0",
            "explanation": "The point x=0 is included exactly when the domain contains it.",
        }
    ]
    return result


def _family_line(solution: Any) -> dict[str, Any]:
    pieces = solution.args if isinstance(solution, sp.Union) else (solution,)
    endpoints = []
    segments = []
    for piece in pieces:
        if isinstance(piece, sp.Interval):
            a, b = piece.start, piece.end
            if a is -sp.oo or b is sp.oo:
                finite = float(b if a is -sp.oo else a)
                lo, hi = (finite - 3, finite + 1) if a is -sp.oo else (finite - 1, finite + 3)
                segments.append(([lo, 0], [hi, 0], True))
            else:
                a, b = float(a), float(b)
                segments.append(([a, 0], [b, 0], False))
                endpoints.extend([(a, not piece.left_open), (b, not piece.right_open)])
    xmin = min([p[0][0] for p in segments] + [x for x, _ in endpoints]) - 1
    xmax = max([p[1][0] for p in segments] + [x for x, _ in endpoints]) + 1
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Range on the number line",
            "description": "Hatching marks attained output values.",
            "x": [xmin, xmax],
            "y": [-1, 1],
            "xLabel": "y",
            "yLabel": "Range",
            "paths": [
                {"label": f"Range {i + 1}", "points": [a, b], "tone": "domain", "arrow": arrow}
                for i, (a, b, arrow) in enumerate(segments)
            ],
            "points": [
                {"label": chr(65 + i), "x": x, "y": 0, "included": inc, "tone": "domain"}
                for i, (x, inc) in enumerate(endpoints)
            ],
        }
    )


def range_steps(record: dict[str, object]) -> list[dict[str, object]] | None:
    old = _original_range_steps(record)
    if old is not None:
        return old
    data = family_params(record)
    return None if data is None else family_steps(*data)
