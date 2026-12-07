# HANDOFF — Analysis 06: derivative applications

Agent: Codex
Accountable human: Bohdan
Issue / PR: Issue #330; draft PR #332 (https://github.com/whatvlad/mathloop/pull/332)
Branch: `codex/analysis-06-derivative-applications`
Base commit: `1f5cde82217c9f35013104c1318bcbbaea6dce43`
Head commit: `2ac54e166388f02611570cd7c63432e3c47fdebd` (topic-06 preview UI fix; this handoff update follows it)
Current status: PR #332 is ready at pushed commit `de4e631aa5349c681efd3af3c075eec6145612d5`. The local-preview UI fix is committed locally as `2ac54e1` and needs a follow-up push and fresh hosted CI before merge.

Scope:
- Implement the nine requested topic-06 exercise types at Basic, Middle and Advanced levels.
- Fix the public API and local preview validation for the new topic-06 exercise modes.
- Do not change exercise content outside topics 06 and 07.

Files changed:
- `backend/app/engine/generators/_derivative_applications.py`
- `backend/app/engine/generators/analysis_limits.py`
- `backend/app/engine/topics/analysis_exercises.py`
- `backend/app/api/practice.py` (accept the nine section-06 modes)
- `backend/local_analysis_preview.py` (accept and dispatch the nine section-06 modes)
- `backend/tests/test_engine_derivative_applications.py`
- `backend/tests/test_engine_analysis_exercise_selection.py`
- `backend/tests/test_analysis_exercise_api_contract.py`
- `backend/tests/test_practice_api.py` (regression coverage for public infinity answer serialization)
- `backend/tests/test_practice_api_answer_helpers.py` (serializer unit regression)
- `backend/requirements.txt` (`filelock` security update to 4.3.0)
- `frontend/src/data/analysisExercises.ts`
- `frontend/src/data/analysisGroups.ts`
- `frontend/src/pages/CurriculumPage.test.tsx`
- `frontend/src/localAnalysisPreview.tsx` (make all nine topic-06 exercise types selectable in the local preview)
- `frontend/src/localAnalysisPreview.test.tsx`
- `docs/architecture/analysis_curriculum_target_coverage.csv` (only rows 06.01–06.09)
- `docs/agents/handoffs/analysis-06-07-progress.md`
- `docs/superpowers/plans/2026-12-03-analysis-06-derivative-applications.md`
- `docs/agents/handoffs/analysis-06.md`

Completed work:
- Added detailed exercise families for tangent/normal lines, monotonicity, local and global extrema, convexity, Mean Value Theorem, L’Hôpital limits, applied optimization and related rates.
- Connected all 27 section-06 type/level choices to registered versions and existing answer contracts. Prior issuance checks confirm correct answers and keep private answers and generator data out of public projections.
- Full WSL integration exposed an API validation omission: the API and local preview rejected the nine new mode names before generation. Added the missing Literal values and preview dispatch set, plus a regression test that checks every derivative exercise type against both request models.
- Updated the isolated local preview to list and request all nine section-06 exercise types; its three-level selector uses the same server contracts as the production curriculum.

Verification commands and exact results:
- `python -m pytest -q -x --tb=short tests/test_analysis_exercise_api_contract.py tests/test_engine_derivative_applications.py` — 10 passed.
- `python -m pytest -q -x --tb=short tests/test_engine_analysis_exercise_selection.py -k differential` — 145 passed, 437 deselected.
- `python -m pytest -q -x --tb=short tests/test_engine_analysis_exercise_selection.py -k tangent` — 11 passed, 571 deselected.
- `npm test -- --run src/localAnalysisPreview.test.tsx` — 9 passed after regression fix (initially failed because the local tree lacked section 06 and still said Topics 01–05).
- Frontend full local checks after the preview fix: `npm run lint`, `npm run typecheck`, `npm test -- --run` (73 files, 985 tests passed), and `npm run build` all passed. Build reports the existing >500 kB chunk advisory.
- Browser preview inspection: generated and revealed a tangent/normal example at 914 px desktop and 390 px viewport. The 390 px CSS document width was 375 px (no horizontal overflow); 8 KaTeX nodes, 0 KaTeX errors; six separate solution steps and no visible numbering.
- Full `python scripts/pre-push.py` in WSL — ruff, format, mypy and `test-db.py` passed (654 s).
- Updated deterministic DB case `functions-and-sequences / sequence-limits / level 1` — 1 passed in WSL; regression forces the rational-growth member and ensures public `inf` serialization.
- New serializer regression — 2 passed in WSL.
- `pip-audit -r backend/requirements.txt --disable-pip --no-deps` in WSL — no known vulnerabilities found after pinning `filelock==4.3.0`.
- Latest full `python scripts/pre-push.py` in WSL: mypy and DB/E2E passed (DB: 1,531 passed); Ruff check and format initially flagged only the new serializer test formatting. After applying Ruff formatting, its unit tests (2) and isolated Ruff/format checks passed. No Python implementation semantics changed after the full run.
- The prior random DB failure came from the existing section-02 `sequence-limits` case serializing SymPy's `oo` for the public contract. The serializer helper was fixed and regression coverage added; no section-02 exercise content changed.
- `python scripts/test-db.py --native -- tests/test_practice_api.py::test_analysis_exercise_checks_reveals_reopens_and_shares` in WSL — 8 passed.
- Hosted PR #332 run `47876313938` on `de4e631`: `Frontend`, `Security`, `Changed areas`, `Backend` and `Database isolation` passed; `Worksheet TeX` skipped by the PR workflow configuration. Fresh hosted CI is required after pushing the local-preview UI fix.
- Earlier topic-06 verification is recorded in the prior commits: generator suite, 50-seed rendering, 1,350 generated tasks, strict KaTeX parsing of 9,450 fields, curriculum UI checks and responsive inspection.

Checks not run and why:
- The full WSL `pre-push.py` was not rerun after formatting the serializer test; its DB, mypy and E2E components passed, and isolated style checks passed after formatting.
- No fresh ready-for-review hosted CI run for the newly committed local-preview UI fix yet.
- No topic-07 implementation yet; Issue #331 depends on #330.

Open findings and risks:
- PR #319 was closed as superseded by merged PR #322 (`9aa5fce`), which is already in PR #332's base. The preview-file overlap is resolved.
- Topic-06 readiness remains `unassessed`; source-item alignment and publication readiness are not established.

Dependencies:
- Issue #331 (topic 07) depends on #330. Do not start topic 07 until #330 merges and its queue steps are complete.
- After merge, run `python scripts/finish-issue.py 330` and then `--apply` as required.

Potential overlap with the other agent:
- PR #319 was superseded and closed after PR #322 merged; no active preview-file owner overlap remains.

Uncommitted changes or recovery instructions:
- Follow-up implementation commit `a3088e51c39f00ae5aebd838f04785e2336a49af` and handoff update commit `ba6d6bdf93c61535a0184a971655a67c0146f262` are pushed to PR #332.
- The branch is `codex/analysis-06-derivative-applications`; local-preview UI fix `2ac54e1` and this handoff update are not yet pushed.
- The original checkout's untracked `.playwright-mcp/` and `frontend/tsconfig.tsbuildinfo` are preserved and were not staged.

Review status (if requested):
- No independent review requested.

Merge status:
- PR #332 is open and ready for review at `de4e631`; full hosted CI was green on that SHA, and the local-preview UI fix still needs to be pushed and reverified.

Next concrete action:
- Push the locally verified local-preview UI fix and handoff update, then merge #332 only after full hosted CI passes on the new head.

Message for the other agent:
- Section 06 adds its nine exercise mode names to the API and local preview schemas/dispatch because generation was rejected before the generator ran. PR #319 was superseded by merged PR #322, so the file overlap is resolved.
