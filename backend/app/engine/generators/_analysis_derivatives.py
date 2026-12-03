"""Versioned derivative and differential forms for Analysis I, section 05."""

from dataclasses import replace

import sympy as sp

from app.engine.answers.computational import FormulaAnswer, OrderedAnswer
from app.engine.generators._elementary_common import Built, tex
from app.engine.generators._limit_visuals import path, plot, point
from app.engine.generators._sequence_limits import finish
from app.engine.models import Step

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
        rf"\text{{, use the derivative definition to find }}m,q"
        rf"\text{{ so the join is differentiable. Give }}f'({a}).",
        answer,
        r"\text{Compare the two difference quotients at the join. "
        r"A finite two-sided derivative also requires continuity.}",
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
        rf"f'(x)=e^{{{a}x}}({a}\sin {b}x+{b}\cos {b}x),\quad "
        rf"f''(x)=e^{{{a}x}}(({a**2 - b**2})\sin {b}x+{2 * a * b}\cos {b}x).",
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
                    sp.exp(a * x) * ((a**2 - b**2) * sp.sin(b * x) + 2 * a * b * sp.cos(b * x))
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
        rf"\text{{For }}f(x)=e^{{{rate}x}},\text{{ find }}f^{{(n)}}(x)"
        r"\text{ for an integer }n\ge1.",
        FormulaAnswer(nth, (("x", "real"), ("n", "integer"))),
        r"\text{Differentiate the first few times and identify the repeated factor.}",
        rf"f'(x)={rate}e^{{{rate}x}},\quad f''(x)={rate**2}e^{{{rate}x}},\quad "
        rf"f'''(x)={rate**3}e^{{{rate}x}}\quad\Longrightarrow\quad "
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


def implicit_circle(a: int, b: int, c: int) -> Built:
    radius = float(sp.sqrt(a * a + b * b))
    answer = sp.Rational(-a, b)
    built = finish(
        rf"\text{{For }}x^2+y^2={a * a + b * b}\text{{ at }}({a},{b}),"
        r"\text{ find }\frac{dy}{dx}.",
        FormulaAnswer(answer),
        r"\text{Differentiate the equation with respect to }x\text{, treating "
        r"}y\text{ as a function of }x.",
        rf"2x+2y\frac{{dy}}{{dx}}=0,\quad F_y=2y={2 * b}\ne0\text{{ at the point, so }}"
        rf"\frac{{dy}}{{dx}}=-\frac{{x}}{{y}}=-\frac{{{a}}}{{{b}}}={tex(answer)}.",
    )
    circle = [
        [
            float(radius * sp.cos(2 * sp.pi * i / 64)),
            float(radius * sp.sin(2 * sp.pi * i / 64)),
        ]
        for i in range(65)
    ]
    tangent = [[a - 2 + 4 * i / 31, b + float(answer) * (-2 + 4 * i / 31)] for i in range(32)]
    visual = plot(
        "Implicit circle and tangent",
        "The marked point lies on a regular upper branch. The straight line is its tangent.",
        [{"label": "Circle", "points": circle}, {"label": "Tangent", "points": tangent}],
        [point("Given point", a, b, included=True)],
    )
    return replace(built, visual=visual)


def implicit_composite(a: int, b: int, c: int) -> Built:
    constant = a * a + b * b + (a + b) ** 2
    fx = 4 * a + 2 * b
    fy = 2 * a + 4 * b
    slope = sp.Rational(-fx, fy)
    built = finish(
        rf"\text{{On }}x^2+y^2+(x+y)^2={constant}\text{{, find }}\frac{{dy}}{{dx}}"
        rf"\text{{ at }}({a},{b}).",
        FormulaAnswer(slope),
        r"\text{Differentiate each composite term by the chain rule, with }y=y(x).",
        rf"2x+2yy'+2(x+y)(1+y')=0.\quad "
        rf"F_y=2y+2(x+y)={fy}\ne0.\quad "
        rf"y'=-\frac{{2x+2(x+y)}}{{2y+2(x+y)}}=-\frac{{{fx}}}{{{fy}}}={tex(slope)}.",
    )
    extent = float(sp.sqrt(2 * constant / 3))
    edge = extent - 0.01

    def branch(x: float, sign: int) -> float:
        return float((-x + sign * sp.sqrt(2 * constant - 3 * x**2)) / 2)

    def line(x: float) -> float:
        return float(b + slope * (x - a))

    visual = plot(
        "Implicit curve and tangent",
        "The two ellipse branches meet the marked point with the shown tangent slope.",
        [
            path("Upper branch", -edge, edge, lambda x: branch(x, 1)),
            path("Lower branch", -edge, edge, lambda x: branch(x, -1)),
            path("Tangent", a - 2, a + 2, line),
        ],
        [point("Given point", a, b, included=True)],
    )
    return replace(built, visual=visual)


def implicit_recover_branch(a: int, b: int, c: int) -> Built:
    radius = a + 2
    derivative = sp.Integer(-1)
    partial_y = sp.Integer(radius**2)
    answer = OrderedAnswer(
        (FormulaAnswer(radius), FormulaAnswer(derivative), FormulaAnswer(partial_y)),
        ("Branch value", "Derivative", "Partial derivative"),
    )
    built = finish(
        rf"\text{{For }}x^3+y^3={2 * radius}xy\text{{, the local branch has }}"
        rf"y>\frac{{{4 * radius}}}{{5}}."
        rf"\text{{ Recover }}y({radius})\text{{, verify regularity, and find }}y'({radius}).",
        answer,
        rf"\text{{At }}x={radius}\text{{, factor the equation in }}y."
        r"\text{ The branch condition selects one root. Then check }F_y\ne0.",
        rf"y^3-{2 * radius**2}y+{radius**3}=0=(y-{radius})(y^2+{radius}y-{radius**2})."
        rf"\quad y>{4 * radius}/5\Longrightarrow y={radius}.\quad "
        rf"F_y=3y^2-{2 * radius}x={radius**2}\ne0.\quad "
        rf"y'=-\frac{{3x^2-{2 * radius}y}}{{3y^2-{2 * radius}x}}=-1"
        rf"\text{{ at }}({radius},{radius}).",
    )
    points = []
    for i in range(32):
        t = 0.65 + 0.7 * i / 31
        points.append([2 * radius * t / (1 + t**3), 2 * radius * t**2 / (1 + t**3)])
    tangent = [[radius - 2 + 4 * i / 31, radius - (-2 + 4 * i / 31)] for i in range(32)]
    visual = plot(
        "Selected implicit branch",
        "The highlighted point is regular and the straight line has the branch tangent slope.",
        [{"label": "Selected branch", "points": points}, {"label": "Tangent", "points": tangent}],
        [point("Recovered point", radius, radius, included=True)],
    )
    return replace(built, visual=visual)


def parametric_slope(a: int, b: int, c: int) -> Built:
    x_value = a * c
    y_value = b * c**2
    slope = sp.Rational(2 * b * c, a)
    built = finish(
        rf"\text{{For }}x={a}t,\ y={b}t^2,\text{{ find }}\frac{{dy}}{{dx}}\text{{ at }}t={c}.",
        FormulaAnswer(slope),
        r"\text{Divide }dy/dt\text{ by }dx/dt\text{, checking }dx/dt\ne0.",
        rf"\frac{{dy}}{{dt}}={2 * b}t,\quad\frac{{dx}}{{dt}}={a}\ne0,\quad"
        rf"\frac{{dy}}{{dx}}=\frac{{2\cdot {b}t}}{{{a}}}="
        rf"\frac{{{sp.Rational(2 * b, a).p}}}{{{sp.Rational(2 * b, a).q}}}t,\quad"
        rf"\left.\frac{{dy}}{{dx}}\right|_{{t={c}}}={tex(slope)}.",
    )

    def tangent(x: float) -> float:
        return float(y_value + slope * (x - x_value))

    visual = plot(
        "Parametric curve and tangent",
        "The marked parameter point has the shown tangent slope.",
        [
            path("Curve", x_value - a, x_value + a, lambda x: float(b * (x / a) ** 2)),
            path("Tangent", x_value - a, x_value + a, tangent),
        ],
        [point("At t", x_value, y_value, included=True)],
    )
    return replace(built, visual=visual)


def _parametric_second(a: int, b: int, c: int, *, denominator_power: int) -> Built:
    first = sp.Rational(3 * b * c, 2 * a)
    second = sp.Rational(3 * b, 4 * a**denominator_power * c)
    x_value = a * c**2
    y_value = b * c**3
    answer = OrderedAnswer(
        (FormulaAnswer(first), FormulaAnswer(second)),
        ("First derivative", "Second derivative"),
    )
    calculation = (
        rf"\frac{{dy}}{{dx}}=\frac{{3{b}t^2}}{{2{a}t}}=\frac{{3{b}t}}{{2{a}}},\quad"
        rf"\frac{{d^2y}}{{dx^2}}=\frac{{d(3{b}t/(2{a}))/dt}}{{2{a}t}}"
        rf"=\frac{{3{b}}}{{4{a**denominator_power}t}}={tex(second)}\text{{ at }}t={c}."
        if denominator_power == 1
        else (
            rf"\frac{{dy}}{{dx}}=\frac{{3\cdot {b}t^2}}{{2\cdot {a}t}}="
            rf"\frac{{3\cdot {b}t}}{{2\cdot {a}}},\quad "
            rf"\left.\frac{{dy}}{{dx}}\right|_{{t={c}}}={tex(first)},\quad "
            rf"\frac{{d^2y}}{{dx^2}}=\frac{{d(3\cdot {b}t/(2\cdot {a}))/dt}}{{2\cdot {a}t}}"
            rf"=\frac{{3\cdot {b}/(2\cdot {a})}}{{2\cdot {a}t}}"
            rf"=\frac{{3\cdot {b}}}{{4\cdot {a**denominator_power}t}},\quad "
            rf"\left.\frac{{d^2y}}{{dx^2}}\right|_{{t={c}}}={tex(second)}."
        )
    )
    built = finish(
        rf"\text{{For }}x={a}t^2,\ y={b}t^3\text{{ at }}t={c},\text{{ find }}\frac{{dy}}{{dx}}"
        r"\text{ and }\frac{d^2y}{dx^2}.",
        answer,
        r"\text{Use }\frac{dy}{dx}=\frac{dy/dt}{dx/dt}\text{, then differentiate it "
        r"with respect to }t\text{ and divide by }dx/dt.",
        calculation,
    )
    t_lo, t_hi = max(c / 2, 0.5), c + 1
    x_lo, x_hi = a * t_lo**2, a * t_hi**2
    slope = float(first)
    visual = plot(
        "Parametric curve and tangent",
        "The curve is plotted for positive t where x increases with the parameter.",
        [
            path("Curve", x_lo, x_hi, lambda x: float(b * (x / a) ** 1.5)),
            path("Tangent", x_value - a, x_value + a, lambda x: y_value + slope * (x - x_value)),
        ],
        [point("At t", x_value, y_value, included=True)],
    )
    return replace(built, visual=visual)


def parametric_second(a: int, b: int, c: int) -> Built:
    """Frozen first implementation; its output remains replayable under its old codes."""
    return _parametric_second(a, b, c, denominator_power=1)


def parametric_second_corrected(a: int, b: int, c: int) -> Built:
    """Correctly divides the derivative of dy/dx by dx/dt."""
    return _parametric_second(a, b, c, denominator_power=2)


def parametric_branches(a: int, b: int, c: int) -> Built:
    answer = OrderedAnswer(
        tuple(FormulaAnswer(value) for value in (-1, 1, -1, 1)),
        ("First parameter", "Second parameter", "First slope", "Second slope"),
    )
    built = finish(
        r"\text{For }x=t^2-1,\ y=t(t^2-1),\text{ find the two parameter values and "
        r"branch slopes at }(0,0).",
        answer,
        r"\text{Solve }x=0\text{ and verify }y=0\text{ for each parameter. "
        r"Then check }dx/dt\ne0\text{ and compute }(dy/dt)/(dx/dt).",
        r"t^2-1=0\Longrightarrow t_1=-1<t_2=1.\quad"
        r"\frac{dx}{dt}=2t,\quad\frac{dy}{dt}=3t^2-1.\quad"
        r"\frac{dy}{dx}\bigg|_{t=-1}=-1,\qquad\frac{dy}{dx}\bigg|_{t=1}=1.",
    )
    curve = [[t**2 - 1, t * (t**2 - 1)] for t in (-1.8 + 3.6 * i / 63 for i in range(64))]
    visual = plot(
        "Two branches at one point",
        "Both parameter values reach the origin, but their tangent slopes differ.",
        [
            {"label": "Curve", "points": curve},
            path("First tangent", -1.2, 1.2, lambda x: -x),
            path("Second tangent", -1.2, 1.2, lambda x: x),
        ],
        [point("Shared point", 0, 0, included=True)],
    )
    return replace(built, visual=visual)


def differential_recover_increment(a: int, b: int, c: int) -> Built:
    increment = sp.Rational(c, 3 * a**2)
    base_value = a**3
    built = finish(
        rf"\text{{For }}y=x^3\text{{ at }}x={a},\text{{ the differential is }}dy={c}."
        r"\text{ Recover }dx\text{ from }dy=y'(x)dx.",
        FormulaAnswer(increment),
        r"\text{Evaluate }y'(x)=3x^2\text{ at the supplied point, then solve for }dx.",
        rf"dy=3\cdot {a}^2dx={3 * a**2}dx={c}\quad\Longrightarrow\quad dx={tex(increment)}.",
    )
    lo, hi = max(0, a - 1), a + 1

    def tangent(x: float) -> float:
        return float(base_value + 3 * a**2 * (x - a))

    visual = plot(
        "Differential and tangent",
        "The marked base point sets the tangent slope used to recover the increment.",
        [
            path("Function", lo, hi, lambda x: float(x**3)),
            path("Tangent", lo, hi, tangent),
        ],
        [point("Base point", a, base_value, included=True)],
    )
    return replace(built, visual=visual)


def linear_approximation_bound(a: int, b: int, c: int) -> Built:
    increment = sp.Rational(c, 10)
    base = sp.Integer(a)
    approximation = base**3 + 3 * base**2 * increment
    error_bound = 3 * (base + increment) * increment**2
    answer = OrderedAnswer(
        (FormulaAnswer(approximation), FormulaAnswer(error_bound)),
        ("Linear approximation", "Guaranteed error bound"),
    )
    statement = (
        r"Use the linearization of \(f(x)=x^3\) at "
        rf"\(x={a}\) with \(h={tex(increment)}\). "
        r"Approximate \(f(a+h)\) and give a guaranteed absolute error bound."
    )
    second_derivative_bound = sp.simplify(6 * (base + increment))
    built = Built(
        statement,
        answer,
        (
            Step("linearization_rule", r"L(a+h)=f(a)+f'(a)h."),
            Step("first_derivative", r"f'(x)=3x^2."),
            Step("second_derivative", r"f''(x)=6x."),
            Step("function_at_base", r"f(a)=a^3."),
            Step("derivative_at_base", r"f'(a)=3a^2."),
            Step("linearization_substitute", r"L(a+h)=a^3+3a^2h."),
            Step(
                "numeric_substitute",
                rf"L({base}+{tex(increment)})={base}^3+3\cdot {base}^2\cdot {tex(increment)}.",
            ),
            Step(
                "evaluate_powers",
                rf"={base**3}+3\cdot {base**2}\cdot {tex(increment)}.",
            ),
            Step(
                "evaluate_product",
                rf"={base**3}+{tex(3 * base**2 * increment)}.",
            ),
            Step("combine_terms", rf"={tex(approximation)}."),
            Step("remainder_rule", r"|R_1|\le\frac12Mh^2."),
            Step(
                "select_interval_maximum",
                r"x>0\text{ on the interval, so }|6x|\text{ is largest at the right endpoint}.",
            ),
            Step(
                "bound_second_derivative",
                rf"M=\max_{{x\in[{tex(base)},{tex(base + increment)}]}}|6x|"
                rf"=6\left({tex(base + increment)}\right)={tex(second_derivative_bound)}.",
            ),
            Step(
                "substitute_error_bound",
                rf"|R_1|\le\frac12\cdot{tex(second_derivative_bound)}"
                rf"\cdot\left({tex(increment)}\right)^2.",
            ),
            Step("evaluate_error_bound", rf"|R_1|\le{tex(error_bound)}."),
            Step("result", answer.latex()),
        ),
    )

    def tangent(x: float) -> float:
        return float(base**3 + 3 * base**2 * (x - a))

    visual = plot(
        "Linear approximation and error",
        "The tangent line approximates the cubic near the base point. "
        "The remainder is bounded above.",
        [
            path("Cubic", a, a + float(increment) * 2, lambda x: float(x**3)),
            path("Linearization", a, a + float(increment) * 2, tangent),
        ],
        [point("Base point", a, a**3, included=True)],
    )
    return replace(built, visual=visual)
