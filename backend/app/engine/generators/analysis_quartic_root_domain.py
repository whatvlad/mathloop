"""Frozen shifted and rational fourth-power root domain families."""

from dataclasses import dataclass
from typing import Literal

import sympy as sp
from pydantic import Field

from app.engine.answers.computational import RealSetAnswer
from app.engine.codes import encode
from app.engine.models import Drawn, Step, Task
from app.engine.prng import DeterministicRNG
from app.math_input.contracts import InputContract


class QuarticRootParams(Drawn):
    a: int = Field(ge=1, le=4)
    b: int = Field(ge=1, le=4)


@dataclass(frozen=True)
class QuarticRootDomain:
    level: Literal[2, 3]
    code_version = 1
    params = QuarticRootParams
    answer = RealSetAnswer
    requires: tuple[str, ...] = ()
    step_text = {
        "condition": "Require a nonnegative square-root input.",
        "result": "Write the complete domain.",
    }

    @property
    def version(self) -> str:
        return f"analysis-quartic-root-{'middle' if self.level == 2 else 'advanced'}-v1"

    @property
    def family(self) -> str:
        return self.version.removesuffix("-v1")

    @property
    def prefix(self) -> str:
        return "ANQRM" if self.level == 2 else "ANQRA"

    def draw(self, seed: int) -> QuarticRootParams:
        rng = DeterministicRNG(seed)
        return QuarticRootParams(seed=seed, a=1 + rng.randbelow(4), b=1 + rng.randbelow(4))

    def input_contract(self, params: QuarticRootParams) -> InputContract:
        return InputContract("real_set")

    def build(self, params: QuarticRootParams) -> Task:
        a, b = params.a, params.b
        if self.level == 2:
            formula = rf"\sqrt{{{a**4}-(x-{b})^4}}"
            condition = rf"(x-{b})^4\le {a**4}"
            domain = sp.Interval(b - a, b + a)
        else:
            formula = rf"\sqrt{{\frac{{{a**4}-x^4}}{{x-{b}}}}}"
            condition = rf"\frac{{{a**4}-x^4}}{{x-{b}}}\ge0,\quad x\ne {b}"
            left = sp.Interval(-sp.oo, -a)
            right = (
                sp.Interval.Lopen(b, a)
                if b < a
                else sp.Interval.Ropen(a, b)
                if b > a
                else sp.EmptySet
            )
            domain = sp.Union(left, right)
        return Task(
            f"Find the complete natural real domain of \\(f(x)={formula}\\).",
            (Step("condition", condition), Step("result", str(sp.latex(domain)))),
            RealSetAnswer(domain),
            {"difficulty": self.level},
            encode(self.prefix, 1, params.seed),
            self.version,
        )


def generators() -> tuple[QuarticRootDomain, ...]:
    return (QuarticRootDomain(2), QuarticRootDomain(3))
