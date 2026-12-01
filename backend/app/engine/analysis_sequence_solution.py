"""Section 02 numeric sequences: reveal-time staged steps for type 02.01.

02.01 (limit of a rational or root sequence) reuses frozen `analysis1-limits-*`
versions at L1 and L2. They keep their statements, codes and answers; only the
staged steps revealed for them are fuller than the stored one-line method. The
L3 version lives in `generators.analysis_sequence_levels`. Every diagram shows
discrete terms as points, never as a continuous curve.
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
VERSIONS = frozenset((*LIMIT_L1, *LIMIT_L2, *LIMIT_L3))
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
            "latex": rf"\text{{numerator: }}{term(a, 'n^3')},\qquad"
            rf"\text{{denominator: }}-{c + 1}n^3",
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


# --- Dispatch ---------------------------------------------------------------------------

REUSED: dict[str, Callable[[int, int, int], list[Step]]] = {
    LIMIT_L1[0]: _rational_leading,
    LIMIT_L1[1]: _rational_zero,
    LIMIT_L1[2]: _rational_growth,
    LIMIT_L2[0]: _conjugate_sequence,
    LIMIT_L2[1]: _product_radical,
    LIMIT_L2[2]: _radical_difference_growth,
}
NEW: dict[str, Callable[[levels.SequenceParams], list[Step]]] = {
    levels.SUBSEQUENCE_VERSION: _subsequences,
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
    """02.01 staged steps for a reveal; None for every other version."""
    resolved = _resolve(record)
    if resolved is None:
        return None
    version, params = resolved
    if version in NEW:
        return NEW[version](params)
    return REUSED[version](params.a, params.b, params.c)
