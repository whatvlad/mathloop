"""Section 05 derivative types keep the matrix levels and complete answer contracts."""

import sympy as sp

from app.engine.answers.computational import OrderedAnswer
from app.engine.generators import _analysis_derivatives as derivatives
from app.engine.topics import analysis_exercises


def test_derivative_definition_has_three_matrix_aligned_levels() -> None:
    assert analysis_exercises.versions("differential-calculus", "derivative-definition", 1) == (
        "analysis1-derivatives-definition-power-v1",
    )
    assert analysis_exercises.versions("differential-calculus", "derivative-definition", 2) == (
        "analysis1-derivatives-definition-reciprocal-v1",
        "analysis1-derivatives-definition-root-v1",
    )
    assert analysis_exercises.versions("differential-calculus", "derivative-definition", 3) == (
        "analysis1-derivatives-piecewise-derivative-definition-v1",
    )


def test_explicit_derivative_has_three_matrix_aligned_levels() -> None:
    assert analysis_exercises.versions("differential-calculus", "explicit-derivative", 1) == (
        "analysis1-derivatives-explicit-power-v1",
    )
    assert analysis_exercises.versions("differential-calculus", "explicit-derivative", 2) == (
        "analysis1-chain-v1",
        "analysis1-derivatives-exponential-quadratic-v1",
        "analysis1-derivatives-rational-quotient-v1",
    )
    assert analysis_exercises.versions("differential-calculus", "explicit-derivative", 3) == (
        "analysis1-derivatives-variable-power-v1",
    )


def test_higher_order_derivative_has_three_matrix_aligned_levels() -> None:
    assert analysis_exercises.versions("differential-calculus", "higher-order-derivative", 1) == (
        "analysis1-derivatives-higher-second-v1",
    )
    assert analysis_exercises.versions("differential-calculus", "higher-order-derivative", 2) == (
        "analysis1-derivatives-higher-chain-product-v1",
    )
    assert analysis_exercises.versions("differential-calculus", "higher-order-derivative", 3) == (
        "analysis1-derivatives-higher-nth-order-v1",
    )


def test_implicit_derivative_has_three_matrix_aligned_levels() -> None:
    assert analysis_exercises.versions("differential-calculus", "implicit-derivative", 1) == (
        "analysis1-derivatives-implicit-circle-v1",
    )
    assert analysis_exercises.versions("differential-calculus", "implicit-derivative", 2) == (
        "analysis1-derivatives-implicit-composite-v1",
    )
    assert analysis_exercises.versions("differential-calculus", "implicit-derivative", 3) == (
        "analysis1-derivatives-implicit-recover-branch-v1",
    )


def test_parametric_derivative_has_three_matrix_aligned_levels() -> None:
    assert analysis_exercises.versions("differential-calculus", "parametric-derivative", 1) == (
        "analysis1-derivatives-parametric-slope-v1",
    )
    assert analysis_exercises.versions("differential-calculus", "parametric-derivative", 2) == (
        "analysis1-derivatives-parametric-second-corrected-v1",
    )
    assert analysis_exercises.versions("differential-calculus", "parametric-derivative", 3) == (
        "analysis1-derivatives-parametric-branches-v1",
    )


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


def test_new_derivative_families_match_symbolic_calculus_and_error_bounds() -> None:
    x = derivatives.X
    t = sp.Symbol("t", real=True)

    second = derivatives.higher_second(2, 3, 4).answer.expected
    assert sp.simplify(second - sp.diff(2 * x**4 + 3 * x**2, x, 2)) == 0

    product = derivatives.higher_chain_product(2, 3, 4).answer.expected
    assert sp.simplify(product - sp.diff(sp.exp(2 * x) * sp.sin(3 * x), x, 2)) == 0

    circle = derivatives.implicit_circle(3, 4, 5).answer.expected
    assert circle == sp.Rational(-3, 4)
    composite = derivatives.implicit_composite(2, 3, 4).answer.expected
    assert composite == sp.Rational(-(4 * 2 + 2 * 3), 2 * 2 + 4 * 3)
    branch = derivatives.implicit_recover_branch(3, 4, 5).answer
    assert isinstance(branch, OrderedAnswer)
    assert tuple(value.expected for value in branch.components) == (5, -1, 25)

    parametric = derivatives.parametric_slope(2, 3, 4).answer.expected
    assert parametric == sp.diff(3 * t**2, t).subs(t, 4) / sp.diff(2 * t, t)
    # Keep the already-issued v1 output frozen; the selected family uses the corrected new version.
    old_parametric_second = derivatives.parametric_second(2, 3, 4).answer
    assert isinstance(old_parametric_second, OrderedAnswer)
    assert old_parametric_second.components[1].expected == sp.Rational(9, 32)
    parametric_second = derivatives.parametric_second_corrected(2, 3, 4).answer
    assert isinstance(parametric_second, OrderedAnswer)
    first = sp.diff(3 * t**3, t) / sp.diff(2 * t**2, t)
    second = sp.diff(first, t) / sp.diff(2 * t**2, t)
    assert tuple(
        sp.simplify(value.expected - expected)
        for value, expected in zip(
            parametric_second.components, (first.subs(t, 4), second.subs(t, 4)), strict=True
        )
    ) == (0, 0)
    branches = derivatives.parametric_branches(2, 3, 4).answer
    assert isinstance(branches, OrderedAnswer)
    assert tuple(value.expected for value in branches.components) == (-1, 1, -1, 1)

    increment = derivatives.differential_recover_increment(2, 3, 4).answer.expected
    assert increment == sp.Rational(4, 12)
    approximation = derivatives.linear_approximation_bound(2, 3, 4).answer
    assert isinstance(approximation, OrderedAnswer)
    h = sp.Rational(4, 10)
    exact = (2 + h) ** 3
    linear, bound = (value.expected for value in approximation.components)
    assert linear == 2**3 + 3 * 2**2 * h
    assert exact - linear <= bound


def test_implicit_branch_solution_tex_separates_text_and_control_words() -> None:
    steps = derivatives.implicit_recover_branch(3, 4, 5).steps

    assert r"\text{ The branch condition selects one root. Then check }F_y\ne0." in steps[0].latex
    assert r"\quad F_y=" in steps[1].latex
    assert r"\quad y'=" in steps[1].latex


def test_linear_approximation_and_error_bound_are_explained_in_separate_stages() -> None:
    steps = derivatives.linear_approximation_bound(5, 2, 5).steps

    assert [step.text_key for step in steps] == [
        "linearization_rule",
        "first_derivative",
        "second_derivative",
        "function_at_base",
        "derivative_at_base",
        "linearization_substitute",
        "numeric_substitute",
        "evaluate_powers",
        "evaluate_product",
        "combine_terms",
        "remainder_rule",
        "select_interval_maximum",
        "bound_second_derivative",
        "substitute_error_bound",
        "evaluate_error_bound",
        "result",
    ]
    assert r"L(5+\frac{1}{2})=5^3+3\cdot 5^2\cdot \frac{1}{2}." in steps[6].latex
    assert r"=125+\frac{75}{2}." in steps[8].latex
    assert r"=\frac{325}{2}." in steps[9].latex
    assert r"M=\max_{x\in[5,\frac{11}{2}]}|6x|=6\left(\frac{11}{2}\right)=33." in steps[12].latex
    assert r"|R_1|\le\frac12\cdot33\cdot\left(\frac{1}{2}\right)^2." in steps[13].latex
    assert r"|R_1|\le\frac{33}{8}." in steps[14].latex


def test_new_derivative_solutions_render_and_show_correct_parametric_work() -> None:
    chain = derivatives.higher_chain_product(3, 2, 4).steps[1].latex
    assert r"\quad f''(x)" in chain
    assert r"\quadf" not in chain

    nth = derivatives.higher_nth_order(3, 1, 1).steps[1].latex
    assert r"\quad f'''(x)" in nth
    assert r"\quad f^{(n)}(x)" in nth
    assert r"\quadf" not in nth

    implicit = derivatives.implicit_composite(3, 2, 1).steps[1].latex
    assert r"\quad F_y=" in implicit
    assert r"\quad y'=" in implicit

    slope = derivatives.parametric_slope(3, 2, 3).steps[1].latex
    assert r"\frac{2\cdot 2t}{3}=\frac{4}{3}t" in slope
    assert r"\left.\frac{dy}{dx}\right|_{t=3}=4" in slope

    second = derivatives.parametric_second_corrected(3, 2, 3).steps[1].latex
    assert r"\frac{3\cdot 2t^2}{2\cdot 3t}=\frac{3\cdot 2t}{2\cdot 3}" in second
    assert r"\frac{3\cdot 2}{4\cdot 9t}" in second
    assert r"\left.\frac{d^2y}{dx^2}\right|_{t=3}=\frac{1}{18}" in second
