"""Theorem and rate-of-change applications for Analysis section 06."""

import sympy as sp

from app.engine.generators import _derivative_applications as applications
from app.engine.generators.catalogue import registry
from app.engine.rendering import render


def test_mean_value_families_satisfy_hypotheses_and_return_every_interior_point() -> None:
    for function, expected in (
        (applications.mean_value_quadratic(1, 1, 1), sp.FiniteSet(2)),
        (
            applications.mean_value_cubic(2, 1, 1),
            sp.FiniteSet(2 * (1 - 1 / sp.sqrt(3)), 2 * (1 + 1 / sp.sqrt(3))),
        ),
    ):
        assert function.statement
        assert function.answer.expected == expected
        assert len(function.steps) >= 5
        assert all(step.latex.strip() for step in function.steps)


def test_related_rates_families_have_correct_sign_units_and_separated_steps() -> None:
    outputs = (
        applications.circle_area_rate(2, 3, 1),
        applications.ladder_rate(3, 2, 1),
        applications.sphere_volume_rate(2, 3, 1),
    )
    assert tuple(output.answer.expected for output in outputs) == (
        12 * sp.pi,
        -sp.Rational(3, 2),
        48 * sp.pi,
    )
    assert all(len(output.steps) >= 5 for output in outputs)
    assert all(all(step.latex.strip() for step in output.steps) for output in outputs)


def test_tangent_and_normal_lines_and_motion_rates_are_complete() -> None:
    x = sp.Symbol("x", real=True)
    lines = applications.tangent_and_normal_parabola(2, 3, 2).answer.components
    assert lines[0].expected == 8 * x - 5
    assert lines[1].expected == -x / 8 + sp.Rational(45, 4)
    motion = applications.motion_rate(2, 3, 1)
    assert tuple(component.expected for component in motion.answer.components) == (11, 4)
    assert len(motion.steps) == 6


def test_detailed_tangent_pairs_match_the_requested_slope_and_contact_points() -> None:
    for seed in range(50):
        a = seed % 5 + 1
        b = seed // 5 % 5 + 1
        c = seed // 25 % 2 + 1
        parallel = applications.tangent_parallel_quartic_detailed(a, b, c)
        point, ordinate, line = (component.expected for component in parallel.answer.components)
        function = applications.X**4 - a * applications.X + b
        slope = sp.diff(function, applications.X).subs(applications.X, point)
        assert ordinate == function.subs(applications.X, point)
        assert sp.diff(line, applications.X) == slope
        assert line.subs(applications.X, point) == ordinate

        pair = applications.tangent_pair_perpendicular_detailed(a, b, c).answer.components
        expected_slope = sp.Rational(a * b * (b + 1), (b + 2) ** 2)
        assert len(pair) == 2
        for component in pair:
            x0, y0, tangent = (item.expected for item in component.components)
            assert y0 == (a * x0) / (1 + x0**2)
            assert sp.diff(tangent, applications.X) == expected_slope
            assert tangent.subs(applications.X, x0) == y0


def test_detailed_monotonicity_extrema_global_and_convexity_families() -> None:
    for seed in range(50):
        a = seed % 5 + 1
        b = seed // 5 % 5 + 1
        c = seed // 25 % 5 + 1
        basic = applications.monotone_cubic_basic(a, b, c)
        assert tuple(component.expected for component in basic.answer.components) == (
            sp.Union(sp.Interval.open(-sp.oo, -1), sp.Interval.open(1, sp.oo)),
            sp.Interval.open(-1, 1),
        )
        rational = applications.monotone_rational_poles(a, b, c)
        assert rational.answer.components[0].expected == sp.S.EmptySet
        assert len(rational.answer.components[1].expected.args) == 3

        single = applications.extrema_single_quadratic(a, b, c).answer.components
        assert single[0].expected == sp.FiniteSet(b)
        assert single[1].expected == sp.FiniteSet(c)
        assert single[2].expected == single[3].expected == sp.S.EmptySet
        pair = applications.extrema_two_point_cubic(a, b, c).answer.components
        assert pair[0].expected == sp.FiniteSet(sp.sqrt(a))
        assert pair[2].expected == sp.FiniteSet(-sp.sqrt(a))

        closed = applications.global_closed_quadratic(a, b, c).answer.components
        assert tuple(component.expected for component in closed) == (0, 4)
        closed_cubic = applications.global_closed_cubic(a, b, c).answer.components
        radius = a + 1
        assert tuple(component.expected for component in closed_cubic) == (
            -8 * radius**3 + 6 * radius**2,
            8 * radius**3 - 6 * radius**2,
        )

        cubic = applications.convex_cubic_detailed(a, b, c).answer.components
        assert cubic[0].expected == sp.Interval.open(0, sp.oo)
        assert cubic[1].expected == sp.Interval.open(-sp.oo, 0)
        rational_convexity = applications.convex_rational_poles(a, b, c).answer.components
        assert rational_convexity[2].expected == sp.FiniteSet(0)


def test_optimization_families_hit_feasible_global_maxima() -> None:
    for seed in range(50):
        a = seed % 5 + 1
        b = (seed // 5) % 5 + 1
        c = (seed // 25) % 2 + 1
        parabola = applications.optimize_parabola_rectangle(a, b, c).answer.components
        half = sp.sqrt(sp.Rational((c + 1) ** 2, 3))
        assert parabola[0].expected == 2 * half
        assert parabola[1].expected == sp.Rational(2 * a * (c + 1) ** 2, 3)
        semicircle = applications.optimize_semicircle_rectangle(a, b, c).answer.components
        assert sp.simplify(semicircle[0].expected * semicircle[1].expected - (a + 1) ** 2) == 0
        circle = applications.optimize_circle_rectangle(a, b, c).answer.components
        assert circle[0].expected == circle[1].expected
        assert circle[0].expected ** 2 + circle[1].expected ** 2 == 4 * (a + 1) ** 2
        wall = applications.optimize_wall_rectangle(a, b, c).answer.components
        assert wall[0].expected == sp.Rational(a + 1, 4)
        assert wall[1].expected == sp.Rational(a + 1, 2)


def test_lhopital_families_verify_forms_and_return_exact_limits() -> None:
    for seed in range(50):
        a = seed % 5 + 1
        b = (seed // 5) % 5 + 1
        c = (seed // 25) % 5 + 1
        assert (
            applications.lhopital_log_exponential_growth(a, b, c).answer.expected
            == sp.log(a + 1) / c
        )
        assert applications.lhopital_exponential_cosh_twice(a, b, c).answer.expected == sp.Rational(
            a**2, b
        )
        assert applications.lhopital_variable_power(a, b, c).answer.expected == sp.exp(
            -sp.Rational(2 * b, a) / sp.pi
        )


def test_parameter_families_cover_positive_zero_and_negative_cases() -> None:
    for parameter in (-4, -1, 0, 1, 4):
        a, c = (parameter + 5), 5
        monotonicity = applications.monotone_parameter_cubic(a, 2, c).answer.components
        extrema = applications.extrema_parameter_cubic(a, 2, c).answer.components
        curvature = applications.convexity_parameter_quartic(a, 2, c).answer.components
        if parameter > 0:
            assert monotonicity[1].expected == sp.Interval.open(
                -sp.sqrt(parameter), sp.sqrt(parameter)
            )
            assert extrema[0].expected == sp.FiniteSet(sp.sqrt(parameter))
            assert extrema[2].expected == sp.FiniteSet(-sp.sqrt(parameter))
            assert curvature[2].expected == sp.S.EmptySet
        elif parameter < 0:
            assert monotonicity[0].expected == sp.S.Reals
            assert all(component.expected == sp.S.EmptySet for component in extrema)
            assert curvature[2].expected != sp.S.EmptySet
        else:
            assert monotonicity[0].expected == sp.S.Reals
            assert all(component.expected == sp.S.EmptySet for component in extrema)
            assert curvature[2].expected == sp.S.EmptySet


def test_registered_applications_render_steps_with_public_contracts_for_many_seeds() -> None:
    all_generators = registry()
    versions = (
        "analysis1-derivatives-mean-value-quadratic-v1",
        "analysis1-derivatives-mean-value-cubic-v1",
        "analysis1-derivatives-mean-value-parameter-cubic-v1",
        "analysis1-derivatives-tangent-and-normal-parabola-v1",
        "analysis1-derivatives-motion-rate-v1",
        "analysis1-derivatives-monotone-parameter-cubic-v1",
        "analysis1-derivatives-extrema-parameter-cubic-v1",
        "analysis1-derivatives-convexity-parameter-quartic-v1",
        "analysis1-derivatives-global-open-linear-v1",
        "analysis1-derivatives-circle-area-rate-v1",
        "analysis1-derivatives-ladder-rate-v1",
        "analysis1-derivatives-sphere-volume-rate-v1",
        "analysis1-derivatives-optimize-parabola-rectangle-v1",
        "analysis1-derivatives-optimize-semicircle-rectangle-v1",
        "analysis1-derivatives-optimize-circle-rectangle-v1",
        "analysis1-derivatives-lhopital-log-exponential-growth-v1",
        "analysis1-derivatives-lhopital-exponential-cosh-twice-v1",
        "analysis1-derivatives-lhopital-variable-power-v1",
        "analysis1-derivatives-tangent-parallel-quartic-detailed-v1",
        "analysis1-derivatives-tangent-pair-perpendicular-detailed-v1",
        "analysis1-derivatives-monotone-cubic-basic-v1",
        "analysis1-derivatives-monotone-rational-poles-v1",
        "analysis1-derivatives-extrema-single-quadratic-v1",
        "analysis1-derivatives-extrema-two-point-cubic-v1",
        "analysis1-derivatives-global-closed-quadratic-v1",
        "analysis1-derivatives-global-closed-cubic-v1",
        "analysis1-derivatives-convex-cubic-detailed-v1",
        "analysis1-derivatives-convex-rational-poles-v1",
        "analysis1-derivatives-optimize-wall-rectangle-v1",
    )
    for version in versions:
        generator = all_generators.get(version)
        for seed in range(50):
            task = generator.build(generator.draw(seed))
            rendered = render(task, all_generators)
            assert rendered.statement
            assert rendered.steps
            assert all(step["latex"].strip() and step["say"].strip() for step in rendered.steps)
