"""Reveal steps for the existing inverse of a restricted quadratic branch."""

import pytest
import sympy as sp

from app.engine import practice as engine
from app.engine.analysis_inverse_quadratic_solution import (
    VERSION,
    inverse_quadratic_steps,
    prompt_visual,
)


@pytest.mark.parametrize("variant_parity, sign", [(0, -1), (1, 1)])
def test_solution_derives_range_inverse_and_branch_sign(variant_parity, sign):
    generator = engine._registry().get(VERSION)
    seed = next(
        candidate
        for candidate in range(200)
        if generator.draw(candidate).variant % 2 == variant_parity
    )
    params = generator.draw(seed)
    record = {"generator_version": VERSION, "code": generator.build(params).code}

    steps = inverse_quadratic_steps(record)
    assert [step["say"] for step in steps] == [
        "Use the stated half-line branch.",
        "Find the least output value.",
        "Solve for the original input.",
        "Choose the root that stays on the branch.",
        "Show that every larger output occurs.",
        "Swap the input and output variables.",
        "Read the inverse domain and range.",
        "Check both inverse identities.",
    ]
    domain = rf"(-\infty,{params.a}]" if sign < 0 else rf"[{params.a},\infty)"
    assert steps[0]["latex"] == rf"D_f={domain},\qquad f(x)=(x-{params.a})^2-{params.b}"
    bound_step = (
        rf"(x-{params.a})^2\ge0\quad\Longrightarrow\quad "
        rf"f(x)\ge-{params.b},\quad f({params.a})=-{params.b}"
    )
    assert steps[1]["latex"] == bound_step
    branch_formula = "+" if sign > 0 else "-"
    assert steps[2]["latex"].startswith(rf"y=(x-{params.a})^2-{params.b}")
    branch_constraint = r"\ge" if sign > 0 else r"\le"
    assert steps[3]["latex"] == (
        rf"x-{params.a} {branch_constraint} 0\quad\Longrightarrow\quad "
        rf"x={params.a}{branch_formula}\sqrt{{y+{params.b}}}"
    )
    assert steps[4]["latex"].startswith(rf"y\ge-{params.b}")
    assert steps[5]["latex"] == (
        rf"f^{{-1}}(x)={params.a}{'+' if sign > 0 else '-'}\sqrt{{x+{params.b}}}"
    )
    assert steps[6]["latex"] == (
        rf"D_{{f^{{-1}}}}=R_f=[-{params.b},\infty),\quad R_{{f^{{-1}}}}=D_f={domain}"
    )
    assert steps[6]["visual"]["layout"] == "number-line"
    assert steps[5]["visual"]["kind"] == "plot2d"
    assert [step.get("visual") for step in steps[:5]] == [None] * 5

    y = sp.Symbol("y", real=True)
    inverse = params.a + sign * sp.sqrt(y + params.b)
    for value in (-params.b, -params.b + 1, -params.b + 4, -params.b + 9):
        x_value = inverse.subs(y, value)
        assert (x_value >= params.a) if sign > 0 else (x_value <= params.a)
        assert sp.simplify((x_value - params.a) ** 2 - params.b - value) == 0

    statement_plot = prompt_visual(record)
    assert [path["label"] for path in statement_plot["paths"]] == [
        f"Given {'right' if sign > 0 else 'left'} branch"
    ]
    assert not statement_plot.get("points")
    final_plot = steps[5]["visual"]
    assert [path["label"] for path in final_plot["paths"]] == [
        "Given function",
        "y = x",
        "Inverse function",
    ]
    assert final_plot["paths"][1].get("tone") is None
    points = final_plot["points"]
    assert [point["label"] for point in points] == [
        f"({params.a},-{params.b})",
        f"(-{params.b},{params.a})",
    ]
    assert "tone" not in points[0] and "tone" not in points[1]
    assert f"Function vertex ({params.a},-{params.b})" in final_plot["description"]
    assert f"Inverse vertex (-{params.b},{params.a})" in final_plot["description"]
    assert [(point["x"], point["y"], point["included"]) for point in points] == [
        (float(params.a), float(-params.b), True),
        (float(-params.b), float(params.a), True),
    ]


def test_rejects_malformed_or_unrelated_records():
    assert (
        inverse_quadratic_steps({"generator_version": "some-other-version", "code": "bad"}) is None
    )
    with pytest.raises(ValueError, match="Invalid inverse-quadratic problem record"):
        inverse_quadratic_steps({"generator_version": VERSION, "code": "bad", "answer": "private"})


def test_number_line_marks_closed_range_ray():
    generator = engine._registry().get(VERSION)
    params = generator.draw(next(seed for seed in range(100) if generator.draw(seed).variant % 2))
    record = {"generator_version": VERSION, "code": generator.build(params).code}
    visual = inverse_quadratic_steps(record)[6]["visual"]
    assert visual["points"] == [
        {"label": str(-params.b), "x": -params.b, "y": 0, "included": True, "tone": "domain"}
    ]
    assert visual["paths"][0]["arrow"] is True


@pytest.mark.parametrize(
    ("version", "template", "level"),
    [
        ("elementary-inverse-quadratic-scaled-branch-v1", "inverse-quadratic-scaled-branch", 3),
        ("elementary-inverse-quadratic-general-branch-v1", "inverse-quadratic-general-branch", 4),
    ],
)
def test_new_quadratic_inverse_families_have_exact_answers_steps_and_graphs(
    version, template, level
):
    generator = engine._registry().get(version)
    assert generator.template == template
    assert generator.difficulty == level
    x = sp.Symbol("x", real=True)
    y = sp.Symbol("y", real=True)
    for seed in (3, 27, 105):
        params = generator.draw(seed)
        task = generator.build(params)
        issued = engine.render(task, engine._registry())
        steps = inverse_quadratic_steps(issued.record)
        assert steps is not None and len(steps) >= 7
        assert any(step.get("rules") for step in steps)
        assert steps[0]["visual"]["paths"][0]["label"].startswith("Given")
        assert steps[-2]["visual"]["paths"]
        if template == "inverse-quadratic-scaled-branch":
            coefficient, shift, offset = params.a, params.b, params.c
            direction = 1 if params.variant % 2 else -1
            original = coefficient * (x - shift) ** 2 - offset
            inverse = shift + direction * sp.sqrt((y + offset) / coefficient)
            expected_source_domain = (
                sp.Interval(shift, sp.oo) if direction > 0 else sp.Interval(-sp.oo, shift)
            )
            expected_inverse_domain = sp.Interval(-offset, sp.oo)
            assert "divide" in steps[1]["say"].lower()
        else:
            coefficient, linear, constant = params.a, params.b, params.c
            vertex = -sp.Rational(linear, 2 * coefficient)
            minimum = sp.Rational(4 * coefficient * constant - linear**2, 4 * coefficient)
            direction = 1 if params.variant % 2 else -1
            original = coefficient * x**2 + linear * x + constant
            inverse = vertex + direction * sp.sqrt((y - minimum) / coefficient)
            expected_source_domain = (
                sp.Interval(vertex, sp.oo) if direction > 0 else sp.Interval(-sp.oo, vertex)
            )
            expected_inverse_domain = sp.Interval(minimum, sp.oo)
            assert "complete the square" in steps[1]["say"].lower()
        assert sp.simplify(task.answer.components[0].expected.subs(x, y) - inverse) == 0
        assert task.answer.components[1].expected == expected_inverse_domain
        assert task.answer.components[2].expected == expected_source_domain
        assert sp.simplify(original.subs(x, inverse) - y) == 0
        assert prompt_visual(issued.record)["paths"]


def test_all_generated_shift_and_branch_cases_match_independent_range_calculation():
    generator = engine._registry().get(VERSION)
    seen: dict[tuple[int, int, int], int] = {}
    for seed in range(5000):
        params = generator.draw(seed)
        key = (params.a, params.b, params.variant % 2)
        seen.setdefault(key, seed)
        if len(seen) == 32:
            break
    assert len(seen) == 32

    y = sp.Symbol("y", real=True)
    for (a, b, parity), seed in seen.items():
        params = generator.draw(seed)
        sign = 1 if parity else -1
        domain = rf"[{a},\infty)" if sign > 0 else rf"(-\infty,{a}]"
        record = {"generator_version": VERSION, "code": generator.build(params).code}
        steps = inverse_quadratic_steps(record)
        generated_answer = generator.build(params).answer
        x = sp.Symbol("x", real=True)
        assert (
            sp.simplify(generated_answer.components[0].expected - (a + sign * sp.sqrt(x + b))) == 0
        )
        assert generated_answer.components[1].expected == sp.Interval(-b, sp.oo)
        assert generated_answer.components[2].expected == (
            sp.Interval(a, sp.oo) if sign > 0 else sp.Interval(-sp.oo, a)
        )
        expected_formula = rf"f^{{-1}}(x)={a}{'+' if sign > 0 else '-'}\sqrt{{x+{b}}}"
        assert steps[5]["latex"] == expected_formula
        assert steps[6]["latex"] == (
            rf"D_{{f^{{-1}}}}=R_f=[-{b},\infty),\quad "
            rf"R_{{f^{{-1}}}}=D_f={domain}"
        )
        endpoint = steps[6]["visual"]["points"][0]
        assert (endpoint["x"], endpoint["included"]) == (float(-b), True)

        for value in (-b, -b + 1, -b + 4):
            x_value = a + sign * sp.sqrt(value + b)
            assert (x_value >= a) if sign > 0 else (x_value <= a)
            assert sp.simplify((x_value - a) ** 2 - b - value) == 0
            wrong_input = a - sign * sp.sqrt(value + b)
            if value > -b:
                assert wrong_input < a if sign > 0 else wrong_input > a
        inverse = a + sign * sp.sqrt(y + b)
        assert sp.simplify((inverse - a) ** 2 - b - y) == 0
