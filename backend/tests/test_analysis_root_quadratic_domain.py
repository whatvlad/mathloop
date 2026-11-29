"""Domains with roots and quadratic denominator exclusions."""

import itertools

import sympy as sp

from app.engine import practice
from app.engine.analysis_domain_solution import explain_root_quadratic
from app.engine.generators.analysis_root_quadratic_domain import (
    RootQuadraticDomain,
    RootQuadraticParams,
)
from app.engine.rendering import render
from app.math_input import parse_answer_input
from app.visuals import spec


def test_root_quadratic_domains_match_independent_conditions():
    x = sp.Symbol("x", real=True)
    for a, b in itertools.product(range(1, 5), repeat=2):
        p = RootQuadraticParams(seed=0, a=a, b=b)
        for level in (2, 3):
            task = RootQuadraticDomain(level).build(p)
            root_set = (
                sp.Interval(-sp.oo, a)
                if level == 2
                else sp.solve_univariate_inequality((x - a) / (x + b) >= 0, x, relational=False)
            )
            expected = root_set - sp.FiniteSet(-b, b)
            assert task.answer.expected == expected
            graph = explain_root_quadratic(p, level == 3)[-1]["visual"]
            assert all(not pt["included"] for pt in graph["points"] if pt["x"] in (-b, b))
            for n in range(-12, 13):
                value = sp.Rational(n, 2)
                admissible = (
                    value <= a if level == 2 else value != -b and (value - a) / (value + b) >= 0
                ) and value not in (-b, b)
                assert bool(task.answer.expected.contains(value)) == admissible


def test_root_quadratic_endpoint_cases_are_checked():
    for level, a, b, text in [
        (2, 2, 3, "(-inf,-3) U (-3,2]"),
        (2, 2, 2, "(-inf,-2) U (-2,2)"),
        (2, 3, 2, "(-inf,-2) U (-2,2) U (2,3]"),
        (3, 3, 2, "(-inf,-2) U [3,inf)"),
        (3, 2, 2, "(-inf,-2) U (2,inf)"),
        (3, 2, 3, "(-inf,-3) U [2,3) U (3,inf)"),
    ]:
        task = RootQuadraticDomain(level).build(RootQuadraticParams(seed=0, a=a, b=b))
        assert (
            task.answer.check(parse_answer_input(text, "real_set", contract=task.answer.contract))
            == "correct"
        )


def test_root_quadratic_replays_and_reveals():
    for version in ("analysis-root-quadratic-middle-v1", "analysis-root-quadratic-advanced-v1"):
        g = practice._registry().get(version)
        for seed in (0, 1, 2):
            task = g.build(g.draw(seed))
            issued = render(task, practice._registry())
            assert practice.replay(issued.record) == task
            assert (
                spec.solution_payload(issued.steps, issued.record)["steps"][-1]["visual"]["layout"]
                == "number-line"
            )
