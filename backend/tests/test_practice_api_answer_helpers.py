"""Serialization helpers used by persisted-practice API tests."""

from types import SimpleNamespace

import pytest
import sympy as sp
import test_practice_api

from app.engine import practice
from app.engine.answers.computational import LimitAnswer


@pytest.mark.parametrize(
    ("expected", "correct", "wrong"),
    [(sp.oo, "inf", "-inf"), (-sp.oo, "-inf", "inf")],
)
def test_answer_of_serializes_limit_infinities_for_any_generator(
    monkeypatch: pytest.MonkeyPatch, expected: object, correct: str, wrong: str
) -> None:
    record = {"generator_version": "sequence-limits-test-v1"}
    monkeypatch.setattr(test_practice_api, "rows", lambda *_: [(record,)])
    monkeypatch.setattr(practice, "replay", lambda _: SimpleNamespace(answer=LimitAnswer(expected)))

    assert test_practice_api.answer_of("unused", "unused") == correct
    assert test_practice_api.answer_of("unused", "unused", wrong=True) == wrong
