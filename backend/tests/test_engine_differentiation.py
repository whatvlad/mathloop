"""#195: full derivative curriculum, exact variable metadata, archive and workers."""

import sys
from types import FrameType
from typing import Any

import pytest
from engine_fixtures import PUBLISHED_TOPICS
from test_engine_analysis_limits import different_source
from test_engine_analysis_limits import source as limit_source

from app.api import practice
from app.engine import practice as engine
from app.engine.answers.expression import ExpressionAnswer
from app.engine.blocks.differentiation import partial
from app.engine.generators.differentiation import PartialDerivatives, SingleDerivatives
from app.math_input import parse_answer_input, parse_math_input
from app.math_input.contracts import COMPUTATIONAL_KINDS
from app.services import archive
from app.services.math_worker import check_answer, record_variables

CASES = [(slug, level) for slug in ("derivatives", "partial-derivatives") for level in range(1, 6)]


def computational(record: dict[str, object]) -> bool:
    return engine.input_kind(record) in COMPUTATIONAL_KINDS


def answer_text(record: dict[str, object]) -> str:
    answer = engine.replay(record).answer
    if computational(record):
        # #312 shares the partial-derivatives pools with Analysis 2 versions whose
        # grammar is an input contract (tuples, formulas), not record variables.
        return limit_source(answer)
    return str(answer.expected).replace("**", "^").replace("E", "e").replace("Abs", "abs")


def partial_record(level: int) -> dict[str, object]:
    """The first practice-partial-v1 record of a level's pool (#312 mixed Analysis 2 in)."""
    return next(
        p.issued().record
        for p in engine.pool("partial-derivatives", level)
        if p.generator_version == PartialDerivatives.version
    )


def assert_checks_exactly(record: dict[str, object]) -> None:
    variables = record_variables(record)
    assert set(record) == {"generator_version", "code"}
    if computational(record):
        # The grammar lives in the trusted contract; no record variables are declared.
        assert variables is None and engine.input_contract(record) is not None
    elif record["generator_version"] == PartialDerivatives.version:
        assert variables

    def parse(value: str):
        return parse_answer_input(
            value, engine.input_kind(record), variables, contract=engine.input_contract(record)
        )

    text = answer_text(record)
    assert engine.check(record, parse(text)) == "correct"
    if computational(record):
        wrong = different_source(engine.replay(record).answer)
    else:
        wrong = f"({text}) + 1"
    assert engine.check(record, parse(wrong)) == "incorrect"


@pytest.mark.parametrize("slug,level", CASES)
def test_each_derivative_cell_checks_with_its_exact_declared_variables(
    slug: str, level: int
) -> None:
    entry, old = engine.ENGINE_TOPICS[slug], PUBLISHED_TOPICS[slug]
    assert (tuple(entry.levels), entry.mixed_weight, entry.space_cm) == (
        old.levels,
        old.mixed_weight,
        old.space_cm,
    )
    issued = engine.issue(slug, level, seed=195)
    assert_checks_exactly(issued.record)
    if slug == "partial-derivatives":
        # Every level still offers the code-declared variable grammar.
        assert_checks_exactly(partial_record(level))
    assert archive.is_archived(slug, {"generator_version": "legacy"})
    assert not archive.is_archived(slug, issued.record)
    assert practice.capacity(slug, level) == 64
    assert slug in practice.mixed_topics("derivatives", level, worksheet=True)[0]


def test_code_derived_variable_metadata_calls_no_sympy_and_returns_fresh_mappings() -> None:
    records = [partial_record(level) for level in range(1, 6)]
    calls = []

    def profile(frame: FrameType, event: str, _arg: Any) -> None:
        if event == "call" and frame.f_globals.get("__name__", "").startswith("sympy"):
            calls.append(frame.f_code.co_name)

    previous = sys.getprofile()
    engine._registry.cache_clear()
    sys.setprofile(profile)
    try:
        mappings = [record_variables(record) for record in records]
    finally:
        sys.setprofile(previous)
    assert not calls and all(mappings)
    for record, mapping in zip(records, mappings, strict=True):
        original = dict(mapping)
        mapping.clear()
        assert record_variables(record) == original


def test_partial_positive_domain_and_theta_grammar_are_unchanged() -> None:
    form = partial.PartialForm(template="logarithm_factor", coefficient=1)
    data = form.evaluate()
    answer = ExpressionAnswer(data.answer, data.variables)
    assert data.variables == {"x": "real", "y": "positive"}
    assert answer.check(parse_math_input("ln(y^2)/2", data.variables)) == "correct"
    record = partial_record(4)
    variables = record_variables(record)
    assert variables is not None
    assert variables["r"] == "positive" and variables["theta"] == "real"
    assert (
        engine.check(
            record, parse_math_input(answer_text(record).replace("theta", "\u03b8"), variables)
        )
        == "correct"
    )


@pytest.mark.parametrize(
    "generator", [SingleDerivatives(), PartialDerivatives()], ids=lambda g: g.version
)
def test_derivative_drawn_parameters_replay_through_json(generator: Any) -> None:
    params = generator.draw(195)
    assert generator.build(
        generator.params.model_validate_json(params.model_dump_json())
    ) == generator.build(params)


@pytest.mark.skipif(sys.platform != "linux", reason="Linux resource limits")
@pytest.mark.parametrize("slug,level", CASES)
def test_every_derivative_level_checks_in_the_limited_worker(slug: str, level: int) -> None:
    records = [engine.issue(slug, level, seed=195).record]
    if slug == "partial-derivatives":
        records.append(partial_record(level))
    for record in records:
        assert check_answer(answer_text(record), record).result == "correct"
