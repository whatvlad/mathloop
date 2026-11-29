import sympy as sp

from app.engine import practice as engine

VERSION = "elementary-composition-three-function-v1"


def test_advanced_provider_is_not_added_to_the_production_topic_pool():
    from app.engine.topics.catalogue import topics

    assert all(
        VERSION not in {choice.generator for choices in topic.levels.values() for choice in choices}
        for topic in topics().values()
    )


def test_advanced_composition_generator_has_exact_chain_and_domain():
    generator = engine._registry().get(VERSION)
    x = sp.Symbol("x", real=True)
    observed = set()
    for seed in range(1000):
        params = generator.draw(seed)
        d = params.a + params.variant % 2
        observed.add((params.a, params.b, params.c, params.variant % 2))
        task = generator.build(params)
        formula, domain = task.answer.components
        q = sp.sqrt(sp.Rational(params.c * params.b + d**2, params.b))
        boundary = sp.sqrt(params.c)
        expected_domain = sp.Union(
            sp.Interval(-sp.oo, -q, right_open=True),
            sp.Interval(-q, -boundary, left_open=True),
            sp.Interval(boundary, q, right_open=True),
            sp.Interval(q, sp.oo, left_open=True),
        )
        expected_formula = 1 / (sp.sqrt(params.b * (x**2 - params.c)) - d)
        assert sp.simplify(formula.expected - expected_formula) == 0
        assert domain.expected == expected_domain
        assert "f(g(h(x)))" in task.statement
        assert {"f", "g", "h"}.issubset(set(task.statement))
        if len(observed) == 128:
            break
    assert len(observed) == 128


def test_advanced_composition_visuals_show_given_functions_and_domain_rows():
    from app.engine.analysis_composition_solution import (
        composition_prompt_visual,
        composition_steps,
    )
    from app.visuals.plot2d import validate_plot

    generator = engine._registry().get(VERSION)
    task = generator.build(generator.draw(0))
    record = {"generator_version": VERSION, "code": task.code}
    prompt = composition_prompt_visual(record)
    steps = composition_steps(record)

    assert prompt is not None
    assert {path["label"] for path in prompt["paths"]} == {
        "Given f(v) left branch",
        "Given f(v) right branch",
        "Given g(u)",
        "Given h(x)",
    }
    assert [path["tone"] for path in prompt["paths"]] == [
        "given",
        "given",
        "given-secondary",
        "given-tertiary",
    ]
    validate_plot(prompt)
    assert steps is not None
    assert steps[4]["visual"]["layout"] == "number-line"
    validate_plot(steps[4]["visual"])
    params = generator.draw(0)
    d = params.a + params.variant % 2
    b, c = params.b, params.c
    b_tex = "" if b == 1 else str(b)
    radicand = rf"{b_tex}(x^2-{c})" if b != 1 else rf"x^2-{c}"
    assert rf"\sqrt{{{radicand}}}-{d}\ne0" in steps[2]["rules"][0]["latex"]
    assert f"input equals {d}" in steps[2]["rules"][0]["explanation"]
    assert rf"\sqrt{{{radicand}}}={d}" in steps[3]["latex"]
    assert "Since b is" not in steps[1]["rules"][0]["explanation"]
    assert all(step.get("say") and step.get("latex") for step in steps)


def test_advanced_graphs_cover_all_four_allowed_branches_at_parameter_extremes():
    from app.engine.analysis_composition_solution import (
        _advanced_composite_graph,
        _advanced_domain_line,
    )
    from app.visuals.plot2d import validate_plot

    generator = engine._registry().get(VERSION)
    seen = set()
    for seed in range(1000):
        params = generator.draw(seed)
        key = (params.a, params.b, params.c, params.variant % 2)
        if key in seen:
            continue
        seen.add(key)
        d = params.a + params.variant % 2
        boundary = sp.sqrt(params.c)
        excluded = sp.sqrt(sp.Rational(params.c * params.b + d**2, params.b))
        graph = _advanced_composite_graph(params)
        domain = _advanced_domain_line(params)
        validate_plot(graph)
        validate_plot(domain)
        assert [path["label"] for path in graph["paths"]] == [
            "F(x) left outer branch",
            "F(x) left inner branch",
            "F(x) right inner branch",
            "F(x) right outer branch",
        ]
        x_points = [[point[0] for point in path["points"]] for path in graph["paths"]]
        assert max(x_points[0]) < -float(excluded)
        assert min(x_points[1]) > -float(excluded)
        assert max(x_points[1]) <= -float(boundary)
        assert min(x_points[2]) >= float(boundary)
        assert max(x_points[2]) < float(excluded)
        assert min(x_points[3]) > float(excluded)
        assert min(x_points[0]) == graph["x"][0]
        assert max(x_points[3]) == graph["x"][1]
        boundary_points = [point for point in graph["points"] if point["included"]]
        assert {round(point["x"], 8) for point in boundary_points} == {
            round(float(boundary), 8),
            round(-float(boundary), 8),
        }
        assert len(domain["points"]) == 4
        assert sum(point["included"] for point in domain["points"]) == 2
    assert len(seen) == 128
