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


def test_explicit_derivative_has_three_matrix_aligned_levels() -> None:
    assert analysis_exercises.versions(
        "differential-calculus", "explicit-derivative", 1
    ) == ("analysis1-derivatives-explicit-power-v1",)
    assert analysis_exercises.versions(
        "differential-calculus", "explicit-derivative", 2
    ) == (
        "analysis1-chain-v1",
        "analysis1-derivatives-exponential-quadratic-v1",
        "analysis1-derivatives-rational-quotient-v1",
    )
    assert analysis_exercises.versions(
        "differential-calculus", "explicit-derivative", 3
    ) == ("analysis1-derivatives-variable-power-v1",)


def test_higher_order_derivative_has_three_matrix_aligned_levels() -> None:
    assert analysis_exercises.versions(
        "differential-calculus", "higher-order-derivative", 1
    ) == ("analysis1-derivatives-higher-second-v1",)
    assert analysis_exercises.versions(
        "differential-calculus", "higher-order-derivative", 2
    ) == ("analysis1-derivatives-higher-chain-product-v1",)
    assert analysis_exercises.versions(
        "differential-calculus", "higher-order-derivative", 3
    ) == ("analysis1-derivatives-higher-nth-order-v1",)


def test_implicit_derivative_has_three_matrix_aligned_levels() -> None:
    assert analysis_exercises.versions(
        "differential-calculus", "implicit-derivative", 1
    ) == ("analysis1-derivatives-implicit-circle-v1",)
    assert analysis_exercises.versions(
        "differential-calculus", "implicit-derivative", 2
    ) == ("analysis1-derivatives-implicit-composite-v1",)
    assert analysis_exercises.versions(
        "differential-calculus", "implicit-derivative", 3
    ) == ("analysis1-derivatives-implicit-recover-branch-v1",)


def test_parametric_derivative_has_three_matrix_aligned_levels() -> None:
    assert analysis_exercises.versions(
        "differential-calculus", "parametric-derivative", 1
    ) == ("analysis1-derivatives-parametric-slope-v1",)
    assert analysis_exercises.versions(
        "differential-calculus", "parametric-derivative", 2
    ) == ("analysis1-derivatives-parametric-second-v1",)
    assert analysis_exercises.versions(
        "differential-calculus", "parametric-derivative", 3
    ) == ("analysis1-derivatives-parametric-branches-v1",)


def test_differential_and_linear_approximation_have_three_matrix_aligned_levels() -> None:
    assert analysis_exercises.versions(
        "differential-calculus", "differential-approximation", 1
    ) == ("analysis1-differential-v1",)
    assert analysis_exercises.versions(
        "differential-calculus", "differential-approximation", 2
    ) == ("analysis1-derivatives-differential-recover-increment-v1",)
    assert analysis_exercises.versions(
        "differential-calculus", "differential-approximation", 3
    ) == ("analysis1-derivatives-linear-approximation-bound-v1",)
