"""Frozen root-over-quadratic families with case-aware exclusions."""

from dataclasses import dataclass
from typing import Literal

import sympy as sp
from pydantic import Field

from app.engine.answers.computational import RealSetAnswer
from app.engine.codes import encode
from app.engine.models import Drawn, Step, Task
from app.engine.prng import DeterministicRNG
from app.math_input.contracts import InputContract


class RootQuadraticParams(Drawn):
    a: int = Field(ge=1, le=4)
    b: int = Field(ge=1, le=4)


@dataclass(frozen=True)
class RootQuadraticDomain:
    level: Literal[2, 3]
    code_version = 1
    params = RootQuadraticParams
    answer = RealSetAnswer
    requires: tuple[str, ...] = ()
    step_text = {
        "root": "Find where the square root is real.",
        "denominator": "Exclude denominator zeros.",
        "result": "Intersect both conditions.",
    }

    @property
    def version(self) -> str:
        return f"analysis-root-quadratic-{'middle' if self.level == 2 else 'advanced'}-v1"

    @property
    def family(self) -> str:
        return self.version.removesuffix("-v1")

    @property
    def prefix(self) -> str:
        return "ANRQM" if self.level == 2 else "ANRQA"

    def draw(self, seed: int) -> RootQuadraticParams:
        rng = DeterministicRNG(seed)
        return RootQuadraticParams(seed=seed, a=1 + rng.randbelow(4), b=1 + rng.randbelow(4))

    def input_contract(self, params: RootQuadraticParams) -> InputContract:
        return InputContract("real_set")

    def build(self, params: RootQuadraticParams) -> Task:
        a, b = params.a, params.b
        if self.level == 2:
            root = rf"\sqrt{{{a}-x}}"
            condition = rf"x\le {a}"
            domain = sp.Interval(-sp.oo, a) - sp.FiniteSet(-b, b)
        else:
            root = rf"\sqrt{{\frac{{x-{a}}}{{x+{b}}}}}"
            condition = rf"\frac{{x-{a}}}{{x+{b}}}\ge0"
            domain = sp.Union(sp.Interval.open(-sp.oo, -b), sp.Interval(a, sp.oo)) - sp.FiniteSet(b)
        formula = rf"\frac{{{root}}}{{x^2-{b * b}}}"
        return Task(
            f"Find the complete natural real domain of \\(f(x)={formula}\\).",
            (
                Step("root", condition),
                Step("denominator", rf"x\ne -{b},{b}"),
                Step("result", str(sp.latex(domain))),
            ),
            RealSetAnswer(domain),
            {"difficulty": self.level},
            encode(self.prefix, 1, params.seed),
            self.version,
        )


def generators() -> tuple[RootQuadraticDomain, ...]:
    return (RootQuadraticDomain(2), RootQuadraticDomain(3))
