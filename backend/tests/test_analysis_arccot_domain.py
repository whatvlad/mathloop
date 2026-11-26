"""Arccotangent accepts all real inputs, not undefined inner expressions."""

import itertools

import sympy as sp

from app.engine import practice
from app.engine.generators.analysis_arccot_domain import ArccotDomain, ArccotDomainParams
from app.engine.rendering import render
from app.math_input import parse_answer_input
from app.visuals import spec


def test_arccot_inner_domains_all_parameters():
    x = sp.Symbol("x", real=True)
    for a, b in itertools.product(range(1, 5), repeat=2):
        p = ArccotDomainParams(seed=0, a=a, b=b)
        assert ArccotDomain(2).build(p).answer.expected == sp.S.Reals - sp.FiniteSet(a)
        task = ArccotDomain(3).build(p)
        expected = sp.solve_univariate_inequality((x - a) / (x + b) >= 0, x, relational=False)
        assert task.answer.expected == expected
        for text, verdict in [
            (f"(-inf,-{b}) U [{a},inf)", "correct"),
            (f"(-inf,-{b}) U ({a},inf)", "incorrect"),
        ]:
            assert (
                task.answer.check(
                    parse_answer_input(text, "real_set", contract=task.answer.contract)
                )
                == verdict
            )


def test_arccot_levels_replay_and_reveal():
    for version in ("analysis-arccot-domain-middle-v1", "analysis-arccot-domain-advanced-v1"):
        g = practice._registry().get(version)
        for seed in (0, 1, 2):
            task = g.build(g.draw(seed))
            issued = render(task, practice._registry())
            assert practice.replay(issued.record) == task
            assert (
                spec.solution_payload(issued.steps, issued.record)["steps"][-1]["visual"]["layout"]
                == "number-line"
            )
