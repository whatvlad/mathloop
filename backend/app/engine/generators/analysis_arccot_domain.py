"""Frozen arccotangent domains with restricted inner inputs."""

from dataclasses import dataclass
from typing import Literal

import sympy as sp
from pydantic import Field

from app.engine.answers.computational import RealSetAnswer
from app.engine.codes import encode
from app.engine.models import Drawn, Step, Task
from app.engine.prng import DeterministicRNG
from app.math_input.contracts import InputContract


class ArccotDomainParams(Drawn):
    a: int = Field(ge=1, le=4)
    b: int = Field(ge=1, le=4)


@dataclass(frozen=True)
class ArccotDomain:
    level: Literal[2, 3]
    code_version = 1
    params = ArccotDomainParams
    answer = RealSetAnswer
    requires: tuple[str, ...] = ()
    step_text = {
        "inner": "Determine where the arccotangent input is real.",
        "result": "Write the complete domain.",
    }

    @property
    def version(self) -> str:
        return f"analysis-arccot-domain-{'middle' if self.level == 2 else 'advanced'}-v1"

    @property
    def family(self) -> str:
        return self.version.removesuffix("-v1")

    @property
    def prefix(self) -> str:
        return "ANACM" if self.level == 2 else "ANACA"

    def draw(self, seed: int) -> ArccotDomainParams:
        rng = DeterministicRNG(seed)
        return ArccotDomainParams(seed=seed, a=1 + rng.randbelow(4), b=1 + rng.randbelow(4))

    def input_contract(self, params: ArccotDomainParams) -> InputContract:
        return InputContract("real_set")

    def build(self, params: ArccotDomainParams) -> Task:
        a, b = params.a, params.b
        if self.level == 2:
            inner = rf"\frac{{{b}}}{{x-{a}}}"
            condition = rf"x\ne {a}"
            domain = sp.S.Reals - sp.FiniteSet(a)
        else:
            inner = rf"\sqrt{{\frac{{x-{a}}}{{x+{b}}}}}"
            condition = rf"\frac{{x-{a}}}{{x+{b}}}\ge0"
            domain = sp.Union(sp.Interval.open(-sp.oo, -b), sp.Interval(a, sp.oo))
        formula = rf"\operatorname{{arccot}}\left({inner}\right)"
        return Task(
            f"Find the complete natural real domain of \\(f(x)={formula}\\).",
            (Step("inner", condition), Step("result", str(sp.latex(domain)))),
            RealSetAnswer(domain),
            {"difficulty": self.level},
            encode(self.prefix, 1, params.seed),
            self.version,
        )


def generators() -> tuple[ArccotDomain, ...]:
    return (ArccotDomain(2), ArccotDomain(3))
