# HANDOFF — Analysis 06: derivative applications

Agent: Codex
Accountable human: Bohdan
Issue / PR: Issue #330; draft PR #332 (https://github.com/whatvlad/mathloop/pull/332)
Branch: `codex/analysis-06-derivative-applications`
Base commit: `1f5cde82217c9f35013104c1318bcbbaea6dce43`
Head commit: `ba6d6bdf93c61535a0184a971655a67c0146f262` (latest pushed commit; local follow-up changes remain uncommitted)
Current status: Topic-06 content and follow-up regressions are locally verified; the dependency and test-helper fixes are not yet pushed. PR #332 remains draft pending the final follow-up push and hosted CI.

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
- Full `python scripts/pre-push.py` in WSL — ruff, format, mypy and `test-db.py` passed (654 s).
- Updated deterministic DB case `functions-and-sequences / sequence-limits / level 1` — 1 passed in WSL; regression forces the rational-growth member and ensures public `inf` serialization.
- New serializer regression — 2 passed in WSL.
- `pip-audit -r backend/requirements.txt --disable-pip --no-deps` in WSL — no known vulnerabilities found after pinning `filelock==4.3.0`.
- Latest full `python scripts/pre-push.py` in WSL: mypy and DB/E2E passed (DB: 1,531 passed); Ruff check and format flagged only the new serializer test formatting. That file was autoformatted in WSL; its two tests and its Ruff check/format check then passed. No implementation semantics changed after the full run.
- The prior random DB failure came from the existing section-02 `sequence-limits` case serializing SymPy's `oo` for the public contract. The serializer helper was fixed and regression coverage added; no section-02 exercise content changed.
- `python scripts/test-db.py --native -- tests/test_practice_api.py::test_analysis_exercise_checks_reveals_reopens_and_shares` in WSL — 8 passed.
- Hosted PR #332 short CI run `47803799165`: `Frontend` and `Changed areas` passed; `Security` failed because `pip-audit` reported 30 advisories for pinned `filelock 4.2.4`; `Backend`, `Database isolation` and `Worksheet TeX` skipped because the PR was draft. Rerun after `ba6d6bd` was pending at last check; no full ready-for-review run is complete.
- Earlier topic-06 verification is recorded in the prior commits: generator suite, 50-seed rendering, 1,350 generated tasks, strict KaTeX parsing of 9,450 fields, curriculum UI checks and responsive inspection.

Checks not run and why:
- No final all-green full `pre-push.py` run after formatting the new serializer test; its full DB, mypy and E2E components passed, and the isolated style checks passed after formatting.
- No ready-for-review hosted CI run: the short draft run has a failing Security job, and marking ready starts the full billed workflow.
- No topic-07 implementation yet; Issue #331 depends on #330.

Open findings and risks:
- PR #319 was closed as superseded by merged PR #322 (`9aa5fce`), which is already in PR #332's base. The preview-file overlap is resolved.
- Full WSL verification passed once, but the random section-02 `sequence-limits` case is reproducibly invalid for `oo` on baseline `main` and can make CI flaky. Do not change section 02 under the current scope without owner authorization.
- Hosted Security must pass after the `filelock` update before merge.
- Topic-06 readiness remains `unassessed`; source-item alignment and publication readiness are not established.

Dependencies:
- Issue #331 (topic 07) depends on #330. Do not start topic 07 until #330 merges and its queue steps are complete.
- After merge, run `python scripts/finish-issue.py 330` and then `--apply` as required.

Potential overlap with the other agent:
- PR #319 was superseded and closed after PR #322 merged; no active preview-file owner overlap remains.

Uncommitted changes or recovery instructions:
- Follow-up implementation commit `a3088e51c39f00ae5aebd838f04785e2336a49af` and handoff update commit `ba6d6bdf93c61535a0184a971655a67c0146f262` are pushed to PR #332.
- The branch is `codex/analysis-06-derivative-applications`; local follow-up test/security fixes and these handoff edits remain uncommitted.
- The original checkout's untracked `.playwright-mcp/` and `frontend/tsconfig.tsbuildinfo` are preserved and were not staged.

Review status (if requested):
- No independent review requested.

Merge status:
- PR #332 is open as a draft; follow-up fixes are not yet pushed and no merge has occurred.

Next concrete action:
- Commit and push the verified serializer/security fixes, rerun draft CI, mark PR #332 ready when short checks pass, then merge only after the full hosted CI is green.

Message for the other agent:
- Section 06 adds its nine exercise mode names to the API and local preview schemas/dispatch because generation was rejected before the generator ran. PR #319 was superseded by merged PR #322, so the file overlap is resolved.
