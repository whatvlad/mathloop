# Analysis 06 Derivative Applications Implementation Plan

> **For agentic workers:** Follow the plan task by task and use test-driven development. Keep the work on Issue #330 and start every task from the exact base commit recorded in the HANDOFF.

**Goal:** Complete Analysis topic 06 with mathematically correct, directly selectable exercises and complete, carefully staged solutions for all nine requested types.

**Architecture:** Reuse the current Analysis generator registry and answer contracts. Audit the target coverage rows 06.01–06.09 against the actual versioned families, repair deficient families, and add new parameterized versions only for genuine gaps. Keep question, answer, checker, reference solution and visual tied to the same generated record and the existing reveal flow.

**Tech Stack:** Python generator engine, SymPy exact checks, pytest seed sweeps, React/TypeScript exercise selector, existing KaTeX solution renderer.

**Spec:** GitHub Issue #330; `docs/architecture/analysis_curriculum_target_coverage.csv` rows 06.01–06.09; `docs/architecture/ANALYSIS_I.md`.

## Global Constraints

- Work only on topic 06; topic 07 starts after #330 is complete.
- Preserve immutable generator versions, public codes, saved history, answer contracts and authorized reveal boundaries.
- Define symbols, domains, intervals, units and requested outputs in each statement.
- Show every material transformation in its own ordered solution step and finish with the requested result.
- Keep generated statements, answers and solutions valid in raw TeX and renderable in KaTeX.
- Add regression tests before each implementation fix; include multiple seeds and boundary cases.
- Do not edit files in draft PR #319; stop and coordinate if the implementation requires one of its files.

## Review Focus

- Tangent/normal cases where the derivative is zero, undefined, or the requested line is not unique.
- Critical points at domain boundaries, poles, repeated roots, nonsmooth points, and tied extrema.
- Open or unbounded sets where suprema/infima need not be attained.
- Convexity candidates where the second derivative vanishes without a sign change; verify the theorem hypotheses for MVT and each L’Hôpital application.
- Optimization feasibility and related-rate signs, units, initial relationships and valid physical ranges.

---

### Task 1: Lock the topic 06 selection and coverage contract

**Files:**
- Modify: `backend/app/engine/topics/analysis_exercises.py`
- Modify: `frontend/src/data/analysisExercises.ts`
- Modify: `frontend/src/data/analysisGroups.ts`
- Modify: `docs/architecture/analysis_curriculum_target_coverage.csv` (rows 06.01–06.09 only)
- Test: `backend/tests/test_engine_analysis_exercise_selection.py`
- Test: `frontend/src/localAnalysisPreview.test.tsx` only if no overlap with PR #319; otherwise coordinate before editing.

- [ ] Add failing matrix/selection assertions for exactly the nine requested exercise types and three levels; verify unsupported type/level pairs remain rejected.
- [ ] Add the minimal topic 06 type and version mapping backed by the audited generator families.
- [ ] Add failing front-end catalogue assertions that topic 06 appears in order after section 05 and preserves the existing topic groups.
- [ ] Add the topic 06 group and exercise labels to the current selector data.
- [ ] Run the focused selection and catalogue tests; record the exact failures and then their passing results.

### Task 2: Repair tangent lines, monotonicity and extrema

**Files:**
- Modify as needed: `backend/app/engine/generators/_derivatives.py`, `_extrema.py`, `analysis_limits.py`
- Test: new focused regression module under `backend/tests/` or the existing `test_engine_analysis_limits.py`
- Modify: target coverage CSV rows 06.01–06.04 only after verification.

- [ ] Write failing tests for complete tangent/normal equations, all requested contacts, complete monotonicity sets, local-extremum locations/classifications, and least/greatest values plus all attaining points.
- [ ] Repair or add only the families needed for level 1–3, including endpoint, pole, repeated-root and nonattainment cases.
- [ ] Verify each answer through its declared contract and compare exact derivatives, signs and candidate values independently of the generator construction.
- [ ] Run focused family tests and seed sweeps before updating those matrix rows with evidence.

### Task 3: Complete convexity, MVT and L’Hôpital families

**Files:**
- Modify as needed: `backend/app/engine/generators/_convexity.py`, `_lhopital.py`, `analysis_limits.py`, `backend/app/engine/blocks/analysis_one.py`
- Test: focused generator/selection regression modules under `backend/tests/`
- Modify: target coverage CSV rows 06.05–06.07 only after verification.

- [ ] Write failing tests for actual convexity changes versus stationary second-derivative zeros, all valid MVT points, and each required indeterminate-form hypothesis.
- [ ] Add versioned families/contracts for unlocated levels only when the existing families cannot express the requested answer.
- [ ] Split repeated derivatives, substitutions, logarithmic transformations and limit evaluations into explicit solution steps.
- [ ] Run focused tests and seed sweeps; update only verified matrix rows.

### Task 4: Complete optimization and related rates

**Files:**
- Modify as needed: `backend/app/engine/generators/_applied_optimization.py`, `_extrema.py`, `analysis_limits.py`; create a focused related-rates generator module if needed.
- Test: focused generator regression module under `backend/tests/`
- Modify: target coverage CSV rows 06.08–06.09 only after verification.

- [ ] Write failing tests for every optimization candidate/boundary and a related-rates task that verifies the relation, signs, units and physical regime.
- [ ] Repair or add parameterized families with exact answer contracts and full model derivations.
- [ ] Verify generated answers independently across multiple seeds and boundary parameter values.
- [ ] Run focused tests and seed sweeps; update only verified matrix rows.

### Task 5: Review complete learner flows

**Files:**
- Modify as needed: `backend/app/api/practice.py`, preview/catalogue files, and focused UI tests only after checking PR #319 ownership.
- Test: API selection/check/reveal tests and local preview tests.

- [ ] Verify every supported type/level can be selected, checked, revealed, and replayed through existing contracts without exposing private data before reveal.
- [ ] Review representative examples for all nine types in the existing preview on desktop and a 390×844 viewport; check raw TeX/KaTeX and horizontal overflow.
- [ ] Add regression coverage for every observed UI or rendered-step defect.
- [ ] Run the required focused tests, seed sweeps, formatting/type checks, and `python scripts/pre-push.py` before the first PR push. Record the results and any unavailable checks in the English HANDOFF.
