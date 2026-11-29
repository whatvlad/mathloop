from app.engine.analysis_exponential_inequalities_solution import explain_inequality
from app.engine.generators._elementary_common import ElementaryParams


def test_exponential_inequality_reveals_cover_four_methods():
    versions = (
        "elementary-exponential-product-inequality-v1",
        "elementary-exponential-reciprocal-exponent-v1",
        "elementary-exponential-reciprocal-substitution-v1",
        "elementary-exponential-rational-inequality-v1",
    )
    for c in (1, 2):
        p = ElementaryParams(seed=0, a=1, b=2, c=c, variant=0)
        for version in versions:
            steps = explain_inequality(version, p)
            assert len(steps) >= 4
            assert any(step.get("rules") for step in steps)
            assert steps[-1]["visual"]["layout"] == "number-line"
            assert all(not point["included"] for point in steps[-1]["visual"]["points"])


def test_exponential_inequality_exact_log_boundaries_are_checked():
    from app.engine import practice
    from app.math_input import parse_answer_input

    examples = [
        ("elementary-exponential-product-inequality-v1", "(2*ln(3)/ln(6),inf)"),
        ("elementary-exponential-reciprocal-substitution-v1", "(ln((2+sqrt(8))/2)/ln(2),inf)"),
        ("elementary-exponential-rational-inequality-v1", "(-inf,ln(1)/ln(3))"),
    ]
    p = ElementaryParams(seed=0, a=1, b=2, c=2, variant=0)
    for version, text in examples:
        answer = practice._registry().get(version).build(p).answer
        assert (
            answer.check(parse_answer_input(text, "real_set", contract=answer.contract))
            == "correct"
        )


def test_all_bounded_inequalities_match_original_expressions_and_plot():
    import itertools
    import math

    import sympy as sp

    from app.engine import practice

    versions = (
        "elementary-exponential-product-inequality-v1",
        "elementary-exponential-reciprocal-exponent-v1",
        "elementary-exponential-reciprocal-substitution-v1",
        "elementary-exponential-rational-inequality-v1",
    )
    for a, b, c in itertools.product(range(1, 5), repeat=3):
        p = ElementaryParams(seed=0, a=a, b=b, c=c, variant=0)
        for version in versions:
            solution = practice._registry().get(version).build(p).answer.expected
            graph = explain_inequality(version, p)[-1]["visual"]
            endpoints = [
                float(end.evalf())
                for end in (solution.start, solution.end)
                if end not in (-sp.oo, sp.oo)
            ]
            assert len(endpoints) == len(graph["points"])
            assert all(
                math.isclose(point["x"], end, abs_tol=1e-10)
                for point, end in zip(graph["points"], endpoints, strict=True)
            )
            for n in range(-8, 9):
                x = n / 2
                if any(abs(x - end) < 1e-9 for end in endpoints) or (
                    version == versions[1] and x == 0
                ):
                    continue
                if version == versions[0]:
                    direct = (a + 1) ** x * (b + 1) ** (x + c) < ((a + 1) * (b + 1)) ** (2 * x)
                elif version == versions[1]:
                    direct = (1 / (a + 1)) ** ((x + b) / x) < (1 / (a + 1)) ** c
                elif version == versions[2]:
                    direct = (a + 1) ** x - (a + 1) ** (-x) > c
                else:
                    t = (b + 1) ** x
                    direct = 1 / (t - a) < 1 / (t * t - a * a)
                assert direct == bool(solution.contains(sp.Rational(n, 2)))


def test_exponential_inequality_real_preview_checker_accepts_equivalent_boundary():
    from app.engine import practice
    from app.engine.rendering import render
    from local_analysis_preview import _check

    generator = practice._registry().get("elementary-exponential-product-inequality-v1")
    params = generator.draw(0)
    issued = render(generator.build(params), practice._registry())
    text = f"({params.c}*ln({params.b + 1})/(ln({params.a + 1})+ln({params.b + 1})),inf)"
    assert _check(issued.record, text) == "correct"
    assert _check(issued.record, text.replace("(", "[", 1)) == "incorrect"
