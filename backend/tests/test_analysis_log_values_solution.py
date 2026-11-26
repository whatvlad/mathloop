"""Revealed logarithm values derive the sampled frozen expression."""

import itertools
import sys
from dataclasses import replace

import sympy as sp

from app.engine import catalogue, practice
from app.engine.analysis_log_values_solution import explain_value, log_value_steps
from app.engine.generators._elementary_common import ElementaryParams
from app.engine.rendering import render
from app.engine.topics.catalogue import Choice
from app.math_input import parse_answer_input
from app.visuals import spec

VERSIONS = (
    "elementary-log-value-product-v1",
    "elementary-log-value-change-base-v1",
    "elementary-log-value-root-v1",
    "elementary-log-value-ratio-v1",
)


def test_log_values_match_independent_exact_calculations_and_graph():
    for a, b, c in itertools.product(range(1, 5), repeat=3):
        base, other = a + 1, b + 1
        for variant in (0, 1):
            p = ElementaryParams(seed=0, a=a, b=b, c=c, variant=variant)
            expressions = (
                sp.log(sp.Rational(base**b, c), base) + sp.log(c, base)
                if variant
                else sp.log(base**b * c, base) - sp.log(c, base),
                sp.log(other, base) * sp.log(base**c, other),
                sp.log(sp.Pow(base, sp.Rational(b, c)), base),
                (sp.log(base ** (a + b), base) - sp.log(base**b, base))
                / (sp.log(base ** (b + c), base) - sp.log(base**b, base)),
            )
            for version, expression in zip(VERSIONS, expressions, strict=True):
                task = practice._registry().get(version).build(p)
                assert sp.simplify(expression - task.answer.expected) == 0
                steps = explain_value(version, p)
                assert len(steps) >= 4 and any(step.get("rules") for step in steps)
                graph = next(step["visual"] for step in steps if "visual" in step)
                assert graph["kind"] == "plot2d" and graph["points"][0]["x"] == base
                assert graph["points"][0]["y"] == 1
                correct = str(task.answer.expected)
                tree = parse_answer_input(correct, "formula", contract=task.answer.contract)
                assert task.answer.check(tree) == "correct"


def test_log_value_replay_and_private_reveal():
    for version in VERSIONS:
        generator = practice._registry().get(version)
        for seed in (0, 1, 2):
            task = generator.build(generator.draw(seed))
            issued = render(task, practice._registry())
            assert practice.replay(issued.record) == task
            assert log_value_steps(issued.record)
            payload = spec.solution_payload(issued.steps, issued.record)
            assert any("visual" in step for step in payload["steps"])


def test_log_value_pooled_reveal_does_not_rebuild_symbolically(monkeypatch):
    topic = practice.ENGINE_TOPICS["exponential-and-logarithmic"]
    for version, level in zip(VERSIONS, (1, 2, 2, 3), strict=True):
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
        assert any("visual" in step for step in payload["steps"])
        assert not calls
