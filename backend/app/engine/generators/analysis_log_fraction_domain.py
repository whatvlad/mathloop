"""Frozen logarithmic-fraction domain families for distinct methods."""

from dataclasses import dataclass
from typing import Literal

import sympy as sp
from pydantic import Field

from app.engine.answers.computational import RealSetAnswer
from app.engine.codes import encode
from app.engine.models import Drawn, Step, Task
from app.engine.prng import DeterministicRNG
from app.math_input.contracts import InputContract


class LogFractionParams(Drawn):
    a: int = Field(ge=1, le=4)
    b: int = Field(ge=1, le=4)
    d: int = Field(ge=1, le=4)


@dataclass(frozen=True)
class LogFractionDomain:
    level: Literal[1, 3]
    code_version = 1
    params = LogFractionParams
    answer = RealSetAnswer
    requires: tuple[str, ...] = ()
    step_text = {
        "log": "Require the logarithm argument to be positive.",
        "root": "Intersect with the real square-root condition.",
        "result": "Write the complete domain.",
    }

    @property
    def version(self) -> str:
        return f"analysis-log-fraction-{'basic' if self.level == 1 else 'advanced'}-v1"

    @property
    def family(self) -> str:
        return self.version.removesuffix("-v1")

    @property
    def prefix(self) -> str:
        return "ANLB" if self.level == 1 else "ANLA"

    def draw(self, seed: int) -> LogFractionParams:
        rng = DeterministicRNG(seed)
        return LogFractionParams(
            seed=seed, a=1 + rng.randbelow(4), b=1 + rng.randbelow(4), d=1 + rng.randbelow(4)
        )

    def input_contract(self, params: LogFractionParams) -> InputContract:
        return InputContract("real_set")

    def build(self, params: LogFractionParams) -> Task:
        a, b, c = params.a, params.b, params.a + params.d
        steps: tuple[Step, ...]
        if self.level == 1:
            formula = rf"\log\left(\frac{{1}}{{x-{a}}}\right)"
            domain = sp.Interval.open(a, sp.oo)
            steps = (Step("log", rf"x-{a}>0"), Step("result", str(sp.latex(domain))))
        else:
            formula = rf"\log\left(\frac{{x-{a}}}{{x+{b}}}\right)+\sqrt{{{c}-x}}"
            domain = sp.Union(sp.Interval.open(-sp.oo, -b), sp.Interval.Lopen(a, c))
            steps = (
                Step("log", rf"x<-{b}\ \text{{or}}\ x>{a}"),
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


def generators() -> tuple[LogFractionDomain, ...]:
    return (LogFractionDomain(1), LogFractionDomain(3))
