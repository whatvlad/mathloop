"""Frozen arctangent domain families with inner restrictions."""

from dataclasses import dataclass
from typing import Literal

import sympy as sp
from pydantic import Field

from app.engine.answers.computational import RealSetAnswer
from app.engine.codes import encode
from app.engine.models import Drawn, Step, Task
from app.engine.prng import DeterministicRNG
from app.math_input.contracts import InputContract


class ArctanDomainParams(Drawn):
    a: int = Field(ge=1, le=4)
    b: int = Field(ge=1, le=4)


@dataclass(frozen=True)
class ArctanDomain:
    level: Literal[2, 3]
    code_version = 1
    params = ArctanDomainParams
    answer = RealSetAnswer
    requires: tuple[str, ...] = ()
    step_text = {
        "inner": "Find the domain of the input to arctangent.",
        "result": "Write the complete domain.",
    }

    @property
    def version(self) -> str:
        return f"analysis-arctan-fraction-{'middle' if self.level == 2 else 'advanced'}-v1"

    @property
    def family(self) -> str:
        return self.version.removesuffix("-v1")

    @property
    def prefix(self) -> str:
        return "ANATM" if self.level == 2 else "ANATA"

    def draw(self, seed: int) -> ArctanDomainParams:
        rng = DeterministicRNG(seed)
        return ArctanDomainParams(seed=seed, a=1 + rng.randbelow(4), b=1 + rng.randbelow(4))

    def input_contract(self, params: ArctanDomainParams) -> InputContract:
        return InputContract("real_set")

    def build(self, params: ArctanDomainParams) -> Task:
        a, b = params.a, params.b
        if self.level == 2:
            inner = rf"\frac{{\sqrt{{{b}-x}}}}{{x-{a}}}"
            condition = rf"x\le {b},\quad x\ne {a}"
            domain = sp.Interval(-sp.oo, b) - sp.FiniteSet(a)
        else:
            inner = rf"\sqrt{{\frac{{x-{a}}}{{x+{b}}}}}"
            condition = rf"\frac{{x-{a}}}{{x+{b}}}\ge0"
            domain = sp.Union(sp.Interval.open(-sp.oo, -b), sp.Interval(a, sp.oo))
        return Task(
            f"Find the complete natural real domain of \\(f(x)=\\arctan\\left({inner}\\right)\\).",
            (Step("inner", condition), Step("result", str(sp.latex(domain)))),
            RealSetAnswer(domain),
            {"difficulty": self.level},
            encode(self.prefix, 1, params.seed),
            self.version,
        )


def generators() -> tuple[ArctanDomain, ...]:
    return (ArctanDomain(2), ArctanDomain(3))
