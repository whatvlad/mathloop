"""Section 02 numeric-sequence exercises that no existing family covered.

02.01 L3 asks for both parity subsequence limits and the limit of the whole
sequence. The 02.01 L1 and L2 cells reuse the frozen `analysis1-limits-*`
families unchanged.

02.02 L1 (sign of a simple difference) and part of L2 (a difference brought to
one fraction, or a ratio of positive terms) are new; they ask for the direction
and the least index of the strict tail, like the frozen `analysis1-limits-monotone-*`
families that fill the rest of L2 and all of L3. The legacy
`analysis1-sequence-increment-v1` checks one numerical increment only, so it is
not a 02.02 cell. Reveal-time staged steps live in
`app.engine.analysis_sequence_solution`.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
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
from app.engine.generators._sequence_limits import MONOTONICITY, MONOTONICITY_LABELS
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
    sign = (-1) ** n
    if variant == 0:
        return p + sign * (q * 2 * n / ((n * n + 2 * q * n) ** 0.5 + n))
    if variant == 1:
        return p + sign * (q / ((n * n + q) ** 0.5 + n))
    if variant == 2:
        return (sign * q * n * n + n) / (r * n * n + 1)
    return (q * n + sign * (n + r) ** 0.5) / (n + 1)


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


def generators() -> tuple[TaskGenerator[Any], ...]:
    return (
        SequenceExercise(SUBSEQUENCE_VERSION, "SEQLA", 3),
        MonotoneExercise(MONOTONE_DIFFERENCE_VERSION, "SEQMA", 2, 1),
        MonotoneExercise(MONOTONE_TRANSFORM_VERSION, "SEQMB", 3, 2),
    )
