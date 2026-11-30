"""Piecewise real-domain generation is exact and replayable."""

import itertools

import sympy as sp

from app.engine import practice
from app.engine.analysis_domain_solution import explain_piecewise_domain
from app.engine.generators.analysis_piecewise_domain import PiecewiseDomain, PiecewiseDomainParams
from app.engine.rendering import render
from app.math_input import parse_answer_input
from app.visuals import spec
from app.visuals.plot2d import validate_plot


def test_all_piecewise_domains_match_branch_membership():
    generator = PiecewiseDomain()
    for a, b in itertools.product(range(-3, 4), repeat=2):
        params = PiecewiseDomainParams(seed=0, a=a, b=b)
        task = generator.build(params)
        graph = validate_plot(explain_piecewise_domain(params)[-1]["visual"])
        if a >= 0 and b < 0:
            assert not graph["points"] and graph["paths"][0]["tone"] == "given"
        elif a >= 0 and b == 0:
            assert not graph["paths"] and graph["points"][0]["included"]
            assert graph["points"][0]["x"] == 0
        else:
            assert len(graph["paths"]) == 1 and graph["paths"][0]["tone"] == "domain"
            assert graph["points"][0]["included"]
            assert graph["points"][-1]["included"] == (b >= 0)
        for n in range(-9, 10):
            x = sp.Rational(n, 2)
            expected = (x < 0 and x >= a) or (x >= 0 and x <= b)
            assert bool(task.answer.expected.contains(x)) == expected
        tree = (
            parse_answer_input("{}", "real_set", contract=task.answer.contract)
            if task.answer.expected == sp.EmptySet
            else None
        )
        if tree is not None:
            assert task.answer.check(tree) == "correct"


def test_piecewise_answers_include_branch_boundaries():
    generator = PiecewiseDomain()
    for a, b, correct, incorrect in [
        (1, -1, "{}", "{0}"),
        (1, 0, "{0}", "{}"),
        (-2, -1, "[-2,0)", "[-2,0]"),
        (-2, 3, "[-2,3]", "[-2,3)"),
        (1, 2, "[0,2]", "(0,2]"),
    ]:
        task = generator.build(PiecewiseDomainParams(seed=0, a=a, b=b))
        for text, result in ((correct, "correct"), (incorrect, "incorrect")):
            tree = parse_answer_input(text, "real_set", contract=task.answer.contract)
            assert task.answer.check(tree) == result


def test_piecewise_replays_and_reveals_same_variant():
    generator = practice._registry().get("analysis-piecewise-domain-v1")
    for seed in range(12):
        task = generator.build(generator.draw(seed))
        issued = render(task, practice._registry())
        assert practice.replay(issued.record) == task
        revealed = spec.solution_payload(issued.steps, issued.record)
        assert revealed["steps"][-1]["visual"]["layout"] == "number-line"
