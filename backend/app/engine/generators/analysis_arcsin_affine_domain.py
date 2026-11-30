"""Frozen affine arcsine domain families with distinct reasoning."""

from dataclasses import dataclass
from typing import Literal

import sympy as sp
from pydantic import Field

from app.engine.answers.computational import RealSetAnswer
from app.engine.codes import encode
from app.engine.models import Drawn, Step, Task
from app.engine.prng import DeterministicRNG
from app.math_input.contracts import InputContract


class ArcsinAffineParams(Drawn):
    a: int = Field(ge=1, le=4)
    b: int = Field(ge=1, le=4)
    c: int = Field(ge=0, le=4)


@dataclass(frozen=True)
class ArcsinAffineDomain:
    level: Literal[2, 3]
    code_version = 1
    params = ArcsinAffineParams
    answer = RealSetAnswer
    requires: tuple[str, ...] = ()
    step_text = {
        "arcsin": "Require an arcsine input between -1 and 1.",
        "root": "Apply the square-root condition.",
        "result": "Write the complete domain.",
    }

    @property
    def version(self) -> str:
        return f"analysis-arcsin-affine-{'middle' if self.level == 2 else 'advanced'}-v1"

    @property
    def family(self) -> str:
        return self.version.removesuffix("-v1")

    @property
    def prefix(self) -> str:
        return "ANASM" if self.level == 2 else "ANASA"

    def draw(self, seed: int) -> ArcsinAffineParams:
        rng = DeterministicRNG(seed)
        return ArcsinAffineParams(
            seed=seed, a=1 + rng.randbelow(4), b=1 + rng.randbelow(4), c=rng.randbelow(5)
        )

    def input_contract(self, params: ArcsinAffineParams) -> InputContract:
        return InputContract("real_set")

    def build(self, params: ArcsinAffineParams) -> Task:
        a, b, c = params.a, params.b, params.c
        linear = "x" if a == 1 else f"{a}x"
        steps: tuple[Step, ...]
        domain = sp.Interval(sp.Rational(b - 1, a), sp.Rational(b + 1, a))
        if self.level == 2:
            formula = rf"\arcsin({b}-{linear})"
            steps = (
                Step("arcsin", rf"-1\le {b}-{linear}\le1"),
                Step("result", str(sp.latex(domain))),
            )
        else:
            root_radicand = "-x" if c == 0 else f"{c}-x"
            formula = rf"\arcsin({linear}-{b})+\sqrt{{{root_radicand}}}"
            domain = domain.intersect(sp.Interval(-sp.oo, c))
            steps = (
                Step("arcsin", rf"-1\le {linear}-{b}\le1"),
                Step("root", rf"x\le {c}"),
                Step("result", str(sp.latex(domain))),
            )
        return Task(
            f"Find the complete natural real domain of \\(f(x)={formula}\\).",
            steps,
            RealSetAnswer(domain),
            {"difficulty": self.level},
            encode(self.prefix, 1, params.seed),
            self.version,
        )


def generators() -> tuple[ArcsinAffineDomain, ...]:
    return (ArcsinAffineDomain(2), ArcsinAffineDomain(3))
