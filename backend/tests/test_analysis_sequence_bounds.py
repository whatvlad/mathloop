"""02.03 exact infimum and supremum: levels, exact answers, attainment, staged steps."""

import itertools
import math
import re
from fractions import Fraction

import pytest

from app.engine import practice as engine
from app.engine.analysis_sequence_solution import (
    BOUND_L1,
    BOUND_L2,
    BOUND_L3,
    NEW,
    STAGED,
    VERSIONS,
    sequence_steps,
)
from app.engine.generators import analysis_sequence_levels as levels
from app.engine.rendering import render
from app.math_input import parse_answer_input
from app.math_input.parser import MathInputError

# The frozen bound families are not 02.03 cells; their difficulty must never change.
FROZEN_BOUNDS = {
    "analysis1-limits-bound-trigonometric-v1": 2,
    "analysis1-limits-bound-radical-v1": 1,
    "analysis1-limits-bound-conjugate-v1": 2,
    "analysis1-limits-bound-root-exponential-v1": 3,
    "analysis1-limits-bound-geometric-sum-v1": 4,
}
LEVEL_VERSION = {1: BOUND_L1[0], 2: BOUND_L2[0], 3: BOUND_L3[0]}
F = Fraction


def _form(level, p, q, r, variant):
    """Independent exact terms of one draw."""
    sign = lambda n: 1 if n % 2 == 0 else -1  # noqa: E731
    b = r + 1
    if level == 1:
        k = p + 1
        return {
            0: lambda n: F(k * n + k * r + q, n + r),
            1: lambda n: F(k * n + k * r - q, n + r),
            2: lambda n: p + F(q, b**n),
            3: lambda n: p - F(q, b**n),
        }[variant]
    if level == 2:
        return {
            0: lambda n: p + sign(n) * F(q, n),
            1: lambda n: p + sign(n) * F(q * n, n + r),
            2: lambda n: p + sign(n) * F(q, b**n),
        }[variant]
    s, c01, c3 = p % 3 + 1, r * (p + 1), q + r - 1
    return {
        0: lambda n: s * sign(n) + F(q + r, n),
        1: lambda n: sign(n) * (q - F(c01, n)),
        2: lambda n: -sign(n) * (q - F(c01, n)),
        3: lambda n: (1 if n % 3 == 0 else F(-1, 2)) + F(c3, n),
    }[variant]


def _expected(level, p, q, r, variant):
    """Hand-derived (inf, inf attained, sup, sup attained) of one draw."""
    b = r + 1
    if level == 1:
        k = p + 1
        return {
            0: (F(k), False, k + F(q, r + 1), True),
            1: (k - F(q, r + 1), True, F(k), False),
            2: (F(p), False, p + F(q, b), True),
            3: (p - F(q, b), True, F(p), False),
        }[variant]
    if level == 2:
        return {
            0: (F(p - q), True, p + F(q, 2), True),
            1: (F(p - q), False, F(p + q), False),
            2: (p - F(q, b), True, p + F(q, b * b), True),
        }[variant]
    if variant == 0:
        s, c = p % 3 + 1, q + r
        return (F(-s), False, max(s + F(c, 2), F(c - s)), True)
    if variant in (1, 2):
        c = r * (p + 1)
        sup = (F(c - q), True) if c >= 2 * q else (F(q), False)
        inf = (q - F(c, 2), True) if c >= 4 * q else (F(-q), False)
        if variant == 2:
            inf, sup = (-sup[0], sup[1]), (-inf[0], inf[1])
        return (*inf, *sup)
    c = q + r - 1
    return (F(-1, 2), False, max(1 + F(c, 3), c - F(1, 2)), True)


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
        assert re.search(r"(?<![0-9])1\(n", text) is None


def test_level_versions_exist_and_frozen_bound_versions_are_untouched():
    registry = engine._registry()
    assert [registry.get(LEVEL_VERSION[level]).difficulty for level in (1, 2, 3)] == [2, 3, 4]
    for version, difficulty in FROZEN_BOUNDS.items():
        assert registry.get(version).difficulty == difficulty
        assert version not in VERSIONS and version not in STAGED
    assert set(levels.BOUND_VERSIONS) <= set(STAGED)


@pytest.mark.parametrize("level", [1, 2, 3])
def test_answers_are_the_exact_bounds_for_every_parameter(level):
    version = LEVEL_VERSION[level]
    generator = engine._registry().get(version)
    combos = set()
    for p, q, r, variant in itertools.product(
        range(5), range(1, 6), range(1, 6), range(levels.BOUND_LEVEL_VARIANTS[level])
    ):
        params = levels.BoundParams(seed=0, p=p, q=q, r=r, variant=variant)
        form = _form(level, p, q, r, variant)
        inf, inf_hit, sup, sup_hit = _expected(level, p, q, r, variant)
        terms = [form(n) for n in range(1, 300)]
        # Exact brute force: every term lies between the bounds, a bound is attained
        # exactly when a term equals it, and an unattained bound is approached.
        assert min(terms) >= inf and max(terms) <= sup
        assert (inf in terms, sup in terms) == (inf_hit, sup_hit)
        if not inf_hit:
            assert min(terms) - inf < F(1, 10)
        if not sup_hit:
            assert sup - max(terms) < F(1, 10)
        data = levels.bound_data(level, params)
        for n in (1, 2, 3, 7):
            assert data["value"](n) == form(n)
        assert (data["inf"], data["sup"]) == (inf, sup)
        assert (data["inf_at"] is not None, data["sup_at"] is not None) == (inf_hit, sup_hit)
        if inf_hit:
            assert form(data["inf_at"]) == inf and inf not in terms[: data["inf_at"] - 1]
        if sup_hit:
            assert form(data["sup_at"]) == sup and sup not in terms[: data["sup_at"] - 1]
        combos.add((inf_hit, sup_hit))
        answer = generator.build(params).answer
        values = answer.components[0::2] if level == 3 else answer.components
        assert [F(str(c.expected)) for c in values] == [inf, sup]
        if level == 3:
            states = [c.expected for c in answer.components[1::2]]
            assert states == [
                "attained" if inf_hit else "not_attained",
                "attained" if sup_hit else "not_attained",
            ]
        steps = NEW[version](params)
        _check_text(steps)
        assert any(step.get("rules") for step in steps)
        assert steps[-1]["latex"].count("not attained") == (not inf_hit) + (not sup_hit)
        visual = steps[-1]["visual"]
        for point in visual["points"]:
            n = int(point["x"])
            assert math.isclose(point["y"], float(form(n)), rel_tol=1e-9)
        assert [path["points"][0][1] for path in visual["paths"]] == [float(sup), float(inf)]
    if level == 3:
        assert combos == {(False, False), (False, True), (True, False), (True, True)}


def test_versions_replay_unchanged_and_reveal_staged_steps():
    from app.visuals.spec import solution_payload, staged_solution_version

    for version in levels.BOUND_VERSIONS:
        for seed in (0, 7, 31):
            record, task = _record(version, seed)
            assert engine.replay(record) == task
            steps = sequence_steps(record)
            assert steps is not None and len(steps) >= 4
            assert solution_payload(task.steps, record)["steps"] == steps
        assert staged_solution_version(version)
    for version in FROZEN_BOUNDS:
        assert not staged_solution_version(version)


def _parse(task, text):
    return task.answer.check(parse_answer_input(text, "tuple", contract=task.answer.contract))


def test_answer_checks_exact_bounds():
    for level in (1, 2):
        for seed in range(40):
            _, task = _record(LEVEL_VERSION[level], seed)
            params = engine._registry().get(LEVEL_VERSION[level]).draw(seed)
            data = levels.bound_data(level, params)
            inf, sup = data["inf"], data["sup"]
            # A bound with a non-terminating decimal, so a rounded decimal is inexact.
            if all(F(f"{float(v):.3f}") == v for v in (inf, sup)):
                continue
            assert _parse(task, f"({inf}; {sup})") == "correct"
            assert _parse(task, f"({sup}; {inf})") == "incorrect"
            assert _parse(task, f"({inf}; {sup + F(1, 1000)})") == "incorrect"
            inexact = sup if F(f"{float(sup):.3f}") != sup else inf
            rounded = f"{float(inexact):.3f}"
            text = f"({inf}; {rounded})" if inexact is sup else f"({rounded}; {sup})"
            assert _parse(task, text) == "incorrect"
            break
        else:
            pytest.fail("No draw with a fractional bound in the first 40 seeds")


def test_answer_checks_attainment():
    for seed in range(60):
        _, task = _record(BOUND_L3[0], seed)
        params = engine._registry().get(BOUND_L3[0]).draw(seed)
        data = levels.bound_data(3, params)
        inf, sup = data["inf"], data["sup"]
        state = [
            "attained" if data[key] is not None else "not_attained" for key in ("inf_at", "sup_at")
        ]
        flipped = ["not_attained" if s == "attained" else "attained" for s in state]
        assert _parse(task, f"({inf}; {state[0]}; {sup}; {state[1]})") == "correct"
        assert _parse(task, f"({inf}; {flipped[0]}; {sup}; {state[1]})") == "incorrect"
        assert _parse(task, f"({inf}; {state[0]}; {sup}; {flipped[1]})") == "incorrect"
        assert _parse(task, f"({inf - 1}; {state[0]}; {sup}; {state[1]})") == "incorrect"
        with pytest.raises(MathInputError):
            _parse(task, f"({inf}; {sup})")
        with pytest.raises(MathInputError):
            _parse(task, f"({inf}; maybe; {sup}; {state[1]})")


def test_bad_records_are_rejected():
    other = engine._registry().get("elementary-inverse-trig-values-v1")
    code = other.build(other.draw(0)).code
    with pytest.raises(ValueError):
        sequence_steps({"generator_version": BOUND_L2[0], "code": code})
    with pytest.raises(ValueError):
        sequence_steps({"generator_version": BOUND_L3[0], "code": "bad"})
