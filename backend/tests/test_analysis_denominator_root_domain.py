"""A denominator square root requires a strictly positive radicand."""

import itertools

import sympy as sp

from app.engine import practice
from app.engine.generators.analysis_denominator_root_domain import (
    DenominatorRootDomain,
    DenominatorRootParams,
)
from app.engine.rendering import render
from app.math_input import parse_answer_input
from app.visuals import spec


def test_denominator_root_domains_and_excluded_boundaries():
    basic, advanced = DenominatorRootDomain(1), DenominatorRootDomain(3)
    x = sp.Symbol("x", real=True)
    for a, b in itertools.product(range(1, 5), repeat=2):
        p = DenominatorRootParams(seed=0, a=a, b=b)
        assert basic.build(p).answer.expected == sp.Interval.open(a, sp.oo)
        task = advanced.build(p)
        expected = sp.Union(sp.Interval.open(-sp.oo, -b), sp.Interval.open(a, sp.oo))
        assert (
            sp.solve_univariate_inequality((x - a) / (x + b) > 0, x, relational=False) == expected
        )
        assert task.answer.expected == expected
        for text, verdict in [
            (f"(-inf,-{b}) U ({a},inf)", "correct"),
            (f"(-inf,-{b}] U ({a},inf)", "incorrect"),
            (f"(-inf,-{b}) U [{a},inf)", "incorrect"),
        ]:
            tree = parse_answer_input(text, "real_set", contract=task.answer.contract)
            assert task.answer.check(tree) == verdict


def test_denominator_root_replay_and_reveal():
    for version in ("analysis-denroot-basic-v1", "analysis-denroot-advanced-v1"):
        generator = practice._registry().get(version)
        for seed in (0, 1, 2):
            task = generator.build(generator.draw(seed))
            issued = render(task, practice._registry())
            assert practice.replay(issued.record) == task
            graph = spec.solution_payload(issued.steps, issued.record)["steps"][-1]["visual"]
            assert graph["layout"] == "number-line" and all(
                not p["included"] for p in graph["points"]
            )
