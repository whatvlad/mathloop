"""Short power-reduction steps preserve exact mathematics and frozen replay."""

import itertools
import sys
from dataclasses import replace
from fractions import Fraction

import pytest
import sympy as sp

from app.engine import catalogue
from app.engine import practice as engine
from app.engine.generators._elementary_common import ElementaryParams
from app.engine.rendering import render
from app.engine.topics.catalogue import Choice
from app.math_input import parse_answer_input
from app.visuals import spec

VERSION = "elementary-trig-linearization-square-v1"


@pytest.mark.parametrize(
    ("seed", "correct", "wrong"),
    [(1, "7/2+3*cos(2*x)/2", "7/2-3*cos(2*x)/2"), (3, "4-cos(8*x)", "4+cos(8*x)")],
)
def test_reveal_preserves_task_and_checks_equivalent_answers(seed, correct, wrong, monkeypatch):
    generator = engine._registry().get(VERSION)
    task = generator.build(generator.draw(seed))
    issued = render(task, engine._registry())
    old_steps = issued.steps
    monkeypatch.setattr(spec, "build_visual", lambda _record: None)
    steps = spec.solution_payload(issued.steps, issued.record)["steps"]
    assert [step["say"] for step in steps] == [
        "Write the given expression.",
        "Apply the power-reduction identity.",
        "Set the angle.",
        "Substitute the angle.",
        "Distribute the coefficient.",
        "Combine the constants and write the result.",
    ]
    assert steps[1]["rules"][0]["title"] == "Double-angle identity"
    assert issued.steps == old_steps
    assert engine.replay(issued.record) == task
    assert (
        task.answer.check(parse_answer_input(correct, "formula", contract=task.answer.contract))
        == "correct"
    )
    assert (
        task.answer.check(parse_answer_input(wrong, "formula", contract=task.answer.contract))
        == "incorrect"
    )


def test_all_sine_cosine_coefficient_cases_have_exact_steps():
    from app.engine.analysis_trig_square_solution import explain

    x = sp.Symbol("x", real=True)
    generator = engine._registry().get(VERSION)
    for b in range(1, 5):
        u = b * x
        assert sp.trigsimp(sp.sin(u) ** 2 - (1 - sp.cos(2 * u)) / 2) == 0
        assert sp.trigsimp(sp.cos(u) ** 2 - (1 + sp.cos(2 * u)) / 2) == 0
    # Two signs and all 4^3 coefficient combinations; no random seed sweep.
    for variant, a, b, c in itertools.product(range(2), range(1, 5), range(1, 5), range(1, 5)):
        params = ElementaryParams(seed=0, a=a, b=b, c=c, variant=variant)
        steps = explain(params)
        sign = 1 if variant else -1
        expected = sp.Rational(a + 2 * c, 2) + sign * sp.Rational(a, 2) * sp.cos(2 * b * x)
        task = generator.build(params)
        assert sp.expand(task.answer.expected - expected) == 0
        # Compare every rendered transformation with independently derived exact terms.
        function = "cos" if variant else "sin"
        operator = "+" if variant else "-"
        angle = "x" if b == 1 else f"{b}x"
        wave = rf"\cos\left({2 * b}x\right)"
        coefficient_a = "" if a == 1 else str(a)
        half = sp.latex(sp.Rational(a, 2))
        wave_coefficient = "" if a == 2 else half
        numerator = rf"1{operator}{wave}" if a == 1 else rf"{a}\left(1{operator}{wave}\right)"
        assert steps[0]["latex"] == rf"{coefficient_a}\{function}^2\left({angle}\right)+{c}"
        assert steps[1]["latex"] == (
            r"\begin{aligned}"
            rf"&\{function}^2(u)\\&=\frac{{1{operator}\cos(2u)}}{{2}}"
            r"\end{aligned}"
        )
        assert steps[2]["latex"] == rf"u={angle}"
        assert steps[3]["latex"] == (
            r"\begin{aligned}" + rf"&\frac{{{numerator}}}{{2}}\\&+{c}" + r"\end{aligned}"
        )
        assert steps[4]["latex"] == (
            r"\begin{aligned}"
            rf"&{half}\\&{operator}{wave_coefficient}{wave}\\&+{c}"
            r"\end{aligned}"
        )
        constant = sp.latex(sp.Rational(a + 2 * c, 2))
        coefficient = Fraction(a, 2)
        assert steps[-1]["latex"] == (
            r"\begin{aligned}"
            rf"&{constant}\\&{operator}{wave_coefficient}{wave}"
            r"\end{aligned}"
        )
        if coefficient != 1:
            assert half in steps[-1]["latex"]
        assert steps[1]["rules"]
    # All six declared variants reduce to one of the two verified parity cases.
    for variant in range(6):
        params = ElementaryParams(seed=0, a=3, b=4, c=2, variant=variant)
        baseline = ElementaryParams(seed=0, a=3, b=4, c=2, variant=variant % 2)
        assert explain(params) == explain(baseline)


def test_other_versions_keep_their_stored_steps(monkeypatch):
    monkeypatch.setattr(spec, "build_visual", lambda _record: None)
    original = [{"say": "Stored step", "latex": "1"}]
    assert spec.solution_payload(original, {"generator_version": "another-version"}) == {
        "steps": original
    }


def test_reveal_rejects_a_mismatched_or_malformed_code():
    from app.engine.analysis_trig_square_solution import trig_square_steps

    other = engine._registry().get("elementary-inverse-trig-values-v1")
    code = other.build(other.draw(0)).code
    with pytest.raises(ValueError):
        trig_square_steps({"generator_version": VERSION, "code": code})
    with pytest.raises(ValueError):
        trig_square_steps({"generator_version": VERSION, "code": "bad"})


def test_pooled_reveal_has_no_symbolic_rebuild(monkeypatch):
    generator = engine._registry().get(VERSION)
    topic = engine.ENGINE_TOPICS["trigonometric-functions"]
    selected = replace(topic, levels={2: (Choice(VERSION),)})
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
    assert payload["steps"][1]["say"] == "Apply the power-reduction identity."
    assert not calls
