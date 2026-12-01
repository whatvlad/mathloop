"""Section 02 numeric sequences: reveal-time staged steps for types 02.01 to 02.04.

02.01 (limit of a rational or root sequence) reuses frozen `analysis1-limits-*`
versions at L1 and L2; 02.02 (monotonicity and the relevant index range) reuses
frozen `analysis1-limits-monotone-*` versions at L2 and L3; 02.04 (exponential
limits and e) reuses frozen e-families at L2 and L3. They keep their
statements, codes and answers; only the staged steps revealed for them are
fuller than the stored one-line method. The new versions live in
`generators.analysis_sequence_levels`. Every diagram shows discrete terms as
points, never as a continuous curve.
"""

from __future__ import annotations

import math
from collections.abc import Callable
from fractions import Fraction
from typing import Any

from app.engine import practice as engine
from app.engine.codes import parse_code
from app.engine.generators import analysis_sequence_levels as levels
from app.engine.generators.analysis_sequence_levels import frac, shift, term
from app.visuals.plot2d import validate_plot

Step = dict[str, object]

LIMIT_L1 = (
    "analysis1-limits-rational-leading-v1",
    "analysis1-limits-rational-zero-v1",
    "analysis1-limits-rational-growth-v1",
)
LIMIT_L2 = (
    "analysis1-limits-conjugate-sequence-v1",
    "analysis1-limits-product-radical-v1",
    "analysis1-limits-radical-difference-growth-v1",
)
LIMIT_L3 = (levels.SUBSEQUENCE_VERSION,)
MONOTONE_L1 = (levels.MONOTONE_DIFFERENCE_VERSION,)
MONOTONE_L2 = (
    levels.MONOTONE_TRANSFORM_VERSION,
    "analysis1-limits-monotone-conjugate-v1",
    "analysis1-limits-monotone-ratio-v1",
)
MONOTONE_L3 = (
    "analysis1-limits-monotone-rational-v1",
    "analysis1-limits-monotone-factorial-v1",
)
BOUND_L1 = (levels.BOUND_STANDARD_VERSION,)
BOUND_L2 = (levels.BOUND_PARITY_VERSION,)
BOUND_L3 = (levels.BOUND_ATTAINMENT_VERSION,)
E_L1 = (levels.E_STANDARD_VERSION,)
E_L2 = (
    "analysis1-limits-reciprocal-power-v1",
    "analysis1-limits-exponential-power-v1",
    "analysis1-limits-negative-growing-power-v1",
)
E_L3 = (
    "analysis1-limits-logarithmic-power-v1",
    "analysis1-limits-product-of-powers-v1",
    "analysis1-limits-exponential-difference-v1",
)
# New versions reveal their staged steps by default; frozen ones keep their stored reveal.
STAGED = (
    *LIMIT_L3,
    *MONOTONE_L1,
    levels.MONOTONE_TRANSFORM_VERSION,
    *BOUND_L1,
    *BOUND_L2,
    *BOUND_L3,
    *E_L1,
)
VERSIONS = frozenset(
    (
        *LIMIT_L1,
        *LIMIT_L2,
        *LIMIT_L3,
        *MONOTONE_L1,
        *MONOTONE_L2,
        *MONOTONE_L3,
        *BOUND_L1,
        *BOUND_L2,
        *BOUND_L3,
        *E_L1,
        *E_L2,
        *E_L3,
    )
)
TERMS = 20

POWER_RULE = {
    "title": "Reciprocal powers",
    "latex": r"\lim_{n\to\infty}\frac{1}{n^k}=0\quad(k>0)",
    "explanation": "A positive power of n grows without bound, so its reciprocal tends to 0.",
}
CONJUGATE_RULE = {
    "title": "Conjugate",
    "latex": r"\sqrt{A}-\sqrt{B}=\frac{A-B}{\sqrt{A}+\sqrt{B}}\quad(A,B\ge0,\ A+B>0)",
    "explanation": "Multiply and divide by the sum. The difference of the radicands is simpler.",
}
SUBSEQUENCE_RULE = {
    "title": "Subsequences",
    "latex": r"a_n\to L\ \Longleftrightarrow\ a_{2k}\to L\text{ and }a_{2k-1}\to L",
    "explanation": (
        "Every subsequence of a convergent sequence has the same limit. The even and "
        "odd indices together cover all indices, so equal limits give convergence."
    ),
}


# --- Diagram -------------------------------------------------------------------------


def _label(text: str) -> str:
    return "".join(ch for ch in text if ch.isalnum() or ch in " .,():/+=-")[:120]


def terms_plot(
    values: list[float],
    lines: list[tuple[str, float]],
    title: str,
    description: str,
) -> dict[str, object]:
    """The first terms as discrete points with labelled horizontal reference lines."""
    xs = list(range(1, 1 + len(values)))
    finite = [v for v in values if math.isfinite(v)] + [y for _, y in lines]
    low, high = min(finite), max(finite)
    pad = max(0.15 * (high - low), 0.5)
    window = (low - pad, high + pad)
    paths: list[dict[str, object]] = [
        {
            "label": _label(name),
            "points": [[0, y], [xs[-1] + 1, y]],
            "tone": "given-secondary" if index == 0 else "given-tertiary",
        }
        for index, (name, y) in enumerate(lines)
    ]
    points = [
        {"label": f"a({n})", "x": float(n), "y": float(v)}
        for n, v in zip(xs, values, strict=True)
        if window[0] <= v <= window[1]
    ]
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "title": _label(title),
            "description": _label(description),
            "x": [0.0, float(xs[-1] + 1)],
            "y": [float(window[0]), float(window[1])],
            "xLabel": "n",
            "yLabel": "a(n)",
            "paths": paths,
            "points": points,
        }
    )


def _values(function: Callable[[int], float], count: int = TERMS) -> list[float]:
    return [function(n) for n in range(1, count + 1)]


def _plain(value: Fraction) -> str:
    """A rational number for a diagram label, which cannot contain LaTeX."""
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def _limit_line(value: Fraction) -> list[tuple[str, float]]:
    return [(f"Limit {_plain(value)}", float(value))]


def _fraction(value: object) -> Fraction:
    """An exact rational from a SymPy Rational or an int."""
    return Fraction(str(value))


def _signed(coefficient: int, body: str) -> str:
    """`coefficient*body` with a bare sign for -1 and 1."""
    return ("-" if coefficient < 0 else "") + term(abs(coefficient), body)


def _terms(description: str, values: list[float], limit: Fraction | None) -> dict[str, object]:
    return terms_plot(
        values,
        [] if limit is None else _limit_line(limit),
        "Terms of the sequence",
        description,
    )


# --- L1: compare powers ----------------------------------------------------------------


def _rational_leading(a: int, b: int, c: int) -> list[Step]:
    value = Fraction(-a, c + 1)
    formula = rf"\frac{{{term(a, 'n^3')}+{term(b, 'n')}+{c}}}{{n-{c + 1}n^3}}"
    return [
        {"say": "Write the sequence.", "latex": rf"a_n={formula}"},
        {
            "say": "Compare the highest powers of n. Both have degree 3.",
            "latex": rf"\frac{{{term(a, 'n^3')}}}{{-{c + 1}n^3}}",
        },
        {
            "say": "Divide the numerator and the denominator by n cubed.",
            "latex": rf"a_n=\frac{{{a}+\frac{{{b}}}{{n^2}}+\frac{{{c}}}{{n^3}}}}"
            rf"{{\frac{{1}}{{n^2}}-{c + 1}}}",
            "rules": [POWER_RULE],
        },
        {
            "say": "Let n tend to infinity. Every fraction with a power of n tends to 0.",
            "latex": rf"\lim_{{n\to\infty}}a_n=\frac{{{a}+0+0}}{{0-{c + 1}}}={frac(value)}",
            "visual": _terms(
                f"The points a(n) approach the line y = {_plain(value)}.",
                _values(lambda n: (a * n**3 + b * n + c) / (n - (c + 1) * n**3)),
                value,
            ),
        },
    ]


def _rational_zero(a: int, b: int, c: int) -> list[Step]:
    return [
        {
            "say": "Write the sequence.",
            "latex": rf"a_n=\frac{{{term(a, 'n')}+{b}}}{{{term(c, 'n^2')}+1}}",
        },
        {
            "say": "Compare the highest powers of n. The denominator has the higher degree.",
            "latex": r"\deg(\text{numerator})=1<2=\deg(\text{denominator})",
        },
        {
            "say": "Divide the numerator and the denominator by n squared.",
            "latex": rf"a_n=\frac{{\frac{{{a}}}{{n}}+\frac{{{b}}}{{n^2}}}}"
            rf"{{{c}+\frac{{1}}{{n^2}}}}",
            "rules": [POWER_RULE],
        },
        {
            "say": "Let n tend to infinity. The denominator tends to a nonzero number.",
            "latex": rf"\lim_{{n\to\infty}}a_n=\frac{{0+0}}{{{c}+0}}=0",
            "visual": _terms(
                "The points a(n) approach the line y = 0.",
                _values(lambda n: (a * n + b) / (c * n * n + 1)),
                Fraction(0),
            ),
        },
    ]


def _rational_growth(a: int, b: int, c: int) -> list[Step]:
    sign = 1 if (a + b + c) % 2 == 0 else -1
    lead = _signed(sign * a, "n^2")
    top = _signed(sign * a, "n")
    result = r"+\infty" if sign > 0 else r"-\infty"
    return [
        {"say": "Write the sequence.", "latex": rf"a_n=\frac{{{lead}+{b}}}{{{term(c, 'n')}+1}}"},
        {
            "say": "Compare the highest powers of n. The numerator has the higher degree.",
            "latex": r"\deg(\text{numerator})=2>1=\deg(\text{denominator})",
        },
        {
            "say": "Divide the numerator and the denominator by n.",
            "latex": rf"a_n=\frac{{{top}+\frac{{{b}}}{{n}}}}{{{c}+\frac{{1}}{{n}}}}",
            "rules": [POWER_RULE],
        },
        {
            "say": (
                "The denominator tends to a positive number. The numerator grows without "
                "bound with the sign of its leading coefficient."
            ),
            "latex": rf"{top}+\frac{{{b}}}{{n}}\to{result},\qquad {c}+\frac{{1}}{{n}}\to{c}"
            rf"\quad\Longrightarrow\quad\lim_{{n\to\infty}}a_n={result}",
            "visual": _terms(
                "The points a(n) grow without bound in absolute value.",
                _values(lambda n: (sign * a * n * n + b) / (c * n + 1)),
                None,
            ),
        },
    ]


# --- L2: rationalize and track leading terms -------------------------------------------


def _conjugate_sequence(a: int, b: int, c: int) -> list[Step]:
    left = rf"\sqrt{{n^2+{2 * (a + b)}n+{c}}}"
    right = rf"\sqrt{{n^2+{2 * b}n}}"
    return [
        {
            "say": "Write the sequence. It has the form infinity minus infinity.",
            "latex": rf"a_n={left}-{right}",
        },
        {
            "say": "Multiply and divide by the sum of the two roots.",
            "latex": rf"a_n=\frac{{(n^2+{2 * (a + b)}n+{c})-(n^2+{2 * b}n)}}{{{left}+{right}}}",
            "rules": [CONJUGATE_RULE],
        },
        {
            "say": "Simplify the numerator. The terms with n squared cancel.",
            "latex": rf"a_n=\frac{{{2 * a}n+{c}}}{{{left}+{right}}}",
        },
        {
            "say": (
                "Divide the numerator and the denominator by n. For n > 0, n is the "
                "square root of n squared."
            ),
            "latex": rf"a_n=\frac{{{2 * a}+\frac{{{c}}}{{n}}}}"
            rf"{{\sqrt{{1+\frac{{{2 * (a + b)}}}{{n}}+\frac{{{c}}}{{n^2}}}}"
            rf"+\sqrt{{1+\frac{{{2 * b}}}{{n}}}}}}",
            "rules": [POWER_RULE],
        },
        {
            "say": "Let n tend to infinity. Each root tends to 1.",
            "latex": rf"\lim_{{n\to\infty}}a_n=\frac{{{2 * a}}}{{1+1}}={a}",
            "visual": _terms(
                f"The points a(n) approach the line y = {a}.",
                _values(
                    lambda n: (
                        (2 * a * n + c)
                        / (math.sqrt(n * n + 2 * (a + b) * n + c) + math.sqrt(n * n + 2 * b * n))
                    )
                ),
                Fraction(a),
            ),
        },
    ]


def _product_radical(a: int, b: int, c: int) -> list[Step]:
    value = Fraction(c * (a + b), 2)
    scale = "" if c == 1 else str(c)
    times = "" if c == 1 else rf"{c}\cdot"
    root = rf"\sqrt{{(n+{a})(n+{b})}}"
    return [
        {
            "say": "Write the sequence. The bracket has the form infinity minus infinity.",
            "latex": rf"a_n={scale}\left({root}-n\right)",
        },
        {
            "say": "Multiply and divide the bracket by the sum of the root and n.",
            "latex": rf"a_n={scale}\frac{{(n+{a})(n+{b})-n^2}}{{{root}+n}}",
            "rules": [CONJUGATE_RULE],
        },
        {
            "say": "Expand the numerator. The terms with n squared cancel.",
            "latex": rf"(n+{a})(n+{b})-n^2={a + b}n+{a * b}",
        },
        {
            "say": "Divide the numerator and the denominator by n.",
            "latex": rf"a_n={scale}\frac{{{a + b}+\frac{{{a * b}}}{{n}}}}"
            rf"{{\sqrt{{\left(1+\frac{{{a}}}{{n}}\right)\left(1+\frac{{{b}}}{{n}}\right)}}+1}}",
            "rules": [POWER_RULE],
        },
        {
            "say": "Let n tend to infinity. The root tends to 1.",
            "latex": rf"\lim_{{n\to\infty}}a_n={times}\frac{{{a + b}}}{{1+1}}={frac(value)}",
            "visual": _terms(
                f"The points a(n) approach the line y = {_plain(value)}.",
                _values(
                    lambda n: c * (a + b + a * b / n) / (math.sqrt((1 + a / n) * (1 + b / n)) + 1)
                ),
                value,
            ),
        },
    ]


def _radical_difference_growth(a: int, b: int, c: int) -> list[Step]:
    slope, square, gap = c + 1, (c + 1) ** 2 + a - 3, a - 3
    root = rf"\sqrt{{{square}n^2+{b}}}"
    numerator = f"{_signed(gap, 'n^2')}+{b}" if gap else str(b)
    if gap == 0:
        result, compare = "0", rf"\sqrt{{{square}}}={slope}"
        say = "The leading terms are equal, so only the constant remains in the numerator."
        final = rf"a_n=\frac{{{b}}}{{{root}+{slope}n}}\to0"
    else:
        result = r"+\infty" if gap > 0 else r"-\infty"
        compare = rf"\sqrt{{{square}}}{'>' if gap > 0 else '<'}{slope}"
        say = "The numerator keeps a term with n squared. Divide by n to compare the growth."
        final = (
            rf"a_n=\frac{{{_signed(gap, 'n')}+\frac{{{b}}}{{n}}}}"
            rf"{{\sqrt{{{square}+\frac{{{b}}}{{n^2}}}}+{slope}}}\to{result}"
        )
    return [
        {"say": "Write the sequence.", "latex": rf"a_n={root}-{slope}n"},
        {
            "say": (
                "Compare the leading terms. The root behaves like the square root of its "
                "leading coefficient times n."
            ),
            "latex": rf"{root}\approx\sqrt{{{square}}}\,n,\qquad {compare}",
        },
        {
            "say": "Multiply and divide by the sum to remove the root from the numerator.",
            "latex": rf"a_n=\frac{{({square}n^2+{b})-{slope**2}n^2}}{{{root}+{slope}n}}"
            rf"=\frac{{{numerator}}}{{{root}+{slope}n}}",
            "rules": [CONJUGATE_RULE],
        },
        {
            "say": say,
            "latex": final + rf"\quad\Longrightarrow\quad\lim_{{n\to\infty}}a_n={result}",
            "rules": [POWER_RULE],
            "visual": _terms(
                "The points a(n) approach the line y = 0."
                if gap == 0
                else "The points a(n) grow without bound in absolute value.",
                _values(lambda n: (gap * n * n + b) / (math.sqrt(square * n * n + b) + slope * n)),
                Fraction(0) if gap == 0 else None,
            ),
        },
    ]


# --- L3: oscillation and distinct subsequence limits ----------------------------------


def _subsequences(params: levels.SequenceParams) -> list[Step]:
    data = levels.subsequence_data(params)
    p, q, r, variant = params.p % 5, params.q, params.r, params.variant
    even, odd = _fraction(data["even"]), _fraction(data["odd"])
    first: list[Step] = [
        {"say": "Write the sequence.", "latex": rf"a_n={data['latex']}"},
        {
            "say": "Use the sign factor. It is 1 for even n and -1 for odd n.",
            "latex": r"(-1)^{2k}=1,\qquad(-1)^{2k-1}=-1",
        },
    ]
    middle: list[Step]
    if variant in (0, 1):
        radicand = f"n^2+{2 * q}n" if variant == 0 else f"n^2+{q}"
        top = f"{2 * q}n" if variant == 0 else str(q)
        limit_b = (
            rf"b_n=\frac{{{2 * q}}}{{\sqrt{{1+\frac{{{2 * q}}}{{n}}}}+1}}"
            rf"\to\frac{{{2 * q}}}{{2}}={q}"
            if variant == 0
            else rf"0<b_n<\frac{{{q}}}{{2n}}\to0"
        )
        middle = [
            {
                "say": "Write the sequence with the sign factor and a root difference b_n.",
                "latex": rf"a_n={shift(p)}(-1)^n b_n,\qquad b_n=\sqrt{{{radicand}}}-n",
            },
            {
                "say": "Rationalize the root difference.",
                "latex": rf"b_n=\sqrt{{{radicand}}}-n=\frac{{{top}}}{{\sqrt{{{radicand}}}+n}}",
                "rules": [CONJUGATE_RULE],
            },
            {
                "say": "Find the limit of b_n by tracking the leading terms.",
                "latex": limit_b,
                "rules": [POWER_RULE],
            },
        ]
        branch = (
            rf"a_{{2k}}={shift(p)}b_{{2k}}\to{frac(even)},\qquad"
            rf"a_{{2k-1}}={p if p else ''}-b_{{2k-1}}\to{frac(odd)}"
        )
    elif variant == 2:
        middle = [
            {
                "say": "Write the even-indexed and the odd-indexed terms separately.",
                "latex": rf"a_{{2k}}=\frac{{{term(q, 'n^2')}+n}}{{{term(r, 'n^2')}+1}},\qquad"
                rf"a_{{2k-1}}=\frac{{-{term(q, 'n^2')}+n}}{{{term(r, 'n^2')}+1}}"
                r"\quad(n=2k\text{ or }n=2k-1)",
            },
            {
                "say": (
                    "Both fractions have degree 2 in the numerator and the denominator. "
                    "Divide by n squared."
                ),
                "latex": rf"\frac{{\pm{q}+\frac{{1}}{{n}}}}{{{r}+\frac{{1}}{{n^2}}}}"
                rf"\to\pm{frac(Fraction(q, r))}",
                "rules": [POWER_RULE],
            },
        ]
        branch = rf"a_{{2k}}\to{frac(even)},\qquad a_{{2k-1}}\to{frac(odd)}"
    else:
        middle = [
            {
                "say": "Separate the term with the sign factor.",
                "latex": rf"a_n=\frac{{{term(q, 'n')}}}{{n+1}}"
                rf"+(-1)^n\frac{{\sqrt{{n+{r}}}}}{{n+1}}",
            },
            {
                "say": "Bound the oscillating part. Its size tends to 0, whatever the sign.",
                "latex": rf"\left|(-1)^n\frac{{\sqrt{{n+{r}}}}}{{n+1}}\right|"
                rf"\le\frac{{\sqrt{{n+{r}}}}}{{n}}"
                rf"=\sqrt{{\frac{{1}}{{n}}+\frac{{{r}}}{{n^2}}}}\to0",
                "rules": [POWER_RULE],
            },
            {
                "say": "Find the limit of the remaining fraction.",
                "latex": rf"\frac{{{term(q, 'n')}}}{{n+1}}=\frac{{{q}}}{{1+\frac{{1}}{{n}}}}\to{q}",
            },
        ]
        branch = rf"a_{{2k}}\to{q},\qquad a_{{2k-1}}\to{q}"
    if data["limit"] == "does_not_exist":
        say = "The two subsequence limits are different. So the sequence has no limit."
        latex = (
            branch + rf"\quad\Longrightarrow\quad{frac(even)}\ne{frac(odd)},"
            r"\ \lim_{n\to\infty}a_n\text{ does not exist}"
        )
        lines = [
            (f"Even terms {_plain(even)}", float(even)),
            (f"Odd terms {_plain(odd)}", float(odd)),
        ]
    else:
        say = (
            "Both subsequences have the same limit. They cover all indices, so the "
            "sequence converges."
        )
        latex = branch + rf"\quad\Longrightarrow\quad\lim_{{n\to\infty}}a_n={frac(even)}"
        lines = _limit_line(even)
    return [
        *first,
        *middle,
        {
            "say": say,
            "latex": latex,
            "rules": [SUBSEQUENCE_RULE],
            "visual": terms_plot(
                _values(lambda n: levels.subsequence_value(params, n), 24),
                lines,
                "Even and odd terms",
                "Even and odd terms approach the marked lines.",
            ),
        },
    ]


# --- 02.02: monotonicity and the strict tail --------------------------------------------

DIFFERENCE_RULE = {
    "title": "Monotonicity from differences",
    "latex": r"a_{n+1}-a_n>0\ \text{for all }n\ge N\iff a_N<a_{N+1}<a_{N+2}<\dots",
    "explanation": (
        "A sequence is strictly increasing from index N when every step from n to n+1 "
        "with n at least N goes up; a negative sign gives a decreasing tail."
    ),
}
RATIO_RULE = {
    "title": "Ratio of positive terms",
    "latex": r"a_n>0:\quad a_{n+1}>a_n\iff\frac{a_{n+1}}{a_n}>1",
    "explanation": "For positive terms, compare the quotient of consecutive terms with 1.",
}


def monotone_plot(values: list[float], first: int, direction: str) -> dict[str, object]:
    """The first terms as points with a vertical marker where the strict tail starts."""
    xs = list(range(1, 1 + len(values)))
    low, high = min(values), max(values)
    pad = max(0.15 * (high - low), 0.5)
    window = (low - pad, high + pad)
    marker = first - 0.5
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "title": "Terms of the sequence",
            "description": _label(
                f"From n = {first} on, each point lies "
                f"{'above' if direction == 'increasing' else 'below'} the previous one."
            ),
            "x": [0.0, float(xs[-1] + 1)],
            "y": [float(window[0]), float(window[1])],
            "xLabel": "n",
            "yLabel": "a(n)",
            "paths": [
                {
                    "label": _label(f"Strict tail from n = {first}"),
                    "points": [[marker, window[0]], [marker, window[1]]],
                    "tone": "active",
                }
            ],
            "points": [
                {"label": f"a({n})", "x": float(n), "y": float(v)}
                for n, v in zip(xs, values, strict=True)
            ],
        }
    )


def _answer_latex(direction: str, first: int) -> str:
    return rf"\left(\text{{{direction}}},\;N={first}\right)"


def _paren(value: int) -> str:
    return str(value) if value >= 0 else f"({value})"


EVERY = r"\quad\text{(every }n\ge1\text{)}"


def _least_index(first: int, at_previous: str) -> str:
    """Why N is least: the step from N-1 to N is not strict in the tail's direction."""
    if first == 1:
        return EVERY
    return rf"\quad\text{{but at }}n={first - 1}:\ {at_previous}"


def _conclusion(direction: str, first: int) -> str:
    ending = ", and not from any smaller index." if first > 1 else "."
    return f"So the sequence is strictly {direction} from n = {first} on{ending}"


def _monotone_new(params: levels.SequenceParams, level: int) -> list[Step]:
    data = levels.monotone_data(level, params)
    q, r, variant = params.q, params.r, params.variant
    direction, first = data["direction"], data["first"]
    up = direction == "increasing"
    relation = ">" if up else "<"
    head: Step = {"say": "Write the sequence.", "latex": rf"a_n={data['latex']}"}
    steps: list[Step]
    if level == 1:
        rules = [DIFFERENCE_RULE]
        if variant in (0, 1):
            expand = (
                rf"a_{{n+1}}-a_n=\frac{{{q}}}{{n+{r}}}-\frac{{{q}}}{{n+{r + 1}}}"
                if variant == 0
                else rf"a_{{n+1}}-a_n=\frac{{{q}}}{{n+{r + 1}}}-\frac{{{q}}}{{n+{r}}}"
            )
            steps = [
                {
                    "say": "Subtract consecutive terms. The constant cancels.",
                    "latex": rf"{expand}={data['difference']}",
                },
                {
                    "say": (
                        "Both factors of the denominator are positive for n at least 1, "
                        "so the sign never changes."
                    ),
                    "latex": rf"(n+{r})(n+{r + 1})>0\ \Longrightarrow\ "
                    rf"a_{{n+1}}-a_n{relation}0{EVERY}",
                    "rules": rules,
                },
            ]
        elif variant == 2:
            tail = _least_index(first, rf"2\cdot{r - 1}-{2 * r - 1}=-1<0")
            steps = [
                {
                    "say": "Subtract consecutive terms. The constant cancels.",
                    "latex": rf"a_{{n+1}}-a_n=(n+1-{r})^2-(n-{r})^2={data['difference']}",
                },
                {
                    "say": "Find where the difference is positive. n is an integer.",
                    "latex": rf"2n-{2 * r - 1}>0\iff n>{r}-\tfrac12\iff n\ge{r}{tail}",
                    "rules": rules,
                },
            ]
        else:
            m = q + r
            tail = _least_index(first, rf"{m - 1}-2\cdot{first - 1}={m + 1 - 2 * first}\ge0")
            half = frac(Fraction(m - 1, 2))
            steps = [
                {
                    "say": "Subtract consecutive terms. The constant cancels.",
                    "latex": rf"a_{{n+1}}-a_n={m}(n+1)-(n+1)^2-\left({m}n-n^2\right)"
                    rf"={data['difference']}",
                },
                {
                    "say": "Find where the difference is negative. n is an integer.",
                    "latex": rf"{m - 1}-2n<0\iff n>{half}\iff n\ge{first}{tail}",
                    "rules": rules,
                },
            ]
    elif variant == 0:
        s, delta = data["s"], data["delta"]
        top_next = f"{term(q, 'n')}{levels.signed_constant(q + s)}"
        top = f"{term(q, 'n')}{levels.signed_constant(s)}"
        denominator = rf"(n+{r})(n+{r + 1})"
        steps = [
            {
                "say": "Subtract consecutive terms and bring them to one fraction.",
                "latex": rf"a_{{n+1}}-a_n=\frac{{{top_next}}}{{n+{r + 1}}}-\frac{{{top}}}{{n+{r}}}"
                rf"=\frac{{({top_next})(n+{r})-({top})(n+{r + 1})}}{{{denominator}}}",
            },
            {
                "say": "Expand the numerator. The terms with n cancel; a constant remains.",
                "latex": rf"a_{{n+1}}-a_n=\frac{{{q}\cdot{r}-{_paren(s)}}}{{{denominator}}}"
                rf"={data['difference']}",
            },
            {
                "say": "The denominator is positive, so the sign is the sign of the constant.",
                "latex": rf"{-delta}{relation}0\ \Longrightarrow\ "
                rf"a_{{n+1}}-a_n{relation}0{EVERY}",
                "rules": [DIFFERENCE_RULE],
            },
        ]
    else:
        base = data["base"]
        gap = f"{term(base - 1, 'n')}{levels.signed_constant((base - 1) * r - 1)}"
        quotient = (
            rf"\frac{{{base}^{{n+1}}}}{{n+{r + 1}}}\cdot\frac{{n+{r}}}{{{base}^n}}"
            if variant == 1
            else rf"\frac{{n+{r + 1}}}{{{base}^{{n+1}}}}\cdot\frac{{{base}^n}}{{n+{r}}}"
        )
        steps = [
            {
                "say": "Every term is positive. Divide consecutive terms.",
                "latex": rf"\frac{{a_{{n+1}}}}{{a_n}}={quotient}={data['ratio']}",
                "rules": [RATIO_RULE],
            },
            {
                "say": "Compare the numerator and the denominator of the ratio.",
                "latex": rf"{base}(n+{r})-(n+{r + 1})={gap}>0\ \Longrightarrow\ "
                rf"\frac{{a_{{n+1}}}}{{a_n}}{relation}1{EVERY}",
            },
        ]
    count = 10 if level == 2 and variant == 1 else TERMS
    return [
        head,
        *steps,
        {
            "say": _conclusion(direction, first),
            "latex": _answer_latex(direction, first),
            "visual": monotone_plot(
                _values(lambda n: float(data["value"](n)), count), first, direction
            ),
        },
    ]


def _monotone_difference(params: levels.SequenceParams) -> list[Step]:
    return _monotone_new(params, 1)


def _monotone_transform(params: levels.SequenceParams) -> list[Step]:
    return _monotone_new(params, 2)


def _scaled(coefficient: int, power: str) -> str:
    """`coefficient * power` with an explicit dot, since the power starts with a digit."""
    return power if coefficient == 1 else rf"{coefficient}\cdot{power}"


def _monotone_conjugate(a: int, b: int, c: int) -> list[Step]:
    scale = "" if c == 1 else str(c)
    root = rf"\sqrt{{(n+{b})^2+{a}}}"
    values = _values(lambda n: c * (math.sqrt((n + b) ** 2 + a) - n))
    return [
        {
            "say": "Write the sequence.",
            "latex": rf"a_n={scale}\left(\sqrt{{n^2+{2 * b}n+{b * b + a}}}-n\right)",
        },
        {
            "say": "Complete the square under the root and add and subtract the same term.",
            "latex": rf"n^2+{2 * b}n+{b * b + a}=(n+{b})^2+{a},\qquad "
            rf"a_n={b * c}+{scale}\left({root}-(n+{b})\right)",
        },
        {
            "say": "Rationalize the root difference.",
            "latex": rf"a_n={b * c}+\frac{{{a * c}}}{{{root}+n+{b}}}",
            "rules": [CONJUGATE_RULE],
        },
        {
            "say": (
                "The denominator is positive and strictly increases with n, so the fraction "
                "strictly decreases for every n at least 1."
            ),
            "latex": rf"{root}+n+{b}\ \text{{increases}}\ \Longrightarrow\ a_{{n+1}}<a_n{EVERY}",
            "rules": [DIFFERENCE_RULE],
        },
        {
            "say": "So the sequence is strictly decreasing from n = 1 on.",
            "latex": _answer_latex("decreasing", 1),
            "visual": monotone_plot(values, 1, "decreasing"),
        },
    ]


def _monotone_ratio(a: int, b: int, c: int) -> list[Step]:
    lower, upper = a + 1, a + b + 2
    middle = upper - 1
    second = _scaled(c, rf"\left(\frac{{{middle}}}{{{upper}}}\right)^n")
    values = _values(lambda n: 1 / ((lower / upper) ** n + c * (middle / upper) ** n))
    return [
        {
            "say": "Write the sequence.",
            "latex": rf"a_n=\frac{{{upper}^n}}{{{lower}^n+{_scaled(c, f'{middle}^n')}}}",
        },
        {
            "say": "Divide the numerator and the denominator by the numerator.",
            "latex": rf"a_n=\frac{{1}}{{\left(\frac{{{lower}}}{{{upper}}}\right)^n"
            rf"+{second}}}",
        },
        {
            "say": (
                "Both bases lie between 0 and 1, so both powers strictly decrease. The "
                "positive denominator strictly decreases, and its reciprocal increases."
            ),
            "latex": rf"0<\frac{{{lower}}}{{{upper}}}<1,\quad0<\frac{{{middle}}}{{{upper}}}<1"
            rf"\ \Longrightarrow\ a_{{n+1}}>a_n{EVERY}",
            "rules": [DIFFERENCE_RULE],
        },
        {
            "say": "So the sequence is strictly increasing from n = 1 on.",
            "latex": _answer_latex("increasing", 1),
            "visual": monotone_plot(values, 1, "increasing"),
        },
    ]


def _monotone_rational(a: int, b: int, c: int) -> list[Step]:
    s = a * c * (a + c)
    first = next(n for n in range(1, 200) if n * (n + 1) > s)
    denominator = rf"(n^2+{s})((n+1)^2+{s})"
    times = "" if b == 1 else rf"{b}\cdot"
    scale = "" if b == 1 else str(b)
    tail = _least_index(first, rf"{first - 1}\cdot{first}={(first - 1) * first}\le{s}")
    values = _values(lambda n: b * n / (n * n + s))
    return [
        {"say": "Write the sequence.", "latex": rf"a_n=\frac{{{term(b, 'n')}}}{{n^2+{s}}}"},
        {
            "say": "Subtract consecutive terms and bring them to one fraction.",
            "latex": rf"a_{{n+1}}-a_n={times}\frac{{(n+1)(n^2+{s})-n\left((n+1)^2+{s}\right)}}"
            rf"{{{denominator}}}",
        },
        {
            "say": "Expand the numerator. The cubes cancel.",
            "latex": rf"a_{{n+1}}-a_n=\frac{{{scale}\left({s}-n(n+1)\right)}}{{{denominator}}}",
        },
        {
            "say": (
                "The denominator is positive. The difference is negative exactly when "
                "n(n+1) exceeds the constant; n(n+1) increases with n."
            ),
            "latex": rf"a_{{n+1}}-a_n<0\iff n(n+1)>{s}\iff n\ge{first}{tail}",
            "rules": [DIFFERENCE_RULE],
        },
        {
            "say": _conclusion("decreasing", first),
            "latex": _answer_latex("decreasing", first),
            "visual": monotone_plot(values, first, "decreasing"),
        },
    ]


def _monotone_factorial(a: int, b: int, c: int) -> list[Step]:
    base = a + 2
    first = max(1, base - c)
    tail = _least_index(first, rf"\frac{{{base}}}{{{first - 1}+{c + 1}}}=1")
    values = _values(lambda n: b * base**n / math.factorial(n + c))
    return [
        {
            "say": "Write the sequence. Every term is positive.",
            "latex": rf"a_n=\frac{{{_scaled(b, f'{base}^n')}}}{{(n+{c})!}}",
        },
        {
            "say": "Divide consecutive terms. Most factors cancel.",
            "latex": rf"\frac{{a_{{n+1}}}}{{a_n}}=\frac{{{base}^{{n+1}}}}{{(n+{c + 1})!}}"
            rf"\cdot\frac{{(n+{c})!}}{{{base}^n}}=\frac{{{base}}}{{n+{c + 1}}}",
            "rules": [RATIO_RULE],
        },
        {
            "say": "Compare the ratio with 1. n is an integer at least 1.",
            "latex": rf"\frac{{{base}}}{{n+{c + 1}}}<1\iff n>{base - c - 1}"
            rf"\iff n\ge{first}{tail}",
        },
        {
            "say": _conclusion("decreasing", first),
            "latex": _answer_latex("decreasing", first),
            "visual": monotone_plot(values, first, "decreasing"),
        },
    ]


# --- 02.03: exact infimum and supremum ---------------------------------------------------

BOUND_RULE = {
    "title": "Supremum and infimum",
    "latex": r"M=\sup_n a_n\iff a_n\le M\ \text{for all }n"
    r"\ \text{and}\ \forall\varepsilon>0\ \exists n:\ a_n>M-\varepsilon",
    "explanation": (
        "The supremum is the least upper bound: it bounds every term, and terms come "
        "arbitrarily close to it. The infimum is the greatest lower bound. A bound is "
        "attained when some term equals it."
    ),
}
MONOTONE_BOUND_RULE = {
    "title": "Bounds of a monotone sequence",
    "latex": r"a_n\searrow L\ \Longrightarrow\ \sup a_n=a_1,\ \inf a_n=L<a_n",
    "explanation": (
        "A strictly decreasing sequence starts at its largest term and stays strictly "
        "above its limit, so the limit is the infimum and is not attained. An "
        "increasing sequence is the mirror image."
    ),
}
BRANCH_RULE = {
    "title": "Bounds over branches",
    "latex": r"\sup_n a_n=\max_j\,\sup_{n\in B_j}a_n,\qquad\inf_n a_n=\min_j\,\inf_{n\in B_j}a_n",
    "explanation": (
        "The branches together contain every index, so the bound of the whole sequence "
        "is the largest (smallest) branch bound. It is attained only if a branch "
        "reaches that value with a term."
    ),
}
ARROW = levels.ARROW
BRANCH_NAMES = {
    r"n\text{ even}": "even indices",
    r"n\text{ odd}": "odd indices",
    "n=3k-2": "indices n = 3k-2",
    "n=3k-1": "indices n = 3k-1",
    "n=3k": "indices n = 3k",
}


def _bound_text(value: Fraction, at: int | None) -> str:
    """A bound with its attainment, e.g. `-2\\ (=a_1)` or `3\\ (\\text{not attained})`."""
    note = rf"=a_{{{at}}}" if at is not None else r"\text{not attained}"
    return rf"{frac(value)}\ ({note})"


def bounds_plot(data: dict[str, Any], count: int) -> dict[str, object]:
    inf, sup = data["inf"], data["sup"]
    return terms_plot(
        _values(lambda n: float(data["value"](n)), count),
        [(f"Supremum {_plain(sup)}", float(sup)), (f"Infimum {_plain(inf)}", float(inf))],
        "Terms between their bounds",
        "Every term lies between the two lines; a bound is attained when a point lies on it.",
    )


def _bound_branch_step(branch: levels.Branch, value: Callable[[int], Fraction]) -> Step:
    start = value(branch.first)
    largest = branch.direction == "decreasing"
    where = f"On {BRANCH_NAMES[branch.condition]}, the" if branch.condition else "The"
    say = (
        f"{where} terms are strictly {branch.direction}. The "
        f"{'largest' if largest else 'smallest'} is the first, a({branch.first}), and the "
        f"terms tend to {_plain(branch.limit)} without reaching it."
    )
    condition = rf"{branch.condition}:\ " if branch.condition else ""
    return {
        "say": say,
        "latex": rf"{condition}a_n={branch.formula}{ARROW[branch.direction]}{frac(branch.limit)},"
        rf"\quad a_{{{branch.first}}}={frac(start)}",
        "rules": [MONOTONE_BOUND_RULE],
    }


def _bounds(params: levels.BoundParams, level: int) -> list[Step]:
    data = levels.bound_data(level, params)
    q, r, variant = params.q, params.r, params.variant
    branches: tuple[levels.Branch, ...] = data["branches"]
    steps: list[Step] = [{"say": "Write the sequence.", "latex": rf"a_n={data['latex']}"}]
    if level == 1 and variant in (0, 1):
        k, m = data["k"], data["m"]
        sign = "+" if variant == 0 else "-"
        steps.append(
            {
                "say": "Divide the numerator by the denominator: a constant and a remainder.",
                "latex": rf"a_n=\frac{{{term(k, f'(n+{r})')}{levels.signed_constant(m - k * r)}}}"
                rf"{{n+{r}}}"
                rf"={k}{sign}\frac{{{q}}}{{n+{r}}}",
            }
        )
    if level == 1:
        denominator = rf"n+{r}" if variant in (0, 1) else rf"{data['b']}^n"
        steps.append(
            {
                "say": "The denominator grows with n, so the remainder shrinks to 0.",
                "latex": rf"\frac{{{q}}}{{{denominator}}}\searrow0",
            }
        )
    elif level == 3 and variant == 3:
        steps.append(
            {
                "say": "The cosine repeats with period 3. Split the indices by remainder.",
                "latex": r"\cos\frac{2\pi n}{3}=\begin{cases}-\tfrac12,&n=3k-2\text{ or }"
                r"n=3k-1\\1,&n=3k\end{cases}",
            }
        )
    else:
        sign_power = "(-1)^n" if not (level == 3 and variant == 2) else "(-1)^{n+1}"
        steps.append(
            {
                "say": "The sign factor alternates. Split the indices into even and odd.",
                "latex": rf"{sign_power}="
                + (
                    r"\begin{cases}1,&n\text{ even}\\-1,&n\text{ odd}\end{cases}"
                    if sign_power == "(-1)^n"
                    else r"\begin{cases}-1,&n\text{ even}\\1,&n\text{ odd}\end{cases}"
                ),
            }
        )
    steps.extend(_bound_branch_step(branch, data["value"]) for branch in branches)
    inf, sup, inf_at, sup_at = data["inf"], data["sup"], data["inf_at"], data["sup_at"]
    if len(branches) > 1:
        uppers = ",".join(frac(v) for v, _ in data["uppers"])
        lowers = ",".join(frac(v) for v, _ in data["lowers"])
        steps.append(
            {
                "say": "Take the largest upper branch bound and the smallest lower one.",
                "latex": rf"\sup a_n=\max\left({uppers}\right)={frac(sup)},\qquad"
                rf"\inf a_n=\min\left({lowers}\right)={frac(inf)}",
                "rules": [BRANCH_RULE],
            }
        )
    attained = [
        f"the {word} equals a({at})" if at is not None else f"no term equals the {word}"
        for word, at in (("infimum", inf_at), ("supremum", sup_at))
    ]
    steps.append(
        {
            "say": f"Check attainment: {attained[0]}, and {attained[1]}.",
            "latex": rf"\inf a_n={_bound_text(inf, inf_at)},\qquad"
            rf"\sup a_n={_bound_text(sup, sup_at)}",
            "rules": [BOUND_RULE],
            "visual": bounds_plot(data, 12 if level == 1 and variant >= 2 else TERMS),
        }
    )
    return steps


def _bounds_standard(params: levels.BoundParams) -> list[Step]:
    return _bounds(params, 1)


def _bounds_parity(params: levels.BoundParams) -> list[Step]:
    return _bounds(params, 2)


def _bounds_attainment(params: levels.BoundParams) -> list[Step]:
    return _bounds(params, 3)


# --- 02.04: exponential limits and e ------------------------------------------------------

E_RULE = {
    "title": "Standard e limit",
    "latex": r"\lim_{n\to\infty}\left(1+\frac{x}{n}\right)^n=e^x\quad(x\in\mathbb{R})",
    "explanation": "For every fixed real x the powers (1 + x/n)^n tend to e to the power x.",
}
E_SEQUENCE_RULE = {
    "title": "Standard e limit along a null sequence",
    "latex": r"u_n\to0,\ u_n\ne0\ \Longrightarrow\ \left(1+u_n\right)^{1/u_n}\to e",
    "explanation": (
        "This is the standard limit with 1/u_n in place of n. It follows from "
        "log(1 + u)/u tending to 1 as u tends to 0."
    ),
}
LOG_RULE = {
    "title": "Logarithm near 1",
    "latex": r"u_n\to0,\ u_n\ne0\ \Longrightarrow\ \frac{\log(1+u_n)}{u_n}\to1",
    "explanation": (
        "Near 0 the logarithm of 1 + u behaves like u, so a product with log(1 + u_n) "
        "may be replaced by the same product with u_n, as long as the quotient is "
        "kept as a factor that tends to 1."
    ),
}
POWER_LIMIT_RULE = {
    "title": "Limits of powers",
    "latex": r"b_n\to b>0,\ c_n\to c\ \Longrightarrow\ b_n^{\,c_n}=e^{c_n\log b_n}\to b^{\,c}",
    "explanation": (
        "The exponential and the logarithm are continuous, so a positive base and an "
        "exponent may pass to their limits separately once both limits are finite."
    ),
}
EXP_RULE = {
    "title": "Back from logarithms",
    "latex": r"a_n>0,\ \log a_n\to L\ \Longrightarrow\ a_n=e^{\log a_n}\to e^L",
    "explanation": "The exponential function is continuous.",
}
ONE_TO_INFINITY = r"\quad\text{(form }1^{\infty}\text{)}"


def log_terms_plot(
    start: int, logs: list[float], exponent: float, label: str, description: str
) -> dict[str, object]:
    """log a_n as discrete points for n = start, start + 1, ..., with the line y = log L."""
    xs = list(range(start, start + len(logs)))
    low, high = min([*logs, exponent]), max([*logs, exponent])
    pad = max(0.15 * (high - low), 0.5)
    window = (low - pad, high + pad)
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "title": "Logarithms of the terms",
            "description": _label(description),
            "x": [float(start - 1), float(xs[-1] + 1)],
            "y": [float(window[0]), float(window[1])],
            "xLabel": "n",
            "yLabel": "log a(n)",
            "paths": [
                {
                    "label": _label(label),
                    "points": [[start - 1, exponent], [xs[-1] + 1, exponent]],
                    "tone": "given-secondary",
                }
            ],
            "points": [
                {"label": f"log a({n})", "x": float(n), "y": float(v)}
                for n, v in zip(xs, logs, strict=True)
            ],
        }
    )


def _log_plot(
    start: int, log_term: Callable[[int], float], exponent: Fraction
) -> dict[str, object]:
    return log_terms_plot(
        start,
        [log_term(n) for n in range(start, start + TERMS)],
        float(exponent),
        f"log L = {_plain(exponent)}",
        f"The points log a(n) approach the line y = {_plain(exponent)}, "
        f"so a(n) approaches e to the power {_plain(exponent)}.",
    )


def _e_power(exponent: Fraction) -> str:
    return rf"e^{{{frac(exponent)}}}"


def _e_standard(params: levels.EParams) -> list[Step]:
    data = levels.e_standard_data(params)
    x, k, first, exponent = data["x"], data["k"], data["first"], data["exponent"]
    inner = levels.e_inner(x)
    if k == 1:
        rewrite = rf"a_n={inner}"
        result = rf"\lim_{{n\to\infty}}a_n={_e_power(x)}"
    else:
        rewrite = rf"a_n=\left({inner}\right)^{{{k}}}"
        result = rf"\lim_{{n\to\infty}}a_n=\left({_e_power(x)}\right)^{{{k}}}={_e_power(exponent)}"
    match = (
        "Split the exponent as n times a constant power."
        if params.variant in (0, 1)
        else "Write the fraction in the base as x/n and split the exponent."
    )
    positive = (
        rf"\quad 1-\frac{{{abs(x.numerator)}}}{{{term(x.denominator, 'n')}}}>0"
        rf"\text{{ for }}n\ge{first}"
        if x < 0
        else ""
    )
    last = (
        "Raise the limit to the same fixed power."
        if k > 1
        else "The sequence is exactly the standard form."
    )
    return [
        {
            "say": "Write the sequence. The base tends to 1 and the exponent grows without bound.",
            "latex": rf"a_n={data['latex']},\quad n\ge{first}{ONE_TO_INFINITY}{positive}",
        },
        {
            "say": f"{match} The inner power has the standard form with x = {_plain(x)}.",
            "latex": rf"{rewrite},\qquad x={frac(x)}",
        },
        {
            "say": "Apply the standard e limit to the inner power.",
            "latex": rf"{inner}\to {_e_power(x)}",
            "rules": [E_RULE],
        },
        {
            "say": last,
            "latex": result,
            **({"rules": [POWER_LIMIT_RULE]} if k > 1 else {}),
            "visual": _log_plot(first, lambda n: levels.e_standard_value(params, n), exponent),
        },
    ]


def _reciprocal_power(a: int, b: int, c: int) -> list[Step]:
    exponent = Fraction(-b * c, a)
    an = term(a, "n")
    return [
        {
            "say": "Write the sequence. The base tends to 1 and the exponent grows without bound.",
            "latex": rf"a_n=\left(\frac{{{an}}}{{{an}+{b}}}\right)^{{{term(c, 'n')}}}"
            + ONE_TO_INFINITY,
        },
        {
            "say": "Invert the base so that it has the form 1 plus a small term.",
            "latex": rf"\frac{{{an}}}{{{an}+{b}}}=\frac{{1}}{{1+\frac{{{b}}}{{{an}}}}}"
            rf"\ \Longrightarrow\ a_n=\left(1+\frac{{{b}}}{{{an}}}\right)^{{-{term(c, 'n')}}}",
        },
        {
            "say": "Let u_n be the small term and write the exponent as a multiple of 1/u_n.",
            "latex": rf"u_n=\frac{{{b}}}{{{an}}}\to0,\qquad -{term(c, 'n')}"
            rf"=\frac{{1}}{{u_n}}\cdot\left({frac(exponent)}\right),\qquad "
            rf"a_n=\left((1+u_n)^{{1/u_n}}\right)^{{{frac(exponent)}}}",
            "rules": [E_SEQUENCE_RULE],
        },
        {
            "say": "The inner power tends to e, and the outer exponent is fixed.",
            "latex": rf"\lim_{{n\to\infty}}a_n={_e_power(exponent)}",
            "rules": [POWER_LIMIT_RULE],
            "visual": _log_plot(1, lambda n: c * n * math.log(a * n / (a * n + b)), exponent),
        },
    ]


def _u_power(
    u: str, exponent: str, product: str, limit: Fraction, log_term: Callable[[int], float]
) -> list[Step]:
    """The shared L2 steps for a_n = (1 + u_n)^(e_n): rewrite, product limit, result."""
    return [
        {
            "say": "Write the power through 1/u_n and keep the remaining factor.",
            "latex": rf"a_n=\left((1+u_n)^{{1/u_n}}\right)^{{({exponent})\,u_n}},"
            rf"\qquad u_n={u}\to0",
            "rules": [E_SEQUENCE_RULE],
        },
        {
            "say": "Find the limit of the remaining factor. Divide by n.",
            "latex": rf"({exponent})\,u_n={product}\to{frac(limit)}",
            "rules": [POWER_RULE],
        },
        {
            "say": "The inner power tends to e and the exponent to a finite number.",
            "latex": rf"\lim_{{n\to\infty}}a_n={_e_power(limit)}",
            "rules": [POWER_LIMIT_RULE],
            "visual": _log_plot(1, log_term, limit),
        },
    ]


def _exponential_power(a: int, b: int, c: int) -> list[Step]:
    steps = _u_power(
        rf"\frac{{{a}}}{{n+{b}}}",
        rf"{term(c, 'n')}-{a}",
        rf"\frac{{{a}({term(c, 'n')}-{a})}}{{n+{b}}}"
        rf"=\frac{{{a}\left({c}-\frac{{{a}}}{{n}}\right)}}{{1+\frac{{{b}}}{{n}}}}",
        Fraction(a * c),
        lambda n: (c * n - a) * math.log1p(a / (n + b)),
    )
    return [
        {
            "say": "Write the sequence. The base tends to 1 and the exponent grows without bound.",
            "latex": rf"a_n=\left(1+\frac{{{a}}}{{n+{b}}}\right)^{{{term(c, 'n')}-{a}}}"
            + ONE_TO_INFINITY,
        },
        *steps,
    ]


def _negative_growing_power(a: int, b: int, c: int) -> list[Step]:
    steps = _u_power(
        rf"\frac{{{b}}}{{n+{a}}}",
        rf"{a}-{term(c, 'n')}",
        rf"\frac{{{b}({a}-{term(c, 'n')})}}{{n+{a}}}"
        rf"=\frac{{{b}\left(\frac{{{a}}}{{n}}-{c}\right)}}{{1+\frac{{{a}}}{{n}}}}",
        Fraction(-b * c),
        lambda n: (a - c * n) * math.log1p(b / (n + a)),
    )
    return [
        {
            "say": "Write the sequence. The base tends to 1, the exponent to minus infinity.",
            "latex": rf"a_n=\left(\frac{{n+{a + b}}}{{n+{a}}}\right)^{{{a}-{term(c, 'n')}}}",
        },
        {
            "say": "Write the base as 1 plus a small term.",
            "latex": rf"\frac{{n+{a + b}}}{{n+{a}}}=1+\frac{{{b}}}{{n+{a}}}",
        },
        *steps,
    ]


def _logarithmic_power(a: int, b: int, c: int) -> list[Step]:
    exponent = Fraction(a * b)
    log = rf"\log(n+{c})"
    return [
        {
            "say": (
                "Write the sequence. For n at least 1 the logarithm is positive, so every "
                "term is positive; the base tends to 1 and the exponent grows without bound."
            ),
            "latex": rf"a_n=\left(1+\frac{{{a}}}{{{log}}}\right)^{{{term(b, log)}}},"
            rf"\quad {log}\ge\log {c + 1}>0" + ONE_TO_INFINITY,
        },
        {
            "say": "Take logarithms of the positive terms.",
            "latex": rf"\log a_n={term(b, log)}\cdot\log(1+u_n),"
            rf"\qquad u_n=\frac{{{a}}}{{{log}}}\to0",
        },
        {
            "say": "Replace the logarithm by u_n times a factor that tends to 1.",
            "latex": rf"\log a_n={term(b, log)}\cdot u_n\cdot\frac{{\log(1+u_n)}}{{u_n}}"
            rf"={a * b}\cdot\frac{{\log(1+u_n)}}{{u_n}}\to{a * b}",
            "rules": [LOG_RULE],
        },
        {
            "say": "Return from logarithms. The terms approach the limit only slowly.",
            "latex": rf"\lim_{{n\to\infty}}a_n={_e_power(exponent)}",
            "rules": [EXP_RULE],
            "visual": _log_plot(
                1,
                lambda n: b * math.log(n + c) * math.log1p(a / math.log(n + c)),
                exponent,
            ),
        },
    ]


def _product_of_powers(a: int, b: int, c: int) -> list[Step]:
    low, high = a, a + b
    exponent = Fraction(1, low) + Fraction(c, high)
    first, second = term(low, "n"), term(high, "n")
    return [
        {
            "say": (
                "Write the sequence. The first factor tends to 0 and the second grows without "
                "bound, so their limits cannot be multiplied."
            ),
            "latex": rf"a_n=\left(\frac{{{first}+1}}{{{second}}}\right)^n"
            rf"\left(\frac{{{second}+{c}}}{{{first}}}\right)^n,\qquad "
            rf"\frac{{{first}+1}}{{{second}}}\to\frac{{{low}}}{{{high}}}<1,\quad"
            rf"\frac{{{second}+{c}}}{{{first}}}\to\frac{{{high}}}{{{low}}}>1",
        },
        {
            "say": "Multiply the bases first. Both new factors tend to 1.",
            "latex": rf"a_n=\left(\frac{{{first}+1}}{{{first}}}"
            rf"\cdot\frac{{{second}+{c}}}{{{second}}}"
            rf"\right)^n=\left(1+\frac{{1}}{{{first}}}\right)^n"
            rf"\left(1+\frac{{{c}}}{{{second}}}\right)^n",
        },
        {
            "say": "Take logarithms. Each term is n times the logarithm of 1 plus a small term.",
            "latex": rf"\log a_n=n\log\left(1+\frac{{1}}{{{first}}}\right)"
            rf"+n\log\left(1+\frac{{{c}}}{{{second}}}\right)",
        },
        {
            "say": "Replace each logarithm by its small term times a factor that tends to 1.",
            "latex": rf"n\log\left(1+\frac{{1}}{{{first}}}\right)\to{frac(Fraction(1, low))},"
            rf"\qquad n\log\left(1+\frac{{{c}}}{{{second}}}\right)\to{frac(Fraction(c, high))}",
            "rules": [LOG_RULE],
        },
        {
            "say": "Add the two limits and return from logarithms.",
            "latex": rf"\log a_n\to{frac(exponent)}\ \Longrightarrow\ "
            rf"\lim_{{n\to\infty}}a_n={_e_power(exponent)}",
            "rules": [EXP_RULE],
            "visual": _log_plot(
                1,
                lambda n: n * math.log1p(1 / (low * n)) + n * math.log1p(c / (high * n)),
                exponent,
            ),
        },
    ]


def _exponential_difference(a: int, b: int, c: int) -> list[Step]:
    d = b + c
    limit = (1 - math.exp(b)) / (math.exp(b) - math.exp(d))

    def value(n: int) -> float:
        top = (n + a) ** n - (n + a + b) ** n
        return float(Fraction(top, (n + a + b) ** n - (n + a + d) ** n))

    def power(k: int) -> str:
        return rf"\left(1+\frac{{{k}}}{{n+{a}}}\right)^n"

    return [
        {
            "say": "Write the sequence. Numerator and denominator both tend to minus infinity.",
            "latex": rf"a_n=\frac{{(n+{a})^n-(n+{a + b})^n}}{{(n+{a + b})^n-(n+{a + d})^n}}",
        },
        {
            "say": "Divide every power by the smallest one.",
            "latex": rf"a_n=\frac{{1-{power(b)}}}{{{power(b)}-{power(d)}}},"
            rf"\qquad\frac{{(n+{a}+k)^n}}{{(n+{a})^n}}=\left(1+\frac{{k}}{{n+{a}}}\right)^n",
        },
        {
            "say": "Take logarithms of each power. The factor n/(n+a) tends to 1.",
            "latex": rf"n\log\left(1+\frac{{k}}{{n+{a}}}\right)=\frac{{kn}}{{n+{a}}}\cdot"
            rf"\frac{{\log(1+u_n)}}{{u_n}}\to k,\qquad u_n=\frac{{k}}{{n+{a}}}",
            "rules": [LOG_RULE],
        },
        {
            "say": "So each power tends to e to the power k, for k = b and k = b + c.",
            "latex": rf"{power(b)}\to e^{{{b}}},\qquad{power(d)}\to e^{{{d}}}",
            "rules": [EXP_RULE],
        },
        {
            "say": "Combine the limits. The limit of the denominator is not 0.",
            "latex": rf"\lim_{{n\to\infty}}a_n=\frac{{1-e^{{{b}}}}}{{e^{{{b}}}-e^{{{d}}}}},"
            rf"\qquad e^{{{b}}}-e^{{{d}}}\ne0",
            "visual": terms_plot(
                _values(value),
                [(f"Limit about {limit:.4f}", limit)],
                "Terms of the sequence",
                f"The points a(n) approach the line y = {limit:.4f}.",
            ),
        },
    ]


# --- Dispatch ---------------------------------------------------------------------------

REUSED: dict[str, Callable[[int, int, int], list[Step]]] = {
    LIMIT_L1[0]: _rational_leading,
    LIMIT_L1[1]: _rational_zero,
    LIMIT_L1[2]: _rational_growth,
    LIMIT_L2[0]: _conjugate_sequence,
    LIMIT_L2[1]: _product_radical,
    LIMIT_L2[2]: _radical_difference_growth,
    MONOTONE_L2[1]: _monotone_conjugate,
    MONOTONE_L2[2]: _monotone_ratio,
    MONOTONE_L3[0]: _monotone_rational,
    MONOTONE_L3[1]: _monotone_factorial,
    E_L2[0]: _reciprocal_power,
    E_L2[1]: _exponential_power,
    E_L2[2]: _negative_growing_power,
    E_L3[0]: _logarithmic_power,
    E_L3[1]: _product_of_powers,
    E_L3[2]: _exponential_difference,
}
# Each value takes its own version's params model; `_resolve` returns the draw untyped.
NEW: dict[str, Callable[[Any], list[Step]]] = {
    levels.SUBSEQUENCE_VERSION: _subsequences,
    levels.MONOTONE_DIFFERENCE_VERSION: _monotone_difference,
    levels.MONOTONE_TRANSFORM_VERSION: _monotone_transform,
    levels.BOUND_STANDARD_VERSION: _bounds_standard,
    levels.BOUND_PARITY_VERSION: _bounds_parity,
    levels.BOUND_ATTAINMENT_VERSION: _bounds_attainment,
    levels.E_STANDARD_VERSION: _e_standard,
}


def _resolve(record: dict[str, object]) -> tuple[str, Any] | None:
    version = record.get("generator_version")
    if version not in VERSIONS:
        return None
    if set(record) != {"generator_version", "code"} or not isinstance(record["code"], str):
        raise ValueError("Invalid sequence problem record")
    registry = engine._registry()
    code = parse_code(record["code"], registry)
    generator = registry.get_code(code.prefix, code.version)
    if generator.version != version:
        raise ValueError("Sequence version differs from its code")
    return str(version), generator.draw(code.seed)


def sequence_steps(record: dict[str, object]) -> list[Step] | None:
    """02.01 to 02.04 staged steps for a reveal; None for every other version."""
    resolved = _resolve(record)
    if resolved is None:
        return None
    version, params = resolved
    if version in NEW:
        return NEW[version](params)
    return REUSED[version](params.a, params.b, params.c)
