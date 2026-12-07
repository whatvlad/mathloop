"""Analysis exercise types in production practice.

The production mapping, prepared pools, prompt graphs and staged solutions must
equal the local preview's for every offered (type, level).
"""

import secrets
import types
from collections import Counter

import pytest
import sympy as sp
from fastapi.testclient import TestClient

import local_analysis_preview as preview
from app.api import codes as code_api
from app.engine import catalogue, opening, practice
from app.engine.answers.computational import LimitAnswer, OrderedAnswer
from app.engine.codes import parse_code
from app.engine.topics import analysis_exercises
from app.engine.topics.analysis_exercises import EXERCISES, PER_VERSION
from app.engine.topics.catalogue import topics
from app.visuals.spec import solution_payload

OFFERED = [
    (topic, exercise, level, versions)
    for topic, exercises in EXERCISES.items()
    for exercise, levels in exercises.items()
    for level, versions in sorted(levels.items())
]
PREPARED = [
    (topic, exercise, level, version)
    for topic, exercise, level, versions in OFFERED
    for version in versions
]
PREVIEW_TYPES = set(preview.Generate.model_fields["exerciseType"].annotation.__args__[0].__args__)
PREVIEW_PREPARED = [item for item in PREPARED if item[1] in PREVIEW_TYPES]
client = TestClient(preview.app)


def test_every_preview_type_and_level_is_offered_in_order() -> None:
    assert len(OFFERED) == (27 + 4 + 5 + 3 + 6 + 9 + 6) * 3
    offered_types = {exercise for exercises in EXERCISES.values() for exercise in exercises}
    assert offered_types == PREVIEW_TYPES
    assert list(EXERCISES["exponential-and-logarithmic"]) == [
        "exp-equations",
        "exp-inequalities",
        "log-values",
        "log-equations",
        "log-inequalities",
    ]
    assert list(EXERCISES["trigonometric-functions"]) == ["trig-equations", "trig-square"]
    assert list(EXERCISES["functions-and-sequences"])[:7] == [
        "function-composition",
        "function-range",
        "absolute-range",
        "composed-range",
        "inverse-quadratic",
        "inverse-semicircle",
        "domain-mixed",
    ]
    registered = set(practice._registry().versions())
    assert analysis_exercises.all_versions() <= registered


def _preview(
    monkeypatch: pytest.MonkeyPatch, topic: str, exercise: str, level: int, version: str, seed: int
) -> tuple[dict[str, object], dict[str, object], tuple[str, ...] | None]:
    """The preview's problem and solution for exactly this version and seed."""
    offered: list[tuple[str, ...]] = []

    def choice(sequence: tuple[str, ...]) -> str:
        offered.append(tuple(sequence))
        return version

    monkeypatch.setattr(
        preview,
        "secrets",
        types.SimpleNamespace(
            choice=choice, randbelow=lambda _upper: seed, token_urlsafe=secrets.token_urlsafe
        ),
    )
    with preview._lock:
        preview._requests.clear()
    response = client.post(
        "/analysis-preview/problems",
        json={"topic": topic, "level": level, "exerciseType": exercise},
    )
    assert response.status_code == 200, response.text
    public = response.json()
    solution = client.post(f"/analysis-preview/problems/{public['id']}/solution").json()
    return public, solution, offered[0] if offered else None


@pytest.mark.parametrize(("topic", "exercise", "level", "version"), PREPARED)
def test_production_matches_the_preview(
    monkeypatch: pytest.MonkeyPatch, topic: str, exercise: str, level: int, version: str
) -> None:
    problem = next(
        p for p in practice.exercise_pool(topic, level) if p.generator_version == version
    )
    issued = problem.issued()
    seed = parse_code(problem.code, practice._registry()).seed
    public, solution, offered = _preview(monkeypatch, topic, exercise, level, version, seed)
    versions = analysis_exercises.versions(topic, exercise, level)
    # The preview draws from the same version set; without a choice it has one version,
    # and the same seed then gives the same statement only for the same version.
    assert offered == versions or (offered is None and versions == (version,))
    assert public["statement"] == issued.statement
    projection = practice.problem_projection(issued.record)
    for field in ("promptVisual", "answerInput", "selfReview"):
        assert public.get(field) == projection.get(field), field
    assert public.get("statementVisual") == issued.statement_visual
    produced = solution_payload(issued.steps, issued.record)
    assert produced["steps"] == solution["steps"]
    assert produced.get("visual") == solution.get("visual")


@pytest.mark.parametrize("level", [1, 2, 3])
@pytest.mark.parametrize("topic", list(EXERCISES))
def test_every_version_has_prepared_problems(topic: str, level: int) -> None:
    counts = Counter(p.generator_version for p in practice.exercise_pool(topic, level))
    expected = analysis_exercises.cell_versions(topic, level)
    assert set(counts) == set(expected)
    assert set(counts.values()) == {PER_VERSION}


@pytest.mark.parametrize(("topic", "exercise", "level", "versions"), OFFERED)
def test_selection_draws_each_version_evenly(
    topic: str, exercise: str, level: int, versions: tuple[str, ...]
) -> None:
    drawn = Counter()
    for seed in range(len(versions) * 4):
        issued = practice.issue(topic, level, seed, exercise_mode=exercise)
        drawn[issued.record["generator_version"]] += 1
        assert issued.record["code"] in catalogue.exercise_codes()
    assert set(drawn) == set(versions) and len(set(drawn.values())) == 1


def test_selection_avoids_recent_problems() -> None:
    topic, exercise, level = "functions-and-sequences", "domain-quartic", 2
    prepared = [p.issued().record for p in practice.exercise_pool(topic, level)]
    version = analysis_exercises.versions(topic, exercise, level)[0]
    own = [record for record in prepared if record["generator_version"] == version]
    recent = tuple(own[1:])
    for seed in range(8):
        assert (
            practice.issue(topic, level, seed, recent=recent, exercise_mode=exercise).record
            == (own[0])
        )
    # Everything recent: the whole version set is offered again.
    assert practice.issue(topic, level, 0, recent=tuple(own), exercise_mode=exercise).record in own


@pytest.mark.parametrize(
    ("topic", "level", "exercise"),
    [
        ("functions-and-sequences", 4, "domain-quartic"),
        ("functions-and-sequences", 1, "trig-square"),
        ("trigonometric-functions", 1, "log-values"),
        ("exponential-and-logarithmic", 2, "domain-mixed"),
        ("logic-and-propositions", 1, "trig-square"),
        ("trigonometric-functions", 1, "unknown"),
    ],
)
def test_invalid_selection_is_rejected(topic: str, level: int, exercise: str) -> None:
    with pytest.raises(ValueError):
        practice.issue(topic, level, 0, exercise_mode=exercise)


@pytest.mark.parametrize("topic", list(EXERCISES))
def test_default_draws_never_return_exercise_only_problems(topic: str) -> None:
    prepared = catalogue.exercise_codes()
    for level in topics()[topic].levels:
        assert not {p.code for p in practice.pool(topic, level)} & prepared.keys()
        for seed in range(200):
            assert practice.issue(topic, level, seed).record["code"] not in prepared


def test_exercise_mode_only_for_prepared_problems_of_one_type() -> None:
    unique = analysis_exercises.unique_types()
    assert unique["analysis-denroot-basic-v1"] == "domain-quotient"
    assert unique["elementary-trig-linearization-square-v1"] == "trig-square"
    for shared in (
        "elementary-domain-root-rational-v1",
        "elementary-domain-quadratic-rational-v1",
        "analysis-rational-three-v1",
        "elementary-domain-arcsin-square-v1",
    ):
        assert shared not in unique
    for topic, exercise, level, version in PREPARED:
        record = (
            next(p for p in practice.exercise_pool(topic, level) if p.generator_version == version)
            .issued()
            .record
        )
        settings = practice.public_settings(record)
        if version in unique:
            assert settings == {"exerciseMode": exercise}
        else:
            assert settings == {}
    # A default draw of the same version keeps its payload unchanged.
    default = next(
        p
        for p in practice.pool("trigonometric-functions", 2)
        if p.generator_version == "elementary-trig-linearization-square-v1"
    )
    assert practice.public_settings(default.issued().record) == {}


@pytest.mark.parametrize(
    ("topic", "level", "version"),
    [
        ("functions-and-sequences", 4, "elementary-inverse-semicircle-branch-v1"),
        ("functions-and-sequences", 3, "elementary-inverse-quadratic-branch-v1"),
        ("trigonometric-functions", 5, "elementary-trig-equation-cos-mixed-v1"),
        ("functions-and-sequences", 3, "elementary-composition-reciprocal-square-v1"),
    ],
)
def test_default_draws_of_shared_versions_keep_their_payloads(
    topic: str, level: int, version: str
) -> None:
    default = next(p for p in practice.pool(topic, level) if p.generator_version == version)
    issued = default.issued()
    assert not practice.prepared_exercise(issued.record)
    assert "promptVisual" not in practice.problem_projection(issued.record)
    prepared = next(
        p
        for cell in catalogue.load().exercise_cells
        for p in cell.problems
        if p.generator_version == version
    ).issued()
    assert practice.prepared_exercise(prepared.record)
    assert "promptVisual" in practice.problem_projection(prepared.record)


def test_topics_listing_is_in_preview_order() -> None:
    listed = analysis_exercises.offered("trigonometric-functions")
    assert listed == [
        {"slug": "trig-equations", "levels": [1, 2, 3]},
        {"slug": "trig-square", "levels": [1, 2, 3]},
    ]
    sequences = analysis_exercises.offered("functions-and-sequences")
    assert len(sequences) == 20 + 4
    assert [exercise["slug"] for exercise in sequences[-4:]] == [
        "sequence-limits",
        "sequence-monotonicity",
        "sequence-bounds",
        "sequence-e-limits",
    ]
    assert analysis_exercises.offered("limits-and-continuity") == [
        {"slug": "limit-finite-point", "levels": [1, 2, 3]},
        {"slug": "limit-infinity", "levels": [1, 2, 3]},
        {"slug": "limit-standard", "levels": [1, 2, 3]},
        {"slug": "limit-one-sided", "levels": [1, 2, 3]},
        {"slug": "limit-parameters", "levels": [1, 2, 3]},
        {"slug": "continuity-classification", "levels": [1, 2, 3]},
        {"slug": "straight-line-asymptotes", "levels": [1, 2, 3]},
        {"slug": "root-approximation", "levels": [1, 2, 3]},
    ]
    assert analysis_exercises.offered("vectors") == []


def test_finite_point_limit_type_has_three_registered_levels() -> None:
    versions = {
        level: analysis_exercises.versions("limits-and-continuity", "limit-finite-point", level)
        for level in (1, 2, 3)
    }
    assert versions == {
        1: ("analysis1-limits-finite-heine-limit-v1",),
        2: ("analysis1-limits-rational-cancellation-v1",),
        3: ("analysis1-limits-radical-cancellation-v1",),
    }
    for _level, choices in versions.items():
        assert len(choices) == 1
        generator = practice._registry().get(choices[0])
        task = generator.build(generator.draw(0))
        assert task.generator_version == choices[0]
        assert task.steps
        assert generator.solution_visual(generator.draw(0))["kind"] == "plot2d"


def test_derivative_applications_section_has_all_nine_types_at_three_levels() -> None:
    expected = [
        "tangent-normal-line",
        "monotonicity-intervals",
        "local-extrema",
        "global-extrema",
        "convexity-inflections",
        "mean-value-theorem",
        "lhopital-limits",
        "applied-optimization",
        "related-rates",
    ]
    offered = list(EXERCISES["differential-calculus"])
    assert offered[-len(expected) :] == expected
    assert all(
        analysis_exercises.versions("differential-calculus", exercise, level)
        for exercise in expected
        for level in (1, 2, 3)
    )


def test_derivative_application_issuance_uses_registered_versions_and_public_contracts() -> None:
    from test_engine_elementary import source as elementary_source

    from app.math_input import parse_answer_input

    def answer_source(answer: object) -> str:
        if isinstance(answer, LimitAnswer):
            if answer.expected == sp.oo:
                return "inf"
            if answer.expected == -sp.oo:
                return "-inf"
            if answer.expected == "does_not_exist":
                return "does_not_exist"
            return str(answer.expected).replace("**", "^").replace("E", "e")
        if isinstance(answer, OrderedAnswer):
            return "(" + ";".join(answer_source(component) for component in answer.components) + ")"
        return elementary_source(answer).replace("E", "e").replace("log(", "ln(")

    for exercise in list(EXERCISES["differential-calculus"])[-9:]:
        for level in (1, 2, 3):
            version = analysis_exercises.versions("differential-calculus", exercise, level)[0]
            issued = practice.issue("differential-calculus", level, 0, exercise_mode=exercise)
            assert issued.record["generator_version"] == version
            public = practice.problem_projection(issued.record)
            assert "answerInput" in public
            assert not {"answer", "expected", "parameters", "generator", "record"} & public.keys()
            answer = practice.replay(issued.record).answer
            try:
                tree = parse_answer_input(
                    answer_source(answer),
                    practice.input_kind(issued.record),
                    practice.input_variables(issued.record),
                    contract=practice.input_contract(issued.record),
                )
            except Exception as exc:
                raise AssertionError(f"{exercise} level {level}: {answer_source(answer)}") from exc
            assert practice.check(issued.record, tree) == "correct"


def test_finite_point_limit_preview_reveals_its_solution(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(preview.engine, "problem_projection", lambda record: {})
    response = client.post(
        "/analysis-preview/problems",
        json={"topic": "limits-and-continuity", "level": 2, "exerciseType": "limit-finite-point"},
    )
    assert response.status_code == 200
    problem = response.json()
    assert problem["topic"] == "limits-and-continuity"
    assert problem["level"] == 2
    solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution", json={})
    assert solution.status_code == 200
    assert len(solution.json()["steps"]) >= 2


def test_limit_at_infinity_type_selects_three_levels() -> None:
    versions = {
        level: analysis_exercises.versions("limits-and-continuity", "limit-infinity", level)
        for level in (1, 2, 3)
    }
    assert versions == {
        1: ("analysis1-limits-infinity-power-quotient-v1",),
        2: ("analysis1-limits-infinity-radical-cancellation-v1",),
        3: ("analysis1-limits-infinity-growth-hierarchy-v1",),
    }
    for choices in versions.values():
        generator = practice._registry().get(choices[0])
        assert generator.solution_visual(generator.draw(123))["kind"] == "plot2d"


def test_standard_special_limit_type_has_three_registered_levels() -> None:
    versions = {
        level: analysis_exercises.versions("limits-and-continuity", "limit-standard", level)
        for level in (1, 2, 3)
    }
    assert versions == {
        1: ("analysis1-limits-standard-sine-ratio-v1",),
        2: ("analysis1-limits-tangent-ratio-v1",),
        3: ("analysis1-limits-standard-variable-power-v1",),
    }


def test_one_sided_limit_type_has_three_registered_levels() -> None:
    versions = {
        level: analysis_exercises.versions("limits-and-continuity", "limit-one-sided", level)
        for level in (1, 2, 3)
    }
    assert versions == {
        1: ("analysis1-limits-one-sided-absolute-sign-v1",),
        2: ("analysis1-limits-one-sided-piecewise-branches-v1",),
        3: ("analysis1-limits-one-sided-limit-classification-v1",),
    }
    for choices in versions.values():
        generator = practice._registry().get(choices[0])
        assert generator.solution_visual(generator.draw(123))["kind"] == "plot2d"


def test_parameter_limit_type_has_three_registered_levels() -> None:
    versions = {
        level: analysis_exercises.versions("limits-and-continuity", "limit-parameters", level)
        for level in (1, 2, 3)
    }
    assert versions == {
        1: ("analysis1-limits-parameter-remove-pole-v1",),
        2: ("analysis1-limits-parameter-match-branches-v1",),
        3: ("analysis1-limits-parameter-classification-v1",),
    }
    generator = practice._registry().get(versions[3][0])
    task = generator.build(generator.draw(123))
    assert task.answer.contract.labels == (
        "Values of m with a finite limit",
        "Values of m with limit positive infinity",
        "Values of m with limit negative infinity",
        "Values of m with no limit",
    )
    assert len(task.answer.components) == 4
    branch_generator = practice._registry().get(versions[2][0])
    assert branch_generator.solution_visual(branch_generator.draw(123))["kind"] == "plot2d"


def _code(version: str) -> str:
    """A permanent code of this version that was never prepared."""
    generator = practice._registry().get(version)
    for seed in range(1000, 1100):
        try:
            return generator.build(generator.draw(seed)).code
        except ValueError:
            continue
    raise AssertionError(f"No buildable seed for {version}")


@pytest.mark.parametrize(
    ("version", "cell"),
    [
        ("analysis-denroot-basic-v1", ("functions-and-sequences", 1)),
        # Shared by two types: it opens where the first listed type offers it.
        ("analysis-rational-three-v1", ("functions-and-sequences", 3)),
        ("analysis-function-range-2-v2", ("functions-and-sequences", 2)),
        ("analysis-trig-equations-basic-v1", ("trigonometric-functions", 1)),
    ],
)
def test_exercise_only_codes_open(version: str, cell: tuple[str, int]) -> None:
    code = _code(version)
    assert code not in catalogue.exercise_codes()
    opened = opening.rebuild(code)
    assert (opened.topic, opened.difficulty) == cell
    assert opened.problem.code == code


def test_prepared_codes_open_in_their_cell_without_the_worker(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def no_worker(_code: str) -> bytes:
        raise AssertionError("a prepared exercise needs no worker")

    monkeypatch.setattr(code_api, "open_problem_code", no_worker)
    code_api._opened.cache_clear()
    try:
        # A default version prepared at another level opens where it was issued.
        problem = next(
            p
            for p in practice.exercise_pool("exponential-and-logarithmic", 1)
            if p.generator_version == "elementary-exponential-product-inequality-v1"
        )
        opened = code_api._opened(problem.code)
        assert (opened.topic, opened.difficulty) == ("exponential-and-logarithmic", 1)
        assert opened.problem == problem
        assert catalogue.lookup(problem.issued().record) == problem.issued()
    finally:
        code_api._opened.cache_clear()


def test_catalogue_validates_exercise_cells() -> None:
    entries = {"trigonometric-functions": topics()["trigonometric-functions"]}
    built = catalogue.build(entries, practice._registry(), pool_size=2)
    assert [(cell.topic, cell.level) for cell in built.exercise_cells] == [
        ("trigonometric-functions", level) for level in (1, 2, 3)
    ]
    assert all(len(cell.problems) == 2 * 2 for cell in built.exercise_cells)
    assert not {p.code for c in built.cells for p in c.problems} & {
        p.code for c in built.exercise_cells for p in c.problems
    }
    missing = built.model_copy(update={"exercise_cells": built.exercise_cells[:2]})
    with pytest.raises(ValueError, match="Exercise cells"):
        missing.validate_cells(entries, practice._registry())
    first = built.exercise_cells[0]
    short = built.model_copy(
        update={
            "exercise_cells": (
                first.model_copy(update={"problems": first.problems[1:]}),
                *built.exercise_cells[1:],
            )
        }
    )
    with pytest.raises(ValueError, match="Incomplete exercise pool"):
        short.validate_cells(entries, practice._registry())
    # Other topics need no exercise cells.
    vectors = {"logic-and-propositions": topics()["logic-and-propositions"]}
    assert catalogue.build(vectors, practice._registry(), pool_size=1).exercise_cells == ()


@pytest.mark.parametrize(("topic", "exercise", "level", "version"), PREPARED)
def test_prepared_answers_check_exactly(
    topic: str, exercise: str, level: int, version: str
) -> None:
    from test_engine_analysis_limits import different_source
    from test_engine_elementary import source
    from test_engine_elementary_api import wrong

    from app.engine.answers.antiderivative import AntiderivativeAnswer
    from app.math_input import parse_answer_input

    record = (
        next(p for p in practice.exercise_pool(topic, level) if p.generator_version == version)
        .issued()
        .record
    )

    def check(text: str) -> str:
        tree = parse_answer_input(
            text,
            practice.input_kind(record),
            practice.input_variables(record),
            contract=practice.input_contract(record),
        )
        return practice.check(record, tree)

    # Section 02 limits: an infinite or missing limit is typed as its state, a
    # finite one as an exact expression; limits may sit inside ordered answers.
    states = {sp.oo: "inf", -sp.oo: "-inf", "does_not_exist": "does_not_exist"}

    def limit_source(answer) -> str:
        if isinstance(answer, AntiderivativeAnswer):
            return str(answer.primitive).replace("**", "^").replace("log(", "ln(") + "+C"
        if isinstance(answer, LimitAnswer):
            if answer.expected in states:
                return states[answer.expected]
            return str(answer.expected).replace("**", "^").replace("E", "e")
        if isinstance(answer, OrderedAnswer):
            return "(" + ";".join(map(limit_source, answer.components)) + ")"
        return source(answer)

    def limit_wrong(answer) -> str:
        if isinstance(answer, AntiderivativeAnswer):
            return limit_source(answer).replace("+C", "+x+C")
        if isinstance(answer, LimitAnswer):
            right = limit_source(answer)
            return "0" if answer.expected in states else f"({right})+1"
        if isinstance(answer, OrderedAnswer):
            first, *rest = answer.components
            return "(" + ";".join([limit_wrong(first), *map(limit_source, rest)]) + ")"
        return wrong(answer)

    answer = practice.replay(record).answer
    if isinstance(answer, LimitAnswer):
        # A finite limit rejects every state; an infinite one rejects the others.
        for state in set(states.values()) - {limit_source(answer)}:
            assert check(state) == "incorrect"
    if answer.kind == "expression":
        text = str(answer.expected).replace("**", "^").replace("E", "e")
        right, incorrect = text, f"({text})+1"
    elif topic == "limits-and-continuity":
        right, incorrect = limit_source(answer), different_source(answer)
    else:
        right, incorrect = limit_source(answer), limit_wrong(answer)
    assert check(right) == "correct"
    assert check(incorrect) != "correct"
    if isinstance(answer, (LimitAnswer, OrderedAnswer)):
        assert check(incorrect) == "incorrect"
