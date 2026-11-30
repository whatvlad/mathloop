"""Reveal-time explanation for one frozen square-root domain family."""

from __future__ import annotations

from fractions import Fraction
from math import sqrt
from typing import TYPE_CHECKING, Any

from app.engine import practice as engine
from app.engine.codes import parse_code
from app.visuals.plot2d import validate_plot

if TYPE_CHECKING:
    from app.engine.generators._elementary_common import ElementaryParams
    from app.engine.generators.analysis_arccot_domain import ArccotDomainParams
    from app.engine.generators.analysis_arcsin_affine_domain import ArcsinAffineParams
    from app.engine.generators.analysis_arctan_domain import ArctanDomainParams
    from app.engine.generators.analysis_cancel_domain import CancelParams
    from app.engine.generators.analysis_denominator_root_domain import DenominatorRootParams
    from app.engine.generators.analysis_log_fraction_domain import LogFractionParams
    from app.engine.generators.analysis_piecewise_domain import PiecewiseDomainParams
    from app.engine.generators.analysis_piecewise_domain_levels import PiecewiseLevelParams
    from app.engine.generators.analysis_quartic_root_domain import QuarticRootParams
    from app.engine.generators.analysis_rational_domain import RationalThreeParams
    from app.engine.generators.analysis_root_fraction_domain import RootFractionParams
    from app.engine.generators.analysis_root_quadratic_domain import RootQuadraticParams

VERSION = "elementary-domain-exponential-root-v1"
QUOTIENT_VERSION = "elementary-domain-root-quotient-v1"
LOG_RATIO_VERSION = "elementary-domain-log-ratio-v1"
QUARTIC_VERSION = "elementary-domain-quartic-root-v1"
ROOT_RATIONAL_VERSION = "elementary-domain-root-rational-v1"
RATIONAL_VERSION = "elementary-domain-rational-v1"
ARCSIN_VERSION = "elementary-domain-arcsin-affine-v1"
ARCTAN_VERSION = "elementary-domain-arctan-rational-v1"
ARCCOS_VERSION = "elementary-domain-arccos-square-v1"
ARCSIN_SQUARE_VERSION = "elementary-domain-arcsin-square-v1"
ARCCOT_VERSION = "elementary-domain-arccot-affine-v1"
QUADRATIC_RATIONAL_VERSION = "elementary-domain-quadratic-rational-v1"
PIECEWISE_DOMAIN_VERSION = "analysis-piecewise-domain-v1"
LOG_BASIC_VERSION = "analysis-log-fraction-basic-v1"
LOG_ADVANCED_VERSION = "analysis-log-fraction-advanced-v1"
LOG_BASIC_V2_VERSION = "analysis-log-fraction-basic-v2"
LOG_MIDDLE_VERSION = "analysis-log-fraction-middle-v1"
LOG_ADVANCED_V2_VERSION = "analysis-log-fraction-advanced-v2"
ROOT_FRACTION_VERSION = "analysis-root-fraction-v1"
DENROOT_BASIC_VERSION = "analysis-denroot-basic-v1"
DENROOT_ADVANCED_VERSION = "analysis-denroot-advanced-v1"
RATIONAL_THREE_VERSION = "analysis-rational-three-v1"
ARCTAN_MIDDLE_VERSION = "analysis-arctan-fraction-middle-v1"
ARCTAN_ADVANCED_VERSION = "analysis-arctan-fraction-advanced-v1"
PIECEWISE_BASIC_VERSION = "analysis-piecewise-domain-basic-v1"
PIECEWISE_MIDDLE_VERSION = "analysis-piecewise-domain-middle-v1"
ROOT_QUADRATIC_MIDDLE_VERSION = "analysis-root-quadratic-middle-v1"
ROOT_QUADRATIC_ADVANCED_VERSION = "analysis-root-quadratic-advanced-v1"
ARCSIN_AFFINE_MIDDLE_VERSION = "analysis-arcsin-affine-middle-v1"
ARCSIN_AFFINE_ADVANCED_VERSION = "analysis-arcsin-affine-advanced-v1"
QUARTIC_MIDDLE_VERSION = "analysis-quartic-root-middle-v1"
QUARTIC_ADVANCED_VERSION = "analysis-quartic-root-advanced-v1"
ARCCOT_MIDDLE_VERSION = "analysis-arccot-domain-middle-v1"
ARCCOT_ADVANCED_VERSION = "analysis-arccot-domain-advanced-v1"
CANCEL_MIDDLE_VERSION = "analysis-cancel-domain-middle-v1"
ARCSIN_SQUARE_BASIC_VERSION = "analysis-arcsin-square-basic-v1"
ARCSIN_SQUARE_ADVANCED_VERSION = "analysis-arcsin-square-advanced-v1"
ARCCOS_SQUARE_BASIC_VERSION = "analysis-arccos-square-basic-v1"
ARCCOS_SQUARE_ADVANCED_VERSION = "analysis-arccos-square-advanced-v1"
VERSIONS = frozenset(
    {
        VERSION,
        QUOTIENT_VERSION,
        LOG_RATIO_VERSION,
        QUARTIC_VERSION,
        ROOT_RATIONAL_VERSION,
        RATIONAL_VERSION,
        ARCSIN_VERSION,
        ARCTAN_VERSION,
        ARCCOS_VERSION,
        ARCSIN_SQUARE_VERSION,
        ARCCOT_VERSION,
        QUADRATIC_RATIONAL_VERSION,
        PIECEWISE_DOMAIN_VERSION,
        LOG_BASIC_VERSION,
        LOG_ADVANCED_VERSION,
        LOG_BASIC_V2_VERSION,
        LOG_MIDDLE_VERSION,
        LOG_ADVANCED_V2_VERSION,
        ROOT_FRACTION_VERSION,
        DENROOT_BASIC_VERSION,
        DENROOT_ADVANCED_VERSION,
        RATIONAL_THREE_VERSION,
        ARCTAN_MIDDLE_VERSION,
        ARCTAN_ADVANCED_VERSION,
        PIECEWISE_BASIC_VERSION,
        PIECEWISE_MIDDLE_VERSION,
        ROOT_QUADRATIC_MIDDLE_VERSION,
        ROOT_QUADRATIC_ADVANCED_VERSION,
        ARCSIN_AFFINE_MIDDLE_VERSION,
        ARCSIN_AFFINE_ADVANCED_VERSION,
        QUARTIC_MIDDLE_VERSION,
        QUARTIC_ADVANCED_VERSION,
        ARCCOT_MIDDLE_VERSION,
        ARCCOT_ADVANCED_VERSION,
        CANCEL_MIDDLE_VERSION,
        ARCSIN_SQUARE_BASIC_VERSION,
        ARCSIN_SQUARE_ADVANCED_VERSION,
        ARCCOS_SQUARE_BASIC_VERSION,
        ARCCOS_SQUARE_ADVANCED_VERSION,
    }
)


def _diagram(a: int, b: int) -> dict[str, Any]:
    left, right = a - b, a + b
    lo, hi = min(0, left - 1), right + 1

    def curve(start: float, end: float, count: int) -> list[list[float]]:
        points = []
        for i in range(count):
            x = round(start + (end - start) * i / (count - 1), 4)
            y = round(b * b - (x - a) ** 2, 4)
            points.append([x, y])
        return points

    above = curve(left, right, 41)
    whole = curve(lo, left, 16)[:-1] + above + curve(right, hi, 16)[1:]
    margin = max(1, b * b * 0.15)
    lowest = min(b * b - (lo - a) ** 2, b * b - (hi - a) ** 2)
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "title": "Radicand and domain",
            "description": (
                f"The radicand is nonnegative from {left} to {right}. "
                "The highlighted x-axis segment is the domain. Both endpoints are included."
            ),
            "x": [lo, hi],
            "y": [lowest - margin, b * b + margin],
            "xLabel": "x",
            "yLabel": "Radicand",
            "paths": [
                {"label": "Radicand graph", "points": whole, "tone": "given"},
                {"label": "Radicand is nonnegative", "points": above, "tone": "active"},
                {"label": "Allowed x values", "points": [[left, 0], [right, 0]], "tone": "domain"},
            ],
            "points": [
                {"label": str(left), "x": left, "y": 0, "included": True, "tone": "domain"},
                {"label": str(right), "x": right, "y": 0, "included": True, "tone": "domain"},
            ],
        }
    )


def explain(params: ElementaryParams) -> list[dict[str, object]]:
    """Use exact integer inequalities; only plotted coordinates are sampled."""
    a, b = params.a, params.b
    square = rf"(x-{a})^2"
    radicand = rf"{b * b}-{square}"
    return [
        {"say": "Identify the radicand.", "latex": rf"g(x)={radicand}"},
        {
            "say": "The outer exponential accepts every real input.",
            "latex": r"\exp:\mathbb{R}\to(0,\infty)",
            "rules": [
                {
                    "title": "Real exponential",
                    "latex": r"\exp(u)>0\quad\text{for every }u\in\mathbb{R}",
                    "explanation": "The exponential is defined for every real input.",
                }
            ],
        },
        {
            "say": "Only the square root restricts x.",
            "latex": rf"{radicand}\ge 0",
            "rules": [
                {
                    "title": "Square-root domain",
                    "latex": r"\sqrt{u}\in\mathbb{R}\iff u\ge 0",
                    "explanation": (
                        "Zero is allowed because sqrt(0)=0; negative radicands "
                        "have no real square root."
                    ),
                }
            ],
        },
        {"say": "Move the square to the other side.", "latex": rf"{square}\le {b * b}"},
        {
            "say": "Bound the expression inside the square.",
            "latex": rf"-{b}\le x-{a}\le {b}",
            "rules": [
                {
                    "title": "A square bounded by a positive number",
                    "latex": (
                        r"\begin{aligned}"
                        rf"&t^2\le {b * b}\\&\iff -{b}\le t\le {b}"
                        r"\end{aligned}"
                    ),
                    "explanation": f"The distance from zero is at most {b}.",
                }
            ],
        },
        {"say": f"Add {a} throughout.", "latex": rf"{a - b}\le x\le {a + b}"},
        {
            "say": "Read the interval where the radicand is nonnegative.",
            "latex": rf"D_f=[{a - b},{a + b}]",
            "visual": _diagram(a, b),
        },
    ]


def explain_quotient(params: ElementaryParams) -> list[dict[str, object]]:
    """Explain the two real-domain conditions and their intersection."""
    a, b = params.a, params.b
    line = validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Domain on the number line",
            "description": (
                f"From -{a} to {b}. The open point -{a} is excluded. "
                f"The filled point {b} is included."
            ),
            "x": [-a - 1, b + 1],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Domain",
            "paths": [{"label": "Allowed x values", "points": [[-a, 0], [b, 0]], "tone": "domain"}],
            "points": [
                {"label": str(-a), "x": -a, "y": 0, "included": False, "tone": "domain"},
                {"label": str(b), "x": b, "y": 0, "included": True, "tone": "domain"},
            ],
        }
    )
    return [
        {
            "say": "The numerator's square root must be real.",
            "latex": rf"{b}-x\ge 0",
            "rules": [
                {
                    "title": "Square-root domain",
                    "latex": r"\sqrt{u}\in\mathbb{R}\iff u\ge 0",
                    "explanation": "Zero is allowed under a square root.",
                }
            ],
        },
        {"say": "Solve the numerator condition.", "latex": rf"x\le {b}"},
        {
            "say": "The square root in the denominator must be positive.",
            "latex": rf"x+{a}>0",
            "rules": [
                {
                    "title": "Square root in a denominator",
                    "latex": r"\frac{1}{\sqrt{u}}\in\mathbb{R}\iff u>0",
                    "explanation": "The root must be real and nonzero.",
                }
            ],
        },
        {"say": "Solve the denominator condition.", "latex": rf"x>-{a}"},
        {"say": "Both conditions must hold.", "latex": rf"-{a}<x\le {b}"},
        {
            "say": "Mark the domain on the number line.",
            "latex": rf"D_f=(-{a},{b}]",
            "visual": line,
        },
    ]


def explain_log_ratio(params: ElementaryParams) -> list[dict[str, object]]:
    """Find the sign of a rational logarithm argument without symbolic rebuilding."""
    a, b = params.a, params.b
    lo, hi = -b - 2, a + 2
    line = validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Domain on the number line",
            "description": (
                f"x below -{b} or above {a}. Both marked points are excluded. "
                "Arrows continue without end."
            ),
            "x": [lo, hi],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Domain",
            "paths": [
                {
                    "label": f"x below -{b}",
                    "points": [[-b, 0], [lo + 0.25, 0]],
                    "tone": "domain",
                    "arrow": True,
                },
                {
                    "label": f"x above {a}",
                    "points": [[a, 0], [hi - 0.25, 0]],
                    "tone": "domain",
                    "arrow": True,
                },
            ],
            "points": [
                {"label": str(-b), "x": -b, "y": 0, "included": False, "tone": "domain"},
                {"label": str(a), "x": a, "y": 0, "included": False, "tone": "domain"},
            ],
        }
    )
    return [
        {
            "say": "The logarithm's argument must be positive.",
            "latex": rf"\frac{{x-{a}}}{{x+{b}}}>0",
            "rules": [
                {
                    "title": "Logarithm domain",
                    "latex": r"\begin{aligned}&\log(u)\in\mathbb{R}\\&\iff u>0\end{aligned}",
                    "explanation": "A real logarithm requires a positive argument.",
                }
            ],
        },
        {
            "say": f"At x={a}, the argument is 0, so log(0) is undefined. Exclude x={a}.",
            "latex": rf"x={a}",
        },
        {
            "say": f"At x=-{b}, the fraction is undefined. Exclude x=-{b}.",
            "latex": rf"x=-{b}",
        },
        {
            "say": "Require a positive numerator and denominator.",
            "latex": rf"\begin{{aligned}}&x>{a}\\&x>-{b}\end{{aligned}}",
            "rules": [
                {
                    "title": "Sign of a quotient",
                    "latex": (
                        r"\frac{p}{q}>0\iff(p>0\land q>0)\lor(p<0\land q<0),"
                        r"\quad q\ne0"
                    ),
                    "explanation": (
                        "A positive quotient has numerator and denominator with the "
                        "same nonzero sign."
                    ),
                }
            ],
        },
        {
            "say": f"Since -{b}<{a}, both conditions reduce to x>{a}.",
            "latex": r"x>\max(a,-b)=a",
        },
        {
            "say": "Require a negative numerator and denominator.",
            "latex": rf"\begin{{aligned}}&x<{a}\\&x<-{b}\end{{aligned}}",
        },
        {
            "say": f"Since -{b}<{a}, both conditions reduce to x<-{b}.",
            "latex": rf"x<\min(a,-b)=-{b}",
        },
        {
            "say": "Combine both regions to get the domain.",
            "latex": (
                r"\begin{aligned}D_f={}&"
                rf"(-\infty,-{b})\\&\cup({a},\infty)"
                r"\end{aligned}"
            ),
            "visual": line,
        },
    ]


def explain_quartic(params: ElementaryParams) -> list[dict[str, object]]:
    a = params.a
    visual = validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Domain on the number line",
            "description": f"From -{a} to {a}. Both endpoints are included.",
            "x": [-a - 1, a + 1],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Domain",
            "paths": [{"label": "Allowed x values", "points": [[-a, 0], [a, 0]], "tone": "domain"}],
            "points": [
                {"label": str(-a), "x": -a, "y": 0, "included": True, "tone": "domain"},
                {"label": str(a), "x": a, "y": 0, "included": True, "tone": "domain"},
            ],
        }
    )
    return [
        {
            "say": "The expression under the square root must be nonnegative.",
            "latex": rf"{a**4}-x^4\ge 0",
            "rules": [
                {
                    "title": "Square-root domain",
                    "latex": r"\sqrt{u}\in\mathbb{R}\iff u\ge 0",
                    "explanation": "Zero is allowed under a square root.",
                }
            ],
        },
        {"say": "Move the fourth power to the other side.", "latex": rf"x^4\le {a**4}"},
        {
            "say": "Take square roots on both sides.",
            "latex": rf"x^2\le {a**2}",
            "rules": [
                {
                    "title": "Square root of a square",
                    "latex": r"\sqrt{t^2}=|t|",
                    "explanation": "Here t is x squared, which is nonnegative.",
                }
            ],
        },
        {"say": "Take square roots again.", "latex": rf"|x|\le {a}"},
        {"say": "Write the equivalent double inequality.", "latex": rf"-{a}\le x\le {a}"},
        {
            "say": "Include both endpoints in the domain.",
            "latex": rf"D_f=[-{a},{a}]",
            "visual": visual,
        },
    ]


def explain_root_rational(params: ElementaryParams) -> list[dict[str, object]]:
    a, b = params.a, params.b
    visual = validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Domain on the number line",
            "description": (
                f"All x values at most {a}. The filled point {a} is included. "
                "The arrow continues without end."
            ),
            "x": [a - 4, a + 1],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Domain",
            "paths": [
                {
                    "label": "Allowed x values",
                    "points": [[a, 0], [a - 3.75, 0]],
                    "tone": "domain",
                    "arrow": True,
                }
            ],
            "points": [{"label": str(a), "x": a, "y": 0, "included": True, "tone": "domain"}],
        }
    )
    return [
        {
            "say": "Check that the denominator is nonzero.",
            "latex": rf"x^2+{b}>0",
            "rules": [
                {
                    "title": "A square is nonnegative",
                    "latex": r"x^2\ge 0",
                    "explanation": f"Adding {b} makes the denominator positive for every real x.",
                }
            ],
        },
        {
            "say": "The numerator's square root must be real.",
            "latex": rf"{a}-x\ge 0",
            "rules": [
                {
                    "title": "Square-root domain",
                    "latex": r"\sqrt{u}\in\mathbb{R}\iff u\ge 0",
                    "explanation": "Zero is allowed under a square root.",
                }
            ],
        },
        {
            "say": "Subtract and reverse the inequality.",
            "latex": rf"x\le {a}",
            "rules": [
                {
                    "title": "Multiplying by a negative number",
                    "latex": r"\begin{aligned}&p\ge q\\&\iff -p\le -q\end{aligned}",
                    "explanation": "Subtract the constant, then multiply both sides by -1.",
                }
            ],
        },
        {
            "say": "Include the endpoint in the domain.",
            "latex": rf"D_f=(-\infty,{a}]",
            "visual": visual,
        },
    ]


def explain_rational(params: ElementaryParams) -> list[dict[str, object]]:
    a, b = params.a, params.b
    lo, hi = -b - 2, a + 2
    visual = validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Domain on the number line",
            "description": (
                f"All x values except -{b} and {a}. Both marked points are excluded. "
                "Arrows continue without end."
            ),
            "x": [lo, hi],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Domain",
            "paths": [
                {
                    "label": f"x below -{b}",
                    "points": [[-b, 0], [lo + 0.25, 0]],
                    "tone": "domain",
                    "arrow": True,
                },
                {"label": "Between excluded points", "points": [[-b, 0], [a, 0]], "tone": "domain"},
                {
                    "label": f"x above {a}",
                    "points": [[a, 0], [hi - 0.25, 0]],
                    "tone": "domain",
                    "arrow": True,
                },
            ],
            "points": [
                {"label": str(-b), "x": -b, "y": 0, "included": False, "tone": "domain"},
                {"label": str(a), "x": a, "y": 0, "included": False, "tone": "domain"},
            ],
        }
    )
    return [
        {
            "say": "The denominator must be nonzero.",
            "latex": rf"(x-{a})(x+{b})\ne 0",
            "rules": [
                {
                    "title": "Division by zero",
                    "latex": r"q\ne 0",
                    "explanation": "Exclude every value that makes the original denominator zero.",
                }
            ],
        },
        {
            "say": "Find when the first factor is zero.",
            "latex": rf"\begin{{aligned}}&x-{a}=0\\&\iff x={a}\end{{aligned}}",
        },
        {
            "say": "Find when the second factor is zero.",
            "latex": rf"\begin{{aligned}}&x+{b}=0\\&\iff x=-{b}\end{{aligned}}",
        },
        {"say": "Exclude both values.", "latex": rf"x\ne -{b},\quad x\ne {a}"},
        {
            "say": "Write the complete domain.",
            "latex": rf"D_f=\mathbb{{R}}\setminus\{{-{b},{a}\}}",
            "visual": visual,
        },
    ]


def explain_arcsin_affine(params: ElementaryParams) -> list[dict[str, object]]:
    a, b = params.a, params.b
    left, right = Fraction(b - 1, a), Fraction(b + 1, a)
    linear = "x" if a == 1 else rf"{a}x"

    def tex(value: Fraction) -> str:
        if value.denominator == 1:
            return str(value.numerator)
        return rf"\frac{{{value.numerator}}}{{{value.denominator}}}"

    visual = validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Domain on the number line",
            "description": f"From {left} to {right}. Both endpoints are included.",
            "x": [float(left) - 1, float(right) + 1],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Domain",
            "paths": [
                {
                    "label": "Allowed x values",
                    "points": [[float(left), 0], [float(right), 0]],
                    "tone": "domain",
                }
            ],
            "points": [
                {"label": str(left), "x": float(left), "y": 0, "included": True, "tone": "domain"},
                {
                    "label": str(right),
                    "x": float(right),
                    "y": 0,
                    "included": True,
                    "tone": "domain",
                },
            ],
        }
    )
    steps: list[dict[str, object]] = [
        {
            "say": "The arcsine input must be between -1 and 1.",
            "latex": rf"-1\le {linear}-{b}\le 1",
            "rules": [
                {
                    "title": "Arcsine domain",
                    "latex": r"-1\le u\le 1",
                    "explanation": "Both endpoints are allowed.",
                }
            ],
        },
        {
            "say": (
                f"Add {b} throughout; x is now isolated." if a == 1 else f"Add {b} throughout."
            ),
            "latex": rf"{b - 1}\le {linear}\le {b + 1}",
        },
    ]
    if a > 1:
        steps.append(
            {
                "say": f"Divide throughout by {a}.",
                "latex": rf"{tex(left)}\le x\le {tex(right)}",
                "rules": [
                    {
                        "title": "Dividing an inequality",
                        "latex": rf"{a}>0",
                        "explanation": "The inequality signs stay in the same direction.",
                    }
                ],
            }
        )
    steps.append(
        {
            "say": "Include both endpoints in the domain.",
            "latex": rf"D_f=[{tex(left)},{tex(right)}]",
            "visual": visual,
        }
    )
    return steps


def explain_arctan_rational(params: ElementaryParams) -> list[dict[str, object]]:
    a = params.a
    visual = validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Domain on the number line",
            "description": (
                f"All x values except {a}. The open point is excluded. Arrows continue without end."
            ),
            "x": [a - 3, a + 3],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Domain",
            "paths": [
                {
                    "label": f"x below {a}",
                    "points": [[a, 0], [a - 2.75, 0]],
                    "tone": "domain",
                    "arrow": True,
                },
                {
                    "label": f"x above {a}",
                    "points": [[a, 0], [a + 2.75, 0]],
                    "tone": "domain",
                    "arrow": True,
                },
            ],
            "points": [{"label": str(a), "x": a, "y": 0, "included": False, "tone": "domain"}],
        }
    )
    return [
        {
            "say": "Arctangent accepts every real input.",
            "latex": r"\operatorname{arctan}:\mathbb{R}\to\mathbb{R}",
            "rules": [
                {
                    "title": "Arctangent domain",
                    "latex": r"D_{\arctan}=\mathbb{R}",
                    "explanation": "Every real number can be used as its input.",
                }
            ],
        },
        {
            "say": "The denominator must be nonzero.",
            "latex": rf"x-{a}\ne 0",
            "rules": [
                {
                    "title": "Division by zero",
                    "latex": r"q\ne 0",
                    "explanation": "A fraction is undefined when its denominator is zero.",
                }
            ],
        },
        {"say": "Exclude the zero of the denominator.", "latex": rf"x\ne {a}"},
        {
            "say": "Write the complete domain.",
            "latex": rf"D_f=\mathbb{{R}}\setminus\{{{a}\}}",
            "visual": visual,
        },
    ]


def explain_arccos_square(params: ElementaryParams) -> list[dict[str, object]]:
    a, v = params.a, params.variant
    q = Fraction(v + 1, 8)
    bound = 1 - q
    q_tex = rf"\frac{{{q.numerator}}}{{{q.denominator}}}"
    bound_tex = rf"\frac{{{bound.numerator}}}{{{bound.denominator}}}"
    radius_tex = (
        r"\frac{\sqrt{14}}{4}",
        r"\frac{\sqrt{3}}{2}",
        r"\frac{\sqrt{10}}{4}",
        r"\frac{\sqrt{2}}{2}",
        r"\frac{\sqrt{6}}{4}",
        r"\frac{1}{2}",
    )[v]
    radius_text = ("sqrt(14)/4", "sqrt(3)/2", "sqrt(10)/4", "sqrt(2)/2", "sqrt(6)/4", "1/2")[v]
    radius = sqrt(float(bound))
    left, right = a - radius, a + radius
    visual = validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Domain on the number line",
            "description": (
                f"Left endpoint L = {a}-{radius_text}. Right endpoint R = {a}+{radius_text}. "
                "Both endpoints are included."
            ),
            "x": [a - 1.5, a + 1.5],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Domain",
            "paths": [
                {"label": "Allowed x values", "points": [[left, 0], [right, 0]], "tone": "domain"}
            ],
            "points": [
                {
                    "label": "L",
                    "x": left,
                    "y": 0,
                    "included": True,
                    "tone": "domain",
                },
                {
                    "label": "R",
                    "x": right,
                    "y": 0,
                    "included": True,
                    "tone": "domain",
                },
            ],
        }
    )
    return [
        {
            "say": "The arccosine input must lie between -1 and 1.",
            "latex": rf"-1\le (x-{a})^2+{q_tex}\le 1",
            "rules": [
                {
                    "title": "Arccosine domain",
                    "latex": r"-1\le u\le 1",
                    "explanation": "Both endpoints are allowed.",
                }
            ],
        },
        {"say": "The lower bound holds automatically.", "latex": rf"(x-{a})^2+{q_tex}\ge 0>-1"},
        {
            "say": "Subtract the constant from the upper bound.",
            "latex": rf"(x-{a})^2\le {bound_tex}",
        },
        {
            "say": "Take both sides of the square bound.",
            "latex": rf"-{radius_tex}\le x-{a}\le {radius_tex}",
            "rules": [
                {
                    "title": "Square bound",
                    "latex": r"t^2\le r^2\iff -r\le t\le r\quad(r\ge0)",
                    "explanation": "The distance from zero is at most the positive square root.",
                }
            ],
        },
        {"say": f"Add {a} throughout.", "latex": rf"{a}-{radius_tex}\le x\le {a}+{radius_tex}"},
        {
            "say": "Include both endpoints in the domain.",
            "latex": rf"D_f=[{a}-{radius_tex},{a}+{radius_tex}]",
            "visual": visual,
        },
    ]


def explain_arcsin_square(params: ElementaryParams) -> list[dict[str, object]]:
    a = params.a
    lower, upper = a - 1, a + 1
    roots_tex = ("0", "1", r"\sqrt{2}", r"\sqrt{3}", "2", r"\sqrt{5}")
    roots_text = ("0", "1", "sqrt(2)", "sqrt(3)", "2", "sqrt(5)")
    lo, hi = roots_tex[lower], roots_tex[upper]
    negative_lo = "0" if lower == 0 else f"-{lo}"
    left, right = sqrt(lower), sqrt(upper)
    if lower == 0:
        endpoints = [(-right, "A"), (right, "B")]
        intervals = [[-right, right]]
        path_labels = ["Allowed x values"]
        description = (
            f"A = -{roots_text[upper]}. B = {roots_text[upper]}. Both endpoints are included."
        )
        result = rf"D_f=[-{hi},{hi}]"
        final_say = "The intervals meet at zero. Write their union."
    else:
        endpoints = [(-right, "A"), (-left, "B"), (left, "C"), (right, "D")]
        intervals = [[-right, -left], [left, right]]
        path_labels = ["Negative interval", "Positive interval"]
        description = (
            f"A = -{roots_text[upper]}. B = -{roots_text[lower]}. "
            f"C = {roots_text[lower]}. D = {roots_text[upper]}. All endpoints are included."
        )
        result = r"\begin{aligned}D_f={}&" + rf"[-{hi},-{lo}]\\&\cup[{lo},{hi}]" + r"\end{aligned}"
        final_say = "Join the two closed intervals."
    visual = validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Domain on the number line",
            "description": description,
            "x": [-right - 1, right + 1],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Domain",
            "paths": [
                {"label": label, "points": [[start, 0], [end, 0]], "tone": "domain"}
                for (start, end), label in zip(intervals, path_labels, strict=True)
            ],
            "points": [
                {"label": label, "x": x, "y": 0, "included": True, "tone": "domain"}
                for x, label in endpoints
            ],
        }
    )
    return [
        {
            "say": "The arcsine input must lie between -1 and 1.",
            "latex": rf"-1\le x^2-{a}\le 1",
            "rules": [
                {
                    "title": "Arcsine domain",
                    "latex": r"-1\le u\le 1",
                    "explanation": "Both endpoints are allowed.",
                }
            ],
        },
        {"say": f"Add {a} throughout.", "latex": rf"{lower}\le x^2\le {upper}"},
        {
            "say": "Convert the square bounds to distance from zero.",
            "latex": rf"{lo}\le |x|\le {hi}",
            "rules": [
                {
                    "title": "Square and absolute value",
                    "latex": r"\sqrt{x^2}=|x|",
                    "explanation": "A square has the same value for opposite numbers.",
                }
            ],
        },
        {"say": "Find the nonpositive side.", "latex": rf"-{hi}\le x\le {negative_lo}"},
        {"say": "Find the nonnegative side.", "latex": rf"{lo}\le x\le {hi}"},
        {"say": final_say, "latex": result, "visual": visual},
    ]


def _two_rays(center: int, excluded: bool) -> dict[str, Any]:
    description = (
        f"All x values except {center}. The open point is excluded. Arrows continue without end."
        if excluded
        else "Every real x value is allowed. Arrows continue without end."
    )
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Domain on the number line",
            "description": description,
            "x": [center - 3, center + 3],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Domain",
            "paths": [
                {
                    "label": "Values to the left",
                    "points": [[center, 0], [center - 2.75, 0]],
                    "tone": "domain",
                    "arrow": True,
                },
                {
                    "label": "Values to the right",
                    "points": [[center, 0], [center + 2.75, 0]],
                    "tone": "domain",
                    "arrow": True,
                },
            ],
            "points": [
                {"label": str(center), "x": center, "y": 0, "included": False, "tone": "domain"}
            ]
            if excluded
            else [],
        }
    )


def explain_arccot_affine(params: ElementaryParams) -> list[dict[str, object]]:
    a, b = params.a, params.b
    return [
        {
            "say": "The linear expression is real for every real x.",
            "latex": rf"x\in\mathbb{{R}}\Rightarrow {a}x+{b}\in\mathbb{{R}}",
        },
        {
            "say": "Arccotangent accepts every real input.",
            "latex": r"D_{\operatorname{arccot}}=\mathbb{R}",
            "rules": [
                {
                    "title": "Arccotangent domain",
                    "latex": r"\operatorname{arccot}:\mathbb{R}\to(0,\pi)",
                    "explanation": "The input may be any real number.",
                }
            ],
        },
        {
            "say": "The domain contains all real numbers.",
            "latex": r"D_f=\mathbb{R}",
            "visual": _two_rays(0, False),
        },
    ]


def explain_quadratic_rational(params: ElementaryParams) -> list[dict[str, object]]:
    a, b = params.a, params.b
    sign = 1 if params.variant % 2 else -1
    exclusion = -sign * b
    operator = "+" if sign == 1 else "-"
    steps: list[dict[str, object]] = [
        {
            "say": "The original denominator must be nonzero.",
            "latex": rf"x{operator}{b}\ne 0",
            "rules": [
                {
                    "title": "Division by zero",
                    "latex": r"q\ne0",
                    "explanation": "A fraction is undefined when its denominator is zero.",
                }
            ],
        },
        {"say": "Exclude the zero of the denominator.", "latex": rf"x\ne {exclusion}"},
    ]
    if a == b:
        steps.append(
            {
                "say": "The common factor cancels only where the original fraction is defined.",
                "latex": rf"\frac{{x(x{operator}{a})}}{{x{operator}{b}}}=x\quad(x\ne {exclusion})",
                "rules": [
                    {
                        "title": "Cancellation",
                        "latex": r"\frac{uv}{v}=u\quad(v\ne 0)",
                        "explanation": "Cancellation cannot restore an excluded input.",
                    }
                ],
            }
        )
    else:
        steps.append(
            {
                "say": "The numerator is a polynomial and adds no restriction.",
                "latex": rf"x(x{operator}{a})\in\mathbb{{R}}\quad(x\in\mathbb{{R}})",
            }
        )
    steps.append(
        {
            "say": "Write the complete domain.",
            "latex": rf"D_f=\mathbb{{R}}\setminus\{{{exclusion}\}}",
            "visual": _two_rays(exclusion, True),
        }
    )
    return steps


def explain_piecewise_domain(params: PiecewiseDomainParams) -> list[dict[str, object]]:
    a, b = params.a, params.b
    left = rf"[{a},0)" if a < 0 else r"\varnothing"
    right = (rf"[0,{b}]" if b > 0 else r"\{0\}") if b >= 0 else r"\varnothing"
    if a < 0 and b >= 0:
        result, start, end, end_closed = rf"[{a},{b}]", a, b, True
    elif a < 0:
        result, start, end, end_closed = left, a, 0, False
    elif b >= 0:
        result, start, end, end_closed = right, 0, b, True
    else:
        result, start, end, end_closed = r"\varnothing", 0, 0, False
    paths: list[dict[str, object]] = []
    points: list[dict[str, object]] = []
    if result == r"\varnothing":
        description = "Neither branch has an allowed x value. The domain is empty."
        paths.append({"label": "Number line", "points": [[-3.5, 0], [3.5, 0]], "tone": "given"})
    elif start == end:
        description = "Only x = 0 is allowed. The filled point is included."
        points.append({"label": "0", "x": 0, "y": 0, "included": True, "tone": "domain"})
    else:
        description = "The marked interval is allowed. " + (
            "Both endpoints are included." if end_closed else "The right endpoint is excluded."
        )
        paths.append(
            {"label": "Allowed x values", "points": [[start, 0], [end, 0]], "tone": "domain"}
        )
        points = [
            {"label": str(start), "x": start, "y": 0, "included": True, "tone": "domain"},
            {"label": str(end), "x": end, "y": 0, "included": end_closed, "tone": "domain"},
        ]
    visual = validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Domain on the number line",
            "description": description,
            "x": [-4, 4],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Domain",
            "paths": paths,
            "points": points,
        }
    )
    return [
        {
            "say": "For the first branch, the square root must be real.",
            "latex": rf"x-({a})\ge0\iff x\ge {a}",
            "rules": [
                {
                    "title": "Square-root domain",
                    "latex": r"\sqrt{u}\in\mathbb{R}\iff u\ge0",
                    "explanation": "A real square root needs a nonnegative input.",
                }
            ],
        },
        {
            "say": "Keep only inputs where the first branch applies.",
            "latex": rf"\{{x:x\ge {a}\}}\cap(-\infty,0)={left}",
        },
        {
            "say": "For the second branch, the square root must be real.",
            "latex": rf"({b})-x\ge0\iff x\le {b}",
        },
        {
            "say": "Keep only inputs where the second branch applies.",
            "latex": rf"[0,\infty)\cap\{{x:x\le {b}\}}={right}",
        },
        {
            "say": "Join the allowed inputs from both branches.",
            "latex": rf"D_f={result}",
            "visual": visual,
        },
    ]


def explain_log_fraction_basic(params: LogFractionParams) -> list[dict[str, object]]:
    a = params.a
    visual = validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Domain on the number line",
            "description": (
                f"Values greater than {a} are allowed. The endpoint is excluded. "
                "The arrow continues without end."
            ),
            "x": [a - 2, a + 3],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Domain",
            "paths": [
                {
                    "label": "Allowed x values",
                    "points": [[a, 0], [a + 2.75, 0]],
                    "tone": "domain",
                    "arrow": True,
                }
            ],
            "points": [{"label": str(a), "x": a, "y": 0, "included": False, "tone": "domain"}],
        }
    )
    return [
        {
            "say": "The logarithm argument must be positive.",
            "latex": rf"\frac{{1}}{{x-{a}}}>0",
            "rules": [
                {
                    "title": "Logarithm domain",
                    "latex": r"\log(u)\in\mathbb{R}\iff u>0",
                    "explanation": "A real logarithm needs a positive input.",
                }
            ],
        },
        {
            "say": "The numerator is positive, so the denominator must be positive.",
            "latex": rf"x-{a}>0",
            "rules": [
                {
                    "title": "Sign of a fraction",
                    "latex": r"\frac{1}{u}>0\iff u>0",
                    "explanation": "This condition also excludes division by zero.",
                }
            ],
        },
        {"say": f"Add {a} to both sides.", "latex": rf"x>{a}"},
        {"say": "Write the complete domain.", "latex": rf"D_f=({a},\infty)", "visual": visual},
    ]


def explain_log_fraction_advanced(params: LogFractionParams) -> list[dict[str, object]]:
    a, b, c = params.a, params.b, params.a + params.d
    log_steps = explain_log_ratio(params)  # type: ignore[arg-type]
    log_steps[-1] = {
        "say": "Combine the logarithm conditions.",
        "latex": r"\begin{aligned}D_{\log}={}&"
        + rf"(-\infty,-{b})\\&\cup({a},\infty)"
        + r"\end{aligned}",
    }
    visual = validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Domain on the number line",
            "description": (
                f"Values below -{b} or above {a} up to {c} are allowed. "
                f"Only endpoint {c} is included."
            ),
            "x": [-b - 2, c + 1],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Domain",
            "paths": [
                {
                    "label": "Left interval",
                    "points": [[-b, 0], [-b - 1.75, 0]],
                    "tone": "domain",
                    "arrow": True,
                },
                {"label": "Right interval", "points": [[a, 0], [c, 0]], "tone": "domain"},
            ],
            "points": [
                {"label": str(-b), "x": -b, "y": 0, "included": False, "tone": "domain"},
                {"label": str(a), "x": a, "y": 0, "included": False, "tone": "domain"},
                {"label": str(c), "x": c, "y": 0, "included": True, "tone": "domain"},
            ],
        }
    )
    return log_steps + [
        {
            "say": "The square-root input must be nonnegative.",
            "latex": rf"{c}-x\ge0",
            "rules": [
                {
                    "title": "Square-root domain",
                    "latex": r"\sqrt{u}\in\mathbb{R}\iff u\ge0",
                    "explanation": "Zero is allowed under a square root.",
                }
            ],
        },
        {"say": "Solve the square-root condition.", "latex": rf"x\le {c}"},
        {
            "say": "Intersect both conditions. Include the square-root endpoint.",
            "latex": r"\begin{aligned}D_f={}&"
            + rf"(-\infty,-{b})\\&\cup({a},{c}]"
            + r"\end{aligned}",
            "visual": visual,
        },
    ]


def explain_root_fraction(params: RootFractionParams) -> list[dict[str, object]]:
    a, b = params.a, params.b
    visual = validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Domain on the number line",
            "description": (
                f"Values below -{b} or at least {a} are allowed. Only {a} is included."
            ),
            "x": [-b - 2, a + 2],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Domain",
            "paths": [
                {
                    "label": "Left interval",
                    "points": [[-b, 0], [-b - 1.75, 0]],
                    "tone": "domain",
                    "arrow": True,
                },
                {
                    "label": "Right interval",
                    "points": [[a, 0], [a + 1.75, 0]],
                    "tone": "domain",
                    "arrow": True,
                },
            ],
            "points": [
                {"label": str(-b), "x": -b, "y": 0, "included": False, "tone": "domain"},
                {"label": str(a), "x": a, "y": 0, "included": True, "tone": "domain"},
            ],
        }
    )
    return [
        {
            "say": "The fraction under the square root must be nonnegative.",
            "latex": rf"\frac{{x-{a}}}{{x+{b}}}\ge0",
            "rules": [
                {
                    "title": "Square-root domain",
                    "latex": r"\sqrt{u}\in\mathbb{R}\iff u\ge0",
                    "explanation": "Zero is allowed under a square root.",
                }
            ],
        },
        {"say": "The denominator must also be nonzero.", "latex": rf"x\ne -{b}"},
        {"say": "The numerator is zero at this point.", "latex": rf"x={a}"},
        {
            "say": "First, make both numerator and denominator positive.",
            "latex": rf"\begin{{aligned}}&x>{a}\\&x>-{b}\end{{aligned}}",
            "rules": [
                {
                    "title": "Sign of a quotient",
                    "latex": r"\frac{p}{q}>0\quad(q\ne0)",
                    "explanation": "Both parts of a positive quotient have the same sign.",
                }
            ],
        },
        {"say": "Intersect these conditions.", "latex": rf"x>{a}"},
        {
            "say": "Next, make both numerator and denominator negative.",
            "latex": rf"\begin{{aligned}}&x<{a}\\&x<-{b}\end{{aligned}}",
        },
        {"say": "Intersect these conditions.", "latex": rf"x<-{b}"},
        {
            "say": "Include the numerator zero. Exclude the denominator zero.",
            "latex": rf"x={a}\text{{ allowed}},\quad x=-{b}\text{{ excluded}}",
        },
        {
            "say": "Join the allowed regions.",
            "latex": r"\begin{aligned}D_f={}&"
            + rf"(-\infty,-{b})\\&\cup[{a},\infty)"
            + r"\end{aligned}",
            "visual": visual,
        },
    ]


def explain_denroot_basic(params: DenominatorRootParams) -> list[dict[str, object]]:
    a = params.a
    line = validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Domain on the number line",
            "description": (
                f"Values greater than {a} are allowed. The endpoint is excluded. "
                "The arrow continues without end."
            ),
            "x": [a - 2, a + 3],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Domain",
            "paths": [
                {
                    "label": "Allowed x values",
                    "points": [[a, 0], [a + 2.75, 0]],
                    "tone": "domain",
                    "arrow": True,
                }
            ],
            "points": [{"label": str(a), "x": a, "y": 0, "included": False, "tone": "domain"}],
        }
    )
    return [
        {
            "say": "The denominator square root must be real and nonzero.",
            "latex": rf"x-{a}>0",
            "rules": [
                {
                    "title": "Square root in a denominator",
                    "latex": r"\sqrt{u}\in\mathbb{R}\setminus\{0\}\iff u>0",
                    "explanation": (
                        "A negative input has no real square root. Zero makes the denominator zero."
                    ),
                }
            ],
        },
        {"say": f"Add {a} to both sides.", "latex": rf"x>{a}"},
        {"say": "Write the complete domain.", "latex": rf"D_f=({a},\infty)", "visual": line},
    ]


def explain_denroot_advanced(params: DenominatorRootParams) -> list[dict[str, object]]:
    steps = explain_log_ratio(params)  # type: ignore[arg-type]
    steps[0] = {
        "say": "The denominator square root must be real and nonzero.",
        "latex": rf"\frac{{x-{params.a}}}{{x+{params.b}}}>0",
        "rules": [
            {
                "title": "Square root in a denominator",
                "latex": r"\sqrt{u}\in\mathbb{R}\setminus\{0\}\iff u>0",
                "explanation": "The radicand must be positive, and the fraction must be defined.",
            }
        ],
    }
    steps[1] = {
        "say": (
            f"At x = {params.a}, the radicand is 0, so the denominator is 0 "
            f"and x = {params.a} is excluded."
        ),
        "latex": rf"x={params.a}",
    }
    steps[2] = {
        "say": (f"At x = -{params.b}, the fraction is undefined, so x = -{params.b} is excluded."),
        "latex": rf"x=-{params.b}",
    }
    return steps


def explain_rational_three(params: RationalThreeParams) -> list[dict[str, object]]:
    a, b, c = params.a, params.b, params.a + params.d
    graph = validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Domain on the number line",
            "description": f"All x values except -{b}, {a} and {c}. Marked points are excluded.",
            "x": [-b - 2, c + 2],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Domain",
            "paths": [
                {
                    "label": "Left ray",
                    "points": [[-b, 0], [-b - 1.75, 0]],
                    "tone": "domain",
                    "arrow": True,
                },
                {"label": "First interval", "points": [[-b, 0], [a, 0]], "tone": "domain"},
                {"label": "Second interval", "points": [[a, 0], [c, 0]], "tone": "domain"},
                {
                    "label": "Right ray",
                    "points": [[c, 0], [c + 1.75, 0]],
                    "tone": "domain",
                    "arrow": True,
                },
            ],
            "points": [
                {"label": str(x), "x": x, "y": 0, "included": False, "tone": "domain"}
                for x in (-b, a, c)
            ],
        }
    )
    return [
        {
            "say": "The original denominator must be nonzero.",
            "latex": rf"(x-{a})(x+{b})(x-{c})\ne0",
            "rules": [
                {
                    "title": "Division by zero",
                    "latex": r"q\ne0",
                    "explanation": "A fraction is undefined when its denominator is zero.",
                }
            ],
        },
        {
            "say": "Find the zero of each denominator factor.",
            "latex": rf"x={a},\quad x=-{b},\quad x={c}",
        },
        {
            "say": "The common factor cancels only where the original fraction is defined.",
            "latex": rf"\frac{{x(x-{a})}}{{(x-{a})(x+{b})(x-{c})}}=\frac{{x}}{{(x+{b})(x-{c})}}",
            "rules": [
                {
                    "title": "Cancellation",
                    "latex": r"\frac{uv}{v}=u\quad(v\ne0)",
                    "explanation": "A cancelled factor cannot restore an excluded input.",
                }
            ],
        },
        {"say": f"Keep the exclusion x = {a}, even after cancellation.", "latex": rf"x\ne {a}"},
        {
            "say": "Exclude all three original denominator zeros.",
            "latex": rf"D_f=\mathbb{{R}}\setminus\{{-{b},{a},{c}\}}",
            "visual": graph,
        },
    ]


def explain_arctan_middle(params: ArctanDomainParams) -> list[dict[str, object]]:
    a, b = params.a, params.b
    if a < b:
        result = r"\begin{aligned}D_f={}&" + rf"(-\infty,{a})\\&\cup({a},{b}]" + r"\end{aligned}"
        paths = [
            {
                "label": "Left interval",
                "points": [[a, 0], [-2, 0]],
                "tone": "domain",
                "arrow": True,
            },
            {"label": "Right interval", "points": [[a, 0], [b, 0]], "tone": "domain"},
        ]
        points = [
            {"label": str(a), "x": a, "y": 0, "included": False, "tone": "domain"},
            {"label": str(b), "x": b, "y": 0, "included": True, "tone": "domain"},
        ]
        description = f"Values at most {b} except {a}. Point {a} is excluded and {b} is included."
    else:
        result = rf"D_f=(-\infty,{b}{')' if a == b else ']'}"
        paths = [
            {
                "label": "Allowed x values",
                "points": [[b, 0], [-2, 0]],
                "tone": "domain",
                "arrow": True,
            }
        ]
        points = [{"label": str(b), "x": b, "y": 0, "included": a != b, "tone": "domain"}]
        description = (
            f"Values below {b} are allowed. Endpoint {b} is excluded."
            if a == b
            else f"Values at most {b} are allowed. Endpoint {b} is included."
        )
    graph = validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Domain on the number line",
            "description": description,
            "x": [-2.25, max(a, b) + 1],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Domain",
            "paths": paths,
            "points": points,
        }
    )
    return [
        {
            "say": "Arctangent accepts every real input.",
            "latex": r"D_{\arctan}=\mathbb{R}",
            "rules": [
                {
                    "title": "Arctangent domain",
                    "latex": r"D_{\arctan}=\mathbb{R}",
                    "explanation": "First make sure the input expression is real.",
                }
            ],
        },
        {
            "say": "The square-root input must be nonnegative.",
            "latex": rf"{b}-x\ge0\iff x\le {b}",
            "rules": [
                {
                    "title": "Square-root domain",
                    "latex": r"\sqrt{u}\in\mathbb{R}\iff u\ge0",
                    "explanation": "The square root is defined at zero.",
                }
            ],
        },
        {"say": "The denominator must be nonzero.", "latex": rf"x-{a}\ne0\iff x\ne {a}"},
        {"say": "Intersect the conditions for the input.", "latex": result, "visual": graph},
    ]


def explain_arctan_advanced(params: ArctanDomainParams) -> list[dict[str, object]]:
    root_steps = explain_root_fraction(params)  # type: ignore[arg-type]
    intro: dict[str, object] = {
        "say": "Arctangent accepts every real input.",
        "latex": r"D_{\arctan}=\mathbb{R}",
        "rules": [
            {
                "title": "Arctangent domain",
                "latex": r"D_{\arctan}=\mathbb{R}",
                "explanation": "First find where its square-root input is real.",
            }
        ],
    }
    return [intro, *root_steps]


def explain_piecewise_level(params: PiecewiseLevelParams, middle: bool) -> list[dict[str, object]]:
    a, b = params.a, params.b
    start = min(a, 0)
    left = rf"[{a},0)" if a < 0 else r"\varnothing"
    result = (
        r"\begin{aligned}D_f={}&" + rf"[{start},{b})\\&\cup({b},\infty)" + r"\end{aligned}"
        if middle
        else rf"D_f=[{start},\infty)"
    )
    if middle:
        paths = [
            {"label": "First interval", "points": [[start, 0], [b, 0]], "tone": "domain"},
            {
                "label": "Right ray",
                "points": [[b, 0], [b + 2.75, 0]],
                "tone": "domain",
                "arrow": True,
            },
        ]
        points = [
            {"label": str(start), "x": start, "y": 0, "included": True, "tone": "domain"},
            {"label": str(b), "x": b, "y": 0, "included": False, "tone": "domain"},
        ]
        description = f"From {start}, except {b}. {start} is included and {b} is excluded."
    else:
        paths = [
            {
                "label": "Allowed x values",
                "points": [[start, 0], [b + 2.75, 0]],
                "tone": "domain",
                "arrow": True,
            }
        ]
        points = [{"label": str(start), "x": start, "y": 0, "included": True, "tone": "domain"}]
        description = f"From {start} onward. The endpoint is included. The arrow continues."
    graph = validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Domain on the number line",
            "description": description,
            "x": [start - 1, b + 3],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Domain",
            "paths": paths,
            "points": points,
        }
    )
    steps: list[dict[str, object]] = [
        {
            "say": "The first branch needs a real square root.",
            "latex": rf"x-({a})\ge0\iff x\ge {a}",
            "rules": [
                {
                    "title": "Square-root domain",
                    "latex": r"\sqrt{u}\in\mathbb{R}\iff u\ge0",
                    "explanation": "A real square root needs a nonnegative input.",
                }
            ],
        },
        {
            "say": "Intersect with the first branch condition.",
            "latex": rf"\{{x:x\ge {a}\}}\cap(-\infty,0)={left}",
        },
    ]
    if middle:
        steps.append(
            {
                "say": "The second branch denominator must be nonzero.",
                "latex": rf"x\ne {b}",
                "rules": [
                    {
                        "title": "Division by zero",
                        "latex": r"q\ne0",
                        "explanation": "A fraction is undefined when its denominator is zero.",
                    }
                ],
            }
        )
        steps.append(
            {
                "say": "Apply the second branch condition.",
                "latex": r"\begin{aligned}&x\ge0\\&" + rf"x\ne {b}\end{{aligned}}",
            }
        )
    else:
        steps.append(
            {
                "say": "The polynomial is defined throughout the second branch.",
                "latex": r"x\in[0,\infty)",
            }
        )
    steps.append(
        {"say": "Join the allowed inputs from both branches.", "latex": result, "visual": graph}
    )
    return steps


def explain_root_quadratic(params: RootQuadraticParams, advanced: bool) -> list[dict[str, object]]:
    a, b = params.a, params.b
    paths: list[dict[str, object]] = [
        {"label": "Left ray", "points": [[-b, 0], [-b - 1.75, 0]], "tone": "domain", "arrow": True}
    ]
    points: list[dict[str, object]] = [
        {"label": str(-b), "x": -b, "y": 0, "included": False, "tone": "domain"}
    ]
    if advanced:
        if b > a:
            paths.append({"label": "Middle interval", "points": [[a, 0], [b, 0]], "tone": "domain"})
            paths.append(
                {
                    "label": "Right ray",
                    "points": [[b, 0], [b + 1.75, 0]],
                    "tone": "domain",
                    "arrow": True,
                }
            )
            points.extend(
                [
                    {"label": str(a), "x": a, "y": 0, "included": True, "tone": "domain"},
                    {"label": str(b), "x": b, "y": 0, "included": False, "tone": "domain"},
                ]
            )
        else:
            paths.append(
                {
                    "label": "Right ray",
                    "points": [[a, 0], [a + 1.75, 0]],
                    "tone": "domain",
                    "arrow": True,
                }
            )
            points.append({"label": str(a), "x": a, "y": 0, "included": a != b, "tone": "domain"})
        right = (
            rf"[{a},{b})\\&\cup({b},\infty)" if b > a else rf"{'(' if b == a else '['}{a},\infty)"
        )
        final = r"\begin{aligned}D_f={}&" + rf"(-\infty,-{b})\\&\cup{right}" + r"\end{aligned}"
        steps = explain_root_fraction(params)  # type: ignore[arg-type]
        steps[-1] = {
            "say": "Combine the square-root conditions.",
            "latex": r"\begin{aligned}D_{\mathrm{root}}={}&"
            + rf"(-\infty,-{b})\\&\cup[{a},\infty)"
            + r"\end{aligned}",
        }
    else:
        end = min(a, b)
        paths.append({"label": "Middle interval", "points": [[-b, 0], [end, 0]], "tone": "domain"})
        if b < a:
            paths.append({"label": "Right interval", "points": [[b, 0], [a, 0]], "tone": "domain"})
            points.extend(
                [
                    {"label": str(b), "x": b, "y": 0, "included": False, "tone": "domain"},
                    {"label": str(a), "x": a, "y": 0, "included": True, "tone": "domain"},
                ]
            )
        else:
            points.append({"label": str(a), "x": a, "y": 0, "included": a != b, "tone": "domain"})
        right = rf"(-{b},{b})\\&\cup({b},{a}]" if b < a else rf"(-{b},{a}{')' if a == b else ']'}"
        final = r"\begin{aligned}D_f={}&" + rf"(-\infty,-{b})\\&\cup{right}" + r"\end{aligned}"
        steps = [
            {
                "say": "The square-root input must be nonnegative.",
                "latex": rf"{a}-x\ge0\iff x\le {a}",
                "rules": [
                    {
                        "title": "Square-root domain",
                        "latex": r"\sqrt{u}\in\mathbb{R}\iff u\ge0",
                        "explanation": "The square root is defined at zero.",
                    }
                ],
            }
        ]
    steps.extend(
        [
            {
                "say": "Factor the denominator and exclude its zeros.",
                "latex": rf"x^2-{b * b}=(x-{b})(x+{b})",
                "rules": [
                    {
                        "title": "Division by zero",
                        "latex": r"q\ne0",
                        "explanation": "A fraction is undefined when its denominator is zero.",
                    }
                ],
            },
            {"say": "Both denominator zeros are forbidden.", "latex": rf"x\ne -{b},\quad x\ne {b}"},
        ]
    )
    graph = validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Domain on the number line",
            "description": "Open points are excluded. Filled points are included.",
            "x": [-b - 2, max(a, b) + 2],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Domain",
            "paths": paths,
            "points": points,
        }
    )
    steps.append(
        {
            "say": "Intersect the square-root and denominator conditions.",
            "latex": final,
            "visual": graph,
        }
    )
    return steps


def explain_arcsin_affine_level(
    params: ArcsinAffineParams, advanced: bool
) -> list[dict[str, object]]:
    a, b, c = params.a, params.b, params.c
    left, right = Fraction(b - 1, a), Fraction(b + 1, a)
    end = min(right, Fraction(c)) if advanced else right

    def tex(value: Fraction) -> str:
        return (
            str(value.numerator)
            if value.denominator == 1
            else rf"\frac{{{value.numerator}}}{{{value.denominator}}}"
        )

    paths: list[dict[str, object]] = []
    points: list[dict[str, object]] = []
    if end < left:
        result = r"\varnothing"
        description = "The conditions have no common x value. The domain is empty."
        paths = [{"label": "Number line", "points": [[-1, 0], [6, 0]], "tone": "given"}]
    elif end == left:
        result = rf"\{{{tex(left)}\}}"
        description = f"Only x = {left} is allowed. The filled point is included."
        points = [
            {"label": str(left), "x": float(left), "y": 0, "included": True, "tone": "domain"}
        ]
    else:
        result = rf"[{tex(left)},{tex(end)}]"
        description = f"From {left} to {end}. Both endpoints are included."
        paths = [
            {
                "label": "Allowed x values",
                "points": [[float(left), 0], [float(end), 0]],
                "tone": "domain",
            }
        ]
        points = [
            {
                "label": str(left),
                "x": float(left),
                "y": 0,
                "included": True,
                "tone": "domain",
            },
            {
                "label": str(end),
                "x": float(end),
                "y": 0,
                "included": True,
                "tone": "domain",
            },
        ]
    graph = validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Domain on the number line",
            "description": description,
            "x": [-1, 6],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Domain",
            "paths": paths,
            "points": points,
        }
    )
    root_radicand = "-x" if c == 0 else f"{c}-x"
    linear = "x" if a == 1 else rf"{a}x"
    negative_linear = "-x" if a == 1 else rf"-{a}x"
    if advanced:
        steps: list[dict[str, object]] = [
            {
                "say": "The arcsine input must lie between -1 and 1.",
                "latex": rf"-1\le {linear}-{b}\le1",
                "rules": [
                    {
                        "title": "Arcsine domain",
                        "latex": r"-1\le u\le1",
                        "explanation": "Both endpoints are allowed.",
                    }
                ],
            },
            {
                "say": (
                    f"Add {b} throughout; x is now isolated." if a == 1 else f"Add {b} throughout."
                ),
                "latex": rf"{b - 1}\le {linear}\le {b + 1}",
            },
        ]
        if a > 1:
            steps.append(
                {
                    "say": f"Divide throughout by positive {a}.",
                    "latex": rf"{tex(left)}\le x\le {tex(right)}",
                }
            )
        steps.append(
            {
                "say": "The square-root input must be nonnegative.",
                "latex": rf"{root_radicand}\ge0\iff x\le {c}",
                "rules": [
                    {
                        "title": "Square-root domain",
                        "latex": r"\sqrt{u}\in\mathbb{R}\iff u\ge0",
                        "explanation": "Zero is allowed under a square root.",
                    }
                ],
            }
        )
        if end < left:
            intersection_latex = rf"[{tex(left)},{tex(right)}]\cap(-\infty,{c}]=\varnothing"
            intersection_say = "The intervals do not overlap, so the domain is empty."
        elif end == left:
            intersection_latex = rf"[{tex(left)},{tex(right)}]\cap(-\infty,{c}]=\{{{tex(left)}\}}"
            intersection_say = (
                f"The intervals meet only at x = {tex(left)}; this endpoint is allowed."
            )
        else:
            intersection_latex = (
                rf"[{tex(left)},{tex(right)}]\cap(-\infty,{c}]=[{tex(left)},{tex(end)}]"
            )
            intersection_say = "Keep x from the left endpoint to the smaller right endpoint."
        steps.append(
            {
                "say": intersection_say,
                "latex": intersection_latex,
                "rules": [
                    {
                        "title": "Intersection of conditions",
                        "latex": rf"[{tex(left)},{tex(right)}]\cap(-\infty,{c}]",
                        "explanation": "The domain contains values that satisfy both conditions.",
                    }
                ],
            }
        )
    else:
        steps = [
            {
                "say": "The arcsine input must lie between -1 and 1.",
                "latex": rf"-1\le {b}-{linear}\le1",
                "rules": [
                    {
                        "title": "Arcsine domain",
                        "latex": r"-1\le u\le1",
                        "explanation": "Both endpoints are allowed.",
                    }
                ],
            },
            {
                "say": f"Subtract {b} throughout.",
                "latex": rf"{-1 - b}\le {negative_linear}\le {1 - b}",
            },
            {
                "say": (
                    "Multiply by -1 and reverse both inequalities; x is now isolated."
                    if a == 1
                    else "Multiply by -1 and reverse both inequalities."
                ),
                "latex": rf"{b - 1}\le {linear}\le {b + 1}",
                "rules": [
                    {
                        "title": "Negative multiplier",
                        "latex": r"u\le v\iff -v\le-u",
                        "explanation": "Multiplying by a negative number reverses the inequality.",
                    }
                ],
            },
        ]
        if a > 1:
            steps.append(
                {
                    "say": f"Divide throughout by positive {a}.",
                    "latex": rf"{tex(left)}\le x\le {tex(right)}",
                }
            )
    steps.append({"say": "Write the complete domain.", "latex": rf"D_f={result}", "visual": graph})
    return steps


def explain_quartic_level(params: QuarticRootParams, advanced: bool) -> list[dict[str, object]]:
    a, b = params.a, params.b
    if not advanced:
        left, right = b - a, b + a
        graph = validate_plot(
            {
                "kind": "plot2d",
                "version": 1,
                "layout": "number-line",
                "title": "Domain on the number line",
                "description": f"From {left} to {right}. Both endpoints are included.",
                "x": [left - 1, right + 1],
                "y": [-1, 1],
                "xLabel": "x",
                "yLabel": "Domain",
                "paths": [
                    {
                        "label": "Allowed x values",
                        "points": [[left, 0], [right, 0]],
                        "tone": "domain",
                    }
                ],
                "points": [
                    {"label": str(left), "x": left, "y": 0, "included": True, "tone": "domain"},
                    {"label": str(right), "x": right, "y": 0, "included": True, "tone": "domain"},
                ],
            }
        )
        return [
            {
                "say": "The square-root input must be nonnegative.",
                "latex": rf"{a**4}-(x-{b})^4\ge0",
                "rules": [
                    {
                        "title": "Square-root domain",
                        "latex": r"\sqrt{u}\in\mathbb{R}\iff u\ge0",
                        "explanation": "Zero is allowed under a square root.",
                    }
                ],
            },
            {"say": "Move the fourth power to the other side.", "latex": rf"(x-{b})^4\le {a**4}"},
            {
                "say": "Bound the distance from the shift.",
                "latex": rf"-{a}\le x-{b}\le {a}",
                "rules": [
                    {
                        "title": "Fourth-power bound",
                        "latex": r"t^4\le r^4\iff -r\le t\le r\quad(r\ge0)",
                        "explanation": "The distance from zero is at most r.",
                    }
                ],
            },
            {"say": f"Add {b} throughout.", "latex": rf"{left}\le x\le {right}"},
            {"say": "Include both endpoints.", "latex": rf"D_f=[{left},{right}]", "visual": graph},
        ]
    paths: list[dict[str, object]] = [
        {"label": "Left ray", "points": [[-a, 0], [-a - 1.75, 0]], "tone": "domain", "arrow": True}
    ]
    points: list[dict[str, object]] = [
        {"label": str(-a), "x": -a, "y": 0, "included": True, "tone": "domain"}
    ]
    if b < a:
        positive = rf"({b},{a}]"
        negative = rf"(-\infty,-{a}]"
        paths.append({"label": "Right interval", "points": [[b, 0], [a, 0]], "tone": "domain"})
        points.extend(
            [
                {"label": str(b), "x": b, "y": 0, "included": False, "tone": "domain"},
                {"label": str(a), "x": a, "y": 0, "included": True, "tone": "domain"},
            ]
        )
        final = r"\begin{aligned}D_f={}&" + negative + rf"\\&\cup{positive}" + r"\end{aligned}"
    elif b > a:
        positive = r"\varnothing"
        negative = r"\begin{aligned}&" + rf"(-\infty,-{a}]\\&\cup[{a},{b})" + r"\end{aligned}"
        paths.append({"label": "Right interval", "points": [[a, 0], [b, 0]], "tone": "domain"})
        points.extend(
            [
                {"label": str(a), "x": a, "y": 0, "included": True, "tone": "domain"},
                {"label": str(b), "x": b, "y": 0, "included": False, "tone": "domain"},
            ]
        )
        final = r"\begin{aligned}D_f={}&" + rf"(-\infty,-{a}]\\&\cup[{a},{b})" + r"\end{aligned}"
    else:
        positive = r"\varnothing"
        negative = rf"(-\infty,-{a}]"
        final = rf"D_f=(-\infty,-{a}]"
    graph = validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Domain on the number line",
            "description": "Open points are excluded. Filled points are included.",
            "x": [-a - 2, max(a, b) + 2],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Domain",
            "paths": paths,
            "points": points,
        }
    )
    return [
        {
            "say": "The fraction under the square root must be nonnegative.",
            "latex": rf"\frac{{{a**4}-x^4}}{{x-{b}}}\ge0",
            "rules": [
                {
                    "title": "Square-root domain",
                    "latex": r"\sqrt{u}\in\mathbb{R}\iff u\ge0",
                    "explanation": "The fraction must also be defined.",
                }
            ],
        },
        {"say": "The denominator cannot be zero.", "latex": rf"x\ne {b}"},
        {
            "say": "The numerator is nonnegative between its zeros.",
            "latex": rf"{a**4}-x^4\ge0\iff -{a}\le x\le {a}",
        },
        {
            "say": "The numerator is nonpositive outside those zeros.",
            "latex": rf"x\le -{a}\quad\text{{or}}\quad x\ge {a}",
        },
        {"say": "For a positive denominator, use the nonnegative numerator.", "latex": rf"x>{b}"},
        {"say": "Intersect those conditions.", "latex": rf"{positive}"},
        {"say": "For a negative denominator, use the nonpositive numerator.", "latex": rf"x<{b}"},
        {"say": "Intersect those conditions.", "latex": negative},
        {
            "say": "Join the allowed regions and keep the denominator zero excluded.",
            "latex": final,
            "visual": graph,
        },
    ]


def explain_arccot_level(params: ArccotDomainParams, advanced: bool) -> list[dict[str, object]]:
    intro: dict[str, object] = {
        "say": "Arccotangent accepts every real input.",
        "latex": r"D_{\operatorname{arccot}}=\mathbb{R}",
        "rules": [
            {
                "title": "Arccotangent domain",
                "latex": r"\operatorname{arccot}:\mathbb{R}\to(0,\pi)",
                "explanation": "First make sure its input is real and defined.",
            }
        ],
    }
    if advanced:
        return [intro, *explain_root_fraction(params)]  # type: ignore[arg-type]
    steps = explain_arctan_rational(params)  # type: ignore[arg-type]
    steps[0] = intro
    return steps


def explain_cancel_middle(params: CancelParams) -> list[dict[str, object]]:
    a, b = params.a, params.b
    steps = explain_rational(params)  # type: ignore[arg-type]
    steps.insert(
        -1,
        {
            "say": "The common factor cancels only where the original fraction is defined.",
            "latex": rf"\frac{{x(x-{a})}}{{(x-{a})(x+{b})}}=\frac{{x}}{{x+{b}}}",
            "rules": [
                {
                    "title": "Cancellation",
                    "latex": r"\frac{uv}{v}=u\quad(v\ne0)",
                    "explanation": f"The cancelled value x = {a} remains excluded.",
                }
            ],
        },
    )
    return steps


def _closed_inverse_line(
    left: float, right: float, left_label: str, right_label: str
) -> dict[str, Any]:
    return validate_plot(
        {
            "kind": "plot2d",
            "version": 1,
            "layout": "number-line",
            "title": "Domain on the number line",
            "description": f"L = {left_label}. R = {right_label}. Both endpoints are included.",
            "x": [left - 1, right + 1],
            "y": [-1, 1],
            "xLabel": "x",
            "yLabel": "Domain",
            "paths": [
                {"label": "Allowed x values", "points": [[left, 0], [right, 0]], "tone": "domain"}
            ],
            "points": [
                {"label": "L", "x": left, "y": 0, "included": True, "tone": "domain"},
                {"label": "R", "x": right, "y": 0, "included": True, "tone": "domain"},
            ],
        }
    )


def explain_inverse_square_basic(params: ElementaryParams, inverse: str) -> list[dict[str, object]]:
    a = params.a
    graph = _closed_inverse_line(a - 1, a + 1, str(a - 1), str(a + 1))
    return [
        {
            "say": f"The {inverse} input must lie between -1 and 1.",
            "latex": rf"-1\le (x-{a})^2\le 1",
            "rules": [
                {
                    "title": "Inverse trigonometric domain",
                    "latex": r"-1\le u\le1",
                    "explanation": "Both endpoints are allowed.",
                }
            ],
        },
        {
            "say": "A square is nonnegative, so the lower bound is automatic.",
            "latex": rf"(x-{a})^2\ge0>-1",
        },
        {"say": "Use the upper bound on the square.", "latex": rf"(x-{a})^2\le1"},
        {
            "say": "Bound the distance from the shift.",
            "latex": rf"-1\le x-{a}\le1",
            "rules": [
                {
                    "title": "Square bound",
                    "latex": r"t^2\le1\iff -1\le t\le1",
                    "explanation": "The distance from zero is at most one.",
                }
            ],
        },
        {"say": f"Add {a} throughout.", "latex": rf"{a - 1}\le x\le {a + 1}"},
        {"say": "Include both endpoints.", "latex": rf"D_f=[{a - 1},{a + 1}]", "visual": graph},
    ]


def explain_inverse_square_advanced(
    params: ElementaryParams, inverse: str
) -> list[dict[str, object]]:
    a = params.a
    if inverse == "arcsin":
        roots = ("0", "1", r"\sqrt{2}", r"\sqrt{3}", "2", r"\sqrt{5}")
        text_roots = ("0", "1", "sqrt(2)", "sqrt(3)", "2", "sqrt(5)")
        lo, hi = roots[a + 1], roots[a - 1]
        right_tex = "0" if a == 1 else f"-{hi}"
        right_text = "0" if a == 1 else f"-{text_roots[a - 1]}"
        graph = _closed_inverse_line(
            -sqrt(a + 1), -sqrt(a - 1), f"-{text_roots[a + 1]}", right_text
        )
        steps = explain_arcsin_square(params)[:-1]
        steps.extend(
            [
                {
                    "say": "The second square root needs a nonnegative input.",
                    "latex": r"-x\ge0\iff x\le0",
                    "rules": [
                        {
                            "title": "Square-root domain",
                            "latex": r"\sqrt{u}\in\mathbb{R}\iff u\ge0",
                            "explanation": "Zero is allowed under a square root.",
                        }
                    ],
                },
                {
                    "say": "Keep the nonpositive part of the arcsine domain.",
                    "latex": rf"D_f=[-{lo},{right_tex}]",
                    "visual": graph,
                },
            ]
        )
        return steps
    bound = Fraction(7 - params.variant, 8)
    radius = sqrt(float(bound))
    bound_tex = rf"\frac{{{bound.numerator}}}{{{bound.denominator}}}"
    radius_tex = rf"\sqrt{{{bound_tex}}}"
    graph = _closed_inverse_line(a - radius, a, f"{a}-sqrt({bound})", str(a))
    steps = explain_arccos_square(params)
    steps[-1] = {
        "say": "Keep the interval for the arccosine input.",
        "latex": rf"{a}-{radius_tex}\le x\le {a}+{radius_tex}",
    }
    steps.extend(
        [
            {
                "say": "The second square root needs a nonnegative input.",
                "latex": rf"{a}-x\ge0\iff x\le {a}",
                "rules": [
                    {
                        "title": "Square-root domain",
                        "latex": r"\sqrt{u}\in\mathbb{R}\iff u\ge0",
                        "explanation": "Zero is allowed under a square root.",
                    }
                ],
            },
            {
                "say": "Keep the part at or below the shift.",
                "latex": rf"D_f=[{a}-{radius_tex},{a}]",
                "visual": graph,
            },
        ]
    )
    return steps


def domain_steps(record: dict[str, object]) -> list[dict[str, object]] | None:
    version = record.get("generator_version")
    if not isinstance(version, str) or version not in VERSIONS:
        return None
    if set(record) != {"generator_version", "code"} or not isinstance(record["code"], str):
        raise ValueError("Invalid domain problem record")
    registry = engine._registry()
    code = parse_code(record["code"], registry)
    generator = registry.get_code(code.prefix, code.version)
    if generator.version != version:
        raise ValueError("Domain problem version differs from its code")
    params = generator.draw(code.seed)
    if version in {ARCSIN_SQUARE_BASIC_VERSION, ARCCOS_SQUARE_BASIC_VERSION}:
        return explain_inverse_square_basic(
            params, "arcsin" if version == ARCSIN_SQUARE_BASIC_VERSION else "arccos"
        )
    if version in {ARCSIN_SQUARE_ADVANCED_VERSION, ARCCOS_SQUARE_ADVANCED_VERSION}:
        return explain_inverse_square_advanced(
            params, "arcsin" if version == ARCSIN_SQUARE_ADVANCED_VERSION else "arccos"
        )
    if version == CANCEL_MIDDLE_VERSION:
        return explain_cancel_middle(params)
    if version == ARCCOT_MIDDLE_VERSION:
        return explain_arccot_level(params, False)
    if version == ARCCOT_ADVANCED_VERSION:
        return explain_arccot_level(params, True)
    if version == QUARTIC_MIDDLE_VERSION:
        return explain_quartic_level(params, False)
    if version == QUARTIC_ADVANCED_VERSION:
        return explain_quartic_level(params, True)
    if version == ARCSIN_AFFINE_MIDDLE_VERSION:
        return explain_arcsin_affine_level(params, False)
    if version == ARCSIN_AFFINE_ADVANCED_VERSION:
        return explain_arcsin_affine_level(params, True)
    if version == ROOT_QUADRATIC_MIDDLE_VERSION:
        return explain_root_quadratic(params, False)
    if version == ROOT_QUADRATIC_ADVANCED_VERSION:
        return explain_root_quadratic(params, True)
    if version == PIECEWISE_BASIC_VERSION:
        return explain_piecewise_level(params, False)
    if version == PIECEWISE_MIDDLE_VERSION:
        return explain_piecewise_level(params, True)
    if version == ARCTAN_MIDDLE_VERSION:
        return explain_arctan_middle(params)
    if version == ARCTAN_ADVANCED_VERSION:
        return explain_arctan_advanced(params)
    if version == RATIONAL_THREE_VERSION:
        return explain_rational_three(params)
    if version == DENROOT_BASIC_VERSION:
        return explain_denroot_basic(params)
    if version == DENROOT_ADVANCED_VERSION:
        return explain_denroot_advanced(params)
    if version == ROOT_FRACTION_VERSION:
        return explain_root_fraction(params)
    if version in {LOG_BASIC_V2_VERSION, LOG_MIDDLE_VERSION, LOG_ADVANCED_V2_VERSION}:
        from app.engine import analysis_log_fraction_solution as leveled

        explain_level = {
            LOG_BASIC_V2_VERSION: leveled.explain_basic,
            LOG_MIDDLE_VERSION: leveled.explain_middle,
            LOG_ADVANCED_V2_VERSION: leveled.explain_advanced,
        }[version]
        return explain_level(params)
    if version == LOG_BASIC_VERSION:
        return explain_log_fraction_basic(params)
    if version == LOG_ADVANCED_VERSION:
        return explain_log_fraction_advanced(params)
    if version == PIECEWISE_DOMAIN_VERSION:
        return explain_piecewise_domain(params)
    if version == VERSION:
        return explain(params)
    if version == QUOTIENT_VERSION:
        return explain_quotient(params)
    if version == QUARTIC_VERSION:
        return explain_quartic(params)
    if version == ROOT_RATIONAL_VERSION:
        return explain_root_rational(params)
    if version == RATIONAL_VERSION:
        return explain_rational(params)
    if version == ARCSIN_VERSION:
        return explain_arcsin_affine(params)
    if version == ARCTAN_VERSION:
        return explain_arctan_rational(params)
    if version == ARCCOS_VERSION:
        return explain_arccos_square(params)
    if version == ARCSIN_SQUARE_VERSION:
        return explain_arcsin_square(params)
    if version == ARCCOT_VERSION:
        return explain_arccot_affine(params)
    if version == QUADRATIC_RATIONAL_VERSION:
        return explain_quadratic_rational(params)
    return explain_log_ratio(params)
