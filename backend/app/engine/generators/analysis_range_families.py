"""Additional standalone ranges using absolute value and composition."""

from dataclasses import dataclass
from typing import Literal

import sympy as sp

from app.engine.answers.computational import RealSetAnswer
from app.engine.codes import encode
from app.engine.generators.analysis_function_range import RangeParams
from app.engine.models import Step, Task
from app.math_input.contracts import InputContract


@dataclass(frozen=True)
class AbsoluteRangeGenerator:
    level: Literal[1, 2, 3]
    code_version = 1
    params = RangeParams
    answer = RealSetAnswer
    requires: tuple[str, ...] = ()
    step_text = {
        "method": "Use the absolute-value form to find the smallest attained output.",
        "result": "Write the range.",
    }

    @property
    def version(self) -> str:
        return f"analysis-absolute-range-{self.level}-v1"

    @property
    def family(self) -> str:
        return f"analysis-absolute-range-{self.level}"

    @property
    def prefix(self) -> str:
        return {1: "ANRAB", 2: "ANRAM", 3: "ANRAA"}[self.level]

    def draw(self, seed: int) -> RangeParams:
        from app.engine.generators.analysis_function_range import RangeGenerator

        return RangeGenerator(1).draw(seed)

    def input_contract(self, params: RangeParams) -> InputContract:
        return InputContract("real_set")

    def build(self, p: RangeParams) -> Task:
        k, n, h = p.shift, p.size, p.variant
        if self.level == 1:
            formula = rf"f(x)=|x-{h}|+({k}),\quad x\in\mathbb{{R}}"
            answer = sp.Interval(k, sp.oo)
        elif self.level == 2:
            formula = rf"f(x)=|x-{h}|+({k}),\quad x\in[{h - n},{h + 1}]"
            answer = sp.Interval(k, k + n)
        else:
            formula = rf"f(x)=|x-{h}|+({k}),\quad x\in[{h - n},{h})\cup({h},{h + n}]"
            answer = sp.Interval.Lopen(k, k + n)
        return Task(
            f"Find the complete range of \\({formula}\\).",
            (Step("method", r"u=|x-h|"), Step("result", str(sp.latex(answer)))),
            RealSetAnswer(answer),
            {"difficulty": self.level},
            encode(self.prefix, 1, p.seed),
            self.version,
        )


@dataclass(frozen=True)
class ComposedRangeGenerator:
    level: Literal[1, 2, 3]
    code_version = 1
    params = RangeParams
    answer = RealSetAnswer
    requires: tuple[str, ...] = ()
    step_text = {
        "method": "Track the inner function's output, then apply the outer function.",
        "result": "Write the range.",
    }

    @property
    def version(self) -> str:
        return f"analysis-composed-range-{self.level}-v1"

    @property
    def family(self) -> str:
        return f"analysis-composed-range-{self.level}"

    @property
    def prefix(self) -> str:
        return {1: "ANRCB", 2: "ANRCM", 3: "ANRCA"}[self.level]

    def draw(self, seed: int) -> RangeParams:
        from app.engine.generators.analysis_function_range import RangeGenerator

        return RangeGenerator(1).draw(seed)

    def input_contract(self, params: RangeParams) -> InputContract:
        return InputContract("real_set")

    def build(self, p: RangeParams) -> Task:
        k, n, h = p.shift, p.size, p.variant
        if self.level == 1:
            formula = rf"f(x)=({h}+|x|)^2+({k}),\quad x\in\mathbb{{R}}"
            answer = sp.Interval(k + h * h, sp.oo)
        elif self.level == 2:
            radicand = k + n * n
            formula = rf"f(x)=\sqrt{{({h}+|x|)^2+{radicand}}},\quad x\in\mathbb{{R}}"
            answer = sp.Interval(sp.sqrt(radicand + h * h), sp.oo)
        else:
            radicand = k + n * n
            formula = rf"f(x)=\sqrt{{({h}+|x|)^2+{radicand}}},\quad x\in[-{n},{n}]"
            answer = sp.Interval(sp.sqrt(radicand + h * h), sp.sqrt(radicand + (h + n) ** 2))
        return Task(
            f"Find the complete range of \\({formula}\\).",
            (Step("method", r"g(x)=|x|,\quad f=F\circ g"), Step("result", str(sp.latex(answer)))),
            RealSetAnswer(answer),
            {"difficulty": self.level},
            encode(self.prefix, 1, p.seed),
            self.version,
        )


def generators() -> tuple[AbsoluteRangeGenerator | ComposedRangeGenerator, ...]:
    return tuple(AbsoluteRangeGenerator(i) for i in (1, 2, 3)) + tuple(
        ComposedRangeGenerator(i) for i in (1, 2, 3)
    )
