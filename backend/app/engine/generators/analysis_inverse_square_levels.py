"""Frozen inverse-trigonometric square-domain levels."""

from dataclasses import dataclass
from typing import Literal

import sympy as sp

from app.engine.answers.computational import RealSetAnswer
from app.engine.codes import encode
from app.engine.generators._elementary_common import ElementaryParams
from app.engine.models import Step, Task
from app.engine.prng import DeterministicRNG
from app.math_input.contracts import InputContract


@dataclass(frozen=True)
class InverseSquareDomain:
    inverse: Literal["arcsin", "arccos"]
    level: Literal[1, 3]
    code_version = 1
    params = ElementaryParams
    answer = RealSetAnswer
    requires: tuple[str, ...] = ()
    step_text = {
        "inverse": "Require the inverse-trigonometric input to lie between -1 and 1.",
        "root": "Intersect with the real square-root condition.",
        "result": "Write the complete domain.",
    }

    @property
    def version(self) -> str:
        return f"analysis-{self.inverse}-square-{'basic' if self.level == 1 else 'advanced'}-v1"

    @property
    def family(self) -> str:
        return self.version.removesuffix("-v1")

    @property
    def prefix(self) -> str:
        return {
            ("arcsin", 1): "ANISB",
            ("arcsin", 3): "ANISA",
            ("arccos", 1): "ANICB",
            ("arccos", 3): "ANICA",
        }[(self.inverse, self.level)]

    def draw(self, seed: int) -> ElementaryParams:
        rng = DeterministicRNG(seed)
        return ElementaryParams(
            seed=seed,
            a=1 + rng.randbelow(4),
            b=1 + rng.randbelow(4),
            c=1 + rng.randbelow(4),
            variant=rng.randbelow(6),
        )

    def input_contract(self, params: ElementaryParams) -> InputContract:
        return InputContract("real_set")

    def build(self, params: ElementaryParams) -> Task:
        a = params.a
        steps: tuple[Step, ...]
        if self.level == 1:
            formula = rf"\{self.inverse}\left((x-{a})^2\right)"
            domain = sp.Interval(a - 1, a + 1)
            steps = (Step("inverse", rf"(x-{a})^2\le 1"), Step("result", str(sp.latex(domain))))
        elif self.inverse == "arcsin":
            formula = rf"\arcsin(x^2-{a})+\sqrt{{-x}}"
            domain = sp.Interval(-sp.sqrt(a + 1), -sp.sqrt(a - 1))
            steps = (
                Step("inverse", rf"{a - 1}\le x^2\le {a + 1}"),
                Step("root", r"x\le0"),
                Step("result", str(sp.latex(domain))),
            )
        else:
            q = sp.Rational(params.variant + 1, 8)
            radius = sp.sqrt(1 - q)
            formula = rf"\arccos\left((x-{a})^2+{sp.latex(q)}\right)+\sqrt{{{a}-x}}"
            domain = sp.Interval(a - radius, a)
            steps = (
                Step("inverse", rf"(x-{a})^2\le {sp.latex(1 - q)}"),
                Step("root", rf"x\le {a}"),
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


def generators() -> tuple[InverseSquareDomain, ...]:
    return tuple(
        InverseSquareDomain(name, level) for name in ("arcsin", "arccos") for level in (1, 3)
    )
