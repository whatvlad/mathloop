"""Section 02 numeric-sequence exercises that no existing family covered.

02.01 L3 asks for both parity subsequence limits and the limit of the whole
sequence. The 02.01 L1 and L2 cells reuse the frozen `analysis1-limits-*`
families unchanged. Reveal-time staged steps live in
`app.engine.analysis_sequence_solution`.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Any, ClassVar

import sympy as sp
from pydantic import Field

from app.engine.answers.computational import LimitAnswer, OrderedAnswer
from app.engine.codes import encode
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


def generators() -> tuple[TaskGenerator[Any], ...]:
    return (SequenceExercise(SUBSEQUENCE_VERSION, "SEQLA", 3),)
