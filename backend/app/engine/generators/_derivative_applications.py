"""Mean value theorem and related-rate families for Analysis section 06."""
# Generated TeX templates remain on one source line so each rendered solution step stays intact.
# ruff: noqa: E501

import sympy as sp

from app.engine.answers.computational import (
    CategoryAnswer,
    FormulaAnswer,
    LimitAnswer,
    OrderedAnswer,
    RealSetAnswer,
)
from app.engine.blocks.analysis_one import X
from app.engine.generators._elementary_common import Built, tex
from app.engine.models import Answer, Step


def _built(statement: str, expected: sp.Expr | sp.Set, lines: tuple[str, ...]) -> Built:
    answer = RealSetAnswer(expected) if isinstance(expected, sp.Set) else FormulaAnswer(expected)
    keys = ("method", "hypotheses", "average_rate", "derivative", "solve", "result")
    steps = tuple(Step(key, line) for key, line in zip(keys, lines, strict=True))
    return Built(r"\(" + statement + r"\)", answer, steps)


def _ordered(statement: str, answer: Answer, lines: tuple[str, ...]) -> Built:
    keys = ("method", "critical_values", "sign_analysis", "classification", "solve", "result")
    return Built(
        r"\(" + statement + r"\)",
        answer,
        tuple(Step(key, line) for key, line in zip(keys, lines, strict=True)),
    )


def mean_value_quadratic(a: int, b: int, c: int) -> Built:
    left, right = a, a + 2 * b
    function = X**2 + c
    point = a + b
    slope = sp.simplify((function.subs(X, right) - function.subs(X, left)) / (right - left))
    return _built(
        rf"\text{{For }}f(x)=x^2+{c}\text{{ on }}[{left},{right}]\text{{, verify the hypotheses of}}"
        rf"\text{{ the Mean Value Theorem and find every }}\xi\in({left},{right})\text{{ such that }}"
        rf"f'(\xi)=\frac{{f({right})-f({left})}}{{{right}-{left}}}.",
        sp.FiniteSet(point),
        (
            r"f\text{ is a polynomial, so it is continuous on the closed interval and differentiable inside it.}",
            rf"f({left})={tex(function.subs(X, left))},\quad f({right})={tex(function.subs(X, right))}.",
            rf"\frac{{f({right})-f({left})}}{{{right}-{left}}}=\frac{{{tex(function.subs(X, right))}-{tex(function.subs(X, left))}}}{{{right - left}}}={tex(slope)}.",
            r"f'(x)=2x.",
            rf"2\xi={tex(slope)}\quad\Longrightarrow\quad\xi={point}.",
            rf"\boxed{{\xi={point}}},\qquad {left}<{point}<{right}.",
        ),
    )


def mean_value_cubic(a: int, b: int, c: int) -> Built:
    left, right = 0, 2 * a
    function = X**3 - 3 * a * X**2 + b * X + c
    secant = sp.simplify((function.subs(X, right) - function.subs(X, left)) / right)
    roots = sp.solve(sp.diff(function, X) - secant, X)
    expected = sp.FiniteSet(*roots)
    return _built(
        rf"\text{{For }}f(x)=x^3-3({a})x^2+{b}x+{c}\text{{ on }}[0,{right}]\text{{, verify}}"
        r"\text{ the Mean Value Theorem hypotheses and find the complete set of points }"
        rf"\xi\in(0,{right})\text{{ satisfying }}f'(\xi)=\frac{{f({right})-f(0)}}{{{right}}}.",
        expected,
        (
            rf"f\text{{ is a polynomial, hence continuous on }}[0,{right}]\text{{ and differentiable on }}(0,{right}).",
            rf"f(0)={tex(function.subs(X, 0))},\quad f({right})={tex(function.subs(X, right))}.",
            rf"\frac{{f({right})-f(0)}}{{{right}}}={tex(secant)}.",
            rf"f'(x)={tex(sp.diff(function, X))}.",
            rf"f'(\xi)={tex(secant)}\iff {tex(sp.factor((sp.diff(function, X) - secant).subs(X, sp.Symbol('xi'))))}=0\iff \xi\in{tex(expected)}.",
            rf"\boxed{{\xi\in{tex(expected)}}};\quad 0<{tex(min(roots))}\le\xi\le{tex(max(roots))}<{right}.",
        ),
    )


def mean_value_parameter_cubic(a: int, b: int, c: int) -> Built:
    return mean_value_cubic(a, b, c)


def tangent_and_normal_parabola(a: int, b: int, c: int) -> Built:
    function = a * X**2 + b
    point = c
    ordinate = function.subs(X, point)
    slope = sp.diff(function, X).subs(X, point)
    tangent = sp.expand(ordinate + slope * (X - point))
    normal_slope = -sp.Rational(1, slope)
    normal = sp.expand(ordinate + normal_slope * (X - point))
    answer = OrderedAnswer(
        (FormulaAnswer(tangent, (("x", "real"),)), FormulaAnswer(normal, (("x", "real"),))),
        ("Tangent line", "Normal line"),
    )
    return Built(
        r"\("
        + rf"\text{{For }}f(x)={tex(function)}\text{{ at }}x_0={point},"
        + r"\text{ find the tangent and normal line equations.}\)",
        answer,
        (
            Step(
                "method",
                r"\text{Use the derivative to find the tangent slope at the contact point.}",
            ),
            Step(
                "point",
                rf"f({point})={tex(ordinate)}\text{{, so the contact point is }}({point},{tex(ordinate)}).",
            ),
            Step(
                "derivative", rf"f'(x)={tex(sp.diff(function, X))},\qquad f'({point})={tex(slope)}."
            ),
            Step(
                "tangent",
                rf"y-{tex(ordinate)}={tex(slope)}(x-{point})\quad\Longrightarrow\quad y={tex(tangent)}.",
            ),
            Step("normal", rf"m_{{\text{{normal}}}}=-\frac1{{{tex(slope)}}}={tex(normal_slope)}."),
            Step(
                "result",
                rf"y-{tex(ordinate)}={tex(normal_slope)}(x-{point})\quad\Longrightarrow\quad y={tex(normal)}.",
            ),
        ),
    )


def tangent_parallel_quartic_detailed(a: int, b: int, c: int) -> Built:
    point = 1 + c % 2
    function = X**4 - a * X + b
    slope = sp.diff(function, X).subs(X, point)
    ordinate = function.subs(X, point)
    line = sp.expand(slope * (X - point) + ordinate)
    answer = OrderedAnswer(
        (
            FormulaAnswer(point),
            FormulaAnswer(ordinate),
            FormulaAnswer(line, (("x", "real"),)),
        ),
        ("Abscissa", "Ordinate", "Tangent line"),
    )
    return Built(
        r"\("
        + rf"\text{{Find the point of contact and tangent line to }}f(x)={tex(function)}"
        + rf"\text{{ parallel to }}y={tex(slope)}x+{c}.\)",
        answer,
        (
            Step("method", r"\text{Parallel lines have equal slopes, so solve }f'(x_0)=m."),
            Step("derivative", rf"f'(x)=4x^3-{a};\quad m={tex(slope)}."),
            Step(
                "solve",
                rf"4x_0^3-{a}={tex(slope)}\iff x_0={point};\text{{ uniqueness follows since }}f''(x)=12x^2\ge0\text{{ and }}f'\text{{ is strictly increasing.}}",
            ),
            Step("point", rf"y_0=f({point})={tex(ordinate)};\quad P=({point},{tex(ordinate)})."),
            Step(
                "tangent", rf"y-y_0=f'(x_0)(x-x_0)\iff y-{tex(ordinate)}={tex(slope)}(x-{point})."
            ),
            Step(
                "result", rf"\boxed{{x_0={point},\quad y_0={tex(ordinate)},\quad y={tex(line)}}}."
            ),
        ),
    )


def tangent_pair_perpendicular_detailed(a: int, b: int, c: int) -> Built:
    function = a * X / (1 + X**2)
    root = 1 / sp.sqrt(b + 1)
    slope = sp.Rational(a * b * (b + 1), (b + 2) ** 2)
    contacts = []
    for point in (-root, root):
        ordinate = sp.simplify(function.subs(X, point))
        line = sp.expand(slope * (X - point) + ordinate)
        contacts.append(
            OrderedAnswer(
                (
                    FormulaAnswer(point),
                    FormulaAnswer(ordinate),
                    FormulaAnswer(line, (("x", "real"),)),
                ),
                ("Abscissa", "Ordinate", "Tangent line"),
            )
        )
    answer = OrderedAnswer(tuple(contacts), ("Left tangent", "Right tangent"))
    normal_line = rf"{(b + 2) ** 2}x+{a * b * (b + 1)}y-{c}=0"
    return Built(
        r"\("
        + rf"\text{{Find every tangent to }}f(x)={tex(function)}"
        + rf"\text{{ perpendicular to the line }}{normal_line}\text{{.}}\)",
        answer,
        (
            Step(
                "method",
                r"\text{A tangent perpendicular to the given line has slope equal to the negative reciprocal of its slope.}",
            ),
            Step(
                "derivative",
                rf"\text{{The given line has slope }}-\frac{{{(b + 2) ** 2}}}{{{a * b * (b + 1)}}};\quad m_\mathrm{{tan}}=\frac{{{a * b * (b + 1)}}}{{{(b + 2) ** 2}}}.",
            ),
            Step(
                "solve",
                rf"f'(x)=\frac{{{a}(1-x^2)}}{{(1+x^2)^2}}=m_\mathrm{{tan}}\iff x^2=\frac1{{{b + 1}}};\text{{ the other quadratic root is negative.}}",
            ),
            Step(
                "point",
                rf"\text{{Thus the two contacts are }}x_0=\pm\frac1{{\sqrt{{{b + 1}}}}};\quad f(x_0)=\frac{{a x_0}}{{1+x_0^2}}=\pm\frac{{a\sqrt{{{b + 1}}}}}{{{b + 2}}}.",
            ),
            Step(
                "tangent",
                rf"y-f(x_0)=m_\mathrm{{tan}}(x-x_0);\quad y=\frac{{{a * b * (b + 1)}}}{{{(b + 2) ** 2}}}x\pm\frac{{2a\sqrt{{{b + 1}}}}}{{{(b + 2) ** 2}}}.",
            ),
            Step(
                "result",
                rf"x_0=\pm\frac1{{\sqrt{{{b + 1}}}}},\quad y_0=\pm\frac{{a\sqrt{{{b + 1}}}}}{{{b + 2}}},\quad y=\frac{{{a * b * (b + 1)}}}{{{(b + 2) ** 2}}}x\pm\frac{{2a\sqrt{{{b + 1}}}}}{{{(b + 2) ** 2}}}.",
            ),
        ),
    )


def motion_rate(a: int, b: int, c: int) -> Built:
    position = a * X**2 + b * X + c
    time = a
    velocity = sp.diff(position, X).subs(X, time)
    acceleration = sp.diff(position, X, 2).subs(X, time)
    answer = OrderedAnswer(
        (FormulaAnswer(velocity), FormulaAnswer(acceleration)),
        ("Velocity at stated time", "Acceleration"),
    )
    return Built(
        r"\("
        + rf"\text{{A particle moves on a line with position }}s(t)={tex(position)}"
        + rf"\text{{ metres, where }}t\ge0\text{{ is measured in seconds. Find its velocity and acceleration at }}t={time}\text{{ s.}}\)",
        answer,
        (
            Step(
                "method",
                r"\text{Velocity is the derivative of position, and acceleration is the derivative of velocity.}",
            ),
            Step("derivative", rf"v(t)=s'(t)={tex(sp.diff(position, X))}\text{{ m/s}}."),
            Step("point", rf"v({time})={tex(velocity)}\text{{ m/s}}."),
            Step("derivative", rf"a(t)=v'(t)=s''(t)={tex(acceleration)}\text{{ m/s}}^2."),
            Step("point", rf"a({time})={tex(acceleration)}\text{{ m/s}}^2."),
            Step(
                "result",
                rf"\boxed{{v({time})={tex(velocity)}\text{{ m/s}},\quad a({time})={tex(acceleration)}\text{{ m/s}}^2}}.",
            ),
        ),
    )


def monotone_parameter_cubic(a: int, b: int, c: int) -> Built:
    parameter = a - c
    function = X**3 - 3 * parameter * X
    if parameter > 0:
        root = sp.sqrt(parameter)
        increasing = sp.Union(sp.Interval.open(-sp.oo, -root), sp.Interval.open(root, sp.oo))
        decreasing = sp.Interval.open(-root, root)
        critical = rf"x=\pm\sqrt{{{parameter}}}"
        sign = rf"f'(x)=3(x^2-{parameter});\ f'(x)>0\text{{ for }}|x|>\sqrt{{{parameter}}},\ f'(x)<0\text{{ inside.}}"
    else:
        increasing = sp.S.Reals
        decreasing = sp.S.EmptySet
        critical = r"f'(x)=0\text{ has no real roots}" if parameter < 0 else r"f'(x)=0\iff x=0"
        sign = (
            rf"f'(x)=3(x^2+{-parameter})>0\text{{ for all }}x."
            if parameter < 0
            else r"f'(x)=3x^2\ge0\text{ and is positive except at one point, so }f\text{ is strictly increasing.}"
        )
    return _ordered(
        rf"\text{{Give the strict monotonicity intervals on }}\mathbb{{R}}\text{{ for }}f(x)={tex(function)}"
        rf"\text{{, where the parameter is }}d={parameter}.",
        OrderedAnswer(
            (RealSetAnswer(increasing), RealSetAnswer(decreasing)),
            ("Increasing on", "Decreasing on"),
        ),
        (
            r"\text{Find the derivative and its real zeros; these divide the domain into sign intervals.}",
            critical + ".",
            sign,
            rf"\text{{The derivative is positive on }}{tex(increasing)}"
            rf"\text{{ and negative on }}{tex(decreasing)}.",
            r"\text{A zero derivative at one isolated point does not prevent strict increase across it.}"
            if parameter == 0
            else r"\text{Use the derivative sign on each interval.}",
            rf"\boxed{{\text{{Increasing: }}{tex(increasing)},\quad\text{{decreasing: }}{tex(decreasing)}}}.",
        ),
    )


def extrema_parameter_cubic(a: int, b: int, c: int) -> Built:
    parameter = a - c
    function = X**3 - 3 * parameter * X
    if parameter > 0:
        root = sp.sqrt(parameter)
        minima = sp.FiniteSet(root)
        min_values = sp.FiniteSet(-2 * parameter ** sp.Rational(3, 2))
        maxima = sp.FiniteSet(-root)
        max_values = sp.FiniteSet(2 * parameter ** sp.Rational(3, 2))
    else:
        minima = min_values = maxima = max_values = sp.S.EmptySet
    answer = OrderedAnswer(
        tuple(RealSetAnswer(value) for value in (minima, min_values, maxima, max_values)),
        ("Minimum points", "Minimum values", "Maximum points", "Maximum values"),
    )
    derivative = sp.factor(sp.diff(function, X))
    return _ordered(
        rf"\text{{Find and classify every local extremum of }}f(x)={tex(function)}\text{{ on }}\mathbb{{R}}"
        rf"\text{{, where }}d={parameter}.\text{{ Give both the point and its value.}}",
        answer,
        (
            r"\text{Differentiate and solve }f'(x)=0\text{ to find critical points.}",
            rf"f'(x)={tex(derivative)};\quad "
            + (
                rf"x=\pm\sqrt{{{parameter}}}."
                if parameter > 0
                else r"f'(x)>0\text{ everywhere, so there are no critical points}."
                if parameter < 0
                else r"x=0\text{ is the only critical point}."
            ),
            r"\text{Use the sign of }f'\text{ on the intervals separated by the critical points.}",
            (
                rf"f'\text{{ changes }}+\to-\text{{ at }}-\sqrt{{{parameter}}}\text{{ (maximum), and }}-\to+\text{{ at }}\sqrt{{{parameter}}}\text{{ (minimum).}}"
                if parameter > 0
                else r"f'\text{ does not change sign, so there is no local extremum.}"
            ),
            r"\text{Substitute each extremum abscissa into }f\text{ to find its value.}",
            rf"\boxed{{\text{{min point/value: }}{tex(minima)}\,/\,{tex(min_values)},\quad\text{{max point/value: }}{tex(maxima)}\,/\,{tex(max_values)}}}.",
        ),
    )


def convexity_parameter_quartic(a: int, b: int, c: int) -> Built:
    parameter = a - c
    function = X**4 + parameter * X**2
    if parameter < 0:
        root = sp.sqrt(-sp.Rational(parameter, 6))
        convex = sp.Union(sp.Interval.open(-sp.oo, -root), sp.Interval.open(root, sp.oo))
        concave = sp.Interval.open(-root, root)
        points = sp.FiniteSet(-root, root)
    else:
        convex = sp.S.Reals
        concave = sp.S.EmptySet
        points = sp.S.EmptySet
    second = sp.factor(sp.diff(function, X, 2))
    answer = OrderedAnswer(
        (RealSetAnswer(convex), RealSetAnswer(concave), RealSetAnswer(points)),
        ("Convex on", "Concave on", "Inflection points"),
    )
    return _ordered(
        rf"\text{{Find where }}f(x)={tex(function)}\text{{ is convex or concave on }}\mathbb{{R}}\text{{, and all inflection abscissas.}}",
        answer,
        (
            r"\text{Differentiate twice; the sign of }f''\text{ determines convexity and concavity.}",
            rf"f''(x)={tex(second)}.",
            (
                rf"f''(x)=0\iff x=\pm{tex(root)}."
                if parameter < 0
                else r"f''(x)=0\text{ has no roots}"
                if parameter > 0
                else r"f''(x)=12x^2\text{ has the repeated zero }x=0."
            ),
            (
                rf"f''<0\text{{ on }}{tex(concave)}\text{{ and }}f''>0\text{{ outside it.}}"
                if parameter < 0
                else (
                    r"f''\ge0\text{ everywhere; its repeated zero does not change sign.}"
                    if parameter == 0
                    else r"f''>0\text{ everywhere.}"
                )
            ),
            r"\text{An inflection requires a sign change of }f''\text{ at a point of the domain.}",
            rf"\boxed{{\text{{convex: }}{tex(convex)},\quad\text{{concave: }}{tex(concave)},\quad\text{{inflections: }}{tex(points)}}}.",
        ),
    )


def global_open_linear(a: int, b: int, c: int) -> Built:
    right = a + b
    attainment = ("attained", "not_attained")
    answer = OrderedAnswer(
        (
            FormulaAnswer(a),
            FormulaAnswer(right),
            CategoryAnswer("not_attained", attainment),
            CategoryAnswer("not_attained", attainment),
        ),
        ("Infimum", "Supremum", "Minimum attained", "Maximum attained"),
    )
    return Built(
        r"\("
        + rf"\text{{For }}f(x)=x\text{{ on the open interval }}({a},{right}),"
        + r"\text{ find the infimum and supremum and state whether either is attained.}\)",
        answer,
        (
            Step(
                "method", r"\text{The function }f(x)=x\text{ is strictly increasing on its domain.}"
            ),
            Step(
                "domain",
                rf"\text{{The domain is }}({a},{right})\text{{; neither endpoint belongs to it.}}",
            ),
            Step("bounds", rf"{a}<x<{right}\quad\Longrightarrow\quad {a}<f(x)<{right}."),
            Step(
                "bounds",
                rf"\text{{Values approach }}{a}\text{{ from above and }}{right}\text{{ from below.}}",
            ),
            Step("attainment", r"\text{Neither endpoint value is attained on this open interval.}"),
            Step(
                "result", rf"\boxed{{\inf f={a},\ \sup f={right};\ \text{{neither is attained}}}}."
            ),
        ),
    )


def monotone_cubic_basic(a: int, b: int, c: int) -> Built:
    function = X**3 - 3 * X
    increasing = sp.Union(sp.Interval.open(-sp.oo, -1), sp.Interval.open(1, sp.oo))
    decreasing = sp.Interval.open(-1, 1)
    answer = OrderedAnswer(
        (RealSetAnswer(increasing), RealSetAnswer(decreasing)),
        ("Increasing on", "Decreasing on"),
    )
    return _ordered(
        rf"\text{{Find the strict monotonicity intervals on }}\mathbb{{R}}\text{{ for }}f(x)={tex(function)}.",
        answer,
        (
            r"\text{Differentiate; the sign of }f'\text{ determines strict monotonicity.}",
            r"f'(x)=3x^2-3=3(x-1)(x+1);\quad f'(x)=0\iff x=-1,1.",
            r"f'(x)>0\text{ when }x<-1\text{ or }x>1,\quad f'(x)<0\text{ when }-1<x<1.",
            rf"\text{{Thus }}f\text{{ increases on }}{tex(increasing)}\text{{ and decreases on }}{tex(decreasing)}.",
            r"\text{The two critical points separate all intervals in the real domain.}",
            rf"\boxed{{\text{{increasing: }}{tex(increasing)},\quad\text{{decreasing: }}{tex(decreasing)}}}.",
        ),
    )


def monotone_rational_poles(a: int, b: int, c: int) -> Built:
    radius = a
    decreasing = sp.Union(
        sp.Interval.open(-sp.oo, -radius),
        sp.Interval.open(-radius, radius),
        sp.Interval.open(radius, sp.oo),
    )
    answer = OrderedAnswer(
        (RealSetAnswer(sp.S.EmptySet), RealSetAnswer(decreasing)),
        ("Increasing on", "Decreasing on"),
    )
    return _ordered(
        rf"\text{{Find the strict monotonicity intervals of }}f(x)=\frac{{x}}{{x^2-{radius**2}}}.",
        answer,
        (
            r"\text{First exclude denominator zeros, then analyze the derivative on each domain interval.}",
            rf"D_f=\mathbb{{R}}\setminus\{{-{radius},{radius}\}}.",
            rf"f'(x)=\frac{{(x^2-{radius**2})-2x^2}}{{(x^2-{radius**2})^2}}=-\frac{{x^2+{radius**2}}}{{(x^2-{radius**2})^2}}<0\quad(x\in D_f).",
            r"\text{The derivative is strictly negative on each connected component of the domain.}",
            rf"\text{{There is no increasing interval; }}f\text{{ is decreasing on each component }}{tex(decreasing)}.",
            rf"\boxed{{\text{{increasing: }}\varnothing,\quad\text{{decreasing: }}{tex(decreasing)}}}.",
        ),
    )


def extrema_single_quadratic(a: int, b: int, c: int) -> Built:
    shift = b
    function = (X - shift) ** 2 + c
    point = sp.Integer(shift)
    value = sp.Integer(c)
    answer = OrderedAnswer(
        (
            RealSetAnswer(sp.FiniteSet(point)),
            RealSetAnswer(sp.FiniteSet(value)),
            RealSetAnswer(sp.S.EmptySet),
            RealSetAnswer(sp.S.EmptySet),
        ),
        ("Minimum points", "Minimum values", "Maximum points", "Maximum values"),
    )
    return _ordered(
        rf"\text{{Find and classify all local extrema of }}f(x)={tex(function)}\text{{ on }}\mathbb{{R}}.",
        answer,
        (
            r"\text{Solve }f'(x)=0\text{ to find the critical points.}",
            rf"f'(x)=2(x-{shift});\quad f'(x)=0\iff x={shift}.",
            rf"f'(x)<0\text{{ for }}x<{shift},\quad f'(x)>0\text{{ for }}x>{shift}.",
            rf"f'\text{{ changes from negative to positive at }}x={shift};\text{{ this is a local minimum.}}",
            r"\text{There is no local maximum because the derivative has no positive-to-negative sign change.}",
            rf"f({shift})={value};\quad\boxed{{\text{{minimum point/value: }}\{{{shift}\}}/\{{{value}\}},\quad\text{{no maximum}}}}.",
        ),
    )


def extrema_two_point_cubic(a: int, b: int, c: int) -> Built:
    parameter = a
    function = X**3 - 3 * parameter * X + c
    root = sp.sqrt(parameter)
    minimum_point = root
    minimum_value = c - 2 * parameter ** sp.Rational(3, 2)
    maximum_point = -root
    maximum_value = c + 2 * parameter ** sp.Rational(3, 2)
    answer = OrderedAnswer(
        tuple(
            RealSetAnswer(value)
            for value in (
                sp.FiniteSet(minimum_point),
                sp.FiniteSet(minimum_value),
                sp.FiniteSet(maximum_point),
                sp.FiniteSet(maximum_value),
            )
        ),
        ("Minimum points", "Minimum values", "Maximum points", "Maximum values"),
    )
    derivative = sp.factor(sp.diff(function, X))
    return _ordered(
        rf"\text{{Find every local extremum of }}f(x)={tex(function)}\text{{ on }}\mathbb{{R}},\text{{ giving its point and value.}}",
        answer,
        (
            r"\text{Differentiate and solve }f'(x)=0\text{.}",
            rf"f'(x)={tex(derivative)}=0\iff x=\pm\sqrt{{{parameter}}}.",
            rf"f'(x)>0\text{{ on }}(-\infty,-\sqrt{{{parameter}}})\cup(\sqrt{{{parameter}}},\infty),\quad f'(x)<0\text{{ between the roots.}}",
            rf"f'\text{{ changes }}+\to-\text{{ at }}-\sqrt{{{parameter}}}\text{{ (maximum), and }}-\to+\text{{ at }}\sqrt{{{parameter}}}\text{{ (minimum).}}",
            rf"f(-\sqrt{{{parameter}}})={tex(maximum_value)},\quad f(\sqrt{{{parameter}}})={tex(minimum_value)}.",
            rf"\boxed{{\text{{minimum at }}x={tex(minimum_point)}\text{{ with value }}{tex(minimum_value)};\quad\text{{maximum at }}x={tex(maximum_point)}\text{{ with value }}{tex(maximum_value)}}}.",
        ),
    )


def global_closed_quadratic(a: int, b: int, c: int) -> Built:
    center = a
    left, right = center - 1, center + 2
    function = (X - center) ** 2
    answer = OrderedAnswer(
        (FormulaAnswer(0), FormulaAnswer(4)),
        ("Least value", "Greatest value"),
    )
    return Built(
        r"\("
        + rf"\text{{Find the least and greatest values of }}f(x)={tex(function)}"
        + rf"\text{{ on the closed interval }}[{left},{right}].\)",
        answer,
        (
            Step(
                "method",
                r"\text{The interval is closed, so extrema occur at endpoints or interior critical points.}",
            ),
            Step("critical_values", rf"f'(x)=2(x-{center});\quad f'(x)=0\iff x={center}."),
            Step(
                "domain",
                rf"{left}<{center}<{right};\text{{ the critical point is inside the interval and both endpoints are included.}}",
            ),
            Step("candidates", rf"f({left})=1,\quad f({center})=0,\quad f({right})=4."),
            Step(
                "classification",
                r"\text{Comparing the three values gives least value }0\text{ and greatest value }4.",
            ),
            Step("result", r"\boxed{\text{least value }0,\quad\text{greatest value }4}."),
        ),
    )


def global_closed_cubic(a: int, b: int, c: int) -> Built:
    radius = a + 1
    function = X**3 - 3 * radius * X
    left, right = -2 * radius, 2 * radius
    left_value = function.subs(X, left)
    right_value = function.subs(X, right)
    low, high = (
        min(left_value, -2 * radius ** sp.Rational(3, 2)),
        max(right_value, 2 * radius ** sp.Rational(3, 2)),
    )
    answer = OrderedAnswer(
        (FormulaAnswer(low), FormulaAnswer(high)),
        ("Least value", "Greatest value"),
    )
    return Built(
        r"\("
        + rf"\text{{Find the least and greatest values of }}f(x)={tex(function)}"
        + rf"\text{{ on the closed interval }}[{left},{right}].\)",
        answer,
        (
            Step(
                "method",
                r"\text{On a closed interval, compare endpoint values and values at interior critical points.}",
            ),
            Step(
                "critical_values",
                rf"f'(x)=3(x^2-{radius});\quad f'(x)=0\iff x=\pm\sqrt{{{radius}}}.",
            ),
            Step(
                "domain",
                rf"{left}<-\sqrt{{{radius}}}<\sqrt{{{radius}}}<{right};\text{{ both endpoints and both critical points belong to the interval.}}",
            ),
            Step(
                "candidates",
                rf"f({left})={tex(left_value)},\quad f(-\sqrt{{{radius}}})={tex(2 * radius ** sp.Rational(3, 2))},\quad f(\sqrt{{{radius}}})={tex(-2 * radius ** sp.Rational(3, 2))},\quad f({right})={tex(right_value)}.",
            ),
            Step(
                "classification",
                rf"\text{{Comparing these four candidate values gives least }}{tex(low)}\text{{ and greatest }}{tex(high)}.",
            ),
            Step(
                "result",
                rf"\boxed{{\text{{least value }}{tex(low)},\quad\text{{greatest value }}{tex(high)}}}.",
            ),
        ),
    )


def convex_cubic_detailed(a: int, b: int, c: int) -> Built:
    function = X**3 + a * X
    second = 6 * X
    answer = OrderedAnswer(
        (
            RealSetAnswer(sp.Interval.open(0, sp.oo)),
            RealSetAnswer(sp.Interval.open(-sp.oo, 0)),
            RealSetAnswer(sp.FiniteSet(0)),
        ),
        ("Convex on", "Concave on", "Inflection points"),
    )
    return _ordered(
        rf"\text{{Find the convexity intervals and inflection abscissas of }}f(x)={tex(function)}\text{{ on }}\mathbb{{R}}.",
        answer,
        (
            r"\text{Differentiate twice; the sign of }f''\text{ determines convexity and concavity.}",
            rf"f'(x)={tex(sp.diff(function, X))},\quad f''(x)={tex(second)}.",
            r"f''(x)=0\iff x=0.",
            r"f''(x)<0\text{ for }x<0,\quad f''(x)>0\text{ for }x>0.",
            r"\text{The sign changes at the domain point }x=0,\text{ so it is an inflection abscissa.}",
            r"\boxed{\text{convex on }(0,\infty),\quad\text{concave on }(-\infty,0),\quad\text{inflection abscissa }0}.",
        ),
    )


def convex_rational_poles(a: int, b: int, c: int) -> Built:
    radius = a
    convex = sp.Union(sp.Interval.open(-radius, 0), sp.Interval.open(radius, sp.oo))
    concave = sp.Union(sp.Interval.open(-sp.oo, -radius), sp.Interval.open(0, radius))
    answer = OrderedAnswer(
        (RealSetAnswer(convex), RealSetAnswer(concave), RealSetAnswer(sp.FiniteSet(0))),
        ("Convex on", "Concave on", "Inflection points"),
    )
    return _ordered(
        rf"\text{{Find convexity intervals and inflection abscissas for }}f(x)=\frac{{x}}{{x^2-{radius**2}}};\text{{ account for its poles.}}",
        answer,
        (
            rf"D_f=\mathbb{{R}}\setminus\{{-{radius},{radius}\}};\text{{ these points are not in the domain.}}",
            rf"f'(x)=-\frac{{x^2+{radius**2}}}{{(x^2-{radius**2})^2}},\quad f''(x)=\frac{{2x(x^2+{3 * radius**2})}}{{(x^2-{radius**2})^3}}.",
            rf"f''(x)=0\iff x=0;\quad x=\pm{radius}\text{{ are poles, not candidates for inflection points.}}",
            rf"f''<0\text{{ on }}(-\infty,-{radius})\cup(0,{radius}),\quad f''>0\text{{ on }}(-{radius},0)\cup({radius},\infty).",
            r"\text{The second derivative changes sign at }0\text{, which belongs to the domain; hence }0\text{ is an inflection abscissa.}",
            rf"\boxed{{\text{{convex: }}{tex(convex)},\quad\text{{concave: }}{tex(concave)},\quad\text{{inflection abscissa: }}0}}.",
        ),
    )


def circle_area_rate(a: int, b: int, c: int) -> Built:
    radius_rate = sp.Rational(b, c)
    answer = 2 * sp.pi * a * radius_rate
    return _built(
        rf"\text{{A circle's radius is }}{a}\text{{ cm and is increasing at }}"
        rf"{tex(radius_rate)}\text{{ cm/s. Find the instantaneous rate of change of its area.}}",
        answer,
        (
            r"A=\pi r^2\text{ relates the area }A\text{ and radius }r.",
            rf"r={a}\text{{ cm}},\qquad \frac{{dr}}{{dt}}={tex(radius_rate)}\text{{ cm/s}}.",
            r"\frac{dA}{dt}=\frac{d}{dt}(\pi r^2).",
            r"\frac{dA}{dt}=2\pi r\frac{dr}{dt}\quad\text{by the chain rule}.",
            rf"\frac{{dA}}{{dt}}=2\pi({a})\left({tex(radius_rate)}\right)={tex(answer)}.",
            rf"\boxed{{\frac{{dA}}{{dt}}={tex(answer)}\text{{ cm}}^2/\text{{s}}}}.",
        ),
    )


def ladder_rate(a: int, b: int, c: int) -> Built:
    x, y = 3 * a, 4 * a
    foot_rate = sp.Rational(b, c)
    wall_rate = -sp.Rational(3, 4) * foot_rate
    return _built(
        rf"\text{{A }}{5 * a}\text{{ m ladder rests against a vertical wall. Its foot is }}"
        rf"{x}\text{{ m from the wall and moves away at }}{tex(foot_rate)}\text{{ m/s. Find how fast the top moves.}}",
        wall_rate,
        (
            r"x^2+y^2=L^2\text{, where }x\text{ is the foot's distance from the wall and }y\text{ is the top's height.}",
            rf"x={x}\text{{ m}},\quad y=\sqrt{{({5 * a})^2-({x})^2}}={y}\text{{ m}},\quad \frac{{dx}}{{dt}}={tex(foot_rate)}\text{{ m/s}}.",
            r"\frac{d}{dt}(x^2+y^2)=\frac{d}{dt}(L^2).",
            r"2x\frac{dx}{dt}+2y\frac{dy}{dt}=0\quad\Longrightarrow\quad\frac{dy}{dt}=-\frac{x}{y}\frac{dx}{dt}.",
            rf"\frac{{dy}}{{dt}}=-\frac{{{x}}}{{{y}}}\left({tex(foot_rate)}\right)={tex(wall_rate)}.",
            rf"\boxed{{\frac{{dy}}{{dt}}={tex(wall_rate)}\text{{ m/s}}}};\text{{ the negative sign means the top moves down.}}",
        ),
    )


def sphere_volume_rate(a: int, b: int, c: int) -> Built:
    radius_rate = sp.Rational(b, c)
    answer = 4 * sp.pi * a**2 * radius_rate
    return _built(
        rf"\text{{A sphere has radius }}{a}\text{{ cm, increasing at }}{tex(radius_rate)}"
        r"\text{ cm/s. Find the instantaneous rate of change of its volume.}",
        answer,
        (
            r"V=\frac43\pi r^3\text{ relates the volume }V\text{ and radius }r.",
            rf"r={a}\text{{ cm}},\qquad\frac{{dr}}{{dt}}={tex(radius_rate)}\text{{ cm/s}}.",
            r"\frac{dV}{dt}=\frac{d}{dt}\left(\frac43\pi r^3\right).",
            r"\frac{dV}{dt}=4\pi r^2\frac{dr}{dt}\quad\text{by the chain rule}.",
            rf"\frac{{dV}}{{dt}}=4\pi({a})^2\left({tex(radius_rate)}\right)={tex(answer)}.",
            rf"\boxed{{\frac{{dV}}{{dt}}={tex(answer)}\text{{ cm}}^3/\text{{s}}}}.",
        ),
    )


def optimize_parabola_rectangle(a: int, b: int, c: int) -> Built:
    k = c + 1
    half_width = sp.sqrt(sp.Rational(k * k, 3))
    width = 2 * half_width
    height = sp.simplify(a * (k * k - half_width**2))
    area = 2 * a * X * (k * k - X**2)
    maximum = sp.simplify(area.subs(X, half_width))
    answer = OrderedAnswer(
        (FormulaAnswer(width), FormulaAnswer(height)),
        ("Width", "Height"),
    )
    return Built(
        r"\("
        + rf"\text{{A rectangle has its base on the }}x\text{{-axis and its top corners on }}y={tex(a * (k * k - X**2))}."
        + r"\text{ Find the width and height of greatest area.}\)",
        answer,
        (
            Step("method", r"\text{Use symmetry: let }x\text{ be half the width.}"),
            Step(
                "domain",
                rf"0\le x\le {k},\qquad \text{{width }}w=2x,\quad \text{{height }}h={a}({k * k}-x^2).",
            ),
            Step("objective", rf"A(x)=wh=2({a})x({k * k}-x^2)={tex(area)}."),
            Step("derivative", rf"A'(x)={tex(sp.diff(area, X))}=0\iff x=\pm{tex(half_width)}."),
            Step(
                "candidates",
                rf"\text{{The feasible critical point is }}x={tex(half_width)};\quad A(0)=A({k})=0,\quad A({tex(half_width)})={tex(maximum)}.",
            ),
            Step("result", rf"\boxed{{w={tex(width)},\qquad h={tex(height)}}}."),
        ),
    )


def optimize_semicircle_rectangle(a: int, b: int, c: int) -> Built:
    radius = a + 1
    half_width = radius / sp.sqrt(2)
    width = 2 * half_width
    height = sp.simplify(sp.sqrt(radius**2 - half_width**2))
    area = 2 * X * sp.sqrt(radius**2 - X**2)
    maximum = sp.simplify(area.subs(X, half_width))
    answer = OrderedAnswer(
        (FormulaAnswer(width), FormulaAnswer(height)),
        ("Width", "Height"),
    )
    return Built(
        r"\("
        + rf"\text{{Find the width and height of the largest rectangle inscribed in a half-disc of radius }}{radius}"
        + r"\text{ with one side on the diameter.}\)",
        answer,
        (
            Step(
                "method", r"\text{Let }x\text{ be the half-width; the semicircle gives the height.}"
            ),
            Step("domain", rf"0\le x\le {radius},\qquad h=\sqrt{{{radius**2}-x^2}},\quad w=2x."),
            Step("objective", rf"A(x)=2x\sqrt{{{radius**2}-x^2}}."),
            Step(
                "derivative",
                rf"A'(x)=\frac{{2({radius**2}-2x^2)}}{{\sqrt{{{radius**2}-x^2}}}}=0\iff x=\frac{{{radius}}}{{\sqrt2}}.",
            ),
            Step(
                "candidates",
                rf"\text{{At the endpoints the area is }}0;\quad A\left(\frac{{{radius}}}{{\sqrt2}}\right)={tex(maximum)}\text{{, so this interior point is the maximum.}}",
            ),
            Step("result", rf"\boxed{{w={tex(width)},\qquad h={tex(height)}}}."),
        ),
    )


def optimize_circle_rectangle(a: int, b: int, c: int) -> Built:
    radius = a + 1
    side = radius * sp.sqrt(2)
    area = 2 * radius**2
    answer = OrderedAnswer(
        (FormulaAnswer(side), FormulaAnswer(side)),
        ("Width", "Height"),
    )
    return Built(
        r"\("
        + rf"\text{{A rectangle is inscribed in a disc of radius }}{radius}\text{{. Find its dimensions when its area is greatest.}}"
        + r"\)",
        answer,
        (
            Step("method", r"\text{Let the rectangle's positive side lengths be }x\text{ and }y."),
            Step(
                "domain",
                rf"x>0,\quad y>0,\quad x^2+y^2\le {4 * radius**2};\text{{ equality holds at a largest rectangle.}}",
            ),
            Step("objective", r"A=xy."),
            Step(
                "calculation",
                rf"(x-y)^2\ge0\quad\Longrightarrow\quad 2xy\le x^2+y^2\le {4 * radius**2}.",
            ),
            Step(
                "candidates",
                rf"A\le {area}\text{{, with equality only if }}x=y\text{{ and }}x^2+y^2={4 * radius**2}.",
            ),
            Step("result", rf"\boxed{{x=y={tex(side)}}}."),
        ),
    )


def optimize_wall_rectangle(a: int, b: int, c: int) -> Built:
    fence = a + 1
    width = sp.Rational(fence, 4)
    length = sp.Rational(fence, 2)
    area = sp.Rational(fence**2, 8)
    objective = X * (fence - 2 * X)
    answer = OrderedAnswer(
        (FormulaAnswer(width), FormulaAnswer(length)),
        ("Width", "Height"),
    )
    return Built(
        r"\("
        + rf"\text{{A rectangular enclosure uses }}{fence}\text{{ m of fencing for three sides; a straight wall forms the fourth side. Find the dimensions giving greatest area.}}"
        + r"\)",
        answer,
        (
            Step(
                "method",
                r"\text{Let }x\text{ be each fenced side perpendicular to the wall and }y\text{ the side parallel to it.}",
            ),
            Step("domain", rf"2x+y={fence},\quad y={fence}-2x,\quad 0\le x\le\frac{{{fence}}}2."),
            Step("objective", rf"A(x)=xy=x({fence}-2x)={tex(objective)}."),
            Step(
                "derivative",
                rf"A'(x)={tex(sp.diff(objective, X))}=0\iff x=\frac{{{fence}}}4;\quad A''(x)=-4<0.",
            ),
            Step(
                "candidates",
                rf"A(0)=A\left(\frac{{{fence}}}2\right)=0,\quad A\left(\frac{{{fence}}}4\right)={tex(area)}; \text{{the interior critical value exceeds both endpoint values.}}",
            ),
            Step(
                "result",
                rf"\boxed{{x=\frac{{{fence}}}4\text{{ m}},\quad y=\frac{{{fence}}}2\text{{ m}}}}.",
            ),
        ),
    )


def lhopital_log_exponential_growth(a: int, b: int, c: int) -> Built:
    base = a + 1
    expected = sp.log(base) / c
    return Built(
        r"\("
        + rf"\text{{Evaluate }}\lim_{{x\to\infty}}\frac{{\ln(({base})^x+{b})}}{{{c}x}}."
        + r"\)",
        LimitAnswer(expected),
        (
            Step(
                "method",
                r"\text{For }x\to\infty,\text{ the numerator and denominator both tend to }+\infty.",
            ),
            Step(
                "form",
                rf"{base}>1,\quad ({base})^x+{b}\to\infty,\quad {c}x\to\infty;\text{{ this is an }}\infty/\infty\text{{ form.}}",
            ),
            Step(
                "lhopital",
                rf"\lim_{{x\to\infty}}\frac{{\ln(({base})^x+{b})}}{{{c}x}}=\lim_{{x\to\infty}}\frac{{({base})^x\ln({base})}}{{{c}(({base})^x+{b})}}.",
            ),
            Step(
                "simplify",
                rf"\frac{{({base})^x}}{{({base})^x+{b}}}=\frac1{{1+{b}/({base})^x}}\longrightarrow1.",
            ),
            Step(
                "result",
                rf"\lim_{{x\to\infty}}\frac{{({base})^x\ln({base})}}{{{c}(({base})^x+{b})}}=\frac{{\ln({base})}}{{{c}}}.",
            ),
            Step(
                "result",
                rf"\boxed{{\lim_{{x\to\infty}}\frac{{\ln(({base})^x+{b})}}{{{c}x}}={tex(expected)}}}.",
            ),
        ),
    )


def lhopital_exponential_cosh_twice(a: int, b: int, c: int) -> Built:
    expected = sp.Rational(a * a, b)
    return Built(
        r"\("
        + rf"\text{{Evaluate }}\lim_{{x\to0}}\frac{{e^{{{a}x}}+e^{{-{a}x}}-2}}{{{b}x^2}}."
        + r"\)",
        LimitAnswer(expected),
        (
            Step(
                "method",
                r"\text{Substitution gives }0/0,\text{ so check the hypotheses before applying L'Hôpital's rule.}",
            ),
            Step(
                "form",
                rf"e^0+e^0-2=0,\quad {b}\cdot0^2=0;\text{{ numerator and denominator are differentiable near }}0.",
            ),
            Step(
                "lhopital",
                rf"\lim_{{x\to0}}\frac{{{a}(e^{{{a}x}}-e^{{-{a}x}})}}{{2{b}x}};\quad\text{{ this is still }}0/0.",
            ),
            Step(
                "derivative",
                rf"\lim_{{x\to0}}\frac{{{a**2}(e^{{{a}x}}+e^{{-{a}x}})}}{{2{b}}}\quad\text{{ after the second application.}}",
            ),
            Step("simplify", rf"\frac{{{a**2}(1+1)}}{{2{b}}}=\frac{{{a**2}}}{{{b}}}."),
            Step(
                "result",
                rf"\boxed{{\lim_{{x\to0}}\frac{{e^{{{a}x}}+e^{{-{a}x}}-2}}{{{b}x^2}}={tex(expected)}}}.",
            ),
        ),
    )


def lhopital_variable_power(a: int, b: int, c: int) -> Built:
    expected = sp.exp(-sp.Rational(2 * b, a) / sp.pi)
    base = rf"\frac{{2}}{{\pi}}\arctan({a}x)"
    return Built(
        r"\(" + rf"\text{{Evaluate }}\lim_{{x\to\infty}}\left({base}\right)^{{{b}x}}." + r"\)",
        LimitAnswer(expected),
        (
            Step(
                "method",
                rf"\text{{For }}x>0,\ {base}>0\text{{ and }}{base}\to1;\text{{ the exponent }}{b}x\to\infty\text{{, so take logarithms.}}",
            ),
            Step(
                "form",
                rf"\ln y={b}x\ln({base})={b}\frac{{\ln({base})}}{{1/x}};\quad\text{{ numerator and denominator tend to }}0.",
            ),
            Step(
                "lhopital",
                rf"\lim_{{x\to\infty}}\frac{{{b}\ln({base})}}{{1/x}}=\lim_{{x\to\infty}}\frac{{{b}\,{a}/((1+{a * a}x^2)\arctan({a}x))}}{{-1/x^2}}.",
            ),
            Step(
                "simplify",
                rf"-\frac{{{a * b}x^2}}{{(1+{a * a}x^2)\arctan({a}x)}}\longrightarrow-\frac{{2{b}}}{{{a}\pi}}.",
            ),
            Step(
                "result",
                rf"\lim_{{x\to\infty}}\ln y=-\frac{{2{b}}}{{{a}\pi}}\quad\Longrightarrow\quad\lim_{{x\to\infty}}y=e^{{-2{b}/({a}\pi)}}.",
            ),
            Step(
                "result",
                rf"\boxed{{\lim_{{x\to\infty}}\left({base}\right)^{{{b}x}}={tex(expected)}}}.",
            ),
        ),
    )
