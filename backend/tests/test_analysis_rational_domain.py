"""Cancellation does not restore any original denominator zeros."""

import itertools

import sympy as sp

from app.engine import practice
from app.engine.analysis_domain_solution import explain_rational_three
from app.engine.generators.analysis_rational_domain import RationalThreeDomain, RationalThreeParams
from app.engine.rendering import render
from app.math_input import parse_answer_input
from app.visuals import spec


def test_three_denominator_zeros_are_excluded_even_when_cancelled():
    generator = RationalThreeDomain()
    x = sp.Symbol("x", real=True)
    for a, b, d in itertools.product(range(1, 5), repeat=3):
        p = RationalThreeParams(seed=0, a=a, b=b, d=d)
        c = a + d
        denominator = (x - a) * (x + b) * (x - c)
        assert sp.solveset(denominator, x, domain=sp.S.Reals) == sp.FiniteSet(-b, a, c)
        assert sp.cancel(x * (x - a) / denominator - x / ((x + b) * (x - c))) == 0
        task = generator.build(p)
        assert task.answer.expected == sp.S.Reals - sp.FiniteSet(-b, a, c)
        graph = explain_rational_three(p)[-1]["visual"]
        assert [(pt["x"], pt["included"]) for pt in graph["points"]] == [
            (-b, False),
            (a, False),
            (c, False),
        ]
        assert len(graph["paths"]) == 4
        assert graph["paths"][0]["arrow"] and graph["paths"][-1]["arrow"]
        for text, result in [
            (f"R\\{{-{b},{a},{c}}}", "correct"),
            (f"R\\{{-{b},{c}}}", "incorrect"),
        ]:
            tree = parse_answer_input(text, "real_set", contract=task.answer.contract)
            assert task.answer.check(tree) == result


def test_rational_three_replays_and_reveals():
    gen = practice._registry().get("analysis-rational-three-v1")
    for seed in (0, 1, 2):
        task = gen.build(gen.draw(seed))
        issued = render(task, practice._registry())
        assert practice.replay(issued.record) == task
        assert (
            spec.solution_payload(issued.steps, issued.record)["steps"][-1]["visual"]["layout"]
            == "number-line"
        )
