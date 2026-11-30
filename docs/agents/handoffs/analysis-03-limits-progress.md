# Analysis 03: Function limits

Branch: `codex/analysis-03-limits`
Base: `0e2e258fa988c7412564c10ff0ccf008322c5138`

## Existing generator map

| Target | Existing coverage to reuse | Coverage gap for the three-level target |
|---|---|---|
| 03.01 Finite-point limit | `finite_heine_limit` (FLBD), `rational_cancellation` (FLAB), `radical_cancellation` (FLAC) | Implemented as 3-level exercise mode on `limits-and-continuity`. The registered versions live at levels 1, 2, 3 respectively and form direct substitution → cancellation → conjugate rationalization. |
| 03.02 Limit at infinity | `exponential_dominance` (FLAD), `conjugate_at_infinity` (FLBA), `conjugate_minus_infinity` (FLBO), `leading_power_quotient` (FLBN), `arctan_at_infinity` (FLBW), `log_difference_infinity` (FLCD), `radical_linear_ratio` (FLBQ) | Curate direct leading-power forms for level 1; combine log, power and exponential growth or parameter classification at level 3. |
| 03.03 Standard special limits | `infinitesimal_exp_sin` (FLAH), `infinitesimal_log` (FLAI), `infinitesimal_power` (FLAJ), `tangent_power` (FLCA), `root_difference` (FLCB), `sine_product_square` (FLBU), `cosine_ratio_half_pi` (FLBX) | Align rescaling/composition at level 2 and combined forms/logarithms of variable powers at level 3. |
| 03.04 One-sided and two-sided limits | `absolute_jump` (FLAE), `two_sided_absolute` (FLAR), `essential_exponential` (FLAF), `bounded_inverse_trig` (FLBS), `discontinuity_oscillatory` (FLAP), `discontinuity_infinite` (FLAW) | Provide a coherent complete answer contract for left, right and two-sided limits at each level, with explicit piecewise branches for level 2. |
| 03.05 Parameter conditions | `continuity_sine` (FLAM), `continuity_reciprocal` (FLAN), `continuity_free_parameter` (FLBF), `exp_join` (FLCL), plus oscillatory and pole families for classification | Curate all-parameter finite, infinite and nonexistent cases at level 3, with lower levels for one obstruction and matching two branches. |

## Decisions

- Reuse the bounded providers in `_function_limits.py` and their registered versions in `analysis_limits.py`. Do not replace their permanent codes.
- The three published type levels are pedagogical choices. Existing backend difficulty values remain untouched; type routing must select compatible registered versions explicitly.
- Keep solution data private until the existing reveal endpoint returns it. Prefer plots for approach-side and branch behavior. Symbolic cancellation can use step-linked factor emphasis where the renderer supports it.
- Section 03 uses the existing `limits-and-continuity` topic slug with the menu title `Function limits`; mixed practice and Random problems remain untouched.
- This mapping is an implementation note. The work is incomplete until all 15 type-level combinations have deterministic review examples, exact whole-answer checking, complete solutions, local tests and preview review.

## Progress

- 03.01: focused exercise-selection test passes; complete local topic and UI verification remains for the end of the section.
- 03.02–03.05: not implemented.

## Decision log

- 2026-11-30: Use the existing topic slug because the engine already serves the required limit families there; add only the section's own menu block and type entries.
- 2026-11-30: Reuse production's registered generators and answer/reveal contracts. The local preview resolves the same versions directly, so it remains usable without the generated private production catalogue file.
