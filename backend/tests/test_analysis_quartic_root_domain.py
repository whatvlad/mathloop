"""Fourth-power root domains retain all boundary cases."""

import itertools

import sympy as sp

from app.engine import practice
from app.engine.analysis_domain_solution import explain_quartic_level
from app.engine.generators.analysis_quartic_root_domain import QuarticRootDomain, QuarticRootParams
from app.engine.rendering import render
from app.math_input import parse_answer_input
from app.visuals import spec


def test_quartic_root_domains_for_all_cases():
    x = sp.Symbol("x", real=True)
    for a, b in itertools.product(range(1, 5), repeat=2):
        p = QuarticRootParams(seed=0, a=a, b=b)
        assert QuarticRootDomain(2).build(p).answer.expected == sp.Interval(b - a, b + a)
        task = QuarticRootDomain(3).build(p)
        graph = explain_quartic_level(p, True)[-1]["visual"]
        assert graph["points"][0]["x"] == -a and graph["points"][0]["included"]
        if b != a:
            assert [(pt["x"], pt["included"]) for pt in graph["points"][1:]] == (
                [(b, False), (a, True)] if b < a else [(a, True), (b, False)]
            )
        else:
            assert len(graph["points"]) == 1
        expected = sp.solve_univariate_inequality((a**4 - x**4) / (x - b) >= 0, x, relational=False)
        assert task.answer.expected == expected
        for n in range(-12, 13):
            value = sp.Rational(n, 2)
            allowed = value != b and (a**4 - value**4) / (value - b) >= 0
            assert bool(task.answer.expected.contains(value)) == allowed
        right = f"({b},{a}]" if b < a else f"[{a},{b})"
        answer = f"(-inf,-{a}]" + (f" U {right}" if b != a else "")
        assert (
            task.answer.check(parse_answer_input(answer, "real_set", contract=task.answer.contract))
            == "correct"
        )


def test_quartic_root_replay_and_reveal():
    for version in ("analysis-quartic-root-middle-v1", "analysis-quartic-root-advanced-v1"):
        g = practice._registry().get(version)
        for seed in (0, 1, 2):
            task = g.build(g.draw(seed))
            issued = render(task, practice._registry())
            assert practice.replay(issued.record) == task
            assert (
                spec.solution_payload(issued.steps, issued.record)["steps"][-1]["visual"]["layout"]
                == "number-line"
            )
