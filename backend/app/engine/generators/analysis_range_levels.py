"""Range exercises with several elementary shapes (Basic) and piecewise unions (Advanced)."""

from dataclasses import dataclass
from typing import Literal

import sympy as sp
from pydantic import Field

from app.engine.answers.computational import RealSetAnswer
from app.engine.codes import encode
from app.engine.models import Drawn, Step, Task
from app.engine.prng import DeterministicRNG
from app.math_input.contracts import InputContract

X = sp.Symbol("x", real=True)

# Basic kinds: what makes the range one-sided, open or punctured.
PARABOLA_UP, PARABOLA_DOWN, ROOT, EXPONENTIAL, RECIPROCAL = range(5)
# Advanced shapes: how the two branch images meet.
GAP, TOUCH, OVERLAP = range(3)


class RangeLevelParams(Drawn):
    kind: int = Field(ge=0, le=4)
    h: int = Field(ge=-2, le=2)
    k: int = Field(ge=-3, le=3)
    falling: int = Field(ge=0, le=1)


def basic_expr(p: RangeLevelParams) -> sp.Expr:
    u = X - p.h
    return (
        u**2 + p.k,
        p.k - u**2,
        sp.sqrt(u) + p.k,
        sp.exp(u) + p.k,
        1 / u + p.k,
    )[p.kind]


def basic_range(p: RangeLevelParams) -> sp.Set:
    k = p.k
    return (
        sp.Interval(k, sp.oo),
        sp.Interval(-sp.oo, k),
        sp.Interval(k, sp.oo),
        sp.Interval.open(k, sp.oo),
        sp.Union(sp.Interval.open(-sp.oo, k), sp.Interval.open(k, sp.oo)),
    )[p.kind]


def shape(p: RangeLevelParams) -> int:
    return p.kind % 3


def branches(p: RangeLevelParams) -> tuple[sp.Expr, sp.Expr, sp.Expr]:
    """First branch on [h-2, h), second on [h, h+2], and the second branch's minimum c2."""
    h, c1 = p.h, p.k
    first = (X - h + c1) if not p.falling else (h - X + c1 - 2)
    c2 = c1 + (1, 0, -1)[shape(p)]
    return first, (X - h - 1) ** 2 + c2, sp.Integer(c2)


def first_image(p: RangeLevelParams) -> sp.Interval:
    c1 = p.k
    if p.falling:
        return sp.Interval.Lopen(c1 - 2, c1)
    return sp.Interval.Ropen(c1 - 2, c1)


def second_image(p: RangeLevelParams) -> sp.Interval:
    c2 = branches(p)[2]
    return sp.Interval(c2, c2 + 1)


def advanced_range(p: RangeLevelParams) -> sp.Set:
    return sp.Union(first_image(p), second_image(p))


def advanced_formula(p: RangeLevelParams) -> str:
    first, second, _ = branches(p)
    h = p.h
    return (
        rf"f(x)=\begin{{cases}}{sp.latex(first)},&x\in[{h - 2},{h}),\\"
        rf"{sp.latex(second)},&x\in[{h},{h + 2}]\end{{cases}}"
    )


NAMES = {1: "1", 3: "3"}


@dataclass(frozen=True)
class RangeLevel:
    level: Literal[1, 3]
    code_version = 2
    params = RangeLevelParams
    answer = RealSetAnswer
    requires: tuple[str, ...] = ()
    step_text = {"method": "Find the values reached by the function.", "result": "Write the range."}

    @property
    def version(self) -> str:
        return f"analysis-function-range-{self.level}-v2"

    @property
    def family(self) -> str:
        return f"analysis-function-range-{self.level}"

    @property
    def prefix(self) -> str:
        return {1: "ANRGB", 3: "ANRGA"}[self.level]

    def draw(self, seed: int) -> RangeLevelParams:
        rng = DeterministicRNG(seed)
        return RangeLevelParams(
            seed=seed,
            kind=rng.randbelow(5),
            h=rng.randbelow(5) - 2,
            k=rng.randbelow(7) - 3,
            falling=rng.randbelow(2),
        )

    def input_contract(self, params: RangeLevelParams) -> InputContract:
        return InputContract("real_set")

    def build(self, p: RangeLevelParams) -> Task:
        if self.level == 1:
            formula = rf"f(x)={sp.latex(basic_expr(p))}"
            answer = basic_range(p)
            statement = f"Find the complete range of \\({formula}\\) on its natural domain."
        else:
            formula = advanced_formula(p)
            answer = advanced_range(p)
            statement = f"Find the complete range of \\({formula}\\)."
        return Task(
            statement,
            (Step("method", r"y=f(x)"), Step("result", sp.latex(answer))),
            RealSetAnswer(answer),
            {"difficulty": self.level},
            encode(self.prefix, self.code_version, p.seed),
            self.version,
        )


def generators() -> tuple[RangeLevel, ...]:
    return (RangeLevel(1), RangeLevel(3))
