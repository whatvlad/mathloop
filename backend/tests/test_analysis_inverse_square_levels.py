"""Inverse-trigonometric square levels have exact, inclusive domain endpoints."""

import itertools

import sympy as sp

from app.engine import practice
from app.engine.analysis_domain_solution import explain_inverse_square_advanced
from app.engine.generators._elementary_common import ElementaryParams
from app.engine.generators.analysis_inverse_square_levels import InverseSquareDomain
from app.engine.rendering import render
from app.math_input import parse_answer_input
from app.visuals import spec


def test_inverse_square_levels_match_independent_conditions():
    x = sp.Symbol("x", real=True)
    for a, variant in itertools.product(range(1, 5), range(6)):
        p = ElementaryParams(seed=0, a=a, b=1, c=1, variant=variant)
        for inverse in ("arcsin", "arccos"):
            basic = InverseSquareDomain(inverse, 1).build(p)
            assert basic.answer.expected == sp.Interval(a - 1, a + 1)
            advanced = InverseSquareDomain(inverse, 3).build(p)
            if inverse == "arcsin":
                input_set = sp.solve_univariate_inequality(x * x - a >= -1, x, relational=False)
                input_set = input_set.intersect(
                    sp.solve_univariate_inequality(x * x - a <= 1, x, relational=False)
                )
                expected = input_set.intersect(sp.Interval(-sp.oo, 0))
                answer = f"[-sqrt({a + 1}),-sqrt({a - 1})]"
            else:
                radius = sp.sqrt(1 - sp.Rational(variant + 1, 8))
                input_set = sp.Interval(a - radius, a + radius)
                expected = input_set.intersect(sp.Interval(-sp.oo, a))
                answer = f"[{a}-sqrt({7 - variant}/8),{a}]"
            assert advanced.answer.expected == expected
            graph = explain_inverse_square_advanced(p, inverse)[-1]["visual"]
            assert [point["included"] for point in graph["points"]] == [True, True]
            assert abs(graph["points"][0]["x"] - float(expected.start)) < 1e-8
            assert abs(graph["points"][1]["x"] - float(expected.end)) < 1e-8
            tree = parse_answer_input(answer, "real_set", contract=advanced.answer.contract)
            assert advanced.answer.check(tree) == "correct"


def test_inverse_square_levels_replay_and_reveal():
    for name in ("arcsin", "arccos"):
        for level in ("basic", "advanced"):
            g = practice._registry().get(f"analysis-{name}-square-{level}-v1")
            for seed in (0, 1, 2):
                task = g.build(g.draw(seed))
                issued = render(task, practice._registry())
                assert practice.replay(issued.record) == task
                visual = spec.solution_payload(issued.steps, issued.record)["steps"][-1]["visual"]
                assert visual["layout"] == "number-line"
                assert len(visual["points"]) == 2 and all(p["included"] for p in visual["points"])
