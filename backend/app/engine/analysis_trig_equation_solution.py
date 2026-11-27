"""Private steps and staged function graphs for Basic trigonometric equations."""

from __future__ import annotations

import math
from typing import Any, cast

import sympy as sp

from app.engine import practice as engine
from app.engine.answers.computational import PeriodicSetAnswer
from app.engine.codes import parse_code
from app.engine.generators._elementary_common import ElementaryParams
from app.engine.generators._elementary_trigonometry import PeriodicUnionAnswer
from app.engine.generators.analysis_trig_equation_levels import (
    ADVANCED_VERSION,
    MIDDLE_VERSION,
    VERSION,
    TrigEquationParams,
    equation_data,
)
from app.visuals.plot2d import validate_plot


def _pi_label(value: sp.Expr) -> str:
    ratio = sp.simplify(value / sp.pi)
    if ratio == 0:
        return "0"
    if not ratio.is_Rational:
        return str(value)
    numerator, denominator = int(ratio.p), int(ratio.q)
    sign = "−" if numerator < 0 else ""
    magnitude = abs(numerator)
    top = "π" if magnitude == 1 else f"{magnitude}π"
    return sign + top if denominator == 1 else f"{sign}{top}/{denominator}"


def _record_params(record: dict[str, object]) -> TrigEquationParams | None:
    if record.get("generator_version") != VERSION:
        return None
    raw_code = record.get("code")
    if set(record) != {"generator_version", "code"} or not isinstance(raw_code, str):
        raise ValueError("Invalid trigonometric-equation problem record")
    registry = engine._registry()
    code = parse_code(raw_code, registry)
    generator = registry.get_code(code.prefix, code.version)
    if generator.version != VERSION:
        raise ValueError("Trigonometric-equation version differs from its code")
    params = generator.draw(code.seed)
    if not isinstance(params, TrigEquationParams):
        raise ValueError("Trigonometric-equation code resolved to unexpected parameters")
    return params


def _elementary_context(
    record: dict[str, object], version: str
) -> tuple[Any, ElementaryParams, Any] | None:
    if record.get("generator_version") != version:
        return None
    raw_code = record.get("code")
    if set(record) != {"generator_version", "code"} or not isinstance(raw_code, str):
        raise ValueError("Invalid trigonometric-equation problem record")
    registry = engine._registry()
    code = parse_code(raw_code, registry)
    generator = registry.get_code(code.prefix, code.version)
    if generator.version != version:
        raise ValueError("Trigonometric-equation version differs from its code")
    params = generator.draw(code.seed)
    if not isinstance(params, ElementaryParams):
        raise ValueError("Trigonometric-equation code resolved to unexpected parameters")
    return generator, params, generator.build(params)


def _curve_plot(
    name: str,
    target: sp.Expr,
    x_start: float,
    x_end: float,
    evaluate: Any,
    *,
    x_label: str,
    target_label: str,
    points: tuple[tuple[sp.Expr, str], ...] = (),
) -> dict[str, Any]:
    count = 81
    xs = [x_start + (x_end - x_start) * index / (count - 1) for index in range(count)]
    curve = [[x, evaluate(x)] for x in xs]
    level = float(target)
    graph = {
        "kind": "plot2d",
        "version": 1,
        "title": "Trigonometric equation over one period",
        "description": "The graph shows the function and the target level.",
        "x": [x_start, x_end],
        "y": [-1.25, 1.25],
        "xLabel": x_label,
        "yLabel": "y",
        "paths": [
            {"label": f"Given {name} function", "points": curve, "tone": "given"},
            {
                "label": target_label,
                "points": [[x_start, level], [x_end, level]],
                "tone": "given-secondary",
            },
        ],
        "points": [
            {
                "label": label,
                "x": float(x),
                "y": level,
                "tone": "active",
                "labelOffset": [0, offset],
            }
            for index, (x, label) in enumerate(points)
            for offset in ((-22 if index % 2 == 0 else 22),)
        ],
    }
    return validate_plot(graph)


def _comparison_plot(
    first_label: str,
    first: Any,
    second_label: str,
    second: Any,
    x_end: float,
    *,
    roots: tuple[tuple[sp.Expr, float], ...] = (),
    y_bounds: tuple[float, float] = (-1.25, 1.25),
    title: str,
    description: str,
) -> dict[str, Any]:
    count = 96
    xs = [x_end * index / (count - 1) for index in range(count)]
    graph = {
        "kind": "plot2d",
        "version": 1,
        "title": title,
        "description": description,
        "x": [0.0, x_end],
        "y": list(y_bounds),
        "xLabel": "x/pi",
        "yLabel": "y",
        "paths": [
            {
                "label": first_label,
                "points": [[round(x, 6), round(float(first(x * math.pi)), 6)] for x in xs],
                "tone": "given",
            },
            {
                "label": second_label,
                "points": [[round(x, 6), round(float(second(x * math.pi)), 6)] for x in xs],
                "tone": "given-secondary",
            },
        ],
        "points": [
            {
                "label": f"x{index + 1}" if len(roots) > 8 else f"x/pi = {sp.sstr(root / sp.pi)}",
                "x": round(float(root / sp.pi), 6),
                "y": round(ordinate, 6),
                "tone": "active",
                "labelOffset": [(-8 if index % 2 else 8), (-22 if index % 2 else 22)],
            }
            for index, (root, ordinate) in enumerate(roots)
        ],
    }
    return validate_plot(graph)


def _elementary_plot(
    version: str,
    params: ElementaryParams,
    answer: Any,
    *,
    include_roots: bool,
) -> dict[str, Any]:
    phase = sp.Rational(params.a, 6) * sp.pi
    coefficient = params.b
    if version == MIDDLE_VERSION:
        middle_answer = cast(PeriodicSetAnswer, answer)
        period = middle_answer.period
        roots = (
            tuple((root, 0.0) for root in sorted(middle_answer.base, key=sp.default_sort_key))
            if include_roots
            else ()
        )

        def sum_sines(x: float) -> float:
            u = coefficient * x + float(phase)
            return math.sin(u) + math.sin(2 * u)

        return _comparison_plot(
            "sin u + sin 2u",
            sum_sines,
            "y = 0",
            lambda _: 0.0,
            float(period / sp.pi),
            roots=roots,
            y_bounds=(-2.25, 2.25),
            title="Trigonometric equation over one period",
            description="The given sum meets the zero level at each marked base solution.",
        )

    task = engine._registry().get(ADVANCED_VERSION).build(params)
    common_period = 4 * sp.pi / coefficient
    roots_set: set[sp.Expr] = set()
    if include_roots:
        advanced_answer = cast(PeriodicUnionAnswer, task.answer)
        for component in advanced_answer.components:
            branch = cast(PeriodicSetAnswer, component)
            repeats = int(sp.simplify(common_period / branch.period))
            for base in branch.base:
                for index in range(repeats):
                    roots_set.add(sp.simplify(sp.Mod(base + index * branch.period, common_period)))
    roots = tuple(
        (
            root,
            math.cos(float(4 * (coefficient * root + phase))),
        )
        for root in sorted(roots_set, key=sp.default_sort_key)
    )

    def cosine_fast(x: float) -> float:
        u = coefficient * x + float(phase)
        return math.cos(4 * u)

    def sine_slow(x: float) -> float:
        u = coefficient * x + float(phase)
        return math.sin(u / 2)

    return _comparison_plot(
        "cos 4u",
        cosine_fast,
        "sin u/2",
        sine_slow,
        float(common_period / sp.pi),
        roots=roots,
        title="Two trigonometric functions over one common period",
        description="The curves meet at the marked solutions in the displayed common period.",
    )


def prompt_visual(record: dict[str, object]) -> dict[str, Any] | None:
    """Public prompt graph contains only the given curve and target line."""
    params = _record_params(record)
    if params is None:
        for version in (MIDDLE_VERSION, ADVANCED_VERSION):
            context = _elementary_context(record, version)
            if context is not None:
                _, elementary_params, task = context
                return _elementary_plot(
                    version, elementary_params, task.answer, include_roots=False
                )
        return None
    name, target, phase, _, _, period, _ = equation_data(params)
    evaluate = math.sin if name == "sin" else math.cos
    return _curve_plot(
        name,
        target,
        0.0,
        float(2 / params.b),
        lambda x: evaluate(params.b * math.pi * x + float(phase)),
        x_label="x/pi",
        target_label="Target level",
    )


def explain(params: TrigEquationParams) -> list[dict[str, object]]:
    name, target, phase, alpha, partner, period, base = equation_data(params)
    function_latex = rf"\{name}"
    is_sine = name == "sin"
    arc_name = "arcsine" if is_sine else "arccosine"
    coefficient = "" if params.b == 1 else str(params.b)
    argument = rf"{coefficient}x+{sp.latex(phase)}"
    plain_argument = (coefficient + "x" if coefficient else "x") + " + " + _pi_label(phase)
    u_partner = sp.simplify(sp.Mod(partner, 2 * sp.pi))
    unit_roots = (
        (
            sp.simplify(sp.Mod(alpha, 2 * sp.pi)) / sp.pi,
            "u/pi = " + str(sp.simplify(sp.Mod(alpha, 2 * sp.pi) / sp.pi)),
        ),
        (u_partner / sp.pi, "u/pi = " + str(sp.simplify(u_partner / sp.pi))),
    )
    unit_graph = _curve_plot(
        name,
        target,
        0.0,
        2.0,
        lambda x: (math.sin if is_sine else math.cos)(math.pi * x),
        x_label="u/pi",
        target_label="Target level",
        points=unit_roots,
    )
    x_roots = tuple(
        (sp.simplify(value / sp.pi), "x/pi = " + str(sp.simplify(value / sp.pi)))
        for value in sorted(base, key=sp.default_sort_key)
    )
    x_graph = _curve_plot(
        name,
        target,
        0.0,
        float(2 / params.b),
        lambda x: (math.sin if is_sine else math.cos)(params.b * math.pi * x + float(phase)),
        x_label="x/pi",
        target_label="Target level",
        points=x_roots,
    )
    first_partner = r"\pi-\alpha" if is_sine else r"-\alpha"
    principal_range = r"\alpha\in[-\pi/2,\pi/2]" if is_sine else r"\alpha\in[0,\pi]"
    symmetry = (
        r"\sin u=s\Rightarrow u=\alpha\text{ or }\pi-\alpha\pmod{2\pi}"
        if is_sine
        else r"\cos u=s\Rightarrow u=\alpha\text{ or }-\alpha\pmod{2\pi}"
    )
    branch_formula = rf"u=\alpha+2\pi k\quad\text{{or}}\quad u={first_partner}+2\pi k"
    first_numerator = rf"\alpha-({sp.latex(phase)})"
    second_numerator = rf"({sp.latex(partner)})-({sp.latex(phase)})"
    first_base = first_numerator if params.b == 1 else rf"\frac{{{first_numerator}}}{{{params.b}}}"
    second_base = (
        second_numerator if params.b == 1 else rf"\frac{{{second_numerator}}}{{{params.b}}}"
    )
    if params.b == 1:
        x_formula = (
            rf"x={first_numerator}+2\pi k\quad\text{{or}}\quad "
            rf"x={second_numerator}+2\pi k"
        )
        period_formula = r"T=2\pi"
    else:
        x_formula = (
            rf"x=\frac{{{first_numerator}+2\pi k}}{{{params.b}}}\quad\text{{or}}\quad "
            rf"x=\frac{{{second_numerator}+2\pi k}}{{{params.b}}}"
        )
        period_formula = rf"T=\frac{{2\pi}}{{{params.b}}}"
    base_latex = sp.latex(base)
    inverse_name = r"\arcsin" if is_sine else r"\arccos"
    target_label = {
        sp.Rational(1, 2): "1/2",
        sp.Rational(-1, 2): "−1/2",
        sp.sqrt(2) / 2: "√2/2",
        -sp.sqrt(2) / 2: "−√2/2",
        sp.sqrt(3) / 2: "√3/2",
        -sp.sqrt(3) / 2: "−√3/2",
    }[target]
    return [
        {
            "say": (
                f"Set u = {coefficient}x + {_pi_label(phase)}. "
                f"The equation is now {name}(u) = {target_label}."
            ),
            "latex": rf"u={argument},\quad {function_latex}(u)={sp.latex(target)}",
        },
        {
            "say": (
                f"Use the principal {arc_name} value, then the second intersection in one period."
            ),
            "latex": (
                rf"\alpha={inverse_name}({sp.latex(target)})={sp.latex(alpha)},\quad "
                rf"u\equiv\alpha\text{{ or }}{sp.latex(u_partner)}\pmod{{2\pi}}"
            ),
            "rules": [
                {
                    "title": "Principal value and symmetry",
                    "latex": rf"{principal_range},\quad {symmetry}",
                    "explanation": (
                        f"The principal {arc_name} value is {_pi_label(alpha)}. "
                        "The graph meets the target level twice in one 2π period. "
                        "Symmetry gives the second angle."
                    ),
                }
            ],
            "visual": unit_graph,
        },
        {
            "say": "Write both branches with the period of sine and cosine.",
            "latex": branch_formula + r",\quad k\in\mathbb{Z}",
        },
        {
            "say": (
                f"Return to x by solving u = {plain_argument}. "
                f"The period in x is {_pi_label(period)}."
            ),
            "latex": x_formula + rf",\quad {period_formula}",
        },
        {
            "say": (
                "Reduce both representatives modulo T into the half-open cell [0,T). "
                "The graph now marks the two base solutions."
            ),
            "latex": (
                rf"B=\left\{{({first_base})\bmod T, ({second_base})\bmod T\right\}}="
                rf"{base_latex}"
            ),
            "visual": x_graph,
        },
        {
            "say": "The complete solution repeats these two base points every T.",
            "latex": (
                rf"T={sp.latex(period)},\quad B={base_latex},\quad "
                r"x\in B+Tk,\ k\in\mathbb{Z}"
            ),
        },
    ]


def _explain_elementary(
    version: str, params: ElementaryParams, task: Any
) -> list[dict[str, object]]:
    phase = sp.Rational(params.a, 6) * sp.pi
    x = sp.Symbol("x", real=True)
    argument = sp.latex(params.b * x + phase)
    answer = task.answer

    if version == MIDDLE_VERSION:
        period = answer.period
        graph = _elementary_plot(version, params, answer, include_roots=True)
        roots_u = sp.FiniteSet(0, 2 * sp.pi / 3, sp.pi, 4 * sp.pi / 3)
        return [
            {
                "say": (
                    "Set u equal to the angle in the equation. The task becomes "
                    "a sum of two sine terms."
                ),
                "latex": rf"u={argument},\quad \sin u+\sin(2u)=0",
            },
            {
                "say": "Use the double-angle identity, then factor out sin u.",
                "latex": r"\sin u+\sin(2u)=\sin u(1+2\cos u)=0",
                "rules": [
                    {
                        "title": "Double-angle identity",
                        "latex": r"\sin(2u)=2\sin u\cos u",
                        "explanation": "Replace sin(2u), then collect the common factor sin u.",
                    }
                ],
            },
            {
                "say": "Set each factor to zero and list the four angles in one 2π period.",
                "latex": (
                    r"\sin u=0\ \text{or}\ \cos u=-\frac12"
                    rf"\quad\Longrightarrow\quad u\in{sp.latex(roots_u)}+2\pi\mathbb{{Z}}"
                ),
                "rules": [
                    {
                        "title": "Zero-product property and unit-circle values",
                        "latex": (
                            r"ab=0\Rightarrow a=0\text{ or }b=0;\quad "
                            r"\cos u=-\frac12\Rightarrow "
                            r"u=\frac{2\pi}{3},\frac{4\pi}{3}\pmod{2\pi}"
                        ),
                        "explanation": (
                            "The factor sin u gives 0 and π. The cosine factor gives 2π/3 and 4π/3."
                        ),
                    }
                ],
            },
            {
                "say": (
                    "Return to x and reduce the four representatives into the "
                    "half-open period cell."
                ),
                "latex": (
                    rf"T={sp.latex(period)},\quad B={sp.latex(answer.base)}"
                    r"\subset[0,T)"
                ),
                "visual": graph,
            },
            {
                "say": "The full solution repeats this base set every period T.",
                "latex": answer.latex(),
            },
        ]

    answer = cast(PeriodicUnionAnswer, answer)
    first_period = sp.simplify(4 * sp.pi / (9 * params.b))
    second_period = sp.simplify(4 * sp.pi / (7 * params.b))
    first_base = sp.simplify(sp.Mod((sp.pi / 9 - phase) / params.b, first_period))
    second_base = sp.simplify(sp.Mod((-sp.pi / 7 - phase) / params.b, second_period))
    common_period = sp.simplify(4 * sp.pi / params.b)
    graph = _elementary_plot(version, params, answer, include_roots=True)
    return [
        {
            "say": "Set u to the shared angle and rewrite sine as a cosine.",
            "latex": (
                rf"u={argument},\quad \cos(4u)=\sin(u/2)="
                rf"\cos\left(\frac{{\pi}}{{2}}-\frac{{u}}{{2}}\right)"
            ),
            "rules": [
                {
                    "title": "Cofunction identity",
                    "latex": r"\sin v=\cos\left(\frac\pi2-v\right)",
                    "explanation": (
                        "This puts both sides in cosine form so the equal-angle "
                        "cases can be solved."
                    ),
                }
            ],
        },
        {
            "say": "Equal cosine values give two congruence branches.",
            "latex": (
                r"A=4u,\ B=\frac\pi2-\frac u2;\quad \cos A=\cos B"
                r"\Rightarrow A=B+2\pi k\ \text{or}\ A=-B+2\pi k"
            ),
            "rules": [
                {
                    "title": "Cosine equality",
                    "latex": r"\cos A=\cos B\iff A=B+2\pi k\ \text{or}\ A=-B+2\pi k",
                    "explanation": (
                        "Cosine is even and has period 2π, so each target value "
                        "has these two angle branches."
                    ),
                }
            ],
        },
        {
            "say": "Solve the first linear branch and return from u to x.",
            "latex": (
                r"4u=\frac\pi2-\frac u2+2\pi k"
                r"\Rightarrow u=\frac\pi9+\frac{4\pi}{9}k"
                rf"\Rightarrow x=\left\{{{sp.latex(first_base)}\right\}}+{sp.latex(first_period)}k"
            ),
        },
        {
            "say": (
                "Solve the second linear branch and reduce its representative "
                "in its own period cell."
            ),
            "latex": (
                r"4u=-\frac\pi2+\frac u2+2\pi k"
                r"\Rightarrow u=-\frac\pi7+\frac{4\pi}{7}k"
                rf"\Rightarrow x=\left\{{{sp.latex(second_base)}\right\}}+"
                rf"{sp.latex(second_period)}k"
            ),
        },
        {
            "say": (
                "The two branches repeat inside the common period. The graph "
                "marks their intersections."
            ),
            "latex": rf"T_{{\mathrm{{common}}}}={sp.latex(common_period)}=9T_1=7T_2",
            "visual": graph,
        },
        {
            "say": "Take the union of both complete periodic branches.",
            "latex": answer.latex(),
        },
    ]


def trig_equation_steps(record: dict[str, object]) -> list[dict[str, object]] | None:
    """Reveal the bounded derivation for this version without rebuilding its task."""
    params = _record_params(record)
    if params is not None:
        return explain(params)
    for version in (MIDDLE_VERSION, ADVANCED_VERSION):
        context = _elementary_context(record, version)
        if context is not None:
            _, elementary_params, task = context
            return _explain_elementary(version, elementary_params, task)
    return None
