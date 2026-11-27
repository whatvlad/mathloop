"""Reveal and staged visuals for the existing restricted semicircle inverse."""

import pytest
import sympy as sp

from app.engine import practice as engine
from app.engine.analysis_inverse_semicircle_solution import (
    VERSION,
    inverse_semicircle_steps,
    prompt_visual,
)


@pytest.mark.parametrize("seed", range(6))
def test_solution_derives_range_attainment_and_negative_inverse_branch(seed):
    generator = engine._registry().get(VERSION)
    params = generator.draw(seed)
    record = {"generator_version": VERSION, "code": generator.build(params).code}

    steps = inverse_semicircle_steps(record)
    assert [step["say"] for step in steps] == [
        "Use the stated quarter-circle arc.",
        "Find the full range.",
        "Show that every value in the interval occurs.",
        "Solve for the original input.",
        "Choose the root on the original interval.",
        "Read the inverse domain and range.",
        "Check both inverse identities.",
    ]
    a, b = params.a, params.b
    lower = b - a
    assert steps[0]["latex"] == rf"D_f=[-{a},0],\quad f(x)={b}-\sqrt{{{a**2}-x^2}}"
    assert steps[1]["latex"] == (
        rf"0\le\sqrt{{{a**2}-x^2}}\le{a}\quad\Longrightarrow\quad "
        rf"{lower}\le f(x)\le{b},\quad f(-{a})={b},\quad f(0)={lower}"
    )
    assert "increases" in steps[0]["rules"][0]["explanation"]
    assert "decreases from b to b - a" in steps[0]["rules"][0]["explanation"]
    assert "f(x)=b" in steps[0]["rules"][0]["latex"]
    assert steps[2]["latex"].startswith(rf"{lower}\le y\le{b}\Longrightarrow t={b}-y\in[0,{a}]")
    assert rf"({b}-y)^2" not in steps[2]["latex"]
    assert steps[3]["latex"].startswith(rf"y={b}-\sqrt{{{a**2}-x^2}}")
    assert steps[4]["latex"] == (rf"x\le0\quad\Longrightarrow\quad x=-\sqrt{{{a**2}-({b}-y)^2}}")
    assert steps[2]["rules"][0]["latex"].startswith(rf"0\le t\le{a}")
    assert steps[2]["rules"][0]["latex"].endswith(rf"{a**2}-x^2=t^2")
    assert steps[2]["rules"][0]["explanation"]
    assert steps[3]["rules"][0]["explanation"] == (
        f"These conditions give {lower} ≤ y ≤ {b}. "
        "The square equation alone does not yet select the original input."
    )
    assert steps[6]["rules"][0]["explanation"] == (
        f"On the inverse domain x ≤ {b}, so the first square root equals {b} - x. "
        "On the original domain x ≤ 0, so -|x| = x."
    )
    assert steps[5]["latex"] == (
        rf"f^{{-1}}(x)=-\sqrt{{{a**2}-({b}-x)^2}},\quad "
        rf"D_{{f^{{-1}}}}=R_f=[{lower},{b}],\quad "
        rf"R_{{f^{{-1}}}}=D_f=[-{a},0]"
    )
    assert steps[4]["visual"]["title"] == "Function and inverse"
    assert steps[5]["visual"]["layout"] == "number-line"
    assert steps[5]["visual"]["xLabel"] == "x (domain of inverse)"

    x = sp.Symbol("x", real=True)
    inverse = -sp.sqrt(a**2 - (b - x) ** 2)
    answer = generator.build(params).answer
    assert sp.simplify(answer.components[0].expected - inverse) == 0
    assert answer.components[1].expected == sp.Interval(b - a, b)
    assert answer.components[2].expected == sp.Interval(-a, 0)


def test_prompt_shows_only_given_arc_and_reveal_adds_reflection():
    generator = engine._registry().get(VERSION)
    params = generator.draw(
        next(
            seed
            for seed in range(500)
            if generator.draw(seed).a == 1 and generator.draw(seed).b == 4
        )
    )
    record = {"generator_version": VERSION, "code": generator.build(params).code}
    statement = prompt_visual(record)
    steps = inverse_semicircle_steps(record)

    assert statement["title"] == "Given restricted semicircle arc"
    assert statement["x"] == [-2.0, 5.0]
    assert statement["y"] == [-2.0, 5.0]
    assert [path["label"] for path in statement["paths"]] == ["Given function"]
    assert [(point["x"], point["y"], point["included"]) for point in statement["points"]] == [
        (-float(params.a), float(params.b), True),
        (0.0, float(params.b - params.a), True),
    ]
    graph = steps[4]["visual"]
    assert [path["label"] for path in graph["paths"]] == [
        "Given function",
        "y = x",
        "Inverse function",
    ]
    assert graph["paths"][1].get("tone") is None
    assert graph["x"] == [-2.0, 5.0]
    assert graph["y"] == [-2.0, 5.0]
    expected_vertices = list(
        dict.fromkeys(
            [
                (-float(params.a), float(params.b), True),
                (0.0, float(params.b - params.a), True),
                (float(params.b), float(-params.a), True),
                (float(params.b - params.a), 0.0, True),
            ]
        )
    )
    assert [
        (point["x"], point["y"], point["included"]) for point in graph["points"]
    ] == expected_vertices
    assert steps[5]["visual"]["points"] == [
        {
            "label": str(params.b - params.a),
            "x": float(params.b - params.a),
            "y": 0,
            "included": True,
        },
        {"label": str(params.b), "x": float(params.b), "y": 0, "included": True},
    ]


def test_all_parameter_pairs_match_attained_range_and_both_inverse_identities():
    generator = engine._registry().get(VERSION)
    by_pair: dict[tuple[int, int], int] = {}
    for seed in range(5000):
        params = generator.draw(seed)
        by_pair.setdefault((params.a, params.b), seed)
        if len(by_pair) == 16:
            break
    assert len(by_pair) == 16

    t = sp.Symbol("t", real=True)
    for (a, b), seed in by_pair.items():
        params = generator.draw(seed)
        record = {"generator_version": VERSION, "code": generator.build(params).code}
        steps = inverse_semicircle_steps(record)
        answer = generator.build(params).answer
        expected = -sp.sqrt(a**2 - (b - t) ** 2)
        actual = answer.components[0].expected.subs(sp.Symbol("x", real=True), t)
        assert sp.simplify(actual - expected) == 0
        assert answer.components[1].expected == sp.Interval(b - a, b)
        assert answer.components[2].expected == sp.Interval(-a, 0)
        assert steps[5]["latex"] == (
            rf"f^{{-1}}(x)=-\sqrt{{{a**2}-({b}-x)^2}},\quad "
            rf"D_{{f^{{-1}}}}=R_f=[{b - a},{b}],\quad "
            rf"R_{{f^{{-1}}}}=D_f=[-{a},0]"
        )
        for y in (b - a, sp.Rational(2 * b - a, 2), b):
            x_value = -sp.sqrt(a**2 - (b - y) ** 2)
            assert -a <= x_value <= 0
            assert sp.simplify(b - sp.sqrt(a**2 - x_value**2) - y) == 0
        for x_value in (-a, sp.Rational(-a, 2), 0):
            y_value = b - sp.sqrt(a**2 - x_value**2)
            inverse_value = -sp.sqrt(a**2 - (b - y_value) ** 2)
            assert sp.simplify(inverse_value - x_value) == 0


@pytest.mark.parametrize(
    ("version", "template", "level"),
    [
        (
            "elementary-inverse-semicircle-shifted-right-branch-v1",
            "inverse-semicircle-shifted-right-branch",
            3,
        ),
        (
            "elementary-inverse-semicircle-scaled-left-branch-v1",
            "inverse-semicircle-scaled-left-branch",
            4,
        ),
    ],
)
def test_new_semicircle_inverse_families_preserve_branches_and_exact_sets(version, template, level):
    generator = engine._registry().get(version)
    assert generator.template == template
    assert generator.difficulty == level
    x = sp.Symbol("x", real=True)
    y = sp.Symbol("y", real=True)
    for seed in range(12):
        params = generator.draw(seed)
        task = generator.build(params)
        if template == "inverse-semicircle-shifted-right-branch":
            original = params.c - sp.sqrt(params.a**2 - (x - params.b) ** 2)
            inverse = params.b + sp.sqrt(params.a**2 - (params.c - y) ** 2)
            inverse_domain = sp.Interval(params.c - params.a, params.c)
            inverse_range = sp.Interval(params.b, params.b + params.a)
        else:
            scale = 2 + params.variant % 3
            original = params.c - scale * sp.sqrt(params.a**2 - (x - params.b) ** 2)
            inverse = params.b - sp.sqrt(params.a**2 - ((params.c - y) / scale) ** 2)
            inverse_domain = sp.Interval(params.c - scale * params.a, params.c)
            inverse_range = sp.Interval(params.b - params.a, params.b)
        actual_inverse = task.answer.components[0].expected.subs(x, y)
        assert sp.simplify(actual_inverse - inverse) == 0
        assert task.answer.components[1].expected == inverse_domain
        assert task.answer.components[2].expected == inverse_range
        for y_value in (
            inverse_domain.start,
            sp.Rational(inverse_domain.start + inverse_domain.end, 2),
            inverse_domain.end,
        ):
            inverse_value = actual_inverse.subs(y, y_value)
            assert sp.simplify(original.subs(x, inverse_value) - y_value) == 0
        steps = inverse_semicircle_steps(engine.render(task, engine._registry()).record)
        assert steps is not None and len(steps) >= 6
        assert any(step.get("rules") for step in steps)
        assert any(step.get("visual", {}).get("layout") == "number-line" for step in steps)
        assert prompt_visual(engine.render(task, engine._registry()).record)["paths"]


def test_rejects_malformed_or_unrelated_records():
    assert inverse_semicircle_steps({"generator_version": "other", "code": "invalid"}) is None
    with pytest.raises(ValueError, match="Invalid inverse-semicircle problem record"):
        inverse_semicircle_steps({"generator_version": VERSION, "code": "bad", "answer": "private"})
