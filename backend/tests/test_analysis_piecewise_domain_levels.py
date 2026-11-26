"""Piecewise levels combine branch domains and preserve holes."""

import itertools

import sympy as sp

from app.engine import practice
from app.engine.analysis_domain_solution import explain_piecewise_level
from app.engine.generators.analysis_piecewise_domain_levels import (
    PiecewiseLevel,
    PiecewiseLevelParams,
)
from app.engine.rendering import render
from app.math_input import parse_answer_input
from app.visuals import spec


def test_piecewise_levels_all_bounded_combinations():
    for a, b in itertools.product(range(-3, 4), range(1, 5)):
        p = PiecewiseLevelParams(seed=0, a=a, b=b)
        start = min(a, 0)
        for level in (1, 2):
            task = PiecewiseLevel(level).build(p)
            expected = sp.Interval(start, sp.oo)
            if level == 2:
                expected = expected - sp.FiniteSet(b)
            assert task.answer.expected == expected
            graph = explain_piecewise_level(p, level == 2)[-1]["visual"]
            assert graph["points"][0]["x"] == start and graph["points"][0]["included"]
            if level == 2:
                assert graph["points"][1]["x"] == b and not graph["points"][1]["included"]
            for n in range(-9, 11):
                x = sp.Rational(n, 2)
                branch_allowed = (x < 0 and x >= a) or (x >= 0 and (level == 1 or x != b))
                assert bool(task.answer.expected.contains(x)) == branch_allowed
            correct = f"[{start},inf)" if level == 1 else f"[{start},{b}) U ({b},inf)"
            assert (
                task.answer.check(
                    parse_answer_input(correct, "real_set", contract=task.answer.contract)
                )
                == "correct"
            )


def test_piecewise_levels_replay_and_reveal():
    for version in ("analysis-piecewise-domain-basic-v1", "analysis-piecewise-domain-middle-v1"):
        g = practice._registry().get(version)
        for seed in (0, 1, 2):
            task = g.build(g.draw(seed))
            issued = render(task, practice._registry())
            assert practice.replay(issued.record) == task
            assert (
                spec.solution_payload(issued.steps, issued.record)["steps"][-1]["visual"]["layout"]
                == "number-line"
            )
