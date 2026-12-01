"""Section 02 numeric-sequence exercises that no existing family covered.

02.01 L3 asks for both parity subsequence limits and the limit of the whole
sequence. The 02.01 L1 and L2 cells reuse the frozen `analysis1-limits-*`
families unchanged.

02.02 L1 (sign of a simple difference) and part of L2 (a difference brought to
one fraction, or a ratio of positive terms) are new; they ask for the direction
and the least index of the strict tail, like the frozen `analysis1-limits-monotone-*`
families that fill the rest of L2 and all of L3. The legacy
`analysis1-sequence-increment-v1` checks one numerical increment only, so it is
not a 02.02 cell.

02.03 (exact infimum and supremum) has three new versions, one per level. The
frozen `analysis1-limits-bound-*` families ask for a boundedness class and valid
(not always exact) bounds, never attainment, and rely on trigonometric, radical
or series estimates; none is a standard geometric/rational form, a parity split
or an attainment question, so they are not 02.03 cells.

02.04 (exponential limits and e) adds only the L1 standard form
`((1 + x/n)^n)^k`. The frozen `analysis1-limits-*` e-families cover L2
(`reciprocal-power`, `exponential-power`, `negative-growing-power`: one
rewrite to the standard form) and L3 (`logarithmic-power`, `product-of-powers`,
`exponential-difference`: logarithms or several standard limits combined).
Reveal-time staged steps live in `app.engine.analysis_sequence_solution`.

"Reuse" of a frozen family means its v2 revision (`SequenceRevision`): the same
draw, statement, stored steps and answer under code version 2. The staged reveal
belongs to v2 only, so every v1 code keeps its historical output and reveal.
"""

from __future__ import annotations

import math
from collections.abc import Callable
from dataclasses import dataclass
from fractions import Fraction
from itertools import pairwise
from typing import Any, ClassVar

import sympy as sp
from pydantic import Field

from app.engine.answers.computational import (
    CategoryAnswer,
    FormulaAnswer,
    LimitAnswer,
    OrderedAnswer,
)
from app.engine.codes import encode
from app.engine.generators import analysis_limits
from app.engine.generators._sequence_limits import MONOTONICITY, MONOTONICITY_LABELS
from app.engine.generators.analysis_limits import AnalysisLimits, LimitParams
from app.engine.models import Answer, Drawn, Step, Task, TaskGenerator
from app.engine.prng import DeterministicRNG
from app.math_input.contracts import InputContract

SUBSEQUENCE_VERSION = "analysis-sequence-subsequence-limits-v1"

SUBSEQUENCE_LABELS = (
    "Limit of even-indexed terms",
    "Limit of odd-indexed terms",
    "Limit of the sequence",
)


class SequenceParams(Drawn):
    p: int = Field(ge=0, le=9)
    q: int = Field(ge=1, le=9)
    r: int = Field(ge=1, le=5)
    variant: int = Field(ge=0, le=3)


def _q(value: Fraction | int) -> sp.Rational:
    value = Fraction(value)
    return sp.Rational(value.numerator, value.denominator)


def frac(value: Fraction | int) -> str:
    """Exact LaTeX of a rational number."""
    value = Fraction(value)
    if value.denominator == 1:
        return str(value.numerator)
    sign = "-" if value < 0 else ""
    return rf"{sign}\frac{{{abs(value.numerator)}}}{{{value.denominator}}}"


def term(coefficient: int, body: str) -> str:
    """`coefficient*body` without a unit coefficient."""
    return body if coefficient == 1 else f"{coefficient}{body}"


def shift(p: int) -> str:
    """A leading constant summand `p+`, or nothing for zero."""
    return f"{p}+" if p else ""


# --- 02.01 L3: parity subsequences -------------------------------------------------


def subsequence_data(params: SequenceParams) -> dict[str, Any]:
    """Formula and both parity limits for one draw; `limit` is the whole sequence's."""
    p, q, r, variant = params.p % 5, params.q, params.r, params.variant
    if variant == 0:  # p + (-1)^n (sqrt(n^2 + 2qn) - n): the inner part tends to q.
        latex = rf"{shift(p)}(-1)^n\left(\sqrt{{n^2+{2 * q}n}}-n\right)"
        even, odd = _q(p + q), _q(p - q)
    elif variant == 1:  # p + (-1)^n (sqrt(n^2 + q) - n): the inner part tends to 0.
        latex = rf"{shift(p)}(-1)^n\left(\sqrt{{n^2+{q}}}-n\right)"
        even = odd = _q(p)
    elif variant == 2:  # ((-1)^n q n^2 + n) / (r n^2 + 1)
        latex = rf"\frac{{(-1)^n{term(q, 'n^2')}+n}}{{{term(r, 'n^2')}+1}}"
        even, odd = _q(Fraction(q, r)), _q(Fraction(-q, r))
    else:  # (q n + (-1)^n sqrt(n + r)) / (n + 1): the root is negligible.
        latex = rf"\frac{{{term(q, 'n')}+(-1)^n\sqrt{{n+{r}}}}}{{n+1}}"
        even = odd = _q(q)
    limit = even if even == odd else "does_not_exist"
    return {"latex": latex, "even": even, "odd": odd, "limit": limit}


def subsequence_value(params: SequenceParams, n: int) -> float:
    """The term a_n, with each root difference already rationalized for accuracy."""
    p, q, r, variant = params.p % 5, params.q, params.r, params.variant
    sign: int = (-1) ** n
    root: float  # typeshed types int ** 0.5 as Any (it may be complex for negative bases).
    if variant == 0:
        root = (n * n + 2 * q * n) ** 0.5
        return p + sign * (q * 2 * n / (root + n))
    if variant == 1:
        root = (n * n + q) ** 0.5
        return p + sign * (q / (root + n))
    if variant == 2:
        return (sign * q * n * n + n) / (r * n * n + 1)
    root = (n + r) ** 0.5
    return (q * n + sign * root) / (n + 1)


# --- Generators ----------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class SequenceExercise:
    version: str
    prefix: str
    difficulty: int
    code_version: ClassVar[int] = 1
    params: ClassVar[type[SequenceParams]] = SequenceParams
    requires: tuple[str, ...] = ()

    @property
    def family(self) -> str:
        return self.version.removesuffix("-v1")

    @property
    def answer(self) -> type[Answer]:
        return OrderedAnswer

    @property
    def step_text(self) -> dict[str, str]:
        return {
            "method": "Split the sequence into even and odd indices.",
            "calculation": "Find the limit of each subsequence.",
            "result": "Compare the two limits.",
        }

    def draw(self, seed: int) -> SequenceParams:
        rng = DeterministicRNG(seed)
        return SequenceParams(
            seed=seed,
            p=rng.randbelow(10),
            q=1 + rng.randbelow(5),
            r=1 + rng.randbelow(5),
            variant=rng.randbelow(4),
        )

    def _answer(self, params: SequenceParams) -> OrderedAnswer:
        data = subsequence_data(params)
        return OrderedAnswer(
            tuple(LimitAnswer(data[key]) for key in ("even", "odd", "limit")),
            SUBSEQUENCE_LABELS,
        )

    def input_contract(self, params: SequenceParams) -> InputContract:
        return self._answer(params).contract

    def statement(self, params: SequenceParams) -> str:
        return (
            rf"Let \(a_n={subsequence_data(params)['latex']}\) for integers \(n\ge1\). "
            r"Find the limits of the even-indexed terms \(a_{2k}\) and of the "
            r"odd-indexed terms \(a_{2k-1}\) as \(k\to\infty\). Then find "
            r"\(\lim_{n\to\infty}a_n\), or state that it does not exist."
        )

    def build(self, params: SequenceParams) -> Task:
        answer = self._answer(params)
        self._verify(params)
        data = subsequence_data(params)
        even, odd = Fraction(str(data["even"])), Fraction(str(data["odd"]))
        return Task(
            self.statement(params),
            (
                Step(
                    "method",
                    rf"a_n={data['latex']},\quad(-1)^{{2k}}=1,\ (-1)^{{2k-1}}=-1",
                ),
                Step(
                    "calculation",
                    rf"a_{{2k}}\to{frac(even)},\qquad a_{{2k-1}}\to{frac(odd)}",
                ),
                Step("result", answer.latex()),
            ),
            answer,
            {"difficulty": self.difficulty},
            encode(self.prefix, self.code_version, params.seed),
            self.version,
        )

    def _verify(self, params: SequenceParams) -> None:
        """Numerical self-check of both exact parity limits against late terms."""
        data = subsequence_data(params)
        for parity, key in ((0, "even"), (1, "odd")):
            tail = subsequence_value(params, 20000 + parity)
            if abs(tail - float(data[key])) > 1e-2:
                raise ValueError("Subsequence limit does not match the terms")


# --- 02.02 L1 and L2: monotonicity from n = 1 or from a threshold -------------------


MONOTONE_DIFFERENCE_VERSION = "analysis-sequence-monotone-difference-v1"
MONOTONE_TRANSFORM_VERSION = "analysis-sequence-monotone-transform-v1"


def signed_constant(value: int) -> str:
    """A trailing constant summand with its sign, or nothing for zero."""
    return f"{value:+d}" if value else ""


def monotone_data(level: int, params: SequenceParams) -> dict[str, Any]:
    """Formula, exact term function, direction and least strict-tail index of one draw.

    `difference` is a_{n+1}-a_n in closed form (L1 and the L2 fraction case) and
    `ratio` is a_{n+1}/a_n for the positive L2 power cases.
    """
    p, q, r, variant = params.p % 5, params.q, params.r, params.variant
    if level == 1:
        if variant == 0:  # p - q/(n+r): the difference q/((n+r)(n+r+1)) is positive.
            latex = rf"{p if p else ''}-\frac{{{q}}}{{n+{r}}}"
            value = lambda n: Fraction(p) - Fraction(q, n + r)  # noqa: E731
            difference = rf"\frac{{{q}}}{{(n+{r})(n+{r + 1})}}"
            direction, first = "increasing", 1
        elif variant == 1:  # p + q/(n+r): the difference is negative.
            latex = rf"{shift(p)}\frac{{{q}}}{{n+{r}}}"
            value = lambda n: Fraction(p) + Fraction(q, n + r)  # noqa: E731
            difference = rf"-\frac{{{q}}}{{(n+{r})(n+{r + 1})}}"
            direction, first = "decreasing", 1
        elif variant == 2:  # (n-r)^2 + p: the difference 2n-2r+1 is positive from n = r.
            latex = rf"(n-{r})^2{signed_constant(p)}"
            value = lambda n: Fraction((n - r) ** 2 + p)  # noqa: E731
            difference = rf"2n-{2 * r - 1}"
            direction, first = "increasing", r
        else:  # p + m n - n^2: the difference m-1-2n is negative once 2n > m-1.
            m = q + r
            latex = rf"{shift(p)}{m}n-n^2"
            value = lambda n: Fraction(p + m * n - n * n)  # noqa: E731
            difference = rf"{m - 1}-2n"
            direction, first = "decreasing", max(1, (m + 1) // 2)
        return {
            "latex": latex,
            "value": value,
            "difference": difference,
            "ratio": None,
            "direction": direction,
            "first": first,
        }
    base = q % 4 + 2
    if variant == 0:  # (q n + s)/(n + r): the difference (q r - s)/((n+r)(n+r+1)).
        delta = (params.p % 3 + 1) * (1 if params.p % 2 == 0 else -1)
        s = q * r + delta
        latex = rf"\frac{{{term(q, 'n')}{signed_constant(s)}}}{{n+{r}}}"
        value = lambda n: Fraction(q * n + s, n + r)  # noqa: E731
        sign = "-" if delta > 0 else ""
        difference = rf"{sign}\frac{{{abs(delta)}}}{{(n+{r})(n+{r + 1})}}"
        return {
            "latex": latex,
            "value": value,
            "difference": difference,
            "ratio": None,
            "s": s,
            "delta": delta,
            "direction": "decreasing" if delta > 0 else "increasing",
            "first": 1,
        }
    if variant == 1:  # base^n/(n+r): the ratio base(n+r)/(n+r+1) exceeds 1.
        latex = rf"\frac{{{base}^n}}{{n+{r}}}"
        value = lambda n: Fraction(base**n, n + r)  # noqa: E731
        ratio = rf"\frac{{{base}(n+{r})}}{{n+{r + 1}}}"
        direction = "increasing"
    else:  # (n+r)/base^n: the ratio (n+r+1)/(base(n+r)) is below 1.
        latex = rf"\frac{{n+{r}}}{{{base}^n}}"
        value = lambda n: Fraction(n + r, base**n)  # noqa: E731
        ratio = rf"\frac{{n+{r + 1}}}{{{base}(n+{r})}}"
        direction = "decreasing"
    return {
        "latex": latex,
        "value": value,
        "difference": None,
        "ratio": ratio,
        "base": base,
        "direction": direction,
        "first": 1,
    }


def strict_tail_start(value: Any, direction: str, horizon: int = 60) -> int:
    """Least N >= 1 with a strict step in `direction` at every n in [N, horizon)."""
    sign = 1 if direction == "increasing" else -1
    first = horizon
    for n in range(horizon - 1, 0, -1):
        if sign * (value(n + 1) - value(n)) > 0:
            first = n
        else:
            break
    return first


@dataclass(frozen=True, slots=True)
class MonotoneExercise:
    version: str
    prefix: str
    difficulty: int
    level: int
    code_version: ClassVar[int] = 1
    params: ClassVar[type[SequenceParams]] = SequenceParams
    requires: tuple[str, ...] = ()

    @property
    def family(self) -> str:
        return self.version.removesuffix("-v1")

    @property
    def answer(self) -> type[Answer]:
        return OrderedAnswer

    @property
    def step_text(self) -> dict[str, str]:
        if self.level == 1:
            return {
                "method": "Subtract consecutive terms.",
                "calculation": "Find where the difference has a constant strict sign.",
                "result": "Read off the direction and the first index.",
            }
        return {
            "method": "Bring the difference to one fraction or compare the ratio with 1.",
            "calculation": "Find the sign of the transformed expression.",
            "result": "Read off the direction and the first index.",
        }

    def draw(self, seed: int) -> SequenceParams:
        rng = DeterministicRNG(seed)
        return SequenceParams(
            seed=seed,
            p=rng.randbelow(10),
            q=1 + rng.randbelow(5),
            r=1 + rng.randbelow(5),
            variant=rng.randbelow(4 if self.level == 1 else 3),
        )

    def _answer(self, params: SequenceParams) -> OrderedAnswer:
        data = monotone_data(self.level, params)
        return OrderedAnswer(
            (
                CategoryAnswer(data["direction"], MONOTONICITY),
                FormulaAnswer(sp.Integer(data["first"])),
            ),
            MONOTONICITY_LABELS,
        )

    def input_contract(self, params: SequenceParams) -> InputContract:
        return self._answer(params).contract

    def statement(self, params: SequenceParams) -> str:
        data = monotone_data(self.level, params)
        hint = (
            r"Use the sign of \(a_{n+1}-a_n\). "
            if self.level == 1
            else r"Transform \(a_{n+1}-a_n\) or, for positive terms, \(a_{n+1}/a_n\). "
        )
        return (
            rf"Let \(a_n={data['latex']}\) for integers \(n\ge1\). {hint}"
            r"Give the direction (increasing or decreasing) in which the sequence is "
            r"eventually strictly monotone, and the least \(N\ge1\) such that every step "
            r"from \(a_n\) to \(a_{n+1}\) with \(n\ge N\) goes in that direction."
        )

    def build(self, params: SequenceParams) -> Task:
        answer = self._answer(params)
        self._verify(params)
        data = monotone_data(self.level, params)
        if data["difference"] is not None:
            method = rf"a_{{n+1}}-a_n={data['difference']}"
        else:
            method = rf"a_n>0,\quad\frac{{a_{{n+1}}}}{{a_n}}={data['ratio']}"
        relation = ">" if data["direction"] == "increasing" else "<"
        rhs = "0" if data["difference"] is not None else "1"
        lhs = r"a_{n+1}-a_n" if data["difference"] is not None else r"\frac{a_{n+1}}{a_n}"
        return Task(
            self.statement(params),
            (
                Step("method", method),
                Step("calculation", rf"{lhs}{relation}{rhs}\iff n\ge{data['first']}"),
                Step("result", answer.latex()),
            ),
            answer,
            {"difficulty": self.difficulty},
            encode(self.prefix, self.code_version, params.seed),
            self.version,
        )

    def _verify(self, params: SequenceParams) -> None:
        """Exact self-check: the stated N is the least index of a strict tail."""
        data = monotone_data(self.level, params)
        if strict_tail_start(data["value"], data["direction"]) != data["first"]:
            raise ValueError("Monotonicity threshold does not match the terms")


# --- 02.03: exact infimum and supremum, and their attainment -------------------------


BOUND_STANDARD_VERSION = "analysis-sequence-bounds-standard-v1"
BOUND_PARITY_VERSION = "analysis-sequence-bounds-parity-v1"
BOUND_ATTAINMENT_VERSION = "analysis-sequence-bounds-attainment-v1"
BOUND_VERSIONS = (BOUND_STANDARD_VERSION, BOUND_PARITY_VERSION, BOUND_ATTAINMENT_VERSION)
BOUND_LEVEL_VARIANTS = {1: 4, 2: 3, 3: 4}
EXTREMUM_LABELS = ("Infimum", "Supremum")
ATTAINMENT = ("attained", "not_attained")
ATTAINMENT_LABELS = ("Infimum", "Infimum attained", "Supremum", "Supremum attained")
ARROW = {"decreasing": r"\searrow", "increasing": r"\nearrow"}


class BoundParams(Drawn):
    p: int = Field(ge=0, le=4)
    q: int = Field(ge=1, le=5)
    r: int = Field(ge=1, le=5)
    variant: int = Field(ge=0, le=3)


@dataclass(frozen=True, slots=True)
class Branch:
    """The terms a_n with n = first, first + step, ...; strictly monotone towards `limit`."""

    condition: str
    formula: str
    first: int
    step: int
    direction: str
    limit: Fraction


def _sign_power(n: int) -> int:
    return 1 if n % 2 == 0 else -1


def bound_data(level: int, params: BoundParams) -> dict[str, Any]:
    """Formula, exact terms, monotone branches, and the exact infimum and supremum.

    `inf_at` and `sup_at` are the least index of a term equal to the bound, or
    None when no term reaches it.
    """
    p, q, r, variant = params.p, params.q, params.r, params.variant
    extra: dict[str, Any] = {}
    value: Callable[[int], Fraction]
    branches: tuple[Branch, ...]
    if level == 1:
        if variant in (0, 1):  # (k n + m)/(n + r) = k +- q/(n + r)
            k, sign = p + 1, 1 if variant == 0 else -1
            m = k * r + sign * q
            latex = rf"\frac{{{term(k, 'n')}{signed_constant(m)}}}{{n+{r}}}"
            value = lambda n: Fraction(k * n + m, n + r)  # noqa: E731
            formula = rf"{k}{'+' if sign > 0 else '-'}\frac{{{q}}}{{n+{r}}}"
            limit = Fraction(k)
            extra = {"k": k, "m": m}
        else:  # p +- q/b^n
            b, sign = r + 1, 1 if variant == 2 else -1
            head = shift(p) if sign > 0 else (f"{p}-" if p else "-")
            latex = formula = rf"{head}\frac{{{q}}}{{{b}^n}}"
            value = lambda n: p + sign * Fraction(q, b**n)  # noqa: E731
            limit = Fraction(p)
            extra = {"b": b}
        direction = "decreasing" if sign > 0 else "increasing"
        branches = (Branch("", formula, 1, 1, direction, limit),)
    elif level == 2:
        even_head, odd_head = shift(p), (f"{p}-" if p else "-")
        if variant == 0:  # p + (-1)^n q/n
            latex = rf"{shift(p)}(-1)^n\frac{{{q}}}{{n}}"
            value = lambda n: p + _sign_power(n) * Fraction(q, n)  # noqa: E731
            body, even_dir, odd_dir, even_lim, odd_lim = rf"\frac{{{q}}}{{n}}", 0, 1, p, p
        elif variant == 1:  # p + (-1)^n q n/(n + r)
            latex = rf"{shift(p)}(-1)^n\frac{{{term(q, 'n')}}}{{n+{r}}}"
            value = lambda n: p + _sign_power(n) * Fraction(q * n, n + r)  # noqa: E731
            body, even_dir, odd_dir = rf"\frac{{{term(q, 'n')}}}{{n+{r}}}", 1, 0
            even_lim, odd_lim = p + q, p - q
        else:  # p + (-1)^n q/b^n
            b = r + 1
            latex = rf"{shift(p)}(-1)^n\frac{{{q}}}{{{b}^n}}"
            value = lambda n: p + _sign_power(n) * Fraction(q, b**n)  # noqa: E731
            body, even_dir, odd_dir, even_lim, odd_lim = rf"\frac{{{q}}}{{{b}^n}}", 0, 1, p, p
            extra = {"b": b}
        directions = ("decreasing", "increasing")
        branches = (
            Branch(
                r"n\text{ even}",
                even_head + body,
                2,
                2,
                directions[even_dir],
                Fraction(even_lim),
            ),
            Branch(r"n\text{ odd}", odd_head + body, 1, 2, directions[odd_dir], Fraction(odd_lim)),
        )
    elif variant == 0:  # s(-1)^n + c/n
        s, c = p % 3 + 1, q + r
        latex = rf"{s if s > 1 else ''}(-1)^n+\frac{{{c}}}{{n}}"
        value = lambda n: s * _sign_power(n) + Fraction(c, n)  # noqa: E731
        branches = (
            Branch(r"n\text{ even}", rf"{s}+\frac{{{c}}}{{n}}", 2, 2, "decreasing", Fraction(s)),
            Branch(r"n\text{ odd}", rf"-{s}+\frac{{{c}}}{{n}}", 1, 2, "decreasing", Fraction(-s)),
        )
        extra = {"s": s, "c": c}
    elif variant in (1, 2):  # +-(-1)^n (q - c/n)
        c = r * (p + 1)
        up = (rf"{q}-\frac{{{c}}}{{n}}", "increasing", Fraction(q))
        down = (rf"-{q}+\frac{{{c}}}{{n}}", "decreasing", Fraction(-q))
        sign = 1 if variant == 1 else -1
        power = "n" if variant == 1 else "{n+1}"
        latex = rf"(-1)^{power}\left({q}-\frac{{{c}}}{{n}}\right)"
        value = lambda n: sign * _sign_power(n) * (q - Fraction(c, n))  # noqa: E731
        even, odd = (up, down) if variant == 1 else (down, up)
        branches = (
            Branch(r"n\text{ even}", even[0], 2, 2, even[1], even[2]),
            Branch(r"n\text{ odd}", odd[0], 1, 2, odd[1], odd[2]),
        )
        extra = {"c": c}
    else:  # cos(2 pi n/3) + c/n
        c = q + r - 1
        latex = rf"\cos\frac{{2\pi n}}{{3}}+\frac{{{c}}}{{n}}"
        value = lambda n: (1 if n % 3 == 0 else Fraction(-1, 2)) + Fraction(c, n)  # noqa: E731
        half = rf"-\frac{{1}}{{2}}+\frac{{{c}}}{{n}}"
        branches = (
            Branch(r"n=3k-2", half, 1, 3, "decreasing", Fraction(-1, 2)),
            Branch(r"n=3k-1", half, 2, 3, "decreasing", Fraction(-1, 2)),
            Branch(r"n=3k", rf"1+\frac{{{c}}}{{n}}", 3, 3, "decreasing", Fraction(1)),
        )
        extra = {"c": c}
    lowers = [
        (value(b.first), b.first) if b.direction == "increasing" else (b.limit, None)
        for b in branches
    ]
    uppers = [
        (value(b.first), b.first) if b.direction == "decreasing" else (b.limit, None)
        for b in branches
    ]
    inf, sup = min(v for v, _ in lowers), max(v for v, _ in uppers)
    inf_at = min((i for v, i in lowers if v == inf and i is not None), default=None)
    sup_at = min((i for v, i in uppers if v == sup and i is not None), default=None)
    return {
        "latex": latex,
        "value": value,
        "branches": branches,
        "lowers": lowers,
        "uppers": uppers,
        "inf": inf,
        "sup": sup,
        "inf_at": inf_at,
        "sup_at": sup_at,
        **extra,
    }


@dataclass(frozen=True, slots=True)
class BoundExercise:
    version: str
    prefix: str
    difficulty: int
    level: int
    code_version: ClassVar[int] = 1
    params: ClassVar[type[BoundParams]] = BoundParams
    requires: tuple[str, ...] = ()

    @property
    def family(self) -> str:
        return self.version.removesuffix("-v1")

    @property
    def answer(self) -> type[Answer]:
        return OrderedAnswer

    @property
    def step_text(self) -> dict[str, str]:
        if self.level == 1:
            return {
                "method": "Write the term as its limit plus a monotone remainder.",
                "calculation": "Take the first term and the limit as the two bounds.",
                "result": "Read off the infimum and the supremum.",
            }
        if self.level == 2:
            return {
                "method": "Split the terms into even and odd indices.",
                "calculation": "Find the first term and the limit of each monotone branch.",
                "result": "Take the smallest and the largest branch bound.",
            }
        return {
            "method": "Split the terms into monotone branches.",
            "calculation": "Compare the branch bounds and check which are terms.",
            "result": "Give each bound and whether a term equals it.",
        }

    def draw(self, seed: int) -> BoundParams:
        rng = DeterministicRNG(seed)
        return BoundParams(
            seed=seed,
            p=rng.randbelow(5),
            q=1 + rng.randbelow(5),
            r=1 + rng.randbelow(5),
            variant=rng.randbelow(BOUND_LEVEL_VARIANTS[self.level]),
        )

    def _answer(self, params: BoundParams) -> OrderedAnswer:
        data = bound_data(self.level, params)
        inf, sup = FormulaAnswer(_q(data["inf"])), FormulaAnswer(_q(data["sup"]))
        if self.level < 3:
            return OrderedAnswer((inf, sup), EXTREMUM_LABELS)
        return OrderedAnswer(
            (
                inf,
                CategoryAnswer(ATTAINMENT[data["inf_at"] is None], ATTAINMENT),
                sup,
                CategoryAnswer(ATTAINMENT[data["sup_at"] is None], ATTAINMENT),
            ),
            ATTAINMENT_LABELS,
        )

    def input_contract(self, params: BoundParams) -> InputContract:
        return self._answer(params).contract

    def statement(self, params: BoundParams) -> str:
        data = bound_data(self.level, params)
        hint = {
            1: r"Write \(a_n\) as its limit plus a monotone remainder. ",
            2: r"Treat even and odd indices \(n\) separately. ",
            3: "",
        }[self.level]
        ask = (
            r"Find the exact infimum and supremum of \(\{a_n:n\ge1\}\)."
            if self.level < 3
            else r"Find the exact infimum and supremum of \(\{a_n:n\ge1\}\), and state "
            r"for each whether it is attained (equal to some term \(a_n\)) or not attained."
        )
        return rf"Let \(a_n={data['latex']}\) for integers \(n\ge1\). {hint}{ask}"

    def build(self, params: BoundParams) -> Task:
        answer = self._answer(params)
        self._verify(params)
        data = bound_data(self.level, params)
        pieces = [
            (rf"{b.condition}:\ " if b.condition else "")
            + rf"a_n={b.formula}{ARROW[b.direction]}{frac(b.limit)}"
            for b in data["branches"]
        ]
        return Task(
            self.statement(params),
            (
                Step("method", r",\qquad ".join(pieces)),
                Step(
                    "calculation",
                    rf"\inf a_n={frac(data['inf'])},\qquad\sup a_n={frac(data['sup'])}",
                ),
                Step("result", answer.latex()),
            ),
            answer,
            {"difficulty": self.difficulty},
            encode(self.prefix, self.code_version, params.seed),
            self.version,
        )

    def _verify(self, params: BoundParams, horizon: int = 400) -> None:
        """Exact self-check of the branches and both bounds against the first terms."""
        data = bound_data(self.level, params)
        value = data["value"]
        for branch in data["branches"]:
            sign = 1 if branch.direction == "increasing" else -1
            indices = range(branch.first, horizon, branch.step)
            terms = [value(n) for n in indices]
            if any(sign * (later - earlier) <= 0 for earlier, later in pairwise(terms)):
                raise ValueError("A bound branch is not strictly monotone")
            if abs(terms[-1] - branch.limit) > Fraction(1, 10):
                raise ValueError("A bound branch does not approach its limit")
        terms = [value(n) for n in range(1, horizon)]
        for bound, at, below in (
            (data["inf"], data["inf_at"], True),
            (data["sup"], data["sup_at"], False),
        ):
            if any((t < bound) if below else (t > bound) for t in terms):
                raise ValueError("A term lies beyond the stated bound")
            hits = [n for n, t in enumerate(terms, 1) if t == bound]
            if (hits[0] if hits else None) != at:
                raise ValueError("Attainment does not match the terms")
            if at is None and min(abs(t - bound) for t in terms) > Fraction(1, 10):
                raise ValueError("The terms do not approach the stated bound")


# --- 02.04 L1: the standard e form -----------------------------------------------------


E_STANDARD_VERSION = "analysis-sequence-e-standard-v1"
E_STANDARD_VARIANTS = 4


class EParams(Drawn):
    p: int = Field(ge=1, le=4)
    q: int = Field(ge=1, le=4)
    variant: int = Field(ge=0, le=3)


def e_standard_data(params: EParams) -> dict[str, Any]:
    """Formula, first index, the standard-form `x` and power `k`, and the exact exponent.

    Every draw is `((1 + x/n)^n)^k` with rational x and positive integer k, so the
    limit is `e^(x k)`; `first` is the least index with a positive base.
    """
    p, q, variant = params.p, params.q, params.variant
    power = "n" if q == 1 else f"{q}n"
    if variant == 0:  # (1 + p/n)^(q n) -> e^(p q)
        latex = rf"\left(1+\frac{{{p}}}{{n}}\right)^{{{power}}}"
        x, k, first = Fraction(p), q, 1
    elif variant == 1:  # (1 - p/n)^(q n), n > p -> e^(-p q)
        latex = rf"\left(1-\frac{{{p}}}{{n}}\right)^{{{power}}}"
        x, k, first = Fraction(-p), q, p + 1
    else:  # (1 +- 1/(q n))^(p n) -> e^(+-p/q)
        sign = 1 if variant == 2 else -1
        bottom = "n" if q == 1 else f"{q}n"
        latex = (
            rf"\left(1{'+' if sign > 0 else '-'}\frac{{1}}{{{bottom}}}\right)"
            rf"^{{{'n' if p == 1 else f'{p}n'}}}"
        )
        x, k = Fraction(sign, q), p
        first = 2 if sign < 0 and q == 1 else 1
    return {"latex": latex, "x": x, "k": k, "first": first, "exponent": x * k}


def e_inner(x: Fraction) -> str:
    """`(1 + x/n)^n` with the sign of x written once, e.g. `(1-\\frac{1}{2n})^n` for x = -1/2."""
    sign = "+" if x > 0 else "-"
    return rf"\left(1{sign}\frac{{{abs(x.numerator)}}}{{{term(x.denominator, 'n')}}}\right)^n"


def e_standard_value(params: EParams, n: int) -> float:
    """The logarithm of a_n, computed stably as k n log(1 + x/n)."""
    data = e_standard_data(params)
    x = float(data["x"])
    k: int = data["k"]
    return k * n * math.log1p(x / n)


@dataclass(frozen=True, slots=True)
class EStandardExercise:
    version: str
    prefix: str
    difficulty: int
    code_version: ClassVar[int] = 1
    params: ClassVar[type[EParams]] = EParams
    requires: tuple[str, ...] = ()

    @property
    def family(self) -> str:
        return self.version.removesuffix("-v1")

    @property
    def answer(self) -> type[Answer]:
        return LimitAnswer

    @property
    def step_text(self) -> dict[str, str]:
        return {
            "method": "Match the base and the exponent with the standard form.",
            "calculation": "Apply the standard limit and the power rule.",
            "result": "Write the limit as a power of e.",
        }

    def draw(self, seed: int) -> EParams:
        rng = DeterministicRNG(seed)
        return EParams(
            seed=seed,
            p=1 + rng.randbelow(4),
            q=1 + rng.randbelow(4),
            variant=rng.randbelow(E_STANDARD_VARIANTS),
        )

    def _answer(self, params: EParams) -> LimitAnswer:
        return LimitAnswer(sp.exp(_q(e_standard_data(params)["exponent"])))

    def input_contract(self, params: EParams) -> InputContract:
        return self._answer(params).contract

    def statement(self, params: EParams) -> str:
        data = e_standard_data(params)
        return (
            rf"Let \(a_n={data['latex']}\) for integers \(n\ge{data['first']}\). "
            r"Use \(\lim_{n\to\infty}\left(1+\frac{x}{n}\right)^n=e^x\) to find "
            r"\(\lim_{n\to\infty}a_n\) exactly."
        )

    def build(self, params: EParams) -> Task:
        answer = self._answer(params)
        self._verify(params)
        data = e_standard_data(params)
        x, k = data["x"], data["k"]
        inner = e_inner(x)
        outer = inner if k == 1 else rf"\left({inner}\right)^{{{k}}}"
        limit = rf"e^{{{frac(x)}}}" if k == 1 else rf"\left(e^{{{frac(x)}}}\right)^{{{k}}}"
        return Task(
            self.statement(params),
            (
                Step("method", rf"a_n={outer},\qquad x={frac(x)}"),
                Step(
                    "calculation", rf"{inner}\to e^{{{frac(x)}}}\ \Longrightarrow\ a_n\to {limit}"
                ),
                Step("result", answer.latex()),
            ),
            answer,
            {"difficulty": self.difficulty},
            encode(self.prefix, self.code_version, params.seed),
            self.version,
        )

    def _verify(self, params: EParams) -> None:
        """Numerical self-check of the exponent, and positivity from the first index."""
        data = e_standard_data(params)
        if 1 + data["x"] / data["first"] <= 0:
            raise ValueError("The base is not positive from the first index")
        if abs(e_standard_value(params, 10**7) - float(data["exponent"])) > 1e-4:
            raise ValueError("The e-limit does not match the terms")


# --- Section 02 revisions of frozen `analysis1-limits-*` families ----------------------

# The frozen v1 versions that section 02 offers. Their codes, statements, stored steps,
# answers and reveal never change; section 02 issues their v2 revisions instead.
REVISED_FROZEN = (
    "analysis1-limits-rational-leading-v1",
    "analysis1-limits-rational-zero-v1",
    "analysis1-limits-rational-growth-v1",
    "analysis1-limits-conjugate-sequence-v1",
    "analysis1-limits-product-radical-v1",
    "analysis1-limits-radical-difference-growth-v1",
    "analysis1-limits-monotone-conjugate-v1",
    "analysis1-limits-monotone-ratio-v1",
    "analysis1-limits-monotone-rational-v1",
    "analysis1-limits-monotone-factorial-v1",
    "analysis1-limits-reciprocal-power-v1",
    "analysis1-limits-exponential-power-v1",
    "analysis1-limits-negative-growing-power-v1",
    "analysis1-limits-logarithmic-power-v1",
    "analysis1-limits-product-of-powers-v1",
    "analysis1-limits-exponential-difference-v1",
)


def revision(frozen: str) -> str:
    """The section 02 v2 version of a frozen v1 version."""
    return frozen.removesuffix("-v1") + "-v2"


@dataclass(frozen=True)
class SequenceRevision:
    """A frozen v1 limit family under a new code version with a staged reveal.

    The draw, statement, stored steps and answer equal the v1 family's; only the
    code version and the generator version differ. The staged steps in
    `analysis_sequence_solution` attach to this version, so a v1 code keeps its
    historical reveal wherever it is opened.
    """

    frozen: AnalysisLimits
    code_version: ClassVar[int] = 2
    params: ClassVar[type[LimitParams]] = LimitParams
    requires: tuple[str, ...] = ()

    @property
    def version(self) -> str:
        return revision(self.frozen.version)

    @property
    def family(self) -> str:
        return self.frozen.family

    @property
    def prefix(self) -> str:
        return self.frozen.prefix

    @property
    def difficulty(self) -> int:
        return self.frozen.difficulty

    @property
    def answer(self) -> type[Answer]:
        return self.frozen.answer

    @property
    def step_text(self) -> dict[str, str]:
        return self.frozen.step_text

    def draw(self, seed: int) -> LimitParams:
        return self.frozen.draw(seed)

    def input_contract(self, params: LimitParams) -> InputContract | None:
        return self.frozen.input_contract(params)

    def build(self, params: LimitParams) -> Task:
        task = self.frozen.build(params)
        return Task(
            task.statement,
            task.steps,
            task.answer,
            task.metadata,
            encode(self.prefix, self.code_version, params.seed),
            self.version,
        )


def revisions() -> tuple[SequenceRevision, ...]:
    frozen = {generator.version: generator for generator in analysis_limits.generators()}
    return tuple(SequenceRevision(frozen[version]) for version in REVISED_FROZEN)


def generators() -> tuple[TaskGenerator[Any], ...]:
    return (
        SequenceExercise(SUBSEQUENCE_VERSION, "SEQLA", 3),
        MonotoneExercise(MONOTONE_DIFFERENCE_VERSION, "SEQMA", 2, 1),
        MonotoneExercise(MONOTONE_TRANSFORM_VERSION, "SEQMB", 3, 2),
        BoundExercise(BOUND_STANDARD_VERSION, "SEQBA", 2, 1),
        BoundExercise(BOUND_PARITY_VERSION, "SEQBB", 3, 2),
        BoundExercise(BOUND_ATTAINMENT_VERSION, "SEQBC", 4, 3),
        EStandardExercise(E_STANDARD_VERSION, "SEQEA", 2),
        *revisions(),
    )
