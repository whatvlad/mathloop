# Analysis 06–07 progress

Accountable human: Bohdan
Implementation agent: Codex
Issues: #330 (active), #331 (after #330)
Branch: `codex/analysis-06-derivative-applications`
Base commit: `1f5cde82217c9f35013104c1318bcbbaea6dce43`
Current status: topic-06 PR #332 is ready at pushed commit de4e631aa5349c681efd3af3c075eec6145612d5; full hosted CI is green. Local-preview UI fix 2ac54e1 and handoff update are committed locally and require a follow-up push plus fresh CI. Topic 07 has not started.

## Decision log

- Scope: implement only requested topics 06 and 07, serially; complete 06 before starting 07.
- Queue: place #330 then #331 first because the owner explicitly prioritized these computational topics and #244 is the later proof/sketch phase.
- Existing content: reuse existing immutable versioned families and answer contracts; add a new family/version only for a matrix gap or an observed defect.
- Verification: test first for every discovered defect, then check multiple seeds and edge cases, exact answer contracts, raw TeX/KaTeX and reveal privacy.
- PR #319: closed as superseded by merged PR #322 (merge `9aa5fce`), which is already in the base of #332. The section-06 preview validator/dispatch update is pushed in #332.
- Selection audit: expose section 06 in the existing differential-calculus menu and map only registered current families; do not relabel measurement-error exercises as related-rates coverage.
- Coverage assessment: replace the nine section-06 not_located/contract-gap rows only with mapped, detailed families; keep readiness unassessed because source-item alignment and release readiness are not established.
- Solution depth: remap section-06 levels that previously used three-step generic finish() solutions to section-specific six-step families so each critical point, sign test, candidate comparison and classification is explicit.
- New-family design: add theorem, parameter-edge, open-interval, motion/related-rate, normal-line, detailed optimization and explicit L'Hôpital families in the section-specific provider; use the existing registry contracts and keep all formulas in the current symbolic engine.
- UI: expose section 06 as a separate exercise-type entry while keeping sections 05 and 06 distinct in the production curriculum menu.
- Preview integration: API contract regression showed the nine new types also need validation/dispatch in `backend/local_analysis_preview.py`; PR #319 was superseded by merged PR #322, resolving overlap.
- Responsive preview: production curriculum and the local generated tangent/normal example were inspected at 390 px; measured document width was 375 px. Local preview showed all nine topic-06 types, six distinct solution steps, 8 KaTeX nodes and no KaTeX errors.
- Release: obtain approval before every push; do not merge without green full CI. The user authorized completion of pushes and merges for topics 06 and 07; follow-up commits are pushed.

## Progress

- [x] Read repository and personal MathLoop instructions, current Analysis I architecture and issue/queue state.
- [x] Create Issues #330/#331 and order them before deferred proof/sketch work.
- [x] Create isolated worktree from current `main` at the recorded base.
- [x] Audit the target coverage rows for topic 06; all 27 target cells are currently marked unassessed.
- [x] Implement and inspect all topic 06 types; update only rows 06.01–06.09, retaining unassessed readiness.
- [x] Push the initial topic-06 implementation and open draft PR #332; current PR head is 8aaf44fa26e580ab15d10f2f30566844ba548366.
- [x] Add an API/preview validation regression fix after the full DB suite exposed a rejected section-06 mode; commit a3088e51c39f00ae5aebd838f04785e2336a49af is pushed.
- [x] Close PR #319 as superseded by merged PR #322; preview-file overlap resolved.
- [x] Commit and push the test-helper infinity serialization regression and `filelock==4.3.0` security update; full hosted CI is green.
- [ ] Push the local-preview UI and regression fix; merge #330 after its fresh hosted CI passes.
- [ ] Implement, test and inspect all topic 07 types and update only rows 07.01–07.06.
- [ ] Complete topic 07 HANDOFF and keep changes local pending push approval.

## Verification log

- Baseline targeted database case: the `sequence-limits` API parameter passed once on `origin/main`, but failed on the feature branch with `analysis1-limits-rational-growth-v2`; the full DB failure remains unresolved.
- First selector regression: added nine-type expectation; confirmed RED because production selector currently offers only section 05.
- Derivative family edge/regression tests: 9 passed after detailed remapping, including 50-seed rendering per mapped family and parameter cases for positive/zero/negative derivative structure.
- Existing derivative/extrema/convexity oracle subset: 10 passed over 25 seeds each.
- Production exercise pool: built the ignored engine catalogue (224 cells, 15,584 codes; 2,864 exercise codes); three differential-calculus level cells prepared successfully.
- Frontend curriculum test: 6 passed after adding the section 06 entry; `npm ci --ignore-scripts --no-audit --no-fund` installed 192 local packages.
- Topic-06 regression tests after detailed remapping: 9 derivative-family tests and 62 selector/issuance/pool tests passed; the correct answer for each of the 27 mapped level versions passes its production input contract, with private answers omitted from the public projection.
- Topic-06 rendering: 1,350 generated tasks across all 27 mapped level versions and 9,450 statement/solution-step fields passed strict KaTeX parsing; mapped families were generated across 50 seeds each.
- Responsive UI inspection: the derivative-applications group showed its nine topic types at a 390 px viewport; measured document width was 375 px (no horizontal overflow). Local preview UI was not visually inspected after the backend contract update.
- Current contract regression: `python -m pytest -q -x --tb=short tests/test_analysis_exercise_api_contract.py tests/test_engine_derivative_applications.py` — 10 passed; selector suite with `-k differential` — 145 passed, 437 deselected.
- Full WSL pre-push after follow-up fixes: DB/E2E passed (1,531 DB tests), as did mypy; Ruff check/format flagged only the new test file's formatting. After applying Ruff formatting, its unit tests (2) and isolated Ruff/format checks passed. The targeted DB `sequence-limits` case passed with the answer serialization regression applied.
- WSL `pip-audit` on pinned requirements (`--disable-pip --no-deps`): no known vulnerabilities after updating filelock from 4.2.4 to 4.3.0.
- Hosted PR #332 short CI: Frontend and Changed areas passed; Security failed on pinned `filelock 4.2.4` advisories; Backend, Database isolation and Worksheet TeX skipped because the PR was draft. Rerun required after dependency update.
- Hosted PR #332 run 47876313938 on de4e631: Frontend, Security, Changed areas, Backend and Database isolation passed; Worksheet TeX skipped by workflow configuration.
- Local preview UI regression: focused test was red because section-06 types were not selectable and the header still said Topics 01–05; after exposing the nine types and updating the header, focused test passes. Full frontend test run: 73 files, 985 tests passed; lint, typecheck and build passed.
- Full preview equivalence is not run; the new type names are covered by an API and preview request-model regression.
- PR #319 was closed as superseded by #322; no active preview-file overlap remains.
