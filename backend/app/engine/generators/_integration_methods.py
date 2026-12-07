"""Detailed indefinite-integration families for Analysis section 07 (#331).

Every family states its integrand, the interval on which the primitive is sought and
returns an ``AntiderivativeAnswer``. Each solution step shows one transformation; the
last steps differentiate the result back to the integrand.
"""
# Generated TeX templates remain on one source line so each rendered solution step stays intact.
# ruff: noqa: E501

import sympy as sp

from app.engine.answers.antiderivative import AntiderivativeAnswer
from app.engine.blocks.analysis_one import X
from app.engine.generators._elementary_common import Built
from app.engine.models import Step

T = sp.Symbol("t", positive=True)
S = sp.Symbol("s", positive=True)
POSITIVE = sp.Interval.open(0, sp.oo)
REALS = sp.S.Reals

# Pythagorean pairs (p, q): p^2 - q^2 is a perfect square, so the Weierstrass result is exact.
WEIERSTRASS_PAIRS = ((5, 3), (5, 4), (13, 5), (13, 12), (17, 8), (17, 15), (25, 7), (25, 24))


def tex(value: object) -> str:
    return str(sp.latex(value, inv_trig_style="full", ln_notation=True))


def k(value: int | sp.Expr) -> str:
    """A coefficient written before a factor: 1 is omitted and -1 is a bare minus."""
    value = sp.sympify(value)
    if value == 1:
        return ""
    if value == -1:
        return "-"
    return tex(value)


def signed(value: int | sp.Expr, factor: str = "") -> str:
    """``+v factor`` or ``-|v| factor``; empty for zero."""
    value = sp.sympify(value)
    if value == 0:
        return ""
    if factor:
        body = k(abs(value)) + factor
    else:
        body = tex(abs(value))
    return ("-" if value < 0 else "+") + body


def _task(
    instruction: str,
    shown: str,
    integrand: sp.Expr,
    primitive: sp.Expr,
    domain: sp.Set,
    steps: tuple[tuple[str, str], ...],
) -> Built:
    statement = (
        rf"\text{{{instruction} }}\int {shown}\,dx\text{{ for }}x\in{tex(domain)}"
        r"\text{. Include the arbitrary constant }C."
    )
    final = (
        "result",
        rf"\int {shown}\,dx={tex(primitive)}+C,\qquad x\in{tex(domain)}.",
    )
    return Built(
        r"\(" + statement + r"\)",
        AntiderivativeAnswer(integrand, primitive, domain),
        tuple(Step(key, line) for key, line in (*steps, final)),
    )


# 07.01 Table-based antiderivative.


def table_linearity_basic(a: int, b: int, c: int) -> Built:
    power = a * X**b
    integrand = power + c / X + b * sp.exp(X)
    primitive = a * X ** (b + 1) / (b + 1) + c * sp.log(X) + b * sp.exp(X)
    shown = rf"\left({tex(power)}+\frac{{{c}}}{{x}}+{k(b)}e^{{x}}\right)"
    return _task(
        "Using linearity and the table of basic integrals, find",
        shown,
        integrand,
        primitive,
        POSITIVE,
        (
            (
                "method",
                r"\int\bigl(f(x)+g(x)\bigr)\,dx=\int f(x)\,dx+\int g(x)\,dx,\qquad\int k\,f(x)\,dx=k\int f(x)\,dx.",
            ),
            (
                "rewrite",
                rf"\int {shown}\,dx={k(a)}\int x^{{{b}}}\,dx+{k(c)}\int\frac{{dx}}{{x}}+{k(b)}\int e^{{x}}\,dx.",
            ),
            (
                "integrate",
                rf"\int x^{{{b}}}\,dx=\frac{{x^{{{b + 1}}}}}{{{b + 1}}},\qquad\int\frac{{dx}}{{x}}=\ln|x|,\qquad\int e^{{x}}\,dx=e^{{x}}\qquad\text{{(each up to a constant).}}",
            ),
            (
                "integration_domain",
                r"\text{On }(0,\infty)\text{ we have }x>0\text{, so }\ln|x|=\ln x.",
            ),
            (
                "combine",
                rf"{a}\cdot\frac{{x^{{{b + 1}}}}}{{{b + 1}}}+{k(c)}\ln x+{k(b)}e^{{x}}={tex(primitive)}.",
            ),
            (
                "verify",
                rf"\frac{{d}}{{dx}}\left({tex(primitive)}\right)={tex(power)}+\frac{{{c}}}{{x}}+{k(b)}e^{{x}}.",
            ),
        ),
    )


def table_expand_root(a: int, b: int, c: int) -> Built:
    integrand = (b * sp.sqrt(X) + a) ** 2 / X
    primitive = b * b * X + 4 * a * b * sp.sqrt(X) + a * a * sp.log(X)
    shown = rf"\frac{{\left({k(b)}\sqrt{{x}}+{a}\right)^{{2}}}}{{x}}"
    expanded = rf"{k(b * b)}x+{2 * a * b}\sqrt{{x}}+{a * a}"
    return _task(
        "Simplify the integrand and use the table of basic integrals to find",
        shown,
        integrand,
        primitive,
        POSITIVE,
        (
            (
                "method",
                r"\text{Expand the numerator, divide every term by }x\text{, then integrate the powers of }x\text{ termwise.}",
            ),
            (
                "rewrite",
                rf"\left({k(b)}\sqrt{{x}}+{a}\right)^{{2}}=({k(b)}\sqrt{{x}})^{{2}}+2\cdot{a}\cdot{k(b)}\sqrt{{x}}+{a}^{{2}}={expanded}.",
            ),
            (
                "rewrite",
                rf"\frac{{{expanded}}}{{x}}={b * b}+{2 * a * b}x^{{-\frac{{1}}{{2}}}}+{a * a}x^{{-1}}.",
            ),
            (
                "integrate",
                rf"\int {b * b}\,dx={k(b * b)}x,\qquad\int {2 * a * b}x^{{-\frac{{1}}{{2}}}}\,dx={2 * a * b}\cdot\frac{{x^{{\frac{{1}}{{2}}}}}}{{\frac{{1}}{{2}}}}={4 * a * b}\sqrt{{x}},\qquad\int {a * a}x^{{-1}}\,dx={k(a * a)}\ln|x|.",
            ),
            (
                "integration_domain",
                r"\text{On }(0,\infty)\text{, }|x|=x\text{ and }\sqrt{x}\text{ is differentiable, so }\ln|x|=\ln x.",
            ),
            (
                "verify",
                rf"\frac{{d}}{{dx}}\left({tex(primitive)}\right)={b * b}+\frac{{{2 * a * b}}}{{\sqrt{{x}}}}+\frac{{{a * a}}}{{x}}=\frac{{{expanded}}}{{x}}.",
            ),
        ),
    )


def table_hidden_trigonometric(a: int, b: int, c: int) -> Built:
    numerator = a + b * sp.cos(X) ** 2 + c * sp.sin(X) ** 2
    integrand = numerator / (1 + sp.cos(2 * X))
    secant, constant = sp.Rational(a + c, 2), sp.Rational(b - c, 2)
    primitive = secant * sp.tan(X) + constant * X
    shown_numerator = rf"{a}+{k(b)}\cos^{{2}}x+{k(c)}\sin^{{2}}x"
    shown = rf"\frac{{{shown_numerator}}}{{1+\cos 2x}}"
    domain = sp.Interval.open(-sp.pi / 2, sp.pi / 2)
    collected = rf"{tex(secant)}\cdot\frac{{1}}{{\cos^{{2}}x}}{signed(constant)}"
    return _task(
        "Transform the integrand into table forms and find",
        shown,
        integrand,
        primitive,
        domain,
        (
            (
                "integration_domain",
                r"\text{On }\left(-\frac{\pi}{2},\frac{\pi}{2}\right)\text{ we have }\cos x>0\text{, so the denominator }1+\cos 2x\text{ is never }0.",
            ),
            ("identity", r"1+\cos 2x=1+(2\cos^{2}x-1)=2\cos^{2}x."),
            (
                "rewrite",
                rf"\frac{{{shown_numerator}}}{{2\cos^{{2}}x}}=\frac{{{a}}}{{2\cos^{{2}}x}}+\frac{{{b}}}{{2}}+\frac{{{c}}}{{2}}\cdot\frac{{\sin^{{2}}x}}{{\cos^{{2}}x}}.",
            ),
            (
                "identity",
                rf"\frac{{\sin^{{2}}x}}{{\cos^{{2}}x}}=\tan^{{2}}x=\frac{{1}}{{\cos^{{2}}x}}-1\ \Longrightarrow\ \frac{{{c}}}{{2}}\tan^{{2}}x=\frac{{{c}}}{{2\cos^{{2}}x}}-\frac{{{c}}}{{2}}.",
            ),
            (
                "rewrite",
                rf"\text{{Collect terms: }}\frac{{{a}+{c}}}{{2\cos^{{2}}x}}+\frac{{{b}-{c}}}{{2}}={collected}.",
            ),
            (
                "integrate",
                rf"\int\frac{{dx}}{{\cos^{{2}}x}}=\tan x,\qquad\int dx=x\ \Longrightarrow\ \int\left({collected}\right)dx={tex(primitive)}.",
            ),
            (
                "verify",
                rf"\frac{{d}}{{dx}}\left({tex(primitive)}\right)={collected}=\frac{{{shown_numerator}}}{{2\cos^{{2}}x}}.",
            ),
        ),
    )


# 07.02 Substitution.


def substitution_visible_inner(a: int, b: int, c: int) -> Built:
    inner = X**2 + a * X + b
    outer = 2 * X + a
    integrand = outer * inner**c
    primitive = inner ** (c + 1) / (c + 1)
    shown = rf"({tex(outer)})\left({tex(inner)}\right)^{{{c}}}"
    return _task(
        "Using a substitution, find",
        shown,
        integrand,
        primitive,
        REALS,
        (
            (
                "method",
                rf"\text{{The factor }}{tex(outer)}\text{{ is the derivative of the inner expression }}{tex(inner)}\text{{, so substitute it.}}",
            ),
            (
                "substitution",
                rf"u={tex(inner)},\qquad du=({tex(outer)})\,dx.",
            ),
            ("transformed", rf"\int {shown}\,dx=\int u^{{{c}}}\,du."),
            ("integrate", rf"\int u^{{{c}}}\,du=\frac{{u^{{{c + 1}}}}}{{{c + 1}}}."),
            (
                "back_substitute",
                rf"u={tex(inner)}\ \Longrightarrow\ \frac{{u^{{{c + 1}}}}}{{{c + 1}}}={tex(primitive)}.",
            ),
            (
                "verify",
                rf"\frac{{d}}{{dx}}{tex(primitive)}=\frac{{{c + 1}}}{{{c + 1}}}\left({tex(inner)}\right)^{{{c}}}\cdot({tex(outer)})=({tex(outer)})\left({tex(inner)}\right)^{{{c}}}\quad\text{{for every real }}x.",
            ),
        ),
    )


def substitution_root_arctangent(a: int, b: int, c: int) -> Built:
    integrand = b / (sp.sqrt(X) * (X + a * a))
    coefficient = sp.Rational(2 * b, a)
    primitive = coefficient * sp.atan(sp.sqrt(X) / a)
    shown = rf"\frac{{{b}}}{{\sqrt{{x}}\,(x+{a * a})}}"
    transformed = rf"\int\frac{{{2 * b}\,dt}}{{t^{{2}}+{a * a}}}"
    return _task(
        "Find a suitable substitution and use it to find",
        shown,
        integrand,
        primitive,
        POSITIVE,
        (
            (
                "method",
                r"\text{The factor }\frac{1}{\sqrt{x}}\text{ is twice the derivative of }\sqrt{x}\text{, and }x=(\sqrt{x})^{2}\text{. Substitute }t=\sqrt{x}.",
            ),
            (
                "substitution",
                r"t=\sqrt{x}>0,\qquad x=t^{2},\qquad dt=\frac{dx}{2\sqrt{x}}\ \Longrightarrow\ \frac{dx}{\sqrt{x}}=2\,dt.",
            ),
            ("transformed", rf"\int {shown}\,dx={transformed}."),
            (
                "integrate",
                rf"\int\frac{{dt}}{{t^{{2}}+{a}^{{2}}}}=\frac{{1}}{{{a}}}\arctan\frac{{t}}{{{a}}}\ \Longrightarrow\ {transformed}={tex(coefficient * sp.atan(T / a))}.",
            ),
            (
                "back_substitute",
                rf"t=\sqrt{{x}}\ \Longrightarrow\ {tex(coefficient * sp.atan(T / a))}={tex(primitive)}.",
            ),
            (
                "verify",
                rf"\frac{{d}}{{dx}}{tex(primitive)}={tex(coefficient)}\cdot\frac{{1}}{{1+\frac{{x}}{{{a * a}}}}}\cdot\frac{{1}}{{{2 * a}\sqrt{{x}}}}=\frac{{{b}}}{{\sqrt{{x}}\,(x+{a * a})}}.",
            ),
        ),
    )


def substitution_two_stage(a: int, b: int, c: int) -> Built:
    root = sp.sqrt(sp.log(X))
    integrand = a / (X * (root + b))
    primitive = 2 * a * root - 2 * a * b * sp.log(root + b)
    shown = rf"\frac{{{a}}}{{x\left(\sqrt{{\ln x}}+{b}\right)}}"
    in_s = 2 * a * S - 2 * a * b * sp.log(S + b)
    return _task(
        "Using two successive substitutions, find",
        shown,
        integrand,
        primitive,
        sp.Interval.open(1, sp.oo),
        (
            (
                "integration_domain",
                r"\text{For }x>1\text{ we have }\ln x>0\text{, so }\sqrt{\ln x}\text{ is defined and differentiable and the denominator is positive.}",
            ),
            (
                "substitution",
                r"t=\ln x,\qquad dt=\frac{dx}{x};\qquad x\in(1,\infty)\iff t\in(0,\infty).",
            ),
            ("transformed", rf"\int {shown}\,dx=\int\frac{{{a}\,dt}}{{\sqrt{{t}}+{b}}}."),
            (
                "substitution",
                rf"s=\sqrt{{t}}>0\ \text{{(the positive root, because }}t>0),\qquad t=s^{{2}},\qquad dt=2s\,ds:\quad\int\frac{{{a}\,dt}}{{\sqrt{{t}}+{b}}}=\int\frac{{{2 * a}s\,ds}}{{s+{b}}}.",
            ),
            (
                "division",
                rf"\frac{{s}}{{s+{b}}}=1-\frac{{{b}}}{{s+{b}}}\ \Longrightarrow\ \int\frac{{{2 * a}s\,ds}}{{s+{b}}}={2 * a}\int ds-{2 * a * b}\int\frac{{ds}}{{s+{b}}}.",
            ),
            (
                "integrate",
                rf"{2 * a}\int ds-{2 * a * b}\int\frac{{ds}}{{s+{b}}}={2 * a}s-{2 * a * b}\ln|s+{b}|={tex(in_s)}\quad\text{{since }}s+{b}>0.",
            ),
            (
                "back_substitute",
                rf"s=\sqrt{{t}}=\sqrt{{\ln x}}\ \Longrightarrow\ {tex(primitive)}.",
            ),
            (
                "verify",
                rf"\frac{{d}}{{dx}}\left({tex(primitive)}\right)=\frac{{{a}}}{{x\sqrt{{\ln x}}}}-\frac{{{a * b}}}{{x\sqrt{{\ln x}}\left(\sqrt{{\ln x}}+{b}\right)}}=\frac{{{a}}}{{x\sqrt{{\ln x}}}}\cdot\frac{{\sqrt{{\ln x}}}}{{\sqrt{{\ln x}}+{b}}}={shown}.",
            ),
        ),
    )


# 07.03 Integration by parts.


def parts_linear_exponential(a: int, b: int, c: int) -> Built:
    linear = a * X + b
    exponential = sp.exp(c * X)
    integrand = linear * exponential
    first = linear * exponential / c
    second = a * exponential / c**2
    primitive = first - second
    shown = rf"({tex(linear)})\,{tex(exponential)}"
    return _task(
        "Using integration by parts, find",
        shown,
        integrand,
        primitive,
        REALS,
        (
            (
                "method",
                rf"\text{{Choose }}u={tex(linear)}\text{{ (its derivative is constant) and }}dv={tex(exponential)}\,dx\text{{ (easy to integrate).}}",
            ),
            (
                "parts",
                rf"u={tex(linear)},\quad du={a}\,dx;\qquad dv={tex(exponential)}\,dx,\quad v={tex(exponential / c)}.",
            ),
            (
                "parts_formula",
                rf"\int u\,dv=uv-\int v\,du:\quad\int {shown}\,dx={tex(first)}-{k(sp.Rational(a, c))}\int {tex(exponential)}\,dx.",
            ),
            (
                "integrate",
                rf"\int {tex(exponential)}\,dx={tex(exponential / c)}\ \Longrightarrow\ {k(sp.Rational(a, c))}\int {tex(exponential)}\,dx={tex(second)}.",
            ),
            ("combine", rf"{tex(first)}-{tex(second)}={tex(sp.factor(primitive))}."),
            (
                "verify",
                rf"\frac{{d}}{{dx}}\left({tex(first)}-{tex(second)}\right)={tex(a * exponential / c)}+({tex(linear)})\,{tex(exponential)}-{tex(a * exponential / c)}={shown}.",
            ),
        ),
    )


def parts_returning_integral(a: int, b: int, c: int) -> Built:
    e = sp.exp(a * X)
    sine, cosine = sp.sin(b * X), sp.cos(b * X)
    integrand = c * e * sine
    base = e * (a * sine - b * cosine) / (a * a + b * b)
    primitive = c * base
    ratio = sp.Rational(b, a)
    shown = rf"{k(c)}{tex(e)}{tex(sine)}"
    plain = rf"{tex(e)}{tex(sine)}"
    return _task(
        "Using integration by parts twice, find",
        shown,
        integrand,
        primitive,
        REALS,
        (
            (
                "method",
                rf"\text{{Let }}I=\int {plain}\,dx\text{{. Two integrations by parts return }}I\text{{; solve the resulting equation for }}I\text{{, then multiply by }}{c}.",
            ),
            (
                "parts",
                rf"u={tex(sine)},\ du={k(b)}{tex(cosine)}\,dx,\ dv={tex(e)}\,dx,\ v={tex(e / a)}:\quad I={tex(e * sine / a)}-{k(ratio)}\int {tex(e)}{tex(cosine)}\,dx.",
            ),
            (
                "parts",
                rf"u={tex(cosine)},\ du=-{k(b)}{tex(sine)}\,dx,\ dv={tex(e)}\,dx,\ v={tex(e / a)}:\quad\int {tex(e)}{tex(cosine)}\,dx={tex(e * cosine / a)}+{k(ratio)}I.",
            ),
            (
                "returning",
                rf"I={tex(e * sine / a)}-{k(ratio)}\left({tex(e * cosine / a)}+{k(ratio)}I\right)={tex(e * sine / a)}-{tex(b * e * cosine / a**2)}-{k(ratio**2)}I.",
            ),
            (
                "returning",
                rf"\left(1+{tex(ratio**2)}\right)I={tex(e * (a * sine - b * cosine) / a**2)}\ \Longrightarrow\ I={tex(base)}.",
            ),
            ("combine", rf"\int {shown}\,dx={k(c)}I={tex(primitive)}."),
            (
                "verify",
                rf"\frac{{d}}{{dx}}{tex(base)}=\frac{{{tex(e)}\left({a}({tex(a * sine - b * cosine)})+({tex(a * b * cosine + b * b * sine)})\right)}}{{{a * a + b * b}}}={plain}.",
            ),
        ),
    )


def parts_after_root_substitution(a: int, b: int, c: int) -> Built:
    root = sp.sqrt(X)
    integrand = b * sp.exp(a * root)
    primitive = 2 * b * (a * root - 1) * sp.exp(a * root) / a**2
    et = sp.exp(a * T)
    shown = rf"{k(b)}{tex(sp.exp(a * root))}"
    in_t = (a * T - 1) * et / a**2
    return _task(
        "Using a substitution followed by integration by parts, find",
        shown,
        integrand,
        primitive,
        POSITIVE,
        (
            (
                "method",
                r"\text{First remove the root with }t=\sqrt{x}\text{; the new integrand is a product of }t\text{ and an exponential, so integrate by parts.}",
            ),
            (
                "substitution",
                r"t=\sqrt{x}>0\ \text{ for }x>0,\qquad x=t^{2},\qquad dx=2t\,dt.",
            ),
            ("transformed", rf"\int {shown}\,dx=\int {2 * b}\,t\,{tex(et)}\,dt."),
            (
                "parts",
                rf"u=t,\ du=dt;\quad dv={tex(et)}\,dt,\ v={tex(et / a)}:\quad\int t\,{tex(et)}\,dt={tex(T * et / a)}-{k(sp.Rational(1, a))}\int {tex(et)}\,dt.",
            ),
            (
                "integrate",
                rf"{k(sp.Rational(1, a))}\int {tex(et)}\,dt={tex(et / a**2)}\ \Longrightarrow\ \int t\,{tex(et)}\,dt={tex(T * et / a)}-{tex(et / a**2)}={tex(in_t)}.",
            ),
            ("combine", rf"\int {2 * b}\,t\,{tex(et)}\,dt={tex(2 * b * in_t)}."),
            ("back_substitute", rf"t=\sqrt{{x}}\ \Longrightarrow\ {tex(primitive)}."),
            (
                "verify",
                rf"\frac{{d}}{{dx}}\left({tex(primitive)}\right)={tex(sp.Rational(2 * b, a**2))}\cdot\frac{{{a}}}{{2\sqrt{{x}}}}{tex(sp.exp(a * root))}\left(1+({tex(a * root - 1)})\right)={shown}.",
            ),
        ),
    )


# 07.04 Rational functions.


def rational_linear_factors(a: int, b: int, c: int) -> Built:
    numerator = (b + c) * X + b * (c - a)
    denominator = sp.expand((X - a) * (X + b))
    integrand = numerator / denominator
    primitive = c * sp.log(X - a) + b * sp.log(X + b)
    shown = rf"\frac{{{tex(numerator)}}}{{{tex(denominator)}}}"
    domain = sp.Interval.open(a, sp.oo)
    return _task(
        "Using partial fractions, find",
        shown,
        integrand,
        primitive,
        domain,
        (
            (
                "method",
                r"\text{The fraction is proper; factor the denominator into distinct linear factors and decompose.}",
            ),
            ("rewrite", rf"{tex(denominator)}=(x-{a})(x+{b})."),
            (
                "decomposition",
                rf"\frac{{{tex(numerator)}}}{{(x-{a})(x+{b})}}=\frac{{A}}{{x-{a}}}+\frac{{B}}{{x+{b}}}\iff {tex(numerator)}=A(x+{b})+B(x-{a}).",
            ),
            (
                "coefficients",
                rf"x={a}:\ {numerator.subs(X, a)}={a + b}A\Rightarrow A={c};\qquad x=-{b}:\ {numerator.subs(X, -b)}=-{a + b}B\Rightarrow B={b}.",
            ),
            (
                "integrate",
                rf"\int\frac{{{c}\,dx}}{{x-{a}}}={k(c)}\ln|x-{a}|,\qquad\int\frac{{{b}\,dx}}{{x+{b}}}={k(b)}\ln|x+{b}|.",
            ),
            (
                "integration_domain",
                rf"\text{{On }}({a},\infty)\text{{: }}x-{a}>0\text{{ and }}x+{b}>0\text{{, so }}{k(c)}\ln|x-{a}|+{k(b)}\ln|x+{b}|={tex(primitive)}.",
            ),
            (
                "verify",
                rf"\frac{{d}}{{dx}}\left({tex(primitive)}\right)=\frac{{{c}}}{{x-{a}}}+\frac{{{b}}}{{x+{b}}}=\frac{{{c}(x+{b})+{b}(x-{a})}}{{(x-{a})(x+{b})}}={shown}.",
            ),
        ),
    )


def rational_division_partial_fractions(a: int, b: int, c: int) -> Built:
    square = a * a
    remainder = (b + c) * X + a * (c - b)
    numerator = sp.expand((X + b) * (X**2 - square) + remainder)
    integrand = numerator / (X**2 - square)
    primitive = X**2 / 2 + b * X + c * sp.log(X - a) + b * sp.log(X + a)
    first_remainder = sp.expand(numerator - X * (X**2 - square))
    shown = rf"\frac{{{tex(numerator)}}}{{x^{{2}}-{square}}}"
    domain = sp.Interval.open(a, sp.oo)
    return _task(
        "Using polynomial division and partial fractions, find",
        shown,
        integrand,
        primitive,
        domain,
        (
            (
                "method",
                r"\text{The numerator has degree }3\ge 2\text{: divide first, then decompose the proper remainder fraction.}",
            ),
            (
                "division",
                rf"\text{{First quotient term }}x:\quad {tex(numerator)}-x(x^{{2}}-{square})={tex(first_remainder)}.",
            ),
            (
                "division",
                rf"\text{{Second quotient term }}{b}:\quad {tex(first_remainder)}-{b}(x^{{2}}-{square})={tex(remainder)}\ \Longrightarrow\ {shown}=x+{b}+\frac{{{tex(remainder)}}}{{x^{{2}}-{square}}}.",
            ),
            (
                "decomposition",
                rf"x^{{2}}-{square}=(x-{a})(x+{a}),\qquad\frac{{{tex(remainder)}}}{{(x-{a})(x+{a})}}=\frac{{A}}{{x-{a}}}+\frac{{B}}{{x+{a}}}\iff {tex(remainder)}=A(x+{a})+B(x-{a}).",
            ),
            (
                "coefficients",
                rf"x={a}:\ {remainder.subs(X, a)}={2 * a}A\Rightarrow A={c};\qquad x=-{a}:\ {remainder.subs(X, -a)}=-{2 * a}B\Rightarrow B={b}.",
            ),
            (
                "integrate",
                rf"\int\left(x+{b}+\frac{{{c}}}{{x-{a}}}+\frac{{{b}}}{{x+{a}}}\right)dx=\frac{{x^{{2}}}}{{2}}+{b}x+{k(c)}\ln|x-{a}|+{k(b)}\ln|x+{a}|.",
            ),
            (
                "integration_domain",
                rf"\text{{On }}({a},\infty)\text{{ both }}x-{a}>0\text{{ and }}x+{a}>0\text{{, so the absolute values can be dropped.}}",
            ),
            (
                "verify",
                rf"\frac{{d}}{{dx}}\left({tex(primitive)}\right)=x+{b}+\frac{{{c}}}{{x-{a}}}+\frac{{{b}}}{{x+{a}}}={shown}.",
            ),
        ),
    )


def rational_repeated_and_quadratic(a: int, b: int, c: int) -> Built:
    quadratic = X**2 + b * b
    numerator = sp.expand((X - a) * quadratic + c * quadratic + (b - X) * (X - a) ** 2)
    integrand = numerator / ((X - a) ** 2 * quadratic)
    primitive = sp.log(X - a) - c / (X - a) - sp.log(quadratic) / 2 + sp.atan(X / b)
    poly = sp.Poly(numerator, X)
    n2, n1 = poly.coeff_monomial(X**2), poly.coeff_monomial(X)
    A, D = sp.symbols("A D")  # noqa: N806
    second = sp.Eq(a * A + D, n2 - c)
    first = sp.Eq((b * b - a * a) * A - 2 * a * D, n1)
    solved = sp.solve((second, first), (A, D), dict=True)[0]
    if (solved[A], solved[D]) != (1, b):
        raise ValueError("Unexpected partial-fraction coefficients")
    shown = rf"\frac{{{tex(numerator)}}}{{(x-{a})^{{2}}\,(x^{{2}}+{b * b})}}"
    domain = sp.Interval.open(a, sp.oo)
    return _task(
        "Using partial fractions, find",
        shown,
        integrand,
        primitive,
        domain,
        (
            (
                "method",
                rf"x^{{2}}+{b * b}\text{{ has discriminant }}-{4 * b * b}<0\text{{, so it is irreducible; the linear factor }}x-{a}\text{{ is repeated.}}",
            ),
            (
                "decomposition",
                rf"\frac{{A}}{{x-{a}}}+\frac{{B}}{{(x-{a})^{{2}}}}+\frac{{Cx+D}}{{x^{{2}}+{b * b}}}\iff {tex(numerator)}=A(x-{a})(x^{{2}}+{b * b})+B(x^{{2}}+{b * b})+(Cx+D)(x-{a})^{{2}}.",
            ),
            (
                "coefficients",
                rf"x={a}:\ {numerator.subs(X, a)}={a * a + b * b}B\ \Rightarrow\ B={c}.",
            ),
            (
                "coefficients",
                r"\text{The left side has no }x^{3}\text{ term, so comparing }x^{3}\text{ coefficients gives }0=A+C\ \Rightarrow\ C=-A.",
            ),
            (
                "coefficients",
                rf"\text{{With }}B={c},\ C=-A:\quad x^{{2}}:\ {tex(second.lhs)}={tex(second.rhs)};\qquad x^{{1}}:\ {tex(first.lhs)}={tex(first.rhs)}.",
            ),
            (
                "coefficients",
                rf"D={tex(second.rhs)}-{k(a)}A\ \Rightarrow\ {tex(sp.expand(first.lhs.subs(D, second.rhs - a * A)))}={tex(first.rhs)}\ \Rightarrow\ {a * a + b * b}A={a * a + b * b}\ \Rightarrow\ A=1,\quad D={b},\quad C=-1.",
            ),
            (
                "integrate",
                rf"\int\frac{{dx}}{{x-{a}}}=\ln|x-{a}|,\qquad\int\frac{{{c}\,dx}}{{(x-{a})^{{2}}}}=-\frac{{{c}}}{{x-{a}}}.",
            ),
            (
                "integrate",
                rf"\int\frac{{-x+{b}}}{{x^{{2}}+{b * b}}}dx=-\frac{{1}}{{2}}\int\frac{{2x\,dx}}{{x^{{2}}+{b * b}}}+{k(b)}\int\frac{{dx}}{{x^{{2}}+{b}^{{2}}}}=-\frac{{1}}{{2}}\ln\left(x^{{2}}+{b * b}\right)+{tex(sp.atan(X / b))}.",
            ),
            (
                "integration_domain",
                rf"\text{{On }}({a},\infty)\text{{, }}|x-{a}|=x-{a}\text{{, and }}x^{{2}}+{b * b}>0\text{{ everywhere.}}",
            ),
            (
                "verify",
                rf"\frac{{d}}{{dx}}\left({tex(primitive)}\right)=\frac{{1}}{{x-{a}}}+\frac{{{c}}}{{(x-{a})^{{2}}}}+\frac{{-x+{b}}}{{x^{{2}}+{b * b}}}={shown}.",
            ),
        ),
    )


# 07.05 Trigonometric integrals.


def trigonometric_tangent_square(a: int, b: int, c: int) -> Built:
    angle = b * X
    integrand = a * sp.tan(angle) ** 2
    primitive = a * sp.tan(angle) / b - a * X
    edge = sp.pi / (2 * b)
    domain = sp.Interval.open(-edge, edge)
    shown = rf"{k(a)}\tan^{{2}}\left({tex(angle)}\right)"
    return _task(
        "Using a trigonometric identity, find",
        shown,
        integrand,
        primitive,
        domain,
        (
            (
                "integration_domain",
                rf"\text{{For }}x\in{tex(domain)}\text{{ we have }}{tex(angle)}\in\left(-\frac{{\pi}}{{2}},\frac{{\pi}}{{2}}\right)\text{{, so }}\cos\left({tex(angle)}\right)>0.",
            ),
            (
                "identity",
                r"\tan^{2}u=\frac{\sin^{2}u}{\cos^{2}u}=\frac{1-\cos^{2}u}{\cos^{2}u}=\frac{1}{\cos^{2}u}-1.",
            ),
            (
                "rewrite",
                rf"{shown}=\frac{{{a}}}{{\cos^{{2}}\left({tex(angle)}\right)}}-{a}.",
            ),
            (
                "substitution",
                rf"u={tex(angle)},\ du={b}\,dx:\quad\int\frac{{dx}}{{\cos^{{2}}\left({tex(angle)}\right)}}={k(sp.Rational(1, b))}\int\frac{{du}}{{\cos^{{2}}u}}={tex(sp.tan(angle) / b)}.",
            ),
            (
                "integrate",
                rf"\int\left(\frac{{{a}}}{{\cos^{{2}}\left({tex(angle)}\right)}}-{a}\right)dx={tex(a * sp.tan(angle) / b)}-{k(a)}x.",
            ),
            (
                "verify",
                rf"\frac{{d}}{{dx}}\left({tex(primitive)}\right)=\frac{{{a}}}{{\cos^{{2}}\left({tex(angle)}\right)}}-{a}={shown}.",
            ),
        ),
    )


def trigonometric_power_reduction(a: int, b: int, c: int) -> Built:
    angle = a * X
    integrand = c * sp.sin(angle) ** 2 * sp.cos(angle) ** 2
    primitive = sp.Rational(c, 8) * X - sp.Rational(c, 32 * a) * sp.sin(4 * angle)
    shown = rf"{k(c)}\sin^{{2}}\left({tex(angle)}\right)\cos^{{2}}\left({tex(angle)}\right)"
    double, quadruple = tex(2 * angle), tex(4 * angle)
    return _task(
        "Using power-reduction identities, find",
        shown,
        integrand,
        primitive,
        REALS,
        (
            (
                "method",
                r"\text{Use the double-angle identity, then lower the remaining square with a power-reduction identity.}",
            ),
            (
                "identity",
                rf"\sin\left({tex(angle)}\right)\cos\left({tex(angle)}\right)=\frac{{1}}{{2}}\sin\left({double}\right)\ \Longrightarrow\ \sin^{{2}}\left({tex(angle)}\right)\cos^{{2}}\left({tex(angle)}\right)=\frac{{1}}{{4}}\sin^{{2}}\left({double}\right).",
            ),
            (
                "identity",
                rf"\sin^{{2}}v=\frac{{1-\cos 2v}}{{2}}\ \Longrightarrow\ \frac{{1}}{{4}}\sin^{{2}}\left({double}\right)=\frac{{1-\cos\left({quadruple}\right)}}{{8}}.",
            ),
            (
                "rewrite",
                rf"{shown}={tex(sp.Rational(c, 8))}-{tex(sp.Rational(c, 8))}\cos\left({quadruple}\right).",
            ),
            (
                "integrate",
                rf"\int\cos\left({quadruple}\right)dx={tex(sp.sin(4 * angle) / (4 * a))}\ \Longrightarrow\ \int {shown}\,dx={tex(sp.Rational(c, 8) * X)}-{tex(sp.Rational(c, 8))}\cdot{tex(sp.sin(4 * angle) / (4 * a))}.",
            ),
            ("combine", rf"={tex(primitive)}."),
            (
                "verify",
                rf"\frac{{d}}{{dx}}\left({tex(primitive)}\right)={tex(sp.Rational(c, 8))}-{tex(sp.Rational(c, 8))}\cos\left({quadruple}\right)={shown}.",
            ),
        ),
    )


def trigonometric_half_angle_substitution(a: int, b: int, c: int) -> Built:
    p, q = WEIERSTRASS_PAIRS[(5 * (a - 1) + (b - 1)) % len(WEIERSTRASS_PAIRS)]
    r = sp.sqrt(p * p - q * q)
    scale = sp.sqrt(sp.Rational(p + q, p - q))
    if not (r.is_Integer and scale.is_Rational):
        raise ValueError("The pair must give an exact result")
    half = sp.tan(X / 2)
    integrand = c / (p + q * sp.cos(X))
    coefficient = sp.Rational(2 * c, 1) / r
    primitive = coefficient * sp.atan(half / scale)
    shown = rf"\frac{{{c}}}{{{p}+{q}\cos x}}"
    domain = sp.Interval.open(-sp.pi, sp.pi)
    in_t = coefficient * sp.atan(T / scale)
    return _task(
        r"Using the substitution }t=\tan\frac{x}{2}\text{, find",
        shown,
        integrand,
        primitive,
        domain,
        (
            (
                "integration_domain",
                rf"{p}+{q}\cos x\ge {p}-{q}>0\text{{ for every }}x\text{{; on }}(-\pi,\pi)\text{{, }}t=\tan\frac{{x}}{{2}}\text{{ is a differentiable bijection onto }}\mathbb{{R}}.",
            ),
            (
                "substitution",
                r"t=\tan\frac{x}{2}:\qquad\cos x=\frac{1-t^{2}}{1+t^{2}},\qquad dx=\frac{2\,dt}{1+t^{2}}.",
            ),
            (
                "rewrite",
                rf"{p}+{q}\cdot\frac{{1-t^{{2}}}}{{1+t^{{2}}}}=\frac{{{p}(1+t^{{2}})+{q}(1-t^{{2}})}}{{1+t^{{2}}}}=\frac{{{p + q}+{p - q}t^{{2}}}}{{1+t^{{2}}}}.",
            ),
            (
                "transformed",
                rf"\int {shown}\,dx=\int {c}\cdot\frac{{1+t^{{2}}}}{{{p + q}+{p - q}t^{{2}}}}\cdot\frac{{2\,dt}}{{1+t^{{2}}}}=\int\frac{{{2 * c}\,dt}}{{{p + q}+{p - q}t^{{2}}}}={k(sp.Rational(2 * c, p - q))}\int\frac{{dt}}{{t^{{2}}+{tex(scale**2)}}}.",
            ),
            (
                "integrate",
                rf"t^{{2}}+{tex(scale**2)}=t^{{2}}+\left({tex(scale)}\right)^{{2}}:\quad\int\frac{{dt}}{{t^{{2}}+\left({tex(scale)}\right)^{{2}}}}={tex(1 / scale)}\arctan\frac{{t}}{{{tex(scale)}}}\ \Longrightarrow\ {tex(in_t)}.",
            ),
            ("back_substitute", rf"t=\tan\frac{{x}}{{2}}\ \Longrightarrow\ {tex(primitive)}."),
            (
                "verify",
                rf"\frac{{d}}{{dx}}{tex(primitive)}={tex(coefficient / scale)}\cdot\frac{{1}}{{1+\frac{{t^{{2}}}}{{{tex(scale**2)}}}}}\cdot\frac{{1+t^{{2}}}}{{2}}=\frac{{{c}(1+t^{{2}})}}{{{p + q}+{p - q}t^{{2}}}}={shown}\quad\left(t=\tan\frac{{x}}{{2}}\right).",
            ),
        ),
    )


# 07.06 Choosing and combining methods.


def choose_substitution_or_parts(a: int, b: int, c: int) -> Built:
    if c % 2:
        inner = b * X**2
        integrand = a * X * sp.exp(inner)
        primitive = sp.Rational(a, 2 * b) * sp.exp(inner)
        shown = rf"{k(a)}x\,{tex(sp.exp(inner))}"
        steps = (
            (
                "method",
                rf"\text{{The factor }}x\text{{ is, up to the constant }}{2 * b}\text{{, the derivative of the exponent }}{tex(inner)}\text{{: use substitution.}}",
            ),
            (
                "substitution",
                rf"u={tex(inner)},\qquad du={2 * b}x\,dx\ \Longrightarrow\ x\,dx=\frac{{du}}{{{2 * b}}}.",
            ),
            ("transformed", rf"\int {shown}\,dx={k(sp.Rational(a, 2 * b))}\int e^{{u}}\,du."),
            (
                "integrate",
                rf"{k(sp.Rational(a, 2 * b))}\int e^{{u}}\,du={tex(sp.Rational(a, 2 * b))}e^{{u}}.",
            ),
            ("back_substitute", rf"u={tex(inner)}\ \Longrightarrow\ {tex(primitive)}."),
            (
                "verify",
                rf"\frac{{d}}{{dx}}{tex(primitive)}={tex(sp.Rational(a, 2 * b))}\cdot{2 * b}x\,{tex(sp.exp(inner))}={shown}.",
            ),
        )
    else:
        exponential = sp.exp(b * X)
        integrand = a * X * exponential
        first = sp.Rational(a, b) * X * exponential
        second = sp.Rational(a, b * b) * exponential
        primitive = first - second
        shown = rf"{k(a)}x\,{tex(exponential)}"
        steps = (
            (
                "method",
                rf"\text{{The exponent }}{tex(b * X)}\text{{ is linear, so }}x\text{{ is not an inner derivative; differentiating }}x\text{{ removes it: integrate by parts.}}",
            ),
            (
                "parts",
                rf"u=x,\quad du=dx;\qquad dv={k(a)}{tex(exponential)}\,dx,\quad v={tex(a * exponential / b)}.",
            ),
            (
                "parts_formula",
                rf"\int {shown}\,dx={tex(first)}-{k(sp.Rational(a, b))}\int {tex(exponential)}\,dx.",
            ),
            (
                "integrate",
                rf"{k(sp.Rational(a, b))}\int {tex(exponential)}\,dx={tex(second)}.",
            ),
            ("combine", rf"{tex(first)}-{tex(second)}={tex(sp.factor(primitive))}."),
            (
                "verify",
                rf"\frac{{d}}{{dx}}\left({tex(first)}-{tex(second)}\right)={tex(sp.Rational(a, b) * exponential)}+{tex(a * X * exponential)}-{tex(sp.Rational(a, b) * exponential)}={shown}.",
            ),
        )
    return _task(
        "Choose a suitable method and find",
        shown,
        integrand,
        primitive,
        REALS,
        steps,
    )


def choose_substitution_then_parts(a: int, b: int, c: int) -> Built:
    inside = X**2 + a * a
    integrand = b * X * sp.log(inside)
    half = sp.Rational(b, 2)
    primitive = half * inside * sp.log(inside) - half * X**2
    shown = rf"{k(b)}x\ln\left({tex(inside)}\right)"
    return _task(
        "Choose the order of two methods and find",
        shown,
        integrand,
        primitive,
        REALS,
        (
            (
                "method",
                rf"\text{{Substitute first: }}x\,dx\text{{ is half the differential of }}{tex(inside)}\text{{. The remaining }}\int\ln t\,dt\text{{ then needs integration by parts.}}",
            ),
            (
                "substitution",
                rf"t={tex(inside)}\ge {a * a}>0,\qquad dt=2x\,dx\ \Longrightarrow\ x\,dx=\frac{{dt}}{{2}}.",
            ),
            ("transformed", rf"\int {shown}\,dx={k(half)}\int\ln t\,dt."),
            (
                "parts",
                r"u=\ln t,\ du=\frac{dt}{t};\quad dv=dt,\ v=t:\quad\int\ln t\,dt=t\ln t-\int t\cdot\frac{1}{t}\,dt=t\ln t-t.",
            ),
            (
                "back_substitute",
                rf"{tex(half)}\left(t\ln t-t\right)={tex(half)}\left({tex(inside)}\right)\ln\left({tex(inside)}\right)-{tex(half)}\left({tex(inside)}\right).",
            ),
            (
                "combine",
                rf"\text{{The constant }}-{tex(half * a * a)}\text{{ is absorbed into }}C:\quad {tex(primitive)}.",
            ),
            (
                "verify",
                rf"\frac{{d}}{{dx}}\left({tex(primitive)}\right)={k(b)}x\ln\left({tex(inside)}\right)+{tex(half)}\left({tex(inside)}\right)\cdot\frac{{2x}}{{{tex(inside)}}}-{k(b)}x={shown}.",
            ),
        ),
    )


def combine_root_arctangent(a: int, b: int, c: int) -> Built:
    root = sp.sqrt(X)
    integrand = b * sp.atan(root / a)
    primitive = b * ((X + a * a) * sp.atan(root / a) - a * root)
    shown = rf"{k(b)}{tex(sp.atan(root / a))}"
    arctan_t = tex(sp.atan(T / a))
    return _task(
        "Combine a substitution with integration by parts and find",
        shown,
        integrand,
        primitive,
        POSITIVE,
        (
            (
                "integration_domain",
                r"\sqrt{x}\text{ needs }x\ge 0\text{ and is differentiable only for }x>0\text{, so work on }(0,\infty)\text{ with }t=\sqrt{x}>0.",
            ),
            (
                "substitution",
                rf"t=\sqrt{{x}},\quad x=t^{{2}},\quad dx=2t\,dt:\qquad\int {shown}\,dx={k(b)}\int 2t\,{arctan_t}\,dt.",
            ),
            (
                "parts",
                rf"u={arctan_t},\ du=\frac{{{a}\,dt}}{{t^{{2}}+{a * a}}};\quad dv=2t\,dt,\ v=t^{{2}}+{a * a}\ \text{{(any antiderivative of }}2t\text{{ may be used).}}",
            ),
            (
                "parts_formula",
                rf"\int 2t\,{arctan_t}\,dt=(t^{{2}}+{a * a}){arctan_t}-\int(t^{{2}}+{a * a})\cdot\frac{{{a}}}{{t^{{2}}+{a * a}}}\,dt=(t^{{2}}+{a * a}){arctan_t}-{k(a)}t.",
            ),
            (
                "back_substitute",
                rf"t=\sqrt{{x}}:\quad {k(b)}\left((x+{a * a}){tex(sp.atan(root / a))}-{k(a)}\sqrt{{x}}\right)={tex(primitive)}.",
            ),
            (
                "verify",
                rf"\frac{{d}}{{dx}}\left((x+{a * a}){tex(sp.atan(root / a))}-{k(a)}\sqrt{{x}}\right)={tex(sp.atan(root / a))}+(x+{a * a})\cdot\frac{{1}}{{1+\frac{{x}}{{{a * a}}}}}\cdot\frac{{1}}{{{2 * a}\sqrt{{x}}}}-\frac{{{a}}}{{2\sqrt{{x}}}}.",
            ),
            (
                "verify",
                rf"(x+{a * a})\cdot\frac{{1}}{{1+\frac{{x}}{{{a * a}}}}}={a * a}\ \Longrightarrow\ \text{{the last two terms cancel, and the derivative of the result is }}{shown}.",
            ),
        ),
    )
