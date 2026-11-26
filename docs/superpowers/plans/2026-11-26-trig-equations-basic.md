# Basic Trigonometric Equations Implementation Plan

**Date:** 2026-11-26
**Issue:** #315, Topic 01.06 runtime/practice scope
**Base:** `e0585cdf32339509deeda616492bbd8312dbe4cd`
**Scope:** Add the Basic `Trigonometric equations` type to the direct Analysis preview. Issue #314 retains the curriculum audit, coverage records and public topic tree. Middle and Advanced remain separate future batches.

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
