"""Frozen square root of a rational function domain family."""

from dataclasses import dataclass

import sympy as sp
from pydantic import Field

from app.engine.answers.computational import RealSetAnswer
from app.engine.codes import encode
from app.engine.models import Drawn, Step, Task
from app.engine.prng import DeterministicRNG
from app.math_input.contracts import InputContract


class RootFractionParams(Drawn):
    a: int = Field(ge=1, le=4)
    b: int = Field(ge=1, le=4)


@dataclass(frozen=True)
class RootFractionDomain:
    version = "analysis-root-fraction-v1"
    family = "analysis-root-fraction"
    prefix = "ANRF"
    code_version = 1
    params = RootFractionParams
    answer = RealSetAnswer
    requires: tuple[str, ...] = ()
    step_text = {
        "root": "Require a nonnegative fraction with a nonzero denominator.",
        "result": "Write the complete domain.",
    }

    def draw(self, seed: int) -> RootFractionParams:
        rng = DeterministicRNG(seed)
        return RootFractionParams(seed=seed, a=1 + rng.randbelow(4), b=1 + rng.randbelow(4))

    def input_contract(self, params: RootFractionParams) -> InputContract:
        return InputContract("real_set")

    def build(self, params: RootFractionParams) -> Task:
        a, b = params.a, params.b
        domain = sp.Union(sp.Interval.open(-sp.oo, -b), sp.Interval(a, sp.oo))
        formula = rf"\sqrt{{\frac{{x-{a}}}{{x+{b}}}}}"
        return Task(
            f"Find the complete natural real domain of \\(f(x)={formula}\\).",
            (
                Step("root", rf"\frac{{x-{a}}}{{x+{b}}}\ge0,\ x\ne -{b}"),
                Step("result", str(sp.latex(domain))),
            ),
            RealSetAnswer(domain),
            {"difficulty": 3},
            encode(self.prefix, 1, params.seed),
            self.version,
        )


def generators() -> tuple[RootFractionDomain, ...]:
    return (RootFractionDomain(),)
