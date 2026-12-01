"""02.02 monotonicity and the relevant index range: levels, exact answers, staged steps."""

import itertools
import math
import re
from fractions import Fraction

import pytest

from app.engine import practice as engine
from app.engine.analysis_sequence_solution import (
    MONOTONE_L1,
    MONOTONE_L2,
    MONOTONE_L3,
    NEW,
    REUSED,
    STAGED,
    _answer_latex,
    sequence_steps,
)
from app.engine.generators import analysis_sequence_levels as levels
from app.engine.rendering import render
from app.math_input import parse_answer_input

# Frozen difficulty values of the reused versions; they must never change.
FROZEN_DIFFICULTY = {
    "analysis1-limits-monotone-conjugate-v1": 3,
    "analysis1-limits-monotone-ratio-v1": 4,
    "analysis1-limits-monotone-rational-v1": 3,
    "analysis1-limits-monotone-factorial-v1": 4,
}
REUSED_FORMS_V1 = {
    "analysis1-limits-monotone-conjugate-v1": lambda a, b, c, n: (
        c * (math.sqrt(n * n + 2 * b * n + b * b + a) - n)
    ),
    "analysis1-limits-monotone-ratio-v1": lambda a, b, c, n: (
        (a + b + 2) ** n / ((a + 1) ** n + c * (a + b + 1) ** n)
    ),
    "analysis1-limits-monotone-rational-v1": lambda a, b, c, n: b * n / (n * n + a * c * (a + c)),
    "analysis1-limits-monotone-factorial-v1": lambda a, b, c, n: (
        b * (a + 2) ** n / math.factorial(n + c)
    ),
}
REUSED_FORMS = {levels.revision(version): form for version, form in REUSED_FORMS_V1.items()}


def _l1_form(p, q, r, variant):
    """Independent exact terms of the L1 draw (p already reduced mod 5)."""
    forms = {
        0: lambda n: Fraction(p) - Fraction(q, n + r),
        1: lambda n: Fraction(p) + Fraction(q, n + r),
        2: lambda n: Fraction((n - r) ** 2 + p),
        3: lambda n: Fraction(p + (q + r) * n - n * n),
    }
    return forms[variant]


def _l2_form(raw_p, q, r, variant):
    base = q % 4 + 2
    if variant == 0:
        delta = (raw_p % 3 + 1) * (1 if raw_p % 2 == 0 else -1)
        return lambda n: Fraction(q * n + q * r + delta, n + r)
    if variant == 1:
        return lambda n: Fraction(base**n, n + r)
    return lambda n: Fraction(n + r, base**n)


def _brute_tail(value, horizon=80):
    """Direction and least N of the strict tail, read off exact terms up to `horizon`."""
    diffs = [value(n + 1) - value(n) for n in range(1, horizon)]
    direction = "increasing" if diffs[-1] > 0 else "decreasing"
    sign = 1 if direction == "increasing" else -1
    first = horizon - 1
    while first > 1 and sign * diffs[first - 2] > 0:
        first -= 1
    return direction, first


def _record(version: str, seed: int):
    generator = engine._registry().get(version)
    task = generator.build(generator.draw(seed))
    return render(task, engine._registry()).record, task


def _check_text(steps):
    assert all(step["say"] and step["latex"] for step in steps)
    for text in (str(step["latex"]) for step in steps):
        assert "+-" not in text and "--" not in text and "+0" not in text
        assert re.search(r"(?<![0-9.\\])1n", text) is None
        assert re.search(r"(?<![0-9])0\+", text) is None


def test_level_versions_exist_and_keep_frozen_difficulty():
    registry = engine._registry()
    for version, difficulty in FROZEN_DIFFICULTY.items():
        assert registry.get(version).difficulty == difficulty
        assert registry.get(levels.revision(version)).difficulty == difficulty
    assert registry.get(levels.MONOTONE_DIFFERENCE_VERSION).difficulty == 2
    assert registry.get(levels.MONOTONE_TRANSFORM_VERSION).difficulty == 3
    assert MONOTONE_L1 == (levels.MONOTONE_DIFFERENCE_VERSION,)
    assert set(MONOTONE_L2[1:]) | set(MONOTONE_L3) == {
        levels.revision(version) for version in FROZEN_DIFFICULTY
    }
    assert "analysis1-sequence-increment-v1" not in (*MONOTONE_L1, *MONOTONE_L2, *MONOTONE_L3)
    assert set(STAGED) & set(FROZEN_DIFFICULTY) == set()


@pytest.mark.parametrize("version", sorted(FROZEN_DIFFICULTY))
def test_v1_codes_keep_their_historical_reveal(version):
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


@pytest.mark.parametrize("level", [1, 2])
def test_new_answers_are_the_exact_least_strict_tail_for_every_parameter(level):
    version = MONOTONE_L1[0] if level == 1 else MONOTONE_L2[0]
    generator = engine._registry().get(version)
    variants = range(4) if level == 1 else range(3)
    seen = set()
    for raw_p, q, r, variant in itertools.product(range(10), range(1, 6), range(1, 6), variants):
        params = levels.SequenceParams(seed=0, p=raw_p, q=q, r=r, variant=variant)
        form = _l1_form(raw_p % 5, q, r, variant) if level == 1 else _l2_form(raw_p, q, r, variant)
        direction, first = _brute_tail(form)
        data = levels.monotone_data(level, params)
        assert (data["direction"], data["first"]) == (direction, first)
        for n in (1, 2, 7):
            assert data["value"](n) == form(n)
        task = generator.build(params)
        assert task.answer.latex().count(direction) == 1
        seen.add((direction, first))
        steps = NEW[version](params)
        _check_text(steps)
        assert steps[-1]["latex"] == _answer_latex(direction, first)
        assert any(step.get("rules") for step in steps)
        for point in steps[-1]["visual"]["points"]:
            n = int(point["x"])
            assert math.isclose(point["y"], float(form(n)), rel_tol=1e-9)
    # Both directions occur, and L1 includes thresholds beyond n = 1.
    assert {d for d, _ in seen} == {"increasing", "decreasing"}
    if level == 1:
        assert max(f for _, f in seen) >= 5


@pytest.mark.parametrize("version", [*MONOTONE_L2[1:], *MONOTONE_L3])
def test_reused_steps_match_the_frozen_answer_for_every_parameter(version):
    generator = engine._registry().get(version)
    build = REUSED[version]
    for a, b, c in itertools.product(range(1, 6), repeat=3):
        params = generator.params(seed=0, a=a, b=b, c=c)
        answer = generator.build(params).answer
        direction = answer.components[0].expected
        first = int(answer.components[1].expected)
        steps = build(a, b, c)
        assert len(steps) >= 4
        _check_text(steps)
        assert any(step.get("rules") for step in steps)
        assert steps[-1]["latex"] == _answer_latex(direction, first)
        formula = REUSED_FORMS[version]

        def value(n, a=a, b=b, c=c, formula=formula):
            return Fraction(formula(a, b, c, n))

        assert _brute_tail(value, 30) == (direction, first)
        for point in steps[-1]["visual"]["points"]:
            n = int(point["x"])
            assert math.isclose(point["y"], formula(a, b, c, n), rel_tol=1e-9)


def test_versions_replay_unchanged_and_reveal_staged_steps():
    for version in (*MONOTONE_L1, *MONOTONE_L2, *MONOTONE_L3):
        for seed in (0, 7, 31):
            record, task = _record(version, seed)
            assert engine.replay(record) == task
            steps = sequence_steps(record)
            assert steps is not None and len(steps) >= 3


def test_answer_checks_direction_and_least_index():
    for version in (*MONOTONE_L1, MONOTONE_L2[0]):
        for seed in range(60):
            record, task = _record(version, seed)
            params = engine._registry().get(version).draw(seed)
            data = levels.monotone_data(1 if version in MONOTONE_L1 else 2, params)
            if data["first"] < 2:
                continue
            direction, first = data["direction"], data["first"]
            other = "decreasing" if direction == "increasing" else "increasing"
            contract = task.answer.contract
            cases = (
                (f"({direction}; {first})", "correct"),
                (f"({direction}; {first - 1})", "incorrect"),
                (f"({direction}; {first + 1})", "incorrect"),
                (f"({other}; {first})", "incorrect"),
            )
            for text, result in cases:
                parsed = parse_answer_input(text, "tuple", contract=contract)
                assert task.answer.check(parsed) == result, text
            break
        else:
            if version in MONOTONE_L1:
                pytest.fail("No L1 draw with a threshold above 1 in the first 60 seeds")


def test_solution_payload_reveals_staged_steps_only_for_new_versions():
    from app.visuals.spec import solution_payload, staged_solution_version

    for version in (*MONOTONE_L1, MONOTONE_L2[0]):
        record, task = _record(version, 3)
        payload = solution_payload(task.steps, record)
        assert payload["steps"] == sequence_steps(record)
        assert staged_solution_version(version)
    for version in FROZEN_DIFFICULTY:
        assert not staged_solution_version(version)


def test_bad_records_are_rejected():
    other = engine._registry().get("elementary-inverse-trig-values-v1")
    code = other.build(other.draw(0)).code
    with pytest.raises(ValueError):
        sequence_steps({"generator_version": levels.MONOTONE_DIFFERENCE_VERSION, "code": code})
    with pytest.raises(ValueError):
        sequence_steps({"generator_version": MONOTONE_L3[0], "code": "bad"})
