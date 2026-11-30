"""Exact Basic trigonometric equations and private graph-first reveals."""

import itertools

import pytest
import sympy as sp

from app.engine import practice as engine
from app.engine.analysis_trig_equation_solution import (
    VERSION,
    explain,
    prompt_visual,
    trig_equation_steps,
)
from app.engine.generators.analysis_trig_equation_levels import (
    ADVANCED_VERSION,
    MIDDLE_VERSION,
    TrigEquationParams,
    TrigonometricEquation,
    target_value,
)
from app.engine.rendering import render
from app.math_input import parse_answer_input
from app.visuals import spec
from app.visuals.plot2d import validate_plot


def params(a: int, b: int, variant: int) -> TrigEquationParams:
    return TrigEquationParams(seed=0, a=a, b=b, variant=variant)


@pytest.mark.parametrize(
    ("chosen", "period", "base"),
    [
        (params(1, 2, 0), sp.pi, sp.FiniteSet(0, sp.pi / 3)),
        (params(2, 1, 7), 2 * sp.pi, sp.FiniteSet(sp.pi / 3, sp.pi)),
    ],
)
def test_basic_answers_cover_boundary_and_wrap_cases(chosen, period, base):
    generator = TrigonometricEquation()
    task = generator.build(chosen)
    assert isinstance(task.answer, engine._registry().get(VERSION).answer)
    assert task.answer.period == period
    assert task.answer.base == base
    assert "[0,T)" in task.statement
    assert "where T=" not in task.statement
    assert "find all real solutions" in task.statement.lower()
    assert any(operator in task.statement for operator in (r"\sin", r"\cos"))


def test_all_parameters_give_the_two_exact_roots_in_one_period():
    x = sp.Symbol("x", real=True)
    generator = TrigonometricEquation()
    for a, b, variant in itertools.product(range(1, 5), range(1, 5), range(12)):
        chosen = params(a, b, variant)
        task = generator.build(chosen)
        answer = task.answer
        assert len(answer.base) == 2
        assert answer.base - sp.Interval.Ropen(0, answer.period) == sp.S.EmptySet
        function, target = target_value(variant)
        expression = function(b * x + a * sp.pi / 6) - target
        principal = sp.asin(target) if variant < 6 else sp.acos(target)
        partner = sp.pi - principal if variant < 6 else -principal
        period = 2 * sp.pi / b
        expected = sp.FiniteSet(
            *(
                sp.simplify(sp.Mod((angle - a * sp.pi / 6) / b, period))
                for angle in (principal, partner)
            )
        )
        assert answer.base == expected
        for root in answer.base:
            assert sp.trigsimp(expression.subs(x, root)) == 0
            assert sp.trigsimp(expression.subs(x, root + answer.period)) == 0
        for step in explain(chosen):
            if "visual" in step:
                validate_plot(step["visual"])


def test_checker_accepts_equivalent_base_sets_and_rejects_wrong_period_or_roots():
    task = TrigonometricEquation().build(params(1, 2, 0))
    contract = task.answer.contract
    correct = parse_answer_input("(pi; {pi/3, 0})", "tuple", contract=contract)
    wrong_period = parse_answer_input("(2*pi; {pi/3, 0})", "tuple", contract=contract)
    missing_root = parse_answer_input("(pi; {0})", "tuple", contract=contract)
    assert task.answer.check(correct) == "correct"
    assert task.answer.check(wrong_period) == "incorrect"
    assert task.answer.check(missing_root) == "incorrect"


def test_staged_solution_uses_rules_and_reveals_roots_only_after_derivation():
    chosen = params(1, 2, 0)
    steps = explain(chosen)
    assert len(steps) == 6
    assert steps[0]["say"].startswith("Set u")
    assert steps[1]["rules"]
    assert "principal" in steps[1]["say"].lower()
    assert steps[2]["say"].startswith("Write")
    assert steps[3]["say"].startswith("Return")
    assert r"\frac" not in steps[3]["say"]
    assert "π/6" in steps[3]["say"]
    assert steps[4]["say"].startswith("Reduce")
    assert steps[5]["say"].startswith("The complete solution")
    assert steps[1]["visual"]["kind"] == "plot2d"
    assert steps[4]["visual"]["kind"] == "plot2d"
    assert not steps[2].get("visual") and not steps[3].get("visual")


def test_inverse_notation_and_unit_frequency_stay_student_readable():
    sine_steps = explain(params(1, 2, 0))
    assert r"\sin" in sine_steps[0]["latex"]
    assert r"\arcsin" in sine_steps[1]["latex"]
    assert "arcsine" not in sine_steps[1]["latex"]

    cosine_steps = explain(params(1, 1, 7))
    assert r"\cos" in cosine_steps[0]["latex"]
    assert "1x" not in cosine_steps[0]["say"]
    assert r"\frac{2\pi}{1}" not in cosine_steps[3]["latex"]
    assert "period in x is 2π" in cosine_steps[3]["say"]
    assert r"\frac" not in cosine_steps[3]["say"]


def test_prompt_graph_has_given_curve_and_level_but_no_derived_roots():
    generator = TrigonometricEquation()
    task = generator.build(generator.draw(0))
    record = {"generator_version": VERSION, "code": task.code}
    visual = validate_plot(prompt_visual(record))
    assert visual["xLabel"] == "x/pi"
    assert visual["yLabel"] == "y"
    assert visual["paths"][0]["label"] in {"Given sin function", "Given cos function"}
    assert visual["paths"][1]["label"] == "Target level"
    assert not visual["points"]
    solution = explain(params(1, 2, 0))
    root_graph = validate_plot(solution[1]["visual"])
    assert len(root_graph["points"]) == 2
    final_graph = validate_plot(solution[4]["visual"])
    assert len(final_graph["points"]) == 2
    assert final_graph["xLabel"] == "x/pi"
    assert all(point["label"].startswith("x/pi = ") for point in final_graph["points"])


def test_reveal_replays_the_record_and_rejects_a_different_version(monkeypatch):
    generator = TrigonometricEquation()
    chosen = generator.draw(5)
    task = generator.build(chosen)
    issued = render(task, engine._registry())
    original_steps = issued.steps
    revealed = trig_equation_steps(issued.record)
    assert revealed == explain(chosen)
    assert task == engine.replay(issued.record)
    assert issued.steps == original_steps
    assert spec.solution_payload(issued.steps, issued.record)["steps"] == revealed

    other = engine._registry().get("elementary-trig-linearization-square-v1")
    wrong_code = other.build(other.draw(0)).code
    with pytest.raises(ValueError):
        trig_equation_steps({"generator_version": VERSION, "code": wrong_code})


def test_bad_solution_record_is_rejected():
    with pytest.raises(ValueError):
        trig_equation_steps({"generator_version": VERSION, "code": "bad"})
    with pytest.raises(ValueError):
        trig_equation_steps(
            {"generator_version": VERSION, "code": "EFDE-1-0000000000000000-00", "extra": 1}
        )


@pytest.mark.parametrize(
    ("version", "identity"),
    [
        (MIDDLE_VERSION, r"\sin u(1+2\cos u)"),
        (ADVANCED_VERSION, r"\cos A=\cos B"),
    ],
)
def test_middle_and_advanced_frozen_families_have_staged_solutions_and_prompt_graphs(
    version, identity
):
    generator = engine._registry().get(version)
    task = generator.build(generator.draw(123))
    issued = render(task, engine._registry())
    record = issued.record
    steps = trig_equation_steps(record)

    assert steps is not None
    assert len(steps) >= 5
    assert any(identity in step["latex"] for step in steps)
    given = validate_plot(prompt_visual(record))
    assert given["xLabel"] == "x/pi"
    assert not given["points"]
    assert len(given["paths"]) == 2
    assert all(
        given["y"][0] <= y <= given["y"][1] for path in given["paths"] for _, y in path["points"]
    )
    revealed = [validate_plot(step["visual"]) for step in steps if "visual" in step]
    assert revealed
    assert any(graph["points"] for graph in revealed)
    assert all(
        graph["y"][0] <= y <= graph["y"][1]
        for graph in revealed
        for path in graph["paths"]
        for _, y in path["points"]
    )
