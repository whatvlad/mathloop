# Analysis section 07 handoff

Agent: Codex (with authorized read-only Claude A2A audit and mathematical review)
Accountable human: Bohdan
Issue / PR: #331 / #333
Branch: `codex/analysis-07-antiderivative-methods-integrated`
Base commit: `ad95837a6708d2927f2c45820e372a4e2c87242c`
Head commit: `794ab980d40d29436c3ddbd511a3b2cab1fe42f6` (implementation, section-07 preview correction and Ruff formatting; docs follow as a documentation-only commit)
Current status: PR #333 is ready for review. The first full hosted CI run failed on two stale preview assertions and three worker-limit checks; the section-07 assertions are corrected. The next hosted run stopped at Ruff formatting before backend tests; that format issue is fixed locally. The three worker-limit failures reproduced on clean base #332, so no shared worker or out-of-scope code was changed.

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
- Updated local-preview backend assertions to include `basic-integrals` in its topic catalogue and to reject the still-unavailable `series` topic.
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
- Initial hosted CI run **47892528272** on `4d9f480a9c3bfa3b9efc9a3ae7a0b397f105996a`: Frontend, Security, Changed areas, and Database isolation passed; Backend failed on the two outdated preview assertions plus three worker resource-limit checks. Worksheet TeX is disabled by the workflow.
- Critical backend workflow command in WSL on this branch: **2,555 passed, 3 failed** in 56.10s; after building the catalogue, the same command on clean #332 baseline `ad95837a6708d2927f2c45820e372a4e2c87242c` gave **2,479 passed, the same 3 worker-limit failures** in 52.93s. Running the five worker-limit cases alone with `-n auto` passed **5/5**. The two changed section-07 preview tests passed **2/2** on both Windows and WSL.
- Hosted CI run **47895892249** on `08a301277a811ff95d215fdc891625f12616e8ab` stopped at Ruff format check for the changed preview assertion, before backend tests. `ruff format --check tests/test_local_analysis_preview.py` then passed on Windows and WSL; the two focused preview tests passed again.
- `git diff --check` passed before implementation commit `d07bcde4dd90fed694736bb9fc6b722f0b75f706`.

## Checks not run and why

- A fresh hosted CI run after pushing the formatted commit is pending. Merge remains gated on a fully green run.
- Live/deployed application behavior is unverified; preview inspection was local.

## Open findings and risks

- No known mathematical defects remain. Existing baseline risk: three high-parallelism answer-check cases hit the worker's resource limits on both the PR branch and clean #332 baseline; they pass when run alone. This task does not modify the shared worker.
- The only observed build notice is the repository's current large JavaScript chunk advisory.
- Formula rows may require horizontal scrolling within the existing math container on small screens; measured document width has no horizontal overflow.

Dependencies: #330 is complete and merged as PR #332. Issue #331 is `In Progress` at Order 1.
Potential overlap with the other agent: the old A2A worktree and its pre-existing untracked files were preserved. Current-main preview/API integration is in this branch; PR #319 had already been superseded by merged PR #322, so no active PR overlap remains.
Uncommitted changes or recovery instructions: Implementation and preview regression fix are committed through `794ab980d40d29436c3ddbd511a3b2cab1fe42f6`; this handoff update is documentation-only. `.playwright-mcp/` and `frontend/tsconfig.tsbuildinfo` were not staged.

Review status (if requested): Claude A2A read-only mathematical review found no defects; all generator families were checked independently by regression tests.
Merge status: PR #333 is ready for review and is not merged.

Next concrete action: push the formatting correction and this handoff update; resolve any remaining red CI without modifying topics or shared worker code. Merge only after a full green hosted CI run, then run `python scripts/finish-issue.py 331` followed by `--apply` and verify the queue.
Message for the other agent: No additional Claude handoff is pending. The mathematical audit was read-only; the current branch contains the integrated section-07 implementation and verification results.
