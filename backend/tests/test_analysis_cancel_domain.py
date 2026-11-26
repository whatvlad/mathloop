"""A cancelled factor remains excluded from the original fraction."""

import itertools

import sympy as sp

from app.engine import practice
from app.engine.generators.analysis_cancel_domain import CancelDomain, CancelParams
from app.engine.rendering import render
from app.math_input import parse_answer_input
from app.visuals import spec


def test_cancellation_keeps_original_zeros():
    x = sp.Symbol("x", real=True)
    for a, b in itertools.product(range(1, 5), repeat=2):
        p = CancelParams(seed=0, a=a, b=b)
        task = CancelDomain().build(p)
        denominator = (x - a) * (x + b)
        assert sp.solveset(denominator, x, domain=sp.S.Reals) == sp.FiniteSet(a, -b)
        assert sp.cancel(x * (x - a) / denominator - x / (x + b)) == 0
        assert task.answer.expected == sp.S.Reals - sp.FiniteSet(a, -b)
        for text, verdict in [(f"R\\{{-{b},{a}}}", "correct"), (f"R\\{{-{b}}}", "incorrect")]:
            assert (
                task.answer.check(
                    parse_answer_input(text, "real_set", contract=task.answer.contract)
                )
                == verdict
            )


def test_cancel_replay_and_reveal():
    g = practice._registry().get("analysis-cancel-domain-middle-v1")
    for seed in (0, 1, 2):
        task = g.build(g.draw(seed))
        issued = render(task, practice._registry())
        assert practice.replay(issued.record) == task
        assert (
            spec.solution_payload(issued.steps, issued.record)["steps"][-1]["visual"]["layout"]
            == "number-line"
        )
