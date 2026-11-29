"""Prompt graphs and reveal steps for the composed range families (inner u, monotone outer F)."""

from __future__ import annotations

import math
import re
from typing import Any

import sympy as sp

from app.engine import practice as engine
from app.engine.analysis_range_levels_solution import range_line, range_rows, visual_width
from app.engine.codes import parse_code
from app.engine.generators.analysis_range_compose import (
    ABS,
    CONFIG,
    EXP,
    INCREASING,
    LOG,
    MINUS,
    NEGRECIP,
    NEGROOT,
    PLUS,
    RECIP,
    ROOT,
    ComposeParams,
    End,
    Piece,
    U,
    X,
    as_set,
    domain_pieces,
    function,
    inner_expr,
    inner_pieces,
    map_piece,
    outer_expr,
    range_set,
)
from app.visuals.plot2d import validate_plot

VERSIONS = frozenset(f"analysis-{ex}-range-{level}-v2" for ex, level in CONFIG)

OUTER_RULES = {
    PLUS: ("Adding a constant", r"F(u)=u+k", "Adding k keeps the order of the values."),
    MINUS: ("Reflection", r"F(u)=k-u", "Subtracting u reverses the order of the values."),
    ROOT: (
        "Square root",
        r"\begin{aligned}&0\le t_1<t_2\\&\Rightarrow\sqrt{t_1}<\sqrt{t_2}\end{aligned}",
        "The square root increases. Here its argument is positive for every u ≥ 0.",
    ),
    LOG: (
        "Logarithm",
        r"\begin{aligned}&0<t_1<t_2\\&\Rightarrow\log t_1<\log t_2\end{aligned}",
        "The logarithm increases on positive arguments. Here its argument u + 1 is at least 1.",
    ),
    RECIP: (
        "Reciprocal",
        r"\begin{aligned}&0<t_1<t_2\\&\Rightarrow\frac{1}{t_1}>\frac{1}{t_2}\end{aligned}",
        "1/t decreases for positive t. Here the denominator is positive for every u ≥ 0.",
    ),
    EXP: (
        "Exponential",
        r"\begin{aligned}&u_1<u_2\\&\Rightarrow e^{-u_1}>e^{-u_2}\end{aligned}",
        "e^(-u) decreases, so a larger input gives a smaller output.",
    ),
    NEGROOT: (
        "Subtracting a square root",
        r"\begin{aligned}&0\le t_1<t_2\\&\Rightarrow -\sqrt{t_1}>-\sqrt{t_2}\end{aligned}",
        "The square root increases, so subtracting it reverses the order. "
        "Its argument is positive for every u ≥ 0.",
    ),
    NEGRECIP: (
        "Subtracting a reciprocal",
        r"\begin{aligned}&0<t_1<t_2\\&\Rightarrow -\frac{1}{t_1}<-\frac{1}{t_2}\end{aligned}",
        "1/t decreases for positive t, so subtracting it gives an increasing function. "
        "The denominator is positive for every u ≥ 0.",
    ),
}


def _tex(value: sp.Basic) -> str:
    """LaTeX with numeric logarithms written compactly, e.g. log 5 instead of log{(5)}."""
    text = re.sub(r"\\log\{\\left\((\d+) \\right\)\}", r"\\log \1", str(sp.latex(value)))
    return re.sub(r"\\log\{\\left\((.*?) \\right\)\}", r"\\log(\1)", text)


def _plain(value: sp.Basic) -> str:
    """Readable plain text: |x - 1| for Abs, ^ for powers, e^(...) for exp."""
    text = str(value).replace("**", "^").replace("exp(", "e^(")
    while "Abs(" in text:
        start = text.index("Abs(")
        depth, end = 0, start + 3
        for end in range(start + 3, len(text)):
            depth += {"(": 1, ")": -1}.get(text[end], 0)
            if depth == 0:
                break
        text = f"{text[:start]}|{text[start + 4 : end]}|{text[end + 1 :]}"
    return text


def _piece_tex_plain(q: Piece) -> str:
    left = "[" if q.low.included else "("
    right = "]" if q.high.included else ")"
    low = "-inf" if q.low.value == -sp.oo else str(q.low.value)
    high = "inf" if q.high.value == sp.oo else str(q.high.value)
    return f"{left}{low}, {high}{right}"


def _piece_tex(q: Piece) -> str:
    left = "[" if q.low.included else "("
    right = "]" if q.high.included else ")"
    text = rf"{left}{_tex(q.low.value)},{_tex(q.high.value)}{right}"
    # Inside an aligned block, a long interval continues on the next row.
    return text.replace(",", r",\\&\quad", 1) if visual_width(text) > 12 else text


def _kind(version: str) -> tuple[str, int]:
    _, exercise, _, level, _ = version.split("-")
    return exercise, int(level)


def _inner_reasons(p: ComposeParams, q: Piece, d: Piece) -> str:
    h, name = p.h, "u"
    inner = inner_expr(p)

    def at(x: sp.Expr) -> str:
        return str(inner.subs(X, x))

    lo, hi = q.low, q.high
    if (
        lo.value < h < hi.value
        or (lo.value == h and lo.included)
        or (hi.value == h and hi.included)
    ):
        low = f"{name} = 0 at x = {h}"
    elif lo.value == h or hi.value == h:
        low = f"x = {h} is excluded, so {name} never equals 0 but comes arbitrarily close to it"
    else:
        near = hi if hi.value < h else lo
        if near.included:
            low = f"the nearest point to {h} is x = {near.value}, where {name} = {at(near.value)}"
        else:
            low = f"x = {near.value} is excluded, so {name} stays above {at(near.value)}"
    if d.high.value == sp.oo:
        high = f"{name} grows without bound"
    else:

        def distance(e: End) -> sp.Expr:
            gap = abs(e.value - h)
            return gap if p.inner == ABS else gap**2

        far = [e for e in (lo, hi) if e.value.is_finite and distance(e) == d.high.value]
        reached = [e for e in far if e.included]
        if reached:
            high = (
                f"the farthest point x = {reached[0].value} gives {name} = {at(reached[0].value)}"
            )
        else:
            high = f"x = {far[0].value} is excluded, so {name} stays below {at(far[0].value)}"
    where = (
        "On the whole real line"
        if not q.low.value.is_finite and not q.high.value.is_finite
        else f"On {_piece_tex_plain(q)}"
    )
    return f"{where}: {low}; {high}."


def _end_tex(value: sp.Expr) -> str:
    return r"\infty" if value == sp.oo else _tex(value)


def explain(exercise: str, level: int, p: ComposeParams) -> list[dict[str, object]]:
    kind = CONFIG[(exercise, level)][0]
    inner = inner_expr(p)
    outer = outer_expr(p)
    pieces = domain_pieces(p, kind)
    inners = inner_pieces(p, kind)
    inner_set = as_set(inners)
    images = [map_piece(p, q) for q in inners]
    result = range_set(p, kind)
    increasing = p.outer in INCREASING
    title, rule, note = OUTER_RULES[p.outer]
    reasons = " ".join(_inner_reasons(p, q, d) for q, d in zip(pieces, inners, strict=True))
    steps: list[dict[str, object]] = [
        {
            "say": f"Set u = {_plain(inner)}. {reasons}",
            "latex": rf"\begin{{aligned}}&u={_tex(inner)}\\&u\in{_tex(inner_set)}\end{{aligned}}",
        },
        {
            "say": (
                f"Then f(x) = F(u) with F(u) = {_plain(outer)}. "
                f"F is {'increasing' if increasing else 'decreasing'} for u ≥ 0"
                + ("." if increasing else ", so the order of the ends reverses.")
            ),
            "latex": (
                rf"F(u)={_tex(outer)}"
                if len(_tex(outer)) <= 14
                else rf"\begin{{aligned}}&F(u)=\\&{_tex(outer)}\end{{aligned}}"
            ),
            "rules": [{"title": title, "latex": rule, "explanation": note}],
        },
    ]
    mapped = []
    for d, image in zip(inners, images, strict=True):
        ends = []
        for end in (d.low, d.high):
            value = (
                sp.limit(outer, U, sp.oo)
                if end.value == sp.oo
                else sp.nsimplify(outer.subs(U, end.value))
            )
            if end.value == sp.oo:
                ends.append(rf"\lim_{{u\to\infty}}F(u)={_tex(value)}")
            else:
                ends.append(rf"F({_tex(end.value)})={_tex(value)}")
        rows = [rf"u\in{_piece_tex(d)}:", *ends]
        mapped.append(r"\\&".join(rows) + rf"\\&\Rightarrow\ y\in\\&\quad{_piece_tex(image)}")
    asymptote = any(d.high.value == sp.oo and image_end_finite(p) for d in inners)
    tail = (
        " As u grows without bound, F(u) comes arbitrarily close to its limit but never reaches it."
        if asymptote
        else ""
    )
    steps.append(
        {
            "say": (
                "Apply F to the ends of each interval of u. Each interval of u gives its own "
                "interval of values; the range is their union. An included end stays included; "
                f"an excluded end stays excluded.{tail}"
            ),
            "latex": r"\begin{aligned}&" + r"\\&".join(dict.fromkeys(mapped)) + r"\end{aligned}",
        }
    )
    steps.append(
        {
            "say": "The range is the set of all values F reaches.",
            "latex": range_rows("R_f", result, _tex),
            "visual": range_line(
                result, "Hatching marks attained output values. Open points are excluded."
            ),
        }
    )
    if exercise == "function" and level == 2:
        steps[0]["rules"] = [
            {
                "title": "Square on an interval",
                "latex": (
                    r"u(x)=(x-h)^2,\quad u\text{ is continuous on }I,\quad "
                    r"u(I)\text{ is an interval}"
                ),
                "explanation": (
                    "If h belongs to the interval, the minimum is 0. Otherwise, the closest "
                    "endpoint gives the lower bound; if it is excluded, that value is only an "
                    "infimum and is not attained. The farthest endpoint gives the upper bound, "
                    "which is attained if at least one farthest endpoint is included. Since the "
                    "square is continuous, every value strictly between the bounds occurs."
                ),
            }
        ]
        steps[0]["visual"] = prompt_graph(exercise, level, p, reveal=True)
    elif exercise == "absolute" and level == 1:
        steps[0]["rules"] = [
            {
                "title": "Absolute value",
                "latex": r"u=|x-h|\ge0,\quad x=h+u\Rightarrow|x-h|=u",
                "explanation": (
                    "Absolute value is never negative. For each u ≥ 0, choose x = h + u; "
                    "then |x − h| = u. The value 0 is attained at the vertex x = h."
                ),
            }
        ]
        steps[1]["visual"] = prompt_graph(exercise, level, p, reveal=True)
    elif exercise == "absolute" and level == 2:
        steps[0]["rules"] = [
            {
                "title": "Absolute value on an interval",
                "latex": (
                    r"u=|x-h|,\quad u\text{ is continuous on }I,\quad "
                    r"u(I)\text{ is an interval}"
                ),
                "explanation": (
                    "The closest point to h gives the least distance; when h belongs to I, "
                    "that distance is 0. The farthest endpoint gives the greatest distance. "
                    "An excluded endpoint makes an extreme open unless another included point "
                    "gives the same distance. Since |x-h| is continuous on I, every distance "
                    "between the extremes occurs."
                ),
            }
        ]
        steps[0]["visual"] = prompt_graph(exercise, level, p, reveal=True)
    elif exercise == "absolute" and level == 3:
        steps[0]["rules"] = [
            {
                "title": "Absolute value on a union of intervals",
                "latex": (r"u=|x-h|,\quad u(I_1\cup I_2)=u(I_1)\cup u(I_2)"),
                "explanation": (
                    "On each domain interval, the nearest point to h gives the least "
                    "distance and the farthest endpoint gives the greatest distance. "
                    "Open ends are not attained. The absolute value is continuous on "
                    "each interval, so every distance between its ends occurs. Take the "
                    "union of the interval images: overlapping parts join, while a gap "
                    "stays missing."
                ),
            }
        ]
        inner_visual = range_line(
            inner_set,
            "Hatching marks inner values reached from the given domain intervals. "
            "Open points are excluded.",
        )
        inner_visual["title"] = f"Inner distance values from vertex x = {p.h}"
        inner_visual["xLabel"] = "u"
        inner_visual["yLabel"] = "Inner values"
        for index, path in enumerate(inner_visual["paths"], start=1):
            path["label"] = f"Part {index} of the inner-value set"
        steps[0]["visual"] = validate_plot(inner_visual)
    elif exercise == "composed" and level == 1:
        if p.inner == ABS:
            latex = r"u=|x-h|\ge0,\quad x=h+u\Rightarrow|x-h|=u"
            explanation = (
                "Absolute value is never negative. For each u ≥ 0, choose x = h + u; "
                "then |x − h| = u. The value 0 occurs at x = h."
            )
        else:
            latex = r"u=(x-h)^2\ge0,\quad x=h+\sqrt{u}\Rightarrow(x-h)^2=u"
            explanation = (
                "A square is never negative. For each u ≥ 0, choose x = h + sqrt(u); "
                "then (x − h)^2 = u. The value 0 occurs at x = h."
            )
        steps[0]["rules"] = [
            {
                "title": "Nonnegative inner values",
                "latex": latex,
                "explanation": explanation,
            }
        ]
        steps[1]["visual"] = prompt_graph(exercise, level, p, reveal=True)
    elif exercise == "composed" and level == 2:
        if p.inner == ABS:
            latex = r"u=|x-h|\ge0,\quad x=h+u\Rightarrow|x-h|=u"
            explanation = (
                "Absolute value is never negative. For each u ≥ 0, choose x = h + u; "
                "then |x − h| = u. The value 0 occurs at x = h."
            )
        else:
            latex = r"u=(x-h)^2\ge0,\quad x=h+\sqrt{u}\Rightarrow(x-h)^2=u"
            explanation = (
                "A square is never negative. For each u ≥ 0, choose x = h + sqrt(u); "
                "then (x − h)^2 = u. The value 0 occurs at x = h."
            )
        steps[0]["rules"] = [
            {
                "title": "Nonnegative inner values",
                "latex": latex,
                "explanation": explanation,
            }
        ]
        steps[1]["visual"] = prompt_graph(exercise, level, p, reveal=True, show_asymptote=False)
        steps[2]["visual"] = prompt_graph(exercise, level, p, reveal=True)
    elif exercise == "composed" and level == 3:
        inner_name = "|x-h|" if p.inner == ABS else "(x-h)^2"
        inner_visual = range_line(
            inner_set,
            "Hatching marks attainable inner values. Open points are excluded.",
        )
        inner_visual["title"] = "Inner values on the stated domain"
        inner_visual["xLabel"] = "u"
        inner_visual["yLabel"] = "Inner values"
        for index, path in enumerate(inner_visual["paths"], start=1):
            path["label"] = f"Part {index} of the inner-value set"
        steps[0]["rules"] = [
            {
                "title": "Inner range on an interval",
                "latex": rf"u={inner_name},\quad u\in{_tex(inner_set)}",
                "explanation": (
                    "Find the nearest and farthest points to x = h. A distance bound is "
                    "included when at least one point attaining it belongs to the domain; "
                    "otherwise it is open. If u is a square, square both distance bounds. "
                    "Since u is continuous on the stated interval, every value between the "
                    "bounds occurs."
                ),
            }
        ]
        steps[0]["visual"] = validate_plot(inner_visual)
        steps[1]["visual"] = prompt_graph(exercise, level, p, reveal=True)
    return steps


def image_end_finite(p: ComposeParams) -> bool:
    return p.outer in (RECIP, EXP, NEGRECIP)


def _sample(p: ComposeParams, q: Piece, bottom: float, top: float) -> list[list[float]]:
    f = sp.lambdify(X, function(p), "math")
    a = float(q.low.value) if q.low.value.is_finite else p.h - 4.0
    b = float(q.high.value) if q.high.value.is_finite else p.h + 4.0
    out = []
    xs = {a + (b - a) * i / 64 for i in range(65)}
    if a <= p.h <= b:
        xs.add(float(p.h))
    for x in sorted(xs):
        y = float(f(x))
        if math.isfinite(y) and bottom <= y <= top:
            out.append([x, y])
    return out


def prompt_graph(
    exercise: str,
    level: int,
    p: ComposeParams,
    *,
    reveal: bool = False,
    show_asymptote: bool = True,
) -> dict[str, Any]:
    kind = CONFIG[(exercise, level)][0]
    pieces = domain_pieces(p, kind)
    is_function_middle = exercise == "function" and level == 2
    is_absolute_basic = exercise == "absolute" and level == 1
    is_absolute_middle = exercise == "absolute" and level == 2
    is_composed_basic = exercise == "composed" and level == 1
    is_composed_middle = exercise == "composed" and level == 2
    is_composed_advanced = exercise == "composed" and level == 3
    f = function(p)
    samples = [_sample(p, q, -50, 50) for q in pieces]
    ys = [y for s in samples for _, y in s]
    bottom, top = min(ys) - 1, max(ys) + 1
    points: list[dict[str, Any]] = []
    revealed_critical = ""
    for q in pieces:
        for end in (q.low, q.high):
            if end.value.is_finite:
                y = float(f.subs(X, end.value))
                if bottom <= y <= top:
                    points.append(
                        {
                            "label": f"x = {end.value}",
                            "x": float(end.value),
                            "y": y,
                            "included": end.included,
                            "tone": "given",
                        }
                    )
        if q.low.value <= p.h <= q.high.value and not any(
            float(point["x"]) == p.h for point in points
        ):
            if (
                q.low.value < p.h < q.high.value
                or (q.low.value == p.h and q.low.included)
                or (q.high.value == p.h and q.high.included)
            ):
                if is_absolute_basic or is_composed_basic or is_composed_middle:
                    if reveal:
                        increasing = (
                            p.outer in INCREASING
                            if is_composed_basic or is_composed_middle
                            else p.outer == PLUS
                        )
                        extremum = "minimum" if increasing else "maximum"
                        revealed_critical = f"{extremum} at x = {p.h}"
                        points.append(
                            {
                                "label": extremum.title(),
                                "x": float(p.h),
                                "y": float(f.subs(X, p.h)),
                                "included": True,
                                "tone": "active",
                            }
                        )
                elif (
                    not is_function_middle
                    and not is_absolute_middle
                    and not is_composed_middle
                    and not is_composed_advanced
                ):
                    points.append(
                        {
                            "label": f"x = {p.h}",
                            "x": float(p.h),
                            "y": float(f.subs(X, p.h)),
                            "included": True,
                            "tone": "given",
                        }
                    )
    if exercise == "absolute" and level == 3:
        unique_points: dict[tuple[float, float], dict[str, Any]] = {}
        for point in points:
            key = (float(point["x"]), float(point["y"]))
            existing = unique_points.get(key)
            if existing is None:
                unique_points[key] = point
            else:
                existing["included"] = bool(existing["included"]) or bool(point["included"])
        points = list(unique_points.values())
    if is_function_middle and reveal:
        q = pieces[0]
        contains_vertex = (
            q.low.value < p.h < q.high.value
            or (q.low.value == p.h and q.low.included)
            or (q.high.value == p.h and q.high.included)
        )
        if contains_vertex:
            revealed_critical = f"vertex x = {p.h}"
            points.append(
                {
                    "label": "Vertex",
                    "x": float(p.h),
                    "y": float(f.subs(X, p.h)),
                    "included": True,
                    "tone": "active",
                }
            )
        else:
            nearest = q.high if q.high.value < p.h else q.low
            marker = next(point for point in points if point["x"] == float(nearest.value))
            revealed_critical = f"nearest domain endpoint x = {nearest.value}"
            marker["label"] = f"Nearest domain endpoint x = {nearest.value}"
            marker["tone"] = "active"
    if is_absolute_middle and reveal:
        q = pieces[0]
        contains_vertex = (
            q.low.value < p.h < q.high.value
            or (q.low.value == p.h and q.low.included)
            or (q.high.value == p.h and q.high.included)
        )
        if contains_vertex:
            farthest_count = sum(
                abs(end.value - p.h) == max(abs(e.value - p.h) for e in (q.low, q.high))
                for end in (q.low, q.high)
            )
            farthest_label = "endpoints" if farthest_count > 1 else "endpoint"
            revealed_critical = f"vertex and farthest {farthest_label}"
            points.append(
                {
                    "label": "Vertex",
                    "x": float(p.h),
                    "y": float(f.subs(X, p.h)),
                    "included": True,
                    "tone": "active",
                }
            )
        else:
            nearest = q.high if q.high.value < p.h else q.low
            marker = next(point for point in points if point["x"] == float(nearest.value))
            marker["label"] = f"Nearest domain endpoint x = {nearest.value}"
            marker["tone"] = "active"
            revealed_critical = "nearest and farthest endpoints"
        farthest_distance = max(abs(end.value - p.h) for end in (q.low, q.high))
        for end in (q.low, q.high):
            if abs(end.value - p.h) == farthest_distance:
                marker = next(point for point in points if point["x"] == float(end.value))
                marker["label"] = f"Farthest domain endpoint x = {end.value}"
                marker["tone"] = "active"
    if is_composed_advanced and reveal:
        q, image = pieces[0], inner_pieces(p, kind)[0]
        increasing = p.outer in INCREASING

        def distance_at(x: sp.Expr) -> sp.Expr:
            distance = abs(x - p.h)
            return distance if p.inner == ABS else distance**2

        for inner_end, is_low in ((image.low, True), (image.high, False)):
            if not inner_end.included:
                continue
            candidates = [
                end.value
                for end in (q.low, q.high)
                if end.included and distance_at(end.value) == inner_end.value
            ]
            if inner_end.value == 0 and not candidates:
                candidates = [sp.Integer(p.h)]
            is_minimum = is_low == increasing
            label = "Minimum" if is_minimum else "Maximum"
            for x_value in candidates:
                marker = next((point for point in points if point["x"] == float(x_value)), {})
                if not marker:
                    marker = {
                        "label": label,
                        "x": float(x_value),
                        "y": float(f.subs(X, x_value)),
                        "included": True,
                        "tone": "active",
                    }
                    points.append(marker)
                else:
                    marker["label"] = label
                    marker["tone"] = "active"
        revealed_critical = "attained minimum and maximum"
    xs = [x for s in samples for x, _ in s] + [float(pt["x"]) for pt in points]
    unbounded_real = any(q.low.value == -sp.oo and q.high.value == sp.oo for q in pieces)
    paths: list[dict[str, Any]] = []
    for i, sample in enumerate(samples):
        if len(sample) < 2:
            continue
        if unbounded_real:
            h = float(p.h)
            left = [pt for pt in sample if pt[0] <= h]
            right = [pt for pt in sample if pt[0] >= h]
            if len(left) >= 2:
                paths.append(
                    {
                        "label": "Left branch",
                        "points": list(reversed(left)),
                        "tone": "given",
                        "arrow": True,
                    }
                )
            if len(right) >= 2:
                paths.append(
                    {"label": "Right branch", "points": right, "tone": "given", "arrow": True}
                )
        else:
            paths.append({"label": f"Piece {i + 1}", "points": sample, "tone": "given"})
    has_horizontal_asymptote = unbounded_real and image_end_finite(p)
    reveal_asymptote = reveal and show_asymptote
    if has_horizontal_asymptote and (reveal_asymptote or not is_composed_middle):
        limit = float(sp.limit(function(p), X, sp.oo))
        # The existing renderer dashes untinted paths at odd indexes.
        paths.insert(
            1,
            {
                "label": f"Horizontal asymptote y = {limit:g}",
                "points": [[min(xs) - 1, limit], [max(xs) + 1, limit]],
            },
        )
    if revealed_critical:
        if is_absolute_middle:
            description = f"Active markers show the {revealed_critical}. Open points are excluded."
        elif is_composed_middle and reveal_asymptote:
            limit = float(sp.limit(function(p), X, sp.oo))
            description = (
                f"Active marker shows the {revealed_critical}. Dashed line y = {limit:g} is "
                "approached but not reached. Arrows show continuation."
            )
        elif is_composed_middle:
            description = f"Active marker shows the {revealed_critical}. Arrows show continuation."
        elif is_composed_advanced:
            description = (
                "Active markers show attained extrema. Open points are excluded. "
                "Filled points are included."
            )
        elif is_absolute_basic or is_composed_basic:
            description = (
                f"Active marker shows the {revealed_critical}. "
                "Arrows show the graph continues beyond the frame."
            )
        else:
            description = (
                f"Active marker shows the {revealed_critical}. "
                "Open points are excluded. Filled points belong to the graph."
            )
    elif has_horizontal_asymptote and not is_composed_middle:
        description = (
            "Continues past window. Dashed: asymptote. Open points are excluded. "
            "Filled points are included."
        )
    elif is_absolute_basic or is_composed_basic or is_composed_middle:
        description = "The two branches continue beyond the frame."
    elif unbounded_real:
        description = "Continues past window. Filled points are included."
    else:
        description = "Open points are excluded. Filled points belong to the graph."
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "title": "Given function",
            "description": description,
            "x": [min(xs) - 1, max(xs) + 1],
            "y": [bottom, top],
            "xLabel": "x",
            "yLabel": "y",
            "paths": paths,
            "points": points,
        }
    )


def compose_params(record: dict[str, object]) -> tuple[str, int, ComposeParams] | None:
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
    exercise, level = _kind(version)
    return exercise, level, generator.draw(code.seed)


def compose_steps(record: dict[str, object]) -> list[dict[str, object]] | None:
    data = compose_params(record)
    return None if data is None else explain(*data)


def compose_prompt(record: dict[str, object]) -> dict[str, Any] | None:
    data = compose_params(record)
    return None if data is None else prompt_graph(*data)
