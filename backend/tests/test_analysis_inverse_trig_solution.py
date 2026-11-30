"""The Basic inverse-trig explanation preserves the frozen exercise and exact math."""

import itertools
import re
import sys
from dataclasses import replace

import pytest
import sympy as sp

from app.engine import catalogue
from app.engine import practice as engine
from app.engine.generators._elementary_common import ElementaryParams
from app.engine.rendering import render
from app.engine.topics.catalogue import Choice
from app.math_input import parse_answer_input
from app.visuals import spec

VERSION = "elementary-inverse-trig-values-v1"
SIN_ARGS = (0, sp.Rational(1, 2), sp.sqrt(2) / 2, sp.sqrt(3) / 2, 1, -sp.sqrt(3) / 2)
ASIN_PI = (
    0,
    sp.Rational(1, 6),
    sp.Rational(1, 4),
    sp.Rational(1, 3),
    sp.Rational(1, 2),
    -sp.Rational(1, 3),
)
ACOS_PI = (
    sp.Rational(1, 2),
    sp.Rational(1, 3),
    sp.Rational(1, 4),
    sp.Rational(1, 6),
    0,
    sp.Rational(5, 6),
)


def expected_value(a, b, variant):
    if variant < 3:
        return sp.pi * (a * ASIN_PI[variant] + b * ACOS_PI[(variant + b) % 6])
    return sp.Rational(2 * a, b) * ASIN_PI[variant]


@pytest.mark.parametrize("variant", range(6))
def test_revealed_steps_separate_the_work_and_keep_frozen_task(variant, monkeypatch):
    generator = engine._registry().get(VERSION)
    seed = next(seed for seed in range(50) if generator.draw(seed).variant == variant)
    params = generator.draw(seed)
    task = generator.build(params)
    issued = render(task, engine._registry())
    original = issued.steps
    monkeypatch.setattr(spec, "build_visual", lambda _record: None)

    steps = spec.solution_payload(issued.steps, issued.record)["steps"]
    names = [step["say"] for step in steps]
    assert names[0] == "Write the given expression."
    assert names[1:3] == ["Find the first principal angle.", "Find the second principal angle."]
    assert "Substitute both angles." in names
    assert "Multiply the coefficients." in names
    assert names[-1] == "Write the exact result."
    assert all(step.get("rules") for step in steps[1:3])
    assert steps[1]["rules"][0]["latex"] == r"[-\pi/2,\pi/2]"
    assert steps[2]["rules"][0]["latex"] == (r"[0,\pi]" if variant < 3 else r"[-\pi/2,\pi/2]")
    assert not any("sampled" in step["say"].lower() for step in steps)
    assert steps[-1]["latex"] == sp.latex(expected_value(params.a, params.b, variant))
    assert sp.simplify(task.answer.expected - expected_value(params.a, params.b, variant)) == 0
    assert issued.steps == original
    assert engine.replay(issued.record) == task

    answer = str(expected_value(params.a, params.b, variant))
    correct = parse_answer_input(answer, "formula", contract=task.answer.contract)
    wrong = parse_answer_input(
        str(expected_value(params.a, params.b, variant) + 1),
        "formula",
        contract=task.answer.contract,
    )
    assert task.answer.check(correct) == "correct"
    assert task.answer.check(wrong) == "incorrect"


def test_all_angle_and_coefficient_cases_against_independent_exact_values():
    from app.engine.analysis_inverse_trig_solution import explain

    generator = engine._registry().get(VERSION)
    for value, asin_ratio, acos_ratio in zip(SIN_ARGS, ASIN_PI, ACOS_PI, strict=True):
        assert sp.simplify(sp.sin(sp.pi * asin_ratio) - value) == 0
        assert sp.simplify(sp.cos(sp.pi * acos_ratio) - value) == 0
        assert -sp.pi / 2 <= sp.pi * asin_ratio <= sp.pi / 2
        assert 0 <= sp.pi * acos_ratio <= sp.pi
    # Direct parameter combinations, not a seed sweep; c is unused by this family.
    for variant, a, b in itertools.product(range(6), range(1, 5), range(1, 5)):
        params = ElementaryParams(seed=0, a=a, b=b, c=1, variant=variant)
        steps = explain(params)
        expected = expected_value(a, b, variant)
        first_angle = sp.pi * ASIN_PI[variant]
        second_index = (variant + b) % 6
        second_angle = sp.pi * ACOS_PI[second_index] if variant < 3 else sp.pi / 2
        other = SIN_ARGS[second_index] if variant < 3 else 1
        second_name = "arccos" if variant < 3 else "arcsin"
        first_input = rf"\arcsin\left({sp.latex(SIN_ARGS[variant])}\right)"
        second_input = rf"\{second_name}\left({sp.latex(other)}\right)"
        assert steps[0]["latex"] == (
            r"\begin{aligned}"
            rf"&{a}{first_input}\\&+{b}{second_input}"
            r"\end{aligned}"
            if variant < 3
            else rf"\frac{{{a}{first_input}}}{{{b}{second_input}}}"
        )
        assert (
            steps[1]["latex"]
            == rf"\arcsin\left({sp.latex(SIN_ARGS[variant])}\right)={sp.latex(first_angle)}"
        )
        assert (
            steps[2]["latex"]
            == rf"\{second_name}\left({sp.latex(other)}\right)={sp.latex(second_angle)}"
        )
        assert steps[3]["latex"] == (
            r"\begin{aligned}"
            rf"&{a}\left({sp.latex(first_angle)}\right)\\"
            rf"&+{b}\left({sp.latex(second_angle)}\right)"
            r"\end{aligned}"
            if variant < 3
            else rf"\frac{{{a}\left({sp.latex(first_angle)}\right)}}"
            rf"{{{b}\left({sp.latex(second_angle)}\right)}}"
        )
        assert steps[4]["latex"] == (
            rf"{sp.latex(a * first_angle)}+{sp.latex(b * second_angle)}"
            if variant < 3
            else rf"\frac{{{sp.latex(a * first_angle)}}}{{{sp.latex(b * second_angle)}}}"
        )
        common = [step for step in steps if step["say"] == "Use a common denominator."]
        for step in common:
            match = re.fullmatch(
                r"\\frac\{(\d*)\\pi\}\{(\d+)\}\+\\frac\{(\d*)\\pi\}\{(\d+)\}", step["latex"]
            )
            assert match is not None
            n1, d1, n2, d2 = (int(value or "1") for value in match.groups())
            assert d1 == d2
            assert r"{1\pi}" not in step["latex"]
            assert sp.Rational(n1, d1) == a * ASIN_PI[variant]
            assert sp.Rational(n2, d2) == b * ACOS_PI[second_index]
        assert steps[-1]["latex"] == sp.latex(expected)
        assert sp.simplify(generator.build(params).answer.expected - expected) == 0


def test_other_versions_keep_their_stored_steps(monkeypatch):
    monkeypatch.setattr(spec, "build_visual", lambda _record: None)
    original = [{"say": "Stored step", "latex": "1"}]
    assert spec.solution_payload(original, {"generator_version": "another-version"}) == {
        "steps": original
    }


def test_pooled_reveal_needs_no_symbolic_rebuild(monkeypatch):
    generator = engine._registry().get(VERSION)
    topic = engine.ENGINE_TOPICS["trigonometric-functions"]
    selected = replace(topic, levels={1: (Choice(VERSION),)})
    stored = catalogue.build({topic.slug: selected}, engine._registry(), pool_size=3)
    monkeypatch.setattr(catalogue, "load", lambda: stored)
    issued = stored.cells[0].problems[0].issued()

    def forbidden(*_args, **_kwargs):
        pytest.fail("The reveal must not rebuild a symbolic task")

    monkeypatch.setattr(type(generator), "build", forbidden)
    monkeypatch.setattr(type(generator), "solution_visual", forbidden)
    spec._build.cache_clear()
    calls = []

    def profile(frame, event, _arg):
        if event == "call" and frame.f_globals.get("__name__", "").startswith("sympy"):
            calls.append(frame.f_code.co_name)

    previous = sys.getprofile()
    try:
        sys.setprofile(profile)
        payload = spec.solution_payload(issued.steps, issued.record)
    finally:
        sys.setprofile(previous)
        spec._build.cache_clear()
    assert payload["steps"][0]["say"] == "Write the given expression."
    assert not calls


def test_reveal_rejects_a_mismatched_or_malformed_code():
    from app.engine.analysis_inverse_trig_solution import inverse_trig_steps

    other = engine._registry().get("elementary-logic-negation-not-v1")
    code = other.build(other.draw(0)).code
    with pytest.raises(ValueError):
        inverse_trig_steps({"generator_version": VERSION, "code": code})
    with pytest.raises(ValueError):
        inverse_trig_steps({"generator_version": VERSION, "code": "bad"})
