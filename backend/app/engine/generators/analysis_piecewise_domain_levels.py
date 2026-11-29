"""Two frozen piecewise-domain families with distinct branch restrictions."""

from dataclasses import dataclass
from typing import Literal

import sympy as sp
from pydantic import Field

from app.engine.answers.computational import RealSetAnswer
from app.engine.codes import encode
from app.engine.models import Drawn, Step, Task
from app.engine.prng import DeterministicRNG
from app.math_input.contracts import InputContract


class PiecewiseLevelParams(Drawn):
    a: int = Field(ge=-3, le=3)
    b: int = Field(ge=1, le=4)


@dataclass(frozen=True)
class PiecewiseLevel:
    level: Literal[1, 2]
    code_version = 1
    params = PiecewiseLevelParams
    answer = RealSetAnswer
    requires: tuple[str, ...] = ()
    step_text = {
        "left": "Intersect the first branch with its square-root condition.",
        "right": "Find where the second branch is defined.",
        "result": "Join the branch domains.",
    }

    @property
    def version(self) -> str:
        return f"analysis-piecewise-domain-{'basic' if self.level == 1 else 'middle'}-v1"

    @property
    def family(self) -> str:
        return self.version.removesuffix("-v1")

    @property
    def prefix(self) -> str:
        return "ANPDB" if self.level == 1 else "ANPDM"

    def draw(self, seed: int) -> PiecewiseLevelParams:
        rng = DeterministicRNG(seed)
        return PiecewiseLevelParams(seed=seed, a=rng.randbelow(7) - 3, b=1 + rng.randbelow(4))

    def input_contract(self, params: PiecewiseLevelParams) -> InputContract:
        return InputContract("real_set")

    def build(self, params: PiecewiseLevelParams) -> Task:
        a, b = params.a, params.b
        domain = sp.Interval(min(a, 0), sp.oo)
        right = rf"x+{b}"
        if self.level == 2:
            right = rf"\frac{{1}}{{x-{b}}}"
            domain = domain - sp.FiniteSet(b)
        formula = rf"\begin{{cases}}\sqrt{{x-({a})}},&x<0,\\{right},&x\ge0.\end{{cases}}"
        return Task(
            f"Find the complete natural real domain of \\(f(x)={formula}\\).",
            (
                Step("left", rf"x\ge {a},\ x<0"),
                Step("right", rf"x\ge0,\ x\ne {b}" if self.level == 2 else r"x\ge0"),
                Step("result", str(sp.latex(domain))),
            ),
            RealSetAnswer(domain),
            {"difficulty": self.level},
            encode(self.prefix, 1, params.seed),
            self.version,
        )


def generators() -> tuple[PiecewiseLevel, ...]:
    return (PiecewiseLevel(1), PiecewiseLevel(2))
