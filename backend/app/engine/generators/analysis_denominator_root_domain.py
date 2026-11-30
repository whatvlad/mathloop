"""Frozen denominator-root domain families for distinct reasoning levels."""

from dataclasses import dataclass
from typing import Literal

import sympy as sp
from pydantic import Field

from app.engine.answers.computational import RealSetAnswer
from app.engine.codes import encode
from app.engine.models import Drawn, Step, Task
from app.engine.prng import DeterministicRNG
from app.math_input.contracts import InputContract


class DenominatorRootParams(Drawn):
    a: int = Field(ge=1, le=4)
    b: int = Field(ge=1, le=4)


@dataclass(frozen=True)
class DenominatorRootDomain:
    level: Literal[1, 3]
    code_version = 1
    params = DenominatorRootParams
    answer = RealSetAnswer
    requires: tuple[str, ...] = ()
    step_text = {
        "condition": "Require the denominator radicand to be strictly positive.",
        "result": "Write the complete domain.",
    }

    @property
    def version(self) -> str:
        return f"analysis-denroot-{'basic' if self.level == 1 else 'advanced'}-v1"

    @property
    def family(self) -> str:
        return self.version.removesuffix("-v1")

    @property
    def prefix(self) -> str:
        return "ANDRB" if self.level == 1 else "ANDRA"

    def draw(self, seed: int) -> DenominatorRootParams:
        rng = DeterministicRNG(seed)
        return DenominatorRootParams(seed=seed, a=1 + rng.randbelow(4), b=1 + rng.randbelow(4))

    def input_contract(self, params: DenominatorRootParams) -> InputContract:
        return InputContract("real_set")

    def build(self, params: DenominatorRootParams) -> Task:
        a, b = params.a, params.b
        if self.level == 1:
            formula = rf"\frac{{1}}{{\sqrt{{x-{a}}}}}"
            condition = rf"x-{a}>0"
            domain = sp.Interval.open(a, sp.oo)
        else:
            formula = rf"\frac{{1}}{{\sqrt{{\frac{{x-{a}}}{{x+{b}}}}}}}"
            condition = rf"\frac{{x-{a}}}{{x+{b}}}>0"
            domain = sp.Union(sp.Interval.open(-sp.oo, -b), sp.Interval.open(a, sp.oo))
        return Task(
            f"Find the complete natural real domain of \\(f(x)={formula}\\).",
            (Step("condition", condition), Step("result", str(sp.latex(domain)))),
            RealSetAnswer(domain),
            {"difficulty": self.level},
            encode(self.prefix, 1, params.seed),
            self.version,
        )


def generators() -> tuple[DenominatorRootDomain, ...]:
    return (DenominatorRootDomain(1), DenominatorRootDomain(3))
