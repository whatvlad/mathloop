# Analysis 06–07 progress

Accountable human: Bohdan
Implementation agent: Codex
Issues: #330 (active), #331 (after #330)
Branch: `codex/analysis-06-derivative-applications`
Base commit: `1f5cde82217c9f35013104c1318bcbbaea6dce43`
Current status: topic-06 draft PR #332 is open; initial push and short hosted CI occurred. A local API/preview fix is committed but not pushed; topic 07 has not started.

## Decision log

- Scope: implement only requested topics 06 and 07, serially; complete 06 before starting 07.
- Queue: place #330 then #331 first because the owner explicitly prioritized these computational topics and #244 is the later proof/sketch phase.
- Existing content: reuse existing immutable versioned families and answer contracts; add a new family/version only for a matrix gap or an observed defect.
- Verification: test first for every discovered defect, then check multiple seeds and edge cases, exact answer contracts, raw TeX/KaTeX and reveal privacy.
- PR #319 overlap: it remains a draft and owns `backend/local_analysis_preview.py`. Full WSL verification showed that section-06 mode names must be added to the API and preview validators; the preview edit is committed locally and needs coordination before pushing.
- Selection audit: expose section 06 in the existing differential-calculus menu and map only registered current families; do not relabel measurement-error exercises as related-rates coverage.
- Coverage assessment: replace the nine section-06 not_located/contract-gap rows only with mapped, detailed families; keep readiness unassessed because source-item alignment and release readiness are not established.
- Solution depth: remap section-06 levels that previously used three-step generic finish() solutions to section-specific six-step families so each critical point, sign test, candidate comparison and classification is explicit.
- New-family design: add theorem, parameter-edge, open-interval, motion/related-rate, normal-line, detailed optimization and explicit L'Hôpital families in the section-specific provider; use the existing registry contracts and keep all formulas in the current symbolic engine.
- UI: expose section 06 as a separate exercise-type entry while keeping sections 05 and 06 distinct in the production curriculum menu.
- Preview integration: PR #319 still owns `backend/local_analysis_preview.py`; the API contract regression showed the nine new types also need validation/dispatch there. A local change is committed, and the overlap needs reconciliation before push. The A2A service was unavailable.
- Responsive preview: the production curriculum page at 390 px showed all nine topic-06 links with no horizontal overflow; local preview UI was not visually inspected after its backend contract update.
- Release: obtain approval before every push; do not merge without green full CI. The user authorized the first push and opening PR #332, but has not approved the follow-up push.

## Progress

- [x] Read repository and personal MathLoop instructions, current Analysis I architecture and issue/queue state.
- [x] Create Issues #330/#331 and order them before deferred proof/sketch work.
- [x] Create isolated worktree from current `main` at the recorded base.
- [x] Audit the target coverage rows for topic 06; all 27 target cells are currently marked unassessed.
- [x] Implement and inspect all topic 06 types; update only rows 06.01–06.09, retaining unassessed readiness.
- [x] Push the initial topic-06 implementation and open draft PR #332; current PR head is 8aaf44fa26e580ab15d10f2f30566844ba548366.
- [x] Add an API/preview validation regression fix after the full DB suite exposed a rejected section-06 mode; local commit a3088e51c39f00ae5aebd838f04785e2336a49af is not pushed.
- [ ] Resolve the PR #319 preview overlap and the full-DB section-02 answer-check failure before marking section 06 complete.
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
- Full WSL pre-push after the API fix: ruff, format and mypy passed; DB suite reported 1 failed, 1,530 passed and 18,561 deselected; migration/RLS/hosted-check SQL passed. The failure is an older section-02 `sequence-limits` case on `analysis1-limits-rational-growth-v2`; exact focused case passed once on `origin/main`, but failed on the feature branch.
- Hosted PR #332 short CI: Frontend and Changed areas passed; Security failed on pinned `filelock 4.2.4` advisories; Backend, Database isolation and Worksheet TeX skipped because the PR is draft.
- Full preview equivalence is not run because the backend preview file overlaps open PR #319; the new type names are covered by an API and preview request-model regression.
- PR #319 remains open and overlaps `backend/local_analysis_preview.py`; A2A connection refused, so the owner has not been reached.
