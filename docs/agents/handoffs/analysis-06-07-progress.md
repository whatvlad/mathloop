# Analysis 06–07 progress

Accountable human: Bohdan
Implementation agent: Codex
Issues: #330 (active), #331 (after #330)
Branch: `codex/analysis-06-derivative-applications`
Base commit: `1f5cde82217c9f35013104c1318bcbbaea6dce43`
Current status: in progress; local only; no push, PR, merge or hosted CI

## Decision log

- Scope: implement only requested topics 06 and 07, serially; complete 06 before starting 07.
- Queue: place #330 then #331 first because the owner explicitly prioritized these computational topics and #244 is the later proof/sketch phase.
- Existing content: reuse existing immutable versioned families and answer contracts; add a new family/version only for a matrix gap or an observed defect.
- Verification: test first for every discovered defect, then check multiple seeds and edge cases, exact answer contracts, raw TeX/KaTeX and reveal privacy.
- PR #319: keep its changed preview/rendering files untouched while the draft is open; use non-overlapping checks where possible and reassess before preview integration.
- Selection audit: expose section 06 in the existing differential-calculus menu and map only registered current families; do not relabel measurement-error exercises as related-rates coverage.
- Coverage assessment: replace the nine section-06 not_located/contract-gap rows only with mapped, detailed families; keep readiness unassessed because source-item alignment and release readiness are not established.
- Solution depth: remap section-06 levels that previously used three-step generic finish() solutions to section-specific six-step families so each critical point, sign test, candidate comparison and classification is explicit.
- New-family design: add theorem, parameter-edge, open-interval, motion/related-rate, normal-line, detailed optimization and explicit L'Hôpital families in the section-specific provider; use the existing registry contracts and keep all formulas in the current symbolic engine.
- UI: expose section 06 as a separate exercise-type entry while keeping sections 05 and 06 distinct in the production curriculum menu.
- Preview overlap workaround: PR #319 owns `backend/local_analysis_preview.py` and `frontend/src/localAnalysisPreview.tsx`; leave both untouched and verify production issuance plus the non-overlapping curriculum UI instead.
- Responsive preview: use the production curriculum page at 390 px and verify all nine topic-06 links are present with no horizontal overflow; do not touch the preview files owned by PR #319.
- Release: no push, PR, merge, issue closure, production change or hosted Actions without the owner’s approval.

## Progress

- [x] Read repository and personal MathLoop instructions, current Analysis I architecture and issue/queue state.
- [x] Create Issues #330/#331 and order them before deferred proof/sketch work.
- [x] Create isolated worktree from current `main` at the recorded base.
- [x] Audit the target coverage rows for topic 06; all 27 target cells are currently marked unassessed.
- [x] Implement and inspect all topic 06 types; update only rows 06.01–06.09, retaining unassessed readiness.
- [x] Complete topic 06 HANDOFF and keep changes local pending push approval; implementation commit is 405739491cfbd1c817f77e1f3ab53d4050ea6e21.
- [ ] Implement, test and inspect all topic 07 types and update only rows 07.01–07.06.
- [ ] Complete topic 07 HANDOFF and keep changes local pending push approval.

## Verification log

- Baseline tests: not run yet.
- First selector regression: added nine-type expectation; confirmed RED because production selector currently offers only section 05.
- Derivative family edge/regression tests: 9 passed after detailed remapping, including 50-seed rendering per mapped family and parameter cases for positive/zero/negative derivative structure.
- Existing derivative/extrema/convexity oracle subset: 10 passed over 25 seeds each.
- Production exercise pool: built the ignored engine catalogue (224 cells, 15,584 codes; 2,864 exercise codes); three differential-calculus level cells prepared successfully.
- Frontend curriculum test: 6 passed after adding the section 06 entry; `npm ci --ignore-scripts --no-audit --no-fund` installed 192 local packages.
- Topic-06 regression tests after detailed remapping: 9 derivative-family tests and 62 selector/issuance/pool tests passed; the correct answer for each of the 27 mapped level versions passes its production input contract, with private answers omitted from the public projection.
- Topic-06 rendering: 1,350 generated tasks across all 27 mapped level versions and 9,450 statement/solution-step fields passed strict KaTeX parsing; mapped families were generated across 50 seeds each.
- Responsive UI inspection: the derivative-applications group showed its nine topic types at a 390 px viewport; measured document width was 375 px (no horizontal overflow).
- Pre-push gate: the full `python scripts/pre-push.py` stalled in WSL during `pytest -m db` for about 15 minutes while waiting on the math worker and was interrupted; fallback `python scripts/pre-push.py --no-db` passed ruff, format and mypy, and `python scripts/test-db.py --sql-only --wsl` passed migrations/RLS/hosted-check SQL. Full DB API integration remains unverified.
- Full preview equivalence is not run because its backend/frontend preview files overlap open PR #319; verify with production selection and UI tests without touching those files.
- Hosted CI: not run.
