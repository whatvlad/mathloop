"""Range of F(u(x)) with u = |x-h| or (x-h)^2 and a monotone outer F, on a stated domain.

The range is found the way a student would: first the set U of inner values on the
domain (with attained or approached ends), then the monotone outer function maps U.
"""

from dataclasses import dataclass
from typing import Literal, NamedTuple

import sympy as sp
from pydantic import Field

from app.engine.answers.computational import RealSetAnswer
from app.engine.codes import encode
from app.engine.models import Drawn, Step, Task
from app.engine.prng import DeterministicRNG
from app.math_input.contracts import InputContract

X = sp.Symbol("x", real=True)
U = sp.Symbol("u", real=True)

ABS, SQUARE = 0, 1
PLUS, MINUS, ROOT, LOG, RECIP, EXP, NEGROOT, NEGRECIP = range(8)
INCREASING = frozenset({PLUS, ROOT, LOG, NEGRECIP})


class End(NamedTuple):
    value: sp.Expr
    included: bool


class Piece(NamedTuple):
    low: End
    high: End


class ComposeParams(Drawn):
    inner: int = Field(ge=0, le=1)
    outer: int = Field(ge=0, le=7)
    h: int = Field(ge=-2, le=2)
    k: int = Field(ge=-3, le=3)
    c: int = Field(ge=1, le=3)
    left: int = Field(ge=1, le=3)
    right: int = Field(ge=1, le=3)
    domain: int = Field(ge=0, le=3)


def inner_expr(p: ComposeParams) -> sp.Expr:
    return sp.Abs(X - p.h) if p.inner == ABS else (X - p.h) ** 2


def outer_expr(p: ComposeParams, u: sp.Expr = U) -> sp.Expr:
    k, c = p.k, p.c
    return (
        u + k,
        k - u,
        sp.sqrt(u + c**2) + k,
        sp.log(u + 1) + k,
        1 / (u + c) + k,
        sp.exp(-u) + k,
        k - sp.sqrt(u + c**2),
        k - 1 / (u + c),
    )[p.outer]


def function(p: ComposeParams) -> sp.Expr:
    return outer_expr(p, inner_expr(p))


def domain_pieces(p: ComposeParams, kind: str) -> list[Piece]:
    """Domain as intervals. kind: 'real', 'interval' (one piece) or 'union' (two pieces)."""
    h, a, b = sp.Integer(p.h), p.left, p.right
    oo = sp.oo
    if kind == "real":
        return [Piece(End(-oo, False), End(oo, False))]
    if kind == "interval":
        return [
            [Piece(End(h - a, True), End(h + b, True))],
            [Piece(End(h - a, False), End(h + b, True))],
            [Piece(End(h + 1, True), End(h + 1 + b, p.domain % 2 == 0))],
            [Piece(End(h - 1 - a, True), End(h - 1, False))],
        ][p.domain]
    return [
        [Piece(End(h - a, True), End(h, False)), Piece(End(h, False), End(h + b, True))],
        [Piece(End(h - a - 1, True), End(h - 1, True)), Piece(End(h + 1, True), End(h + b, True))],
        [Piece(End(h - a - 2, True), End(h - 2, False)), Piece(End(h, False), End(h + 1, True))],
        [Piece(End(h - a, False), End(h, False)), Piece(End(h, False), End(h + b, False))],
    ][p.domain]


def as_set(pieces: list[Piece]) -> sp.Set:
    return sp.Union(
        *(
            sp.Interval(q.low.value, q.high.value, not q.low.included, not q.high.included)
            for q in pieces
        )
    )


def distance_piece(p: ComposeParams, q: Piece) -> Piece:
    """Values of |x-h| on one domain interval, with attained or approached ends."""
    h = p.h
    lo, hi = q.low, q.high
    if lo.value < h < hi.value:
        low = End(sp.Integer(0), True)
    elif lo.value == h:
        low = End(sp.Integer(0), lo.included)
    elif hi.value == h:
        low = End(sp.Integer(0), hi.included)
    elif hi.value < h:
        low = End(h - hi.value, hi.included)
    else:
        low = End(lo.value - h, lo.included)
    if lo.value == -sp.oo or hi.value == sp.oo:
        return Piece(low, End(sp.oo, False))
    left_d, right_d = h - lo.value, hi.value - h
    if left_d > right_d:
        high = End(left_d, lo.included)
    elif right_d > left_d:
        high = End(right_d, hi.included)
    else:
        high = End(left_d, lo.included or hi.included)
    return Piece(low, high)


def inner_pieces(p: ComposeParams, kind: str) -> list[Piece]:
    out = []
    for q in domain_pieces(p, kind):
        d = distance_piece(p, q)
        if p.inner == SQUARE:
            d = Piece(End(d.low.value**2, d.low.included), End(d.high.value**2, d.high.included))
        out.append(d)
    return out


def _outer_at(p: ComposeParams, value: sp.Expr) -> sp.Expr:
    if value == sp.oo:
        return sp.limit(outer_expr(p), U, sp.oo)
    return sp.nsimplify(outer_expr(p, value))


def map_piece(p: ComposeParams, q: Piece) -> Piece:
    """Image of an inner interval under the monotone outer function."""
    a = End(_outer_at(p, q.low.value), q.low.included)
    b = End(_outer_at(p, q.high.value), q.high.included and q.high.value != sp.oo)
    return Piece(a, b) if p.outer in INCREASING else Piece(b, a)


def range_set(p: ComposeParams, kind: str) -> sp.Set:
    return as_set([map_piece(p, q) for q in inner_pieces(p, kind)])


# (exercise type, level) -> domain kind, allowed inner functions, allowed outer functions.
CONFIG: dict[tuple[str, int], tuple[str, tuple[int, ...], tuple[int, ...]]] = {
    ("absolute", 1): ("real", (ABS,), (PLUS, MINUS)),
    ("absolute", 2): ("interval", (ABS,), (PLUS, MINUS)),
    ("absolute", 3): ("union", (ABS,), (PLUS, MINUS)),
    ("function", 2): ("interval", (SQUARE,), (PLUS, MINUS)),
    ("composed", 1): ("real", (ABS, SQUARE), (ROOT, LOG, NEGROOT)),
    ("composed", 2): ("real", (ABS, SQUARE), (RECIP, EXP, NEGRECIP)),
    ("composed", 3): ("interval", (ABS, SQUARE), (ROOT, LOG, RECIP, EXP, NEGROOT, NEGRECIP)),
}
PREFIXES = {
    ("absolute", 1): "ANRAB",
    ("absolute", 2): "ANRAM",
    ("absolute", 3): "ANRAA",
    ("function", 2): "ANRGM",
    ("composed", 1): "ANRCB",
    ("composed", 2): "ANRCM",
    ("composed", 3): "ANRCA",
}


def domain_tex(p: ComposeParams, kind: str) -> str:
    if kind == "real":
        return r"\mathbb{R}"
    parts = []
    for q in domain_pieces(p, kind):
        left = "[" if q.low.included else "("
        right = "]" if q.high.included else ")"
        parts.append(rf"{left}{sp.latex(q.low.value)},{sp.latex(q.high.value)}{right}")
    return r"\cup".join(parts)


@dataclass(frozen=True)
class ComposedRange:
    exercise: Literal["absolute", "function", "composed"]
    level: Literal[1, 2, 3]
    code_version = 2
    params = ComposeParams
    answer = RealSetAnswer
    requires: tuple[str, ...] = ()
    step_text = {
        "inner": "Find the values of the inner expression on the domain.",
        "outer": "Map them with the monotone outer function.",
        "result": "Write the range.",
    }

    @property
    def kind(self) -> str:
        return CONFIG[(self.exercise, self.level)][0]

    @property
    def family(self) -> str:
        return f"analysis-{self.exercise}-range-{self.level}"

    @property
    def version(self) -> str:
        return f"{self.family}-v2"

    @property
    def prefix(self) -> str:
        return PREFIXES[(self.exercise, self.level)]

    def draw(self, seed: int) -> ComposeParams:
        rng = DeterministicRNG(seed)
        _, inners, outers = CONFIG[(self.exercise, self.level)]
        return ComposeParams(
            seed=seed,
            inner=inners[rng.randbelow(len(inners))],
            outer=outers[rng.randbelow(len(outers))],
            h=rng.randbelow(5) - 2,
            k=rng.randbelow(7) - 3,
            c=1 + rng.randbelow(3),
            left=1 + rng.randbelow(3),
            right=1 + rng.randbelow(3),
            domain=rng.randbelow(4),
        )

    def input_contract(self, params: ComposeParams) -> InputContract:
        return InputContract("real_set")

    def build(self, p: ComposeParams) -> Task:
        answer = range_set(p, self.kind)
        formula = rf"f(x)={sp.latex(function(p))},\quad x\in{domain_tex(p, self.kind)}"
        return Task(
            f"Find the complete range of \\({formula}\\).",
            (
                Step("inner", sp.latex(inner_expr(p))),
                Step("outer", sp.latex(outer_expr(p))),
                Step("result", sp.latex(answer)),
            ),
            RealSetAnswer(answer),
            {"difficulty": self.level},
            encode(self.prefix, self.code_version, p.seed),
            self.version,
        )


def generators() -> tuple[ComposedRange, ...]:
    return tuple(ComposedRange(exercise, level) for exercise, level in CONFIG)  # type: ignore[arg-type]
