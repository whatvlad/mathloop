"""Frozen rational domain with a cancelled denominator factor."""

from dataclasses import dataclass

import sympy as sp
from pydantic import Field

from app.engine.answers.computational import RealSetAnswer
from app.engine.codes import encode
from app.engine.models import Drawn, Step, Task
from app.engine.prng import DeterministicRNG
from app.math_input.contracts import InputContract


class CancelParams(Drawn):
    a: int = Field(ge=1, le=4)
    b: int = Field(ge=1, le=4)


@dataclass(frozen=True)
class CancelDomain:
    version = "analysis-cancel-domain-middle-v1"
    family = "analysis-cancel-domain-middle"
    prefix = "ANCAM"
    code_version = 1
    params = CancelParams
    answer = RealSetAnswer
    requires: tuple[str, ...] = ()
    step_text = {
        "denominator": "Exclude every original denominator zero.",
        "result": "Write the complete domain.",
    }

    def draw(self, seed: int) -> CancelParams:
        rng = DeterministicRNG(seed)
        return CancelParams(seed=seed, a=1 + rng.randbelow(4), b=1 + rng.randbelow(4))

    def input_contract(self, params: CancelParams) -> InputContract:
        return InputContract("real_set")

    def build(self, params: CancelParams) -> Task:
        a, b = params.a, params.b
        domain = sp.S.Reals - sp.FiniteSet(a, -b)
        formula = rf"\frac{{x(x-{a})}}{{(x-{a})(x+{b})}}"
        return Task(
            f"Find the complete natural real domain of \\(f(x)={formula}\\).",
            (Step("denominator", rf"x\ne {a},-{b}"), Step("result", str(sp.latex(domain)))),
            RealSetAnswer(domain),
            {"difficulty": 2},
            encode(self.prefix, 1, params.seed),
            self.version,
        )


def generators() -> tuple[CancelDomain, ...]:
    return (CancelDomain(),)
