"""Reveal-time steps for the leveled logarithm-of-a-fraction domain families."""

from __future__ import annotations

from typing import Any

import sympy as sp

from app.engine.generators.analysis_log_fraction_levels import (
    LogFractionLevelParams,
    X,
    advanced_domain,
    advanced_fraction,
    advanced_kind,
    bounded,
    domain,
    fraction,
    log_domain,
    midpoint,
    root_term,
)
from app.visuals.plot2d import validate_plot

LOG_RULE = {
    "title": "Logarithm domain",
    "latex": r"\begin{aligned}&\log(u)\in\mathbb{R}\\&\iff u>0\end{aligned}",
    "explanation": "A real logarithm needs a positive input.",
}
QUOTIENT_RULE = {
    "title": "Sign of a quotient",
    "latex": r"\frac{p}{q}>0,\quad q\ne0",
    "explanation": (
        "p and q must have the same sign. The sign can change only where p or q is zero, "
        "so test one value in each part."
    ),
}
ROOT_RULE = {
    "title": "Square-root domain",
    "latex": r"\begin{aligned}&\sqrt{u}\in\mathbb{R}\\&\iff u\ge0\end{aligned}",
    "explanation": (
        "Zero is allowed under a square root. Its endpoint is included "
        "unless another condition excludes it."
    ),
}
QUOTIENT_GE_RULE = {
    "title": "Nonnegative quotient",
    "latex": r"\frac{p}{q}\ge0,\quad q\ne0",
    "explanation": (
        "Either p and q have the same sign, or p = 0. "
        "A zero of the numerator is included; a zero of the denominator never is."
    ),
}
LOG_GE_RULE = {
    "title": "Nonnegative logarithm",
    "latex": r"b>1:\quad \log_b(u)\ge0\iff u\ge1",
    "explanation": (
        "A logarithm with base greater than 1 is increasing and is zero at input 1. "
        "This rule applies to the natural logarithm and to any base above 1."
    ),
}
LOG_ZERO_RULE = {
    "title": "Zero of a logarithm",
    "latex": r"\begin{aligned}&\log(u)=0\\&\iff u=1\end{aligned}",
    "explanation": "For any valid base, log 1 = 0, and 1 is the only input with this value.",
}


def _tex(value: sp.Basic) -> str:
    return str(sp.latex(value))


def _two_lines(left: str, right: str) -> str:
    """Put each side of an equivalence on its own line so narrow screens need no scrolling."""
    return rf"\begin{{aligned}}&{left}\\&\Leftrightarrow\,{right}\end{{aligned}}"


def _label(value: sp.Expr) -> str:
    return str(value)


def _condition(result: sp.Set) -> str:
    """A single interval as an inequality in x; anything else as set membership."""
    if not isinstance(result, sp.Interval):
        return rf"x\in{_set_tex(result)}"
    low = "<" if result.left_open else r"\le "
    high = "<" if result.right_open else r"\le "
    if result.start == -sp.oo:
        return rf"x{high}{_tex(result.end)}"
    if result.end == sp.oo:
        return rf"x{'>' if result.left_open else r'\ge '}{_tex(result.start)}"
    return rf"{_tex(result.start)}{low}x{high}{_tex(result.end)}"


def _set_block(name: str, result: sp.Set) -> str:
    """Name = set, with each further union part on its own line for narrow screens."""
    return rf"\begin{{aligned}}{name}&={_set_tex(result, r'\\&\cup')}\end{{aligned}}"


def _set_tex(result: sp.Set, joiner: str = r"\cup") -> str:
    parts = result.args if isinstance(result, sp.Union) else (result,)
    pieces = []
    for part in parts:
        if not isinstance(part, sp.Interval):
            raise TypeError("A domain part must be an interval")
        left = "(" if part.left_open else "["
        right = ")" if part.right_open else "]"
        pieces.append(rf"{left}{_tex(part.start)},{_tex(part.end)}{right}")
    return joiner.join(pieces)


def number_line(result: sp.Set, description: str) -> dict[str, Any]:
    """Hatch every interval of the set and mark only its finite endpoints."""
    parts = result.args if isinstance(result, sp.Union) else (result,)
    finite = sorted(
        {float(value) for part in parts for value in (part.start, part.end) if value.is_finite}
    )
    lo, hi = finite[0] - 2, finite[-1] + 2
    paths: list[dict[str, Any]] = []
    points: dict[float, dict[str, Any]] = {}
    for part in parts:
        if not isinstance(part, sp.Interval):
            raise TypeError("A domain part must be an interval")
        start, end = part.start, part.end
        if start == -sp.oo:
            path = [[float(end), 0], [lo + 0.25, 0]]
        elif end == sp.oo:
            path = [[float(start), 0], [hi - 0.25, 0]]
        else:
            path = [[float(start), 0], [float(end), 0]]
        paths.append(
            {
                "label": f"Part {len(paths) + 1} of the domain",
                "points": path,
                "tone": "domain",
                "arrow": not (start.is_finite and end.is_finite),
            }
        )
        for value, included in ((start, not part.left_open), (end, not part.right_open)):
            if value.is_finite:
                key = float(value)
                old = points.get(key)
                points[key] = {
                    "label": _label(value),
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
            "title": "Domain on the number line",
            "description": description,
            "x": [lo, hi],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Domain",
            "paths": paths,
            "points": [points[key] for key in sorted(points)],
        }
    )


def _sign_rows(num: sp.Expr, den: sp.Expr, middle_test: sp.Expr | None = None) -> tuple[str, str]:
    """One row per part of the line, with a test value and the sign of the quotient."""
    cuts = sorted({sp.solve(num, X)[0], sp.solve(den, X)[0]})
    pairs = list(zip(cuts, cuts[1:], strict=False))
    integer_between_cuts = sp.floor(cuts[0]) + 1
    if not integer_between_cuts < cuts[-1]:
        integer_between_cuts = (cuts[0] + cuts[-1]) / 2
    interior_test = middle_test if middle_test is not None else integer_between_cuts
    if not cuts[0] < interior_test < cuts[-1]:
        raise ValueError("The sign-chart test value must lie between the critical points")
    tests = [sp.ceiling(cuts[0]) - 1, interior_test, sp.floor(cuts[-1]) + 1]
    labels = (
        [rf"x<{_tex(cuts[0])}"]
        + [rf"{_tex(left)}<x<{_tex(right)}" for left, right in pairs]
        + [rf"x>{_tex(cuts[-1])}"]
    )
    rows = []
    for label, test in zip(labels, tests, strict=True):
        value = (num / den).subs(X, test)
        sign = r"+" if value > 0 else r"-"
        rows.append(rf"{label}:&\quad {sign}")
    values = [_label(test) for test in tests]
    spoken = ", ".join(values[:-1]) + f" and {values[-1]}"
    return r"\begin{aligned}" + r"\\".join(rows) + r"\end{aligned}", spoken


def _log_steps(
    num: sp.Expr, den: sp.Expr, log_set: sp.Set, middle_test: sp.Expr
) -> list[dict[str, object]]:
    ratio = rf"\frac{{{_tex(num)}}}{{{_tex(den)}}}"
    zero, pole = sp.solve(num, X)[0], sp.solve(den, X)[0]
    table, spoken = _sign_rows(num, den, middle_test)
    return [
        {
            "say": "The logarithm argument must be positive.",
            "latex": rf"{ratio}>0",
            "rules": [LOG_RULE],
        },
        {
            "say": (
                f"The numerator {_label(num)} is zero at x = {_label(zero)}. "
                f"The denominator {_label(den)} is zero at x = {_label(pole)}. "
                "The sign can change only at these points."
            ),
            "latex": rf"x={_tex(zero)},\qquad x={_tex(pole)}",
        },
        {
            "say": f"Test one value in each part of the number line: x = {spoken}.",
            "latex": table,
            "rules": [QUOTIENT_RULE],
        },
        {
            "say": (
                f"Keep the positive parts. Exclude x = {_label(zero)} (the argument is 0) "
                f"and x = {_label(pole)} (division by zero)."
            ),
            "latex": _set_block(r"D_{\log}", log_set),
        },
    ]


def explain_basic(p: LogFractionLevelParams) -> list[dict[str, object]]:
    num, den = fraction(p)
    result = log_domain(p)
    steps = _log_steps(num, den, result, p.a + 1)
    shape = "between the critical points" if bounded(p) else "outside the critical points"
    steps[-1]["say"] = str(steps[-1]["say"]) + " This is the complete domain."
    steps[-1]["latex"] = _set_block("D_f", result)
    steps[-1]["visual"] = number_line(
        result,
        f"The fraction is positive {shape}. Both critical points are excluded.",
    )
    return steps


def explain_middle(p: LogFractionLevelParams) -> list[dict[str, object]]:
    num, den = fraction(p)
    log_set = log_domain(p)
    radicand, root_set = root_term(p)
    c = sp.solve(radicand, X)[0]
    result = domain(p, True)
    solved = rf"x\ge{_tex(c)}" if root_set.start == c else rf"x\le{_tex(c)}"
    if result == log_set:
        exclusion = (
            "the logarithm argument is 0"
            if sp.simplify(num.subs(X, c)) == 0
            else "the fraction is undefined"
        )
        why = (
            "The root condition keeps the full logarithm domain. "
            f"x = {_label(c)} remains excluded because {exclusion} there."
        )
    elif result.contains(c) is sp.S.true:
        direction = "below" if root_set.start == c else "above"
        why = (
            f"The root endpoint x = {_label(c)} is in the logarithm's domain, so it is included. "
            f"Values {direction} it are removed."
        )
    else:
        why = (
            "The root condition removes the entire left logarithm interval; "
            "the right interval remains."
        )
    return _log_steps(num, den, log_set, p.a + 1) + [
        {
            "say": "The square-root input must be nonnegative.",
            "latex": _two_lines(rf"{_tex(radicand)}\ge0", solved),
            "rules": [ROOT_RULE],
        },
        {
            "say": f"Intersect both conditions. {why}",
            "latex": (
                rf"\begin{{aligned}}D_f&=D_{{\log}}\\&\quad\cap\{{{solved}\}}\\"
                rf"&={_set_tex(result, r'\\&\cup')}\end{{aligned}}"
            ),
            "visual": number_line(
                result,
                "Hatching shows the domain. Filled points are included. Open points are excluded.",
            ),
        },
    ]


def explain_advanced(p: LogFractionLevelParams) -> list[dict[str, object]]:
    num, den = advanced_fraction(p)
    ratio = rf"\frac{{{_tex(num)}}}{{{_tex(den)}}}"
    log_set = sp.solve_univariate_inequality(num / den > 0, X, relational=False)
    result = advanced_domain(p)
    steps = _log_steps(num, den, log_set, p.a + 1)
    if advanced_kind(p) == 3:
        if bounded(p):
            m = midpoint(p)
            solve = _two_lines(rf"{_tex(num)}={_tex(den)}", rf"x={_tex(m)}")
            final = f"Remove x = {_label(m)} from the logarithm's domain."
        else:
            solve = (
                rf"\begin{{aligned}}&{_tex(num)}={_tex(den)}\\"
                r"&\text{has no solution}\end{aligned}"
            )
            final = (
                "The fraction never equals 1, so nothing is removed. "
                "The domain is the logarithm's domain."
            )
        final_latex = _set_block("D_f", result)
        steps += [
            {
                "say": "A denominator cannot be zero, so the logarithm must not be 0.",
                "latex": _two_lines(rf"\log\left({ratio}\right)\ne0", rf"{ratio}\ne1"),
                "rules": [LOG_ZERO_RULE],
            },
            {"say": "Find where the fraction equals 1.", "latex": solve},
        ]
    else:
        n2, d2 = sp.expand(num - den), den
        diff = n2 / d2
        steps += [
            {
                "say": (
                    "A square root needs a nonnegative input, so the logarithm must be at least 0."
                ),
                "latex": _two_lines(rf"\log\left({ratio}\right)\ge0", rf"{ratio}\ge1"),
                "rules": [LOG_GE_RULE],
            },
            {
                "say": "Move 1 to the left side and write one fraction.",
                "latex": _two_lines(rf"{ratio}-1\ge0", rf"\frac{{{_tex(n2)}}}{{{_tex(d2)}}}\ge0"),
            },
        ]
        sol = sp.solve_univariate_inequality(diff >= 0, X, relational=False)
        new = rf"\frac{{{_tex(n2)}}}{{{_tex(d2)}}}"
        crit = sp.solve(n2, X)
        if crit:
            table, spoken = _sign_rows(n2, d2)
            steps += [
                {
                    "say": (
                        f"The new numerator is zero at x = {_label(crit[0])}; the denominator "
                        f"is zero at x = {_label(sp.solve(d2, X)[0])}. Test x = {spoken}."
                    ),
                    "latex": table,
                    "rules": [QUOTIENT_GE_RULE],
                },
                {
                    "say": (
                        f"Keep the nonnegative part. At x = {_label(crit[0])} the original "
                        "fraction equals 1, so this endpoint is included."
                    ),
                    "latex": _two_lines(rf"{new}\ge0", _condition(sol)),
                },
            ]
        else:
            sign_word, need = ("positive", ">") if n2 > 0 else ("negative", "<")
            steps.append(
                {
                    "say": (
                        f"The numerator {_label(n2)} is {sign_word}, so the denominator "
                        f"must also be {sign_word}. It cannot be zero."
                    ),
                    "latex": _two_lines(rf"{_tex(d2)}{need}0", _condition(sol)),
                    "rules": [QUOTIENT_GE_RULE],
                }
            )
        final = (
            "Intersect with the logarithm domain: keep x where the fraction is at least 1. "
            "A fraction at least 1 is positive, so this also satisfies the logarithm condition."
        )
        joined_result = _set_tex(result, r"\\&\cup")
        final_latex = (
            rf"\begin{{aligned}}D_f&=D_{{\log}}\cap\left\{{x:\ {ratio}\ge1\right\}}\\&="
            rf"{joined_result}\end{{aligned}}"
        )
    steps.append(
        {
            "say": final,
            "latex": final_latex,
            "visual": number_line(
                result,
                "Hatching shows the domain. Filled points are included. Open points are excluded.",
            ),
        }
    )
    return steps
