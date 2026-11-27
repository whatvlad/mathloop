# Basic Trigonometric Equations Implementation Plan

**Date:** 2026-11-26
**Issue:** #315, Topic 01.06 runtime/practice scope
**Base:** `e0585cdf32339509deeda616492bbd8312dbe4cd`
**Scope:** Add the Basic `Trigonometric equations` type to the direct Analysis preview, then extend Topic 01 runtime practice so selected exercise types offer three directly selectable levels. Issue #314 retains the curriculum audit, coverage records and public topic tree.

## Method and rationale

Generate `sin(bx+aπ/6)=c` or `cos(bx+aπ/6)=c`, with `b,a∈{1,2,3,4}` and `c∈{±1/2, ±√2/2, ±√3/2}`. These targets avoid tangencies and zero, so each equation has two distinct roots in each period. Set `u=bx+aπ/6`, take the principal inverse-trigonometric value `α`, use the symmetry partner (`π−α` for sine, `−α` for cosine), solve both congruences, and reduce both x representatives into `[0,T)`, where `T=2π/b`. The existing `PeriodicSetAnswer` checks the full periodic solution, including period and unordered base set.

The derivation fits because the equation is a horizontal level intersection of a periodic function, followed by an affine change of variable. A graph-only answer would not establish exact roots or periodic completeness. Solving each transformed equation numerically is less exact. Adding arbitrary multiples of π to make cases look harder risks tangencies and duplicated roots. The selected finite exact family varies phase, frequency, function and sign while keeping the Basic reasoning focused. Reusing the registry, stable-code replay, periodic checker, private reveal dispatcher and graph contracts is the best-supported approach under the constraints; it is not asserted to be universally optimal.

The prompt graph contains only the given function and target line. The reveal adds intersections after the symmetry step in a u-graph, then shows the two base representatives on the x-graph after period conversion. Axes are labelled. Six short stages cover substitution, principal value/symmetry, branches, conversion, half-open-cell reduction and the periodic answer; the inverse-function rule is expandable.

## Verification evidence

- Exhaustive exact checks across 4×4×12 generated parameter cases; verify both roots satisfy the equation and remain roots after one period.
- Existing `PeriodicSetAnswer` accepts an equivalent unordered base set and rejects wrong-period and missing-root answers.
- Prompt/reveal privacy and record replay are exercised through the existing engine and no-account route.
- Plot specs are passed through the repository validator for all generated reveal variants.
- Local backend focused tests: 12 passed; targeted new-version golden replay: 4 passed.
- Local frontend preview test: 4 passed.

These checks are local evidence. They do not establish source-item alignment, physical-device accessibility, production authentication behavior, Linux deployment compatibility, or release readiness. Playwright inspected the local preview at 390 × 844, generated the Basic task, opened all six steps, and expanded the inverse-value rule. The active preview is bound to 127.0.0.1 only.

## Files in this batch

- `backend/app/engine/generators/analysis_trig_equation_levels.py`
- `backend/app/engine/analysis_trig_equation_solution.py`
- `backend/app/visuals/spec.py`
- `backend/local_analysis_preview.py`
- `frontend/src/localAnalysisPreview.tsx`
- Focused backend/frontend tests and the three pinned golden cases for this new version
- Runtime methods, verification evidence and remaining limits in the #315 issue record; source coverage is tracked separately by #314.

No push, hosted Actions, deployment, merge, or change to other exercise families is in scope.

## Follow-up handoff — three-level Topic 01 runtime and trigonometric graphs

**Updated:** 2026-11-27

**Issue:** #315

**Branch:** `codex/analysis-topic-runtime`

**Base:** `e0585cdf32339509deeda616492bbd8312dbe4cd`

**Preview:** `http://100.77.186.64:5178/local-analysis-preview.html`

### Scope completed in the local worktree

The no-account Analysis preview now offers Basic, Middle and Advanced for trigonometric equations, sine/cosine square reductions, inverse quadratics, and inverse semicircles. Each type maps to a distinct mathematical structure. Existing Basic versions remain frozen; six follow-up versions are registered through the existing `Elementary` engine and bounded builders. No #235 source-coverage claim or #314 curriculum/audit file is included.

For trigonometric equations, Middle factors `sin u + sin(2u)` with the double-angle identity; Advanced solves two periodic cosine branches. For square reductions, Middle uses unequal coefficients on `sin²u` and `cos²u`; Advanced adds `sin²u cos²u` and the `cos(4u)` term. For inverse quadratics, Middle introduces translation and a positive leading coefficient; Advanced completes the square and selects a monotone half-line. For inverse semicircles, Middle shifts a quarter arc; Advanced scales and selects the left branch. These choices change the algebra or branch reasoning; larger coefficients alone do not define a level.

### Visual and answer behavior

Trigonometric-equation prompts show only the given function and target line. Reveal steps add the roots on a unit-period graph, then their representatives on the x-period graph. Trig-square prompts show only the given function; the final reveal graph labels the same curve as the reduced sum and shows its constant, `cos(2u)`, and where relevant `cos(4u)` components. Inverse prompts show only the given branch. Their solution steps reveal the reflected inverse graph and the range/domain number line. All plot specs use the existing validated 2D plot contract, labelled axes, and existing curve visibility toggles. At a 390 px viewport, the inspected page had no horizontal overflow.

### Method choices and alternatives

The changes reuse frozen generator versions, stable codes, the existing elementary engine, structured answer checkers, reveal dispatcher, and plot renderer. This is the best-supported option under the project constraints because it preserves history and private answers without creating a parallel generator platform. Relabelling unrelated inverse families as quadratic difficulty levels was rejected because their algebra and domains do not match. Adding new production-wide difficulty values or rewriting the catalogue would expand scope and change unrelated subjects. The new variants were instead registered in `analysis_inverse_levels.py` so the closed #235 source audit remains unchanged. These are scoped implementation choices, not claims of universal optimality.

### Verification evidence

- Focused backend Analysis, preview API and source-coverage protection: **102 passed**, one Starlette/httpx deprecation warning.
- Golden replay cases for the six new immutable versions: **28 passed**.
- Full frontend suite: **965 passed** across 73 files.
- Frontend typecheck and focused ESLint passed; production build passed with the repository's existing large-chunk warning.
- `python scripts/pre-push.py --no-db`: Ruff, Ruff format and mypy passed. Database checks were skipped.
- Playwright inspected the live Tailscale preview at 390 × 844. The trig-equation Middle statement and staged solution rendered with given curves, labelled intersections, expandable rule text and no browser errors on the fresh page. The trig-square prompt and reveal showed the intended curves and controls; document width was 375 px in a 390 px viewport.
- Exact SymPy comparisons verify each generated Fourier identity, inverse formula, domain/range and both inverse identities over parameter samples. A separate sample-by-sample check verifies that the plotted given curve equals the sum of its displayed Fourier components.

### Independent corroboration and limits

Automated exact calculations, answer-check API tests, pinned replay tests, the strict plot validator and browser/network inspection corroborate different parts of the result. No independent human mathematician, UI designer, DevOps reviewer, or Claude reviewer has approved this batch. The request to send private repository code to Claude was rejected by automatic approval review; no alternate export was attempted.

The unfiltered repository-wide golden registry equality test reports 80 registry versions absent from the current golden fixture. The six new versions' replay tests pass; the cause has not been compared against a clean base in this session. Database tests and the full backend suite are not verified here. Source-sheet alignment remains tracked by #232, and curriculum readiness remains tracked by #314. Linux production behavior is not established by the Windows preview.

### Next action

Keep the branch local. Let Bohdan inspect the current Tailscale preview and the final diff; do not push, create a PR, start hosted Actions, merge, or deploy without explicit authorization. After review, address requested changes and repeat local verification before asking for publication approval.
