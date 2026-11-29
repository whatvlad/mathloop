"""A bounded piecewise-domain family with immutable problem codes."""

from dataclasses import dataclass
from typing import Any

import sympy as sp
from pydantic import Field

from app.engine.answers.computational import RealSetAnswer
from app.engine.codes import encode
from app.engine.models import Drawn, Step, Task
from app.engine.prng import DeterministicRNG
from app.math_input.contracts import InputContract


class PiecewiseDomainParams(Drawn):
    a: int = Field(ge=-3, le=3)
    b: int = Field(ge=-3, le=3)


def branch_sets(params: PiecewiseDomainParams) -> tuple[Any, Any]:
    left = sp.Interval.Ropen(params.a, 0) if params.a < 0 else sp.EmptySet
    right = sp.Interval(0, params.b) if params.b >= 0 else sp.EmptySet
    return left, right


@dataclass(frozen=True)
class PiecewiseDomain:
    version = "analysis-piecewise-domain-v1"
    family = "analysis-piecewise-domain"
    prefix = "ANPD"
    code_version = 1
    params = PiecewiseDomainParams
    answer = RealSetAnswer
    requires: tuple[str, ...] = ()
    step_text = {
        "left": "Intersect the first square-root condition with its branch.",
        "right": "Intersect the second square-root condition with its branch.",
        "result": "Take the union of the two branch domains.",
    }

    def draw(self, seed: int) -> PiecewiseDomainParams:
        rng = DeterministicRNG(seed)
        return PiecewiseDomainParams(seed=seed, a=rng.randbelow(7) - 3, b=rng.randbelow(7) - 3)

    def input_contract(self, params: PiecewiseDomainParams) -> InputContract:
        return InputContract("real_set")

    def build(self, params: PiecewiseDomainParams) -> Task:
        left, right = branch_sets(params)
        domain = sp.Union(left, right)
        a, b = params.a, params.b
        statement = (
            r"Find the complete natural real domain of \(f(x)="
            + rf"\begin{{cases}}\sqrt{{x-({a})}},&x<0,\\\sqrt{{({b})-x}},&x\ge0.\end{{cases}}\)."
        )
        return Task(
            statement,
            (
                Step("left", str(sp.latex(left))),
                Step("right", str(sp.latex(right))),
                Step("result", str(sp.latex(domain))),
            ),
            RealSetAnswer(domain),
            {"difficulty": 3},
            encode(self.prefix, 1, params.seed),
            self.version,
        )


def generators() -> tuple[PiecewiseDomain, ...]:
    return (PiecewiseDomain(),)
