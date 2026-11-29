"""Arctangent does not remove restrictions from its input."""

import itertools

import sympy as sp

from app.engine import practice
from app.engine.analysis_domain_solution import explain_arctan_middle
from app.engine.generators.analysis_arctan_domain import ArctanDomain, ArctanDomainParams
from app.engine.rendering import render
from app.math_input import parse_answer_input
from app.visuals import spec


def test_arctan_levels_respect_inner_domains():
    middle, advanced = ArctanDomain(2), ArctanDomain(3)
    x = sp.Symbol("x", real=True)
    for a, b in itertools.product(range(1, 5), repeat=2):
        p = ArctanDomainParams(seed=0, a=a, b=b)
        m = middle.build(p)
        assert m.answer.expected == sp.Interval(-sp.oo, b) - sp.FiniteSet(a)
        graph = explain_arctan_middle(p)[-1]["visual"]
        assert [(point["x"], point["included"]) for point in graph["points"]] == (
            [(a, False), (b, True)] if a < b else [(b, a != b)]
        )
        answer = f"(-inf,{a}) U ({a},{b}]" if a < b else f"(-inf,{b}{')' if a == b else ']'}"
        assert (
            m.answer.check(parse_answer_input(answer, "real_set", contract=m.answer.contract))
            == "correct"
        )
        adv = advanced.build(p)
        expected = sp.solve_univariate_inequality((x - a) / (x + b) >= 0, x, relational=False)
        assert adv.answer.expected == expected
        for text, result in [
            (f"(-inf,-{b}) U [{a},inf)", "correct"),
            (f"(-inf,-{b}) U ({a},inf)", "incorrect"),
        ]:
            tree = parse_answer_input(text, "real_set", contract=adv.answer.contract)
            assert adv.answer.check(tree) == result


def test_arctan_levels_replay_and_reveal():
    for version in ("analysis-arctan-fraction-middle-v1", "analysis-arctan-fraction-advanced-v1"):
        g = practice._registry().get(version)
        for seed in (0, 1, 2):
            task = g.build(g.draw(seed))
            issued = render(task, practice._registry())
            assert practice.replay(issued.record) == task
            assert (
                spec.solution_payload(issued.steps, issued.record)["steps"][-1]["visual"]["layout"]
                == "number-line"
            )
