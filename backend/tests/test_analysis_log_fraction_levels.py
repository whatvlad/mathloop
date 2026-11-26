"""Leveled logarithm-of-a-fraction domains: exact sets, coverage, checking and reveal."""

import itertools

import sympy as sp

from app.engine import practice
from app.engine.analysis_domain_solution import domain_steps
from app.engine.generators.analysis_log_fraction_levels import (
    LogFractionLevelParams,
    X,
    advanced_domain,
    advanced_fraction,
    advanced_kind,
    domain,
    fraction,
    root_term,
)
from app.engine.rendering import render
from app.math_input import parse_answer_input

VERSIONS = {
    1: "analysis-log-fraction-basic-v2",
    2: "analysis-log-fraction-middle-v1",
    3: "analysis-log-fraction-advanced-v2",
}
GRID = [
    LogFractionLevelParams(seed=0, a=a, gap=g, form=f, root=r, offset=o)
    for a, g, f, r, o in itertools.product(
        (-3, -1, 0, 2), range(2, 6), range(4), range(3), range(4)
    )
]


def _solve(condition: sp.Basic) -> sp.Set:
    return sp.solve_univariate_inequality(condition, X, relational=False)


def _parts(result: sp.Set) -> tuple[sp.Interval, ...]:
    return tuple(result.args) if isinstance(result, sp.Union) else (result,)


def _text(result: sp.Set) -> str:
    def value(v: sp.Expr) -> str:
        return {sp.oo: "inf", -sp.oo: "-inf"}.get(v, str(v))

    def piece(p: sp.Interval) -> str:
        left, right = "(" if p.left_open else "[", ")" if p.right_open else "]"
        return f"{left}{value(p.start)},{value(p.end)}{right}"

    return " U ".join(piece(p) for p in _parts(result))


def _flip_one_endpoint(result: sp.Set) -> sp.Set:
    first, *rest = _parts(result)
    if first.start.is_finite:
        flipped = sp.Interval(first.start, first.end, not first.left_open, first.right_open)
    else:
        flipped = sp.Interval(first.start, first.end, first.left_open, not first.right_open)
    return sp.Union(flipped, *rest)


def test_every_parameter_combination_matches_independent_solving():
    for p in GRID:
        num, den = fraction(p)
        log_set = _solve(num / den > 0)
        assert domain(p, False) == log_set
        assert domain(p, True) == log_set.intersect(_solve(root_term(p)[0] >= 0))
        num, den = advanced_fraction(p)
        q = num / den
        positive = _solve(q > 0)
        if advanced_kind(p) < 3:
            expected = positive.intersect(_solve(q >= 1))
        else:
            ones = [s for s in sp.solve(sp.Eq(q, 1), X) if positive.contains(s) is sp.S.true]
            expected = positive - sp.FiniteSet(*ones)
        assert advanced_domain(p) == expected


def test_fraction_forms_are_distinct_functions():
    p = LogFractionLevelParams(seed=0, a=0, gap=3, form=0, root=0, offset=0)
    quotients = {
        sp.simplify(n / d)
        for n, d in (fraction(p.model_copy(update={"form": f})) for f in range(4))
    }
    assert len(quotients) == 4


def test_fifty_seeds_meet_endpoint_and_shape_thresholds():
    registry = practice._registry()
    for level, version in VERSIONS.items():
        generator = registry.get(version)
        closed = opened = unions = 0
        for seed in range(50):
            answer = generator.build(generator.draw(seed)).answer.expected
            ends = [
                (v, open_)
                for part in _parts(answer)
                for v, open_ in ((part.start, part.left_open), (part.end, part.right_open))
                if v.is_finite
            ]
            closed += any(not open_ for _, open_ in ends)
            opened += any(open_ for _, open_ in ends)
            unions += isinstance(answer, sp.Union)
        assert opened >= 20, (version, opened)
        if level == 1:
            # One strict logarithm condition cannot produce a closed endpoint.
            assert closed == 0 and 15 <= unions <= 35, (version, unions)
        else:
            assert closed >= 20, (version, closed)


def test_checker_accepts_exact_set_and_rejects_one_wrong_endpoint():
    registry = practice._registry()
    for version in VERSIONS.values():
        generator = registry.get(version)
        for seed in range(12):
            task = generator.build(generator.draw(seed))
            expected = task.answer.expected
            for text, result in (
                (_text(expected), "correct"),
                (_text(_flip_one_endpoint(expected)), "incorrect"),
            ):
                tree = parse_answer_input(text, "real_set", contract=task.answer.contract)
                assert task.answer.check(tree) == result, (version, seed, text)


def test_reveal_ends_with_matching_number_line_for_every_seed():
    registry = practice._registry()
    for version in VERSIONS.values():
        generator = registry.get(version)
        for seed in range(50):
            task = generator.build(generator.draw(seed))
            steps = domain_steps(render(task, registry).record)
            assert steps is not None
            graph = steps[-1]["visual"]
            assert isinstance(graph, dict) and graph["layout"] == "number-line"
            expected = task.answer.expected
            assert len(graph["paths"]) == len(_parts(expected))
            for point in graph["points"]:
                value = sp.nsimplify(point["x"])
                assert point["included"] == (expected.contains(value) is sp.S.true)
            ends = {
                float(v) for part in _parts(expected) for v in (part.start, part.end) if v.is_finite
            }
            assert ends <= {point["x"] for point in graph["points"]}


def test_old_codes_still_replay_through_their_own_versions():
    registry = practice._registry()
    for version in ("analysis-log-fraction-basic-v1", "analysis-log-fraction-advanced-v1"):
        generator = registry.get(version)
        record = render(generator.build(generator.draw(3)), registry).record
        assert record["generator_version"] == version
        assert domain_steps(record)


def test_step_latex_has_no_glued_commands():
    import re

    glued = re.compile(r"\\(?:le|ge)(?!ft)[A-Za-z]|\\(?:ne|cup|iff)[A-Za-z]")
    registry = practice._registry()
    for version in VERSIONS.values():
        generator = registry.get(version)
        for seed in range(50):
            steps = domain_steps(render(generator.build(generator.draw(seed)), registry).record)
            assert steps is not None
            for step in steps:
                texts = [step["latex"], *(rule["latex"] for rule in step.get("rules", []))]
                for text in texts:
                    assert not glued.search(str(text)), (version, seed, text)


def test_number_line_paths_follow_each_interval_and_arrow_direction():
    registry = practice._registry()
    for version in VERSIONS.values():
        generator = registry.get(version)
        for seed in range(50):
            task = generator.build(generator.draw(seed))
            graph = domain_steps(render(task, registry).record)[-1]["visual"]
            for part, path in zip(_parts(task.answer.expected), graph["paths"], strict=True):
                (x0, _), (x1, _) = path["points"]
                if part.start == -sp.oo:
                    assert path["arrow"] and x0 == float(part.end) and x1 < x0
                elif part.end == sp.oo:
                    assert path["arrow"] and x0 == float(part.start) and x1 > x0
                else:
                    assert not path["arrow"] and (x0, x1) == (float(part.start), float(part.end))


def test_explanations_name_zero_pole_and_removal_correctly():
    from app.engine.analysis_log_fraction_solution import explain_advanced, explain_basic

    for form in range(4):
        p = LogFractionLevelParams(seed=0, a=-1, gap=3, form=form, root=0, offset=0)
        text = explain_basic(p)[-1]["say"]
        zero, pole = (-1, 2) if form in (0, 2) else (2, -1)
        assert f"x = {zero} (the argument is 0)" in text
        assert f"x = {pole} (division by zero)" in text
    bounded_one_over = LogFractionLevelParams(seed=0, a=-1, gap=3, form=0, root=2, offset=1)
    outside_one_over = bounded_one_over.model_copy(update={"form": 2})
    assert "Remove x = 1/2" in explain_advanced(bounded_one_over)[-1]["say"]
    assert "nothing is removed" in explain_advanced(outside_one_over)[-1]["say"]
    for step in explain_advanced(bounded_one_over) + explain_advanced(outside_one_over):
        assert "D_log" not in str(step["say"])


def test_advanced_square_root_kinds_show_the_nonnegative_quotient_rule():
    from app.engine.analysis_log_fraction_solution import explain_advanced

    for offset, form in itertools.product(range(2), range(4)):
        for root in (0, 2):
            p = LogFractionLevelParams(seed=0, a=-1, gap=4, form=form, root=root, offset=offset)
            if advanced_kind(p) == 3:
                continue
            steps = explain_advanced(p)
            titles = [rule["title"] for step in steps for rule in step.get("rules", [])]
            assert "Nonnegative logarithm" in titles and "Nonnegative quotient" in titles
            assert steps[-1]["latex"].endswith(r"\end{aligned}")


def test_middle_solution_explains_unchanged_clipped_and_removed_log_intervals():
    from app.engine.analysis_log_fraction_solution import explain_middle

    cases = [
        (
            LogFractionLevelParams(seed=0, a=-1, gap=3, form=0, root=2, offset=0),
            "keeps the full logarithm domain",
            "x = -1 remains excluded",
        ),
        (
            LogFractionLevelParams(seed=0, a=-1, gap=3, form=2, root=0, offset=0),
            "x = 3 is in the logarithm's domain, so it is included",
            "Values above it are removed",
        ),
        (
            LogFractionLevelParams(seed=0, a=-1, gap=3, form=2, root=1, offset=0),
            "x = -2 is in the logarithm's domain, so it is included",
            "Values below it are removed",
        ),
        (
            LogFractionLevelParams(seed=0, a=-1, gap=3, form=2, root=2, offset=0),
            "removes the entire left logarithm interval",
            "right interval remains",
        ),
    ]
    for params, first, second in cases:
        explanation = str(explain_middle(params)[-1]["say"])
        assert first in explanation
        assert second in explanation

    reversed_fraction = LogFractionLevelParams(seed=0, a=-1, gap=3, form=1, root=2, offset=0)
    final_step = str(explain_middle(reversed_fraction)[-1]["say"])
    assert "x = -1 remains excluded because the fraction is undefined there" in final_step


def test_advanced_nonnegative_log_solution_shows_the_final_intersection():
    from app.engine.analysis_log_fraction_solution import explain_advanced

    params = LogFractionLevelParams(seed=0, a=-1, gap=3, form=2, root=2, offset=0)
    step = explain_advanced(params)[-1]
    assert "Intersect with the logarithm domain" in str(step["say"])
    assert "at least 1" in str(step["say"])
    assert r"D_{\log}" in str(step["latex"])
    assert r"\cap" in str(step["latex"])
    assert r"\ge1" in str(step["latex"])


def test_basic_sign_chart_uses_integer_samples_and_visual_marks_final_boundaries_only():
    from app.engine.analysis_log_fraction_solution import explain_advanced, explain_basic

    params = LogFractionLevelParams(seed=0, a=-1, gap=3, form=2, root=0, offset=0)
    assert "x = -2, 0 and 3" in str(explain_basic(params)[2]["say"])

    advanced = params.model_copy(update={"root": 2, "offset": 0})
    visual = explain_advanced(advanced)[-1]["visual"]
    assert [point["x"] for point in visual["points"]] == [float(advanced.a + advanced.gap)]


def test_advanced_sign_chart_uses_integer_samples_when_available():
    from app.engine.analysis_log_fraction_solution import explain_advanced

    has_integer = LogFractionLevelParams(seed=0, a=-1, gap=5, form=0, root=0, offset=0)
    chart = next(
        step for step in explain_advanced(has_integer) if "The new numerator" in str(step["say"])
    )
    assert "x = 1, 2 and 5" in str(chart["say"])

    no_integer = has_integer.model_copy(update={"gap": 2})
    chart = next(
        step for step in explain_advanced(no_integer) if "The new numerator" in str(step["say"])
    )
    assert "x = -1, 1/2 and 2" in str(chart["say"])
