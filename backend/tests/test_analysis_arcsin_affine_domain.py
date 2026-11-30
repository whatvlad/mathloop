"""Arcsine affine domains use exact boundaries and correct inequality direction."""

import itertools

import sympy as sp

from app.engine import practice
from app.engine.analysis_domain_solution import explain_arcsin_affine_level
from app.engine.generators.analysis_arcsin_affine_domain import (
    ArcsinAffineDomain,
    ArcsinAffineParams,
)
from app.engine.rendering import render
from app.math_input import parse_answer_input
from app.visuals import spec


def test_arcsine_affine_cases_and_exact_endpoints():
    x = sp.Symbol("x", real=True)
    for a, b, c in itertools.product(range(1, 5), range(1, 5), range(5)):
        p = ArcsinAffineParams(seed=0, a=a, b=b, c=c)
        left, right = sp.Rational(b - 1, a), sp.Rational(b + 1, a)
        middle = ArcsinAffineDomain(2).build(p)
        negative = sp.solve_univariate_inequality(b - a * x >= -1, x, relational=False).intersect(
            sp.solve_univariate_inequality(b - a * x <= 1, x, relational=False)
        )
        assert middle.answer.expected == negative == sp.Interval(left, right)
        interval_answer = f"[{left},{right}]"
        assert (
            middle.answer.check(
                parse_answer_input(interval_answer, "real_set", contract=middle.answer.contract)
            )
            == "correct"
        )
        assert (
            middle.answer.check(
                parse_answer_input(f"[{left},{right})", "real_set", contract=middle.answer.contract)
            )
            == "incorrect"
        )
        advanced = ArcsinAffineDomain(3).build(p)
        expected = sp.Interval(left, right).intersect(sp.Interval(-sp.oo, c))
        assert advanced.answer.expected == expected
        advanced_steps = explain_arcsin_affine_level(p, True)
        intersection = advanced_steps[-2]
        left_latex, right_latex, end_latex = map(sp.latex, (left, right, min(right, c)))
        if expected == sp.EmptySet:
            expected_latex = rf"[{left_latex},{right_latex}]\cap(-\infty,{c}]=\varnothing"
        elif isinstance(expected, sp.FiniteSet):
            expected_latex = rf"[{left_latex},{right_latex}]\cap(-\infty,{c}]=\{{{left_latex}\}}"
        else:
            expected_latex = (
                rf"[{left_latex},{right_latex}]\cap(-\infty,{c}]=[{left_latex},{end_latex}]"
            )
        assert intersection["latex"] == expected_latex
        assert intersection["rules"][0]["title"] == "Intersection of conditions"
        graph = advanced_steps[-1]["visual"]
        if expected == sp.EmptySet:
            assert not graph["points"] and graph["paths"][0]["tone"] == "given"
        elif isinstance(expected, sp.FiniteSet):
            assert len(graph["points"]) == 1 and graph["points"][0]["included"]
        else:
            assert len(graph["points"]) == 2 and all(pt["included"] for pt in graph["points"])
        answer = (
            "{}"
            if expected == sp.EmptySet
            else f"{{{left}}}"
            if expected == sp.FiniteSet(left)
            else f"[{left},{min(right, c)}]"
        )
        assert (
            advanced.answer.check(
                parse_answer_input(answer, "real_set", contract=advanced.answer.contract)
            )
            == "correct"
        )


def test_arcsine_affine_levels_replay_and_reveal():
    for version in ("analysis-arcsin-affine-middle-v1", "analysis-arcsin-affine-advanced-v1"):
        g = practice._registry().get(version)
        for seed in (0, 1, 2):
            task = g.build(g.draw(seed))
            issued = render(task, practice._registry())
            assert practice.replay(issued.record) == task
            assert (
                spec.solution_payload(issued.steps, issued.record)["steps"][-1]["visual"]["layout"]
                == "number-line"
            )


def test_arcsine_affine_reveals_generator_consistent_unit_and_nonunit_coefficients():
    for version in ("analysis-arcsin-affine-middle-v1", "analysis-arcsin-affine-advanced-v1"):
        generator = practice._registry().get(version)
        for target_a in (1, 2):
            seed = next(seed for seed in range(200) if generator.draw(seed).a == target_a)
            params = generator.draw(seed)
            task = generator.build(params)
            issued = render(task, practice._registry())
            steps = spec.solution_payload(issued.steps, issued.record)["steps"]
            assert "1x" not in task.statement
            assert all("1x" not in step["latex"] for step in steps)
            assert any("-1\\le" in step["latex"] for step in steps)
            assert steps[-1]["visual"]["layout"] == "number-line"
            assert practice.replay(issued.record) == task
            if target_a == 1:
                assert not any("Divide throughout by positive 1" in step["say"] for step in steps)
            else:
                assert any("Divide throughout by positive 2" in step["say"] for step in steps)


def test_advanced_arcsine_zero_root_constant_uses_natural_negative_x_notation():
    params = ArcsinAffineParams(seed=0, a=1, b=2, c=0)
    task = ArcsinAffineDomain(3).build(params)
    steps = explain_arcsin_affine_level(params, True)

    assert r"\sqrt{-x}" in task.statement
    assert "0-x" not in task.statement
    assert steps[-3]["latex"] == r"-x\ge0\iff x\le 0"


def test_advanced_arcsine_hand_calculated_intersections_reveal_and_check_exact_sets():
    cases = [
        # a, b, c, inequalities, intersection, answer, wrong answers, points, labels, domain path
        (
            2,
            4,
            1,
            [r"-1\le 2x-4\le1", r"3\le 2x\le 5", r"\frac{3}{2}\le x\le \frac{5}{2}"],
            r"[\frac{3}{2},\frac{5}{2}]\cap(-\infty,1]=\varnothing",
            "{}",
            ["[3/2,5/2]"],
            [],
            [],
            None,
        ),
        (
            3,
            4,
            1,
            [r"-1\le 3x-4\le1", r"3\le 3x\le 5", r"1\le x\le \frac{5}{3}"],
            r"[1,\frac{5}{3}]\cap(-\infty,1]=\{1\}",
            "{1}",
            ["[1,5/3]"],
            [1.0],
            ["1"],
            None,
        ),
        (
            1,
            1,
            0,
            [r"-1\le x-1\le1", r"0\le x\le 2"],
            r"[0,2]\cap(-\infty,0]=\{0\}",
            "{0}",
            ["[0,2]"],
            [0.0],
            ["0"],
            None,
        ),
        (
            1,
            2,
            2,
            [r"-1\le x-2\le1", r"1\le x\le 3"],
            r"[1,3]\cap(-\infty,2]=[1,2]",
            "[1,2]",
            ["[1,3]"],
            [1.0, 2.0],
            ["1", "2"],
            [[1.0, 0], [2.0, 0]],
        ),
        (
            2,
            2,
            1,
            [r"-1\le 2x-2\le1", r"1\le 2x\le 3", r"\frac{1}{2}\le x\le \frac{3}{2}"],
            r"[\frac{1}{2},\frac{3}{2}]\cap(-\infty,1]=[\frac{1}{2},1]",
            "[1/2,1]",
            ["[1/2,3/2]", "[1/2,1)"],
            [0.5, 1.0],
            ["1/2", "1"],
            [[0.5, 0], [1.0, 0]],
        ),
        (
            2,
            3,
            4,
            [r"-1\le 2x-3\le1", r"2\le 2x\le 4", r"1\le x\le 2"],
            r"[1,2]\cap(-\infty,4]=[1,2]",
            "[1,2]",
            ["[1,2)", "[1,3]"],
            [1.0, 2.0],
            ["1", "2"],
            [[1.0, 0], [2.0, 0]],
        ),
    ]
    generator = practice._registry().get("analysis-arcsin-affine-advanced-v1")
    for (
        a,
        b,
        c,
        inequalities,
        intersection_latex,
        answer,
        wrong_answers,
        plotted_x,
        point_labels,
        domain_path,
    ) in cases:
        seed = next(
            seed
            for seed in range(500)
            if (p := generator.draw(seed)).a == a and p.b == b and p.c == c
        )
        params = generator.draw(seed)
        task = generator.build(params)
        issued = render(task, practice._registry())
        payload = spec.solution_payload(issued.steps, issued.record)
        steps = payload["steps"]
        assert len(steps) == len(inequalities) + 3
        assert [step["latex"] for step in steps[: len(inequalities)]] == inequalities
        root_latex = r"-x\ge0\iff x\le 0" if c == 0 else rf"{c}-x\ge0\iff x\le {c}"
        assert steps[-3]["latex"] == root_latex
        assert steps[-3]["rules"][0]["title"] == "Square-root domain"
        assert steps[-2]["latex"] == intersection_latex
        assert steps[-2]["rules"][0]["title"] == "Intersection of conditions"
        assert steps[-2]["rules"][0]["latex"] == intersection_latex.rsplit("=", 1)[0]
        final_latex = (
            r"D_f=\varnothing"
            if answer == "{}"
            else r"D_f=\{1\}"
            if answer == "{1}"
            else r"D_f=\{0\}"
            if answer == "{0}"
            else r"D_f=[\frac{1}{2},1]"
            if answer == "[1/2,1]"
            else rf"D_f={answer}"
        )
        assert steps[-1]["latex"] == final_latex
        visual = steps[-1]["visual"]
        assert [point["x"] for point in visual["points"]] == plotted_x
        assert [point["label"] for point in visual["points"]] == point_labels
        assert all(point["included"] for point in visual["points"])
        if domain_path is None:
            if answer == "{}":
                assert visual["paths"][0]["tone"] == "given"
                assert visual["paths"][0]["points"] == [[-1, 0], [6, 0]]
            else:
                assert not visual["paths"]
        else:
            assert visual["paths"][0]["points"] == domain_path
        assert (
            task.answer.check(parse_answer_input(answer, "real_set", contract=task.answer.contract))
            == "correct"
        )
        for wrong_answer in wrong_answers:
            assert (
                task.answer.check(
                    parse_answer_input(wrong_answer, "real_set", contract=task.answer.contract)
                )
                == "incorrect"
            )
        assert practice.replay(issued.record) == task


def test_middle_arcsine_reveal_shows_subtraction_sign_reversal_and_division():
    generator = practice._registry().get("analysis-arcsin-affine-middle-v1")
    cases = [
        (
            2,
            3,
            [r"-1\le 3-2x\le1", r"-4\le -2x\le -2", r"2\le 2x\le 4", r"1\le x\le 2"],
            "D_f=[1,2]",
            "[1,2]",
            "[1,2)",
            [1.0, 2.0],
            ["1", "2"],
        ),
        (
            3,
            2,
            [r"-1\le 2-3x\le1", r"-3\le -3x\le -1", r"1\le 3x\le 3", r"\frac{1}{3}\le x\le 1"],
            r"D_f=[\frac{1}{3},1]",
            "[1/3,1]",
            "[1/3,1)",
            [1 / 3, 1.0],
            ["1/3", "1"],
        ),
    ]
    for a, b, inequalities, final_latex, answer, wrong_answer, plotted_x, point_labels in cases:
        seed = next(
            seed for seed in range(500) if (params := generator.draw(seed)).a == a and params.b == b
        )
        task = generator.build(generator.draw(seed))
        issued = render(task, practice._registry())
        steps = spec.solution_payload(issued.steps, issued.record)["steps"]

        assert len(steps) == 5
        assert [step["latex"] for step in steps[:4]] == inequalities
        assert steps[2]["rules"][0]["title"] == "Negative multiplier"
        assert steps[-1]["latex"] == final_latex
        visual = steps[-1]["visual"]
        assert [point["x"] for point in visual["points"]] == plotted_x
        assert [point["label"] for point in visual["points"]] == point_labels
        assert all(point["included"] for point in visual["points"])
        assert visual["paths"][0]["tone"] == "domain"
        assert visual["paths"][0]["points"] == [[plotted_x[0], 0], [plotted_x[1], 0]]
        assert (
            task.answer.check(parse_answer_input(answer, "real_set", contract=task.answer.contract))
            == "correct"
        )
        assert (
            task.answer.check(
                parse_answer_input(wrong_answer, "real_set", contract=task.answer.contract)
            )
            == "incorrect"
        )
        assert practice.replay(issued.record) == task
