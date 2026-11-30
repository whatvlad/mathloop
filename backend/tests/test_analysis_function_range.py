import itertools

import sympy as sp

from app.engine.analysis_range_solution import explain_range, range_graph
from app.engine.generators.analysis_function_range import RangeGenerator, RangeParams


def test_range_levels_and_attained_piecewise_endpoint():
    for shift, size in itertools.product(range(-3, 4), range(2, 5)):
        p = RangeParams(seed=0, shift=shift, size=size, variant=0)
        expected = (
            sp.Interval(shift, sp.oo),
            sp.Interval.Ropen(shift, shift + size * size),
            sp.Union(
                sp.Interval.Ropen(shift, shift + size),
                sp.Interval(shift + size + 1, shift + size + 2),
            ),
        )
        for level in (1, 2, 3):
            task = RangeGenerator(level).build(p)
            assert task.answer.expected == expected[level - 1]
            assert range_graph(level, p)["kind"] == "plot2d"
            steps = explain_range(level, p)
            assert len(steps) >= 4
            assert steps[-1]["visual"]["layout"] == "number-line"
        # On the second piece x=2 attains the upper value, although x=0 is excluded.
        assert (2 - 1) ** 2 + shift + size + 1 == shift + size + 2
        assert expected[2].contains(shift + size + 2) is sp.S.true


def test_range_contract_and_replay_with_boundary_errors():
    from app.engine import practice
    from app.engine.rendering import render
    from app.math_input import parse_answer_input
    from app.visuals import spec

    for level in (1, 2, 3):
        generator = practice._registry().get(f"analysis-function-range-{level}-v1")
        for seed in (0, 1, 2, 3):
            p = generator.draw(seed)
            task = generator.build(p)
            assert practice.replay(render(task, practice._registry()).record) == task
            correct = [
                f"[{p.shift},inf)",
                f"[{p.shift},{p.shift + p.size * p.size})",
                f"[{p.shift},{p.shift + p.size}) U [{p.shift + p.size + 1},{p.shift + p.size + 2}]",
            ][level - 1]
            wrong = [
                f"({p.shift},inf)",
                f"[{p.shift},{p.shift + p.size * p.size}]",
                f"[{p.shift},{p.shift + p.size}) U [{p.shift + p.size + 1},{p.shift + p.size + 2})",
            ][level - 1]
            for text, verdict in ((correct, "correct"), (wrong, "incorrect")):
                tree = parse_answer_input(text, "real_set", contract=task.answer.contract)
                assert task.answer.check(tree) == verdict
            issued = render(task, practice._registry())
            steps = spec.solution_payload(issued.steps, issued.record)["steps"]
            assert steps[-1]["visual"]["layout"] == "number-line"


def test_middle_and_piecewise_ranges_have_constructive_witnesses():
    for k, n, h in itertools.product(range(-3, 4), range(2, 5), range(4)):
        p = RangeParams(seed=0, shift=k, size=n, variant=h)
        middle = RangeGenerator(2).build(p).answer.expected
        advanced = RangeGenerator(3).build(p).answer.expected
        for i in range(0, 2 * n):
            x = sp.Rational(h - n) + sp.Rational(i + 1, 2)
            if x <= h + 1:
                y = (x - h) ** 2 + k
                assert middle.contains(y) is sp.S.true
        for i in range(0, 2 * n):
            x = sp.Rational(h - n) + sp.Rational(i, 2)
            y = x - h + k + n
            assert advanced.contains(y) is sp.S.true
        for i in range(1, 5):
            x = sp.Rational(h) + sp.Rational(i, 2)
            y = (x - h - 1) ** 2 + k + n + 1
            assert advanced.contains(y) is sp.S.true
        assert middle.contains(k + n * n) is sp.S.false
        assert advanced.contains(k + n) is sp.S.false
        assert advanced.contains(k + n + 2) is sp.S.true


def test_range_real_preview_checker_distinguishes_open_and_closed():
    from app.engine import practice
    from app.engine.rendering import render
    from local_analysis_preview import _check

    generator = practice._registry().get("analysis-function-range-3-v1")
    p = generator.draw(0)
    issued = render(generator.build(p), practice._registry())
    correct = f"[{p.shift},{p.shift + p.size}) U [{p.shift + p.size + 1},{p.shift + p.size + 2}]"
    assert _check(issued.record, correct) == "correct"
    assert _check(issued.record, correct[:-1] + ")") == "incorrect"


def test_additional_range_families_have_exact_sets_and_witnesses():
    from app.engine.generators.analysis_range_families import (
        AbsoluteRangeGenerator,
        ComposedRangeGenerator,
    )

    for k, n, h in itertools.product(range(-2, 3), range(2, 5), range(3)):
        p = RangeParams(seed=0, shift=k, size=n, variant=h)
        absolute = AbsoluteRangeGenerator(1).build(p).answer.expected
        assert absolute == sp.Interval(k, sp.oo)
        assert ComposedRangeGenerator(1).build(p).answer.expected == sp.Interval(k + h * h, sp.oo)
        middle = ComposedRangeGenerator(2).build(p).answer.expected
        assert middle == sp.Interval(sp.sqrt(k + n * n + h * h), sp.oo)
        advanced = AbsoluteRangeGenerator(3).build(p).answer.expected
        assert advanced == sp.Interval.Lopen(k, k + n)
        assert advanced.contains(k + n) is sp.S.true
        assert advanced.contains(k) is sp.S.false


def test_absolute_advanced_range_includes_attained_maximum():
    from app.engine import practice
    from app.engine.rendering import render
    from local_analysis_preview import _check

    generator = practice._registry().get("analysis-absolute-range-3-v1")
    p = generator.draw(0)
    issued = render(generator.build(p), practice._registry())
    k, n = p.shift, p.size
    assert _check(issued.record, f"({k},{k + n}]") == "correct"
    assert _check(issued.record, f"({k},{k + n})") == "incorrect"
    assert _check(issued.record, f"[{k},{k + n}]") == "incorrect"
