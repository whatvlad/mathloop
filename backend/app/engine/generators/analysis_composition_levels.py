"""The separately scoped Advanced function-composition provider."""

from dataclasses import dataclass
from typing import Any

from app.engine.answers.computational import OrderedAnswer
from app.engine.codes import encode
from app.engine.generators._elementary_common import ElementaryParams
from app.engine.generators.elementary import build_form, describe
from app.engine.models import Answer, Task, TaskGenerator
from app.engine.prng import DeterministicRNG
from app.math_input.contracts import InputContract


@dataclass(frozen=True)
class ThreeFunctionComposition:
    code_version = 1
    params = ElementaryParams
    requires: tuple[str, ...] = ()
    difficulty = 4
    template = "composition-three-function"

    @property
    def version(self) -> str:
        return "elementary-composition-three-function-v1"

    @property
    def prefix(self) -> str:
        return "EFDD"

    @property
    def family(self) -> str:
        return "elementary-composition-three-function"

    @property
    def answer(self) -> type[Answer]:
        return OrderedAnswer

    @property
    def step_text(self) -> dict[str, str]:
        return {
            "method": "Apply the stated definition and retain every domain restriction.",
            "calculation": "Substitute the sampled parameters and compute exactly.",
            "result": "Read off the complete requested result.",
        }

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
        return describe(self.template)

    def build(self, params: ElementaryParams) -> Task:
        built = build_form(self.template, params.a, params.b, params.c, params.variant)
        return Task(
            built.statement,
            built.steps,
            built.answer,
            {"difficulty": self.difficulty, "template": self.template},
            encode(self.prefix, self.code_version, params.seed),
            self.version,
        )


def generators() -> tuple[TaskGenerator[Any], ...]:
    return (ThreeFunctionComposition(),)
