"""Logarithmic inequalities preserve original domains and strict endpoints."""

import itertools
import sys
from dataclasses import replace
from fractions import Fraction

import sympy as sp

from app.engine import catalogue, practice
from app.engine.analysis_log_inequalities_solution import explain_inequality
from app.engine.generators._elementary_common import ElementaryParams
from app.engine.rendering import render
from app.engine.topics.catalogue import Choice
from app.math_input import parse_answer_input
from app.visuals import spec

VERSIONS = (
    "elementary-log-inequality-linear-v1",
    "elementary-log-inequality-difference-v1",
    "elementary-log-inequality-opposite-bases-v1",
)


def test_all_log_inequality_solutions_match_exact_sign_oracle():
    seen = set()
    for a, b, c, v in itertools.product(range(1, 5), range(1, 5), range(1, 5), range(6)):
        p = ElementaryParams(seed=0, a=a, b=b, c=c, variant=v)
        for index, version in enumerate(VERSIONS):
            task = practice._registry().get(version).build(p)
            graph = explain_inequality(version, p)[-1]["visual"]
            assert all(not point["included"] for point in graph["points"])
            if task.answer.expected == sp.EmptySet:
                assert not graph["points"] and graph["paths"][0]["tone"] == "given"
                seen.add("empty")
            else:
                interval = task.answer.expected
                assert isinstance(interval, sp.Interval)
                expected_points = [
                    float(endpoint)
                    for endpoint in (interval.start, interval.end)
                    if endpoint not in (-sp.oo, sp.oo)
                ]
                assert [point["x"] for point in graph["points"]] == expected_points
                assert len(graph["paths"]) == 1
                assert graph["paths"][0].get("arrow", False) == (
                    interval.start == -sp.oo or interval.end == sp.oo
                )
            for n in range(-8, 17):
                x = Fraction(n, 2)
                if index == 0:
                    arg = Fraction(a) - c * x
                    threshold = Fraction(1, (b + 1) ** a) if v % 2 else Fraction((b + 1) ** a)
                    valid = arg > 0 and (arg < threshold if v % 2 else arg > threshold)
                elif index == 1:
                    left = (a + 1) * x - b
                    right = x - c
                    valid = left > 0 and right > 0 and left / right > v + 1
                else:
                    left = x - a
                    right = 2 * x - b
                    valid = left > 0 and right > 0 and left / right > (c + 1) ** v
                assert (
                    bool(task.answer.expected.contains(sp.Rational(x.numerator, x.denominator)))
                    == valid
                )
            if index == 1:
                seen.add("slope_" + str((a + 1) - (v + 1)))
    assert {"empty", "slope_-1", "slope_0", "slope_1"} <= seen


def test_log_inequalities_replay_and_reveal():
    for version in VERSIONS:
        g = practice._registry().get(version)
        for seed in (0, 1, 2):
            task = g.build(g.draw(seed))
            issued = render(task, practice._registry())
            assert practice.replay(issued.record) == task
            payload = spec.solution_payload(issued.steps, issued.record)
            assert len(payload["steps"]) >= 5
            assert payload["steps"][-1]["visual"]["layout"] == "number-line"


def test_log_inequality_checker_distinguishes_open_endpoints_and_empty_set():
    cases = [
        (VERSIONS[0], (1, 1, 1, 0), "(-inf,-1)", "(-inf,-1]"),
        (VERSIONS[0], (1, 1, 1, 1), "(1/2,1)", "[1/2,1)"),
        (VERSIONS[1], (1, 1, 1, 1), "(1,inf)", "[1,inf)"),
        (VERSIONS[1], (1, 4, 1, 1), "{}", "(2,inf)"),
        (VERSIONS[2], (1, 4, 1, 0), "(2,3)", "(2,3]"),
    ]
    for version, (a, b, c, variant), correct, incorrect in cases:
        task = (
            practice._registry()
            .get(version)
            .build(ElementaryParams(seed=0, a=a, b=b, c=c, variant=variant))
        )
        for answer, verdict in ((correct, "correct"), (incorrect, "incorrect")):
            tree = parse_answer_input(answer, "real_set", contract=task.answer.contract)
            assert task.answer.check(tree) == verdict


def test_log_inequality_pooled_reveal_does_not_rebuild_symbolically(monkeypatch):
    topic = practice.ENGINE_TOPICS["exponential-and-logarithmic"]
    for version, level in zip(VERSIONS, (2, 4, 4), strict=True):
        selected = replace(topic, levels={level: (Choice(version),)})
        stored = catalogue.build({topic.slug: selected}, practice._registry(), pool_size=1)
        issued = stored.cells[0].problems[0].issued()
        monkeypatch.setattr(catalogue, "load", lambda value=stored: value)
        calls = []

        def profile(frame, event, _arg, collector=calls):
            if event == "call" and frame.f_globals.get("__name__", "").startswith("sympy"):
                collector.append(frame.f_code.co_name)

        previous = sys.getprofile()
        try:
            sys.setprofile(profile)
            payload = spec.solution_payload(issued.steps, issued.record)
        finally:
            sys.setprofile(previous)
        assert payload["steps"][-1]["visual"]["kind"] == "plot2d"
        assert not calls
