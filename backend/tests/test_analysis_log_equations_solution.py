"""Logarithmic equation reveals preserve domains and discard invalid roots."""

import itertools
import math
import sys
from dataclasses import replace
from fractions import Fraction

import sympy as sp

from app.engine import catalogue, practice
from app.engine.analysis_log_equations_solution import explain_equation, quadratic_candidates
from app.engine.generators._elementary_common import ElementaryParams
from app.engine.rendering import render
from app.engine.topics.catalogue import Choice
from app.visuals import spec

VERSIONS = (
    "elementary-log-equation-power-v1",
    "elementary-log-equation-difference-v1",
    "elementary-log-equation-quadratic-v1",
)


def test_power_and_difference_equations_match_exact_roots():
    for a, b, c, variant in itertools.product(range(1, 5), range(1, 5), range(1, 5), range(6)):
        p = ElementaryParams(seed=0, a=a, b=b, c=c, variant=variant)
        power_task = practice._registry().get(VERSIONS[0]).build(p)
        root = sp.Pow(c + 1, sp.Rational(b, a))
        assert power_task.answer.expected == sp.FiniteSet(root)
        assert sp.simplify(root**a - (c + 1) ** b) == 0
        assert len(explain_equation(VERSIONS[0], p)[-1]["visual"]["points"]) == 1
        scale = (c + 1) ** (variant + 1)
        difference_root = Fraction(a + b * scale, scale - 1)
        difference_task = practice._registry().get(VERSIONS[1]).build(p)
        assert difference_task.answer.expected == sp.FiniteSet(
            sp.Rational(difference_root.numerator, difference_root.denominator)
        )
        assert difference_root > b
        assert (difference_root + a) / (difference_root - b) == scale
        assert len(explain_equation(VERSIONS[1], p)[-1]["visual"]["points"]) == 1


def test_quadratic_candidate_filter_matches_exact_domain():
    seen = set()
    for a, b, c in itertools.product(range(1, 5), repeat=3):
        p = ElementaryParams(seed=0, a=a, b=b, c=c, variant=0)
        power = (c + 1) ** b
        disc, candidates = quadratic_candidates(a, b, power)
        expected = practice._registry().get(VERSIONS[2]).build(p).answer.expected
        if disc < 0:
            assert expected == sp.EmptySet
            seen.add("negative")
        else:
            roots = [
                (sp.Integer(power) - sp.sqrt(disc)) / 2,
                (sp.Integer(power) + sp.sqrt(disc)) / 2,
            ]
            if disc == 0:
                roots = roots[:1]
            assert len(candidates) == len(roots)
            for candidate, root in zip(candidates, roots, strict=True):
                assert math.isclose(candidate[1], float(root), rel_tol=1e-10, abs_tol=1e-10)
                assert candidate[2] == bool(root > a)
            assert sp.FiniteSet(*(r for r in roots if r > a)) == expected
            seen.add("included" if any(c[2] for c in candidates) else "excluded")
            if disc == 0:
                seen.add("repeated")
            if sum(candidate[2] for candidate in candidates) == 2:
                seen.add("two_solutions")
        steps = explain_equation(VERSIONS[2], p)
        graph = steps[-1]["visual"]
        assert len(graph["points"]) == sum(c[2] for c in candidates)
    assert {"negative", "included", "excluded", "repeated", "two_solutions"} <= seen


def test_log_equation_replay_and_reveal():
    for version in VERSIONS:
        g = practice._registry().get(version)
        for seed in (0, 1, 2):
            task = g.build(g.draw(seed))
            issued = render(task, practice._registry())
            assert practice.replay(issued.record) == task
            payload = spec.solution_payload(issued.steps, issued.record)
            assert len(payload["steps"]) >= 5
            assert payload["steps"][-1]["visual"]["kind"] == "plot2d"


def test_log_equation_pooled_reveal_does_not_rebuild_symbolically(monkeypatch):
    topic = practice.ENGINE_TOPICS["exponential-and-logarithmic"]
    for version, level in zip(VERSIONS, (1, 2, 3), strict=True):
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
