# Analysis section 07 handoff

Agent: Codex (with authorized read-only Claude A2A audit and mathematical review)
Accountable human: Bohdan
Issue / PR: #331 / no PR created yet
Branch: `codex/analysis-07-antiderivative-methods-integrated`
Base commit: `ad95837a6708d2927f2c45820e372a4e2c87242c`
Head commit: `d07bcde4dd90fed694736bb9fc6b722f0b75f706` (implementation and preview integration; this handoff follows in a documentation commit)
Current status: Local implementation complete; full Windows/WSL pre-push gate passed. No 07 commit has been pushed and no PR exists yet.

## Scope

Issue #331, after dependency #330 merged. Adds only Analysis section 07: table-based antiderivatives, substitution, integration by parts, rational-function integrals, trigonometric integrals, and method selection/combination. Each type has three levels.

## Files changed

- `backend/app/engine/generators/_integration_methods.py`
- `backend/app/engine/generators/analysis_limits.py`
- `backend/app/engine/topics/analysis_exercises.py`
- `backend/tests/test_engine_integration_methods.py`
- `backend/tests/test_engine_analysis_exercise_selection.py`
- `backend/app/api/practice.py`
- `backend/local_analysis_preview.py`
- `backend/tests/test_analysis_exercise_api_contract.py`
- `backend/tests/test_practice_api.py`
- `frontend/src/data/analysisExercises.ts`
- `frontend/src/data/analysisGroups.ts`
- `frontend/src/localAnalysisPreview.tsx`
- `frontend/src/localAnalysisPreview.test.tsx`
- `frontend/src/components/PracticeSidebar.test.tsx`
- `frontend/src/pages/RandomPracticePage.test.tsx`
- `frontend/src/pages/CurriculumPage.test.tsx`
- `docs/architecture/ANALYSIS_I.md`
- `docs/architecture/analysis_curriculum_target_coverage.csv` (rows 07.01–07.06 only)
- `docs/agents/handoffs/analysis-06-07-progress.md`
- This HANDOFF.

## Completed work

- Added 18 immutable generator families (six types × three levels) with explicit real domains, transformations/identities/partial-fraction work, stepwise solutions, final arbitrary constant, and derivative verification.
- Registered all six modes in the production exercise pool and exposed them in the signed-in curriculum tree and local preview/API.
- Added production answer-contract, privacy, reveal/replay, and preview parity regression coverage. Private answer and generator data remain omitted from public problem records until reveal.
- Updated only coverage rows 07.01–07.06. Readiness remains `unassessed`; source-item alignment and release readiness are not established.
- Revised legacy tree/random-practice tests that assumed integrals were hidden, keeping the Topic 01 random-draw assertion isolated.
- A read-only Claude mathematical audit found no mathematical defects; independent symbolic and numerical generator tests also passed.
- Inspected 07.01, 07.02, and 07.06 examples in local preview at a 375 px viewport. Each showed seven distinct solution steps; document width stayed 375 px, each representative render had 10 KaTeX nodes and 0 KaTeX errors. The topic chooser showed all six exercise types.

## Verification commands and exact results

- From `backend`: `python -m pytest -q -x --tb=short tests/test_engine_integration_methods.py` — **64 passed in 59.69s**. Covers all 18 families over all 125 `(a,b,c)` triples per family, 50-seed sweeps, edge domains, derivative checks, answer contracts and privacy/reveal behavior.
- From `backend`: `python -m pytest -q -x --tb=short tests/test_engine_analysis_exercise_selection.py` — **640 passed in 21.10s**, including production/preview parity.
- From `backend`: `python -m pytest -q -x --tb=short tests/test_analysis_exercise_api_contract.py` — **2 passed**.
- From `backend` through WSL: `scripts/test-db.py --native -- tests/test_practice_api.py -k basic-integrals` — **7 passed, 1,408 deselected in 14.18s**; migration, RLS and hosted-check SQL passed.
- From `backend`: `python -m app.engine.catalogue` — verified **224 cells, 15,584 codes, 3,152 exercise codes**.
- From `backend`: generator TeX export test — **1 passed in 5.58s**; strict KaTeX parsing accepted **8,126 unique fields**.
- From `frontend`: `npm run lint`, `npm run typecheck`, `npm test -- --run` — **73 files, 987 tests passed**, and `npm run build` all passed. Build reports the existing large-chunk advisory.
- Browser preview at 375 px: three examples revealed 7 steps each, 10 rendered KaTeX nodes, 0 KaTeX errors, and no document-level horizontal overflow. Browser console reported 0 errors and 0 warnings.
- Full pre-push gate in WSL ext4 worktree `/home/mathloop/.local/share/practiceloop/worktree-07-ext4`: `/home/mathloop/.local/share/practiceloop/venv/bin/python scripts/pre-push.py` — `ruff check`, `ruff format --check`, `mypy`, and `test-db.py` all passed; `test-db.py` took **674s** including the database and local E2E checks. `python` alone is not installed as a WSL alias, so the prepared venv interpreter was used.
- `git diff --check` passed before implementation commit `d07bcde4dd90fed694736bb9fc6b722f0b75f706`.

## Checks not run and why

- Hosted CI, PR review, merge, Issue closure and project-queue completion are pending the authorized first push and draft PR creation.
- Live/deployed application behavior is unverified; preview inspection was local.

## Open findings and risks

- No known mathematical defects remain. The only observed build notice is the repository's current large JavaScript chunk advisory.
- Formula rows may require horizontal scrolling within the existing math container on small screens; measured document width has no horizontal overflow.

Dependencies: #330 is complete and merged as PR #332. Issue #331 is `In Progress` at Order 1.
Potential overlap with the other agent: the old A2A worktree and its pre-existing untracked files were preserved. Current-main preview/API integration is in this branch; PR #319 had already been superseded by merged PR #322, so no active PR overlap remains.
Uncommitted changes or recovery instructions: implementation is committed through `d07bcde4dd90fed694736bb9fc6b722f0b75f706`; handoff/progress documentation is the only pending local change for its follow-up commit. `.playwright-mcp/` and `frontend/tsconfig.tsbuildinfo` are not staged.

Review status (if requested): Claude A2A read-only mathematical review found no defects; all generator families were checked independently by regression tests.
Merge status: Not merged; no PR created yet.

Next concrete action: commit this documentation update, push the feature branch, create draft PR #331, mark it ready when complete, and merge only after the ready-for-review hosted CI run is green. Then run `python scripts/finish-issue.py 331` followed by `--apply` and verify the queue.
Message for the other agent: No additional Claude handoff is pending. The mathematical audit was read-only; the current branch contains the integrated section-07 implementation and verification results.
