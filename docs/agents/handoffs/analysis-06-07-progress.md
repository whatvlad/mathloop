# Analysis 06–07 progress

Accountable human: Bohdan
Implementation agent: Codex
Issues: #330 (done), #331 (active)
Branch: `codex/analysis-07-antiderivative-methods-integrated`
Base commit: `ad95837a6708d2927f2c45820e372a4e2c87242c`
Current status: topic 06 is merged as PR #332 at `ad95837a6708d2927f2c45820e372a4e2c87242c`; the Issue queue was updated with `finish-issue.py 330 --apply`. Topic 07 is implemented on this isolated branch; PR #333 is ready for review. Two stale preview expectations were fixed. A later run stopped at Ruff formatting before backend tests; the format issue is corrected locally. Three worker-limit failures from the first run reproduced unchanged on the clean #332 baseline.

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
- Branch integration: preserve the existing A2A worktree and its untracked preview artifacts; use a fresh current-main worktree and cherry-pick only its topic-07 commits.
- API/preview integration: extend the section-07 contract and local preview dispatch on the integrated branch because a model regression showed that production and preview did not accept the six new modes.
- Visible curriculum: keep section 07 in the existing Analysis tree and revise legacy tree/random-practice tests to assert its availability while preserving their Topic 01 draw assertion.
- WSL invocation: call the MathLoop test virtual environment's absolute Python path because the distro has no `python` command alias.
- Hosted CI diagnosis: update only the two local-preview assertions affected by adding `basic-integrals`; compare the three `MathWorkerError` failures with clean #332 and keep the shared worker outside the section-07 patch.
- Formatting: use repository Ruff output to correct the changed preview assertion line; verify the focused WSL format check before the next push.

## Progress

- [x] Read repository and personal MathLoop instructions, current Analysis I architecture and issue/queue state.
- [x] Create Issues #330/#331 and order them before deferred proof/sketch work.
- [x] Create isolated worktree from current `main` at the recorded base.
- [x] Audit the target coverage rows for topic 06; all 27 target cells are currently marked unassessed.
- [x] Implement and inspect all topic 06 types; update only rows 06.01–06.09, retaining unassessed readiness.
- [x] Complete topic 06, merge PR #332, and update queue Issue #330.
- [x] Implement all six topic-07 types, expose them through the production and local-preview APIs, and update only coverage rows 07.01–07.06.
- [x] Add regression coverage for mode contracts, preview dispatch, saved-practice generation, and visibility in the Analysis topic tree.
- [x] Verify all 18 generator families over 125 parameter triples each and 50 seeds each; inspect topic-07 preview examples at narrow width.
- [x] Finish full WSL `python scripts/pre-push.py`, update section-07 HANDOFF, and run final local diff/status checks.
- [x] Mark PR #333 ready and diagnose the first full hosted CI run.
- [ ] Push the section-07 preview expectation fix; merge only after a green full hosted CI run, then run `finish-issue.py 331 --apply`.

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
- Topic 07 frontend: `npm run lint`, `npm run typecheck`, `npm test -- --run` (**73 files, 987 tests passed**), and `npm run build` all passed; Vite reported the existing large-chunk advisory.
- Topic 07 strict TeX: the generator export test passed and KaTeX strict parsing accepted **8,126 unique fields**.
- Topic 07 preview: table-based, substitution, and method-choice examples showed 7 solution steps each; representative width was 375 px with 0 KaTeX errors and no document overflow.
- Topic 07 WSL pre-push: `/home/mathloop/.local/share/practiceloop/venv/bin/python scripts/pre-push.py` from `/home/mathloop/.local/share/practiceloop/worktree-07-ext4` — Ruff check, format check, mypy and `test-db.py` all passed; `test-db.py` took 674s and included DB/E2E checks. Direct `python` invocation could not start because this distro has no `python` alias.
- Topic 07 hosted CI run 47892528272 on `4d9f480`: Frontend, Security, Changed areas, and Database isolation passed; Backend failed with two stale local-preview assertions and three `MathWorkerError` cases in `test_answer_check.py`.
- Backend critical workflow command in WSL on section 07: 2,555 passed and the same three worker-limit cases failed in 56.10s. The same command on a clean worktree at #332 (`ad95837`) produced the same three worker-limit failures, with 2,479 passed in 52.93s. Isolated WSL worker-limit test (`-n auto`, five cases) passed 5/5; the two section-07 preview tests passed 2/2 on Windows and WSL.
- Hosted CI run 47895892249 on `08a3012` stopped at Ruff format check for the updated unknown-topic assertion before starting backend tests. The assertion was formatted and `ruff format --check tests/test_local_analysis_preview.py` passed on Windows and WSL; the focused preview tests passed 2/2 again.
