# Function Composition Levels Implementation Plan

> **For agentic workers:** Implement this plan task by task using the project's established engine and preview route. Keep each difficulty unpublished in the direct selector until its generator, answer checker, full solution and visuals are verified.

**Goal:** Make Topic 01.04 `Function composition` directly selectable at Basic, Middle and Advanced with complete mathematical solutions and private answer handling.

**Architecture:** Preserve Basic `analysis1-composition-v1`; adapt the registered Middle templates `elementary-composition-reciprocal-square-v1` and `elementary-composition-root-power-v1`; add one separately registered Advanced three-function composition provider, outside the AM1/8 source-provider list and ordinary topic pool. Extend the existing composition reveal, production solution payload, and local preview route only after each level's engine path is ready. Keep legacy generator versions and historical codes intact.

**Tech Stack:** Python, SymPy, Pydantic, existing MathLoop generator/checker/solution/plot contracts, React/TypeScript local preview.

**Spec:** User's Analysis project instructions; Issue #315 runtime scope and the #314/#315 ownership split; `docs/architecture/analysis_curriculum_target_coverage.csv` rows 01.04/L1–L3; `C:/Users/bohda/.codex/mathloop-task-standard.md`.

## Global Constraints

- A difficulty changes the functions, domain reasoning or cases, not only parameter size.
- Preserve permanent problem codes, history, answer privacy, mixed-practice routes, other subjects, preparation topics and triple integrals.
- Solutions remain server-side until the current learner-requested reveal flow.
- Keep English learner copy and shared documentation.
- Do not push, deploy, or start hosted Actions; user approval is required before every push.
- A level enters the direct selector only after its generation, checking, solution and visual path pass locally.

## Review Focus

- Reciprocal outer functions reject every input where the composed denominator is zero, including roots introduced after substitution.
- Square-root intermediate functions require a nonnegative radicand; their boundary inputs remain included when allowed.
- A zero radicand at a nested function must not be lost when its output is fed to an outer function.
- Equivalent formulas and set notation stay accepted by the existing answer contracts; malformed or out-of-domain formulas remain rejected.
- Replaying old Basic and Middle problem codes continues to resolve to their original generators and answer contracts.

---

### Task 1: Characterize existing Basic and Middle behavior

**Files:** Test `backend/tests/test_analysis_composition_solution.py`; modify `backend/tests/test_local_analysis_preview.py` only for direct-route regressions.

- [x] Test Basic code replay, exact composite formula/domain, hidden prompt graph and existing reveal steps.
- [x] For each Middle template, record exact functions, all FF/FG/GF/GG expressions and domains for boundary and interior parameter cases.
- [x] Verify the existing tuple checker accepts equivalent formulas/domains and rejects incorrect or invalid components.
- [x] Run the characterization tests and record the gaps in staged explanation and prompt/reveal visuals.

### Task 2: Complete Middle explanations and visual stages

**Files:** Modify `backend/app/engine/analysis_composition_solution.py`; test `backend/tests/test_analysis_composition_solution.py`.

- [x] Extend the solution resolver to recover the registered Middle template parameters from permanent codes.
- [x] Explain each composition as substitution of the full inner expression, simplification, and domain propagation `D_(f∘g)={x∈D_g:g(x)∈D_f}`.
- [x] Show why exclusions remain after cancellation/simplification and why square-root conditions are necessary and sufficient.
- [x] Use the existing tuple contract and staged visuals; label each FF/FG/GF/GG result and its domain. Hide derived sets from the prompt.
- [x] Add exact parameter sweeps for both templates, four compositions, all domain boundaries and checker outcomes; run focused checks before moving to Advanced.

### Task 3: Add the Advanced three-function chain

**Files:** Create `backend/app/engine/generators/analysis_composition_levels.py`; register it in the existing engine catalogue; modify `backend/app/engine/analysis_composition_solution.py`; create `backend/tests/test_analysis_composition_advanced.py`.

- [x] Define `h(x)=x²-c`, `g(u)=sqrt(bu)`, and `f(v)=1/(v-d)` using the existing bounded parameter draw, with `d=a+variant%2`. Ask for the composite and its full natural real domain.
- [x] Test the exact set `(-∞,-q) ∪ (-q,-sqrt(c)] ∪ [sqrt(c),q) ∪ (q,∞)`, where `q=sqrt(c+d²/b)`, across all 128 `(a,b,c,variant parity)` structures and independent direct formulas.
- [x] Explain the chain order, `b(x²-c)≥0`, then `sqrt(b(x²-c))≠d`, and the exclusions `x=±q`. Show the exact resulting domain on a labelled number line; the prompt graph contains only the given functions.
- [x] Verify the ordered expression/domain contract on all bounded parameters, including equivalent radical/domain spellings, and prove the Advanced provider does not enter ordinary topic pools.

### Task 4: Expose the three complete difficulty levels

**Files:** Modify `backend/local_analysis_preview.py`, `frontend/src/localAnalysisPreview.tsx`, `frontend/src/localAnalysisPreview.test.tsx`, `backend/tests/test_local_analysis_preview.py`, and `backend/app/visuals/spec.py`.

- [x] Route Basic to the frozen direct generator, Middle to a selected registered Middle template, and Advanced to the new registered generator.
- [x] Replace the single-level composition selector branch with Basic/Middle/Advanced, preserving reset behavior when the learner changes difficulty.
- [x] Test that each level reaches the intended generator and private solution route; test rejection of wrong type/topic/level combinations. Route all composition versions through the same complete reveal from the production solution payload.
- [x] Verify the frozen Basic and registered Middle code replay with golden entries; composition remains directly selected rather than entering the ordinary topic pool.

### Task 5: Record runtime readiness and preserve the coverage boundary

**Files:** Modify the golden fixture for the new permanent code. Record runtime methods, evidence and limits in the #315 issue. Coverage and source-alignment records remain owned by #314.

- [x] Record the exact active versions in the golden fixture; retain source-alignment and release readiness claims in #314.
- [x] Record methods, alternatives, mathematical/test evidence, reviewer scope, preview limitations and next type in the #315 issue record.
- [x] Run focused backend and frontend tests, Ruff, format, targeted mypy and diff checks; inspect representative UI examples through the refreshed local preview.

## Alternatives

- Keep the single Basic selector: cheapest but fails the requested three-level choice.
- Expose legacy Middle templates directly without solution work: fast but publishes known explanation gaps; rejected.
- Add a parallel composition generator/checker: risks code/history and contract drift; rejected in favor of registered engine generators and existing answer types.
- For Advanced, choose a radicand-only chain: clearer but cannot teach denominator exclusions. The selected root-plus-reciprocal chain requires both inherited radicand bounds and new excluded inputs.

## Self-Review

- Coverage: all three 01.04 target levels have an owning task; no neighboring type or topic is included.
- Steps: each task has tests, implementation, verification and documentation; existing Basic remains frozen.
- Interfaces: all answers use the current `Task`, `InputContract`, answer and private solution contracts.
- Review focus: nested boundaries, denominator roots, equivalent sets, invalid input and historical replay are assigned tests.
- Limits: source-item provenance and production authenticated UI remain separate readiness questions.
