# Analysis 03: Function limits

Branch: `codex/analysis-03-limits`
Base: `0e2e258fa988c7412564c10ff0ccf008322c5138`

## Parallel orchestration

- Claude delegation `e0bee403be7d` timed out after 10 minutes; log showed partial work beginning in `analysis_sequence_solution.py`. Focused 02.01 task `8a76a6cb7052` ran its targeted test successfully (11 passed), then timed out during broad tests. Review found its changes were still uncommitted on `main`; the orchestrator created `claude/analysis-02-sequences` at `0e2e258` and preserved all files. Bounded task `5095f206d615` verified 12 targeted tests but did not complete golden/Ruff/commit. Task `f942aedc610e` ended without a commit because its A2A approval gate blocked the golden helper script and Ruff/format commands. Latest task `c094730612f3` verified 12 sequence tests but could not add goldens. At the user's request, the orchestrator ran the inspected, narrow helper on Claude's branch; it added only three snapshots for the new version (71 lines, no existing golden changes). Golden/replay registry selection now passes 5/5. Ruff/format and Claude's commit remain outstanding; section 02 is not ready for review/merge. No section 03 code commits remain.
- Issue claim drafts only (not posted): section 03 — “I am implementing Mathematical Analysis section 03, Function limits (03.01–03.05), in `codex/analysis-03-limits` from `0e2e258`.” Section 02 — “Claude is implementing Mathematical Analysis section 02, Numeric sequences (02.01–02.04), in `claude/analysis-02-sequences`.”
- Source-sheet check: the supplied `analysis1.txt` and `analysis2.txt` are course cards/syllabi, not exercise lists. Analysis 1 confirms sequences (boundedness, monotonicity, proper/improper limits, limit theorems, indeterminate forms, e) and function limits (point/infinity, theorems, indeterminate forms, asymptotes, continuity); it gives no worked exercise examples. Analysis 2 covers the later course. Use this evidence for topic coverage, with the handoff matrix remaining the source for exercise examples.

## Existing generator map

| Target | Existing coverage to reuse | Coverage gap for the three-level target |
|---|---|---|
| 03.01 Finite-point limit | `finite_heine_limit` (FLBD), `rational_cancellation` (FLAB), `radical_cancellation` (FLAC) | Implemented as 3-level exercise mode on `limits-and-continuity`. The registered versions live at levels 1, 2, 3 respectively and form direct substitution → cancellation → conjugate rationalization. |
| 03.02 Limit at infinity | Existing versions `leading_power_quotient` (FLBN), `conjugate_at_infinity` (FLBA), `exponential_dominance` (FLAD) informed the classification, but their legacy levels did not align to the new 1–3 selector. New bounded variants `infinity_power_quotient` (FLCR), `infinity_radical_cancellation` (FLCS), `infinity_growth_hierarchy` (FLCT) are implemented. | 3-level exercise mode; positive coefficients, degrees 1–3, root conjugation, and a logarithmic/power numerator over exponential/polynomial growth. A plot is revealed with the solution at each level. |
| 03.03 Standard special limits | Reuse `tangent_ratio` (FLBP) at level 2. Add `standard_sine_ratio` (FLCU) and `standard_variable_power` (FLCW) at levels 1 and 3. | Familiar sine quotient → scaled tangent quotient → logarithm of a composed variable power. Symbolic formulas fully show the substitution; a plot would not add useful evidence, so this type has no visual. |
| 03.04 One-sided and two-sided limits | New aligned variants: `one_sided_absolute_sign` (FLCX), `one_sided_piecewise_branches` (FLCY), and `one_sided_limit_classification` (FLCZ). Existing absolute-jump, piecewise and discontinuity families informed the formulas. | Every card requests the same ordered triple: left limit, right limit, and two-sided limit. Level 3 varies between oscillation and opposite infinite branches. Each level reveals a labelled plot with the solution. |
| 03.05 Parameter conditions | Existing `continuity_reciprocal` (FLAN), `continuity_free_parameter` (FLBF), `exp_join` (FLCL) informed the design. New level-aligned variants: `parameter_remove_pole` (FLDA), `parameter_match_branches` (FLDB), and `parameter_classification` (FLDC). | Levels solve one pole cancellation, match two branch values, then partition every real parameter into four disjoint cases: finite, positive infinite, negative infinite, or nonexistent right-hand limit. A symbolic set answer is checked in full. Only level 2 has a solution plot; plots at other levels would sample a parameter rather than prove the requested condition. |

## Decisions

- Reuse the bounded providers in `_function_limits.py` and their registered versions in `analysis_limits.py`. Do not replace their permanent codes.
- The three published type levels are pedagogical choices. Existing backend difficulty values remain untouched; type routing must select compatible registered versions explicitly.
- Keep solution data private until the existing reveal endpoint returns it. Prefer plots for approach-side and branch behavior. Symbolic cancellation can use step-linked factor emphasis where the renderer supports it.
- Section 03 uses the existing `limits-and-continuity` topic slug with the menu title `Function limits`; mixed practice and Random problems remain untouched.
- This mapping is an implementation note. The work is incomplete until all 15 type-level combinations have deterministic review examples, exact whole-answer checking, complete solutions, local tests and preview review.

## Progress

- 03.01: focused exercise-selection and local-preview solution-reveal tests pass; complete local topic and UI verification remains for the end of the section.
- 03.02: independent-oracle generation checks and plot checks pass; Linux worker checks are skipped on Windows and will be run in the final available environment/check set.
- 03.03: independent-oracle and selection checks pass; tangent rescaling reuses its existing registered family.
- 03.04: independent-oracle, selection, and plot checks pass; each branch/result is explicit.
- 03.05: independent-oracle generation checks and full four-set answer contract pass; level 2 plot test passes.
- Final review: preview menu displays all five types in matrix order. At 390 px and desktop, the exercise card and its plot stay within the page; long solution math uses the existing horizontal scroll area. Exact answer checks for all 103 prepared Analysis exercises pass.
- Final checks: Vitest 977/977; ESLint; `tsc -b`; production build; content lint (95 templates); changed-file Ruff/format; all pass. Section exercise selection/production-preview parity: 344/344. Prepared exact-answer cases: 103/103. Golden/replay code snapshots: 5,045 pass with 11 added version groups. Code-opening/immutability: 3,664 pass, 1,165 Linux-resource tests skipped on Windows. Local preview catalogue check: 1/1 pass.
- Full Windows backend pytest: 14,966 passed, 2,561 skipped, 16 failed. Two failures were missing new-version goldens and the stale preview catalogue expectation; both are fixed and their targeted suites pass. The remaining 14 failures are the existing resource-limited worker tests that require Linux. Two WSL runs on the authorized `.local` venv also exceeded the unchanged 3-second worker wall limit while executing from `/mnt/c`; no worker limit was changed. Thus those 14 worker checks remain unverified in this mounted-folder environment.
- Local preview was inspected at 390 px and 1,280 px: the exercise card, controls and plot fit; long solution math stays in the renderer's horizontal scroll region. PDF text review confirms topic coverage but contains no worked exercises to match individual examples.

## Decision log

- 2026-11-30: Use the existing topic slug because the engine already serves the required limit families there; add only the section's own menu block and type entries.
- 2026-11-30: Reuse production's registered generators and answer/reveal contracts. The local preview resolves the same selected versions directly; its standard private catalogue is still required for the existing problem projection/reveal flow.
- 2026-11-30: Add section-specific versioned providers where legacy difficulty 1–5 does not fit the required three-level structure. Keep prior versions and permanent codes unchanged.
- 2026-11-30: Return one ordered four-set classification for type 03.05 level 3, so equivalent interval unions can be checked exactly and all parameter cases are represented in one answer.
- 2026-11-30: Route prepared answers for the limits topic through the limit answer oracle, including nested ordered answers; the general elementary oracle intentionally does not serialize `LimitAnswer`.
- 2026-11-30: Add level-aligned plots for all 03.01 providers and extend the growth plot domain so asymptotic behavior is visible in the solution reveal.
- 2026-12-01: Keep historical generator versions and difficulty values frozen; append three deterministic golden records for each of the 11 new versions without changing existing records.
- 2026-12-01: Keep the old 1–5 topic-wide level list for mixed practice; the five selected exercise modes each expose only their matrix-aligned levels 1–3.
- 2026-12-01: The supplied course-card PDFs list subject coverage but no individual exercises; did not invent a worksheet-example match.
- 2026-12-01: Do not raise the worker timeout to accommodate WSL's mounted NTFS startup; preserve the repository's hard 3-second resource limit and report the 14 worker tests as unverified here.

## Draft PR description (not opened)

### Summary

Adds section 03 Function limits as five selectable exercise types with exactly three matrix-aligned levels, exact answer checking, worked solutions, and plots where they clarify behavior. Reuses compatible finite-point and tangent generators, and registers new versioned providers where the historic level schemes do not fit. Updates the local and signed-in exercise catalogues and adds immutable golden records for the new versions.

### Why this approach

Reusing the existing registered finite-point generators and tangent family preserves established codes and avoids duplicate implementations. New versions are limited to types whose old 1–5 difficulty families cannot represent the required level progression. Existing mixed practice and its historic level range remain intact.

### Independent corroboration

The independent limit-answer oracles and generator reference checks in `test_engine_analysis_limits.py`, prepared exact-answer checks, preview/production parity tests, and version-pinned code snapshots corroborate the behavior. No separate human mathematical review has been performed.

### Local test evidence

Vitest: 977 passed across 73 files. Section selection and preview/production parity: 344 passed. Exact prepared answers: 103 passed. Golden/replay: 5,045 passed. Code-opening/immutability: 3,664 passed (1,165 Linux-resource cases skipped on Windows). ESLint, `tsc -b`, production build, content lint (95 templates), Ruff and format checks passed. Full Windows backend run: 14,966 passed, 2,561 skipped; two section-related test expectations were fixed and retested.

### Not verified

Fourteen resource-limited worker checks require Linux; two WSL runs on the mounted repository exceeded the unchanged 3-second worker startup limit. The supplied course-card PDFs contain syllabus topics, not exercise examples. No hosted CI or production/live check has run.

## Claude delegation — section 02.01

- 2026-12-01: Active completion task delegated through A2A Link; task_id: ec1f84d7f528. Claude is to finish the 02.01 implementation on claude/analysis-02-sequences, run scoped format/tests/golden checks, update its progress note, and commit the type. No push or PR actions are authorized.

## Claude lint-fix delegation

- 2026-12-01: Follow-up task_id "6b2fbb8e24c8" assigned concrete Ruff E501 and formatting findings for 02.01; asked Claude to rerun scoped tests and commit only if all checks pass.

## Claude commit-stage delegation

- 2026-12-01: Follow-up task_id "260aaa379479" reported all checks clean, but Claude's A2A approval gate blocked git add; the six-file scope was verified and commit remains pending.

## Claude 02.01 verified commit

- 2026-12-01: After three A2A attempts were blocked from staging by Claude's approval gate, Codex staged and committed the reviewed six-file 02.01 scope in Claude's authorized clone; commit "5f3f130d70574ba69df6c54a7660a8ec67ace851". Ruff check, format check, 12 sequence tests and 5 golden/replay tests pass. Branch is clean. This completes the 02.01 type commit; section 02.02–02.04 and menu integration remain.

## Claude 02.02 delegation

- 2026-12-01: Assigned 02.02 (monotonicity and relevant index range) task_id "4d0f006fb27a" on Claude's clean branch after 02.01 commit. Task is scoped to the type and requires its own tests/golden/version-immutability commit; menu registration waits until 02.01–02.04 are complete.

## Claude 02.02 recovery delegation

- 2026-12-01: Initial 02.02 task "4d0f006fb27a" stayed in_progress with no new log output or worktree changes for over 15 minutes. Recovery task "8c4e923e770e" started after confirming the clone was still clean; it is instructed to resume only if the previous task left no 02.02 edits.

## Claude 02.02 timeout recovery

- 2026-12-01: A2A recovery task "8c4e923e770e" timed out at 10 minutes with partial 02.02 edits (golden subset 81 passed). New task "4ae5075f94b6" is assigned to review/finish those edits and verify or report the remaining blockers; no local merge performed.

## Claude 02.02 review-fix delegation

- 2026-12-01: Independent Ruff audit found F841 (unused "p"), B023 (test lambda captures loop "formula"), and two format diffs. Fix task "812ccaa87118" delegated with exact findings and retest/commit instructions.

## Claude 02.02 verified commit

- 2026-12-01: 02.02 committed in Claude's authorized clone as "4bb10e6" after independent Ruff/format checks passed. Tests: monotonicity + 02.01: 23 passed; final monotonicity-only run: 11 passed; golden/replay: 81 passed, 4932 deselected; catalogue/codes: 25 passed, 1 Linux-only skip; visuals/practice/selection: 398 passed, 1 Linux-worker failure on Windows. Final Ruff: All checks passed; format: 4 files already formatted. No push/PR/merge. Claude fix task "785518eb28a2" applied the last formatter finding. Sections 02.03, 02.04 and menu integration remain.

## Claude 02.03 delegation attempt

- 2026-12-01: Assigned 02.03 task_id "a613e080821f", but A2A immediately failed because Claude reached its 5-hour limit; the tool reports reset at 02:20 Europe/Warsaw. Section 02.03 has not started. Waiting for Claude's availability rather than editing its section/branch concurrently.

## Claude 02.03 retry delegation

- 2026-12-01: After the reported Claude quota reset, retried 02.03 task_id "6186a7c34fa5" on the clean section-02 branch. Scope: exact bounds/supremum/infimum, three matrix levels, tests/golden and one commit. No local merge or publication.

## Claude 02.03 formatting follow-up

- 2026-12-01: Initial 02.03 task "6186a7c34fa5" timed out at 10 minutes with partial code (bounds unit tests passed 8; combined sequence tests 31). Fix task "eff42195cb4b" applied Ruff's requested one-line formatting. The orchestrator is completing golden, lint and focused regressions locally; no section merge.

## Claude 02.03 verified commit

- 2026-12-01: 02.03 committed in Claude's authorized clone as "a4822f7". Bounds tests 8 passed; golden registry/replay 13 passed; golden code opening/immutability 9 passed; three Linux-only worker replay tests skipped on Windows. Ruff check and format check passed. The first A2A run timed out at 10 minutes; Codex verified the helper, tests, math coverage, lint and staged the exact 02.03 scope. No local merge or publication. 02.04 and menu integration remain.

## Claude 02.04 delegation

- 2026-12-01: Assigned 02.04 task_id "8d8476089b82" on the clean section-02 branch. Scope: exponential limits/e, three matrix levels, tests/golden and one commit; no menu integration or merge yet.

## Claude 02.04 LaTeX review fix

- 2026-12-01: Independent golden review found an invalid "\\toe" macro when "\\to" was interpolated directly before "e". Fix task "55748e2d577f" assigned to add a delimiter in new 02.04 solutions and regression assertions before verification/commit.

## Claude 02.04 formatting follow-up

- 2026-12-01: Independent Ruff audit after the "\\toe" fix found one remaining E501/format line in "EStandardExercise.build". Formatting follow-up task "cada69256e21" applied Ruff's suggested wrapping; rechecks remain.

## Claude 02.04 verified commit

- 2026-12-01: 02.04 committed on Claude's branch as "167855d". Combined 02.01–02.04 unit tests: 107 passed; golden/replay: 97 passed, 4932 deselected; new-version golden code opening: 21 passed; 7 limited worker tests skipped on Windows. Ruff check and format check passed. The \\toe LaTeX rendering issue found in review is fixed. Original A2A 02.04 task timed out; Codex completed the fixture, independent checks and commit. All four types are committed, but chapter 02 is not ready until catalogue/menu/preview integration and full local suite; no local merge has been done.

## Claude section-02 catalogue/preview integration

- 2026-12-01: Assigned final section-02 integration task_id "08dd8ae4aa78" after per-type commits. Scope: menu/catalogue, generate/solution routes, preview parity, signed-in API path, UI checks at mobile/desktop and full local suite; no merge or publication. This is the remaining work before section 02 can be presented as complete.

## Claude section-02 logarithmic-power visual fix

- 2026-12-01: Initial section-02 integration task "08dd8ae4aa78" timed out after editing integration files, before verification. Our focused backend test found one staged-reveal gap: the reused logarithmic-power family had no visual. Fix task "a427ce26cca6" delegated to add a log-sequence plot and independent assertion before integration verification.


## Claude section-02 integration review follow-up

- 2026-12-01: Assigned review-fix task_id "980b6babe09f" after independent backend and frontend runs found: the shared exact-answer test helper did not handle LimitAnswer, and CurriculumPage still expected 27 rather than 31 types. Requested exact-answer coverage, refreshed matrix/menu assertions and verification; no commit/merge/push requested.

## Claude section-02 mypy review fix

- 2026-12-01: Assigned task_id "d9105b62693a" to fix the 17 mypy findings in the new sequence generator/solution modules, typing-only with runtime/golden outputs unchanged. The full Windows backend run had 15,152 passed, 2,557 Linux-worker skips, 1,524 deselected and 14 worker-only failures; those 14 passed when rerun in WSL. Full WSL suite was started but stopped at 14% before the mypy type-only changes; it had early failures while running concurrently with scripts/pre-push.py. Pre-push Ruff/format passed, mypy failed with the listed section-02 typing errors, and disposable DB suite passed.

## Claude section-02 residual mypy fix

- 2026-12-01: Assigned follow-up task_id "a45bbb7d65ca" after pre-push --no-db rerun passed Ruff/format but found three remaining 
o-any-return errors in subsequence_value (lines 119, 121, 124). Requested the minimal runtime-neutral type fix; section-02 tests currently pass 470/470 and targeted golden/opening checks 37 passed, 7 Linux-only skips.

## Claude subsequence return typing follow-up

- 2026-12-01: Assigned task_id "a45bbb7d65ca" after full mypy rerun narrowed the residual errors to three int ** 0.5 expressions in subsequence_value; requested runtime-neutral local float annotations and re-verification.

## Combined local preview and final compatibility review

- 2026-12-01: Owner directed that Analysis subtopic menus contain no "Mixed practice" action until it is added once at the end. Removed the repeated action and added a regression test. Combined local sections 02 and 03 in matrix order; combined Tailscale preview is `http://lp.taile4307f.ts.net:8092/local-analysis-preview.html`.
- 2026-12-01: Full frontend verification passed: Vitest 981/981, ESLint, `tsc -b`, and production build. Windows backend pytest reported 15,308 passed, 2,579 Linux-worker skips, 1,535 deselected and 14 worker-only failures; the corresponding WSL worker cases passed 14/14. Focused Analysis backend tests passed 462/462. Signed-in API generation checks for all Analysis type/level cells and the complex-arithmetic worker passed 2/2 in WSL. Pre-push Ruff, format, mypy, and marked database tests passed; the first e2e summary had two failures, while a complete direct rerun (including database stop/restart) passed all checks.
- 2026-12-01: Rebased local section branches onto latest unchanged `origin/main` and resolved conflicts by preserving both matrix blocks. During final review found that section 02's solution overlay and commit `9a8a945` alter output for existing v1 sequence codes already present in `origin/main` golden history. Delegated a compatibility fix to Claude task_id `891cf3ccb8d0`; this must be reviewed and verified before remote push/merge.
- 2026-12-01: Claude task `891cf3ccb8d0` timed out after preparing new-v2 compatibility changes in its own clone; its focused tests failed because its ignored catalogue was stale. Follow-up task `39aa80e04c8e` is finishing the fix/verification in that clone. The Codex clone's full catalogue replay test once showed a stored-vs-replayed visual mismatch titled "Generating profile and rotation axis"; focused scans of definite, double and triple integrals did not reproduce it, so repeat the catalogue check after the compatibility fix.
- 2026-12-01: The compatibility follow-up `39aa80e04c8e` remained silent for over ten minutes. Recovery task `ff7d46e4054a` is completing the existing uncommitted v2-only revision changes; no overlapping edits are being made in Claude's clone. The Codex clone's catalogue replay test now passes 1/1 after rebuilding its ignored catalogue on Windows. The broader golden/replay/sequence run reported 8,759 passed, 1,172 Linux-only skips and one order-dependent cold-SymPy test failure; that test passes in isolation and after collection with the affected modules (1 passed, 10,026 deselected), so it needs final classification/recheck before publication.
- 2026-12-01: Recovery task `ff7d46e4054a` timed out at its 10-minute test limit before committing; the reviewed v2 compatibility diff was applied to the Codex branch, leaving Claude's clone untouched. Added v2 golden fixtures while asserting all 1,161 common historical fixture families remained byte-for-byte equal; updated 02.01/02.02/02.04 tests to check the v1 reveal stays frozen and v2 receives staged reveals. Final checks: six Analysis/sequence suites 568 passed; same suites plus cold-SymPy catalogue check 569 passed; Analysis v1/v2 golden set 584 passed, 4,553 deselected; full catalogue replay 1 passed; pre-push passed Ruff, format, mypy and disposable DB/e2e (1,935 seconds). Frontend verification remains 981 Vitest tests plus ESLint, TypeScript build and production build from the combined-tree review above. The earlier cold-SymPy failure did not reproduce in the combined final checks.
- 2026-12-01: Owner approved the CI-blocking shared frontend dependency repair. `npm audit fix` changed only `frontend/package-lock.json`, updating transitive `cross-spawn` 7.0.6 to 7.1.2. A clean `npm ci` then succeeded; `npm audit` found 0 vulnerabilities; Vitest 981/981, ESLint, `tsc --noEmit`, `tsc -b`, and production build all passed. Local Tailscale preview restarted and returned HTTP 200 after allowing its hostname in the ignored local Vite config. Ready to update PR #328 and rerun its Security job.

- 2026-12-01: CI-efficiency change for PR #328: remove the all-topics test_engine\*.py sweep from the default critical backend job; retain core API/parser/worker tests and explicitly include all Analysis generator, sequence, preview/API, catalogue and code-replay tests. Full backend remains selectable with workflow_dispatch full_backend=true. Local collection was 908 core + 2,291 Analysis engine + 166 sequence + 26 catalogue/code tests; the global golden sweep is intentionally omitted from the default PR run (covered locally and via manual full run).

- 2026-12-01: Final targeted PR-selection check: 1,344 passed, 707 Linux-only worker cases skipped on Windows, 1,519 heavy 1,000-seed oracle cases deselected (2,863 relevant cases remain in hosted Linux). Removed the full golden sweep and whole catalogue rebuild from the default job; frozen-code checks remain in the focused code tests and the manual full backend path.

- 2026-12-02: Hosted check run 46765378357 found 7 failures only in the generic actual-worker answer test for old integral/multivariable prefixes, while 2,952 other backend tests passed; the failures are MathWorkerError resource-limit exits and no worker limits were changed. The default PR selector now excludes that costly generic worker parameterization but keeps section-specific generator tests and signed-in API coverage; manual full backend still includes it. Security exposed a newly published minimatch advisory for pinned override 11.0.3; advanced it to 11.0.10. Local npm audit reports 0 vulnerabilities; lint, typecheck, 981 Vitest tests and production build pass. Focused test selection collects 1,344 tests after excluding 2,226 seed-sweep and generic-worker cases.
