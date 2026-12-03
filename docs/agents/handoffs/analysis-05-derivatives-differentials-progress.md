# Analysis 05: Derivatives and differentials

Status: in progress, local-only.

- Branch: `codex/analysis-05-derivatives-differentials`
- Exact base: `dd29181951cc6cc094b411134127cf9a55dd7a8b` (PR #328 merge commit)
- Accountable human authorized section 05 and required checks. Per the owner's
  explicit instruction, no GitHub Issue claims or project status changes will be
  posted. No push, PR, merge, GitHub Actions, or sign-in is authorized.
- No other open Analysis implementation PR was found. Draft PR #319 is still
  open and touches shared visualization/replay files; its latest update predates
  PR #328. Recheck before editing overlapping files and during final rebase.

## Source and generator map

Owner's AM1/AM2 course cards and extracted text were read from
`C:\Code\PracticeLoop` (read-only). The AM1 card places derivative definition,
elementary derivative rules, and differentials in programme point 4. The cards
list syllabus content, not worked exercise examples. The matrix remains the
source for the three target levels.

| Type | Existing coverage to reuse | New contract needed |
|---|---|---|
| 05.01 Definition | AM1/40 providers `analysis1-derivatives-definition-{power,reciprocal,root}-v1` | Piecewise join with derivative-from-definition and full differentiability conditions |
| 05.02 Explicit derivative | Existing AM1/41 rule providers; `practice-derivative-v1` | Matrix-aligned grouping for one rule, product/quotient/chain, and variable power/log differentiation |
| 05.03 Higher order | No matching standalone second/nth derivative type found | Three requested orders and family pattern with exact checking and staged derivations |
| 05.04 Implicit derivative | No matching first-order implicit derivative answer contract found | Regularity and branch-aware implicit derivatives for all three levels |
| 05.05 Parametric curve | No parametric derivative answer contract found | First/second derivatives and all parameters at repeated points |
| 05.06 Differential/approximation | AM1/44 differential/error providers | Inverse increment condition and a justified remainder bound |

The existing target-coverage audit and source index identify AM1/40, AM1/41,
AM1/44 and Analysis II derivative material at AM2A/4.2.

## Review and verification log

### 05.01 Derivative from its definition

- Reused `analysis1-derivatives-definition-power-v1` for L1 and the existing
  reciprocal/root versions for L2. Added only the missing L3 family,
  `analysis1-derivatives-piecewise-derivative-definition-v1` (code prefix
  `DVGA`), for a quadratic/linear join. Its tuple answer checks right slope,
  right intercept and derivative at the join; staged work enforces continuity
  and equality of one-sided derivatives. A solution-only plot marks the join.
- Registered `derivative-definition` as the first type of `differential-calculus`
  in backend and preview maps, GET `/topics` source, local preview, dashboard
  selection and sidebar tree. No issue was claimed; no issue/project status was
  changed.
- Added three golden codes for the new version. Existing versions and historic
  difficulties are unchanged. Rebuilt the ignored local engine catalogue: 224
  cells, 15,584 regular codes and 1,968 Analysis exercise codes.
- Verification: exercise selection `417 passed`; preview boundary/answer test
  `1 passed`; curriculum UI `5 passed`; new-version golden/replay `4 passed`;
  code-opening immutability `3 passed`. Initial preview test found the expected
  stale local catalogue, which was rebuilt before rerunning successfully. An
  initial frontend run exposed stale matrix assertions; the assertions now
  include the new section and pass.

### 05.02 Derivative of an explicit function

- Reused `analysis1-chain-v1`, `analysis1-derivatives-exponential-quadratic-v1`
  and `analysis1-derivatives-rational-quotient-v1` at L2, so the existing
  examples cover chain, product/chain and quotient rules. Reused
  `analysis1-derivatives-variable-power-v1` at L3. Added a new L1 power-rule
  family, `analysis1-derivatives-explicit-power-v1` (code prefix `DVGB`), since
  the old explicit-rule provider applies chain/product work and did not fit the
  one-table-rule level. It includes a solution-only function/slope plot.
- Registered `explicit-derivative` after 05.01 in matrix order across backend,
  preview catalogue, dashboard exercise list and section sidebar. The local
  production catalogue now has 2,048 exercise codes.
- Added three golden codes for the new version. Verification: matrix/preview
  selection `430 passed`; explicit derivative preview/privacy/exact-answer
  test `1 passed`; curriculum UI `5 passed`; golden/replay `4 passed`;
  code-opening immutability `3 passed`. Catalogue rebuild initially rejected a
  Unicode prime in a plot label; replaced it with a supported plain label and
  rebuilt successfully. The local preview first exposed a missing type literal;
  after adding it the preview test passed. Reused `analysis1-chain-v1` retains
  its two historical solution stages, checked explicitly.

### 05.03 Higher-order derivative

- Added three new versions because no existing family matched the matrix:
  `analysis1-derivatives-higher-second-v1` (L1 power rule twice),
  `analysis1-derivatives-higher-chain-product-v1` (L2 product and chain rules
  twice), and `analysis1-derivatives-higher-nth-order-v1` (L3 exponential
  family formula with an integer order). Each includes a solution-only plot.
- Registered `higher-order-derivative` third in the section order across backend,
  local preview, dashboard list and sidebar. The exact-answer test checks a
  symbolic (n)-formula against the declared integer/real variables.
- Added three golden codes per version. Verification: exercise selection
  `439 passed`; preview privacy/stages/visual/exact-answer test `1 passed`;
  curriculum UI `5 passed`; golden/replay `12 passed`; code-opening
  immutability `9 passed`. Catalogue validation caught an unsupported
  apostrophe in a plot description; replaced it with plain wording. The first
  exact-answer probe used Python `**`, which the learner grammar rejects; the
  test now uses its supported `^` input and passes. No changes were made to
  worker limits.

### 05.04 Implicit derivative

- Added three new versions: L1 differentiates a circle at a supplied point and
  checks the nonzero partial derivative; L2 differentiates three composite
  terms on an ellipse at a supplied regular point; L3 recovers a unique folium
  branch from a stated inequality, verifies (F_y\ne0), and gives the branch
  value, slope and partial derivative. Each answer has an exact constant or
  ordered tuple contract and each solution has a curve/tangent visual.
- Registered `implicit-derivative` fourth in section order in the production
  map and preview/dashboard/sidebar catalogues. Local catalogue rebuild
  verified 2,144 exercise codes across the 224 cells.
- Added three golden codes per version. Verification: matrix mapping `3 passed`;
  preview privacy/stages/visual/answer test `1 passed`; curriculum UI `5
  passed`; golden/replay `12 passed`; code-opening immutability `9 passed`.
  Catalogue validation caught SymPy float objects in the circle visual and a
  disallowed semicolon in its description; converted coordinates to Python
  floats and used two plain sentences. A direct render of all three providers
  and the full preview answer check now pass.

### 05.05 Derivative of a parametric curve

- No existing parametric derivative answer family was found. Added three
  versioned providers: L1 computes `(dy/dt)/(dx/dt)` at a supplied parameter;
  L2 returns both derivatives and divides `d(dy/dx)/dt` by `dx/dt`; L3
  recovers `t=-1,1` at the same figure-eight point and checks both branch
  slopes separately. Each level includes a curve/tangent visual.
- Registered `parametric-derivative` fifth in section order across the backend,
  preview and dashboard menus. Catalogue rebuild now validates 2,192 exercise
  codes.
- Added three golden codes per version. Verification: matrix mapping `5 passed`;
  preview privacy/stages/visual/answers `1 passed`; curriculum UI `5 passed`;
  golden/replay `12 passed`; code-opening immutability `9 passed`. Direct render
  confirmed all three curve visuals and exact outputs.

### 05.06 Differential and linear approximation

- Reused `analysis1-differential-v1` for L1 (point and increment supplied).
  Added L2 `analysis1-derivatives-differential-recover-increment-v1`, solving
  `dy=f'(a)dx` for the unknown increment, and L3
  `analysis1-derivatives-linear-approximation-bound-v1`, which gives the cubic
  linearization and the guaranteed Taylor remainder bound from
  `max |f''|` on the supplied interval. Both new levels include tangent/cubic
  visuals and exact constant/tuple answer checks.
- Registered `differential-approximation` sixth in the section order across the
  production mapping, local preview, dashboard list and sidebar. The rebuilt
  local catalogue contains 2,240 exercise codes.
- Added three golden codes per new version. Verification: matrix mapping
  `6 passed`; preview privacy/stages/visual/answers `1 passed`; curriculum UI
  `5 passed`; golden/replay `8 passed`; code-opening immutability `6 passed`;
  exercise selection `466 passed`. Rendering directly verified both new
  versions before the catalogue rebuild.

## Follow-up corrections and final local verification

- The first `DVGO` implementation computed `d²y/dx²` without dividing by the
  second factor of `a`; its already committed output is frozen under `DVGO`.
  Added corrected provider/version `analysis1-derivatives-parametric-second-corrected-v1`
  (`DVGS`) and routed 05.05 L2 to it. Golden snapshots for the new version pin
  its corrected answers. Added exact symbolic checks for the old frozen output,
  the corrected formula and the Taylor bound.
- Added all six section-05 exercise names to `AnalysisExerciseMode` after the
  section-03 names. Before this, signed-in `/problems` rejected the new types
  with 422 before generation; the isolated WSL database test now passes all
  Analysis type/level generations, and its migration, RLS and hosted-check SQL
  passed.
- Golden/replay for derivative families: `592 passed`; permanent-code opening
  for `DVG*`: `42 passed`; derivative provider/symbolic checks: `44 passed`;
  exercise selection plus matrix contracts: `473 passed`; derivative preview:
  `5 passed`; curriculum UI: `5 passed`. Frontend: `981 passed`; production
  build passed with the existing large-chunk warning. Ruff, format, mypy and
  repository policy/hash checks passed. `pre-push.py --no-db` passed.
- Full backend is not green locally. Windows run stopped at 87% with `13,816
  passed, 2,324 skipped, 1 failed, 1,565 deselected`: an existing worker test
  requires Linux. Full WSL run stopped at 5% with `935 passed, 1 failed, 1,565
  deselected`: an existing mixed-answer worker check exceeded its 3-second
  wall limit; an isolated retry reproduced the timeout. No worker limits were
  changed. The earlier broad database run reported `1,482 passed, 18 failed`;
  after adding the missing API literal, the targeted Analysis database test
  passed. The entire database suite was not rerun after that fix.
- Section 04 was completed locally in commit `be1f504`, and the Section 05
  commits were rebased after it. The combined branch is
  `codex/analysis-05-derivatives-differentials`, based on
  `dd29181951cc6cc094b411134127cf9a55dd7a8b`.
- Combined verification after rebase: 518 focused Analysis API, selection,
  generator, replay and preview tests passed; the two changed local-preview
  regression tests passed; frontend Vitest 982/982, ESLint, TypeScript check,
  production build, Ruff check/format, and mypy passed. The catalogue was
  rebuilt locally. A full backend run previously hit the 3-second worker
  timeout; the full DB and full pre-push checks were not rerun after the rebase.
  No worker limits were changed.
- Manual preview review confirmed a middle-level product-rule example renders
  the derivative, full real differentiability domain, and all three solution
  stages. Section 04's jump-continuity and root-bracketing examples were also
  reviewed in the preview; its section-specific picker and three-level control
  are covered by a new UI regression test.
- Final frontend checks after that UI change: 982 tests across 73 files,
  ESLint, TypeScript check and production build passed. Build retains the
  existing large-chunk advisory. Representative visual review is not an
  exhaustive content audit; coverage readiness for Section 04 remains
  `unassessed` pending learner-content review.
- Final pre-push Ruff check/format and mypy passed. Database migrations, RLS
  isolation, and hosted-check SQL passed. The full DB suite had 27 failures
  among 1,502 tests, all in unrelated PracticeLoop families; no Analysis test
  failed. The branch has not been pushed. No PR, merge, or GitHub queue change
  was made.
- Owner's mobile preview exposed raw TeX in the advanced implicit-derivative
  solution. The generator had plain prose outside `\text{...}` and concatenated
  `\quad` with the following control word. Both were corrected. A backend
  generator regression and a frontend KaTeX-rendering regression pass; the
  fresh Tailscale preview was checked through the full reveal flow with no
  console errors.
- Owner feedback on 05.06: the advanced linear-approximation solution bundled
  several algebraic operations into single stages. Expanded it into 16 ordered
  stages, separating derivative/base-point evaluation, each linearization
  substitution and simplification, then the Taylor remainder rule, interval
  maximum, and bound calculation. The statement now uses supported inline math.
  Added generator and preview regressions and refreshed the three golden codes.
  Latest focused checks: generator tests 9 passed, preview test 1 passed,
  selected golden replay 4 passed, Ruff, formatting and mypy passed. After restarting the API, reviewed the advanced exercise at a 390×844 viewport: all 16 cards and formulas rendered; longer equations remain horizontally scrollable. The browser reported no errors or warnings.
