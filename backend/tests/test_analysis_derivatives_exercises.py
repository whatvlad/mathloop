"""Section 05 derivative types keep the matrix levels and complete answer contracts."""

from app.engine.topics import analysis_exercises


def test_derivative_definition_has_three_matrix_aligned_levels() -> None:
    assert analysis_exercises.versions(
        "differential-calculus", "derivative-definition", 1
    ) == ("analysis1-derivatives-definition-power-v1",)
    assert analysis_exercises.versions(
        "differential-calculus", "derivative-definition", 2
    ) == (
        "analysis1-derivatives-definition-reciprocal-v1",
        "analysis1-derivatives-definition-root-v1",
    )
    assert analysis_exercises.versions(
        "differential-calculus", "derivative-definition", 3
    ) == ("analysis1-derivatives-piecewise-derivative-definition-v1",)
