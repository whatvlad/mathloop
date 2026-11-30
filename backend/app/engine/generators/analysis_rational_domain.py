"""Frozen rational-domain family with three denominator exclusions."""

from dataclasses import dataclass

import sympy as sp
from pydantic import Field

from app.engine.answers.computational import RealSetAnswer
from app.engine.codes import encode
from app.engine.models import Drawn, Step, Task
from app.engine.prng import DeterministicRNG
from app.math_input.contracts import InputContract


class RationalThreeParams(Drawn):
    a: int = Field(ge=1, le=4)
    b: int = Field(ge=1, le=4)
    d: int = Field(ge=1, le=4)


@dataclass(frozen=True)
class RationalThreeDomain:
    version = "analysis-rational-three-v1"
    family = "analysis-rational-three"
    prefix = "ANRT"
    code_version = 1
    params = RationalThreeParams
    answer = RealSetAnswer
    requires: tuple[str, ...] = ()
    step_text = {
        "denominator": "Exclude all original denominator zeros.",
        "result": "Write the complete domain.",
    }

    def draw(self, seed: int) -> RationalThreeParams:
        rng = DeterministicRNG(seed)
        return RationalThreeParams(
            seed=seed, a=1 + rng.randbelow(4), b=1 + rng.randbelow(4), d=1 + rng.randbelow(4)
        )

    def input_contract(self, params: RationalThreeParams) -> InputContract:
        return InputContract("real_set")

    def build(self, params: RationalThreeParams) -> Task:
        a, b, c = params.a, params.b, params.a + params.d
        domain = sp.S.Reals - sp.FiniteSet(-b, a, c)
        formula = rf"\frac{{x(x-{a})}}{{(x-{a})(x+{b})(x-{c})}}"
        return Task(
            f"Find the complete natural real domain of \\(f(x)={formula}\\).",
            (Step("denominator", rf"x\ne -{b},{a},{c}"), Step("result", str(sp.latex(domain)))),
            RealSetAnswer(domain),
            {"difficulty": 3},
            encode(self.prefix, 1, params.seed),
            self.version,
        )


def generators() -> tuple[RationalThreeDomain, ...]:
    return (RationalThreeDomain(),)
