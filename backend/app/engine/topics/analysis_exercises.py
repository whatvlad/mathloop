"""Directly selectable Analysis exercise types: Topic 01 (#315, #316) and section 02.

The single production source for which generator versions an exercise type
issues at each of its levels (Basic 1, Middle 2, Advanced 3). It copies the
validated mapping of the local preview (`backend/local_analysis_preview.py`);
`tests/test_engine_analysis_exercise_selection.py` keeps the two identical.

Plain strings only: the solution modules import the practice engine, so this
module must not import them.
"""

from functools import cache

Levels = dict[int, tuple[str, ...]]

ROOT_RATIONAL = "elementary-domain-root-rational-v1"
QUADRATIC_RATIONAL = "elementary-domain-quadratic-rational-v1"
QUOTIENT = "elementary-domain-root-quotient-v1"
LOG_RATIO = "elementary-domain-log-ratio-v1"
ARCSIN_SQUARE = "elementary-domain-arcsin-square-v1"
ARCCOS_SQUARE = "elementary-domain-arccos-square-v1"
PIECEWISE = "analysis-piecewise-domain-v1"
RATIONAL_THREE = "analysis-rational-three-v1"


def _range(exercise: str) -> Levels:
    return {level: (f"analysis-{exercise}-range-{level}-v2",) for level in (1, 2, 3)}


# Topic -> exercise type -> level -> versions, in the preview's display order.
EXERCISES: dict[str, dict[str, Levels]] = {
    "functions-and-sequences": {
        "function-composition": {
            1: ("analysis1-composition-v1",),
            2: (
                "elementary-composition-reciprocal-square-v1",
                "elementary-composition-root-power-v1",
            ),
            3: ("elementary-composition-three-function-v1",),
        },
        "function-range": _range("function"),
        "absolute-range": _range("absolute"),
        "composed-range": _range("composed"),
        "inverse-quadratic": {
            1: ("elementary-inverse-quadratic-branch-v1",),
            2: ("elementary-inverse-quadratic-scaled-branch-v1",),
            3: ("elementary-inverse-quadratic-general-branch-v1",),
        },
        "inverse-semicircle": {
            1: ("elementary-inverse-semicircle-branch-v1",),
            2: ("elementary-inverse-semicircle-shifted-right-branch-v1",),
            3: ("elementary-inverse-semicircle-scaled-left-branch-v1",),
        },
        "domain-mixed": {
            1: (ROOT_RATIONAL, QUADRATIC_RATIONAL),
            2: (QUOTIENT, LOG_RATIO),
            3: (ARCSIN_SQUARE, ARCCOS_SQUARE, PIECEWISE),
        },
        "domain-piecewise": {
            1: ("analysis-piecewise-domain-basic-v1",),
            2: ("analysis-piecewise-domain-middle-v1",),
            3: (PIECEWISE,),
        },
        "domain-arccot-affine": {
            1: ("elementary-domain-arccot-affine-v1",),
            2: ("analysis-arccot-domain-middle-v1",),
            3: ("analysis-arccot-domain-advanced-v1",),
        },
        "domain-quadratic-rational": {
            1: (QUADRATIC_RATIONAL,),
            2: ("analysis-cancel-domain-middle-v1",),
            3: (RATIONAL_THREE,),
        },
        "domain-arcsin-square": {
            1: ("analysis-arcsin-square-basic-v1",),
            2: (ARCSIN_SQUARE,),
            3: ("analysis-arcsin-square-advanced-v1",),
        },
        "domain-arccos-square": {
            1: ("analysis-arccos-square-basic-v1",),
            2: (ARCCOS_SQUARE,),
            3: ("analysis-arccos-square-advanced-v1",),
        },
        "domain-arctan-rational": {
            1: ("elementary-domain-arctan-rational-v1",),
            2: ("analysis-arctan-fraction-middle-v1",),
            3: ("analysis-arctan-fraction-advanced-v1",),
        },
        "domain-arcsin-affine": {
            1: ("elementary-domain-arcsin-affine-v1",),
            2: ("analysis-arcsin-affine-middle-v1",),
            3: ("analysis-arcsin-affine-advanced-v1",),
        },
        "domain-rational": {
            1: (QUADRATIC_RATIONAL,),
            2: ("elementary-domain-rational-v1",),
            3: (RATIONAL_THREE,),
        },
        "domain-root-rational": {
            1: (ROOT_RATIONAL,),
            2: ("analysis-root-quadratic-middle-v1",),
            3: ("analysis-root-quadratic-advanced-v1",),
        },
        "domain-quartic": {
            1: ("elementary-domain-quartic-root-v1",),
            2: ("analysis-quartic-root-middle-v1",),
            3: ("analysis-quartic-root-advanced-v1",),
        },
        "domain-parabola": {
            1: (ROOT_RATIONAL,),
            2: ("elementary-domain-exponential-root-v1",),
            3: ("analysis-root-fraction-v1",),
        },
        "domain-quotient": {
            1: ("analysis-denroot-basic-v1",),
            2: (QUOTIENT,),
            3: ("analysis-denroot-advanced-v1",),
        },
        "domain-log-ratio": {
            1: ("analysis-log-fraction-basic-v2",),
            2: ("analysis-log-fraction-middle-v1",),
            3: ("analysis-log-fraction-advanced-v2",),
        },
        # Section 02 numeric sequences (02.01 to 02.04), in the type list's order. The
        # versions equal `analysis_sequence_solution.LIMIT_L1` ... `E_L3`. The
        # `analysis1-limits-*-v2` entries are section 02 revisions of frozen v1
        # families; the v1 versions stay out of this list so their codes keep
        # their historical reveal.
        "sequence-limits": {
            1: (
                "analysis1-limits-rational-leading-v2",
                "analysis1-limits-rational-zero-v2",
                "analysis1-limits-rational-growth-v2",
            ),
            2: (
                "analysis1-limits-conjugate-sequence-v2",
                "analysis1-limits-product-radical-v2",
                "analysis1-limits-radical-difference-growth-v2",
            ),
            3: ("analysis-sequence-subsequence-limits-v1",),
        },
        "sequence-monotonicity": {
            1: ("analysis-sequence-monotone-difference-v1",),
            2: (
                "analysis-sequence-monotone-transform-v1",
                "analysis1-limits-monotone-conjugate-v2",
                "analysis1-limits-monotone-ratio-v2",
            ),
            3: (
                "analysis1-limits-monotone-rational-v2",
                "analysis1-limits-monotone-factorial-v2",
            ),
        },
        "sequence-bounds": {
            1: ("analysis-sequence-bounds-standard-v1",),
            2: ("analysis-sequence-bounds-parity-v1",),
            3: ("analysis-sequence-bounds-attainment-v1",),
        },
        "sequence-e-limits": {
            1: ("analysis-sequence-e-standard-v1",),
            2: (
                "analysis1-limits-reciprocal-power-v2",
                "analysis1-limits-exponential-power-v2",
                "analysis1-limits-negative-growing-power-v2",
            ),
            3: (
                "analysis1-limits-logarithmic-power-v2",
                "analysis1-limits-product-of-powers-v2",
                "analysis1-limits-exponential-difference-v2",
            ),
        },
    },
    "exponential-and-logarithmic": {
        "exp-equations": {
            1: ("elementary-exponential-linear-v1",),
            2: ("elementary-exponential-mixed-bases-v1",),
            3: ("elementary-exponential-substitution-v1",),
        },
        "exp-inequalities": {
            1: ("elementary-exponential-product-inequality-v1",),
            2: ("elementary-exponential-reciprocal-exponent-v1",),
            3: (
                "elementary-exponential-reciprocal-substitution-v1",
                "elementary-exponential-rational-inequality-v1",
            ),
        },
        "log-values": {
            1: ("elementary-log-value-product-v1",),
            2: ("elementary-log-value-change-base-v1", "elementary-log-value-root-v1"),
            3: ("elementary-log-value-ratio-v1",),
        },
        "log-equations": {
            1: ("elementary-log-equation-power-v1",),
            2: ("elementary-log-equation-difference-v1",),
            3: ("elementary-log-equation-quadratic-v1",),
        },
        "log-inequalities": {
            1: ("elementary-log-inequality-linear-v1",),
            2: ("elementary-log-inequality-difference-v1",),
            3: ("elementary-log-inequality-opposite-bases-v1",),
        },
    },
    "trigonometric-functions": {
        "trig-equations": {
            1: ("analysis-trig-equations-basic-v1",),
            2: ("elementary-trig-equation-sine-sum-v1",),
            3: ("elementary-trig-equation-cos-mixed-v1",),
        },
        "trig-square": {
            1: ("elementary-trig-linearization-square-v1",),
            2: ("elementary-trig-linearization-mixed-square-v1",),
            3: ("elementary-trig-linearization-product-square-v1",),
        },
    },
    # Section 03: Function limits (matrix order).
    "limits-and-continuity": {
        "limit-finite-point": {
            1: ("analysis1-limits-finite-heine-limit-v1",),
            2: ("analysis1-limits-rational-cancellation-v1",),
            3: ("analysis1-limits-radical-cancellation-v1",),
        },
        "limit-infinity": {
            1: ("analysis1-limits-infinity-power-quotient-v1",),
            2: ("analysis1-limits-infinity-radical-cancellation-v1",),
            3: ("analysis1-limits-infinity-growth-hierarchy-v1",),
        },
        "limit-standard": {
            1: ("analysis1-limits-standard-sine-ratio-v1",),
            2: ("analysis1-limits-tangent-ratio-v1",),
            3: ("analysis1-limits-standard-variable-power-v1",),
        },
        "limit-one-sided": {
            1: ("analysis1-limits-one-sided-absolute-sign-v1",),
            2: ("analysis1-limits-one-sided-piecewise-branches-v1",),
            3: ("analysis1-limits-one-sided-limit-classification-v1",),
        },
        "limit-parameters": {
            1: ("analysis1-limits-parameter-remove-pole-v1",),
            2: ("analysis1-limits-parameter-match-branches-v1",),
            3: ("analysis1-limits-parameter-classification-v1",),
        },
        # Section 04: continuity, asymptotes, and certified root approximation.
        "continuity-classification": {
            1: ("analysis1-limits-continuity-log-ratio-v1",),
            2: (
                "analysis1-limits-discontinuity-removable-v1",
                "analysis1-limits-discontinuity-arctan-v1",
            ),
            3: (
                "analysis1-limits-discontinuity-pole-and-hole-v1",
                "analysis1-limits-discontinuity-infinite-v1",
            ),
        },
        "straight-line-asymptotes": {
            1: ("analysis1-limits-horizontal-asymptote-v1",),
            2: ("analysis1-limits-rational-oblique-pole-v1",),
            3: (
                "analysis1-limits-asymptote-inverse-trig-v1",
                "analysis1-limits-radical-asymptote-v1",
            ),
        },
        "root-approximation": {
            1: ("analysis1-bisection-v1",),
            2: ("analysis1-limits-root-bracket-v1",),
            3: ("analysis1-limits-certified-cubic-v1",),
        },
    },
    # Sections 05–06: Derivatives and derivative applications (matrix order).
    "differential-calculus": {
        "derivative-definition": {
            1: ("analysis1-derivatives-definition-power-v1",),
            2: (
                "analysis1-derivatives-definition-reciprocal-v1",
                "analysis1-derivatives-definition-root-v1",
            ),
            3: ("analysis1-derivatives-piecewise-derivative-definition-v1",),
        },
        "explicit-derivative": {
            1: ("analysis1-derivatives-explicit-power-v1",),
            2: (
                "analysis1-chain-v1",
                "analysis1-derivatives-exponential-quadratic-v1",
                "analysis1-derivatives-rational-quotient-v1",
            ),
            3: ("analysis1-derivatives-variable-power-v1",),
        },
        "higher-order-derivative": {
            1: ("analysis1-derivatives-higher-second-v1",),
            2: ("analysis1-derivatives-higher-chain-product-v1",),
            3: ("analysis1-derivatives-higher-nth-order-v1",),
        },
        "implicit-derivative": {
            1: ("analysis1-derivatives-implicit-circle-v1",),
            2: ("analysis1-derivatives-implicit-composite-v1",),
            3: ("analysis1-derivatives-implicit-recover-branch-v1",),
        },
        "parametric-derivative": {
            1: ("analysis1-derivatives-parametric-slope-v1",),
            2: ("analysis1-derivatives-parametric-second-corrected-v1",),
            3: ("analysis1-derivatives-parametric-branches-v1",),
        },
        "differential-approximation": {
            1: ("analysis1-differential-v1",),
            2: ("analysis1-derivatives-differential-recover-increment-v1",),
            3: ("analysis1-derivatives-linear-approximation-bound-v1",),
        },
        "tangent-normal-line": {
            1: ("analysis1-derivatives-tangent-and-normal-parabola-v1",),
            2: ("analysis1-derivatives-tangent-parallel-quartic-detailed-v1",),
            3: ("analysis1-derivatives-tangent-pair-perpendicular-detailed-v1",),
        },
        "monotonicity-intervals": {
            1: ("analysis1-derivatives-monotone-cubic-basic-v1",),
            2: ("analysis1-derivatives-monotone-rational-poles-v1",),
            3: ("analysis1-derivatives-monotone-parameter-cubic-v1",),
        },
        "local-extrema": {
            1: ("analysis1-derivatives-extrema-single-quadratic-v1",),
            2: ("analysis1-derivatives-extrema-two-point-cubic-v1",),
            3: ("analysis1-derivatives-extrema-parameter-cubic-v1",),
        },
        "global-extrema": {
            1: ("analysis1-derivatives-global-closed-quadratic-v1",),
            2: ("analysis1-derivatives-global-closed-cubic-v1",),
            3: ("analysis1-derivatives-global-open-linear-v1",),
        },
        "convexity-inflections": {
            1: ("analysis1-derivatives-convex-cubic-detailed-v1",),
            2: ("analysis1-derivatives-convex-rational-poles-v1",),
            3: ("analysis1-derivatives-convexity-parameter-quartic-v1",),
        },
        "mean-value-theorem": {
            1: ("analysis1-derivatives-mean-value-quadratic-v1",),
            2: ("analysis1-derivatives-mean-value-cubic-v1",),
            3: ("analysis1-derivatives-mean-value-parameter-cubic-v1",),
        },
        "lhopital-limits": {
            1: ("analysis1-derivatives-lhopital-log-exponential-growth-v1",),
            2: ("analysis1-derivatives-lhopital-exponential-cosh-twice-v1",),
            3: ("analysis1-derivatives-lhopital-variable-power-v1",),
        },
        "applied-optimization": {
            1: ("analysis1-derivatives-optimize-parabola-rectangle-v1",),
            2: ("analysis1-derivatives-optimize-semicircle-rectangle-v1",),
            3: ("analysis1-derivatives-optimize-wall-rectangle-v1",),
        },
        "related-rates": {
            1: ("analysis1-derivatives-motion-rate-v1",),
            2: ("analysis1-derivatives-circle-area-rate-v1",),
            3: ("analysis1-derivatives-ladder-rate-v1",),
        },
    },
    # Section 07: Indefinite integrals and their methods (matrix order, #331).
    "basic-integrals": {
        "table-antiderivative": {
            1: ("analysis1-integrals-table-linearity-basic-v1",),
            2: ("analysis1-integrals-table-expand-root-v1",),
            3: ("analysis1-integrals-table-hidden-trigonometric-v1",),
        },
        "integral-substitution": {
            1: ("analysis1-integrals-substitution-visible-inner-v1",),
            2: ("analysis1-integrals-substitution-root-arctangent-v1",),
            3: ("analysis1-integrals-substitution-two-stage-v1",),
        },
        "integral-by-parts": {
            1: ("analysis1-integrals-parts-linear-exponential-v1",),
            2: ("analysis1-integrals-parts-returning-integral-v1",),
            3: ("analysis1-integrals-parts-after-root-substitution-v1",),
        },
        "rational-function-integral": {
            1: ("analysis1-integrals-rational-linear-factors-v1",),
            2: ("analysis1-integrals-rational-division-partial-fractions-v1",),
            3: ("analysis1-integrals-rational-repeated-and-quadratic-v1",),
        },
        "trigonometric-integral": {
            1: ("analysis1-integrals-trigonometric-tangent-square-v1",),
            2: ("analysis1-integrals-trigonometric-power-reduction-v1",),
            3: ("analysis1-integrals-trigonometric-half-angle-substitution-v1",),
        },
        "integration-method-choice": {
            1: ("analysis1-integrals-choose-substitution-or-parts-v1",),
            2: ("analysis1-integrals-choose-substitution-then-parts-v1",),
            3: ("analysis1-integrals-combine-root-arctangent-v1",),
        },
    },
}

# Reserved prepared problems per (topic, level, version); see catalogue.exercise_seed.
PER_VERSION = 16


def versions(topic: str, exercise: str, level: int) -> tuple[str, ...]:
    """The versions an offered (type, level) issues; empty when it is not offered."""
    return EXERCISES.get(topic, {}).get(exercise, {}).get(level, ())


def offered(topic: str) -> list[dict[str, object]]:
    """The public listing for GET /topics: offered types and their levels, in order."""
    return [
        {"slug": exercise, "levels": sorted(levels)}
        for exercise, levels in EXERCISES.get(topic, {}).items()
        if levels
    ]


def cell_versions(topic: str, level: int) -> tuple[str, ...]:
    """Every version any type issues at this topic level, once, in listing order."""
    seen: dict[str, None] = {}
    for levels in EXERCISES.get(topic, {}).values():
        for version in levels.get(level, ()):
            seen.setdefault(version)
    return tuple(seen)


@cache
def unique_types() -> dict[str, str]:
    """Version -> type for versions that exactly one type (at any level) issues."""
    owners: dict[str, set[str]] = {}
    for exercises in EXERCISES.values():
        for exercise, levels in exercises.items():
            for choices in levels.values():
                for version in choices:
                    owners.setdefault(version, set()).add(exercise)
    return {version: next(iter(types)) for version, types in owners.items() if len(types) == 1}


def home(version: str) -> tuple[str, int] | None:
    """The first (topic, level) issuing this version, in listing order."""
    for topic, exercises in EXERCISES.items():
        for levels in exercises.values():
            for level, choices in sorted(levels.items()):
                if version in choices:
                    return topic, level
    return None


@cache
def all_versions() -> frozenset[str]:
    """Every version any Topic 01 type issues."""
    return frozenset(
        version
        for exercises in EXERCISES.values()
        for levels in exercises.values()
        for choices in levels.values()
        for version in choices
    )
