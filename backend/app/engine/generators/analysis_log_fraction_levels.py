"""Logarithm-of-a-fraction domains: one sign chart, a root intersection, an outer function."""

from dataclasses import dataclass
from typing import Literal

import sympy as sp
from pydantic import Field

from app.engine.answers.computational import RealSetAnswer
from app.engine.codes import encode
from app.engine.models import Drawn, Step, Task
from app.engine.prng import DeterministicRNG
from app.math_input.contracts import InputContract

X = sp.Symbol("x", real=True)


class LogFractionLevelParams(Drawn):
    """Critical points a < b, the fraction form and the square-root placement."""

    a: int = Field(ge=-3, le=2)
    gap: int = Field(ge=2, le=5)
    form: int = Field(ge=0, le=3)
    root: int = Field(ge=0, le=2)
    offset: int = Field(ge=0, le=3)


def fraction(p: LogFractionLevelParams) -> tuple[sp.Expr, sp.Expr]:
    """Forms 0-1 are positive between a and b; forms 2-3 are positive outside."""
    a, b = p.a, p.a + p.gap
    return (
        (X - a, b - X),
        (b - X, X - a),
        (X - a, X - b),
        (X - b, X - a),
    )[p.form]


def bounded(p: LogFractionLevelParams) -> bool:
    return p.form < 2


def log_domain(p: LogFractionLevelParams) -> sp.Set:
    a, b = p.a, p.a + p.gap
    if bounded(p):
        return sp.Interval.open(a, b)
    return sp.Union(sp.Interval.open(-sp.oo, a), sp.Interval.open(b, sp.oo))


def root_term(p: LogFractionLevelParams) -> tuple[sp.Expr, sp.Set]:
    """The square-root radicand and its solution set.

    root 0 and 1 clip one interval at a closed endpoint. root 2 shows a
    condition that changes nothing (bounded) or removes a whole piece (outside).
    """
    a, b = p.a, p.a + p.gap
    inner = a + 1 + p.offset % (p.gap - 1)
    if bounded(p):
        c, rising = ((inner, True), (inner, False), (a, True))[p.root]
    elif p.root == 0:
        c, rising = b + 1 + p.offset % 2, False
    elif p.root == 1:
        c, rising = a - 1 - p.offset % 2, True
    else:
        c, rising = inner, True
    if rising:
        return X - c, sp.Interval(c, sp.oo)
    return c - X, sp.Interval(-sp.oo, c)


def domain(p: LogFractionLevelParams, with_root: bool) -> sp.Set:
    result = log_domain(p)
    if with_root:
        result = result.intersect(root_term(p)[1])
    return result


def advanced_kind(p: LogFractionLevelParams) -> int:
    """0-1: square root of a log on a bounded set, 2: on an outside set, 3: 1/log.

    Two thirds of draws use kinds 0-1, which always have a closed endpoint.
    """
    return p.offset % 2 if p.root < 2 else 2 + p.offset % 2


def advanced_fraction(p: LogFractionLevelParams) -> tuple[sp.Expr, sp.Expr]:
    a, b = p.a, p.a + p.gap
    kind = advanced_kind(p)
    if kind < 2:
        return ((X - a, b - X), (b - X, X - a))[kind]
    if kind == 2:
        return ((X - a, X - b), (X - b, X - a))[p.form % 2]
    return fraction(p)


def midpoint(p: LogFractionLevelParams) -> sp.Rational:
    return sp.Rational(2 * p.a + p.gap, 2)


def advanced_domain(p: LogFractionLevelParams) -> sp.Set:
    a, b, m = p.a, p.a + p.gap, midpoint(p)
    kind = advanced_kind(p)
    if kind == 0:
        return sp.Interval.Ropen(m, b)
    if kind == 1:
        return sp.Interval.Lopen(a, m)
    if kind == 2:
        return sp.Interval.open(b, sp.oo) if p.form % 2 == 0 else sp.Interval.open(-sp.oo, a)
    if bounded(p):
        return sp.Union(sp.Interval.open(a, m), sp.Interval.open(m, b))
    return log_domain(p)


def advanced_formula(p: LogFractionLevelParams) -> str:
    num, den = advanced_fraction(p)
    log = rf"\log\left(\frac{{{sp.latex(num)}}}{{{sp.latex(den)}}}\right)"
    return rf"\frac{{1}}{{{log}}}" if advanced_kind(p) == 3 else rf"\sqrt{{{log}}}"


def formula(p: LogFractionLevelParams, with_root: bool) -> str:
    num, den = fraction(p)
    text = rf"\log\left(\frac{{{sp.latex(num)}}}{{{sp.latex(den)}}}\right)"
    if with_root:
        text += rf"+\sqrt{{{sp.latex(root_term(p)[0])}}}"
    return text


NAMES = {1: "basic", 2: "middle", 3: "advanced"}
PREFIXES = {1: "ANLB", 2: "ANLM", 3: "ANLA"}


@dataclass(frozen=True)
class LogFractionLevel:
    level: Literal[1, 2, 3]
    params = LogFractionLevelParams
    answer = RealSetAnswer
    requires: tuple[str, ...] = ()
    step_text = {
        "log": "Require the logarithm argument to be positive.",
        "root": "Require the square-root input to be nonnegative.",
        "outer": "Apply the outer function's condition to the logarithm.",
        "result": "Write the complete domain.",
    }

    @property
    def code_version(self) -> int:
        return 1 if self.level == 2 else 2

    @property
    def version(self) -> str:
        return f"{self.family}-v{self.code_version}"

    @property
    def family(self) -> str:
        return f"analysis-log-fraction-{NAMES[self.level]}"

    @property
    def prefix(self) -> str:
        return PREFIXES[self.level]

    def draw(self, seed: int) -> LogFractionLevelParams:
        rng = DeterministicRNG(seed)
        return LogFractionLevelParams(
            seed=seed,
            a=rng.randbelow(6) - 3,
            gap=2 + rng.randbelow(4),
            form=rng.randbelow(4),
            root=rng.randbelow(3),
            offset=rng.randbelow(4),
        )

    def input_contract(self, params: LogFractionLevelParams) -> InputContract:
        return InputContract("real_set")

    def build(self, params: LogFractionLevelParams) -> Task:
        if self.level == 3:
            num, den = advanced_fraction(params)
            result = advanced_domain(params)
            ratio = rf"\frac{{{sp.latex(num)}}}{{{sp.latex(den)}}}"
            outer = r"\ne1" if advanced_kind(params) == 3 else r"\ge1"
            steps = [Step("log", rf"{ratio}>0"), Step("outer", rf"{ratio}{outer}")]
            text = advanced_formula(params)
        else:
            with_root = self.level == 2
            num, den = fraction(params)
            result = domain(params, with_root)
            steps = [Step("log", rf"\frac{{{sp.latex(num)}}}{{{sp.latex(den)}}}>0")]
            if with_root:
                steps.append(Step("root", rf"{sp.latex(root_term(params)[0])}\ge0"))
            text = formula(params, with_root)
        steps.append(Step("result", sp.latex(result)))
        return Task(
            f"Find the complete natural real domain of \\(f(x)={text}\\).",
            tuple(steps),
            RealSetAnswer(result),
            {"difficulty": self.level},
            encode(self.prefix, self.code_version, params.seed),
            self.version,
        )


def generators() -> tuple[LogFractionLevel, ...]:
    return (LogFractionLevel(1), LogFractionLevel(2), LogFractionLevel(3))
