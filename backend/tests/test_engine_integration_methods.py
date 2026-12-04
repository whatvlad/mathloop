"""Indefinite-integration method families for Analysis section 07 (#331)."""

import json
import os
import re
from collections.abc import Callable
from pathlib import Path

import pytest
import sympy as sp
from seed_sweep import sweep

from app.engine import practice
from app.engine.answers.antiderivative import AntiderivativeAnswer
from app.engine.blocks.analysis_one import X
from app.engine.generators import _integration_methods as methods
from app.engine.generators._elementary_common import Built
from app.engine.generators.analysis_limits import build_form
from app.engine.generators.catalogue import registry
from app.engine.rendering import statement_latex
from app.engine.topics import analysis_exercises
from app.engine.topics.analysis_exercises import EXERCISES
from app.math_input import parse_answer_input

TOPIC = "basic-integrals"
TYPES = {
    "table-antiderivative": (
        methods.table_linearity_basic,
        methods.table_expand_root,
        methods.table_hidden_trigonometric,
    ),
    "integral-substitution": (
        methods.substitution_visible_inner,
        methods.substitution_root_arctangent,
        methods.substitution_two_stage,
    ),
    "integral-by-parts": (
        methods.parts_linear_exponential,
        methods.parts_returning_integral,
        methods.parts_after_root_substitution,
    ),
    "rational-function-integral": (
        methods.rational_linear_factors,
        methods.rational_division_partial_fractions,
        methods.rational_repeated_and_quadratic,
    ),
    "trigonometric-integral": (
        methods.trigonometric_tangent_square,
        methods.trigonometric_power_reduction,
        methods.trigonometric_half_angle_substitution,
    ),
    "integration-method-choice": (
        methods.choose_substitution_or_parts,
        methods.choose_substitution_then_parts,
        methods.combine_root_arctangent,
    ),
}
FAMILIES = [
    (exercise, level, function)
    for exercise, functions in TYPES.items()
    for level, function in enumerate(functions, start=1)
]
ALL_PARAMETERS = [(a, b, c) for a in range(1, 6) for b in range(1, 6) for c in range(1, 6)]


def version(function: Callable[..., Built]) -> str:
    return "analysis1-integrals-" + function.__name__.replace("_", "-") + "-v1"


def samples(domain: sp.Set) -> tuple[sp.Expr, ...]:
    """Three exact interior points of the stated open interval."""
    low, high = domain.inf, domain.sup
    if low == -sp.oo and high == sp.oo:
        return (sp.Rational(-7, 5), sp.Rational(1, 3), sp.Rational(9, 4))
    if high == sp.oo:
        return (low + sp.Rational(1, 7), low + sp.Rational(3, 2), low + 4)
    width = high - low
    return tuple(
        low + width * fraction
        for fraction in (sp.Rational(1, 9), sp.Rational(1, 2), sp.Rational(7, 9))
    )


def residual(answer: AntiderivativeAnswer) -> sp.Expr:
    return sp.diff(answer.primitive, X) - answer.integrand


@pytest.mark.parametrize(("exercise", "level", "function"), FAMILIES)
def test_primitive_differentiates_back_to_the_integrand_for_every_parameter(
    exercise: str, level: int, function: Callable[..., Built]
) -> None:
    for parameters in ALL_PARAMETERS:
        answer = function(*parameters).answer
        assert isinstance(answer, AntiderivativeAnswer)
        assert isinstance(answer.domain, sp.Interval) and answer.domain.left_open
        assert answer.domain.right_open
        difference = residual(answer)
        for point in samples(answer.domain):
            value = difference.subs(X, point).evalf(30)
            assert abs(value) < sp.Float("1e-20"), (function.__name__, parameters, point)
            assert answer.integrand.subs(X, point).evalf(30).is_real, (
                function.__name__,
                parameters,
            )


@pytest.mark.parametrize(("exercise", "level", "function"), FAMILIES)
def test_registered_primitive_is_exact_across_seeds(
    exercise: str, level: int, function: Callable[..., Built]
) -> None:
    generator = registry().get(version(function))
    checked: set[tuple[int, int, int]] = set()
    for seed in sweep(50):
        params = generator.draw(seed)
        key = (params.a, params.b, params.c)
        task = generator.build(params)
        assert task.generator_version == version(function)
        assert task.metadata["difficulty"] == level
        assert generator.difficulty == level
        assert generator.topic == TOPIC
        if key in checked:
            continue
        checked.add(key)
        answer = build_form(function, *key).answer
        difference = sp.simplify(sp.expand_trig(residual(answer)))
        if difference != 0:
            difference = sp.simplify(sp.trigsimp(sp.together(difference)))
        if difference != 0 and answer.domain == sp.Interval.open(-sp.pi, sp.pi):
            # x = 2 arctan t is a bijection from the reals onto (-pi, pi).
            t = sp.Symbol("t", real=True)
            difference = sp.simplify(sp.expand_trig(residual(answer).subs(X, 2 * sp.atan(t))))
        assert difference == 0, (function.__name__, key)


@pytest.mark.parametrize(("exercise", "level", "function"), FAMILIES)
def test_statement_and_solution_are_complete(
    exercise: str, level: int, function: Callable[..., Built]
) -> None:
    generator = registry().get(version(function))
    for parameters in ALL_PARAMETERS:
        built = function(*parameters)
        assert built.statement.startswith(r"\(") and built.statement.endswith(r"\)")
        assert r"\int" in built.statement and "x\\in" in built.statement
        assert "constant }C" in built.statement
        assert len(built.steps) >= 6
        assert built.steps[-1].text_key == "result"
        assert "+C" in built.steps[-1].latex
        assert any(step.text_key == "verify" for step in built.steps)
        assert all(step.latex.strip() for step in built.steps)
        assert all(step.text_key in generator.step_text for step in built.steps)
        text = built.statement + "".join(step.latex for step in built.steps)
        for defect in (r"\cdot\frac{1}{\cdot", "{}", "1\\int", "+-", "--", "None", "nan", "zoo"):
            if defect in {"nan", "zoo"}:
                assert re.search(r"(?<![A-Za-z])" + defect + r"(?![A-Za-z])", text) is None, (
                    function.__name__,
                    parameters,
                    defect,
                )
            else:
                assert defect not in text, (function.__name__, parameters, defect)
        assert text.count("{") == text.count("}"), (function.__name__, parameters)


def test_half_angle_pairs_give_exact_rational_scales() -> None:
    for p, q in methods.WEIERSTRASS_PAIRS:
        assert p > q > 0
        assert sp.sqrt(p * p - q * q).is_Integer
        assert sp.sqrt(sp.Rational(p + q, p - q)).is_Rational


def test_edge_parameters_keep_domains_and_constants_correct() -> None:
    # Equal parameters make the two linear factors or the two coefficients coincide.
    built = methods.rational_linear_factors(3, 3, 3)
    assert built.answer.domain == sp.Interval.open(3, sp.oo)
    assert built.answer.primitive == 3 * sp.log(X - 3) + 3 * sp.log(X + 3)
    # b = c removes the constant term after collecting the secant square.
    trig = methods.table_hidden_trigonometric(2, 4, 4)
    assert trig.answer.primitive == 3 * sp.tan(X)
    # The constant -b a^2 / 2 is absorbed into C and must not reach the primitive.
    choice = methods.choose_substitution_then_parts(3, 2, 1)
    assert choice.answer.primitive == (X**2 + 9) * sp.log(X**2 + 9) - X**2
    # Both branches of the method-choice family are reached.
    assert methods.choose_substitution_or_parts(2, 3, 1).answer.primitive == sp.exp(3 * X**2) / 3
    assert methods.choose_substitution_or_parts(2, 3, 2).answer.primitive == (
        sp.Rational(2, 3) * X * sp.exp(3 * X) - sp.Rational(2, 9) * sp.exp(3 * X)
    )
    # The tangent family's interval shrinks with the angular frequency.
    tangent = methods.trigonometric_tangent_square(1, 5, 1)
    assert tangent.answer.domain == sp.Interval.open(-sp.pi / 10, sp.pi / 10)


def answer_source(answer: AntiderivativeAnswer) -> str:
    text = str(answer.primitive).replace("**", "^").replace("log(", "ln(")
    return text + "+C"


def test_exercise_types_offer_all_three_levels_in_basic_integrals() -> None:
    assert list(EXERCISES[TOPIC]) == list(TYPES)
    for exercise, functions in TYPES.items():
        for level, function in enumerate(functions, start=1):
            assert analysis_exercises.versions(TOPIC, exercise, level) == (version(function),)
            assert analysis_exercises.home(version(function)) == (TOPIC, level)
    assert {entry["slug"]: entry["levels"] for entry in analysis_exercises.offered(TOPIC)} == {
        exercise: [1, 2, 3] for exercise in TYPES
    }
    # Topic 07 types are not offered by any other topic.
    for topic, exercises in EXERCISES.items():
        if topic != TOPIC:
            assert not set(TYPES) & set(exercises)


@pytest.mark.parametrize("exercise", list(TYPES))
def test_issuance_checks_answers_and_keeps_private_data_hidden(exercise: str) -> None:
    for level in (1, 2, 3):
        issued = practice.issue(TOPIC, level, 0, exercise_mode=exercise)
        assert issued.record["generator_version"] == version(TYPES[exercise][level - 1])
        assert set(issued.record) == {"generator_version", "code"}
        public = practice.problem_projection(issued.record)
        assert not {"answer", "expected", "parameters", "generator", "record", "primitive"} & set(
            public
        )
        task = practice.replay(issued.record)
        answer = task.answer
        assert isinstance(answer, AntiderivativeAnswer)
        assert practice.input_contract(issued.record) is None

        def verdict(source: str, record: dict[str, object] = issued.record) -> str:
            tree = parse_answer_input(
                source, practice.input_kind(record), practice.input_variables(record)
            )
            return practice.check(record, tree)

        source = answer_source(answer)
        assert verdict(source) == "correct", (exercise, level, source)
        assert verdict(source[: -len("+C")]) == "missing_constant", (exercise, level)
        assert verdict(source.replace("+C", "+x+C")) == "incorrect", (exercise, level)
        assert verdict("sqrt(-x)+C") in {"invalid", "incorrect"}, (exercise, level)
        # The revealed solution is public only after replay and contains no stored parameters.
        revealed = practice.public_replay(issued.record)
        assert revealed.record == issued.record
        assert revealed.answer_latex.endswith("+ C")
        assert len(revealed.steps) == len(task.steps)
        assert "seed" not in json.dumps(revealed.steps)


def test_every_statement_and_step_is_exported_for_katex() -> None:
    """Writes every rendered TeX field when MATHLOOP_TEX_DUMP names a file."""
    fields: list[str] = []
    for _, _, function in FAMILIES:
        for parameters in ALL_PARAMETERS:
            built = function(*parameters)
            fields.append(statement_latex(built.statement))
            fields.extend(step.latex for step in built.steps)
    assert all(field.strip() for field in fields)
    target = os.environ.get("MATHLOOP_TEX_DUMP")
    if target:
        Path(target).write_text(json.dumps(sorted(set(fields))), encoding="utf-8")
