"""Basic trigonometric equations with exact periodic solution sets."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import sympy as sp
from pydantic import Field

from app.engine.answers.computational import PeriodicSetAnswer
from app.engine.codes import encode
from app.engine.models import Answer, Drawn, Step, Task, TaskGenerator
from app.engine.prng import DeterministicRNG
from app.math_input.contracts import InputContract

PI = sp.pi
TARGETS = (
    sp.Rational(1, 2),
    sp.Rational(-1, 2),
    sp.sqrt(2) / 2,
    -sp.sqrt(2) / 2,
    sp.sqrt(3) / 2,
    -sp.sqrt(3) / 2,
)
VERSION = "analysis-trig-equations-basic-v1"
MIDDLE_VERSION = "elementary-trig-equation-sine-sum-v1"
ADVANCED_VERSION = "elementary-trig-equation-cos-mixed-v1"


class TrigEquationParams(Drawn):
    a: int = Field(ge=1, le=4)
    b: int = Field(ge=1, le=4)
    variant: int = Field(ge=0, le=11)


def target_value(variant: int) -> tuple[Any, sp.Expr]:
    if not 0 <= variant < 12:
        raise ValueError("Unknown trigonometric equation variant")
    function = sp.sin if variant < 6 else sp.cos
    return function, TARGETS[variant % 6]


def equation_data(
    params: TrigEquationParams,
) -> tuple[str, sp.Expr, sp.Expr, sp.Expr, sp.Expr, sp.Expr, sp.FiniteSet]:
    function, target = target_value(params.variant)
    name = "sin" if function == sp.sin else "cos"
    phase = sp.Rational(params.a, 6) * PI
    alpha = sp.asin(target) if name == "sin" else sp.acos(target)
    partner = PI - alpha if name == "sin" else -alpha
    period = 2 * PI / params.b
    roots = sp.FiniteSet(
        *(sp.simplify(sp.Mod((angle - phase) / params.b, period)) for angle in (alpha, partner))
    )
    return name, target, phase, alpha, sp.simplify(partner), period, roots


@dataclass(frozen=True, slots=True)
class TrigonometricEquation:
    code_version = 1
    params = TrigEquationParams
    requires: tuple[str, ...] = ()
    difficulty = 1
    family = "analysis-trigonometric-equations-basic"

    @property
    def version(self) -> str:
        return VERSION

    @property
    def prefix(self) -> str:
        return "EFDE"

    @property
    def answer(self) -> type[Answer]:
        return PeriodicSetAnswer

    @property
    def step_text(self) -> dict[str, str]:
        return {
            "method": "Use one period and the principal inverse-trigonometric value.",
            "calculation": "Solve the two branches, then return to x.",
            "result": "Give the period and both base solutions.",
        }

    def draw(self, seed: int) -> TrigEquationParams:
        rng = DeterministicRNG(seed)
        return TrigEquationParams(
            seed=seed,
            a=1 + rng.randbelow(4),
            b=1 + rng.randbelow(4),
            variant=rng.randbelow(12),
        )

    def input_contract(self, params: TrigEquationParams) -> InputContract:
        _, _, _, _, _, period, roots = equation_data(params)
        return PeriodicSetAnswer(period, roots).contract

    def build(self, params: TrigEquationParams) -> Task:
        name, target, phase, alpha, partner, period, roots = equation_data(params)
        function_latex = rf"\{name}"
        coefficient = "" if params.b == 1 else str(params.b)
        argument = rf"{coefficient}x+{sp.latex(phase)}"
        statement = (
            rf"Find all real solutions of \({function_latex}\left({argument}\right)="
            rf"{sp.latex(target)}\). Give the period \(T\) and the base set "
            rf"\(B\subset[0,T)\)."
        )
        answer = PeriodicSetAnswer(period, roots)
        steps = (
            Step("method", rf"u={argument},\quad T={sp.latex(period)}"),
            Step(
                "calculation",
                rf"\alpha={sp.latex(alpha)},\quad "
                rf"u\equiv\alpha\text{{ or }}{sp.latex(partner)}\pmod{{2\pi}}",
            ),
            Step("result", answer.latex()),
        )
        return Task(
            statement,
            steps,
            answer,
            {"difficulty": 1, "exercise_type": "trig-equations-basic"},
            encode(self.prefix, self.code_version, params.seed),
            self.version,
        )


def generators() -> tuple[TaskGenerator[Any], ...]:
    return (TrigonometricEquation(),)
