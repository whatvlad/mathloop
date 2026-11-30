"""Root of a fraction retains a zero numerator and excludes a zero denominator."""

import itertools

import sympy as sp

from app.engine import practice
from app.engine.analysis_domain_solution import explain_root_fraction
from app.engine.generators.analysis_root_fraction_domain import (
    RootFractionDomain,
    RootFractionParams,
)
from app.engine.rendering import render
from app.math_input import parse_answer_input
from app.visuals import spec


def test_all_root_fraction_domains_and_endpoints():
    generator = RootFractionDomain()
    x = sp.Symbol("x", real=True)
    for a, b in itertools.product(range(1, 5), repeat=2):
        params = RootFractionParams(seed=0, a=a, b=b)
        task = generator.build(params)
        expected = sp.Union(sp.Interval.open(-sp.oo, -b), sp.Interval(a, sp.oo))
        assert (
            sp.solve_univariate_inequality((x - a) / (x + b) >= 0, x, relational=False) == expected
        )
        assert task.answer.expected == expected
        graph = explain_root_fraction(params)[-1]["visual"]
        assert [(p["x"], p["included"]) for p in graph["points"]] == [(-b, False), (a, True)]
        for text, verdict in [
            (f"(-inf,-{b}) U [{a},inf)", "correct"),
            (f"(-inf,-{b}) U ({a},inf)", "incorrect"),
            (f"(-inf,-{b}] U [{a},inf)", "incorrect"),
        ]:
            tree = parse_answer_input(text, "real_set", contract=task.answer.contract)
            assert task.answer.check(tree) == verdict


def test_root_fraction_replay_and_reveal():
    generator = practice._registry().get("analysis-root-fraction-v1")
    for seed in (0, 1, 2):
        task = generator.build(generator.draw(seed))
        issued = render(task, practice._registry())
        assert practice.replay(issued.record) == task
        assert (
            spec.solution_payload(issued.steps, issued.record)["steps"][-1]["visual"]["layout"]
            == "number-line"
        )
