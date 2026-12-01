"""02.04 exponential limits and e: levels, exact answers, staged steps, replay."""

import itertools
import json
import math
import re
from fractions import Fraction
from pathlib import Path

import pytest
import sympy as sp

from app.engine import practice as engine
from app.engine.analysis_sequence_solution import (
    E_L1,
    E_L2,
    E_L3,
    NEW,
    REUSED,
    STAGED,
    VERSIONS,
    sequence_steps,
)
from app.engine.generators import analysis_sequence_levels as levels
from app.engine.rendering import render
from app.math_input import parse_answer_input

F = Fraction
# Frozen e-families reused at L2 and L3; their difficulty must never change.
FROZEN_DIFFICULTY = {
    "analysis1-limits-reciprocal-power-v1": 3,
    "analysis1-limits-exponential-power-v1": 4,
    "analysis1-limits-negative-growing-power-v1": 4,
    "analysis1-limits-logarithmic-power-v1": 5,
    "analysis1-limits-product-of-powers-v1": 5,
    "analysis1-limits-exponential-difference-v1": 5,
}
ABC = list(itertools.product(range(1, 6), repeat=3))


L1_PARAMS = list(itertools.product(range(1, 5), range(1, 5), range(4)))


def _independent_l1(p, q, variant):
    """Hand-derived (term function, first index, exponent of e) of one L1 draw."""
    # a_n = base(n)^(power * n); the first index is the least n with a positive base.
    base, power, first, exponent = {
        0: (lambda n: 1 + F(p, n), q, 1, F(p * q)),
        1: (lambda n: 1 - F(p, n), q, p + 1, F(-p * q)),
        2: (lambda n: 1 + F(1, q * n), p, 1, F(p, q)),
        3: (lambda n: 1 - F(1, q * n), p, 2 if q == 1 else 1, F(-p, q)),
    }[variant]

    def form(n):
        return base(n) ** (power * n)

    return form, first, exponent


def _independent_reused(version, a, b, c):
    """Hand-derived limit of a frozen family and log a_n (None if not an e-power)."""
    original = version.removesuffix("-v2")
    low, high = a, a + b
    known = {
        "reciprocal-power": (
            sp.exp(sp.Rational(-b * c, a)),
            lambda n: c * n * math.log(a * n / (a * n + b)),
        ),
        "exponential-power": (
            sp.exp(a * c),
            lambda n: (c * n - a) * math.log((n + a + b) / (n + b)),
        ),
        "negative-growing-power": (
            sp.exp(-b * c),
            lambda n: (a - c * n) * math.log((n + a + b) / (n + a)),
        ),
        "logarithmic-power": (
            sp.exp(a * b),
            lambda n: b * math.log(n + c) * math.log((math.log(n + c) + a) / math.log(n + c)),
        ),
        "product-of-powers": (
            sp.exp(sp.Rational(1, low) + sp.Rational(c, high)),
            lambda n: n * math.log((low * n + 1) * (high * n + c) / (low * high * n * n)),
        ),
        "exponential-difference": ((1 - sp.exp(b)) / (sp.exp(b) - sp.exp(b + c)), None),
    }
    return known[original.removeprefix("analysis1-limits-").removesuffix("-v1")]


def _record(version, seed):
    generator = engine._registry().get(version)
    task = generator.build(generator.draw(seed))
    return render(task, engine._registry()).record, task


def _check_no_glued_macro(text):
    # An interpolated letter right after \to makes a new control word (\toe).
    assert re.search(r"\\to(?=[A-Za-z])", text) is None, text


def _check_text(steps):
    assert all(step["say"] and step["latex"] for step in steps)
    assert any(step.get("rules") for step in steps)
    for text in (str(step["latex"]) for step in steps):
        _check_no_glued_macro(text)
        assert "+-" not in text and "--" not in text and "+0" not in text
        assert re.search(r"(?<![0-9.\\])1n", text) is None
        assert re.search(r"(?<![0-9])1\\log", text) is None
        assert text.count("{") == text.count("}")


def test_level_versions_and_frozen_difficulty():
    registry = engine._registry()
    assert registry.get(E_L1[0]).difficulty == 2
    assert set(E_L2) | set(E_L3) == {levels.revision(version) for version in FROZEN_DIFFICULTY}
    for version, difficulty in FROZEN_DIFFICULTY.items():
        assert registry.get(version).difficulty == difficulty
        assert registry.get(levels.revision(version)).difficulty == difficulty
        assert version not in VERSIONS and version not in STAGED
        revised = levels.revision(version)
        assert revised in VERSIONS and revised in STAGED
    assert E_L1[0] in STAGED and E_L1[0] in VERSIONS


@pytest.mark.parametrize(("p", "q", "variant"), L1_PARAMS)
def test_standard_form_every_parameter(p, q, variant):
    params = levels.EParams(seed=0, p=p, q=q, variant=variant)
    form, first, exponent = _independent_l1(p, q, variant)
    data = levels.e_standard_data(params)
    assert (data["first"], data["exponent"]) == (first, exponent)
    # Exact: the base is positive from `first` on, not before it.
    assert form(first) > 0 and (first == 1 or form(first - 1) <= 0)
    for n in (first, first + 1, first + 5):
        logged = levels.e_standard_value(params, n)
        assert math.isclose(math.exp(logged), float(form(n)), rel_tol=1e-9)
    # Numeric convergence of log a_n to the exponent.
    assert abs(levels.e_standard_value(params, 10**6) - float(exponent)) < 1e-4
    task = engine._registry().get(E_L1[0]).build(params)
    assert task.answer.expected == sp.exp(sp.Rational(exponent.numerator, exponent.denominator))
    assert rf"n\ge{first}" in task.statement
    for text in (task.statement, *(step.latex for step in task.steps)):
        _check_no_glued_macro(text)
    steps = NEW[E_L1[0]](params)
    _check_text(steps)
    visual = steps[-1]["visual"]
    for point in visual["points"]:
        n = int(point["x"])
        assert n >= first
        assert math.isclose(point["y"], math.log(float(form(n))), rel_tol=1e-9, abs_tol=1e-12)
    assert visual["paths"][0]["points"][0][1] == float(exponent)


@pytest.mark.parametrize("version", [*E_L2, *E_L3])
def test_reused_families_every_parameter(version):
    generator = engine._registry().get(version)
    for a, b, c in ABC:
        expected, log_term = _independent_reused(version, a, b, c)
        task = generator.build(generator.params(seed=0, a=a, b=b, c=c))
        assert sp.simplify(task.answer.expected - expected) == 0
        steps = REUSED[version](a, b, c)
        _check_text(steps)
        visual = steps[-1].get("visual")
        if log_term is not None:
            assert visual is not None
            for point in visual["points"]:
                assert math.isclose(point["y"], log_term(int(point["x"])), rel_tol=1e-9)
            assert math.isclose(
                visual["paths"][0]["points"][0][1], float(sp.log(expected)), rel_tol=1e-12
            )
            if version.endswith("logarithmic-power-v2"):
                # Convergence is only logarithmic: u - u^2/2 <= log(1+u) <= u with
                # u = a/log(n+c) gives 0 <= ab - log a_n <= a^2 b / (2 log(n+c)).
                n = 10**6
                gap = a * b - log_term(n)
                assert 0 <= gap <= a * a * b / (2 * math.log(n + c)) + 1e-9
            else:
                assert abs(log_term(10**6) - float(sp.log(expected))) < 1e-3
        elif version.endswith("exponential-difference-v2"):
            limit = float(expected)
            assert math.isclose(visual["paths"][0]["points"][0][1], limit, rel_tol=1e-12)
            n = 3000
            term = F((n + a) ** n - (n + a + b) ** n, (n + a + b) ** n - (n + a + b + c) ** n)
            assert abs(float(term) - limit) < 1e-2 * max(1, abs(limit))
        else:
            assert visual is None


def test_versions_replay_unchanged_and_reveal_staged_steps():
    from app.visuals.spec import solution_payload, staged_solution_version

    for seed in (0, 7, 31, 200):
        record, task = _record(E_L1[0], seed)
        assert engine.replay(record) == task
        steps = sequence_steps(record)
        assert steps is not None and len(steps) == 4
        assert solution_payload(task.steps, record)["steps"] == steps
    assert staged_solution_version(E_L1[0])
    for version in FROZEN_DIFFICULTY:
        record, task = _record(version, 3)
        assert engine.replay(record) == task
        assert sequence_steps(record) is None
        assert not staged_solution_version(version)


def test_golden_e_limit_steps_have_no_glued_macros():
    golden = json.loads(
        (Path(__file__).parent / "fixtures" / "engine_golden_v1.json").read_text(encoding="utf-8")
    )
    items = [item for version in (*E_L1, *E_L2, *E_L3) for item in golden[version]]
    assert items
    for item in items:
        for text in (item["statement"], item["answer_latex"], *(s[1] for s in item["steps"])):
            _check_no_glued_macro(text)


def test_draw_covers_every_variant():
    generator = engine._registry().get(E_L1[0])
    seen = {(d.p, d.q, d.variant) for d in map(generator.draw, range(600))}
    assert seen == set(L1_PARAMS)


def _parse(task, text):
    parsed = parse_answer_input(text, "limit_result", contract=task.answer.contract)
    return task.answer.check(parsed)


def test_answer_checks_exact_power_of_e():
    generator = engine._registry().get(E_L1[0])
    for p, q, variant in ((2, 3, 0), (3, 2, 1), (3, 2, 2), (1, 4, 3)):
        params = levels.EParams(seed=0, p=p, q=q, variant=variant)
        task = generator.build(params)
        x = levels.e_standard_data(params)["exponent"]
        assert _parse(task, f"e^({x})") == "correct"
        assert _parse(task, f"exp({x})") == "correct"
        assert _parse(task, f"e^({x + 1})") == "incorrect"
        assert _parse(task, f"{math.exp(x):.4f}") == "incorrect"


def test_bad_records_are_rejected():
    other = engine._registry().get("elementary-inverse-trig-values-v1")
    code = other.build(other.draw(0)).code
    with pytest.raises(ValueError):
        sequence_steps({"generator_version": E_L1[0], "code": code})
    with pytest.raises(ValueError):
        sequence_steps({"generator_version": E_L2[0], "code": "bad"})
