"""02.01 limit of a rational or root sequence: levels, exact answers, staged steps."""

import itertools
import math
import re
from fractions import Fraction

import pytest
import sympy as sp

from app.engine import practice as engine
from app.engine.analysis_sequence_solution import (
    LIMIT_L1,
    LIMIT_L2,
    LIMIT_L3,
    REUSED,
    _subsequences,
    sequence_steps,
)
from app.engine.generators import analysis_sequence_levels as levels
from app.engine.rendering import render
from app.math_input import parse_answer_input

# Frozen difficulty values of the reused versions; they must never change.
FROZEN_DIFFICULTY = {
    "analysis1-limits-rational-leading-v1": 3,
    "analysis1-limits-rational-zero-v1": 2,
    "analysis1-limits-rational-growth-v1": 2,
    "analysis1-limits-conjugate-sequence-v1": 4,
    "analysis1-limits-product-radical-v1": 3,
    "analysis1-limits-radical-difference-growth-v1": 3,
}
REUSED_FORMS_V1 = {
    "analysis1-limits-rational-leading-v1": lambda a, b, c, n: sp.Rational(
        a * n**3 + b * n + c, n - (c + 1) * n**3
    ),
    "analysis1-limits-rational-zero-v1": lambda a, b, c, n: sp.Rational(a * n + b, c * n**2 + 1),
    "analysis1-limits-rational-growth-v1": lambda a, b, c, n: sp.Rational(
        (1 if (a + b + c) % 2 == 0 else -1) * a * n**2 + b, c * n + 1
    ),
    "analysis1-limits-conjugate-sequence-v1": lambda a, b, c, n: (
        sp.sqrt(n**2 + 2 * (a + b) * n + c) - sp.sqrt(n**2 + 2 * b * n)
    ),
    "analysis1-limits-product-radical-v1": lambda a, b, c, n: c * (sp.sqrt((n + a) * (n + b)) - n),
    "analysis1-limits-radical-difference-growth-v1": lambda a, b, c, n: (
        sp.sqrt(((c + 1) ** 2 + a - 3) * n**2 + b) - (c + 1) * n
    ),
}
# Section 02 issues the v2 revisions; their forms are the v1 families'.
REUSED_FORMS = {levels.revision(version): form for version, form in REUSED_FORMS_V1.items()}


def _record(version: str, seed: int) -> tuple[dict[str, object], object]:
    generator = engine._registry().get(version)
    task = generator.build(generator.draw(seed))
    return render(task, engine._registry()).record, task


def _limit_of_plot(steps: list[dict[str, object]]) -> dict[str, object]:
    visual = steps[-1]["visual"]
    assert isinstance(visual, dict)
    return visual


def test_level_versions_exist_and_keep_frozen_difficulty():
    registry = engine._registry()
    for version, difficulty in FROZEN_DIFFICULTY.items():
        assert registry.get(version).difficulty == difficulty
        assert registry.get(levels.revision(version)).difficulty == difficulty
    assert registry.get(levels.SUBSEQUENCE_VERSION).difficulty == 3
    assert set(LIMIT_L1) | set(LIMIT_L2) == {levels.revision(v) for v in FROZEN_DIFFICULTY}
    assert LIMIT_L3 == (levels.SUBSEQUENCE_VERSION,)


@pytest.mark.parametrize("version", [*LIMIT_L1, *LIMIT_L2])
def test_reused_steps_match_the_frozen_answer_for_every_parameter(version):
    """Every (a, b, c) the frozen draw can produce: the last step states the stored limit."""
    generator = engine._registry().get(version)
    build = REUSED[version]
    for a, b, c in itertools.product(range(1, 6), repeat=3):
        params = generator.params(seed=0, a=a, b=b, c=c)
        expected = generator.build(params).answer.expected
        steps = build(a, b, c)
        assert len(steps) >= 4
        assert all(step["say"] and step["latex"] for step in steps)
        assert any(step.get("rules") for step in steps)
        final = str(steps[-1]["latex"])
        if expected in (sp.oo, -sp.oo):
            assert final.endswith(r"+\infty" if expected == sp.oo else r"-\infty")
        else:
            assert final.endswith("=" + levels.frac(Fraction(str(expected))))
        # Every plotted point is a term of the sequence itself.
        formula = REUSED_FORMS[version]
        for point in _limit_of_plot(steps)["points"]:
            n = int(point["x"])
            assert math.isclose(point["y"], float(formula(a, b, c, n)), rel_tol=1e-9)
        for text in (step["latex"] for step in steps):
            assert "+-" not in text
            assert re.search(r"(?<![0-9])-?1n", str(text)) is None


def test_reused_versions_replay_unchanged_and_reveal_staged_steps():
    for version in (*LIMIT_L1, *LIMIT_L2):
        record, task = _record(version, 7)
        assert engine.replay(record) == task
        steps = sequence_steps(record)
        assert steps is not None and len(steps) >= 4


@pytest.mark.parametrize("version", sorted(FROZEN_DIFFICULTY))
def test_v1_codes_keep_their_historical_reveal(version):
    """A v1 code replays unchanged with no staged reveal; its v2 twin matches it."""
    record, task = _record(version, 7)
    assert engine.replay(record) == task
    assert sequence_steps(record) is None
    _, revised = _record(levels.revision(version), 7)
    assert (revised.statement, revised.steps, revised.answer.latex()) == (
        task.statement,
        task.steps,
        task.answer.latex(),
    )
    assert revised.code != task.code


@pytest.mark.parametrize(
    ("version", "higher_degree"),
    [(LIMIT_L1[1], "denominator"), (LIMIT_L1[2], "numerator")],
)
def test_rational_degree_comparison_fits_a_mobile_card(version, higher_degree):
    step = REUSED[version](2, 3, 4)[1]
    assert step["latex"] == "2>1"
    assert higher_degree in step["say"]


SUBSEQUENCE_FORMS = {
    0: lambda p, q, r, n: p + (-1) ** n * (sp.sqrt(n**2 + 2 * q * n) - n),
    1: lambda p, q, r, n: p + (-1) ** n * (sp.sqrt(n**2 + q) - n),
    2: lambda p, q, r, n: ((-1) ** n * q * n**2 + n) / (r * n**2 + 1),
    3: lambda p, q, r, n: (q * n + (-1) ** n * sp.sqrt(n + r)) / (n + 1),
}


def test_subsequence_limits_are_exact_for_every_parameter():
    k = sp.Symbol("k", positive=True, integer=True)
    generator = engine._registry().get(levels.SUBSEQUENCE_VERSION)
    for p, q, r, variant in itertools.product(range(5), range(1, 6), range(1, 6), range(4)):
        params = levels.SequenceParams(seed=0, p=p, q=q, r=r, variant=variant)
        data = levels.subsequence_data(params)
        form = SUBSEQUENCE_FORMS[variant]
        even = sp.limit(form(p, q, r, 2 * k).subs((-1) ** (2 * k), 1), k, sp.oo)
        odd = sp.limit(form(p, q, r, 2 * k - 1).subs((-1) ** (2 * k - 1), -1), k, sp.oo)
        assert sp.simplify(even - data["even"]) == 0
        assert sp.simplify(odd - data["odd"]) == 0
        assert data["limit"] == (even if even == odd else "does_not_exist")
        for n in (1, 2, 9, 10):
            exact = float(form(p, q, r, sp.Integer(n)))
            assert math.isclose(levels.subsequence_value(params, n), exact, rel_tol=1e-12)
        generator.build(params)  # runs the numerical self-check
        # Codes encode only the seed, so check the builder directly for this parameter set.
        steps = _subsequences(params)
        assert steps[-1]["rules"][0]["title"] == "Subsequences"
        assert "0+" not in str(steps[0]["latex"])
        final = str(steps[-1]["latex"])
        assert ("does not exist" in final) == (data["limit"] == "does_not_exist")


def test_subsequence_answer_checks_all_three_parts():
    for seed in range(40):
        record, task = _record(levels.SUBSEQUENCE_VERSION, seed)
        assert engine.replay(record) == task
        params = engine._registry().get(levels.SUBSEQUENCE_VERSION).draw(seed)
        data = levels.subsequence_data(params)
        if data["limit"] != "does_not_exist":
            continue
        even, odd = (sp.sstr(data[key]) for key in ("even", "odd"))
        correct = f"({even}; {odd}; does_not_exist)"
        wrong = f"({odd}; {even}; does_not_exist)"
        contract = task.answer.contract
        for text, result in ((correct, "correct"), (wrong, "incorrect")):
            parsed = parse_answer_input(text, "tuple", contract=contract)
            assert task.answer.check(parsed) == result
        return
    pytest.fail("No divergent draw in the first 40 seeds")


def test_solution_payload_reveals_staged_steps_only_for_the_new_version():
    from app.visuals.spec import solution_payload, staged_solution_version

    record, task = _record(levels.SUBSEQUENCE_VERSION, 3)
    payload = solution_payload(task.steps, record)
    assert payload["steps"] == sequence_steps(record)
    assert "visual" not in payload or payload["visual"] is None
    assert staged_solution_version(levels.SUBSEQUENCE_VERSION)
    for version in (*LIMIT_L1, *LIMIT_L2):
        assert staged_solution_version(version)


def test_other_versions_and_bad_records():
    assert sequence_steps({"generator_version": "another-version"}) is None
    other = engine._registry().get("elementary-inverse-trig-values-v1")
    code = other.build(other.draw(0)).code
    with pytest.raises(ValueError):
        sequence_steps({"generator_version": levels.SUBSEQUENCE_VERSION, "code": code})
    with pytest.raises(ValueError):
        sequence_steps({"generator_version": LIMIT_L1[0], "code": "bad"})
