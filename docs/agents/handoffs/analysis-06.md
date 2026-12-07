# HANDOFF — Analysis 06: derivative applications

Agent: Codex
Accountable human: Bohdan
Issue / PR: Issue #330; draft PR #332 (https://github.com/whatvlad/mathloop/pull/332)
Branch: `codex/analysis-06-derivative-applications`
Base commit: `1f5cde82217c9f35013104c1318bcbbaea6dce43`
Head commit: `a3088e51c39f00ae5aebd838f04785e2336a49af` (latest implementation commit; this handoff update follows it)
Current status: Topic-06 content and regression fix are committed locally. A push is not authorized yet. PR #332 remains draft and cannot be merged: hosted Security failed, and the full local database gate has an unresolved failure in an older section-02 case.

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
- `frontend/src/data/analysisExercises.ts`
- `frontend/src/data/analysisGroups.ts`
- `frontend/src/pages/CurriculumPage.test.tsx`
- `docs/architecture/analysis_curriculum_target_coverage.csv` (only rows 06.01–06.09)
- `docs/agents/handoffs/analysis-06-07-progress.md`
- `docs/superpowers/plans/2026-12-03-analysis-06-derivative-applications.md`
- `docs/agents/handoffs/analysis-06.md`

Completed work:
- Added detailed exercise families for tangent/normal lines, monotonicity, local and global extrema, convexity, Mean Value Theorem, L’Hôpital limits, applied optimization and related rates.
- Connected all 27 section-06 type/level choices to registered versions and existing answer contracts. Prior issuance checks confirm correct answers and keep private answers and generator data out of public projections.
- Full WSL integration exposed an API validation omission: the API and local preview rejected the nine new mode names before generation. Added the missing Literal values and preview dispatch set, plus a regression test that checks every derivative exercise type against both request models.
- Updated the shared preview file while PR #319 is still open; see the coordination risk below. No message could be sent through A2A because the A2A service connection was refused.

Verification commands and exact results:
- `python -m pytest -q -x --tb=short tests/test_analysis_exercise_api_contract.py tests/test_engine_derivative_applications.py` — 10 passed.
- `python -m pytest -q -x --tb=short tests/test_engine_analysis_exercise_selection.py -k differential` — 145 passed, 437 deselected.
- `python -m pytest -q -x --tb=short tests/test_engine_analysis_exercise_selection.py -k tangent` — 11 passed, 571 deselected.
- Full `python scripts/pre-push.py` in WSL after the API fix: ruff, format and mypy passed; `pytest -m db` reported 1 failed, 1,530 passed and 18,561 deselected; migration/RLS/hosted-check SQL passed. Failure: existing parameter case `functions-and-sequences / sequence-limits / level 1` received an invalid result for its computed correct answer. The failing record used `analysis1-limits-rational-growth-v2` and expected 4/3. No section-02 content was changed.
- `python scripts/test-db.py --native -- tests/test_practice_api.py::test_analysis_exercise_checks_reveals_reopens_and_shares` in WSL — 8 passed. A repeat of the exact `sequence-limits` parameter failed on the feature branch; the exact parameter passed once on `origin/main`, so the difference needs investigation before calling the full gate green.
- Hosted CI on PR #332: `Frontend` and `Changed areas` passed; `Security` failed because `pip-audit` reports 30 advisories for pinned `filelock 4.2.4` in `backend/requirements.txt`; `Backend`, `Database isolation` and `Worksheet TeX` skipped because the PR is draft. No full ready-for-review run is complete.
- Earlier topic-06 verification is recorded in the prior commits: generator suite, 50-seed rendering, 1,350 generated tasks, strict KaTeX parsing of 9,450 fields, curriculum UI checks and responsive inspection.

Checks not run and why:
- No final green full `pre-push.py`: the full database suite has the unresolved section-02 parameter failure described above.
- No ready-for-review hosted CI run: the short draft run has a failing Security job, and marking ready starts the full billed workflow.
- No topic-07 implementation yet; Issue #331 depends on #330.

Open findings and risks:
- PR #319 remains open as a draft and also changes `backend/local_analysis_preview.py`. The section-06 preview fix overlaps that file; coordinate with its owner before pushing or integrating this change. A2A service calls failed with connection refused.
- Full WSL DB verification is not green because of the section-02 `sequence-limits` failure; do not change section-02 under the current scope without owner authorization.
- Hosted Security must be resolved or explicitly accepted through the repository's normal process before merge; the affected dependency file is outside the 06/07 content scope.
- Topic-06 readiness remains `unassessed`; source-item alignment and publication readiness are not established.

Dependencies:
- Issue #331 (topic 07) depends on #330. Do not start topic 07 until #330 merges and its queue steps are complete.
- After merge, run `python scripts/finish-issue.py 330` and then `--apply` as required.

Potential overlap with the other agent:
- PR #319 overlaps `backend/local_analysis_preview.py`; coordinate before push. A2A is currently unreachable.

Uncommitted changes or recovery instructions:
- Implementation commits are local in this worktree; the new follow-up implementation commit is `a3088e51c39f00ae5aebd838f04785e2336a49af`.
- The pushed PR branch currently ends at `8aaf44fa26e580ab15d10f2f30566844ba548366`; the follow-up commit has not been pushed.
- The original checkout's untracked `.playwright-mcp/` and `frontend/tsconfig.tsbuildinfo` are preserved and were not staged.

Review status (if requested):
- No independent review requested.

Merge status:
- PR #332 is open as a draft; no merge. Latest short hosted checks are not green.

Next concrete action:
- Resolve the overlapping preview-file ownership and the failing local section-02 DB check without expanding content scope. Then obtain explicit approval before pushing the follow-up commit; rerun the shortened hosted checks and wait for a green full CI before merge.

Message for the other agent:
- PR #332 adds section-06 exercise modes to `backend/local_analysis_preview.py` because both API and preview schema validation rejected them. Please reconcile this edit with your open PR #319 before either branch is merged. A2A was unavailable, so this handoff needs to be transferred manually.
