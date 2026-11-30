"""Reveal and staged visuals for a single function-composition exercise."""

import pytest
import sympy as sp

from app.engine import practice as engine
from app.engine.analysis_composition_solution import (
    ADVANCED_VERSION,
    MIDDLE_TEMPLATES,
    VERSION,
    composition_prompt_visual,
    composition_steps,
)
from app.math_input import parse_math_input
from app.visuals.plot2d import validate_plot


def test_production_solution_payload_uses_the_composition_reveal_for_every_version(monkeypatch):
    import app.visuals.spec as visual_spec

    monkeypatch.setattr(
        visual_spec,
        "build_visual",
        lambda record: pytest.fail("Composition reveal must use its staged step visuals"),
    )

    versions = [VERSION, *MIDDLE_TEMPLATES, ADVANCED_VERSION]
    registry = engine._registry()
    for version in versions:
        generator = registry.get(version)
        task = generator.build(generator.draw(23))
        record = {"generator_version": version, "code": task.code}

        payload = visual_spec.solution_payload(task.steps, record)

        assert payload["steps"] == composition_steps(record)
        assert "visual" not in payload
        assert any(step.get("visual") for step in payload["steps"])


def test_reveal_substitutes_expands_and_explains_the_real_domain():
    generator = engine._registry().get(VERSION)
    params = next(
        generator.draw(seed)
        for seed in range(500)
        if (generator.draw(seed).form.a, generator.draw(seed).form.b, generator.draw(seed).form.c)
        == (2, 3, 1)
    )
    record = {"generator_version": VERSION, "code": generator.build(params).code}
    steps = composition_steps(record)

    assert [step["say"] for step in steps] == [
        "Apply the inner function first.",
        "Substitute into the outer function.",
        "Expand and simplify.",
        "State the composite domain.",
    ]
    assert steps[0]["latex"] == r"(f\circ g)(x)=f(g(x))"
    assert steps[0]["rules"][0]["latex"] == r"u=g(x)\quad\longmapsto\quad f(u)"
    assert steps[1]["latex"] == (r"\begin{gathered}f(g(x))=2g(x)+3\\=2(x^2+1)+3\end{gathered}")
    assert steps[2]["latex"] == r"f(g(x))=2x^2+5"
    assert steps[3]["latex"] == r"D_{f\circ g}=\mathbb R"
    assert r"ax^2+ac+b" in steps[2]["rules"][0]["latex"]
    assert steps[3]["rules"][0]["explanation"]
    assert steps[2]["visual"]["title"] == "Inner and composed functions"
    assert steps[2]["visual"]["paths"][0]["label"] == "Given inner function g(x)"
    assert steps[2]["visual"]["paths"][1]["label"] == "Composite f(g(x))"
    assert steps[2]["visual"]["paths"][0]["tone"] == "given"
    assert steps[2]["visual"]["paths"][1]["tone"] == "active"
    assert [point["label"] for point in steps[2]["visual"]["points"]] == ["g", "f(g)"]
    assert steps[2]["visual"]["x"][0] < 0 < steps[2]["visual"]["x"][1]
    assert steps[2]["visual"]["y"][0] < 0 < steps[2]["visual"]["y"][1]
    assert len(steps[2]["visual"]["paths"][0]["points"]) == 61

    x = sp.Symbol("x", real=True)
    task = generator.build(params)
    assert sp.expand(task.answer.expected - (2 * x**2 + 5)) == 0
    assert task.answer.check(parse_math_input("2*x^2+5", variables={"x": "real"})) == "correct"
    assert task.answer.check(parse_math_input("2*(x^2+1)+3", variables={"x": "real"})) == "correct"
    assert task.answer.check(parse_math_input("2*x^2+4", variables={"x": "real"})) == "incorrect"
    reversed_composition = parse_math_input("(2*x+3)^2+1", variables={"x": "real"})
    assert task.answer.check(reversed_composition) == "incorrect"


def test_unit_coefficient_is_omitted_in_the_concrete_reveal():
    generator = engine._registry().get(VERSION)
    params = next(
        generator.draw(seed)
        for seed in range(4000)
        if (generator.draw(seed).form.a, generator.draw(seed).form.b, generator.draw(seed).form.c)
        == (1, 2, 3)
    )
    record = {"generator_version": VERSION, "code": generator.build(params).code}
    steps = composition_steps(record)

    assert steps[1]["latex"] == (r"\begin{gathered}f(g(x))=g(x)+2\\=(x^2+3)+2\end{gathered}")
    assert steps[2]["latex"] == r"f(g(x))=x^2+5"
    assert "1g(" not in steps[1]["latex"]
    assert "1x^2" not in steps[2]["latex"]
    assert "coefficient is 1" in steps[2]["rules"][0]["explanation"]


@pytest.mark.parametrize(
    "version",
    (
        "elementary-composition-reciprocal-square-v1",
        "elementary-composition-root-power-v1",
    ),
)
def test_middle_composition_code_has_a_private_solution(version):
    generator = engine._registry().get(version)
    task = generator.build(generator.draw(0))
    record = {"generator_version": version, "code": task.code}

    steps = composition_steps(record)

    assert steps is not None
    assert len(steps) >= 4
    assert steps[0]["say"] == "Identify the functions and the composition order."


@pytest.mark.parametrize(
    "version",
    (
        "elementary-composition-reciprocal-square-v1",
        "elementary-composition-root-power-v1",
    ),
)
def test_middle_solution_matches_four_compositions_and_each_exact_domain(version):
    registry = engine._registry()
    generator = registry.get(version)
    x = sp.Symbol("x", real=True)
    seeds_by_parameters = {}
    for seed in range(1000):
        params = generator.draw(seed)
        seeds_by_parameters.setdefault((params.a, params.b, params.variant % 3), seed)
        if len(seeds_by_parameters) == 48:
            break
    assert len(seeds_by_parameters) == 48
    for seed in seeds_by_parameters.values():
        params = generator.draw(seed)
        task = generator.build(params)
        record = {"generator_version": version, "code": task.code}
        steps = composition_steps(record)
        prompt = composition_prompt_visual(record)
        assert steps is not None and prompt is not None
        validate_plot(prompt)
        expected_prompt_labels = (
            {"Given f left branch", "Given f right branch", "Given g(x)"}
            if "reciprocal-square" in version
            else {"Given f(x)", "Given g(x)"}
        )
        assert {path["label"] for path in prompt["paths"]} == expected_prompt_labels
        assert all("composite" not in path["label"].lower() for path in prompt["paths"])
        assert [path["tone"] for path in prompt["paths"]] == (
            ["given", "given", "given-secondary"]
            if "reciprocal-square" in version
            else ["given", "given-secondary"]
        )
        shift = (params.variant % 3 - 1) * params.b
        y_limit = max(12, 9 + abs(shift))
        assert prompt["y"] == ([-y_limit, y_limit] if "reciprocal-square" in version else [0, 6])
        for path in prompt["paths"]:
            assert all(prompt["y"][0] <= point[1] <= prompt["y"][1] for point in path["points"])
        assert [step["say"] for step in steps] == [
            "Identify the functions and the composition order.",
            "Substitute the full inner expression in each composition.",
            "Simplify each expression, but keep its original restrictions.",
            "Apply the domain conditions in the same order.",
            "Record every expression with its full domain.",
        ]
        for composition in (r"f(f(x))", r"f(g(x))", r"g(f(x))", r"g(g(x))"):
            assert composition in steps[1]["latex"]
        a, b, variant = params.a, params.b, params.variant
        source_f, source_g = (
            (sp.Integer(a) / x, x**2 + (variant % 3 - 1) * b)
            if "reciprocal-square" in version
            else (sp.sqrt(a * x), b * x**4)
        )
        assert sp.latex(source_f) in steps[0]["latex"]
        assert sp.latex(source_g) in steps[0]["latex"]
        assert "+-" not in steps[1]["latex"]
        assert "+0" not in steps[1]["latex"]
        assert all(
            "\\" not in rule["explanation"] for step in steps for rule in step.get("rules", [])
        )
        assert all(
            composition in rule["latex"]
            for composition, rule in zip(
                (r"FF(x)", r"FG(x)", r"GF(x)", r"GG(x)"),
                steps[1]["rules"],
                strict=True,
            )
        )
        if "root-power" in version:
            assert all(
                "1(" not in row and "1x" not in row for row in steps[1]["latex"].split(r"\\")
            )
            assert r"=1\left" not in steps[1]["latex"]

        answer = task.answer
        expected = answer.components
        a, b, variant = params.a, params.b, params.variant
        if "reciprocal-square" in version:
            shift = (variant % 3 - 1) * b
            formulas = (x, a / (x**2 + shift), a**2 / x**2 + shift, (x**2 + shift) ** 2 + shift)
            fg_domain = (
                sp.S.Reals
                if shift > 0
                else sp.S.Reals - sp.FiniteSet(0)
                if shift == 0
                else sp.S.Reals - sp.FiniteSet(-sp.sqrt(-shift), sp.sqrt(-shift))
            )
            domains = (
                sp.S.Reals - sp.FiniteSet(0),
                fg_domain,
                sp.S.Reals - sp.FiniteSet(0),
                sp.S.Reals,
            )
        else:
            f, g = sp.sqrt(a * x), b * x**4
            formulas = (f.subs(x, f), f.subs(x, g), g.subs(x, f), g.subs(x, g))
            domains = (sp.Interval(0, sp.oo), sp.S.Reals, sp.Interval(0, sp.oo), sp.S.Reals)
        for index, formula in enumerate(formulas):
            actual_formula, actual_domain = expected[2 * index : 2 * index + 2]
            assert sp.simplify(actual_formula.expected - formula) == 0
            assert actual_domain.expected == domains[index]
        domain_visual = steps[3]["visual"]
        assert domain_visual is not None
        validate_plot(domain_visual)
        assert [path["points"][0][1] for path in domain_visual["paths"]] == sorted(
            [path["points"][0][1] for path in domain_visual["paths"]], reverse=True
        )
        assert {path["label"].split()[0] for path in domain_visual["paths"]} == {
            "FF",
            "FG",
            "GF",
            "GG",
        }
        assert "rows 4 to 1 are ff, fg, gf and gg" in domain_visual["description"].lower()
        assert (
            "rays" in domain_visual["description"].lower()
            or "arrows" in domain_visual["description"].lower()
        )
        assert all(point.get("tone") for point in domain_visual["points"])
        assert len({(point["x"], point["y"]) for point in domain_visual["points"]}) == len(
            domain_visual["points"]
        )


@pytest.mark.parametrize(
    ("version", "seed", "required", "forbidden"),
    (
        ("elementary-composition-root-power-v1", 0, r"\sqrt{2}\sqrt{3x^4}", r"\sqrt{23x^4}"),
        ("elementary-composition-reciprocal-square-v1", 0, "", "+-"),
    ),
)
def test_middle_substitution_copy_is_unambiguous_and_domain_text_is_clean(
    version, seed, required, forbidden
):
    generator = engine._registry().get(version)
    params = (
        next(
            generator.draw(candidate)
            for candidate in range(500)
            if (generator.draw(candidate).a, generator.draw(candidate).b) == (2, 3)
        )
        if required
        else generator.draw(seed)
    )
    steps = composition_steps({"generator_version": version, "code": generator.build(params).code})
    substitution = steps[1]
    if required:
        assert required in substitution["latex"]
    assert forbidden not in substitution["latex"]
    assert all(rule["latex"] in substitution["latex"] for rule in substitution["rules"])
    if "reciprocal-square" in version:
        domain_copy = steps[3]["latex"]
        assert "+-" not in domain_copy
        assert "+0" not in domain_copy


def test_all_125_parameter_triples_match_the_existing_answer():
    generator = engine._registry().get(VERSION)
    observed: set[tuple[int, int, int]] = set()
    for seed in range(4000):
        params = generator.draw(seed)
        a, b, c = params.form.a, params.form.b, params.form.c
        triple = (a, b, c)
        observed.add(triple)
        record = {"generator_version": VERSION, "code": generator.build(params).code}
        steps = composition_steps(record)
        expected = a * sp.Symbol("x", real=True) ** 2 + a * c + b
        assert sp.expand(generator.build(params).answer.expected - expected) == 0
        coefficient = "" if a == 1 else str(a)
        assert steps[1]["latex"] == (
            rf"\begin{{gathered}}f(g(x))={coefficient}g(x)+{b}\\"
            rf"={coefficient}(x^2+{c})+{b}\end{{gathered}}"
        )
        expanded = rf"x^2+{a * c + b}" if a == 1 else rf"{a}x^2+{a * c + b}"
        assert steps[2]["latex"] == rf"f(g(x))={expanded}"
        if len(observed) == 125:
            break
    assert len(observed) == 125


def test_prompt_shows_given_inner_graph_and_reveal_adds_the_composite():
    generator = engine._registry().get(VERSION)
    params = next(
        generator.draw(seed)
        for seed in range(500)
        if generator.draw(seed).form.a == 1 and generator.draw(seed).form.b == 1
    )
    record = {"generator_version": VERSION, "code": generator.build(params).code}
    prompt = composition_prompt_visual(record)
    steps = composition_steps(record)

    assert prompt["title"] == "Given inner function"
    assert [path["label"] for path in prompt["paths"]] == ["Given inner function g(x)"]
    assert prompt["x"][0] < 0 < prompt["x"][1]
    assert prompt["y"][0] < 0 < prompt["y"][1]
    assert steps[0].get("visual") is None
    assert "Marked points are their vertices" in steps[2]["visual"]["description"]


def test_malformed_or_unrelated_records_are_rejected():
    assert composition_steps({"generator_version": "other", "code": "invalid"}) is None
    assert composition_prompt_visual({"generator_version": "other", "code": "invalid"}) is None


def test_composition_record_shape_and_code_version_are_checked():
    generator = engine._registry().get(VERSION)
    params = generator.draw(0)
    code = generator.build(params).code
    with pytest.raises(ValueError, match="Invalid composition problem record"):
        composition_steps({"generator_version": VERSION, "code": code, "extra": "data"})
    with pytest.raises(ValueError, match="Invalid composition problem record"):
        composition_steps({"generator_version": VERSION, "code": 3})

    other_version = next(
        version
        for version in engine._registry().versions()
        if version.startswith("analysis1-") and version != VERSION
    )
    other = engine._registry().get(other_version)
    with pytest.raises(ValueError, match="Composition version differs from its code"):
        composition_steps({"generator_version": VERSION, "code": other.build(other.draw(0)).code})


@pytest.mark.parametrize(
    "version,other_version",
    (
        ("elementary-composition-reciprocal-square-v1", "elementary-composition-root-power-v1"),
        ("elementary-composition-root-power-v1", "elementary-composition-reciprocal-square-v1"),
    ),
)
def test_middle_composition_records_reject_malformed_and_cross_version_codes(
    version, other_version
):
    registry = engine._registry()
    generator = registry.get(version)
    other = registry.get(other_version)
    code = generator.build(generator.draw(0)).code
    with pytest.raises(ValueError, match="Invalid composition problem record"):
        composition_steps({"generator_version": version, "code": code, "extra": "data"})
    with pytest.raises(ValueError, match="Invalid composition problem record"):
        composition_steps({"generator_version": version, "code": 7})
    with pytest.raises(ValueError, match="Composition version differs from its code"):
        composition_steps({"generator_version": version, "code": other.build(other.draw(0)).code})
