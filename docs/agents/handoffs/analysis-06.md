# HANDOFF — Analysis 06: derivative applications

Agent: Codex
Accountable human: Bohdan
Issue / PR: Issue #330; no PR opened because its push/PR approval boundary has not been crossed
Branch: `codex/analysis-06-derivative-applications`
Base commit: `1f5cde82217c9f35013104c1318bcbbaea6dce43`
Head commit: `405739491cfbd1c817f77e1f3ab53d4050ea6e21`
Current status: Implementation and local verification complete; local branch only; awaiting approval to push

Scope:
- Implement the nine requested topic-06 exercise types at Basic, Middle and Advanced levels.
- Keep the implementation inside Analysis topic 06 and its required registry, selector, curriculum and test surfaces.
- Keep coverage readiness unassessed because source-item alignment and publication readiness are not established.

Files changed:
- `backend/app/engine/generators/_derivative_applications.py`
- `backend/app/engine/generators/analysis_limits.py`
- `backend/app/engine/topics/analysis_exercises.py`
- `backend/tests/test_engine_derivative_applications.py`
- `backend/tests/test_engine_analysis_exercise_selection.py`
- `frontend/src/data/analysisExercises.ts`
- `frontend/src/data/analysisGroups.ts`
- `frontend/src/pages/CurriculumPage.test.tsx`
- `docs/architecture/analysis_curriculum_target_coverage.csv` (only rows 06.01–06.09)
- `docs/agents/handoffs/analysis-06-07-progress.md`
- `docs/superpowers/plans/2026-12-03-analysis-06-derivative-applications.md`

Completed work:
- Added detailed, six-step families for tangent/normal lines, monotonicity, local and global extrema, convexity, the Mean Value Theorem, L’Hôpital limits, applied optimization and related rates.
- Covered derivative sign edge cases, repeated roots, poles, nonattainment on open intervals, all valid theorem points, boundary candidates and signed rate units.
- Exposed a separate section-06 curriculum group with all nine types and three levels; preserved section 05 as its own group.
- Connected each of the 27 level choices to a registered version and the existing answer-input contract. Production issuance checks confirm the correct answer and hide private answer/generator data from the public projection.
- Updated only the 27 section-06 target-coverage rows; readiness remains `unassessed`.

Verification commands and exact results:
- `python -m app.engine.catalogue` — verified 224 cells, 15,584 codes and 2,864 exercise codes.
- `python -m pytest -q -x --tb=short tests/test_engine_derivative_applications.py` — 9 passed.
- `python -m pytest -q -x --tb=short tests/test_engine_analysis_exercise_selection.py -k 'derivative_application_issuance or derivative_applications_section_has_all_nine_types or every_version_has_prepared_problems or selection_draws_each_version_evenly and differential'` — 62 passed, 529 deselected.
- `npm test -- --run src/pages/CurriculumPage.test.tsx` — 6 passed.
- `npm run typecheck` — passed.
- `npm run lint` — passed.
- `python scripts/pre-push.py --no-db` — ruff check, ruff format and mypy passed.
- `python scripts/test-db.py --sql-only --wsl` — migrations, RLS isolation and hosted-check SQL passed.
- Generated 50 seeds for each of the 27 mapped level versions; 1,350 tasks and all 9,450 statement/solution-step TeX fields passed KaTeX with `throwOnError` and `strict: error`.
- Inspected `/practice` at 390 px: all nine section-06 types were visible and the measured document width was 375 px (no horizontal overflow).
- `git diff --check` — passed.

Checks not run and why:
- `python scripts/pre-push.py` was attempted as required but the WSL `pytest -m db` step remained waiting on the math worker for about 15 minutes; the run was interrupted after it stopped making observable progress. The no-DB pre-push checks and SQL-only isolation checks passed, but the full DB API integration is unverified.
- Exact local-analysis-preview equivalence was not run because its backend and frontend files are modified by open draft PR #319; those files were left untouched. Production issuance, answer checking, the curriculum UI test and the responsive page inspection were used instead.
- Hosted CI and authenticated production behavior were not checked; no push or PR has been made.

Open findings and risks:
- Full DB API integration remains unverified due the stalled local math-worker test run.
- Topic-06 rows are candidates, not readiness claims; source-item alignment and publication readiness remain unassessed.
- Preview-specific integration with PR #319’s concurrently changed files needs a later coordinated check.

Dependencies:
- Issue #331 (topic 07) depends on #330. Begin topic 07 only after #330 is pushed, merged and completed in the queue.
- Do not close #330 or update project status/order until the repository’s post-merge issue procedure is run.

Potential overlap with the other agent:
- Draft PR #319 owns `backend/local_analysis_preview.py` and `frontend/src/localAnalysisPreview.tsx`; neither file was changed.

Uncommitted changes or recovery instructions:
- No implementation changes are uncommitted in this worktree.
- The original checkout `C:\Code\mathloop-analysis-codex` remains on `main`; its pre-existing untracked `.playwright-mcp/` and `frontend/tsconfig.tsbuildinfo` are preserved and were not staged.
- The ignored engine catalogue and local npm dependencies are local-only.

Review status (if requested):
- No independent review requested; deterministic math, contract, 50-seed and KaTeX checks are recorded above.

Merge status:
- Not pushed, no PR opened, not merged; no hosted CI or production changes.

Next concrete action:
- Obtain explicit approval to push `codex/analysis-06-derivative-applications` at `405739491cfbd1c817f77e1f3ab53d4050ea6e21`; then open draft PR #330 only after separate authorization for that outward-facing action. After #330 merges and the Issue queue is finished, start topic 07.

Message for the other agent:
- Topic 06 is locally complete on `codex/analysis-06-derivative-applications` at `405739491cfbd1c817f77e1f3ab53d4050ea6e21`. Do not edit the files owned by PR #319; exact preview integration remains pending.
