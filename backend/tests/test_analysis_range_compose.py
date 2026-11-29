"""Composed range engine: independent exact grid checks, coverage, checking and reveal."""

import itertools
import re

import sympy as sp

from app.engine import practice
from app.engine.analysis_range_compose_solution import (
    VERSIONS,
    compose_prompt,
    compose_steps,
    explain,
    prompt_graph,
)
from app.engine.generators.analysis_range_compose import (
    ABS,
    CONFIG,
    EXP,
    LOG,
    MINUS,
    NEGRECIP,
    NEGROOT,
    PLUS,
    RECIP,
    ROOT,
    SQUARE,
    ComposeParams,
    X,
    as_set,
    domain_pieces,
    function,
    inner_pieces,
    range_set,
)
from app.engine.rendering import render
from app.math_input import parse_answer_input
from app.visuals.plot2d import validate_plot


def _parts(result: sp.Set) -> tuple[sp.Interval, ...]:
    return tuple(result.args) if isinstance(result, sp.Union) else (result,)


def _window(p: ComposeParams, lo: sp.Expr, hi: sp.Expr) -> tuple[float, float]:
    if not lo.is_finite and not hi.is_finite:
        return p.h - 12.0, p.h + 12.0
    if not lo.is_finite:
        return float(hi) - 12, float(hi)
    if not hi.is_finite:
        return float(lo), float(lo) + 12
    return float(lo), float(hi)


def _samples(p: ComposeParams, kind: str) -> tuple[list[float], set[sp.Expr]]:
    """Float values on a 1/32 grid, and exact values at every allowed integer.

    All extremes of these functions occur at integers (the vertex h or a domain end),
    so the exact integer values decide which range ends are attained.
    """
    f_float = sp.lambdify(X, function(p), "math")
    f_exact = function(p)
    floats: list[float] = []
    exact: set[sp.Expr] = set()
    for q in domain_pieces(p, kind):
        lo, hi = sp.sympify(q.low.value), sp.sympify(q.high.value)
        a, b = _window(p, lo, hi)
        for i in range(int((b - a) * 32) + 1):
            x = a + i / 32
            if (x == a and lo.is_finite and not q.low.included) or (
                x == b and hi.is_finite and not q.high.included
            ):
                continue
            floats.append(f_float(x))
        for x in range(int(a), int(b) + 1):
            if (x == a and lo.is_finite and not q.low.included) or (
                x == b and hi.is_finite and not q.high.included
            ):
                continue
            if a <= x <= b:
                exact.add(f_exact.subs(X, x))
    return floats, exact


def test_range_matches_a_grid_for_every_configuration():
    for (_, _level), (kind, inners, outers) in CONFIG.items():
        for inner, outer, h, k, c, a, b, d in itertools.product(
            inners, outers, (-2, 1), (-3,), (1, 3), (1, 3), (1, 3), range(4)
        ):
            p = ComposeParams(
                seed=0, inner=inner, outer=outer, h=h, k=k, c=c, left=a, right=b, domain=d
            )
            answer = range_set(p, kind)
            floats, exact = _samples(p, kind)
            pieces = [(float(q.start), float(q.end)) for q in _parts(answer)]
            for y in floats:
                assert any(lo - 1e-9 <= y <= hi + 1e-9 for lo, hi in pieces), (p, answer, y)
            for part in _parts(answer):
                for end, included in (
                    (part.start, not part.left_open),
                    (part.end, not part.right_open),
                ):
                    if not end.is_finite:
                        continue
                    hit = any(sp.simplify(v - end) == 0 for v in exact)
                    assert hit == included, (p, answer, end)
                    if not included:
                        nearest = min(abs(y - float(end)) for y in floats)
                        assert nearest < 0.6, (p, answer, end)


def test_function_middle_range_matches_all_domain_placements_and_outer_directions():
    for domain, left, right, k, outer in itertools.product(
        range(4), range(1, 4), range(1, 4), (-3, 0, 2), (PLUS, MINUS)
    ):
        p = ComposeParams(
            seed=0,
            inner=1,
            outer=outer,
            h=1,
            k=k,
            c=1,
            left=left,
            right=right,
            domain=domain,
        )
        if domain == 0:
            u_range = sp.Interval(0, max(left, right) ** 2)
        elif domain == 1:
            high = max(left, right) ** 2
            high_included = right >= left
            u_range = sp.Interval(0, high, right_open=not high_included)
        elif domain == 2:
            u_range = sp.Interval(1, (right + 1) ** 2)
        else:
            u_range = sp.Interval(1, (left + 1) ** 2, left_open=True)

        if outer == PLUS:
            expected = sp.Interval(
                k + u_range.start,
                k + u_range.end,
                left_open=u_range.left_open,
                right_open=u_range.right_open,
            )
        else:
            expected = sp.Interval(
                k - u_range.end,
                k - u_range.start,
                left_open=u_range.right_open,
                right_open=u_range.left_open,
            )
        assert range_set(p, "interval") == expected, (p, expected)


def test_function_middle_hides_and_then_reveals_the_derived_critical_point():
    for domain, label, expected_x, included in (
        (0, "Vertex", 1, True),
        (1, "Vertex", 1, True),
        (2, "Nearest domain endpoint x = 2", 2, True),
        (3, "Nearest domain endpoint x = 0", 0, False),
    ):
        p = ComposeParams(
            seed=0, inner=1, outer=PLUS, h=1, k=0, c=1, left=3, right=1, domain=domain
        )
        prompt = prompt_graph("function", 2, p)
        steps = explain("function", 2, p)

        assert not any(point["x"] == p.h for point in prompt["points"])
        assert all(point.get("tone") != "active" for point in prompt["points"])
        assert steps[0].get("visual") is not None
        revealed = steps[0]["visual"]
        assert revealed["title"] == "Given function"
        assert [path["points"] for path in revealed["paths"]] == [
            path["points"] for path in prompt["paths"]
        ]
        marker = next(point for point in revealed["points"] if point["label"] == label)
        assert marker["tone"] == "active"
        assert marker["x"] == expected_x
        assert marker["included"] is included
        assert sum(point.get("tone") == "active" for point in revealed["points"]) == 1
        if domain == 1:
            assert any(
                point["x"] == p.h - p.left and not point["included"] for point in prompt["points"]
            )
        rule = steps[0]["rules"][0]
        assert "u(I)" in rule["latex"] and "interval" in rule["latex"]
        if domain == 3:
            assert "only an infimum" in rule["explanation"]
            assert "not attained" in rule["explanation"]
        assert "active marker" in revealed["description"].lower()
        assert f"x = {expected_x}" in revealed["description"]
        assert steps[-1]["visual"]["layout"] == "number-line"


def test_each_version_draws_varied_answers():
    registry = practice._registry()
    for version in VERSIONS:
        generator = registry.get(version)
        answers = {str(generator.build(generator.draw(seed)).answer.expected) for seed in range(50)}
        shapes = {
            tuple(
                (p.left_open, p.right_open, p.start.is_finite, p.end.is_finite)
                for p in _parts(generator.build(generator.draw(seed)).answer.expected)
            )
            for seed in range(50)
        }
        assert len(answers) >= 10, version
        assert len(shapes) >= 2, version


def test_checker_accepts_the_range_and_rejects_a_changed_endpoint():
    registry = practice._registry()

    def text(result: sp.Set) -> str:
        def value(v: sp.Expr) -> str:
            if v == sp.oo:
                return "inf"
            if v == -sp.oo:
                return "-inf"
            return str(v).replace("**", "^").replace("exp(", "e^(")

        def piece(q: sp.Interval) -> str:
            left, right = "(" if q.left_open else "[", ")" if q.right_open else "]"
            return f"{left}{value(q.start)},{value(q.end)}{right}"

        return " U ".join(piece(q) for q in _parts(result))

    for version in VERSIONS:
        generator = registry.get(version)
        for seed in range(10):
            task = generator.build(generator.draw(seed))
            expected = task.answer.expected
            first, *rest = _parts(expected)
            if first.start.is_finite:
                wrong = sp.Interval(first.start, first.end, not first.left_open, first.right_open)
            else:
                wrong = sp.Interval(first.start, first.end, first.left_open, not first.right_open)
            for answer, result in ((expected, "correct"), (sp.Union(wrong, *rest), "incorrect")):
                tree = parse_answer_input(text(answer), "real_set", contract=task.answer.contract)
                assert task.answer.check(tree) == result, (version, seed, text(answer))


def test_statements_and_reveals_are_clean():
    glued = re.compile(r"\\(?:le|ge)(?!ft)[A-Za-z]|\\(?:ne|cup|iff)[A-Za-z]")
    registry = practice._registry()
    for version in VERSIONS:
        generator = registry.get(version)
        for seed in range(30):
            task = generator.build(generator.draw(seed))
            assert not re.search(r"x\s*-\s*0\b|\+\s*\(|- -|\+ 0\b", task.statement), task.statement
            record = render(task, registry).record
            assert compose_prompt(record)["paths"]
            steps = compose_steps(record)
            assert steps is not None
            for step in steps:
                assert "Abs(" not in str(step["say"]) and "**" not in str(step["say"])
                texts = [step["latex"], *(rule["latex"] for rule in step.get("rules", []))]
                assert not any(glued.search(str(t)) for t in texts), (version, seed)
            line = steps[-1]["visual"]
            closed: dict[float, bool] = {}
            for part in _parts(task.answer.expected):
                for end, inc in ((part.start, not part.left_open), (part.end, not part.right_open)):
                    if end.is_finite:
                        closed[float(end)] = closed.get(float(end), False) or inc
            assert {point["x"] for point in line["points"]} == set(closed)
            for point in line["points"]:
                assert point["included"] == closed[point["x"]], (version, seed)


def test_real_domain_graphs_show_continuation_and_horizontal_asymptote():
    for outer in (4, 5, 7):  # reciprocal, exponential, and negative reciprocal
        params = ComposeParams(
            seed=0, inner=0, outer=outer, h=1, k=2, c=1, left=1, right=2, domain=0
        )
        graph = prompt_graph("composed", 2, params)

        assert len(graph["paths"]) == 2
        left, right = graph["paths"]
        assert left["arrow"] and right["arrow"]
        assert left["points"][0][0] == params.h > left["points"][-1][0]
        assert right["points"][0][0] == params.h < right["points"][-1][0]

        revealed = prompt_graph("composed", 2, params, reveal=True)
        assert len(revealed["paths"]) == 3
        _, asymptote, _ = revealed["paths"]
        assert asymptote["points"][0][1] == asymptote["points"][-1][1] == 2
        assert "tone" not in asymptote


def test_restricted_absolute_graph_reveals_its_exact_vertex():
    params = ComposeParams(seed=0, inner=0, outer=0, h=1, k=2, c=1, left=1, right=2, domain=0)
    prompt = prompt_graph("absolute", 2, params)
    curve = prompt["paths"][0]["points"]

    assert any(x == 1 for x, _ in curve)
    assert all(point["x"] != 1 for point in prompt["points"])
    reveal = prompt_graph("absolute", 2, params, reveal=True)
    assert any(
        point["label"] == "Vertex"
        and point["x"] == 1
        and point["y"] == 2
        and point["included"]
        and point["tone"] == "active"
        for point in reveal["points"]
    )


def test_absolute_basic_explains_all_nonnegative_inner_values_and_reveals_extremum():
    registry = practice._registry()
    generator = registry.get("analysis-absolute-range-1-v2")

    for outer, h, k in itertools.product((PLUS, MINUS), (-2, 1), (-3, 3)):
        params = next(
            params
            for params in (generator.draw(seed) for seed in range(5000))
            if (params.outer, params.h, params.k) == (outer, h, k)
        )
        task = generator.build(params)
        issued = render(task, registry)
        prompt = compose_prompt(issued.record)
        steps = compose_steps(issued.record)
        assert prompt is not None and steps is not None
        assert len(prompt["paths"]) == 2
        assert prompt["points"] == []
        assert prompt["description"] == "The two branches continue beyond the frame."

        assert steps[0].get("visual") is None
        reveal = steps[1].get("visual")
        assert reveal is not None
        assert reveal["title"] == "Given function"
        assert reveal["description"] == (
            f"Active marker shows the {'minimum' if outer == PLUS else 'maximum'} at x = {h}. "
            "Arrows show the graph continues beyond the frame."
        )
        assert len(reveal["points"]) == 1
        marker = reveal["points"][0]
        assert marker == {
            "label": "Minimum" if outer == PLUS else "Maximum",
            "x": float(h),
            "y": float(k),
            "included": True,
            "tone": "active",
        }
        rule = steps[0]["rules"][0]
        assert rule["title"] == "Absolute value"
        assert "x=h+u" in rule["latex"] and rule["latex"].count("x-h") == 2
        assert "For each u" in rule["explanation"]
        assert len(steps) == 4
        assert steps[-1]["visual"]["layout"] == "number-line"
        assert task.answer.expected == range_set(params, "real")
        endpoint = next(point for point in steps[-1]["visual"]["points"] if point["x"] == k)
        assert endpoint["included"] is True
        assert steps[-1]["visual"]["paths"][0]["arrow"] is True


def test_absolute_middle_reveals_nearest_and_farthest_distance_points():
    registry = practice._registry()
    generator = registry.get("analysis-absolute-range-2-v2")
    targets = set(
        itertools.product((PLUS, MINUS), range(4), itertools.product(range(1, 4), repeat=2))
    )
    params_by_case = {}
    for seed in range(10_000):
        params = generator.draw(seed)
        case = (params.outer, params.domain, (params.left, params.right))
        if case in targets:
            params_by_case.setdefault(case, params)
    assert params_by_case.keys() == targets

    for outer, domain, distances in sorted(targets):
        params = params_by_case[(outer, domain, distances)]
        task = generator.build(params)
        issued = render(task, registry)
        prompt = compose_prompt(issued.record)
        steps = compose_steps(issued.record)
        assert prompt is not None and steps is not None
        assert len(steps) == 4
        assert all(point["x"] != params.h for point in prompt["points"])
        assert all(point["tone"] == "given" for point in prompt["points"])
        assert steps[0]["rules"][0]["title"] == "Absolute value on an interval"
        assert "continuous" in steps[0]["rules"][0]["explanation"]

        reveal = steps[0].get("visual")
        assert reveal is not None
        active = [point for point in reveal["points"] if point["tone"] == "active"]
        q = domain_pieces(params, "interval")[0]
        ends = (q.low, q.high)
        far_distance = max(abs(end.value - params.h) for end in ends)
        farthest = tuple(end for end in ends if abs(end.value - params.h) == far_distance)
        contains_vertex = q.low.value <= params.h <= q.high.value
        if contains_vertex:
            expected = {float(params.h): ("Vertex", True)}
        else:
            nearest = min(ends, key=lambda end: abs(end.value - params.h))
            expected = {
                float(nearest.value): (
                    f"Nearest domain endpoint x = {nearest.value}",
                    nearest.included,
                )
            }
        expected.update(
            {
                float(end.value): (
                    f"Farthest domain endpoint x = {end.value}",
                    end.included,
                )
                for end in farthest
            }
        )
        assert {
            float(point["x"]): (point["label"], point["included"]) for point in active
        } == expected
        assert reveal["description"].startswith("Active markers show the ")
        if contains_vertex:
            farthest_words = "farthest endpoints" if len(farthest) > 1 else "farthest endpoint"
            assert farthest_words in reveal["description"]
        assert "Open points are excluded." in reveal["description"]
        assert task.answer.expected == range_set(params, "interval")
        line = steps[-1]["visual"]
        assert line["layout"] == "number-line"
        actual = {float(point["x"]): point["included"] for point in line["points"]}
        expected_line = {}
        for part in _parts(task.answer.expected):
            for end, included in (
                (part.start, not part.left_open),
                (part.end, not part.right_open),
            ):
                if end.is_finite:
                    expected_line[float(end)] = expected_line.get(float(end), False) or included
        assert actual == expected_line


def test_absolute_advanced_reveals_the_inner_union_before_mapping_it():
    registry = practice._registry()
    generator = registry.get("analysis-absolute-range-3-v2")
    targets = set(itertools.product((PLUS, MINUS), range(4), ((1, 2), (2, 1), (2, 2))))
    params_by_case = {}
    for seed in range(10_000):
        params = generator.draw(seed)
        case = (params.outer, params.domain, (params.left, params.right))
        if case in targets:
            params_by_case.setdefault(case, params)
    assert params_by_case.keys() == targets

    for outer, domain, distances in sorted(targets):
        params = params_by_case[(outer, domain, distances)]
        task = generator.build(params)
        issued = render(task, registry)
        prompt = compose_prompt(issued.record)
        steps = compose_steps(issued.record)
        assert prompt is not None and steps is not None
        assert len(steps) == 4
        assert all(point["tone"] == "given" for point in prompt["points"])
        prompt_coordinates = [(point["x"], point["y"]) for point in prompt["points"]]
        assert len(prompt_coordinates) == len(set(prompt_coordinates))
        if domain == 1 and params.right == 1:
            singleton_x = float(params.h + 1)
            singleton = [point for point in prompt["points"] if point["x"] == singleton_x]
            assert len(singleton) == 1 and singleton[0]["included"]

        reveal = steps[0].get("visual")
        assert reveal is not None
        validate_plot(reveal)
        assert reveal["title"] == f"Inner distance values from vertex x = {params.h}"
        assert reveal["layout"] == "number-line"
        assert reveal["xLabel"] == "u"
        assert "Open points are excluded." in reveal["description"]
        assert all(
            re.fullmatch(r"Part \d+ of the inner-value set", path["label"])
            for path in reveal["paths"]
        )
        assert steps[0]["rules"][0]["title"] == "Absolute value on a union of intervals"
        assert "union" in steps[0]["rules"][0]["explanation"]
        assert "Each interval of u gives its own interval of values" in steps[2]["say"]

        expected_inner = as_set(inner_pieces(params, "union"))
        expected_parts = _parts(expected_inner)
        actual_points = {float(point["x"]): point["included"] for point in reveal["points"]}
        expected_points = {}
        for part in expected_parts:
            for endpoint, included in (
                (part.start, not part.left_open),
                (part.end, not part.right_open),
            ):
                if endpoint.is_finite:
                    expected_points[float(endpoint)] = (
                        expected_points.get(float(endpoint), False) or included
                    )
        assert actual_points == expected_points
        actual_paths = {
            (min(point[0] for point in path["points"]), max(point[0] for point in path["points"]))
            for path in reveal["paths"]
        }
        assert actual_paths == {
            (float(part.start), float(part.end))
            for part in expected_parts
            if part.start.is_finite and part.end.is_finite
        }
        line = steps[-1]["visual"]
        assert line["layout"] == "number-line"
        expected_final = range_set(params, "union")
        actual_final = {float(point["x"]): point["included"] for point in line["points"]}
        expected_final_points = {}
        for part in _parts(expected_final):
            for endpoint, included in (
                (part.start, not part.left_open),
                (part.end, not part.right_open),
            ):
                if endpoint.is_finite:
                    expected_final_points[float(endpoint)] = (
                        expected_final_points.get(float(endpoint), False) or included
                    )
        assert actual_final == expected_final_points


def test_composed_basic_proves_inner_range_and_reveals_outer_extremum():
    registry = practice._registry()
    generator = registry.get("analysis-composed-range-1-v2")
    targets = set(itertools.product((ABS, SQUARE), (ROOT, LOG, NEGROOT), (-2, 2)))
    params_by_case = {}
    for seed in range(10_000):
        params = generator.draw(seed)
        case = (params.inner, params.outer, params.h)
        if case in targets:
            params_by_case.setdefault(case, params)
    assert params_by_case.keys() == targets

    for inner, outer, h in sorted(targets):
        params = params_by_case[(inner, outer, h)]
        task = generator.build(params)
        issued = render(task, registry)
        prompt = compose_prompt(issued.record)
        steps = compose_steps(issued.record)
        assert prompt is not None and steps is not None
        assert len(steps) == 4
        assert prompt["points"] == []
        assert prompt["description"] == "The two branches continue beyond the frame."
        assert steps[0]["rules"][0]["title"] == "Nonnegative inner values"
        assert steps[0].get("visual") is None
        assert steps[1].get("visual") is not None
        inner_latex = steps[0]["latex"].replace(r"\left", "").replace(r"\right", "")
        assert r"u\in[0,\infty)" in inner_latex.replace(" ", "")
        witness = "x = h + u" if inner == ABS else "x = h + sqrt(u)"
        assert witness in steps[0]["rules"][0]["explanation"]

        reveal = steps[1].get("visual")
        assert reveal is not None
        validate_plot(reveal)
        assert reveal["title"] == "Given function"
        active = [point for point in reveal["points"] if point["tone"] == "active"]
        extremum = "Maximum" if outer == NEGROOT else "Minimum"
        assert [(point["label"], point["included"]) for point in active] == [(extremum, True)]
        assert active[0]["x"] == params.h
        assert active[0]["y"] == float(function(params).subs(X, params.h))
        assert extremum.lower() in reveal["description"]
        assert reveal["description"] == (
            f"Active marker shows the {extremum.lower()} at x = {params.h}. "
            "Arrows show the graph continues beyond the frame."
        )
        if outer == NEGROOT:
            assert "decreasing" in steps[1]["say"]
            assert "order of the ends reverses" in steps[1]["say"]
        else:
            assert "increasing" in steps[1]["say"]
        assert "F(0)" in steps[2]["latex"]
        assert r"\lim_{u\to\infty}" in steps[2]["latex"]
        finite_end = (
            params.k + params.c
            if outer == ROOT
            else params.k
            if outer == LOG
            else params.k - params.c
        )
        assert sp.latex(finite_end) in steps[2]["latex"]

        if outer == ROOT:
            expected = sp.Interval(params.k + params.c, sp.oo, right_open=True)
        elif outer == LOG:
            expected = sp.Interval(params.k, sp.oo, right_open=True)
        else:
            expected = sp.Interval(-sp.oo, params.k - params.c, left_open=True)
        assert task.answer.expected == expected == range_set(params, "real")
        final_line = steps[-1]["visual"]
        assert final_line["layout"] == "number-line"
        actual_final = {float(point["x"]): point["included"] for point in final_line["points"]}
        expected_final = {
            float(end): included
            for end, included in (
                (expected.start, not expected.left_open),
                (expected.end, not expected.right_open),
            )
            if end.is_finite
        }
        assert actual_final == expected_final


def test_composed_middle_reveals_extremum_and_asymptote_after_outer_rule():
    registry = practice._registry()
    generator = registry.get("analysis-composed-range-2-v2")
    targets = set(itertools.product((ABS, SQUARE), (RECIP, EXP, NEGRECIP), (-2, 2), (1, 3)))
    params_by_case = {}
    for seed in range(10_000):
        params = generator.draw(seed)
        case = (params.inner, params.outer, params.h, params.c)
        if case in targets:
            params_by_case.setdefault(case, params)
    assert params_by_case.keys() == targets

    for inner, outer, h, c in sorted(targets):
        params = params_by_case[(inner, outer, h, c)]
        task = generator.build(params)
        issued = render(task, registry)
        prompt = compose_prompt(issued.record)
        steps = compose_steps(issued.record)
        assert prompt is not None and steps is not None
        assert len(steps) == 4
        assert prompt["points"] == []
        assert "asymptote" not in prompt["description"].lower()
        assert all("asymptote" not in path["label"].lower() for path in prompt["paths"])
        assert steps[0]["rules"][0]["title"] == "Nonnegative inner values"
        witness = "x = h + u" if inner == ABS else "x = h + sqrt(u)"
        assert witness in steps[0]["rules"][0]["explanation"]
        assert steps[0].get("visual") is None

        reveal = steps[1].get("visual")
        assert reveal is not None
        validate_plot(reveal)
        assert all("asymptote" not in path["label"].lower() for path in reveal["paths"])
        increasing = outer == NEGRECIP
        extremum = "Minimum" if increasing else "Maximum"
        active = [point for point in reveal["points"] if point["tone"] == "active"]
        assert [(point["label"], point["included"]) for point in active] == [(extremum, True)]
        assert active[0]["x"] == h
        assert active[0]["y"] == float(function(params).subs(X, h))
        assert "asymptote" not in reveal["description"].lower()
        if increasing:
            assert "increasing" in steps[1]["say"]
        else:
            assert "decreasing" in steps[1]["say"]
            assert "order of the ends reverses" in steps[1]["say"]
        assert "comes arbitrarily close" in steps[2]["say"]
        assert "never reaches it" in steps[2]["say"]
        assert "F(0)" in steps[2]["latex"]
        assert r"\lim_{u\to\infty}" in steps[2]["latex"]
        limit_reveal = steps[2].get("visual")
        assert limit_reveal is not None
        validate_plot(limit_reveal)
        assert f"Horizontal asymptote y = {params.k:g}" in [
            path["label"] for path in limit_reveal["paths"]
        ]
        assert "approached but not reached" in limit_reveal["description"]

        if outer == RECIP:
            expected = sp.Interval(params.k, sp.Rational(1, c) + params.k, left_open=True)
            finite_end = sp.Rational(1, c) + params.k
        elif outer == EXP:
            expected = sp.Interval(params.k, params.k + 1, left_open=True)
            finite_end = params.k + 1
        else:
            expected = sp.Interval(params.k - sp.Rational(1, c), params.k, right_open=True)
            finite_end = params.k - sp.Rational(1, c)
        assert task.answer.expected == expected == range_set(params, "real")
        assert sp.latex(finite_end) in steps[2]["latex"]
        final_line = steps[-1]["visual"]
        assert final_line["layout"] == "number-line"
        actual = {float(point["x"]): point["included"] for point in final_line["points"]}
        expected_endpoints = {
            float(endpoint): included
            for endpoint, included in (
                (expected.start, not expected.left_open),
                (expected.end, not expected.right_open),
            )
            if endpoint.is_finite
        }
        assert actual == expected_endpoints


def test_composed_advanced_proves_interval_image_before_mapping_and_reveals_extrema():
    registry = practice._registry()
    generator = registry.get("analysis-composed-range-3-v2")
    outer_maps = {
        ROOT: lambda u: sp.sqrt(u + 4) + 2,
        LOG: lambda u: sp.log(u + 1) + 2,
        RECIP: lambda u: 1 / (u + 2) + 2,
        EXP: lambda u: sp.exp(-u) + 2,
        NEGROOT: lambda u: 2 - sp.sqrt(u + 4),
        NEGRECIP: lambda u: 2 - 1 / (u + 2),
    }
    increasing = {ROOT, LOG, NEGRECIP}

    for inner, outer, domain in itertools.product((ABS, SQUARE), outer_maps, range(4)):
        params = ComposeParams(
            seed=0,
            inner=inner,
            outer=outer,
            h=1,
            k=2,
            c=2,
            left=2,
            right=1,
            domain=domain,
        )
        if domain == 0:
            inner_range = sp.Interval(0, 2 if inner == ABS else 4)
        elif domain == 1:
            inner_range = sp.Interval(0, 2 if inner == ABS else 4, right_open=True)
        elif domain == 2:
            inner_range = sp.Interval(1, 2 if inner == ABS else 4)
        else:
            inner_range = sp.Interval(1, 3 if inner == ABS else 9, left_open=True)

        mapping = outer_maps[outer]
        low, high = mapping(inner_range.start), mapping(inner_range.end)
        expected = (
            sp.Interval(
                low,
                high,
                left_open=inner_range.left_open,
                right_open=inner_range.right_open,
            )
            if outer in increasing
            else sp.Interval(
                high,
                low,
                left_open=inner_range.right_open,
                right_open=inner_range.left_open,
            )
        )
        task = generator.build(params)
        assert task.answer.expected == expected == range_set(params, "interval")

        prompt = prompt_graph("composed", 3, params)
        steps = explain("composed", 3, params)
        assert len(steps) == 4
        assert all(point["tone"] == "given" for point in prompt["points"])
        assert not any(
            "Minimum" in point["label"] or "Maximum" in point["label"] for point in prompt["points"]
        )

        inner_visual = steps[0].get("visual")
        assert inner_visual is not None
        validate_plot(inner_visual)
        assert inner_visual["layout"] == "number-line"
        assert inner_visual["xLabel"] == "u"
        expected_inner_points = {
            float(inner_range.start): not inner_range.left_open,
            float(inner_range.end): not inner_range.right_open,
        }
        assert {point["x"]: point["included"] for point in inner_visual["points"]} == (
            expected_inner_points
        )
        assert steps[0]["rules"][0]["title"] == "Inner range on an interval"
        assert "nearest" in steps[0]["rules"][0]["explanation"].lower()
        assert "farthest" in steps[0]["rules"][0]["explanation"].lower()

        mapped_graph = steps[1].get("visual")
        assert mapped_graph is not None
        validate_plot(mapped_graph)
        active = [point for point in mapped_graph["points"] if point.get("tone") == "active"]
        low_x = (1, 1, 2, 0)[domain]
        high_x = (-1, -1, 3, -2)[domain]
        low_included = domain != 3
        high_included = domain != 1
        expected_active = set()
        if outer in increasing:
            if low_included:
                expected_active.add(("Minimum", low_x))
            if high_included:
                expected_active.add(("Maximum", high_x))
        else:
            if high_included:
                expected_active.add(("Minimum", high_x))
            if low_included:
                expected_active.add(("Maximum", low_x))
        assert {(point["label"], point["x"]) for point in active} == expected_active
        assert all(point["included"] for point in active)
        direction = "increasing" if outer in increasing else "decreasing"
        assert direction in steps[1]["say"]
        assert expected == task.answer.expected

        final_visual = steps[3].get("visual")
        assert final_visual is not None
        validate_plot(final_visual)
        assert final_visual["layout"] == "number-line"


def test_composed_advanced_marks_only_included_endpoint_when_farthest_distances_tie():
    for inner, outer in itertools.product((ABS, SQUARE), (ROOT, RECIP)):
        for domain in (0, 1):
            params = ComposeParams(
                seed=0,
                inner=inner,
                outer=outer,
                h=0,
                k=0,
                c=1,
                left=2,
                right=2,
                domain=domain,
            )
            graph = prompt_graph("composed", 3, params, reveal=True)
            inner_visual = explain("composed", 3, params)[0]["visual"]
            assert inner_visual is not None
            validate_plot(inner_visual)
            assert inner_visual["layout"] == "number-line"
            expected_high = 2 if inner == ABS else 4
            assert {point["x"]: point["included"] for point in inner_visual["points"]} == {
                0.0: True,
                float(expected_high): True,
            }
            active = [point for point in graph["points"] if point.get("tone") == "active"]
            if domain == 0 and outer == ROOT:
                expected = {("Minimum", 0), ("Maximum", -2), ("Maximum", 2)}
            elif domain == 0:
                expected = {("Maximum", 0), ("Minimum", -2), ("Minimum", 2)}
            elif outer == ROOT:
                expected = {("Minimum", 0), ("Maximum", 2)}
            else:
                expected = {("Maximum", 0), ("Minimum", 2)}
            assert {(point["label"], point["x"]) for point in active} == expected
            assert all(point["included"] for point in active)
