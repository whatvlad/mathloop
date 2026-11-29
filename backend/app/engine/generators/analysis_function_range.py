"""Standalone, reproducible function-range exercises."""

from dataclasses import dataclass
from typing import Literal

import sympy as sp
from pydantic import Field

from app.engine.answers.computational import RealSetAnswer
from app.engine.codes import encode
from app.engine.models import Drawn, Step, Task
from app.engine.prng import DeterministicRNG
from app.math_input.contracts import InputContract


class RangeParams(Drawn):
    shift: int = Field(ge=-3, le=3)
    size: int = Field(ge=2, le=4)
    variant: int = Field(ge=0, le=3)


@dataclass(frozen=True)
class RangeGenerator:
    level: Literal[1, 2, 3]
    code_version = 1
    params = RangeParams
    answer = RealSetAnswer
    requires: tuple[str, ...] = ()
    step_text = {"method": "Find the values reached by the function.", "result": "Write the range."}

    @property
    def version(self) -> str:
        return f"analysis-function-range-{self.level}-v1"

    @property
    def family(self) -> str:
        return self.version.removesuffix("-v1")

    @property
    def prefix(self) -> str:
        return {1: "ANRGB", 2: "ANRGM", 3: "ANRGA"}[self.level]

    def draw(self, seed: int) -> RangeParams:
        rng = DeterministicRNG(seed)
        return RangeParams(
            seed=seed,
            shift=rng.randbelow(7) - 3,
            size=rng.randbelow(3) + 2,
            variant=rng.randbelow(4),
        )

    def input_contract(self, params: RangeParams) -> InputContract:
        return InputContract("real_set")

    def build(self, p: RangeParams) -> Task:
        k, n, h = p.shift, p.size, p.variant
        if self.level == 1:
            formula = rf"f(x)=(x-{h})^2+({k}),\quad x\in\mathbb{{R}}"
            answer = sp.Interval(k, sp.oo)
        elif self.level == 2:
            formula = rf"f(x)=(x-{h})^2+({k}),\quad x\in({h - n},{h + 1}]"
            answer = sp.Interval.Ropen(k, k + n * n)
        else:
            formula = (
                rf"f(x)=\begin{{cases}}x-{h}+({k + n}),&{h - n}\le x<{h},\\"
                rf"(x-{h + 1})^2+({k + n + 1}),&{h}<x\le {h + 2}.\end{{cases}}"
            )
            answer = sp.Union(sp.Interval.Ropen(k, k + n), sp.Interval(k + n + 1, k + n + 2))
        return Task(
            f"Find the complete range of \\({formula}\\).",
            (Step("method", r"y=f(x)"), Step("result", str(sp.latex(answer)))),
            RealSetAnswer(answer),
            {"difficulty": self.level},
            encode(self.prefix, 1, p.seed),
            self.version,
        )


def generators() -> tuple[RangeGenerator, ...]:
    return (RangeGenerator(1), RangeGenerator(2), RangeGenerator(3))
