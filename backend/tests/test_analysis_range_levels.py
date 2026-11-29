"""Leveled range exercises: exact sets, shape coverage, checking, prompt graph and reveal."""

import itertools
import math
import re

import sympy as sp
from sympy.calculus.util import continuous_domain, function_range

from app.engine import practice
from app.engine.analysis_range_levels_solution import leveled_range_prompt, leveled_range_steps
from app.engine.generators.analysis_range_levels import (
    EXPONENTIAL,
    PARABOLA_DOWN,
    PARABOLA_UP,
    RECIPROCAL,
    ROOT,
    RangeLevelParams,
    X,
    advanced_range,
    basic_expr,
    basic_range,
    branches,
)
from app.engine.rendering import render
from app.math_input import parse_answer_input

VERSIONS = ("analysis-function-range-1-v2", "analysis-function-range-3-v2")
GRID = [
    RangeLevelParams(seed=0, kind=kind, h=h, k=k, falling=f)
    for kind, h, k, f in itertools.product(range(5), range(-2, 3), (-3, 0, 2), range(2))
]


def _parts(result: sp.Set) -> tuple[sp.Interval, ...]:
    return tuple(result.args) if isinstance(result, sp.Union) else (result,)


def _text(result: sp.Set) -> str:
    def value(v: sp.Expr) -> str:
        return {sp.oo: "inf", -sp.oo: "-inf"}.get(v, str(v))

    def piece(p: sp.Interval) -> str:
        left, right = "(" if p.left_open else "[", ")" if p.right_open else "]"
        return f"{left}{value(p.start)},{value(p.end)}{right}"

    return " U ".join(piece(p) for p in _parts(result))


def test_every_parameter_combination_matches_sympy_function_range():
    for p in GRID:
        expr = basic_expr(p)
        assert function_range(expr, X, continuous_domain(expr, X, sp.S.Reals)) == basic_range(p)
        first, second, _ = branches(p)
        h = p.h
        expected = sp.Union(
            function_range(first, X, sp.Interval.Ropen(h - 2, h)),
            function_range(second, X, sp.Interval(h, h + 2)),
        )
        assert advanced_range(p) == expected


def test_basic_shifted_range_matches_sympy_for_every_supported_parameter():
    registry = practice._registry()
    generator = registry.get("analysis-function-range-1-v2")
    for kind, h, k in itertools.product(range(5), range(-2, 3), range(-3, 4)):
        p = RangeLevelParams(seed=0, kind=kind, h=h, k=k, falling=0)
        expr = basic_expr(p)
        exact = function_range(expr, X, continuous_domain(expr, X, sp.S.Reals))
        task = generator.build(p)
        assert task.answer.expected == exact, (kind, h, k, expr)


def test_fifty_seeds_cover_every_shape():
    registry = practice._registry()
    basic, advanced = (registry.get(v) for v in VERSIONS)
    kinds = {basic.draw(seed).kind for seed in range(50)}
    assert kinds == set(range(5))
    answers = [advanced.build(advanced.draw(seed)).answer.expected for seed in range(50)]
    assert sum(isinstance(a, sp.Union) for a in answers) >= 10
    assert sum(isinstance(a, sp.Interval) for a in answers) >= 15
    closed = sum(any(not p.left_open or not p.right_open for p in _parts(a)) for a in answers)
    opened = sum(any(p.left_open or p.right_open for p in _parts(a)) for a in answers)
    assert closed >= 20 and opened >= 20


def test_statements_have_no_zero_shifts_or_bracketed_constants():
    registry = practice._registry()
    for version in VERSIONS:
        generator = registry.get(version)
        for seed in range(50):
            statement = generator.build(generator.draw(seed)).statement
            assert not re.search(r"x\s*-\s*0\b|\+\s*\(|\+\s*0\b|- -", statement), statement


def test_checker_accepts_exact_range_and_rejects_a_changed_endpoint():
    registry = practice._registry()
    for version in VERSIONS:
        generator = registry.get(version)
        for seed in range(15):
            task = generator.build(generator.draw(seed))
            expected = task.answer.expected
            first, *rest = _parts(expected)
            if first.start.is_finite:
                wrong = sp.Union(
                    sp.Interval(first.start, first.end, not first.left_open, first.right_open),
                    *rest,
                )
            else:
                wrong = sp.Union(
                    sp.Interval(first.start, first.end, first.left_open, not first.right_open),
                    *rest,
                )
            for answer, result in ((expected, "correct"), (wrong, "incorrect")):
                tree = parse_answer_input(_text(answer), "real_set", contract=task.answer.contract)
                assert task.answer.check(tree) == result, (version, seed, answer)


def test_prompt_graph_and_reveal_line_match_the_range():
    registry = practice._registry()
    for version in VERSIONS:
        generator = registry.get(version)
        for seed in range(50):
            task = generator.build(generator.draw(seed))
            record = render(task, registry).record
            assert leveled_range_prompt(record)["paths"]
            steps = leveled_range_steps(record)
            assert steps is not None
            line = steps[-1]["visual"]
            expected = task.answer.expected
            assert len(line["paths"]) == len(_parts(expected))
            for point in line["points"]:
                value = sp.nsimplify(point["x"])
                assert point["included"] == (expected.contains(value) is sp.S.true)
            for part, path in zip(_parts(expected), line["paths"], strict=True):
                (x0, _), (x1, _) = path["points"]
                if part.start == -sp.oo:
                    assert path["arrow"] and x0 == float(part.end) and x1 < x0
                elif part.end == sp.oo:
                    assert path["arrow"] and x0 == float(part.start) and x1 > x0
                else:
                    assert not path["arrow"] and (x0, x1) == (float(part.start), float(part.end))


def test_basic_reveal_constructs_an_input_for_every_allowed_output():
    registry = practice._registry()
    generator = registry.get("analysis-function-range-1-v2")
    y = sp.Symbol("y", real=True)
    witnesses = {
        PARABOLA_UP: 2 + sp.sqrt(y + 1),
        PARABOLA_DOWN: 2 + sp.sqrt(-y - 1),
        ROOT: 2 + (y + 1) ** 2,
        EXPONENTIAL: 2 + sp.log(y + 1),
        RECIPROCAL: 2 + 1 / (y + 1),
    }

    for kind, witness in witnesses.items():
        params = next(
            params
            for params in (generator.draw(seed) for seed in range(10_000))
            if (params.kind, params.h, params.k) == (kind, 2, -1)
        )
        task = generator.build(params)
        issued = render(task, registry)
        allowed_output = {
            PARABOLA_UP: sp.Q.nonnegative(y + 1),
            PARABOLA_DOWN: sp.Q.nonnegative(-y - 1),
            ROOT: sp.Q.nonnegative(y + 1),
            EXPONENTIAL: sp.Q.positive(y + 1),
            RECIPROCAL: sp.Q.nonzero(y + 1),
        }[kind]
        attained = basic_expr(params).subs(X, witness)
        assert sp.simplify(sp.refine(attained - y, allowed_output)) == 0
        steps = leveled_range_steps(issued.record)
        assert steps is not None
        constructive = next(
            (step for step in steps if step["say"] == "Choose an input for any allowed output."),
            None,
        )
        assert constructive is not None, kind
        assert constructive["latex"] == "x=" + sp.latex(witness).replace(r"\log", r"\ln")
        assert constructive["rules"][0]["title"] == "Verify the output"
        assert "f(x)=y" in constructive["rules"][0]["latex"]


def test_basic_prompt_hides_derived_vertices_and_asymptotes_until_their_solution_step():
    registry = practice._registry()
    generator = registry.get("analysis-function-range-1-v2")
    for kind in (PARABOLA_UP, PARABOLA_DOWN, ROOT, EXPONENTIAL, RECIPROCAL):
        for h, k in ((-2, -3), (0, 0), (2, 3)):
            params = next(
                params
                for params in (generator.draw(seed) for seed in range(10_000))
                if (params.kind, params.h, params.k) == (kind, h, k)
            )
            task = generator.build(params)
            issued = render(task, registry)
            prompt = leveled_range_prompt(issued.record)
            steps = leveled_range_steps(issued.record)
            assert prompt is not None and steps is not None
            assert prompt["points"] == []
            assert all("asymptote" not in path["label"].lower() for path in prompt["paths"])
            assert "finite window" in prompt["description"]
            assert "continues beyond the frame" in prompt["description"]
            assert all(path["arrow"] for path in prompt["paths"])
            if kind == EXPONENTIAL:
                assert len(prompt["paths"]) == 2
            if kind == RECIPROCAL:
                assert len(prompt["paths"]) == 4
            assert prompt["x"][0] < 0 < prompt["x"][1]
            assert prompt["y"][0] < 0 < prompt["y"][1]
            if h == 0 and kind in (PARABOLA_UP, PARABOLA_DOWN):
                assert steps[0]["latex"] in (r"x^2\ge0", r"x^2\le0")
            x_min, x_max = prompt["x"]
            y_min, y_max = prompt["y"]
            for path in prompt["paths"]:
                end_x, end_y = path["points"][-1]
                assert (
                    math.isclose(end_x, x_min, abs_tol=1e-9)
                    or math.isclose(end_x, x_max, abs_tol=1e-9)
                    or math.isclose(end_y, y_min, abs_tol=1e-9)
                    or math.isclose(end_y, y_max, abs_tol=1e-9)
                ), (kind, h, k, path)

            reveal = steps[1].get("visual")
            assert reveal is not None, kind
            assert reveal["title"] == "Given function"
            assert len(reveal["paths"]) >= len(prompt["paths"])
            for prompt_path, reveal_path in zip(prompt["paths"], reveal["paths"], strict=False):
                assert reveal_path["points"] == prompt_path["points"]
            if kind in (PARABOLA_UP, PARABOLA_DOWN, ROOT):
                assert len(reveal["points"]) == 1
                assert reveal["points"][0]["label"] == ("Minimum" if kind == ROOT else "Vertex")
            else:
                labels = {path["label"] for path in reveal["paths"]}
                assert f"Horizontal asymptote y = {k}" in labels
                if kind == RECIPROCAL:
                    assert f"Vertical asymptote x = {h}" in labels
                    assert [path["label"] for path in reveal["paths"][-2:]] == [
                        f"Vertical asymptote x = {h}",
                        f"Horizontal asymptote y = {k}",
                    ]
            assert steps[-1]["visual"]["layout"] == "number-line"


def test_reveal_latex_has_no_glued_commands():
    glued = re.compile(r"\\(?:le|ge)(?!ft)[A-Za-z]|\\(?:ne|cup|iff)[A-Za-z]")
    registry = practice._registry()
    for version in VERSIONS:
        generator = registry.get(version)
        for seed in range(50):
            steps = leveled_range_steps(
                render(generator.build(generator.draw(seed)), registry).record
            )
            for step in steps or []:
                texts = [step["latex"], *(rule["latex"] for rule in step.get("rules", []))]
                for text in texts:
                    assert not glued.search(str(text)), (version, seed, text)


def test_basic_reveal_text_formats_negative_and_zero_shifts_cleanly():
    registry = practice._registry()
    generator = registry.get("analysis-function-range-1-v2")
    for kind, k in itertools.product(range(5), (-3, 0, 3)):
        params = next(
            params
            for params in (generator.draw(seed) for seed in range(20_000))
            if params.kind == kind and params.k == k
        )
        steps = leveled_range_steps(render(generator.build(params), registry).record)
        assert steps is not None
        prose_parts = []
        for step in steps:
            prose_parts.append(str(step.get("say", "")))
            prose_parts.extend(str(rule.get("explanation", "")) for rule in step.get("rules", []))
        prose = " ".join(prose_parts)
        assert not re.search(r"\by\s*-\s*-\s*\d", prose), (kind, k, prose)
        assert not re.search(r"\by\s*-\s*0\b", prose), (kind, k, prose)
        assert not re.search(r"\b(?:y-k|x-h)\b", prose), (kind, k, prose)
        if kind == EXPONENTIAL:
            constructive = next(step for step in steps if step["say"].startswith("Choose an input"))
            assert r"\ln" in constructive["latex"]
            assert r"\log" not in constructive["latex"]


def test_advanced_solution_reveals_each_branch_and_union_in_order():
    registry = practice._registry()
    generator = registry.get("analysis-function-range-3-v2")
    targets = set(itertools.product(range(3), range(2), (-2, 1), (-3, 2)))
    params_by_case = {}
    for seed in range(5000):
        params = generator.draw(seed)
        case = (params.kind, params.falling, params.h, params.k)
        if case in targets:
            params_by_case.setdefault(case, params)
    assert params_by_case.keys() == targets

    for kind, falling, h, k in sorted(targets):
        params = params_by_case[(kind, falling, h, k)]
        task = generator.build(params)
        issued = render(task, registry)
        prompt = leveled_range_prompt(issued.record)
        steps = leveled_range_steps(issued.record)
        assert prompt is not None and steps is not None
        assert len(prompt["paths"]) == 2 and len(prompt["points"]) == 4
        assert all(path["tone"] == "given" for path in prompt["paths"])
        assert all(point["tone"] == "given" for point in prompt["points"])
        assert len(steps) == 3

        first_graph, second_graph, range_line = (step.get("visual") for step in steps)
        assert first_graph is not None and second_graph is not None
        assert first_graph["title"] == "First branch"
        assert second_graph["title"] == "Second branch"
        assert (
            first_graph["description"]
            == "Only the first branch is shown. Open points are excluded."
        )
        assert (
            second_graph["description"]
            == "Only the second branch is shown. Open points are excluded."
        )
        assert [path["label"] for path in first_graph["paths"]] == ["First branch"]
        assert [path["tone"] for path in first_graph["paths"]] == ["active"]
        assert [path["label"] for path in second_graph["paths"]] == ["Second branch"]
        assert [path["tone"] for path in second_graph["paths"]] == ["active"]
        assert [point["label"] for point in first_graph["points"]] == ["A", "B"]
        assert [point["tone"] for point in first_graph["points"]] == ["active", "active"]
        assert [point["included"] for point in first_graph["points"]] == [True, False]
        assert [point["x"] for point in first_graph["points"]] == [h - 2, h]
        assert [point["y"] for point in first_graph["points"]] == [
            k if falling else k - 2,
            k - 2 if falling else k,
        ]
        assert [point["label"] for point in second_graph["points"]] == ["C", "D"]
        assert all(
            point["tone"] == "active" and point["included"] for point in second_graph["points"]
        )
        assert [point["x"] for point in second_graph["points"]] == [h, h + 2]
        assert [point["y"] for point in second_graph["points"]] == [
            k + 1 - kind % 3 + 1,
            k + 1 - kind % 3 + 1,
        ]
        assert range_line is not None and range_line["layout"] == "number-line"
        assert (
            range_line["description"]
            == "Hatching marks attained output values. Open points are excluded."
        )
        assert len(range_line["paths"]) == len(_parts(task.answer.expected))

        text = " ".join(step["say"] for step in steps)
        if kind == 0:
            if falling:
                assert f"The gap is ({k}, {k + 1}); both endpoints are reached." in text
            else:
                assert f"every value in [{k}, {k + 1}) is missing." in text
        elif kind == 1:
            if falling:
                assert f"The images touch at {k}." in text
                assert f"does not reach {k - 2}" in text
            else:
                assert f"The second branch reaches {k} at x = {h + 1}" in text
                assert f"reaches it at x = {h} and x = {h + 2}" not in text
        elif falling:
            assert "The second image lies inside the first." in text
            assert f"The value {k - 2} stays excluded." in text
        else:
            assert f"The first branch misses {k}" in text
            assert f"reaches it at x = {h} and x = {h + 2}" in text
