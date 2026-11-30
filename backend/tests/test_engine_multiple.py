"""#194: exact multiple integrals, retained geometry, codes, archive and workers."""

import sys

import pytest
from engine_fixtures import PUBLISHED_TOPICS
from test_engine_analysis_limits import different_source
from test_engine_analysis_limits import source as limit_source

from app.api import practice
from app.engine import practice as engine
from app.engine.blocks.multiple.form import MultipleForm
from app.engine.generators.analysis_limits import generators as limit_generators
from app.engine.generators.multiple import DoubleIntegrals, TripleIntegrals
from app.math_input import parse_answer_input, parse_math_input
from app.services import archive
from app.services.math_worker import check_answer
from app.visuals.spec import build_visual

CASES = [
    (slug, level) for slug in ("double-integrals", "triple-integrals") for level in range(1, 6)
]


# Since #312 the double-integral cells also serve the Analysis 2 families, whose
# exact answers may be ordered (reversed limits) and whose region is a plot2d.
ANALYSIS_VERSIONS = frozenset(generator.version for generator in limit_generators())


def is_analysis(record: dict[str, object]) -> bool:
    return record["generator_version"] in ANALYSIS_VERSIONS


def answer_text(record: dict[str, object]) -> str:
    answer = engine.replay(record).answer
    if is_analysis(record):
        return limit_source(answer)
    return str(answer.expected).replace("**", "^").replace("E", "e")


def parsed(record: dict[str, object], text: str):
    contract = engine.input_contract(record)
    if contract is None:
        return parse_math_input(text)
    return parse_answer_input(text, contract.kind, contract=contract)


def native_record(slug: str, level: int) -> dict[str, object]:
    """The cell's own practice-double/triple record, whatever the seeded pick is."""
    native = {DoubleIntegrals.version, TripleIntegrals.version}
    return next(
        record
        for problem in engine.pool(slug, level)
        if (record := problem.issued().record)["generator_version"] in native
    )


@pytest.mark.parametrize("slug,level", CASES)
def test_every_multiple_cell_checks_and_keeps_its_visual_and_worksheet(
    slug: str, level: int
) -> None:
    entry = engine.ENGINE_TOPICS[slug]
    old = PUBLISHED_TOPICS[slug]
    assert (tuple(entry.levels), entry.mixed_weight, entry.space_cm) == (
        old.levels,
        old.mixed_weight,
        old.space_cm,
    )
    issued = engine.issue(slug, level, seed=194)
    assert archive.is_archived(slug, {"generator_version": "legacy"})
    assert not archive.is_archived(slug, issued.record)
    native = native_record(slug, level)
    for record in (issued.record, native) if native != issued.record else (native,):
        answer = answer_text(record)
        assert engine.check(record, parsed(record, answer)) == "correct"
        if is_analysis(record):
            wrong = different_source(engine.replay(record).answer)
            assert engine.check(record, parsed(record, wrong)) == "incorrect"
        else:
            assert engine.check(record, parse_math_input(f"({answer}) + 1")) == "incorrect"
            assert engine.check(record, parse_math_input(f"({answer}) + C")) != "correct"
        visual = build_visual(record)
        assert visual and visual["kind"] == ("plot2d" if is_analysis(record) else entry.visual)
    assert practice.capacity(slug, level) == 64
    assert slug in practice.mixed_topics("mathematical-analysis", level, worksheet=True)[0]


@pytest.mark.parametrize(
    "generator", [DoubleIntegrals(), TripleIntegrals()], ids=lambda g: g.version
)
def test_typed_multiple_parameters_replay_and_reject_wrong_dimensions(
    generator: DoubleIntegrals,
) -> None:
    params = generator.draw(194)
    assert generator.build(
        generator.params.model_validate_json(params.model_dump_json())
    ) == generator.build(params)
    wrong = TripleIntegrals().draw(194) if generator.dimension == 2 else DoubleIntegrals().draw(194)
    with pytest.raises(ValueError, match="dimension"):
        generator.build(wrong)


@pytest.mark.parametrize("dimension", [2, 3])
def test_invalid_multiple_variants_are_refused_before_symbolic_work(dimension: int) -> None:
    for template, index, coefficient in [
        ("unknown", 0, 1),
        ("box_product", 9, 1),
        ("rectangle_product", 0, 0),
    ]:
        with pytest.raises(ValueError):
            MultipleForm(
                dimension=dimension, template=template, variant=index, coefficient=coefficient
            )


@pytest.mark.skipif(sys.platform != "linux", reason="Linux resource limits")
@pytest.mark.parametrize("slug,level", CASES)
def test_every_multiple_level_checks_inside_the_limited_worker(slug: str, level: int) -> None:
    issued = engine.issue(slug, level, seed=194)
    assert check_answer(answer_text(issued.record), issued.record).result == "correct"
    native = native_record(slug, level)
    assert check_answer(answer_text(native), native).result == "correct"
