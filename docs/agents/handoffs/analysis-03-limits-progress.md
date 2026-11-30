# Analysis 03: Function limits

Branch: `codex/analysis-03-limits`
Base: `0e2e258fa988c7412564c10ff0ccf008322c5138`

## Existing generator map

| Target | Existing coverage to reuse | Coverage gap for the three-level target |
|---|---|---|
| 03.01 Finite-point limit | `finite_heine_limit` (FLBD), `rational_cancellation` (FLAB), `radical_cancellation` (FLAC) | Implemented as 3-level exercise mode on `limits-and-continuity`. The registered versions live at levels 1, 2, 3 respectively and form direct substitution → cancellation → conjugate rationalization. |
| 03.02 Limit at infinity | Existing versions `leading_power_quotient` (FLBN), `conjugate_at_infinity` (FLBA), `exponential_dominance` (FLAD) informed the classification, but their legacy levels did not align to the new 1–3 selector. New bounded variants `infinity_power_quotient` (FLCR), `infinity_radical_cancellation` (FLCS), `infinity_growth_hierarchy` (FLCT) are implemented. | 3-level exercise mode; positive coefficients, degrees 1–3, root conjugation, and a logarithmic/power numerator over exponential/polynomial growth. A plot is revealed with the solution at each level. |
| 03.03 Standard special limits | Reuse `tangent_ratio` (FLBP) at level 2. Add `standard_sine_ratio` (FLCU) and `standard_variable_power` (FLCW) at levels 1 and 3. | Familiar sine quotient → scaled tangent quotient → logarithm of a composed variable power. Symbolic formulas fully show the substitution; a plot would not add useful evidence, so this type has no visual. |
| 03.04 One-sided and two-sided limits | New aligned variants: `one_sided_absolute_sign` (FLCX), `one_sided_piecewise_branches` (FLCY), and `one_sided_limit_classification` (FLCZ). Existing absolute-jump, piecewise and discontinuity families informed the formulas. | Every card requests the same ordered triple: left limit, right limit, and two-sided limit. Level 3 varies between oscillation and opposite infinite branches. Each level reveals a labelled plot with the solution. |
| 03.05 Parameter conditions | `continuity_sine` (FLAM), `continuity_reciprocal` (FLAN), `continuity_free_parameter` (FLBF), `exp_join` (FLCL), plus oscillatory and pole families for classification | Curate all-parameter finite, infinite and nonexistent cases at level 3, with lower levels for one obstruction and matching two branches. |

## Decisions

- Reuse the bounded providers in `_function_limits.py` and their registered versions in `analysis_limits.py`. Do not replace their permanent codes.
- The three published type levels are pedagogical choices. Existing backend difficulty values remain untouched; type routing must select compatible registered versions explicitly.
- Keep solution data private until the existing reveal endpoint returns it. Prefer plots for approach-side and branch behavior. Symbolic cancellation can use step-linked factor emphasis where the renderer supports it.
- Section 03 uses the existing `limits-and-continuity` topic slug with the menu title `Function limits`; mixed practice and Random problems remain untouched.
- This mapping is an implementation note. The work is incomplete until all 15 type-level combinations have deterministic review examples, exact whole-answer checking, complete solutions, local tests and preview review.

## Progress

- 03.01: focused exercise-selection and local-preview solution-reveal tests pass; complete local topic and UI verification remains for the end of the section.
- 03.02: independent-oracle generation checks and plot checks pass; Linux worker checks are skipped on Windows and will be run in the final available environment/check set.
- 03.03: independent-oracle and selection checks pass; tangent rescaling reuses its existing registered family.
- 03.04: independent-oracle, selection, and plot checks pass; each branch/result is explicit.
- 03.05: not implemented.

## Decision log

- 2026-11-30: Use the existing topic slug because the engine already serves the required limit families there; add only the section's own menu block and type entries.
- 2026-11-30: Reuse production's registered generators and answer/reveal contracts. The local preview resolves the same selected versions directly; its standard private catalogue is still required for the existing problem projection/reveal flow.
- 2026-11-30: Add section-specific versioned providers where legacy difficulty 1–5 does not fit the required three-level structure. Keep prior versions and permanent codes unchanged.
