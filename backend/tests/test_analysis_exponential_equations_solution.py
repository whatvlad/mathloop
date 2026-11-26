from app.engine.analysis_exponential_equations_solution import explain_equation
from app.engine.generators._elementary_common import ElementaryParams


def test_exponential_equation_reveals_cover_empty_and_repeated_roots():
    cases = [
        ("elementary-exponential-linear-v1", ElementaryParams(seed=0, a=1, b=2, c=3, variant=0), 1),
        (
            "elementary-exponential-mixed-bases-v1",
            ElementaryParams(seed=0, a=3, b=1, c=1, variant=0),
            0,
        ),
        (
            "elementary-exponential-substitution-v1",
            ElementaryParams(seed=0, a=2, b=2, c=1, variant=0),
            1,
        ),
        (
            "elementary-exponential-substitution-v1",
            ElementaryParams(seed=0, a=1, b=2, c=2, variant=0),
            2,
        ),
    ]
    for version, params, count in cases:
        steps = explain_equation(version, params)
        assert len(steps) >= 4
        assert any(step.get("rules") for step in steps)
        assert len(steps[-1]["visual"]["points"]) == count


def test_exponential_answers_accept_exact_logarithms():
    from app.engine import practice
    from app.math_input import parse_answer_input

    examples = [
        (
            "elementary-exponential-mixed-bases-v1",
            ElementaryParams(seed=0, a=1, b=1, c=2, variant=0),
            "{(2*ln(3)-ln(2))/(ln(2)-2*ln(3))}",
        ),
        (
            "elementary-exponential-substitution-v1",
            ElementaryParams(seed=0, a=1, b=2, c=2, variant=0),
            "{ln(1/3)/ln(3),ln(2/3)/ln(3)}",
        ),
    ]
    for version, params, text in examples:
        answer = practice._registry().get(version).build(params).answer
        assert (
            answer.check(parse_answer_input(text, "real_set", contract=answer.contract))
            == "correct"
        )


def test_all_bounded_equation_parameters_match_exact_generator_sets():
    import itertools
    import math

    import sympy as sp

    from app.engine import practice

    registry = practice._registry()
    seen = set()
    for a, b, c in itertools.product(range(1, 5), repeat=3):
        for variant in range(6):
            p = ElementaryParams(seed=0, a=a, b=b, c=c, variant=variant)
            for version in (
                "elementary-exponential-linear-v1",
                "elementary-exponential-mixed-bases-v1",
                "elementary-exponential-substitution-v1",
            ):
                task = registry.get(version).build(p)
                values = sorted(float(value.evalf()) for value in task.answer.expected)
                points = sorted(
                    point["x"] for point in explain_equation(version, p)[-1]["visual"]["points"]
                )
                assert len(values) == len(points)
                assert all(
                    math.isclose(x, y, rel_tol=1e-10, abs_tol=1e-10)
                    for x, y in zip(values, points, strict=True)
                )
                if version.endswith("mixed-bases-v1") and not values:
                    assert a + 1 == (c + 1) ** 2
                    assert (a + 1) ** b != (c + 1) ** c
                    seen.add("empty")
                if version.endswith("substitution-v1"):
                    assert task.answer.expected == sp.FiniteSet(
                        sp.log(sp.Rational(a, c + 1)) / sp.log(c + 1),
                        sp.log(sp.Rational(b, c + 1)) / sp.log(c + 1),
                    )
                    seen.add("repeated" if a == b else "distinct")
    assert seen == {"empty", "repeated", "distinct"}


def test_exponential_replay_and_pooled_reveal_without_symbolic_build(monkeypatch):
    import sys
    from dataclasses import replace

    from app.engine import catalogue, practice
    from app.engine.rendering import render
    from app.engine.topics.catalogue import Choice
    from app.visuals import spec

    versions = (
        "elementary-exponential-linear-v1",
        "elementary-exponential-mixed-bases-v1",
        "elementary-exponential-substitution-v1",
        "elementary-exponential-product-inequality-v1",
        "elementary-exponential-reciprocal-exponent-v1",
        "elementary-exponential-reciprocal-substitution-v1",
        "elementary-exponential-rational-inequality-v1",
    )
    topic = practice.ENGINE_TOPICS["exponential-and-logarithmic"]
    for version in versions:
        generator = practice._registry().get(version)
        task = generator.build(generator.draw(0))
        issued = render(task, practice._registry())
        assert practice.replay(issued.record) == task
        selected = replace(topic, levels={1: (Choice(version),)})
        stored = catalogue.build({topic.slug: selected}, practice._registry(), pool_size=1)
        issued = stored.cells[0].problems[0].issued()
        monkeypatch.setattr(catalogue, "load", lambda value=stored: value)
        calls = []

        def profile(frame, event, _arg, collector=calls):
            if event == "call" and frame.f_globals.get("__name__", "").startswith("sympy"):
                collector.append(frame.f_code.co_name)

        previous = sys.getprofile()
        try:
            sys.setprofile(profile)
            payload = spec.solution_payload(issued.steps, issued.record)
        finally:
            sys.setprofile(previous)
        assert payload["steps"][-1]["visual"]["kind"] == "plot2d"
        assert not calls
