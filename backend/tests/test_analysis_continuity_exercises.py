"""Section 04 continuity, asymptote, and root-approximation contracts."""

import sympy as sp

from app.engine import practice
from app.engine.answers.computational import OrderedAnswer
from app.engine.topics import analysis_exercises


def test_section_04_types_follow_section_03_in_matrix_order() -> None:
    offered = analysis_exercises.offered("limits-and-continuity")
    assert [item["slug"] for item in offered] == [
        "limit-finite-point",
        "limit-infinity",
        "limit-standard",
        "limit-one-sided",
        "limit-parameters",
        "continuity-classification",
        "straight-line-asymptotes",
        "root-approximation",
    ]
    assert [item["levels"] for item in offered[-3:]] == [[1, 2, 3]] * 3


def test_section_04_levels_reuse_aligned_providers() -> None:
    expected = {
        "continuity-classification": {
            1: ("analysis1-limits-continuity-log-ratio-v1",),
            2: (
                "analysis1-limits-discontinuity-removable-v1",
                "analysis1-limits-discontinuity-arctan-v1",
            ),
            3: (
                "analysis1-limits-discontinuity-pole-and-hole-v1",
                "analysis1-limits-discontinuity-infinite-v1",
            ),
        },
        "straight-line-asymptotes": {
            1: ("analysis1-limits-horizontal-asymptote-v1",),
            2: ("analysis1-limits-rational-oblique-pole-v1",),
            3: (
                "analysis1-limits-asymptote-inverse-trig-v1",
                "analysis1-limits-radical-asymptote-v1",
            ),
        },
        "root-approximation": {
            1: ("analysis1-bisection-v1",),
            2: ("analysis1-limits-root-bracket-v1",),
            3: ("analysis1-limits-certified-cubic-v1",),
        },
    }
    assert {
        exercise: {
            level: analysis_exercises.versions("limits-and-continuity", exercise, level)
            for level in (1, 2, 3)
        }
        for exercise in expected
    } == expected


def test_root_bracket_provider_returns_a_strict_unique_certificate() -> None:
    generator = practice._registry().get("analysis1-limits-root-bracket-v1")
    for seed in range(50):
        params = generator.draw(seed)
        task = generator.build(params)
        assert isinstance(task.answer, OrderedAnswer)
        assert task.answer.labels == ("Left endpoint", "Right endpoint", "Derivative lower bound")
        left, right, derivative_bound = (component.expected for component in task.answer.components)
        assert right - left == sp.Rational(1, 2)
        assert derivative_bound == params.a

        def polynomial(
            x: sp.Expr, *, a: int = params.a, b: int = params.b, c: int = params.c
        ) -> sp.Expr:
            shifted = x - c
            return shifted**3 + a * shifted - b - sp.Rational(1, 3)

        assert polynomial(left) < 0 < polynomial(right)
        assert task.steps
        assert generator.solution_visual(params)["kind"] == "plot2d"


def test_root_bisection_solutions_show_each_midpoint_sign() -> None:
    registry = practice._registry()
    bisection = registry.get("analysis1-bisection-v1")
    for seed in range(50):
        task = bisection.build(bisection.draw(seed))
        solution = " ".join(step.latex for step in task.steps)
        assert "F(x)=e^x+x^2-" in solution
        assert r"m_{1}=" in solution
        assert r"F(m_{1})" in solution
        assert r"m_{6}=" in solution
        assert (r"F(m_{1})<0" in solution) or (r"F(m_{1})>0" in solution)

    certified = registry.get("analysis1-limits-certified-cubic-v1")
    for seed in range(50):
        task = certified.build(certified.draw(seed))
        midpoint_steps = [step.latex for step in task.steps if r"g(t_{" in step.latex]
        assert midpoint_steps
        for index, step in enumerate(midpoint_steps, start=1):
            assert rf"t_{{{index}}}=" in step
            assert rf"g(t_{{{index}}})=" in step
            assert any(sign in step for sign in ("<0", ">0", "=0"))

    exact_root = certified.build(certified.draw(40))
    solution = " ".join(step.latex for step in exact_root.steps)
    assert r"g(t_{2})=0" in solution
    assert r"|x_*-3|=0" in solution


def test_radical_asymptote_solution_evaluates_both_infinite_limits() -> None:
    generator = practice._registry().get("analysis1-limits-radical-asymptote-v1")
    params = generator.draw(0)
    task = generator.build(params)
    solution = " ".join(step.latex for step in task.steps)

    assert r"x\to-\infty" in solution
    assert r"x\to+\infty" in solution
    assert rf"f(x)={params.c}+{params.a}" in solution
    assert rf"\lim_{{x\to-\infty}}\frac{{x-{params.b}}}" in solution
    assert rf"\lim_{{x\to+\infty}}\frac{{x-{params.b}}}" in solution
    assert sp.latex(params.c - params.a) in solution
    assert sp.latex(params.c + params.a) in solution
