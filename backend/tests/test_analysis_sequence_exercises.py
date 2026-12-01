"""Section 02 numeric sequences as selectable exercise types (02.01 to 02.04).

The shared Topic 01 tests (`test_engine_analysis_exercise_selection.py`) already
compare every offered (type, level) with the local preview. These checks pin what
is specific to section 02: the matrix order, the level-to-version mapping, the
unchanged frozen versions and the staged reveal of prepared problems only.
"""

import pytest
from fastapi.testclient import TestClient

import local_analysis_preview as preview
from app.engine import analysis_sequence_solution as solution
from app.engine import practice
from app.engine.generators.analysis_limits import generators as limit_generators
from app.engine.topics import analysis_exercises
from app.engine.topics.catalogue import topics
from app.visuals.spec import solution_payload

TOPIC = "functions-and-sequences"
TYPES = {
    "sequence-limits": (solution.LIMIT_L1, solution.LIMIT_L2, solution.LIMIT_L3),
    "sequence-monotonicity": (solution.MONOTONE_L1, solution.MONOTONE_L2, solution.MONOTONE_L3),
    "sequence-bounds": (solution.BOUND_L1, solution.BOUND_L2, solution.BOUND_L3),
    "sequence-e-limits": (solution.E_L1, solution.E_L2, solution.E_L3),
}
PREPARED = [
    (exercise, level, version)
    for exercise, levels in TYPES.items()
    for level, versions in enumerate(levels, start=1)
    for version in versions
]
# The frozen versions keep the difficulty of their default topic cell.
FROZEN_DIFFICULTY = {
    "analysis1-limits-rational-leading-v1": 3,
    "analysis1-limits-rational-zero-v1": 2,
    "analysis1-limits-rational-growth-v1": 2,
    "analysis1-limits-conjugate-sequence-v1": 4,
    "analysis1-limits-product-radical-v1": 3,
    "analysis1-limits-radical-difference-growth-v1": 3,
    "analysis1-limits-monotone-conjugate-v1": 3,
    "analysis1-limits-monotone-ratio-v1": 4,
    "analysis1-limits-monotone-rational-v1": 3,
    "analysis1-limits-monotone-factorial-v1": 4,
    "analysis1-limits-reciprocal-power-v1": 3,
    "analysis1-limits-exponential-power-v1": 4,
    "analysis1-limits-negative-growing-power-v1": 4,
    "analysis1-limits-logarithmic-power-v1": 5,
    "analysis1-limits-product-of-powers-v1": 5,
    "analysis1-limits-exponential-difference-v1": 5,
}
client = TestClient(preview.app)


def _prepared(level: int, version: str) -> dict[str, object]:
    problem = next(
        p for p in practice.exercise_pool(TOPIC, level) if p.generator_version == version
    )
    return problem.issued().record


def test_types_follow_the_matrix_after_topic_01() -> None:
    listed = list(analysis_exercises.EXERCISES[TOPIC])
    assert listed[-4:] == list(TYPES)
    assert listed.index("sequence-limits") == len(listed) - 4
    for exercise, levels in TYPES.items():
        assert analysis_exercises.EXERCISES[TOPIC][exercise] == dict(enumerate(levels, start=1))
        assert preview.SEQUENCE_EXERCISES[exercise] == dict(enumerate(levels, start=1))
    assert {version for _, _, version in PREPARED} == solution.VERSIONS


def test_every_sequence_version_belongs_to_one_type() -> None:
    unique = analysis_exercises.unique_types()
    for exercise, _level, version in PREPARED:
        assert unique[version] == exercise


def test_frozen_versions_keep_their_default_cell_and_difficulty() -> None:
    frozen = {g.version: g for g in limit_generators() if g.version in FROZEN_DIFFICULTY}
    assert set(frozen) == set(FROZEN_DIFFICULTY)
    for version, difficulty in FROZEN_DIFFICULTY.items():
        assert (frozen[version].topic, frozen[version].difficulty) == (TOPIC, difficulty)
        assert any(c.generator == version for c in topics()[TOPIC].levels[difficulty])
    # The new versions stay out of the default draws.
    default = {c.generator for choices in topics()[TOPIC].levels.values() for c in choices}
    assert not (solution.VERSIONS - set(FROZEN_DIFFICULTY)) & default


@pytest.mark.parametrize(("exercise", "level", "version"), PREPARED)
def test_prepared_problems_reveal_the_staged_steps(exercise: str, level: int, version: str) -> None:
    record = _prepared(level, version)
    assert practice.public_settings(record) == {"exerciseMode": exercise}
    assert "promptVisual" not in practice.problem_projection(record)
    issued = practice.replay(record)
    payload = solution_payload(issued.steps, record)
    assert payload["steps"] == solution.sequence_steps(record)
    assert "visual" not in payload
    assert any(step.get("visual") for step in payload["steps"])


@pytest.mark.parametrize("version", sorted(FROZEN_DIFFICULTY))
def test_default_draws_of_frozen_versions_keep_their_reveal(version: str) -> None:
    level = FROZEN_DIFFICULTY[version]
    default = next(p for p in practice.pool(TOPIC, level) if p.generator_version == version)
    issued = default.issued()
    assert not practice.prepared_exercise(issued.record)
    assert practice.public_settings(issued.record) == {}
    assert solution_payload(issued.steps, issued.record)["steps"] == list(issued.steps)


@pytest.mark.parametrize(
    "body",
    [
        {"topic": TOPIC, "level": 4, "exerciseType": "sequence-limits"},
        {"topic": "trigonometric-functions", "level": 1, "exerciseType": "sequence-bounds"},
        {"topic": "exponential-and-logarithmic", "level": 2, "exerciseType": "sequence-e-limits"},
    ],
)
def test_the_preview_rejects_a_sequence_type_outside_its_cell(body: dict[str, object]) -> None:
    with preview._lock:
        preview._requests.clear()
    response = client.post("/analysis-preview/problems", json=body)
    assert response.status_code == 422, response.text


@pytest.mark.parametrize("level", [4, 5])
def test_sequence_types_are_rejected_above_level_three(level: int) -> None:
    for exercise in TYPES:
        with pytest.raises(ValueError):
            practice.issue(TOPIC, level, 0, exercise_mode=exercise)
