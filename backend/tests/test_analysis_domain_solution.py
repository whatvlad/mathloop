"""The revealed graph and steps match the frozen real-domain problem."""

import itertools
import sys
from dataclasses import replace

import pytest
import sympy as sp

from app.engine import catalogue
from app.engine import practice as engine
from app.engine.generators._elementary_common import ElementaryParams
from app.engine.rendering import render
from app.engine.topics.catalogue import Choice
from app.math_input import parse_answer_input
from app.visuals import spec
from app.visuals.plot2d import validate_plot

VERSION = "elementary-domain-exponential-root-v1"
QUOTIENT_VERSION = "elementary-domain-root-quotient-v1"
LOG_RATIO_VERSION = "elementary-domain-log-ratio-v1"
QUARTIC_VERSION = "elementary-domain-quartic-root-v1"
ROOT_RATIONAL_VERSION = "elementary-domain-root-rational-v1"
RATIONAL_VERSION = "elementary-domain-rational-v1"
ARCSIN_VERSION = "elementary-domain-arcsin-affine-v1"
ARCTAN_VERSION = "elementary-domain-arctan-rational-v1"
ARCCOS_VERSION = "elementary-domain-arccos-square-v1"
ARCSIN_SQUARE_VERSION = "elementary-domain-arcsin-square-v1"
ARCCOT_VERSION = "elementary-domain-arccot-affine-v1"
QUADRATIC_RATIONAL_VERSION = "elementary-domain-quadratic-rational-v1"
PIECEWISE_DOMAIN_VERSION = "analysis-piecewise-domain-v1"
LOG_BASIC_VERSION = "analysis-log-fraction-basic-v1"
LOG_ADVANCED_VERSION = "analysis-log-fraction-advanced-v1"
ROOT_FRACTION_VERSION = "analysis-root-fraction-v1"
DENROOT_BASIC_VERSION = "analysis-denroot-basic-v1"
DENROOT_ADVANCED_VERSION = "analysis-denroot-advanced-v1"
RATIONAL_THREE_VERSION = "analysis-rational-three-v1"
ARCTAN_MIDDLE_VERSION = "analysis-arctan-fraction-middle-v1"
ARCTAN_ADVANCED_VERSION = "analysis-arctan-fraction-advanced-v1"
PIECEWISE_BASIC_VERSION = "analysis-piecewise-domain-basic-v1"
PIECEWISE_MIDDLE_VERSION = "analysis-piecewise-domain-middle-v1"
ROOT_QUADRATIC_MIDDLE_VERSION = "analysis-root-quadratic-middle-v1"
ROOT_QUADRATIC_ADVANCED_VERSION = "analysis-root-quadratic-advanced-v1"
ARCSIN_AFFINE_MIDDLE_VERSION = "analysis-arcsin-affine-middle-v1"
ARCSIN_AFFINE_ADVANCED_VERSION = "analysis-arcsin-affine-advanced-v1"
QUARTIC_MIDDLE_VERSION = "analysis-quartic-root-middle-v1"
QUARTIC_ADVANCED_VERSION = "analysis-quartic-root-advanced-v1"
ARCCOT_MIDDLE_VERSION = "analysis-arccot-domain-middle-v1"
ARCCOT_ADVANCED_VERSION = "analysis-arccot-domain-advanced-v1"
CANCEL_MIDDLE_VERSION = "analysis-cancel-domain-middle-v1"
ARCSIN_SQUARE_BASIC_VERSION = "analysis-arcsin-square-basic-v1"
ARCSIN_SQUARE_ADVANCED_VERSION = "analysis-arcsin-square-advanced-v1"
ARCCOS_SQUARE_BASIC_VERSION = "analysis-arccos-square-basic-v1"
ARCCOS_SQUARE_ADVANCED_VERSION = "analysis-arccos-square-advanced-v1"


def test_arctan_rational_domain_excludes_denominator_zero():
    from app.engine.analysis_domain_solution import explain_arctan_rational

    generator = engine._registry().get(ARCTAN_VERSION)
    for a, b in itertools.product(range(1, 5), repeat=2):
        params = ElementaryParams(seed=0, a=a, b=b, c=1, variant=0)
        task = generator.build(params)
        assert task.answer.expected == sp.S.Reals - sp.FiniteSet(a)
        steps = explain_arctan_rational(params)
        visual = validate_plot(steps[-1]["visual"])
        assert [(p["x"], p["included"]) for p in visual["points"]] == [(a, False)]
        assert len(visual["paths"]) == 2 and all(path["arrow"] for path in visual["paths"])
        for text, outcome in [(f"R\\{{{a}}}", "correct"), ("R", "incorrect")]:
            tree = parse_answer_input(text, "real_set", contract=task.answer.contract)
            assert task.answer.check(tree) == outcome


def test_arctan_rational_reveal_preserves_code_and_stored_steps():
    generator = engine._registry().get(ARCTAN_VERSION)
    for seed in (0, 1, 2):
        task = generator.build(generator.draw(seed))
        issued = render(task, engine._registry())
        stored = issued.steps
        payload = spec.solution_payload(stored, issued.record)
        assert len(payload["steps"]) == 4
        assert payload["steps"][-1]["visual"]["kind"] == "plot2d"
        assert issued.steps == stored and engine.replay(issued.record) == task


def test_arcsin_affine_domain_has_exact_closed_endpoints():
    from app.engine.analysis_domain_solution import explain_arcsin_affine

    generator = engine._registry().get(ARCSIN_VERSION)
    for a, b in itertools.product(range(1, 5), repeat=2):
        params = ElementaryParams(seed=0, a=a, b=b, c=1, variant=0)
        left, right = sp.Rational(b - 1, a), sp.Rational(b + 1, a)
        task = generator.build(params)
        assert task.answer.expected == sp.Interval(left, right)
        steps = explain_arcsin_affine(params)
        linear = "x" if a == 1 else f"{a}x"
        # The shipped v1 statement keeps "1x" (immutable); the derived reveal does not.
        assert all("1x" not in step["latex"] for step in steps)
        assert steps[0]["latex"] == rf"-1\le {linear}-{b}\le 1"
        if a == 1:
            assert len(steps) == 3
            assert steps[1]["say"] == f"Add {b} throughout; x is now isolated."
            assert steps[1]["latex"] == rf"{b - 1}\le x\le {b + 1}"
        else:
            assert len(steps) == 4
            assert steps[1]["latex"] == rf"{b - 1}\le {a}x\le {b + 1}"
            assert steps[2]["say"] == f"Divide throughout by {a}."
            assert steps[2]["rules"][0]["latex"] == rf"{a}>0"
        visual = validate_plot(steps[-1]["visual"])
        assert [(p["x"], p["included"]) for p in visual["points"]] == [
            (float(left), True),
            (float(right), True),
        ]
        assert [p["label"] for p in visual["points"]] == [str(left), str(right)]
        for text, outcome in [(f"[{left},{right}]", "correct"), (f"({left},{right})", "incorrect")]:
            tree = parse_answer_input(text, "real_set", contract=task.answer.contract)
            assert task.answer.check(tree) == outcome


def test_arcsin_affine_reveal_preserves_code_and_stored_steps():
    from app.engine.analysis_domain_solution import explain_arcsin_affine

    generator = engine._registry().get(ARCSIN_VERSION)
    unit_seed = next(seed for seed in range(100) if generator.draw(seed).a == 1)
    for seed in (0, 1, 2, unit_seed):
        params = generator.draw(seed)
        task = generator.build(params)
        issued = render(task, engine._registry())
        stored = issued.steps
        payload = spec.solution_payload(stored, issued.record)
        assert all("1x" not in step["latex"] for step in payload["steps"])
        assert payload["steps"] == explain_arcsin_affine(params)
        assert len(payload["steps"]) in (3, 4)
        assert payload["steps"][-1]["visual"]["kind"] == "plot2d"
        assert issued.steps == stored and engine.replay(issued.record) == task


@pytest.mark.parametrize(
    ("version", "advanced"),
    [(ARCSIN_AFFINE_MIDDLE_VERSION, False), (ARCSIN_AFFINE_ADVANCED_VERSION, True)],
)
def test_leveled_arcsin_affine_uses_natural_unit_coefficient(version, advanced):
    from app.engine.analysis_domain_solution import explain_arcsin_affine_level
    from app.engine.generators.analysis_arcsin_affine_domain import ArcsinAffineParams

    generator = engine._registry().get(version)
    for a, b, c in itertools.product(range(1, 5), range(1, 5), range(5)):
        params = ArcsinAffineParams(seed=0, a=a, b=b, c=c)
        task = generator.build(params)
        steps = explain_arcsin_affine_level(params, advanced)
        assert "1x" not in task.statement
        assert all("1x" not in step["latex"] for step in steps)
        if a == 1:
            assert "Divide throughout by positive 1." not in " ".join(step["say"] for step in steps)
        else:
            assert any(step["say"].startswith("Divide throughout by positive") for step in steps)


@pytest.mark.parametrize(
    ("version", "advanced"),
    [(ARCSIN_AFFINE_MIDDLE_VERSION, False), (ARCSIN_AFFINE_ADVANCED_VERSION, True)],
)
def test_leveled_arcsin_affine_unit_coefficient_routes_full_reveal(version, advanced):
    from app.engine.analysis_domain_solution import explain_arcsin_affine_level

    generator = engine._registry().get(version)
    seed = next(seed for seed in range(100) if generator.draw(seed).a == 1)
    params = generator.draw(seed)
    task = generator.build(params)
    issued = render(task, engine._registry())
    steps = explain_arcsin_affine_level(params, advanced)
    assert "1x" not in task.statement
    assert all("1x" not in step["latex"] for step in steps)
    assert not any("Divide throughout by positive 1." == step["say"] for step in steps)
    assert spec.solution_payload(issued.steps, issued.record)["steps"] == steps
    assert engine.replay(issued.record) == task


def test_rational_domain_excludes_both_denominator_zeros():
    from app.engine.analysis_domain_solution import explain_rational

    generator = engine._registry().get(RATIONAL_VERSION)
    for a, b in itertools.product(range(1, 5), repeat=2):
        params = ElementaryParams(seed=0, a=a, b=b, c=1, variant=0)
        steps = explain_rational(params)
        assert generator.build(params).answer.expected == sp.S.Reals - sp.FiniteSet(-b, a)
        visual = validate_plot(steps[-1]["visual"])
        assert [(p["x"], p["included"]) for p in visual["points"]] == [(-b, False), (a, False)]
        assert len(visual["paths"]) == 3
        assert visual["paths"][0]["arrow"] and visual["paths"][2]["arrow"]
        assert visual["paths"][1]["points"] == [[-b, 0], [a, 0]]
        task = generator.build(params)
        for text, outcome in [(f"R\\{{-{b},{a}}}", "correct"), (f"R\\{{-{b}}}", "incorrect")]:
            tree = parse_answer_input(text, "real_set", contract=task.answer.contract)
            assert task.answer.check(tree) == outcome


def test_rational_reveal_preserves_code_and_stored_steps():
    generator = engine._registry().get(RATIONAL_VERSION)
    for seed in (0, 1, 2):
        task = generator.build(generator.draw(seed))
        issued = render(task, engine._registry())
        stored = issued.steps
        payload = spec.solution_payload(stored, issued.record)
        assert len(payload["steps"]) == 5
        assert payload["steps"][-1]["visual"]["kind"] == "plot2d"
        assert issued.steps == stored and engine.replay(issued.record) == task


def test_root_rational_domain_and_closed_endpoint():
    from app.engine.analysis_domain_solution import explain_root_rational

    generator = engine._registry().get(ROOT_RATIONAL_VERSION)
    for a, b in itertools.product(range(1, 5), repeat=2):
        params = ElementaryParams(seed=0, a=a, b=b, c=1, variant=0)
        steps = explain_root_rational(params)
        assert generator.build(params).answer.expected == sp.Interval(-sp.oo, a)
        assert steps[0]["latex"] == rf"x^2+{b}>0"
        assert steps[1]["latex"] == rf"{a}-x\ge 0"
        assert steps[2]["latex"] == rf"x\le {a}"
        assert steps[-1]["latex"] == rf"D_f=(-\infty,{a}]"
        visual = validate_plot(steps[-1]["visual"])
        assert visual["points"][0]["included"] and visual["points"][0]["x"] == a
        assert visual["paths"][0]["arrow"]
        assert visual["paths"][0]["points"][0][0] == a
        assert visual["paths"][0]["points"][-1][0] < a
        task = generator.build(params)
        for text, outcome in [(f"(-inf,{a}]", "correct"), (f"(-inf,{a})", "incorrect")]:
            tree = parse_answer_input(text, "real_set", contract=task.answer.contract)
            assert task.answer.check(tree) == outcome


def test_root_rational_reveal_preserves_code_and_stored_steps():
    generator = engine._registry().get(ROOT_RATIONAL_VERSION)
    for seed in (0, 1, 2):
        task = generator.build(generator.draw(seed))
        issued = render(task, engine._registry())
        stored = issued.steps
        payload = spec.solution_payload(stored, issued.record)
        assert len(payload["steps"]) == 4
        assert payload["steps"][-1]["visual"]["kind"] == "plot2d"
        assert issued.steps == stored and engine.replay(issued.record) == task


def test_quartic_domain_complete_steps_and_closed_endpoints():
    from app.engine.analysis_domain_solution import explain_quartic

    generator = engine._registry().get(QUARTIC_VERSION)
    for a in range(1, 5):
        params = ElementaryParams(seed=0, a=a, b=1, c=1, variant=0)
        steps = explain_quartic(params)
        assert generator.build(params).answer.expected == sp.Interval(-a, a)
        assert steps[0]["latex"] == rf"{a**4}-x^4\ge 0"
        assert steps[1]["latex"] == rf"x^4\le {a**4}"
        assert steps[2]["latex"] == rf"x^2\le {a**2}"
        assert steps[3]["latex"] == rf"|x|\le {a}"
        assert steps[-1]["latex"] == rf"D_f=[-{a},{a}]"
        visual = validate_plot(steps[-1]["visual"])
        assert [(p["x"], p["included"]) for p in visual["points"]] == [(-a, True), (a, True)]
        assert visual["paths"][0]["points"] == [[-a, 0], [a, 0]]
        task = generator.build(params)
        for text, outcome in [(f"[-{a},{a}]", "correct"), (f"(-{a},{a})", "incorrect")]:
            tree = parse_answer_input(text, "real_set", contract=task.answer.contract)
            assert task.answer.check(tree) == outcome


def test_quartic_reveal_preserves_code_and_stored_steps():
    generator = engine._registry().get(QUARTIC_VERSION)
    for seed in (0, 1, 2):
        task = generator.build(generator.draw(seed))
        issued = render(task, engine._registry())
        stored = issued.steps
        payload = spec.solution_payload(stored, issued.record)
        assert len(payload["steps"]) == 6
        assert payload["steps"][-1]["visual"]["kind"] == "plot2d"
        assert issued.steps == stored and engine.replay(issued.record) == task


def test_every_parameter_pair_gives_the_exact_domain_and_graph():
    from app.engine.analysis_domain_solution import explain

    x = sp.Symbol("x", real=True)
    generator = engine._registry().get(VERSION)
    for a, b in itertools.product(range(1, 5), repeat=2):
        params = ElementaryParams(seed=0, a=a, b=b, c=1, variant=0)
        steps = explain(params)
        left, right = a - b, a + b
        assert generator.build(params).answer.expected == sp.Interval(left, right)
        assert sp.solve_univariate_inequality(
            b**2 - (x - a) ** 2 >= 0, x, relational=False
        ) == sp.Interval(left, right)
        assert steps[0]["latex"] == rf"g(x)={b * b}-(x-{a})^2"
        assert steps[1]["latex"] == r"\exp:\mathbb{R}\to(0,\infty)"
        assert steps[2]["latex"] == rf"{b * b}-(x-{a})^2\ge 0"
        assert steps[3]["latex"] == rf"(x-{a})^2\le {b * b}"
        assert steps[4]["latex"] == rf"-{b}\le x-{a}\le {b}"
        assert steps[5]["latex"] == rf"{left}\le x\le {right}"
        assert steps[-1]["latex"] == rf"D_f=[{left},{right}]"
        assert steps[2]["rules"][0]["title"] == "Square-root domain"
        assert any(step.get("rules") for step in steps)
        diagram = validate_plot(steps[-1]["visual"])
        assert diagram["x"][0] <= 0 <= diagram["x"][1]
        assert diagram["y"][0] < 0 < diagram["y"][1]
        assert [(point["x"], point["included"]) for point in diagram["points"]] == [
            (left, True),
            (right, True),
        ]
        full, above, interval = diagram["paths"]
        assert [path["tone"] for path in diagram["paths"]] == ["given", "active", "domain"]
        assert interval["points"] == [[left, 0], [right, 0]]
        assert above["points"][0] == [left, 0] and above["points"][-1] == [right, 0]
        assert any(y > 0 for _, y in above["points"])
        assert any(y < 0 for _, y in full["points"])
        for px, py in full["points"] + above["points"]:
            assert py == pytest.approx(b**2 - (px - a) ** 2, abs=0.001)
        assert all(y >= 0 for _, y in above["points"])
        assert len(str(diagram).encode()) < 8192
    # c and variant do not occur in this frozen family.
    base = explain(ElementaryParams(seed=0, a=2, b=3, c=1, variant=0))
    for c, variant in itertools.product(range(1, 5), range(6)):
        assert explain(ElementaryParams(seed=0, a=2, b=3, c=c, variant=variant)) == base


def test_exponential_and_square_root_domain_rules_are_separate():
    from app.engine.analysis_domain_solution import explain

    steps = explain(ElementaryParams(seed=0, a=2, b=3, c=1, variant=0))
    assert steps[1]["say"] == "The outer exponential accepts every real input."
    assert steps[1]["latex"] == r"\exp:\mathbb{R}\to(0,\infty)"
    assert steps[2]["say"] == "Only the square root restricts x."
    assert steps[2]["latex"] == r"9-(x-2)^2\ge 0"
    assert steps[2]["rules"][0]["explanation"] == (
        "Zero is allowed because sqrt(0)=0; negative radicands have no real square root."
    )


def test_exponential_radicand_graph_contains_all_plotted_points():
    from app.engine.analysis_domain_solution import explain

    for a, b in itertools.product(range(1, 5), repeat=2):
        diagram = validate_plot(
            explain(ElementaryParams(seed=0, a=a, b=b, c=1, variant=0))[-1]["visual"]
        )
        for path in diagram["paths"]:
            for x, y in path["points"]:
                assert diagram["x"][0] <= x <= diagram["x"][1]
                assert diagram["y"][0] <= y <= diagram["y"][1]


@pytest.mark.parametrize("seed", [0, 1, 3])
def test_reveal_and_exact_answer_preserve_replay(seed):
    from app.engine.analysis_domain_solution import explain

    generator = engine._registry().get(VERSION)
    params = generator.draw(seed)
    task = generator.build(params)
    issued = render(task, engine._registry())
    payload = spec.solution_payload(issued.steps, issued.record)
    assert payload["steps"] == explain(params)
    assert "visual" not in payload
    assert payload["steps"][-1]["visual"]["kind"] == "plot2d"
    assert engine.replay(issued.record) == task
    assert len(issued.steps) == 3
    left, right = params.a - params.b, params.a + params.b
    for text, expected in [(f"[{left},{right}]", "correct"), (f"({left},{right})", "incorrect")]:
        tree = parse_answer_input(text, "real_set", contract=task.answer.contract)
        assert task.answer.check(tree) == expected


def test_plot_tones_are_optional_bounded_and_validated():
    from app.engine.analysis_domain_solution import explain

    diagram = explain(ElementaryParams(seed=0, a=2, b=1, c=1, variant=0))[-1]["visual"]
    original = validate_plot(diagram)
    legacy = {
        **original,
        "paths": [{k: v for k, v in p.items() if k != "tone"} for p in original["paths"]],
        "points": [{k: v for k, v in p.items() if k != "tone"} for p in original["points"]],
    }
    assert validate_plot(legacy) == legacy
    bad = {**diagram, "paths": [{**diagram["paths"][0], "tone": "unknown"}, *diagram["paths"][1:]]}
    with pytest.raises(ValueError):
        validate_plot(bad)


@pytest.mark.parametrize(
    "version",
    [
        VERSION,
        QUOTIENT_VERSION,
        LOG_RATIO_VERSION,
        QUARTIC_VERSION,
        ROOT_RATIONAL_VERSION,
        RATIONAL_VERSION,
        ARCSIN_VERSION,
        ARCTAN_VERSION,
        ARCCOS_VERSION,
        ARCSIN_SQUARE_VERSION,
        ARCCOT_VERSION,
        QUADRATIC_RATIONAL_VERSION,
        PIECEWISE_DOMAIN_VERSION,
        LOG_BASIC_VERSION,
        LOG_ADVANCED_VERSION,
        ROOT_FRACTION_VERSION,
        DENROOT_BASIC_VERSION,
        DENROOT_ADVANCED_VERSION,
        RATIONAL_THREE_VERSION,
        ARCTAN_MIDDLE_VERSION,
        ARCTAN_ADVANCED_VERSION,
        PIECEWISE_BASIC_VERSION,
        PIECEWISE_MIDDLE_VERSION,
        ROOT_QUADRATIC_MIDDLE_VERSION,
        ROOT_QUADRATIC_ADVANCED_VERSION,
        ARCSIN_AFFINE_MIDDLE_VERSION,
        ARCSIN_AFFINE_ADVANCED_VERSION,
        QUARTIC_MIDDLE_VERSION,
        QUARTIC_ADVANCED_VERSION,
        ARCCOT_MIDDLE_VERSION,
        ARCCOT_ADVANCED_VERSION,
        CANCEL_MIDDLE_VERSION,
        ARCSIN_SQUARE_BASIC_VERSION,
        ARCSIN_SQUARE_ADVANCED_VERSION,
        ARCCOS_SQUARE_BASIC_VERSION,
        ARCCOS_SQUARE_ADVANCED_VERSION,
    ],
)
def test_pooled_reveal_avoids_symbolic_rebuild(monkeypatch, version):
    generator = engine._registry().get(version)
    topic = engine.ENGINE_TOPICS["functions-and-sequences"]
    level = (
        1
        if version
        in {
            RATIONAL_VERSION,
            ARCSIN_VERSION,
            ARCCOT_VERSION,
            QUADRATIC_RATIONAL_VERSION,
            LOG_BASIC_VERSION,
            DENROOT_BASIC_VERSION,
            PIECEWISE_BASIC_VERSION,
            ARCSIN_SQUARE_BASIC_VERSION,
            ARCCOS_SQUARE_BASIC_VERSION,
        }
        else 4
        if version == LOG_RATIO_VERSION
        else 2
        if version
        in {
            QUARTIC_VERSION,
            ROOT_RATIONAL_VERSION,
            ARCTAN_VERSION,
            ARCCOS_VERSION,
            ARCTAN_MIDDLE_VERSION,
            PIECEWISE_MIDDLE_VERSION,
            ROOT_QUADRATIC_MIDDLE_VERSION,
            ARCSIN_AFFINE_MIDDLE_VERSION,
            QUARTIC_MIDDLE_VERSION,
            ARCCOT_MIDDLE_VERSION,
            CANCEL_MIDDLE_VERSION,
        }
        else 3
    )
    selected = replace(topic, levels={level: (Choice(version),)})
    stored = catalogue.build({topic.slug: selected}, engine._registry(), pool_size=1)
    monkeypatch.setattr(catalogue, "load", lambda: stored)
    issued = stored.cells[0].problems[0].issued()

    def forbidden(*_args, **_kwargs):
        pytest.fail("Reveal must not rebuild the symbolic task")

    monkeypatch.setattr(type(generator), "build", forbidden)
    monkeypatch.setattr(type(generator), "solution_visual", forbidden, raising=False)
    calls = []

    def profile(frame, event, _arg):
        if event == "call" and frame.f_globals.get("__name__", "").startswith("sympy"):
            calls.append(frame.f_code.co_name)

    previous = sys.getprofile()
    try:
        sys.setprofile(profile)
        payload = spec.solution_payload(issued.steps, issued.record)
    finally:
        sys.setprofile(previous)
    assert payload["steps"][-1]["visual"]["kind"] == "plot2d"
    assert not calls


def test_invalid_or_mismatched_domain_code_is_rejected():
    from app.engine.analysis_domain_solution import domain_steps

    other = engine._registry().get("elementary-inverse-trig-values-v1")
    for version, code in itertools.product(
        (VERSION, QUOTIENT_VERSION, LOG_RATIO_VERSION), ("bad", other.build(other.draw(0)).code)
    ):
        with pytest.raises(ValueError):
            domain_steps({"generator_version": version, "code": code})


def test_root_quotient_domain_and_number_line_for_all_parameter_pairs():
    from app.engine.analysis_domain_solution import explain_quotient

    x = sp.Symbol("x", real=True)
    generator = engine._registry().get(QUOTIENT_VERSION)
    for a, b in itertools.product(range(1, 5), repeat=2):
        params = ElementaryParams(seed=0, a=a, b=b, c=1, variant=0)
        steps = explain_quotient(params)
        expected = sp.Interval.Lopen(-a, b)
        numerator = sp.solve_univariate_inequality(b - x >= 0, x, relational=False)
        denominator = sp.solve_univariate_inequality(x + a > 0, x, relational=False)
        assert numerator.intersect(denominator) == expected
        assert generator.build(params).answer.expected == expected
        assert steps[0]["latex"] == rf"{b}-x\ge 0"
        assert steps[1]["latex"] == rf"x\le {b}"
        assert steps[2]["latex"] == rf"x+{a}>0"
        assert steps[3]["latex"] == rf"x>-{a}"
        assert steps[4]["latex"] == rf"-{a}<x\le {b}"
        assert steps[-1]["latex"] == rf"D_f=(-{a},{b}]"
        graph = validate_plot(steps[-1]["visual"])
        assert graph["layout"] == "number-line"
        assert graph["paths"][0]["points"] == [[-a, 0], [b, 0]]
        assert [(point["x"], point["y"], point["included"]) for point in graph["points"]] == [
            (-a, 0, False),
            (b, 0, True),
        ]
        assert graph["x"][0] < -a < b < graph["x"][1]
        assert "excluded" in graph["description"] and "included" in graph["description"]
    baseline = explain_quotient(ElementaryParams(seed=0, a=2, b=3, c=1, variant=0))
    for c, variant in itertools.product(range(1, 5), range(6)):
        assert (
            explain_quotient(ElementaryParams(seed=0, a=2, b=3, c=c, variant=variant)) == baseline
        )


def test_advanced_denominator_root_explains_both_excluded_critical_points():
    from app.engine.analysis_domain_solution import explain_denroot_advanced
    from app.engine.generators.analysis_denominator_root_domain import DenominatorRootParams

    for a, b in itertools.product(range(1, 5), repeat=2):
        steps = explain_denroot_advanced(DenominatorRootParams(seed=0, a=a, b=b))
        zero_step = next(step for step in steps if step["latex"] == rf"x={a}")
        pole_step = next(step for step in steps if step["latex"] == rf"x=-{b}")
        assert f"x = {a} is excluded" in str(zero_step["say"])
        assert f"x = -{b} is excluded" in str(pole_step["say"])


@pytest.mark.parametrize("seed", [0, 1, 2])
def test_quotient_reveal_keeps_replay_and_endpoint_checking(seed):
    generator = engine._registry().get(QUOTIENT_VERSION)
    params = generator.draw(seed)
    task = generator.build(params)
    issued = render(task, engine._registry())
    payload = spec.solution_payload(issued.steps, issued.record)
    assert payload["steps"][-1]["visual"]["layout"] == "number-line"
    assert "visual" not in payload
    assert engine.replay(issued.record) == task
    assert len(issued.steps) == 3
    for text, result in [
        (f"(-{params.a},{params.b}]", "correct"),
        (f"[-{params.a},{params.b}]", "incorrect"),
        (f"(-{params.a},{params.b})", "incorrect"),
    ]:
        tree = parse_answer_input(text, "real_set", contract=task.answer.contract)
        assert task.answer.check(tree) == result


def test_number_line_rejects_hidden_off_axis_geometry():
    from app.engine.analysis_domain_solution import explain_quotient

    params = ElementaryParams(seed=0, a=1, b=2, c=1, variant=0)
    graph = explain_quotient(params)[-1]["visual"]
    for bad in [
        {**graph, "layout": "unknown"},
        {**graph, "y": [1, 2]},
        {**graph, "points": [{**graph["points"][0], "y": 0.5}]},
        {**graph, "paths": [{**graph["paths"][0], "points": [[-1, 0], [2, 0.5]]}]},
    ]:
        with pytest.raises(ValueError):
            validate_plot(bad)


def test_log_ratio_domain_has_two_open_unbounded_regions_for_all_parameters():
    from app.engine.analysis_domain_solution import explain_log_ratio

    x = sp.Symbol("x", real=True)
    generator = engine._registry().get(LOG_RATIO_VERSION)
    for a, b in itertools.product(range(1, 5), repeat=2):
        params = ElementaryParams(seed=0, a=a, b=b, c=1, variant=0)
        steps = explain_log_ratio(params)
        expected = sp.Union(sp.Interval.open(-sp.oo, -b), sp.Interval.open(a, sp.oo))
        assert (
            sp.solve_univariate_inequality((x - a) / (x + b) > 0, x, relational=False) == expected
        )
        assert generator.build(params).answer.expected == expected
        assert steps[0]["latex"] == rf"\frac{{x-{a}}}{{x+{b}}}>0"
        assert steps[1]["say"] == (
            f"At x={a}, the argument is 0, so log(0) is undefined. Exclude x={a}."
        )
        assert steps[1]["latex"] == rf"x={a}"
        assert steps[2]["say"] == f"At x=-{b}, the fraction is undefined. Exclude x=-{b}."
        assert steps[2]["latex"] == rf"x=-{b}"
        assert steps[3]["latex"] == rf"\begin{{aligned}}&x>{a}\\&x>-{b}\end{{aligned}}"
        quotient_rule = steps[3]["rules"][0]
        assert quotient_rule["latex"] == (
            r"\frac{p}{q}>0\iff(p>0\land q>0)\lor(p<0\land q<0),\quad q\ne0"
        )
        assert steps[4]["latex"] == r"x>\max(a,-b)=a"
        assert steps[4]["say"] == f"Since -{b}<{a}, both conditions reduce to x>{a}."
        assert steps[5]["latex"] == rf"\begin{{aligned}}&x<{a}\\&x<-{b}\end{{aligned}}"
        assert steps[6]["latex"] == rf"x<\min(a,-b)=-{b}"
        assert steps[6]["say"] == f"Since -{b}<{a}, both conditions reduce to x<-{b}."
        assert steps[-1]["latex"] == (
            r"\begin{aligned}D_f={}&" + rf"(-\infty,-{b})\\&\cup({a},\infty)" + r"\end{aligned}"
        )
        graph = validate_plot(steps[-1]["visual"])
        assert graph["layout"] == "number-line"
        assert [(p["x"], p["included"]) for p in graph["points"]] == [(-b, False), (a, False)]
        left, right = graph["paths"]
        assert left["arrow"] and right["arrow"]
        assert graph["x"][0] <= left["points"][-1][0] < left["points"][0][0] == -b
        assert a == right["points"][0][0] < right["points"][-1][0] <= graph["x"][1]
        assert "excluded" in graph["description"] and "arrows" in graph["description"].lower()
    baseline = explain_log_ratio(ElementaryParams(seed=0, a=2, b=3, c=1, variant=0))
    for c, variant in itertools.product(range(1, 5), range(6)):
        assert (
            explain_log_ratio(ElementaryParams(seed=0, a=2, b=3, c=c, variant=variant)) == baseline
        )


@pytest.mark.parametrize("seed", [0, 1, 2])
def test_log_ratio_reveal_and_check_preserve_codes(seed):
    from app.engine.analysis_domain_solution import explain_log_ratio

    generator = engine._registry().get(LOG_RATIO_VERSION)
    params = generator.draw(seed)
    task = generator.build(params)
    issued = render(task, engine._registry())
    payload = spec.solution_payload(issued.steps, issued.record)
    assert payload["steps"] == explain_log_ratio(params)
    assert "visual" not in payload and payload["steps"][-1]["visual"]["layout"] == "number-line"
    assert engine.replay(issued.record) == task and len(issued.steps) == 3
    for answer, result in [
        (f"(-inf,-{params.b}) U ({params.a},inf)", "correct"),
        (f"(-inf,-{params.b}] U ({params.a},inf)", "incorrect"),
        (f"(-inf,-{params.b}) U [{params.a},inf)", "incorrect"),
        (f"(-inf,-{params.b})", "incorrect"),
    ]:
        tree = parse_answer_input(answer, "real_set", contract=task.answer.contract)
        assert task.answer.check(tree) == result


def test_arccos_square_domain_has_closed_exact_endpoints():
    from app.engine.analysis_domain_solution import explain_arccos_square

    generator = engine._registry().get("elementary-domain-arccos-square-v1")
    x = sp.Symbol("x", real=True)
    for a, variant in itertools.product(range(1, 5), range(6)):
        params = ElementaryParams(seed=0, a=a, b=1, c=1, variant=variant)
        radius = sp.sqrt(1 - sp.Rational(variant + 1, 8))
        expected = sp.Interval(a - radius, a + radius)
        assert generator.build(params).answer.expected == expected
        assert (
            sp.solve_univariate_inequality((x - a) ** 2 <= radius**2, x, relational=False)
            == expected
        )
        visual = validate_plot(explain_arccos_square(params)[-1]["visual"])
        assert all(point["included"] for point in visual["points"])
        assert [point["label"] for point in visual["points"]] == ["L", "R"]
        assert abs(visual["points"][0]["x"] - float(a - radius)) < 1e-8
        assert abs(visual["points"][1]["x"] - float(a + radius)) < 1e-8
        assert visual["paths"][0]["points"] == [[p["x"], 0] for p in visual["points"]]


def test_arccos_square_replay_and_reveal():
    generator = engine._registry().get("elementary-domain-arccos-square-v1")
    for seed in (0, 1, 2):
        task = generator.build(generator.draw(seed))
        issued = render(task, engine._registry())
        payload = spec.solution_payload(issued.steps, issued.record)
        assert payload["steps"][-1]["visual"]["layout"] == "number-line"
        assert engine.replay(issued.record) == task


def test_arccos_square_accepts_closed_radical_interval():
    generator = engine._registry().get(ARCCOS_VERSION)
    task = generator.build(ElementaryParams(seed=0, a=2, b=1, c=1, variant=3))
    for answer, result in [
        ("[2-sqrt(2)/2,2+sqrt(2)/2]", "correct"),
        ("(2-sqrt(2)/2,2+sqrt(2)/2)", "incorrect"),
    ]:
        tree = parse_answer_input(answer, "real_set", contract=task.answer.contract)
        assert task.answer.check(tree) == result


def test_arcsin_square_domain_handles_touching_intervals():
    from app.engine.analysis_domain_solution import explain_arcsin_square

    generator = engine._registry().get("elementary-domain-arcsin-square-v1")
    x = sp.Symbol("x", real=True)
    for a in range(1, 5):
        params = ElementaryParams(seed=0, a=a, b=1, c=1, variant=0)
        low, high = sp.sqrt(a - 1), sp.sqrt(a + 1)
        expected = sp.Union(sp.Interval(-high, -low), sp.Interval(low, high))
        inequality = sp.solve_univariate_inequality(x**2 >= a - 1, x, relational=False).intersect(
            sp.solve_univariate_inequality(x**2 <= a + 1, x, relational=False)
        )
        assert inequality == expected == generator.build(params).answer.expected
        steps = explain_arcsin_square(params)
        if a == 1:
            assert steps[3]["latex"].endswith(r"\le 0")
        graph = validate_plot(steps[-1]["visual"])
        assert len(graph["paths"]) == (1 if a == 1 else 2)
        assert [path["label"] for path in graph["paths"]] == (
            ["Allowed x values"] if a == 1 else ["Negative interval", "Positive interval"]
        )
        assert len(graph["points"]) == (2 if a == 1 else 4)
        assert all(point["included"] for point in graph["points"])
        assert graph["points"][0]["x"] == -float(high)
        assert graph["points"][-1]["x"] == float(high)
        if a > 1:
            assert graph["points"][1]["x"] == -float(low)
            assert graph["points"][2]["x"] == float(low)


def test_arcsin_square_replay_and_endpoint_answers():
    from app.engine.analysis_domain_solution import ARCSIN_SQUARE_VERSION

    generator = engine._registry().get(ARCSIN_SQUARE_VERSION)
    for seed in (0, 1, 2):
        task = generator.build(generator.draw(seed))
        issued = render(task, engine._registry())
        payload = spec.solution_payload(issued.steps, issued.record)
        assert payload["steps"][-1]["visual"]["layout"] == "number-line"
        assert engine.replay(issued.record) == task
    task = generator.build(ElementaryParams(seed=0, a=1, b=1, c=1, variant=0))
    for text, result in [("[-sqrt(2),sqrt(2)]", "correct"), ("(-sqrt(2),sqrt(2))", "incorrect")]:
        tree = parse_answer_input(text, "real_set", contract=task.answer.contract)
        assert task.answer.check(tree) == result
    task = generator.build(ElementaryParams(seed=0, a=2, b=1, c=1, variant=0))
    for text, result in [
        ("[-sqrt(3),-1] U [1,sqrt(3)]", "correct"),
        ("[-sqrt(3),-1) U [1,sqrt(3)]", "incorrect"),
        ("[-sqrt(3),sqrt(3)]", "incorrect"),
    ]:
        tree = parse_answer_input(text, "real_set", contract=task.answer.contract)
        assert task.answer.check(tree) == result


def test_remaining_domain_families_cover_parameters_and_cancellation():
    from app.engine.analysis_domain_solution import (
        explain_arccot_affine,
        explain_quadratic_rational,
    )

    arccot = engine._registry().get("elementary-domain-arccot-affine-v1")
    rational = engine._registry().get("elementary-domain-quadratic-rational-v1")
    for a, b, variant in itertools.product(range(1, 5), range(1, 5), range(6)):
        p = ElementaryParams(seed=0, a=a, b=b, c=1, variant=variant)
        assert arccot.build(p).answer.expected == sp.S.Reals
        arccot_graph = validate_plot(explain_arccot_affine(p)[-1]["visual"])
        assert len(arccot_graph["paths"]) == 2 and all(x["arrow"] for x in arccot_graph["paths"])
        assert not arccot_graph["points"]
        excluded = b if variant % 2 == 0 else -b
        task = rational.build(p)
        assert task.answer.expected == sp.S.Reals - sp.FiniteSet(excluded)
        steps = explain_quadratic_rational(p)
        graph = validate_plot(steps[-1]["visual"])
        assert [(x["x"], x["included"]) for x in graph["points"]] == [(excluded, False)]
        assert len(graph["paths"]) == 2 and all(x["arrow"] for x in graph["paths"])
        assert "cancel" in str(steps).lower() if a == b else True
        for text, verdict in [(f"R\\{{{excluded}}}", "correct"), ("R", "incorrect")]:
            tree = parse_answer_input(text, "real_set", contract=task.answer.contract)
            assert task.answer.check(tree) == verdict


def test_remaining_domain_family_reveals_preserve_replay():
    for version in (
        "elementary-domain-arccot-affine-v1",
        "elementary-domain-quadratic-rational-v1",
    ):
        generator = engine._registry().get(version)
        for seed in (0, 1, 2):
            task = generator.build(generator.draw(seed))
            issued = render(task, engine._registry())
            payload = spec.solution_payload(issued.steps, issued.record)
            assert payload["steps"][-1]["visual"]["layout"] == "number-line"
            assert engine.replay(issued.record) == task
