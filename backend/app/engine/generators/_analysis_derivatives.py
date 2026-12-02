"""Versioned derivative and differential forms for Analysis I, section 05."""

from dataclasses import replace

import sympy as sp

from app.engine.answers.computational import FormulaAnswer, OrderedAnswer
from app.engine.generators._elementary_common import Built, tex
from app.engine.generators._limit_visuals import path, plot, point
from app.engine.generators._sequence_limits import finish

X = sp.Symbol("x", real=True)
PIECEWISE_DEFINITION_LABELS = ("Right slope", "Right intercept", "Derivative at join")


def piecewise_derivative_definition(a: int, b: int, c: int) -> Built:
    """Use both one-sided difference quotients to enforce a smooth piecewise join."""
    join = sp.Integer(a)
    quadratic = b * X**2 + c * X
    slope = sp.Integer(2 * a * b + c)
    intercept = sp.Integer(-(b * a**2))
    value = sp.simplify(quadratic.subs(X, join))
    answer = OrderedAnswer(
        (FormulaAnswer(slope), FormulaAnswer(intercept), FormulaAnswer(slope)),
        PIECEWISE_DEFINITION_LABELS,
    )
    built = finish(
        rf"\text{{For }}f(x)=\begin{{cases}}{tex(quadratic)}&x\le {a}\\mx+q&x>{a}\end{{cases}}"
        rf"\text{{, use the derivative definition to find }}m,q\text{{ so the join is differentiable. Give }}f'({a}).",
        answer,
        r"\text{Compare the two difference quotients at the join. A finite two-sided derivative also requires continuity.}",
        rf"h<0:\ \frac{{f({a}+h)-f({a})}}{{h}}={tex(2 * b * a + c)}+{b}h\to {tex(slope)}."
        rf"\quad h>0:\ \frac{{f({a}+h)-f({a})}}{{h}}=m+\frac{{m{a}+q-{tex(value)}}}{{h}}."
        rf"\quad m{a}+q={tex(value)},\ m={tex(slope)}\ \Longrightarrow\ q={tex(intercept)}.",
    )
    left = path("Left branch", a - 2, a, lambda x: float(b * x**2 + c * x))
    right = path("Right branch", a, a + 2, lambda x: float(slope * x + intercept))
    visual = plot(
        "Differentiable join",
        "The two branches meet at the marked point and have the same tangent slope.",
        [left, right],
        [point("Join", a, float(value), included=True)],
    )
    return replace(built, visual=visual)


def explicit_power(a: int, b: int, c: int) -> Built:
    function = a * X**2
    derivative = 2 * a * X
    built = finish(
        rf"\text{{Differentiate using the power rule: }}f(x)={tex(function)}.",
        FormulaAnswer(derivative, (("x", "real"),)),
        r"\text{Apply }\frac{d}{dx}x^n=nx^{n-1}\text{ and keep the constant factor.}",
        rf"f'(x)={a}\cdot 2x={tex(derivative)}.",
    )
    visual = plot(
        "Function and derivative",
        "The marked curves show the function and its slope function.",
        [
            path("f(x)", -2, 2, lambda x: float(a * x**2)),
            path("Slope function", -2, 2, lambda x: float(2 * a * x)),
        ],
    )
    return replace(built, visual=visual)


def higher_second(a: int, b: int, c: int) -> Built:
    function = a * X**4 + b * X**2
    second = 12 * a * X**2 + 2 * b
    built = finish(
        rf"\text{{Find the second derivative of }}f(x)={tex(function)}.",
        FormulaAnswer(second, (("x", "real"),)),
        r"\text{Differentiate twice with the power rule.}",
        rf"f'(x)={tex(4 * a * X**3 + 2 * b * X)},\qquad f''(x)={tex(second)}.",
    )
    visual = plot(
        "Function and second derivative",
        "The lower curve is the change in slope of the function above.",
        [
            path("f(x)", -1.5, 1.5, lambda x: float(a * x**4 + b * x**2)),
            path("Second derivative", -1.5, 1.5, lambda x: float(12 * a * x**2 + 2 * b)),
        ],
    )
    return replace(built, visual=visual)


def higher_chain_product(a: int, b: int, c: int) -> Built:
    function = sp.exp(a * X) * sp.sin(b * X)
    second = sp.exp(a * X) * ((a**2 - b**2) * sp.sin(b * X) + 2 * a * b * sp.cos(b * X))
    built = finish(
        rf"\text{{Find the second derivative of }}f(x)={tex(function)}.",
        FormulaAnswer(second, (("x", "real"),)),
        r"\text{Apply the product and chain rules twice.}",
        rf"f'(x)=e^{{{a}x}}({a}\sin {b}x+{b}\cos {b}x),\quad"
        rf"f''(x)=e^{{{a}x}}(({a**2-b**2})\sin {b}x+{2*a*b}\cos {b}x).",
    )
    visual = plot(
        "Function and second derivative",
        "The second curve records where the function bends upward or downward.",
        [
            path("f(x)", -1, 1, lambda x: float(sp.exp(a * x) * sp.sin(b * x))),
            path(
                "Second derivative",
                -1,
                1,
                lambda x: float(
                    sp.exp(a * x)
                    * ((a**2 - b**2) * sp.sin(b * x) + 2 * a * b * sp.cos(b * x))
                ),
            ),
        ],
    )
    return replace(built, visual=visual)


def higher_nth_order(a: int, b: int, c: int) -> Built:
    order = sp.Symbol("n", integer=True)
    rate = a + 1
    function = sp.exp(rate * X)
    nth = rate**order * function
    built = finish(
        rf"\text{{For }}f(x)=e^{{{rate}x}},\text{{ find }}f^{{(n)}}(x)\text{{ for an integer }}n\ge1.",
        FormulaAnswer(nth, (("x", "real"), ("n", "integer"))),
        r"\text{Differentiate the first few times and identify the repeated factor.}",
        rf"f'(x)={rate}e^{{{rate}x}},\quad f''(x)={rate**2}e^{{{rate}x}},\quad"
        rf"f'''(x)={rate**3}e^{{{rate}x}}\quad\Longrightarrow\quad"
        rf"f^{{(n)}}(x)={rate}^n e^{{{rate}x}}.",
    )
    visual = plot(
        "Exponential derivative pattern",
        "Each shown derivative is the same curve scaled by another factor of a.",
        [
            path("f", -1, 1, lambda x: float(sp.exp(rate * x))),
            path("f prime", -1, 1, lambda x: float(rate * sp.exp(rate * x))),
            path("f double prime", -1, 1, lambda x: float(rate**2 * sp.exp(rate * x))),
            path("f triple prime", -1, 1, lambda x: float(rate**3 * sp.exp(rate * x))),
        ],
    )
    return replace(built, visual=visual)
