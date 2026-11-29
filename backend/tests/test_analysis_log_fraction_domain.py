"""Logarithmic-fraction domains retain strict and closed boundaries."""

import itertools

import sympy as sp

from app.engine import practice
from app.engine.analysis_domain_solution import explain_log_fraction_advanced
from app.engine.generators.analysis_log_fraction_domain import LogFractionDomain, LogFractionParams
from app.engine.rendering import render
from app.math_input import parse_answer_input
from app.visuals import spec


def test_log_fraction_domains_exact_and_closed_root_boundary():
    basic = LogFractionDomain(1)
    advanced = LogFractionDomain(3)
    x = sp.Symbol("x", real=True)
    for a, b, d in itertools.product(range(1, 5), repeat=3):
        p = LogFractionParams(seed=0, a=a, b=b, d=d)
        assert basic.build(p).answer.expected == sp.Interval.open(a, sp.oo)
        domain = sp.solve_univariate_inequality((x - a) / (x + b) > 0, x, relational=False)
        domain = domain.intersect(sp.Interval(-sp.oo, a + d))
        task = advanced.build(p)
        graph = explain_log_fraction_advanced(p)[-1]["visual"]
        assert [(point["x"], point["included"]) for point in graph["points"]] == [
            (-b, False),
            (a, False),
            (a + d, True),
        ]
        assert graph["paths"][0]["arrow"] and not graph["paths"][1]["arrow"]
        assert (
            task.answer.expected
            == domain
            == sp.Union(sp.Interval.open(-sp.oo, -b), sp.Interval.Lopen(a, a + d))
        )
        for text, result in [
            (f"(-inf,-{b}) U ({a},{a + d}]", "correct"),
            (f"(-inf,-{b}) U ({a},{a + d})", "incorrect"),
            (f"(-inf,-{b}) U [{a},{a + d}]", "incorrect"),
        ]:
            tree = parse_answer_input(text, "real_set", contract=task.answer.contract)
            assert task.answer.check(tree) == result


def test_log_fraction_replays_and_reveals():
    for version in ("analysis-log-fraction-basic-v1", "analysis-log-fraction-advanced-v1"):
        generator = practice._registry().get(version)
        for seed in (0, 1, 2):
            task = generator.build(generator.draw(seed))
            issued = render(task, practice._registry())
            assert practice.replay(issued.record) == task
            payload = spec.solution_payload(issued.steps, issued.record)
            assert payload["steps"][-1]["visual"]["layout"] == "number-line"
