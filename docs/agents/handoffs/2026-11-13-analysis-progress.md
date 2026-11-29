# HANDOFF — Analysis curriculum audit

Agent: Codex / analysis-curriculum-audit-20261113
Accountable human: Bohdan
Issue: https://github.com/whatvlad/mathloop/issues/314
Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6865856377
Claim addendum: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6870571161
Preview claim addendum: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6903330283
Public tree claim addendum: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6903844563
Resumption: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6898607282
Latest update: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6923749203
Branch: codex/analysis-curriculum-audit
Base commit: e0585cdf32339509deeda616492bbd8312dbe4cd
Head commit: e0585cdf32339509deeda616492bbd8312dbe4cd
Current status: In Progress; project Order 1. No task publication is authorized.

Scope: Audit and classify the existing Analysis curriculum, plus the separately
claimed Topic 01 public tree, account-free local preview, and two trigonometry
solution-presentation batches. The signed-in sidebar remains excluded until
ownership is resolved; other runtime areas remain outside the claim.
Completed: Confirmed ownership, created an isolated worktree and Issue, published the claim, updated and re-read the queue, copied the eight handoff documents, and created an initial reproducible choice inventory.
Inventory: 947 declared choices, 945 served choices, 878 distinct served versions; 762 versions have verified source-family links and 12 additional SelfReview versions have verified item-only links. Of the remaining 104 versions, 77 have candidate-only links and 27 have no index link. These are provenance counts, not readiness or missing-feature claims. All readiness fields remain unassessed. Eighty-four served generic choice occurrences enumerate templates; parameter-level review remains pending.
Files: The copied handoff, progress record, audit plan, report, three CSV records,
inventory script/tests, local Analysis preview and `analysisGroups.ts` are
untracked. The curriculum page/test and the two components with a local-preview
statement-wrapping opt-in have tracked local changes.
Verification: 8/8 handoff file hashes match. Inventory CSV SHA-256: 38bfe57f0b32fe0802b333a0c481b0820642a299a61df9707ced796ad0350c35; two regenerations match byte-for-byte. Thirty-seven inventory tests and four subtests pass. Ruff and formatter checks pass. Existing Analysis baseline: test_code_and_visual_replay and SLBC, 1 passed, 1534 deselected.
UI: Inspected the public curriculum as a guest at 390 px in dark mode. Triple integrals are listed; “Selected problems available · Coming soon” may be ambiguous. Deployed commit and signed-in flows were not verified.
Review/fix iteration: Source-family-only links missed 12 SelfReview versions that have item-level source references. A failing behavior test was added, item references were included, and the tests passed. The inventory is still not a complete variant-level assessment.
Not yet verified: All target/level contracts, individual generator variants, full application tests, keyboard flow, signed-in browser behavior, runtime limits, and independent human review.
Dependencies / overlap: #232 and #236–#242 cover Analysis families; #244 covers later proof/sketch interactions; #294 may affect shared catalogue and practice API. This claim excludes those shared files.
Review status: Initial self-review from mathematical/teaching, UI and operations perspectives; no independent reviewer.
Merge / deployment: Neither submitted nor deployed. No push or Actions run.
Next concrete action: Continue Trigonometric functions and equations in a
separately claimed family-sized batch. The public tree and local no-login
preview are available for review. Await the owner's answer about the uncommitted
sidebar change in the other worktree before claiming or editing the signed-in
tree. Preserve SelfReview, Algebra ownership and access; all readiness remains
unassessed until each full exercise contract is verified.

## Batch 01–02

The crosswalk now contains 336 target-level rows. The first 39 rows have
initial candidate or contract-gap findings: 27 candidates, seven contract
gaps and five not located in the inspected families. The remaining 297 are
not reviewed. No level is marked ready.

Existing parity and three-atom negation independent-oracle tests each passed
(1 passed, 67 deselected). A separate symbolic check confirmed the
consecutive-difference identity for one rational sequence. The audit report
records the scalar monotonicity proxy, SelfReview decisions, the ambiguous
guest UI label and the unlinked oscillation candidate. These are self-review
findings, not independent human approval.

## Batch 03–04

The crosswalk now has 63 reviewed candidate/gap rows and 273 not-reviewed
rows. All 336 readiness fields remain unassessed. Four named candidate
versions lack a direct link to their stated source families and are flagged.

The three existing independent-oracle checks for rational cancellation,
one-sided limits and certified cubic roots passed (3 passed, 1532 deselected).
A separate exact factorization and a cubic bracket were checked. A direct
SymPy Piecewise limit gave a misleading left-side value; the branch-specific
check corrected it. This was a cross-check limitation, not an application
defect.

Limit-parameter classification remains a contract gap distinct from
continuity. The certified-root solutions need explicit later-prerequisite
labels where they use derivatives or Taylor enclosures. These findings need
later owned product work; no generator or UI was changed here.

## Batch 05–06

The crosswalk now has 108 initially reviewed candidate/gap rows and 228
not-reviewed rows. All readiness fields remain unassessed. The report records
the differences between differentiability and derivative-from-definition
tasks, between high derivatives at a point and a general formula, and between
speed-error estimates and related rates.

The existing differentiable-join oracle passed (1 passed, 1534 deselected).
The derivative numerical-oracle test uses a direct 1000-seed loop; the initial
run was interrupted and is not counted as passing. Direct oracle calls for
DVAA, DVAP and DVBE passed with the loop capped through seed_sweep to 10.
The public guest UI showed derivative calculus and derivative rules in
separate sections around the integral section; deployed SHA and signed-in
behavior remain unverified.
## Batch 07–09

The crosswalk now has 156 initially reviewed candidate/gap rows and 180
not-reviewed rows. All readiness fields remain unassessed. Some repeated
integration-by-parts explanations skip substantial transformations, despite
having independently checkable final primitives. A finite-endpoint singular
example is a second-kind improper integral; first-kind scope is explicit in the
handoff, so this extension needs an owner scope decision. Preserve current
issuance and historical codes.

Existing antiderivative oracles for INAH and INAO passed (2 passed, 39
deselected) and the definite-integral quadrature oracle for INDS passed
(1 passed, 26 deselected) with a 10-seed local cap. Independent symbolic and
numerical checks support one repeated-parts primitive and one improper endpoint
integral; they do not establish full solution completeness. The public guest
integration-by-parts panel displays a Practice link together with the combined
availability label; its deployed commit and signed-in behavior are unverified.

## Batch 10–12

The crosswalk now has 198 initially reviewed candidate/gap rows and 138
not-reviewed rows; readiness remains unassessed. Fixed exponents do not
establish an entered parameter-range contract, partial sums use supplied
templates, and older ratio/root tasks may check only the test limit. Newer
power-series exercises ask for the full convergence set.

The capped existing independent-oracle tests for two improper tails, partial
sums, ratio/root boundary cases and a power-series endpoint passed (6 passed,
61 deselected; local cap 10). Symbolic checks independently distinguished a
symmetric principal value from divergent separate tails and confirmed one
ratio-test boundary. No signed-in visual interaction was tested.

## Batch 13–15

The crosswalk has 243 initially reviewed candidate/gap rows and 93 not-reviewed
rows; readiness remains unassessed. The audit distinguishes domain predicates,
level/surface recognition, full gradient components, first-order measurement
error and rigorous bounds. The symmetric cubic solution contains four
stationary points, while the requested answer omits its saddle coordinates;
the common helper rejects a zero Hessian determinant.

Independent symbolic examples confirm the stationary points, demonstrate why
equal axis limits do not prove a joint limit, and distinguish a degenerate
minimum from a degenerate saddle. The capped multivariable oracles passed
(6 passed, 63 deselected; local cap 10). No independent human review or
signed-in visual interaction was performed.

## Batch 16–17

The crosswalk has 294 initially reviewed candidate/gap rows and 42 not-reviewed
rows; readiness remains unassessed. The served triple version has seven
templates and 15 variants with Cartesian/cylindrical systems and a scalar answer.
There is no spherical setup in this inspected version. Physical mass, solid
centroid and inertia are separate missing contracts; preserve the existing
triple topic and permanent codes.

The capped double-integral checks passed (6 passed, 52 deselected). A triple
test initially failed because the private catalogue was absent from this
worktree. A read-only same-commit catalogue from the other worktree passed
structural validation; five representative triple records matched current
rendering. With that fixture the triple tests passed (5 passed, 5 Linux-only
worker tests skipped, 14 deselected). Symbolic checks confirmed the spherical
Jacobian, ball volume and square diagonal moment.

## Batch 18–20

All 336 target-level rows now contain an initial candidate or gap record.
Readiness remains unassessed; this does not complete the per-variant audit.
The ODE and Laplace findings separate general families from fixed IVPs,
physical models from mathematical equations, and graph transforms from
Heaviside representation.

The cosine-Euler and power-Euler generators present a single global constant
while their explanation allows independent constants on opposite sides of a
singular time. A symbolic piecewise example verifies that the cosine case can
have distinct constants while satisfying the original equation and matching
first derivatives at zero. The existing oracle tests individual constants, not
completeness. Do not edit the generator under Issue #314.

Representative ODE/Laplace oracles and the prompt-graph availability check
passed (8 passed, 50 deselected; local cap 10). The source-index linkage gaps
remain explicit in the crosswalk.

## Selection paths

Five bounded-integral versions are shared between a method topic and
definite-integrals. The latter has zero backend mixed weight. Explicit Mix
topics instead selects uniformly by topic, so selecting both views can give a
family two routes into a mix. Next-problem generation retains the chosen route.

One worksheet Picker de-duplicates exact version/code records across groups.
In the structurally validated same-commit local fixture, basic-integrals level 1
and definite-integrals level 1 share eight records; a local assertion confirmed
they are excluded from the later group after the first cell is exhausted.
Four existing picker tests passed (4 passed, 28 deselected). Published group
capacities and actual counts need review when navigation changes. The fixture
does not prove the deployed release has the same pools.

## Choice provenance annotations

The inventory now joins the crosswalk by generator version. Among 945 served
choice occurrences, 318 have a related target basis, 517 have an exercise-index
reference only, 109 have no assessed basis, and one requires the second-kind
scope decision. These are evidence categories, not readiness claims. Candidate
links do not bind the target level to an individual legacy choice.

The five triple choices enumerate their internal templates and retain review
pending. A new behavior test first failed on the absent links; the script was
updated and all five inventory tests, Ruff and formatter checks passed.
Regeneration matched byte-for-byte twice. The updated inventory SHA-256 is
c0dadf0fcd42c705b186e016fa24ed43e8c9280e4d6a0324c91286cce7d0c6de.

## Generic templates and corrected mapping

The inventory enumerates templates for 84 served generic choice occurrences:
the existing integral, derivative, partial-derivative, double/triple-integral
and legacy Analysis generators. Bounded and unbounded integral templates are
kept distinct. Enumeration is not a parameter or readiness review.

The legacy partial-derivative pool has polynomial x/y partials, so target
14.01 level 1 was corrected from a contract gap to a candidate. Its old level
5 contains Jacobians, a distinct objective. Twenty-one target-level rows gained
related generic versions, with missing index links left explicit.

Seven inventory tests pass. Frozen partial-derivative snapshots passed
(84 passed, 503 deselected), as did a generic integration-by-parts primitive
and bounds test (1 passed, 74 deselected). Two polynomial partials matched
independent numerical differentiation. The served-choice evidence categories
are now 359 related target, 517 exercise-index only, 68 unassessed, and one
owner scope decision. The regenerated inventory SHA-256 is
eea05c637de840c6eadc069fb23c27a1f8f17e3be50091d3044251e8291fb90e.

## Legacy-version links and matrix check

Fifty previously unassessed versions, covering 68 served choices, were
manually linked to related target types with notes about their actual answer
contracts. The served evidence categories are 427 related target, 517 index
only, and one owner scope decision. Index-only still means course scope and
individual variants are unassessed; all 947 readiness fields are unassessed.
Fifty-seven target rows have at least one candidate without a declared
source-index link.

An independent parse of the supplied matrix matched all 112 type names and
336 level descriptions. Legacy extrema, improper-integral, alternating
convergence and power-series endpoint tests passed (10 passed, 210 deselected).
The inventory regenerated identically twice; its SHA-256 is
83c1a0270197aa22018b4b0ada8db956798aa8d73e8c850fda6ee2c3318f6970.

## Exercise-family suggestions and supporting material

Among the 517 index-only served choices, 474 have source-family-to-type
suggestions and 43 do not. These suggestions are review pointers, not
version-level or level-readiness claims. Twelve more indexed families were
associated with related target types. Of the 43 without a hint, 23 preparation
choices and four individual SelfReview choices are retained as preparation;
the other 16 cover polynomial reconstruction, surface patches, a tangent ODE
model, sequence limits via series, Euler identities, least squares, skew-line
distance and discrete profit. Retain their current access and history while
their exact grouping and scope are reviewed.

Nine inventory tests pass. Representative surface, sequence, geometric and
discrete-optimization oracles passed (5 passed, 36 deselected; local cap 10).
A symbolic and numerical surface-area check agreed for one paraboloid. Inventory
regenerated identically; SHA-256:
1a6a3659b4ea7b1a9f9f31044d499ef1c513a75bc925b5c65f403adbc38a4d75.

## Source-index correction and consistency check

The earlier claim that 104 versions had no index link was incorrect. They lack
verified family/item links; 77 have candidate-only links and 27 have neither.
The inventory separates verified and candidate references. Candidate status
does not establish provenance, scope or readiness.

An initial validator wrongly restricted candidates to Analysis topics. After
checking all served subjects, three related candidates were found in Algebra,
and all candidate versions were registered and served. The supplied 112 type
names and 336 level descriptions still match. All readiness fields remain
unassessed. Ten inventory tests, Ruff and formatter checks pass. The generated
inventory matched byte-for-byte in two runs; current SHA-256:
d9686064f879b51dccbd5b4dde966e7d96119f0c2f65ce847535c99ac07d44c7.

## Choice-specific findings

The claim addendum adds an assessment CSV within the existing audit-only
scope. It records 18 exact-choice findings: four missing solution derivations,
two incomplete singular-ODE answer contracts, and twelve individual decisions
to retain SelfReview. The inventory joins these by topic, legacy difficulty
and version; an empty reference is not a pass and every readiness field remains
unassessed. All current access and permanent codes remain untouched.

The target 07.03 level-2 note now names the version with the omitted second
parts step; it does not extend that finding to the generic parts pool. A new
association test first failed because the field was missing; all 13 inventory
tests then passed. Ruff and formatter checks passed after one formatting fix.
Two inventory runs matched; SHA-256:
5484794f623db01878ab9248f8188bfaa6c4eadd07c833297bbd005b2e18b863.

Independent SymPy calculations checked zero branch residuals and matching
values and first derivatives at zero for one cosine-Euler and one power-Euler
piecewise counterexample. They also differentiated three sample integral
primitives. The report links MIT's integration-by-parts lecture and the
linear-ODE interval discussion; neither source certifies application code.
The deployed guest differential-equations panel showed both “Selected problems
available” and “Coming soon”; its Practice link led to sign-in. Its exact
deployed commit and authenticated solution card were not verified. No
independent human review, full variant review, push, hosted Actions or
deployment occurred.

## Generic integration by parts

The generic parts form uses one template at each old level: linear-exponential,
quadratic-exponential and returning exponential-sine. Every template varies
only a nonzero coefficient among six values. Old levels 2 and 3 both relate
to target 07.03/L2; the bounded counterparts relate to 08.03/L2. Old level 3
does not by itself satisfy the new level-3 combined-method goal.

All 18 template/coefficient combinations passed independent symbolic checks of
the primitive and method expressions (54 identities) and independent numerical
quadrature of bounded results (18 comparisons). Source inspection found that
the returning-integral equation is implicit even though the step says to add
to both sides. No authenticated solution card was observed. The six linear and
quadratic choice occurrences need more teaching/checker/visual review; the
three cyclic choice occurrences record the explanation gap. Candidate AM1/52
and AM1/56 links are not verified provenance for the generic versions.

There are now 27 exact-choice assessment records. A new level-specific test
first failed; after records were added, an older test incorrectly assumed the
generic choice could never have an assessment. Its assertion now checks that
the other version's finding is not copied to it. Fourteen tests, Ruff and
formatter checks pass. Two regenerated inventories match; SHA-256:
8339e0d31b39971304a9c211739cd8117250cc64c23ae8734fb9a56bffaa4a9e.

## Triple-integral variants and statement visuals

The exact-choice assessments now contain all 15 triple-integral internal
template/index combinations; there are 42 assessments across 32 offered
choices in total. Each triple record retains the owner-approved EXT-TI basis,
scalar-answer limitation and current access. At coefficient 1, all 15 values
matched independently derived box/simplex/cylinder/cone/paraboloid/tetrahedron
geometry and direct symbolic integration. At that point each coefficient had
not yet been independently run through the engine; see the later checker batch.

The inspected triple generator has no prompt-visual method and is excluded
from the statement-visual projection. A local box and solid-of-revolution draw
returned no statement visual but did return a `solid3d` solution visual. Given
geometry needs a separately designed statement view; do not expose a solution
visual with derived bounds before reveal. Full visual, accessibility, checker
and authenticated browser review remain open.

The deployed guest triple panel was visually inspected at 390 px. It offers a
Practice link but combines “Selected problems available” with “Coming soon.”
The deployed commit is unknown. A new variant-association test first failed,
then passed with the records. A long test literal failed Ruff/format and was
formatted. Fifteen inventory tests and both checks pass; two generated CSVs
match with SHA-256:
7275bcab98e46a1fbde913d74b7afca1a7ad7ed4dd1b54c70d42eef7cb666939.

## Sequence-definition exercises

Four assessed versions have reference solutions using ε or M thresholds but
check only the final limit. Reciprocal, root and positive-quadratic examples
are related to target 02.01/L1; exponential growth is retained supporting
preparation rather than an e-form target. The report records threshold
derivations and an explicit integer N, with MIT 18.100A definition 2.1.2 as a
finite-limit reference. This does not claim automatic proof checking.

Independent checks sampled 9,750 strict inequalities across all 125 parameter
triples and several ε/M values. Ten seeded examples per version passed the
existing reference plus correct/wrong-answer checks. These are samples, not a
proof of every possible input. A new assessment-association test first failed;
all 16 inventory tests and Ruff/format checks now pass. Two generated CSVs
match; SHA-256:
25dbf80bf24b73ae5b02c3a361b8c59482862f2ca12999301a4ffcf63115abce.

The current inventory has 430 served choices related to a target, 514 with
exercise-index evidence only, and one owner scope decision. There are 46
assessment records across 36 choices; all full-readiness fields are still
unassessed. The guest Functions and sequences panel at 390 px offered Practice
with the mixed availability label; authenticated presentation is unverified.

## Conservative access decision

Every declared choice now records a separate access decision: retain current
access for the 945 served choices while review continues, and preserve
historical opening for the two hidden choices. This decision does not certify
scope, target-level fit or readiness. A new behavior assertion failed before
the field was added; all 16 inventory tests and Ruff/format checks pass.
Two regenerated inventories match; SHA-256:
19a2f0cc904d02f04651d5b5ae4b9d0df17e5cf1683a3bfed32cc327daada23d.

## Triple form and checker follow-up

All 15 triple variants were directly built with each of the six allowed
coefficients: 90 forms. Their values matched separately derived geometric
references scaled by the coefficient. Five representative inputs per form
(exact, equivalent, wrong offset, arbitrary constant and division by zero)
gave the expected acceptance or rejection: 450 checks. The direct forms used
a fixed seed only as a required parameter; they do not establish seed replay,
all equivalent inputs, Linux worker limits or the authenticated UI. The local
batch took 6.98 seconds and is not a production benchmark.

## Reproduction commands for the current audit tooling

Run these from the claimed worktree on this Windows machine. The Python path is
the adjacent read-only virtual environment, not an application dependency.

```powershell
& 'C:/Users/bohda/.codex/worktrees/analytic-geometry/studix/.venv/Scripts/python.exe' -B -m pytest -q --tb=short scripts/tests/test_audit_analysis_curriculum.py
& 'C:/Users/bohda/.codex/worktrees/analytic-geometry/studix/.venv/Scripts/python.exe' -m ruff check scripts/audit_analysis_curriculum.py scripts/tests/test_audit_analysis_curriculum.py
& 'C:/Users/bohda/.codex/worktrees/analytic-geometry/studix/.venv/Scripts/python.exe' -m ruff format --check scripts/audit_analysis_curriculum.py scripts/tests/test_audit_analysis_curriculum.py
```

The most recent observed results were 21 passed, Ruff clean, and two files already
formatted. The mathematical derivations and sample counts are in the audit
report; the one-off symbolic and direct-form snippets were not saved as tests.
No hosted CI was started or checked in this batch. The copied original handoff
files retain their exact bytes, including their original final blank lines.

## Preparation and supporting scope decisions

The 43 index-only choices without a type-family hint now have linked decisions:
four existing individual SelfReview records and 39 new scope-only records.
The latter cover 23 preparation choices and 16 supporting applications; they
retain access but do not certify individual parameters, answer checking,
solutions, visuals or readiness. The assessment file now has 85 records across
75 choices; all 947 full-readiness fields remain unassessed.

A self-review found that an earlier assessment field mixed exercise-item IDs
with family references and the EXT-TI scope basis. A new test first failed;
separate `scope_basis` and `source_items` fields now preserve that distinction.
All 18 inventory tests and Ruff/format checks pass. Two generated inventories
match; SHA-256:
601e41a7a81f2604a753e48766ec1a94b8f595cb8d06c113d915fcb411996db6.

Source review also found no direct static public-curriculum Practice entries
for the backend-served logic, exponential/logarithmic and trigonometric
preparation topics. The authenticated sidebar uses the server catalogue; its
actual signed-in availability and the deployed commit remain unverified.

## Current progress-lock trace

The inspected Analysis path does not use solved counts to unlock current
topics or levels: `/topics` returns registry levels without using its user
argument, the topic page reads those levels, and generation uses recent history
for repetition avoidance. The existing exercise-mode whitelist does not yet
include the requested Analysis type selector.

With capacities mocked, two distinct dummy users received identical local
topic metadata, including the three preparation topics and triple integrals.
This does not test authentication, real capacities, a database, actual new and
history-bearing accounts, or deployed direct routes. Those remain required
for a later catalogue implementation; authentication is not a progress lock.

## Trigonometric preparation review

The square and fourth-power trigonometric preparation families were reviewed
further. Both ask for a linear cosine combination. The fourth-power solution
shows square identities and the final expression but omits the intermediate
square and second double-angle reduction; preserve access and expand these
steps in later owned work. The two prior scope-only records now contain one
partial review and one solution gap; 37 scope-only records remain.

Four general sine/cosine square/fourth identities were checked symbolically,
and four independently derived sine/cosine examples were accepted. Focused
existing tests passed (10 passed, 340 deselected; 10-seed cap), including the
requested-representation rejection check. A new audit test first failed;
all 19 audit tests and Ruff/format checks pass. The inventory still matches
SHA-256 601e41a7a81f2604a753e48766ec1a94b8f595cb8d06c113d915fcb411996db6.
Authenticated presentation and complete answer-equivalence review remain open.

## Periodic trigonometric domains

Four preparation families were reviewed. Tangent-ratio and tangent-plus-
cotangent restrictions relate to 01.02/L2; the half-angle composition relates
to 01.02/L3. The double-angle identity has no excluded points and remains
supporting preparation. The ratio and half-angle solutions list restrictions
but do not derive the identities; record those gaps for later owned work.

The checker requires a fixed period and base cell. Exact membership was
independently checked for 792 sampled shifted/scaled angles, poles and periodic
translates. Focused existing tests passed (16 passed, 334 deselected; 10-seed
cap). These samples do not establish all parameters or equivalent input forms.
A new mapping test first failed; all 20 audit tests and Ruff/format checks pass.
Two generated inventories match; SHA-256:
e10b901665bc7d8803b0e7def9d70e7674e00e568a8aab2514403a83f4be5c5f.

The current served-choice categories are 433 related to a target, 511 indexed
only, and one owner scope decision. Among index-only choices, 472 have family
hints and 39 do not. The 85 assessment records still cover 75 choices; 33 are
scope-only. Every full-readiness field remains unassessed.

## Consistency review and handoff message

A structural check independently matched all 112 type names and 336 level
descriptions to the supplied matrix. Every candidate version is registered and
served somewhere across subjects. All 85 assessment IDs bind declared choices;
their item references match the inventory, including empty fields where none is
verified. The 15 triple variant rules match the registry.
The triple comparison is now also an automated audit test. Twenty tests and
Ruff/format checks pass. These checks do not establish readiness.

A subsequent provenance-gap validator initially used family links only and
falsely flagged eight graph SelfReview versions in three target rows. After
including verified item/component links as well as family and candidate links,
all gap fields matched. Fifty-seven rows still report at least one candidate
without a declared matching index link. A candidate link remains unverified.

The audit now explicitly maps all 13 course programme points plus EXT-TI to the
recommended route. SYL-A2.7 is group 21, cross-cutting review and applications;
it does not create a 113th target type. A table check found each basis once.
Prerequisites remain advisory, and the route is not yet implemented.

A no-index whitespace check found no issues in newly authored audit files. The
eight verbatim handoff copies retain their supplied final blank lines, which
`git diff --check` reports; their exact source bytes were intentionally kept.

Copyable message for the other agent, if the accountable human chooses to
transfer it:

```text
Issue #314 remains In Progress at Order 1. Codex owns only the local audit
files listed in the Issue claim and addendum, on branch
codex/analysis-curriculum-audit at base/head
e0585cdf32339509deeda616492bbd8312dbe4cd. The work is uncommitted and has not
been pushed. The current audit includes 112 types / 336 target-level rows,
947 declared choice rows, and 125 assessment records across 113 choices; all
full-readiness fields remain unassessed. Work topic by topic, currently 01.08,
before extending the audit or coordinating implementation. Preserve current
access, preparation, triple integrals, historical codes and private answers.
Shared runtime files, including the #294 overlap, are outside this claim.
Latest coordination is in #314; no independent human review or hosted CI.
```

## Owner direction: one topic at a time

On resumption, the owner directed topic-by-topic work. The current focus is
Topic 01, functions, logic and elementary transformations. Earlier notes for
other topics remain historical evidence; do not expand them in this batch.
After the resumption notice, #314 remained Order 1 and In Progress, #294 kept
its shared-code ownership, no open PR was visible, and origin/main remained at
the claimed base. The claim still covers audit documents and non-runtime
inventory tooling only. Any runtime, UI or generator work needs a separately
coordinated scope and file-ownership check.

## Topic 01.01: logical truth tables

Seven related logic versions are now assessed individually. Existing negation
tasks check an equivalent formula and reveal a truth table; compound-truth
tasks check one truth classification. None asks the learner to fill all rows,
and the three-atom version does not check a comparison and counter-assignment.
The compound-truth implication branch is unreachable for its declared variant
values, although a separate implication-negation version exists. Keep all
current versions and history.

Independent Boolean calculations covered all 28 distinct structures in the
six negation templates and checked 136 revealed F/¬F rows, equivalent and
opposite formulas, and malformed/undeclared inputs. Existing logic tests passed
(23 passed); the three-atom oracle passed (1 passed, 67 deselected; 10-seed
cap). A focused descriptor/privacy check passed (1 passed, 192 deselected;
one Starlette deprecation warning).

The actual structured answer component was mounted in a local browser harness
with an invented public example at 390 px. A valid formula displayed a preview;
an undeclared atom set `aria-invalid` and showed a syntax message. This was
not an authenticated API flow or a screen-reader audit. One focused Vitest
passed (3 skipped). The first test start could not resolve dependencies in this
fresh worktree; `npm ci --ignore-scripts --no-audit --no-fund` installed 192
packages under the local ignored `frontend/node_modules`, without a lockfile
change. The local Vite server was stopped after inspection.

The audit report and plan describe a bounded table-answer extension, three
meaningful levels, privacy, counter-assignment handling, alternatives and
required tests. This is a prospective scope, not permission to edit shared
runtime files: #314 remains audit-only and #294 retains overlapping ownership.
The audit association test first failed, then all 21 audit tests and Ruff/format
checks passed. Two generated inventories matched; SHA-256:
b06a00c949de8aa4353c14b30b27bbd886f211f883be1fe400699bbbb8b194db.

## Topic 01.02: initial domain batch

Six exact choices are recorded as F93–F98. The legacy endpoint exercise has a
different objective from a complete-set answer. The whole-set rational and
root-over-positive-quadratic choices relate to target L1; the root quotient and
logarithmic ratio relate to L2. The latter two skip explicit intermediate
inequality/intersection or sign-case steps in the current solution. The
exponential-root example is a composition but has only one effective root
restriction; a meaningful L3 distinction remains unverified.

Independent exact arithmetic covered 80 parameter structures and 336 boundary
and sign membership samples; 13 independently specified correct and incorrect
answer strings passed the expected verdicts, including cancellation holes and
both interval endpoints. Four existing focused tests passed (64 deselected;
10-seed cap). The audit association test first failed on the absent record;
after adding it, all 22 inventory tests and Ruff/format checks passed. Two
regenerations matched at SHA-256
e144b7d6ef37422b635409ad88cba3a8a4b9c311ce14971f5afebc4165804602.

The mathematical self-review identified the missing solution steps; they are
recorded for separately owned implementation, not silently marked complete.
The UI self-review used the real set-answer component in a local 390 px
harness: a valid interval previewed, an undeclared variable showed an error
with `aria-invalid=true`, and no horizontal overflow appeared. An unfinished
interval was reported as incomplete. Four generated examples had a public
input descriptor and a solution visual but no statement visual. This was not
an authenticated API/reveal or screen-reader test. The operations self-review
kept the existing bounded contract, permanent codes and private-answer split;
no runtime code changed. No independent human review was performed.

The Vite launcher left child processes running after Ctrl-C. Their command
lines were checked against this worktree and ports 5178/5179 before stopping
those two processes; unrelated processes and worktrees were untouched.
Continue within Topic 01 and do not treat the sampled checks as full readiness.

## Topic 01.02: inverse-trigonometric domain batch

F99–F101 assess three choices. The affine arcsine and shifted-square arccosine
examples remain preparation. The arcsine-of-quadratic composition is an L3
candidate with two possible intervals; `a=1` joins them at zero. It does not
ask the learner to classify a symbolic parameter. All three solutions skip
useful intermediate algebra. A source on inverse-function domains and the
exact branch calculations are recorded in the audit report.

Independent arithmetic covered 44 declared parameter structures, 284 exact
membership cases and ten independently specified answer strings, including
the joined interval and an incorrectly excluded zero. Three existing focused
tests passed (65 deselected; 10-seed cap). A new inventory behavior test first
failed for the missing assessments; all 23 then passed, together with Ruff and
format checks. Two inventory regenerations matched SHA-256
3996198310c82ce6e8caf6d4568cf84905771b1a98cef5d4a204efb3474c97bc.

For UI self-review, the actual generated `arcsin(x²-2)` solution visual was
mounted at 390 px. Its two paths had identical “Domain” checkboxes; turning on
the four generic “Domain endpoint” labels made the text overlap. Irrational
endpoint tooltips used decimal coordinates. The result is a concrete visual
gap, not an independently reviewed accessibility audit. The surrounding exact
answer is separate; authenticated reveal and screen-reader behavior remain
unverified. A later owned change should distinguish controls and preserve exact,
legible endpoint information without exposing it before reveal.

The local server's orphan child was identified by its worktree and port before
being stopped. No runtime/UI files changed, no independent reviewer approved
the work, and no push, deployment or hosted Actions run was initiated. Continue
the remaining 01.02 families and then the next type in Topic 01.

## Topic 01.02: remaining elementary domain families

F102–F105 cover rational, quartic-root, arctangent-of-rational and affine
arccotangent examples. The first three relate to a single effective denominator
or root restriction; the quartic transformation makes exact L1 placement a
teaching decision. The total arccotangent composition remains preparation.
All twelve elementary domain templates have at least a structural assessment.
The exponential-root template was checked in the following batch. Other
families and piecewise/parameter objectives remain to inspect.

Independent checks covered 52 parameter structures, 284 boundary/membership
cases and ten independently specified answer strings. Four focused existing
tests passed (64 deselected; 10-seed cap). A behavior test first failed for
the missing records; after adding them all 24 tests and Ruff/format checks
passed. Two inventory regenerations matched SHA-256
bc4758d51818c6acbc85ec8a72ad3a4b8053fae725f8e3c8f54e9b91666a0ca3.

One generated rational solution visual listed three identical Domain path
labels and duplicated each excluded endpoint shared by adjacent intervals.
This is a data inspection corroborating the earlier mobile duplicate-label
finding; it was not a separate browser or screen-reader test. Record the
visual correction for separately owned work and preserve the private-answer
boundary. No runtime files were edited and no independent review occurred.

## Topic 01.02: exponential-root and parameter cases

The exponential-root family was checked for all 16 declared `a,b` pairs with
112 exact boundary/membership samples and three answer strings; one focused
existing test passed (67 deselected; 10-seed cap). F98 now records that the
solution omits the outer-domain explanation and interval isolation. It remains
uncertain whether one root inequality gives enough extra reasoning for L3.

The existing `real_set` contract rejects declared symbols, and its answer
validator rejects free-symbol endpoints. A focused behavior test confirms
this: a numerical sampled parameter cannot by itself check a symbolic
classification over all parameter regimes. The report gives the prospective
example `sqrt((x-a)/(x+1))`, with three cases separated by `a=-1`; 105 exact
rational samples corroborated the sign argument and cancellation boundary.
This is a suggested future exercise, not an implemented or fully reviewed
contract. Piecewise and other families have not been exhaustively searched.

One audit association test failed before F98 was updated; all 25 audit tests,
Ruff and formatting then passed. Two inventory regenerations retained SHA-256
bc4758d51818c6acbc85ec8a72ad3a4b8053fae725f8e3c8f54e9b91666a0ca3. No runtime files changed, and no independent reviewer,
authenticated UI or screen-reader check was involved in this batch. Next,
finish the remaining focused 01.02 source/contract review and proceed to the
next type inside Topic 01; coordinate any implementation separately.

## Topic 01.03: initial range batch

F106–F107 identify shifted-quadratic and restricted-semicircle inverse tasks.
They check the inverse domain, equal to the original range, within a three-part
inverse answer. They do not provide a standalone range objective. The inverse
range equals the original domain; the audit's earlier summary was corrected to
avoid conflating those two quantities. The piecewise L3 objective remains
unlocated in the inspected families, not proven absent repository-wide.

Independent calculations covered 48 declared parameter/branch structures,
240 range membership cases with constructive in-range witnesses, and four
independently specified correct/incorrect tuple answers. Two focused existing
inverse/range tests passed (66 deselected; 10-seed cap). The new audit test
first failed for the absent records; all 26 audit tests, Ruff and formatting
then passed. Two inventory regenerations matched SHA-256
85a3e45f9c38a23f92e028863bd5cc53127dac8a8d8b836918fc853d107acc8b.

A 390 px local harness using the actual public inverse descriptor displayed
the inverse-expression, inverse-domain and inverse-range groups. An entered
inverse-domain interval was retained without horizontal overflow. This was
not a standalone range task, authenticated API/reveal or screen-reader test.
The mathematical, UI and operations self-review supports reusing the existing
bounded real-set answer for a separately owned standalone range task while
preserving inverse tasks, codes and privacy; it does not establish readiness or
independent approval. The local Vite child was identified and stopped.

## Topic 01.03: piecewise range and oracle limitation

The report gives a prospective L3 two-branch example with range
`[0,2) U [3,4]`. In the second branch, the value 4 is attained at the included
point `x=2`, although it is also the limit at excluded `x=0`. Direct
substitution, solving for witnesses and splitting the domain at its turning
point corroborate the result. Six specified answer verdicts passed; the
permanent audit test checks witnesses and four verdicts.

The first unsplit independent calculation failed because local SymPy 1.14.0
`function_range` returned `[3,4)` for that second branch. Its source marks an
extreme open when it matches an excluded-endpoint limit without checking the
same value at an included endpoint. SymPy issue #30293 reports a related
open-bound error. This is a local oracle limitation, not evidence that an
existing MathLoop generator is wrong; other allowed SymPy versions were not
checked. Future range tests must verify endpoint attainment independently.

All 27 audit tests and four subtests, Ruff and formatting passed; two inventory
regenerations matched SHA-256
85a3e45f9c38a23f92e028863bd5cc53127dac8a8d8b836918fc853d107acc8b. The existing set-answer contract
accepted equivalent correct unions and rejected wrong endpoint choices. The
prospective L1/L2/L3 examples and UI behavior remain unimplemented; no runtime
files changed, no independent approval or authenticated UI test occurred, and
no push, deployment or Actions run was initiated.

## Topic 01.04: initial composition batch

F108–F110 cover a legacy single composition, four affine compositions and four
reciprocal/square compositions. The legacy source link is candidate-only.
The elementary solutions omit substitution and domain-preimage derivations.
For `f(x)=a/x`, `f(f(x))=x` retains `x!=0`; the reciprocal-square variants
have two, one or no excluded roots depending on the sampled shift.

Independent checks covered 112 parameter structures, 448 exact formulas,
1,152 domain samples and five specified tuple/component verdicts. Two focused
existing tests passed (66 deselected; 10-seed cap). The audit association test
failed before the records were added; all 28 audit tests and four subtests,
Ruff and formatting then passed. Two regenerations matched SHA-256
b87c4ce0a4fd48c3b4643726e6ea1464581686dbc97bd9811242b9427157e6d5.

A 390 by 844 px local harness using the actual public descriptor showed eight
labelled fields, eight repeated help blocks and a 2,657 px page; no horizontal
overflow appeared. The first formula and its excluded-zero domain were entered
and previewed. This was not an authenticated API/reveal, screen-reader audit
or measured usability study. The existing tuple and domain-aware formula
components remain the supported basis; a shorter single-goal option and
clearer steps need separate ownership. The Vite child was identified and
stopped. No runtime edit or independent reviewer approval occurred.

## Topic 01.04: remaining elementary compositions

F111–F112 cover the root-power and absolute-root choices. For `f=sqrt(x)`
and `g=x⁴`, both compositions simplify to `x²`, yet `g(f(x))` retains
`x>=0` and `f(g(x))` is defined on all reals. The checked answers preserve
those domains; current solutions omit the individual derivations. The
absolute-root choice combines two named functions; it does not demonstrate a
separately selectable chain of three named functions.

Independent checks covered 80 parameter structures, 1,600 domain samples,
1,408 exact formula evaluations and six current/prospective answer verdicts.
Two existing focused tests passed (66 deselected; 10-seed cap). A proposed
three-function chain yields `sqrt(x²-1)` with domain
`(-infinity,-1] U [1,infinity)`; the existing formula/domain tuple accepted
that pair and rejected an all-real domain in an isolated check. It remains a
design example, not an implemented generator or full equivalence proof.

The updated association test failed before the records were added; all 28
audit tests and four subtests, Ruff and formatting then passed. Two inventory
regenerations matched SHA-256
a36027269348b1b598b9adcc6d332a568e20233afa17ace73f2ee858a32f864c. UI evidence is the previous
eight-component mobile harness; no separate authenticated or screen-reader
check and no independent reviewer approval occurred. Preserve existing codes,
current access and private answers; coordinate any implementation separately.

## Topic 01.05: initial inverse batch

F113–F115 cover the legacy affine inverse, the rational inverse and the
negative-fourth-power branch. The legacy source association is candidate-only.
The rational and fourth-power solutions omit algebraic isolation, domain
exclusions or the reason for selecting the negative root. F106–F107 remain
related quadratic and semicircle inverse tasks; their range-only contract
findings apply to 01.03, not to the inverse objective itself.

All 25 affine parameter pairs satisfied both inverse identities symbolically.
Twenty rational/fourth-power structures passed 160 exact two-way composition
checks and four independently specified tuple verdicts. Two existing focused
tests passed (66 deselected; 10-seed cap). The new audit association test first
failed; after adding the records all 29 audit tests and four subtests, Ruff and
format checks passed. Two inventory regenerations matched SHA-256
d976e00546226acafc8fc16394f4228984d58a81c611ad5dbe9a0701294334ac.

The earlier 390 px inverse-input harness supplies the representative UI
evidence; no new authenticated or screen-reader test was performed. Existing
formula/domain/range components are the supported basis for later owned work.
No runtime change, independent approval, push, deployment or Actions run.

## Topic 01.05: exponential/logarithmic inverse compositions

F116–F117 cover an exponential of an affine function and a shifted logarithm.
They check inverse formula, domain and range, but omit the logarithm or
exponentiation step, isolation and the open-endpoint explanation. These are
related L3 composition candidates; meaningful level placement and complete
publication readiness remain unverified.

Independent calculations covered 144 declared parameter/variant combinations,
880 exact two-way checks and four correct/incorrect tuple verdicts. Some
combinations repeat the same `e`-base form because `c` is unused there. Two
focused existing tests passed (66 deselected; 10-seed cap). The updated audit
test failed before the records were added; all 29 audit tests and four subtests,
Ruff and formatting then passed. Two inventory regenerations matched the current
hash above.

All six indexed elementary inverse choices and the legacy affine choice now
have bounded assessments; F106–F107's earlier range-contract findings remain
specific to 01.03. The earlier 390 px three-field harness remains the UI
evidence. No authenticated/reveal or screen-reader flow, independent approval,
runtime edit, push, deployment or Actions run was performed. Continue with
01.06 inside Topic 01 and coordinate implementation separately.

## Topic 01.06: initial cross-subject equation batch

The repeated-polynomial, biquadratic and rational-cancellation generators are
verified AM1/10 items and relate to target L1, L2 and L3. They are currently
served under the Algebra `polynomial-roots` topic, not as Analysis inventory
rows. The crosswalk records the relationship without claiming an Analysis
selector exists. Preserve Algebra access and #294's shared-file ownership;
any shared-catalogue route needs separate coordination.

Independent checks solved 24 bounded parameter structures and exercised nine
complete, incomplete or extraneous-root answer sets. Three focused existing
tests passed (65 deselected; 10-seed cap). An initial test compared two
equivalent factorization structures as if they were identical; expansion
showed the difference was zero, and the corrected calculation passed. This
was an oracle mistake, not an application defect.

The new cross-subject registry test failed before the crosswalk was updated;
all 30 audit tests and four subtests, Ruff and formatting then passed. Two
inventory regenerations matched SHA-256
545f5b2702c8989916ffbfe70a5a8c3e19159d17bc2f64a352bbc628b3102ee3. The existing 390 px
real-set harness is only component evidence; no authenticated Algebra/Analysis
flow, screen-reader audit or independent review occurred. No runtime edit,
push, deployment or Actions run was initiated.

## Topic 01.06: exponential equations in Analysis

F118–F119 assess the same-base direct equation and positive-substitution
equation in the existing Analysis topic. The first solution omits isolating
`x`; the second omits explicit positivity, back-substitution and the case where
two substituted roots merge. These are different methods and provide related
L1/L2 candidates; individual target selection and readiness remain open.

Independent checks covered 384 direct parameter/variant combinations and all
64 substitution triples, including 16 merged-root cases; seven complete or
wrong answer sets were checked. Two focused existing tests passed (66
deselected; 10-seed cap). The new association test first failed, then all 31
audit tests and four subtests, Ruff and formatting passed. Two inventory
regenerations matched SHA-256
8a07a204fa7b8ac5326b486f2ec2a640f67e33a1e7e1649a85687861d111bc33.

The earlier 390 px real-set harness remains the shared-component evidence;
no new authenticated, screen-reader or independent review was performed.
No runtime edit, push, deployment or Actions run occurred. Continue with the
Analysis-served trigonometric equation candidate, still within Topic 01.

## Topic 01.06: periodic equation with two branches

F120 assesses the trigonometric choice `cos(4u)=sin(u/2)`. Its two branches
have periods `4*pi/(9b)` and `4*pi/(7b)`, and share one solution in a common
period. The solution omits the sine-to-cosine conversion, isolation of each
congruence and canonical-cell conversion. The prompt requires ordered periods
and canonical bases; a shifted but mathematically equivalent base is rejected
under that stated format. General periodic-union equivalence remains a later
owned design and runtime concern.

Independent exact checks covered 16 phase/slope pairs, 224 branch congruences
and 240 distinct common-cell representatives; four ordered/canonical answer
verdicts passed. One existing focused test passed (67 deselected; 10-seed
cap). The new association test failed before the record was added; all 32
audit tests and four subtests, Ruff and formatting then passed. Two inventory
regenerations matched SHA-256
be494acda20cc453c93e3bc90eddba0a8bbccc2ef2f0bc3854cf462f59ca27ce.

At 390 by 844 px, a local component harness using the real public descriptor
showed two branch groups and four fields; all sample values were entered and
previewed without horizontal overflow. The page was 1,837 px tall. This was
not an authenticated flow, screen-reader audit or usability study. No runtime
edit, independent approval, push, deployment or Actions run occurred.

## Topic 01.07: initial cross-subject inequality batch

Two verified AM1/11 families are currently served in Algebra's
`real-inequalities` topic, not in the Analysis inventory. The crosswalk records
their relationship to L2/L3 while preserving Algebra access and #294's shared
ownership. The rational sign solution omits a sign chart; the squared-factor
solution omits the isolated-point case and how it joins the interval.

For the squared-factor family, the isolated point is separate when `b<2a`,
coincides with the left endpoint when `b=2a`, and lies inside the interval
when `b>2a`. Across 16 declared pairs, the counts are 12, 2 and 2. This is a
fixed-parameter exercise, not a checked symbolic classification. Independent
checks covered 240 exact membership cases and nine correct or wrong answers;
two focused existing tests passed (66 deselected; 10-seed cap).

The cross-subject audit test failed before the crosswalk update; all 33 tests
and four subtests, Ruff and formatting then passed. Two inventory regenerations
matched SHA-256
be494acda20cc453c93e3bc90eddba0a8bbccc2ef2f0bc3854cf462f59ca27ce. The earlier real-set component harness is
limited UI evidence; authenticated cross-subject selection, screen-reader
behavior and independent review remain open. No runtime edit, push, deployment
or Actions run occurred.

## Topic 01.07: logarithmic inequalities in Analysis

F121–F122 assess the direct logarithmic and logarithm-difference choices. The
first omits why a base below one reverses the inequality and the final domain
intersection. The second omits sign-dependent isolation, zero-slope cases and
intersection with the original positive-argument domain.

Independent exact checks covered 128 base-parity structures, all 384 difference
parameter combinations, 3,712 boundary/sign samples and twelve correct or
incorrect answer sets. Of the 64 zero-slope combinations, 57 yield the whole
original domain, four are strict equality and empty, and three are strictly
false and empty. Two focused existing tests passed (66 deselected; 10-seed cap).

The new association test first failed; all 34 audit tests and four subtests,
Ruff and formatting then passed. Two inventory regenerations matched SHA-256
fa721cb07512cbd39bea6b9c9f017262973ff16233c70f52e46deffc0710ff2b. The previous 390 px real-set component harness remains the UI
evidence; no authenticated flow, screen-reader audit or independent review
occurred. No runtime edit, push, deployment or Actions run was initiated.

## Topic 01.07: periodic sine/cosine inequality

F123 assesses the Analysis-served periodic choice. The solution states the
phase-shifted sine interval but omits the x preimage, closed-endpoint and
canonical wrap derivation. It checks fixed numeric parameters and does not
request symbolic parameter classification.

Independent checks covered all 16 phase/slope pairs, 1,152 exact periodic
samples, 32 closed-boundary checks and three answer verdicts. Twelve pairs
produced split base sets across the period boundary. One focused existing test
passed (67 deselected; 10-seed cap) in 23.44 seconds locally on Windows; this
is not a production latency measurement. The new association test first
failed; all 35 audit tests and four subtests, Ruff and formatting then passed.
Two inventory regenerations matched SHA-256
1d6fa3016eb65e91b12a03d5597933de2e772e9708b654ddccb9dfe686de1905.

A 390 px local harness using the actual public descriptor accepted an exact
two-interval base with arcsine endpoints. The page did not overflow
horizontally, but the combined preview required a small internal horizontal
scroll. Authenticated reveal, screen-reader behavior and independent review
remain unverified. The Vite child was identified and stopped. No runtime edit,
push, deployment or Actions run occurred.

## Topic 01.08: graph transformations

Eight existing graph choices remain SelfReview. F124–F125 add solution gaps
for absolute-output and absolute-input without replacing F17–F18 retention
decisions. The given graph is available in the statement; the reference
sketch appears after reveal and is not automatically checked. The one-rule
solutions omit computed zeros and transformed vertices. Single scales do not
establish the two-operation L2 objective.

Independent checks covered 512 transformation/parameter structures and 5,888
vertex, segment-midpoint and continued-ray samples. All reference windows
contained the axes in their bounds. Eight existing SelfReview tests passed
(4 deselected; 10-seed cap), including the public prompt and 409 check result.
The new association test first failed; all 36 audit tests and four subtests,
Ruff and formatting then passed. Two inventory regenerations matched SHA-256
4144a6dfeca7ad99e09256151ad5d53490e9bc162a6a453b808125de7bffb0a6.

At 390 px, a local `ProblemCard` harness displayed the actual generated given
graph and notes field; a simulated reveal displayed the reference. The given
description included knots, while the reference description omitted exact
transformed coordinates. The statement and rule needed internal horizontal
scrolling; those containers were focusable. This was not an authenticated,
screen-reader or usability test. A later bounded checked graph contract needs
geometric equivalence, accessibility, privacy and runtime design. The local
Vite child was identified and stopped. No runtime edit, independent approval,
push, deployment or Actions run occurred.

## Topic 01.09: parity and domain symmetry

F126–F132 record the legacy scalar choice and six category variants. The
legacy prompt asks only for even or odd. The newer radical and absolute-value
examples are even; two rational examples are odd; a shifted cubic and a
radical with nonsymmetric domain are neither. The newer versions choose
internal variants within one legacy difficulty rather than expose each target
level independently. Source item-to-variant associations remain unverified.

For `x^3+a`, `f(0)=a` and `f(1)-f(-1)=2` disprove oddness and evenness. For
`sqrt(x+a)`, `a+1` is in the domain but its negative is not. The solutions
omit these witnesses and the reflected-domain explanation. A fixed category
control fits these examples; a future symbolic or piecewise task must also
handle or exclude the zero function, which is both even and odd. The target
L3 is a gap in the inspected candidate, not a universal absence claim.

Independent calculations covered 384 parameter/variant combinations, 1,920
exact parity/domain witnesses, 25 legacy pairs and twelve category verdicts.
One focused existing parity test passed (67 deselected; 10-seed cap), and one
frontend category test passed with three skipped by selection. The new audit test first
failed before the records; all 37 audit tests and four subtests, Ruff and
formatting then passed. Two inventory regenerations matched SHA-256
38bfe57f0b32fe0802b333a0c481b0820642a299a61df9707ced796ad0350c35.

At 390 by 844 px, a local harness with the real public category descriptor
showed labelled radio choices with no initial choice. Mouse selection and an
arrow key updated the value without page overflow. This was not an
authenticated flow, screen-reader audit or usability study. The Vite process
for this worktree and port was stopped and no matching process remained.
No runtime edit, independent approval, push, deployment or Actions run occurred.

## Topic 01 local navigation mockup

The owner asked for a preview. The local audit artifact
`docs/agents/handoffs/2026-11-13-analysis-topic-01-preview.html` shows the four
existing Analysis topic names and the nine proposed Topic 01 exercise types.
It uses the existing CSS tokens and component styles and native expandable
sections. It is explicitly labelled as a mockup and cannot start exercises or
select target types or levels. Its relative styles depend on the checkout's
`frontend/src/styles` directory; installed Geist fonts are optional and fall
back to the system font if unavailable. No application source was edited.

An independent catalogue read confirmed all four displayed topic titles,
their served Analysis status and their current legacy level sets. The source
handoff confirms the nine target types. The parity label covers both properties
because a function may be both even and odd. A static check confirmed local style
paths, four expandable sections, nine targets, and no form, script or iframe.
At 390 by 844 and 1280 by 900 px, browser inspection showed no horizontal
page overflow; a section opened by mouse and closed with Enter. No console
errors remained after correcting a missing favicon; initial technical wording
was also made clearer. The existing `CurriculumPage.test.tsx` baseline passed
(2 tests); this does not exercise the mockup or any new app behavior.
Screen-reader behavior, physical devices and the
authenticated practice flow remain unverified; no independent reviewer
approved this design.

For the preview only, an isolated temporary directory containing the HTML,
public CSS and fonts is served on `127.0.0.1:58023`. The original retained
session stopped after the prior turn, so the owner could not open its URL.
It was restarted as a hidden detached process (launcher PID 29376, listening
child PID 12336) and returned HTTP 200 in subsequent shell calls. The review
tab was queued by `open_in_codex`; its display was not confirmed. The server
is local-only and contains no backend or private answer data. Stop only this
owned process after the preview handoff or before restarting it; first verify
the current port owner and command line. Direct browser opening of the HTML
file remains unverified because the browser tool blocks `file:` URLs, although
its local stylesheet paths exist. Access from a different device cannot use
the host's loopback address.

At the owner's request, Tailscale Serve now exposes only this sanitized local
preview on tailnet HTTP port 8083, forwarding to `127.0.0.1:58023`. A temporary
root index points to the same mockup with paths adapted for that server. The
Tailscale hostname URL and its CSS returned HTTP 200 from the host; access from
another device has not been checked. The IP-address URL returned 404 because
the Serve virtual host uses the Tailscale hostname. Existing Serve ports
8080–8082 were preserved. Do not use Funnel or expose the repository; stop
only this mapping when no longer needed with `tailscale serve --http=8083 off`.

This mockup is a review aid rather than an application feature. A static image
would be simpler but cannot show the expandable interaction. At that point,
editing the live curriculum needed a separately coordinated scope and
file-ownership check; the later public-page claim is recorded below.
No push, deployment, GitHub Actions run or independent approval occurred.

## Topic 01 public curriculum tree implementation

The owner asked for the same tree as Algebra and directed execution, one topic
at a time. Issue #314's scope was amended for the public Topic 01 slice, and
claim https://github.com/whatvlad/mathloop/issues/314#issuecomment-6903844563
was published and re-read. `frontend/src/data/analysisGroups.ts` names four
existing Analysis practice topics; `CurriculumPage.tsx` renders them through
the same disclosure/list structure as Algebra. The existing combined Functions
and sequences route moved to the new group and appears once. All other
curriculum sections and links, including triple integrals, remain available.
The signed-in sidebar and direct exercise-type/three-level selection are not
part of this slice.

The classification follows the owner-supplied SYL-A1.1 preparation grouping.
There is no change to mathematical methods, generators, answers or solutions.
Reusing the existing group format and links keeps the navigation consistent
and preserves codes; alternatives of relabeling mixed pools as distinct exercise
types or rewriting the whole curriculum would misstate coverage or exceed this
batch. An independent registry read confirmed the four topic slugs are served
in Analysis; the target types remain specifications, not readiness claims.

The new test failed before the group existed, then passed. A second UI review
found that the old section heading still mentioned moved entries; its new
assertion failed before the heading was corrected. `CurriculumPage.test.tsx`
then passed 3 tests; `App.test.tsx` passed 52 tests; `npm run lint`, TypeScript
checking and `npm run build` passed. The build reported chunks above 500 kB;
this is a size warning, not a measured runtime or a claim about its origin.
The public page was inspected at 390x844 and 1280x900, with no horizontal page
overflow; native disclosure toggled by keyboard. A guest topic link went to
sign-in and stored the intended return route. Authenticated practice, screen
readers, physical devices and the other agent's eventual integration remain
unverified. No independent human review occurred.

For owner review, Tailscale Serve HTTP port 8084 forwards to a separate local
static build on `127.0.0.1:5189` (launcher PID 28308; listening child PID 9504).
This is a guest page preview only; its server returns 404 for `/api/topics`
and `/local-matrix-preview`, so it does not expose the development API. The
existing Tailscale ports were preserved; remove only this mapping with
`tailscale serve --http=8084 off` after review, then verify and stop the owned
server. The port 8083 mockup remains separate. No push, hosted Actions or
production deployment was performed.

## Topic 01 account-free local practice preview — 2026-11-16

At the owner's request, a separate local practice preview now accepts the four
existing Topic 01 pools without an account. Claims and the post-claim checks are
in #314: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6906613862
and https://github.com/whatvlad/mathloop/issues/314#issuecomment-6906711910.
The Issue remained In Progress, Order 1; no conflicting claim was seen for the
additional files. The other worktree's `PracticeSidebar.tsx`, local Algebra
preview, parser and `SolutionSteps.tsx` remain untouched.

`backend/local_analysis_preview.py` is a standalone FastAPI application; it is
not mounted by the production app and binds only to `127.0.0.1:5190` when run
as a script. It uses the existing registry, generator, public projection,
answer parser and checker, rendered steps and prompt visual. The explicit
catalogue allowlist contains the four served legacy pools and their actual
four or five levels; this is not a claim that the 112 target types or their
three target levels are individually selectable or ready. Problems are held
in memory with random identifiers, a one-hour lifetime and a maximum of 64
entries. Generation does not return a code, expected answer, solution or
generator record; answer and solution require their respective actions. There
are no accounts, production database connections, saved problem history or
progress locks. The shared card may keep a local solved counter for the support
notice and the theme control may keep a preference on the preview origin; the
problem and answer themselves are not saved.

On Windows, checks run in at most one child process at a time with a 12-second
wall-clock timeout. The existing Linux production worker additionally has OS
resource limits; the Windows preview does **not** have its memory/CPU limits
and is intended only for this trusted tailnet, not general public exposure.
The preview limits request rate and declared body size but is not a hardened
public service. A timeout or worker failure returns a retryable 503, not an
incorrect verdict. The static server exposes only the built preview entry and
its assets; it does not proxy the normal `/api`, Algebra preview or docs.

`frontend/local-analysis-preview.html` and `src/localAnalysisPreview.tsx` reuse
the existing card, answer input, solution steps, theme, tokens and Analysis
group. The two shared components gained an opt-in for the existing wrapped
text/math statement rendering, used only by this preview; the default callers
remain unchanged. The prompt visual stays visible before reveal. On phones the
topic picker closes after selection and focus moves to the practice content.
The small component opt-in was chosen over duplicating the practice card or
changing every production statement. Reusing the authenticated app with a
fake user would conflate preview with real account data; the original limited
guest demo does not expose these pools.

The log equation `2 log_5(x) = log_5(16)` was calculated separately: the
domain is positive and the unique solution is 4. The real local worker accepted
`{4}` and rejected `{-4}`. Independently, the trigonometric sample
`2 arcsin(1/2) + 4 arccos(-sqrt(3)/2)` equals `11 pi/3`; that answer was
accepted and `10 pi/3` rejected. In a browser the local checker accepted the
correct negation of a logic statement and, on the tailnet URL, correctly
classified a 6-8-10 triangle as a false acute-triangle proposition. The
solution appeared only after its button. These are independent calculations,
not an external expert review of all generated tasks.

The new backend suite passed 6 tests, including private-response boundaries,
one real subprocess check and timeout handling. Four frontend suites passed
80 tests, including preview/tree behavior and existing card/curriculum/app
checks. ESLint, TypeScript through the normal frontend build, Ruff and Ruff
format checks passed. Normal and preview builds succeeded with the existing
large-chunk warning. A live tailnet HTTP sample generated two problems for
each of the 18 available pool/level combinations: 36 responses, no failures
or private answer/record keys. This is a smoke check, not a mathematical or
quality audit of every family and level. A self-review graph was independently
confirmed in the public prompt projection; the opt-in UI test checks that a
given graph remains visible before solution reveal.

Browser checks used 390x844 and 1280x900 viewports, topic selection, independent
answer checks, solution reveal and page-width measurements; no browser console
errors remained. Longer prose was initially a horizontal formula; the wrapping
assertion failed first and passed after the opt-in fix. `/practice` and the
preview catalogue returned 200 through Tailscale; `/api/topics`,
`/local-matrix-preview/generate`, `/docs` and a traversal probe returned 404.
The normal frontend build does not contain the separate preview HTML entry or
the preview API path. No physical-device, screen-reader, concurrency stress,
independent expert or all-family review was performed. Some existing solution
wording exposes internal terminology such as "sampled parameters" and remains
an exercise-content improvement for a later owned batch.

The tailnet-only URL is `http://lp.taile4307f.ts.net:8085/practice`, forwarded
to `127.0.0.1:5190`; ports 8080–8084 were preserved. Preview build assets are in
`%TEMP%\mathloop-analysis-local-20261116\dist`; the detached Python launcher
was PID 29088 and the listening child PID 30044 at the time of verification.
Before stopping anything, recheck the port owner and process command line. Stop
only this mapping with `tailscale serve --http=8085 off` and then stop its
verified owned process. The host was tested using the Tailscale hostname;
access from the owner's other device is unverified. The preview requires this
computer and Tailscale to remain running. No push, hosted Actions, production
deployment or independent approval occurred.

Next: obtain the pending ownership answer before editing the signed-in
`PracticeSidebar.tsx`; otherwise continue the evidence-based Topic 01 audit in
a disjoint, separately claimed batch. Investigate each existing generator's
methods, checkers, full teaching steps and visuals before marking any target
type/level ready.

## Basic trigonometry: shorter solution steps — 2026-11-16

The owner clarified that the long individual steps were in **Trigonometric
functions and equations**. The earlier tentative nested-negation claim was
superseded and its unfinished edits removed. Claim
https://github.com/whatvlad/mathloop/issues/314#issuecomment-6922796119 covers
one existing family, `elementary-inverse-trig-values-v1`, the only current
Basic choice for that topic. It has six inverse-sine inputs and two expression
shapes: a weighted arcsin/arccos sum and a quotient with arcsin(1).

The reveal now separates the given expression, the first principal angle, the
second principal angle, substitution, coefficient multiplication, a common
denominator or cancellation where applicable, and the exact result. The two
angle steps provide expandable principal-range and exact-angle checks; the
quotient provides an expandable nonzero-factor rule. A sum is displayed over
two lines on small screens. The first UI review found an invalid KaTeX command;
after correction, the next review found the general rule still scrolled on a
phone. Failing assertions preceded both fixes, and the principal range is now
shown on its own short line. A separate exact check then removed redundant
`1` coefficients in the common-denominator line.

The mathematical method uses the principal arcsin range `[-pi/2, pi/2]` and
arccos range `[0, pi]`, then exact arithmetic. The ranges and their inverse
definitions are corroborated by [OpenStax, Inverse Trigonometric Functions](https://openstax.org/books/algebra-and-trigonometry-2e/pages/8-3-inverse-trigonometric-functions).
For example, `2 arcsin(1/2) + 4 arccos(-sqrt(3)/2) = pi/3 + 10pi/3 = 11pi/3`.
For `arcsin(-sqrt(3)/2)/(2 arcsin(1))`, the angles are `-pi/3` and `pi/2`,
so the value is `-1/3`; the local checker accepted that answer in the browser.

The helper is used only at solution reveal for this exact frozen version. It
uses a bounded lookup and rational arithmetic; it does not change the generator,
answer, code, stored private solution, registry or topic selection. Saved,
non-archived instances of this version receive the clearer presentation on
reveal; archived paths keep their stored solution. The same helper serves the
isolated preview and existing normal reveal path. A short, generic replacement
of all solution steps would leave the mathematics unexplained; splitting LaTeX
at arbitrary separators could also change its meaning. A separate generator or
UI was not introduced. This is not the missing three-level target selector.

Independent exact calculations checked all 96 combinations of the six inputs
and coefficients 1–4, including zero and negative angles, every displayed
substitution, multiplication and common denominator, and both expression
shapes. Six seed-derived examples checked accepted and rejected answers and
unchanged code replay. A three-problem pooled integration test profiled reveal
and found no SymPy calls or symbolic task rebuild. The new helper tests passed
10 cases; the preview/backend group passed 17 tests before the final cosmetic
coefficient change, followed by the 10 helper tests again. The existing
principal-inverse-trig tests passed 4 tests with `MATHLOOP_SEEDS=10`; the
existing computational catalogue/replay/privacy test passed. Frontend card and
preview tests passed 25 tests. Ruff, Ruff format and mypy passed. A KaTeX
`throwOnError` run rendered all 1,074 final formula instances without errors.

The actual Tailscale preview was inspected at 390x844 and 1280x900. Both sum
and quotient examples were displayed; the principal-range detail opened and
closed by keyboard, with no page overflow or KaTeX errors in the inspected
cases. The corrected common-denominator line was also inspected on mobile.
No physical device, screen reader, production database flow or independent
expert review was tested. The current Basic family has no unit-circle visual;
the rest of the trigonometry levels and their solution quality remain unchanged
and unreviewed in this batch. Do not describe the whole topic as finished.

The preview server had stopped since the prior turn and was restarted. After
the final correction, Tailscale port 8085 forwards to `127.0.0.1:5190`;
launcher PID 14324 and listener PID 31688 were observed. The owner must refresh
and generate a new problem because preview problems are held only in memory.
Verify the port owner before stopping it. No push, hosted Actions or deployment
was performed. Next: continue trigonometric solution families one at a time,
checking current Issue/file ownership before expanding the scope; keep the
signed-in sidebar excluded until its ownership is resolved.

## Owner-confirmed solution appearance — 2026-11-16

The owner confirmed that all exercise solutions should keep the reviewed
short-step appearance. The project-wide target is recorded in
`docs/intent/CONTENT_STYLE.md`: separate numbered actions, compact formulas,
expandable relevant rules, accessible layouts and mathematically appropriate
visuals. The number of steps and method must still fit the actual problem;
the standard does not justify omitting reasoning or adding irrelevant graphics.

Apply the standard progressively, topic by topic and in separately owned
batches. At the time of this decision, only the Basic inverse-trigonometric
values family had been updated; see the following batch for subsequent work.
The owner confirmed a presentation target, not a push or deployment.
The coordination claim is
https://github.com/whatvlad/mathloop/issues/314#issuecomment-6923412446.
Next: inspect and claim the next trigonometry family, then implement and verify
its solution against the standard without touching another agent's files.

## Trigonometry: sine and cosine squares — 2026-11-16

After the owner confirmed the common solution appearance, claim
https://github.com/whatvlad/mathloop/issues/314#issuecomment-6923473441 covered
the next family in the same topic: `elementary-trig-linearization-square-v1`
at existing level 2. At reveal the solution now shows the given expression,
the relevant power-reduction identity, the explicit angle substitution,
substitution into the expression, distribution and the combined result as
short numbered steps. The double-angle identity and a concise explanation are
expandable. A teaching review found that the first draft used `u` without
identifying the given angle; a focused test failed before the separate
`u = ...` step was added. The owner-confirmed shared target is in
`docs/intent/CONTENT_STYLE.md`.

The method uses `sin²(u) = (1 - cos(2u))/2` or
`cos²(u) = (1 + cos(2u))/2`, then exact rational arithmetic. These identities
follow from the double-angle formulas; see [OpenStax, Double-Angle and Reduction Formulas](https://openstax.org/books/algebra-and-trigonometry-2e/pages/9-3-double-angle-half-angle-and-reduction-formulas).
For example, `2 cos²(2x) + 3 = 4 + cos(4x)` and
`2 sin²(4x) + 3 = 4 - cos(8x)`. On the actual local preview, the first
example accepted `4+cos(4*x)` and rejected `4-cos(4*x)`.

The same bounded-fraction helper is used by the existing non-archived reveal
and isolated preview. It does not change the frozen generator, answer, code,
stored private steps, registry, catalogue or archived path. The local preview
adds an explicit **Sine and cosine squares** choice for this existing family
at level 2 while retaining **Mixed practice**; this is not a complete target
type selector and does not change the production API. A generic automatic
split of arbitrary LaTeX could break mathematical meaning, and duplicating the
generator or UI would undermine replay and consistency; the version-specific
reveal helper reuses the existing card and step/rule components instead.

Independent checks verified both sine/cosine identities and all 128 direct
combinations of coefficients 1–4, each displayed substitution, distribution
and final coefficient, plus the parity behavior of all six declared variants.
Two seed-derived examples checked accepted and rejected answers and unchanged
code replay. A three-problem pooled integration test found no SymPy calls or
symbolic task rebuild during reveal. Backend preview and both solution suites
passed 23 tests, followed by the square suite's 6 tests after adding malformed
and mismatched code checks. The existing multiple-angle and inverse-trig tests
passed 6 with `MATHLOOP_SEEDS=10`; the computational catalogue/replay/privacy
test passed. Frontend preview/card/curriculum tests passed 28. Ruff, Ruff format,
mypy, frontend ESLint and the normal frontend build passed; Vite reported the
existing large-chunk warning. KaTeX rendered 896 formula instances without error.

The tailnet preview was inspected at 390x844 and 1280x900 for both sine and
cosine, the selector, keyboard expansion, checking and solution reveal. The
inspected phone cases had no page or visible formula overflow and no KaTeX
errors; Basic still worked after switching levels. Physical-device access,
screen readers, full production database flows and independent expert review
remain unverified. No graph was added for this identity; a useful interactive
comparison remains potential later work. Other level-2 and later trigonometric
families have not been updated or reviewed in this batch.

The preview was rebuilt separately into
`%TEMP%\mathloop-analysis-local-20261116\dist-square` and restarted on the
existing tailnet-only `http://lp.taile4307f.ts.net:8085/practice` mapping.
Launcher PID 23676 and listener PID 22268 were observed; verify the owner before
stopping it. Refresh and generate a new problem after a restart. No push,
hosted Actions or production deployment was performed. Next: continue the
remaining trigonometry families one owned batch at a time, preserving the
owner-confirmed short-step appearance and rechecking overlapping ownership.

## Square-root domain: parabola and closed interval — 2026-11-16

The owner supplied a six-case parabola reference for inequalities and domains,
asked for clear visuals inspired by 3Blue1Brown, and retained the direction to
work one topic at a time. Claim
https://github.com/whatvlad/mathloop/issues/314#issuecomment-6925124926
selects one existing family, `elementary-domain-exponential-root-v1`, at its
current level 3. The public Issue, Project, open PRs and visible worktree edits
were reread after claiming; no conflicting claim or edit of the selected plot
files was found. Another worktree's SolutionSteps, PracticeSidebar, parser,
shared styles and local algebra preview remain untouched.

For `f(x)=exp(sqrt(b²-(x-a)²))`, the exponential accepts every real input.
The radicand must therefore be nonnegative, equivalently
`(x-a)² <= b²`, `-b <= x-a <= b`, or `a-b <= x <= a+b` for the generator's
positive integer `b`. Both endpoints belong to the domain because square root
of zero is real. The graph depicts the **radicand**, not `f`: it shows its
downward-opening parabola, the nonnegative arc, the corresponding x-axis
interval and two filled endpoints. The steps introduce `g(x)` and derive the
inequality in short actions, with expandable square-root and square-bound rules.
Graphing the radicand to find where it is nonnegative is also described in
[OpenStax, Domain and Range](https://openstax.org/books/precalculus-2e/pages/1-2-domain-and-range).

The same bounded reveal helper serves the normal non-archived solution and the
isolated local preview. It redraws only deterministic parameters from the code;
it does not rebuild a symbolic task at reveal. The frozen generator, answers,
code, registry, catalogue, stored private steps and archived behavior remain
unchanged. The graph is absent before solution reveal. The local preview now
offers **Square-root domain** at **Functions and sequences / 3**, alongside
mixed practice; this does not add a production type selector or imply all
target types and levels are available independently.

An additive, optional `given` / `active` / `domain` tone reuses the existing
bounded `plot2d` format, renderer and theme tokens. Legacy untoned plots retain
their prior fields and style; unrecognized tones are rejected. Labels, a text
description, filled circles and keyboard-operable visibility controls convey
meaning as well as color. The parabola is sampled for display; integer roots,
interval and solution remain exact. The plot window clips the far tails for
legibility. The highest measured diagram used 114 of the 192 permitted path
points and 2,213 of 8,192 JSON bytes. Considered alternatives were a separate
graph platform, deriving colors from magic labels, or a static number line.
The additive typed extension is better supported here because it reuses the
existing validation, axes and controls while preserving old graphs; it is not
a claim of universal optimality. Animated construction was not necessary for
this first case and is not claimed as implemented.

Independent symbolic inequality calculations and direct checks covered all 16
`a,b` pairs, displayed transformations, sampled curve values, both filled
endpoints. All six declared variant values and all four `c` values were also
checked for one fixed `a,b` pair; neither occurs in the family's formula.
Three seed-derived cases checked correct closed and incorrect open
intervals, the original task, permanent-code replay and unchanged stored steps.
A pooled reveal test found no SymPy calls or symbolic task rebuild. Malformed
and mismatched codes and invalid semantic tones are rejected. Relevant backend
suites passed 47 tests with one Linux resource-limit test skipped on Windows;
the FastAPI test client emitted its dependency deprecation warning. The focused
frontend plot, preview and curriculum suites passed 7 tests; Ruff, format,
mypy for the four affected backend source files, frontend typecheck, ESLint,
and both normal and local-preview builds passed. Vite reported large chunks.
KaTeX rendered all 128 formulas for the 16 parameter pairs without error.

The mathematical/teaching self-review checked the root condition, graph signs
and included endpoints. The UI self-review initially found a clipped repeated
formula and a narrow mobile plot; identifying the shorter radicand, widening the
plot, and splitting the expandable rule corrected the observed problems.
At 390x844, the actual local preview showed no visible formula or page overflow;
an open interval was rejected and its closed counterpart accepted. Keyboard
Space hid and restored the interval layer. At 1280x900, light and dark themes
were inspected. Computed layer-to-background contrast ratios were at least 5.8:1
in the inspected light theme and 7.85:1 in dark. The DevOps self-review checked
old plot round-tripping, bounded size, private reveal and no symbolic rebuild.
These are self-reviews and calculations, not independent expert approvals.

Unverified: physical devices, screen readers, complete production database and
Linux worker flows, and an independent expert review. This family always has
two distinct included roots; strict inequalities, excluded endpoints,
zero-discriminant, no-root and all other domain/inequality families remain for
later owned batches. No other trigonometric family was completed here.

The preview assets are in `%TEMP%\mathloop-analysis-local-20261116\dist-domain3`.
Tailscale port 8085 remains tailnet-only and forwards to `127.0.0.1:5190`.
The final observed launcher PID was 26040 and listener PID was 25612.
The user must refresh and generate a new problem after a preview restart;
problems are held only in memory. Check the port owner and command before
stopping it. No push, hosted Actions or production deployment was performed.
Next: check the current Issue, Project and file ownership, then choose the next
single domain/inequality family, including open endpoints where applicable. The
Issue update is https://github.com/whatvlad/mathloop/issues/314#issuecomment-6925449450.

## Owner clarification: visualize the set, not only quadratics — 2026-11-16

The owner clarified that the earlier quadratic image was an example: the
requirement concerns visualization of solution sets and domains in general.
For a one-dimensional set, use a number line with accurate endpoints; for
higher-dimensional domains, use an appropriate region or solid when useful.
The chosen visual must fit the actual mathematics. This direction is recorded
in `docs/intent/CONTENT_STYLE.md`; it does not mean that every existing family
or a general 2D/3D domain renderer has already been updated.

Claim https://github.com/whatvlad/mathloop/issues/314#issuecomment-6925510317
covered one next family, `elementary-domain-root-quotient-v1`, at current
Functions and sequences level 3. For `f(x)=sqrt(b-x)/sqrt(x+a)`, the numerator
requires `b-x >= 0`, and the real, nonzero square root in the denominator
requires `x+a > 0`. Since this family uses positive integer `a` and `b`, the
intersection is `(-a,b]`. The left endpoint is excluded because it makes the
denominator zero; the right endpoint is included because the numerator may be
zero. [OpenStax, Domain and Range](https://openstax.org/books/algebra-and-trigonometry-2e/pages/3-2-domain-and-range)
corroborates the two underlying restrictions.

The revealed solution separates each condition, its solution, their
intersection and the final interval into short steps, with expandable rules.
An axis displays the highlighted allowed values, a hollow left point, a filled
right point and a textual description. The user can toggle the interval layer
and point labels. The picture is introduced with the final solution step; it is
absent before reveal. A local-only **Root in denominator** choice was added to
the existing level-3 preview selector, preserving mixed practice and the earlier
quadratic example. The production selector, generator, answers, codes, stored
private steps, registry, catalogue, archived behavior and other subjects are
unchanged.

The optional `number-line` presentation extends the existing `plot2d` contract
and renderer, rather than adding a separate visualization platform. A general
2D coordinate grid would show the interval but add an irrelevant vertical axis;
the number-line layout is more directly suited to this one-dimensional set.
Keeping the layout optional preserves existing untoned and two-dimensional
plots. Both backend and frontend reject an invalid layout or geometry away from
the number line, and the usual finite-data and size limits still apply. The
number-line layout is not a general 2D/3D region implementation.

Independent symbolic solutions of both conditions and direct calculations
checked all 16 `a,b` pairs, each displayed transformation and the hollow/filled
endpoints. All `c` and variant values were checked for a fixed pair, and do not
occur in this family's formula. Three seed-derived examples checked both wrong
endpoint choices, the correct half-open answer, unchanged code replay and
unchanged stored steps. The pooled reveal test covered this family and the
earlier quadratic family without SymPy calls or symbolic task rebuilds. Focused
backend suites passed 54 tests, with one Linux resource-limit test skipped on
Windows and the FastAPI test-client deprecation warning. Plot, local preview
and curriculum frontend suites passed 8 tests. Ruff, format, mypy on the four
affected backend sources, frontend ESLint and typecheck, normal and local
builds passed; Vite reported its large-chunk warning. KaTeX rendered all 128
formula instances without error.

At 390x844, the actual tailnet preview showed the hollow and filled points, no
pre-reveal visual, no visible formula or page overflow, and no KaTeX errors.
For one case, the browser rejected both `[-4,3]` and `(-4,3)` and accepted
`(-4,3]`; Space hid and restored the interval layer. At 1280x900 the dark theme
showed the same endpoint distinction, with no visible formula/page overflow.
The light theme was also inspected. Mathematical/teaching, UI/UX and DevOps
checks are self-reviews, not independent expert approvals. Physical devices,
screen readers, full production database and Linux worker flows, other domain
families, and an independent expert review remain unverified.

The preview assets are in `%TEMP%\mathloop-analysis-local-20261116\dist-region`;
Tailscale port 8085 forwards only to `127.0.0.1:5190`. Check the listener's
owner and command before stopping it. Refresh and generate a new problem after
a restart because preview problems are in memory. No push, hosted Actions or
production deployment occurred. Next: reread the Issue, Project and worktree
ownership, then select one next domain/inequality family; reuse the appropriate
set representation and record the scope and evidence.

## Logarithm domain: two unbounded regions — 2026-11-16

The owner reiterated the direction to continue. Claim
https://github.com/whatvlad/mathloop/issues/314#issuecomment-6930684851
covered one more family in the same domain topic:
`elementary-domain-log-ratio-v1`, currently at Functions and sequences level 4.
For `f(x)=log((x-a)/(x+b))`, the argument must be strictly positive. The
numerator is zero at `a` and the denominator at `-b`; both are excluded. With
the family's positive `a,b`, the quotient is positive when both terms are
negative (`x < -b`) or both are positive (`x > a`). Its exact domain is
`(-infinity,-b) union (a,infinity)`. The logarithm restriction is corroborated
by [OpenStax, Graphs of Logarithmic Functions](https://openstax.org/books/college-algebra-corequisite-support/pages/6-4-graphs-of-logarithmic-functions)
and the sign method by [OpenStax, Solve Rational Inequalities](https://openstax.org/books/intermediate-algebra-2e/pages/7-6-solve-rational-inequalities).

The reveal separates the argument restriction, each critical point, the two
sign cases, their intersections and the result. Expandable rules explain the
logarithm and quotient sign. The existing number-line layout displays two
highlighted rays with hollow excluded points and outward arrowheads, labeled
controls and a text alternative. Arrowheads use the color of their own semantic
layer; legacy untoned plot arrows retain the old marker. The rays end within the
window and arrows indicate continuation, while the interval answer remains exact.
The largest measured graph was 598 of 8,192 allowed JSON bytes. The graph is
available only at solution reveal. Reusing the bounded plot and its controls is
better supported here than a separate graph system or a sign table without a
visual set; it is not a claim of universal optimality. The frozen generator,
checking, permanent codes, stored private steps, registry, archive, production
selector and other subjects remain unchanged. The local preview adds
**Logarithm of a fraction** at level 4 and keeps the level-3 examples.

Independent symbolic inequality calculations and direct display checks cover
all 16 `a,b` pairs, the two conditions in each sign case, excluded boundaries,
ray directions and final exact union. All `c` and six variant values were also
checked for one fixed pair and do not occur in this family's formula. Three
seed-derived cases checked each wrongly included endpoint, a missing interval,
the correct union, stored steps and code replay. A pooled reveal test covered
all three updated domain families without SymPy calls or symbolic task rebuild.
Focused backend suites passed 60 tests with one Linux-resource-limit test
skipped on Windows and a FastAPI test-client deprecation warning. After adding
explicit checks for every displayed sign condition, the domain suite passed 18
tests. Plot, preview and curriculum frontend suites passed 9 tests. Ruff,
format, mypy for four affected backend sources, frontend typecheck, ESLint,
normal and local builds passed; Vite reported large chunks. KaTeX rendered 160
formula instances without error.

In the 390x844 tailnet preview, both outward arrowheads and open points were
visible and no graph appeared before reveal. The first mobile review found an
overflowing expandable logarithm rule; splitting it into two lines removed the
observed overflow. After the fix the visible formulas and page fit the viewport.
For one browser example, `(-inf,-4] U (3,inf)` and `(-inf,-4)` were rejected;
`(-inf,-4) U (3,inf)` was accepted. Keyboard Space hid and restored the left
ray. A 1280x900 light-theme inspection showed the same open endpoints and
matching ray/arrow colors; the earlier level-3 examples still displayed correct
open/filled points on mobile. These mathematics, UI/UX and DevOps checks are
self-reviews and calculations, not independent expert approvals. Physical
devices, screen readers, full production database and Linux worker flows,
other domain/inequality families and independent expert review remain unverified.

The preview assets are `%TEMP%\mathloop-analysis-local-20261116\dist-log-region`.
Tailscale port 8085 is tailnet-only and forwards to `127.0.0.1:5190`. Refresh
and generate a new problem after any restart; problems are held in memory.
The observed launcher PID was 22300 and listener PID was 22936. Verify the
listener owner and command before stopping it. No push, hosted
Actions or production deployment occurred. Next: reread Issue, Project and
worktree ownership before selecting the next single domain/inequality family;
continue using the representation suited to its actual solution set. The Issue
update is https://github.com/whatvlad/mathloop/issues/314#issuecomment-6930870629.

## Hatched number-line regions — 2026-11-16

The owner supplied a hand-drawn number line with diagonal hatching over allowed
regions and open/filled endpoint marks, and asked for that kind of display.
Claim https://github.com/whatvlad/mathloop/issues/314#issuecomment-6931030441
covered a narrow presentation change for the existing number-line layout. The
renderer now draws a hatched strip above each visible domain interval or ray.
Its horizontal bounds come from the same path as the allowed x-values; open
and closed points and arrows remain those of the actual problem. The strip is
a one-dimensional set cue, not a 2D region, and the caption explains it.
Hiding a layer also hides its hatch. The supplied mixed open/closed example was
covered by a UI fixture, not fabricated as a new problem.

The rendering reuses the bounded `plot2d` data, SVG, existing theme tokens and
controls. Each figure gets its own pattern identifier, so separate diagrams do
not collide. A solid band and a bitmap overlay were considered; an SVG hatch is
scalable, conveys meaning beyond color and matches the owner's reference while
keeping exact path geometry. The existing two-dimensional/parabola view and
untoned legacy plots do not receive hatching. There are no generator, answer,
backend, API contract or stored-data changes in this batch. General 2D/3D
domain shading and the remaining exercise families are not claimed complete.

The mathematical/teaching self-review checked that a hatch is aligned with its
allowed path, that disjoint rays leave their middle gap empty, and that open,
closed and unbounded endpoints remain distinct. Frontend tests also checked
layer toggling and independent patterns for multiple figures. The focused
plot/preview/curriculum suites passed 10 tests; existing domain, replay and
local-preview tests passed 29 with a FastAPI test-client deprecation warning.
Frontend typecheck, ESLint, normal and separate local-preview builds passed;
Vite reported large chunks. No independent expert reviewer was involved.

At 390x844 through the actual tailnet preview, the two-ray example showed
separate hatched strips, two hollow endpoints and outward arrows; Space hid and
restored the selected ray and its hatch. The half-open example showed one strip,
one hollow endpoint and one filled endpoint, with matching strip bounds. Both
were absent before solution reveal. The earlier parabola remained unhatched.
At 1280x900 the two-ray view was inspected in light mode, and the phone view in
dark mode; the inspected pages had no page overflow or KaTeX errors. This is
browser emulation rather than a physical-device or screen-reader test. Full
production database and Linux worker flows, other exercise families, and an
independent expert review remain unverified.

Preview assets: `%TEMP%\mathloop-analysis-local-20261116\dist-hatch-final`.
Tailscale port 8085 remains tailnet-only and forwards to `127.0.0.1:5190`;
the observed launcher PID was 12184 and listener PID was 9896. Verify the port
owner and command before stopping it. Refresh and generate a new problem after
a restart because preview problems are held in memory. No push, hosted Actions
or production deployment occurred. Next: reread Issue, Project and file
ownership, then continue one domain/inequality family at a time. The Issue
update is https://github.com/whatvlad/mathloop/issues/314#issuecomment-6931191107.

## Direct local exercise selection — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6932013075.
The isolated Analysis preview tree now lists the four previously implemented
exercise choices under their topics. Selecting one opens its existing level and
type directly; choosing the topic still opens mixed practice. This is a local
preview change, not a production navigation change or complete type catalogue.
The focused preview test passed, TypeScript and the separate preview build were
run, and the actual 390px tailnet view selected the logarithm family at level 4
and generated a problem without page overflow. Vite reported large chunks.
The generator and answer logic were not changed in this batch. Physical-device,
screen-reader and production authenticated flows remain unverified.

Preview assets: `%TEMP%\mathloop-analysis-local-20261116\dist-direct-tree`.
The user must refresh and generate a new problem after restart. No push, Actions
or deployment occurred. Next: separately claim and implement mathematically
distinct logarithm-domain variants with included endpoints, with independent
checks and visual review; also address the requested trigonometric graphs and
missing limit visuals in later owned topic batches.

## Owner-selected navigation — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6932484998.
The owner selected exercise type in the tree and difficulty in the content.
The isolated preview no longer repeats the type selector. A selected exercise
shows its actual currently supported difficulty only; topic-level mixed
practice retains its levels. The missing meaningful difficulty levels are not
fabricated and remain outstanding. The existing preview test and TypeScript
check passed; the separate preview build passed with Vite's large-chunk warning.
At 390px through Tailscale, selecting the logarithm exercise showed level 4,
no duplicate type control, and generated a problem without page overflow.
Physical-device, screen-reader and production authenticated flows are unverified.
Assets: `%TEMP%\mathloop-analysis-local-20261116\dist-tree-level`; refresh and
generate a new problem after restart. No push, Actions or deployment occurred.
Next: separately coordinate and implement missing mathematical variants and
levels, followed by the requested trigonometric and limit visual work.

## Slanted open endpoint — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6932800779.
The number-line hatch now slopes inward at an excluded endpoint, with its open
circle preserved; included endpoints retain a vertical hatch edge. The line and
set remain exact: the diagonal is a decorative cue, not a second coordinate.
Focused plot and preview tests passed 7 tests. The local preview build passed
with Vite's large-chunk warning. At 390px the actual tailnet preview showed a
slanted open left edge, a closed right point, and no page overflow. Physical
devices, screen readers and production authenticated flows remain unverified.
Assets: `%TEMP%\mathloop-analysis-local-20261116\dist-slanted`. No push, Actions
or deployment occurred. The owner's requested Basic, Middle and Advanced
levels remain outstanding: the current families each have only one actual
level. Implement distinct reasoning and cases in separately claimed batches;
do not label identical tasks as three meaningful levels.

## Local topic-tree repair — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6932954898.
The local Analysis preview groups exercise types under collapsible topic rows,
with a separate Mixed practice entry and a visible current selection. Topics
without direct exercise choices remain selectable. The existing details and
design-token patterns are used, with preview-only CSS; the other worktree's
sidebar and shared styles are untouched. The local preview and plot suites
passed 7 tests; TypeScript and ESLint passed. The separate preview build passed
with Vite's large-chunk warning. At 390px, the tailnet preview expanded a topic,
selected an exercise, closed/reopened the menu, retained selection and generated
a problem without page overflow. At 1280px, Enter expanded a topic and the
selected trigonometry type showed its actual level. Physical devices, screen
readers, authenticated production navigation and complete curriculum coverage
remain unverified. This repairs the local Topic 01 tree only; unimplemented
types and the requested three meaningful levels remain outstanding.

Assets: `%TEMP%\mathloop-analysis-local-20261116\dist-tree-repair`. Refresh
after restart. No push, Actions or deployment occurred. Next: coordinate the
missing mathematical variants and levels, then the requested visual work.

## Quartic-root domain solution — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6933681616.
For the existing `elementary-domain-quartic-root-v1` family, reveal now explains
the radicand condition, moving the fourth power, taking two square roots,
absolute value, the double inequality and the closed domain separately. The
square-root and square-of-a-square rules expand. A number-line visual shows the
closed interval `[-a,a]`. Because `a>0` and `x²>=0`, taking nonnegative square
roots is equivalent at each step. Reusing the bounded reveal helper and existing
plot preserves the frozen generator, codes, checking, stored solution and archive;
rewriting the generator or relying on the old one-line explanation were considered.
The isolated preview adds Fourth-power root domain at its actual level 2.

Direct exact checks cover all four values of `a`, intermediate formulas, both
closed endpoints, accepted closed and rejected open intervals. Three seed-derived
cases check replay and stored steps; pooled reveal checks no symbolic rebuild.
The domain suite passed 21 tests; the combined domain/preview suite passed 32
before the final replay assertion. Ruff and mypy passed. Frontend preview/plot
tests passed 7, TypeScript passed, and the isolated build reported Vite's existing
large-chunk warning. At 390px both expanded rules and six steps had no visible
formula/page overflow or KaTeX errors; at 1280px both marked points were filled.
These are self-reviews, not independent expert approval. Physical devices, screen
readers, production database flows and all other families remain unverified.
Preview assets: `%TEMP%\mathloop-analysis-local-20261116\dist-quartic`; refresh
after restart. No push, Actions or deployment. Next: check ownership and continue
the next domain family, then the requested three levels and other visual gaps.

## Root over a positive quadratic — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6934152041.
The existing `elementary-domain-root-rational-v1` reveal now separately checks
the denominator, the radicand condition, sign reversal and the final closed ray.
For `sqrt(a-x)/(x²+b)`, `b>0` and `x²>=0` make the denominator strictly positive;
the square root requires `x<=a`, including `a`. Expandable rules and the bounded
number-line renderer explain the reasoning and show the included endpoint. This
reuses the existing engine and preserves frozen codes, checker, stored steps and
archive; simply retaining the old combined step or building another renderer
would leave the teaching gap or duplicate infrastructure. The local preview adds
Root over a quadratic at its current level 2.

Exact checks cover all 16 `a,b` pairs, displayed conditions, ray direction and
included endpoint, and correct/incorrect interval answers. Three seed-derived
cases check replay and stored steps; pooled reveal checks no symbolic rebuild.
The combined domain/preview suites passed 36 tests before the final pooled case;
the domain suite then passed 24. Ruff, format and mypy passed; frontend plot and
preview tests passed 7 and TypeScript passed. The local build reported Vite's
large-chunk warning. In the actual 390px preview, a long sign-reversal rule was
split into lines after review; the corrected expanded rules fit without page or
formula overflow. The browser rejected `(-inf,4)` and accepted `(-inf,4]`;
the 1280px view showed the closed endpoint and ray. The FastAPI test client
emitted a deprecation warning. These are self-reviews, not independent expert
approval. Physical devices, screen readers, authenticated database flows and
other families remain unverified. Assets:
`%TEMP%\mathloop-analysis-local-20261116\dist-root-rational`. Refresh after
restart. No push, Actions or deployment. Next: reread ownership and continue
one domain family at a time, followed by meaningful levels and visual gaps.

## Rational domain with two exclusions — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6935374352.
The existing `elementary-domain-rational-v1` reveal now explains the nonzero
denominator, the zero of each factor and both exclusions separately. The visual
shows three allowed intervals and two open points. For `cx/((x-a)(x+b))`,
division is defined exactly when neither factor is zero, hence the domain is
`R\{-b,a}`. Reusing the bounded reveal and plot preserves the frozen generator,
checker, codes, stored steps and archive. Keeping the old combined explanation
or creating a separate renderer would leave the gap or duplicate infrastructure.
The isolated preview adds Rational function domain at its actual level 1.

Exact checks cover all 16 `a,b` pairs, both exclusions, three regions and
correct/incorrect answers; three seeds check replay and stored steps. Pooled
reveal checks no symbolic rebuild. The combined domain/preview suites passed 40
tests before the final pooled case; the domain suite then passed 27. Ruff, format
and mypy passed; frontend preview/plot tests passed 7, TypeScript passed and the
local build reported Vite's large-chunk warning. On the actual 390px preview,
two long equations were split after review; the corrected steps fit with no
visible formula/page overflow or KaTeX errors. Three hatched regions and two
open points appeared; at 1280px the browser rejected an answer missing one
exclusion and accepted both exclusions. The FastAPI test client emitted a
deprecation warning. These are self-reviews, not independent expert approval.
Physical devices, screen readers, authenticated database flows and other
families remain unverified. Assets: `%TEMP%\mathloop-analysis-local-20261116\dist-rational`.
Refresh after restart. No push, Actions or deployment. Next: reread ownership
and continue one domain family at a time, then meaningful levels and visual gaps.

## Affine arcsine domain — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6936192681.
The existing `elementary-domain-arcsin-affine-v1` reveal now explains the
arcsine input restriction, adding `b`, division by positive `a` and the closed
domain. For `arcsin(ax-b)`, the condition `-1 <= ax-b <= 1` gives
`[(b-1)/a,(b+1)/a]`; both endpoints are included. Expandable rules explain the
arcsine range and positive division. Rational endpoints are calculated exactly
with fractions and labelled exactly on the number line; float coordinates are
used only for rendering. The existing bounded reveal/plot are reused rather
than changing the frozen generator or creating another renderer. The local
preview adds Arcsine of a linear expression at its existing level 1.

All 16 parameter pairs were checked against the generator's exact domain,
including exact endpoint labels and accepted closed/rejected open intervals.
Three seeds check replay/stored steps, and pooled reveal checks no symbolic
rebuild. Combined domain/preview tests passed 45; Ruff and mypy passed. The
preview/plot frontend tests passed 7, TypeScript passed and the local build
reported Vite's large-chunk warning. At 390px expanded rules and four steps fit
without observed overflow or KaTeX errors. A fractional example showed exact
labels 3/4 and 5/4; the browser rejected `(3/4,5/4)` and accepted `[3/4,5/4]`.
The 1280px view had no page overflow. The FastAPI test client emitted a
deprecation warning. These are self-reviews, not independent expert approval.
Physical devices, screen readers, authenticated database flows and other
families remain unverified. Assets:
`%TEMP%\mathloop-analysis-local-20261116\dist-arcsin-domain`. Refresh after
restart. No push, Actions or deployment. Next: reread ownership and continue
one domain family at a time, then meaningful levels and visual gaps.

## Arctangent of a rational expression — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6937082918.
The existing `elementary-domain-arctan-rational-v1` reveal now explains that
arctangent accepts every real input, while the inner fraction requires `x-a != 0`.
Thus `arctan(b/(x-a))` has domain `R\{a}`. The number line shows two unbounded
regions and one open point; the domain and division rules expand. The bounded
reveal and plot are reused rather than replacing the frozen generator or making
a separate renderer; checking, codes, stored steps and archive stay unchanged.
The local preview adds Arctangent of a fraction at existing level 2.

Exact checks covered all 16 `a,b` pairs, the excluded point, two rays and
correct/wrong answers; three seeds checked replay/stored steps and pooled reveal
checked no symbolic rebuild. Combined domain/preview tests passed 48 before the
final pooled case; the domain suite then passed 33. Ruff and mypy passed;
frontend preview/plot tests passed 7, TypeScript passed and the local build
reported Vite's large-chunk warning. At 390px both expanded rules fit without
visible overflow or KaTeX errors; no graph was exposed before reveal. The browser
rejected `R` and accepted `R\{3}`; the 1280px page had no overflow. FastAPI's
test client emitted a deprecation warning. These are self-reviews, not
independent expert approval. Physical devices, screen readers, authenticated
database flows and other families remain unverified. Assets:
`%TEMP%\mathloop-analysis-local-20261116\dist-arctan-domain`. Refresh after
restart. No push, Actions or deployment. Next: reread ownership and continue
one domain family at a time, then meaningful levels and visual gaps.

## Arccosine of a squared expression — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6937686527.
The existing `elementary-domain-arccos-square-v1` reveal now explains the
arccosine input restriction and why the lower bound is automatic. With
q=(variant+1)/8, solving (x-a)^2 <= 1-q gives the closed interval
[a-sqrt(1-q), a+sqrt(1-q)]. The two closed points and hatched interval use the
existing plot; L and R avoid clipped mobile labels, with exact values in the
plot description and solution. The six exact radicals are a bounded table;
floating-point values are used only for plot coordinates. This avoids a SymPy
rebuild during reveal. Keeping the old combined step or a parallel plot would
leave the teaching gap or duplicate infrastructure. Generator, answer checker,
codes, stored steps and archive are unchanged. The local preview adds Arccosine
of a square at its existing level 2; three meaningful levels remain outstanding.

SymPy inequality solving independently checked all 24 a/variant cases against
the existing exact generator domains; tests cover both closed points, replay,
pooled reveal without symbolic rebuild, privacy, and a closed radical answer
accepted versus its open counterpart rejected. Combined domain/preview suites
passed 54 tests; Ruff and mypy passed, frontend tests passed 7 and TypeScript
passed. Local build passed with Vite large-chunk warning. Browser checks at
390px and 1280px showed no page overflow or KaTeX errors, and no solution graph
before reveal. Initial long point labels were clipped in the mobile diagram;
they were replaced by L/R and full exact values in the description, then checked
again. The FastAPI test client emitted a deprecation warning. These are self
reviews, not independent expert approval. Physical devices, screen readers,
authenticated database flows, and other families remain unverified. Assets:
`%TEMP%\mathloop-analysis-local-20261116\dist-arccos-domain`; preview launcher
PID 30564, refresh after restart. No push, Actions or deployment. Next: reread
ownership and continue one domain family at a time, then meaningful levels and
visual gaps.

## Arcsine of a squared expression — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6937940411.
The existing `elementary-domain-arcsin-square-v1` reveal now explains
-1 <= x^2-a <= 1, then a-1 <= x^2 <= a+1, the absolute-value bounds, and both
branches. All endpoints are included. For a=1, the two intervals meet at zero
and are drawn as one closed interval; otherwise there are two closed hatched
intervals with distinct controls. Short A/B/C/D labels avoid clipping, and the
exact endpoints are in the description and solution. A bounded table provides
exact radicals without a symbolic rebuild; floats are used only for plotting.
The existing reveal and renderer are reused rather than retaining the terse old
step or adding a parallel renderer. Generator, checker, codes, stored steps and
archive are unchanged. Local preview adds Arcsine of a square at current level 3;
three meaningful levels remain outstanding.

SymPy independently solved the two inequalities for all four a values and
matched the generator domain; tests cover the joined and separated plots,
closed endpoints, correct and incorrect radical intervals, replay, private
reveal and pooled reveal without symbolic rebuild. Combined domain/preview
suites passed 58 tests; after the final zero-format correction the focused two
cases passed again. Ruff, mypy, TypeScript and 7 frontend tests passed. The local
build passed with Vite's large-chunk warning. Browser review at 390px showed
both joined and split cases with no page overflow or KaTeX errors, and the
1280px view had no page overflow. The graph was hidden before reveal. Review
found duplicate plot control labels and a displayed -0; both were corrected.
FastAPI emitted a test-client deprecation warning. These are self-reviews, not
independent expert approval. Physical devices, screen readers, authenticated
database flows and other families remain unverified. Assets:
`%TEMP%\mathloop-analysis-local-20261116\dist-arcsin-square`; preview launcher
PID 33744. No push, Actions or deployment. Next: reread ownership and continue
one family at a time, then meaningful levels and visual gaps.

## Remaining elementary domain families — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6938116604.
Added detailed reveals and direct local preview selection for
`elementary-domain-arccot-affine-v1` and `elementary-domain-quadratic-rational-v1`.
The real arccotangent accepts every real argument, and an affine expression is
real for every real x; the visual shows both unbounded rays with no hole. The
rational family excludes the zero of its original denominator, including when
a common factor cancels. Reused the existing plot and bounded reveal rather than
altering the generator or introducing a new engine. Frozen codes, generator,
checker, saved steps and archive remain unchanged.

All 96 combinations of a, b and variant were checked against each existing
exact generator domain, and correct exclusion answers were accepted while R was
rejected for the rational family. Replay, pooled reveal without symbolic rebuild
and private preview were tested. Combined domain/preview suites passed 63; Ruff,
mypy, TypeScript and 7 frontend tests passed; local build reported the Vite
large-chunk warning. Browser checks covered arccotangent and rational examples
with and without cancellation at 390px, plus 1280px, with no observed page or
formula overflow or KaTeX errors. FastAPI emitted a test-client deprecation
warning. These are self-reviews, not independent expert approval. Physical
devices, screen readers, production database flows, and other families remain
unverified. Preview assets: `%TEMP%\mathloop-analysis-local-20261116\dist-domains-complete`,
launcher PID 9176. No push, Actions or deployment.

All 12 existing elementary `domain-*` families now have individually selectable
local-preview reveals, but this does not establish the full target domain
curriculum or three meaningful levels per type. Next: inspect the matrix and
claim the needed generator and level work before changing generator contracts.

## Domain practice levels and variety — 2026-11-17

Claims: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6938182112
and https://github.com/whatvlad/mathloop/issues/314#issuecomment-6938247580.
The isolated preview now has a Domain practice choice with Basic, Middle and
Advanced. Basic samples a root over a positive quadratic or a rational function
with one denominator restriction; Middle samples intersecting root conditions
or the signs of a logarithmic fraction; Advanced samples arcsine or arccosine
composed with a square, including joined or separated intervals. These are
existing registered versions with the checked detailed reveals; no existing code,
answer, generator or production API was changed. This is preferable to assigning
three labels to variants with the same reasoning, and avoids creating a parallel
engine. It does not provide three variants for each specific named subfamily,
parameter classification or piecewise domain, nor production navigation.
Individual families remain directly selectable at their actual legacy level.

All six pool entries were selected deterministically in tests; each preserved
private reveal and produced the existing number-line solution. Tests also reject
wrong topic/level combinations. Domain and preview suites passed 64 tests; the
focused pool test passed again after the final lint-only adjustment. Ruff,
format, mypy, TypeScript and 7 frontend tests passed. The isolated build passed
with Vite's large-chunk warning. In the 390px browser, all three levels generated
and revealed examples with three-point difficulty indicators, no observed page
overflow or KaTeX errors; changing level cleared the prior problem. The 1280px
view had no page overflow. Browser sampling observed both Middle and Advanced
families; deterministic tests cover both Basic families. FastAPI emitted a test
client deprecation warning. These are self-reviews, not independent expert
approval. Physical devices, screen readers, production database flows and the
remaining specific-family levels are unverified. Preview assets:
`%TEMP%\mathloop-analysis-local-20261116\dist-domain-levels2`, launcher PID 5948.
No push, Actions or deployment. Next: coordinate and implement meaningful levels
for individual domain subfamilies and missing parameter/piecewise cases without
altering existing codes; recheck ownership before expanding runtime scope.

## Piecewise square-root domain — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6938304668.
Added immutable `analysis-piecewise-domain-v1`, prefix ANPD, through the existing
trusted generator discovery, Task and RealSetAnswer contracts. The first branch
is sqrt(x-a) for x<0; the second is sqrt(b-x) for x>=0. For bounded a,b in
[-3,3], the branch domains are [a,0) when a<0 and [0,b] when b>=0; otherwise
that branch is empty. Their union can be empty, {0}, half-open or closed. The
reveal explains each radicand condition, each branch intersection and the union;
the number line shows empty, point, or interval honestly. A grey baseline in the
empty case is labelled Number line and never hatched. The direct local-preview
choice and Advanced domain pool use the same generator and authorized reveal.

Reusing existing contracts and display preserves existing generators and codes;
changing old seeded generators or adding a parallel engine was rejected. The
piecewise family is bounded and all 49 combinations were checked against 19
independent rational sample points each. Tests cover empty, singleton, open and
closed answers, plot geometry and replay for 12 seeds, pooled reveal without
symbolic rebuild, direct and mixed preview privacy, and registry discovery/code
compatibility. Three backend suites passed 69 tests; Ruff and mypy passed,
TypeScript and 7 frontend tests passed; Vite warned about existing large chunks.
Browser checks at 390px observed an interval, empty set and singleton with no
page/formula overflow or KaTeX errors; 1280px had no page overflow. FastAPI's
test client emitted a deprecation warning. These are self-reviews, not
independent expert approval. Physical devices, screen readers, production
history/database flows and all individual type/level combinations remain
unverified. The generator is available only in the local preview selector;
production navigation and remaining direct-family levels are not complete.
Assets: `%TEMP%\mathloop-analysis-local-20261116\dist-piecewise-domain`, launcher
PID 13156. No push, Actions or deployment. Next: continue missing meaningful
individual-family levels and parameter cases, rechecking ownership first.

## Logarithm of a fraction: three levels — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6938394599.
The specific Logarithm of a fraction preview now offers Basic, Middle, Advanced.
Basic log(1/(x-a)) requires a positive denominator. Middle retains the exact
existing log((x-a)/(x+b)) generator, with two sign regions. Advanced adds
sqrt(c-x), c=a+d>a, and intersects the log regions with x<=c, giving
(-infinity,-b) union (a,c]. The new closed endpoint directly addresses the
owner's request. Both new generators use distinct immutable versions and prefixes
ANLB/ANLA, existing registered Task/RealSet contracts and detailed reveal/plot;
the old generator and its permanent codes are untouched. Adding only numeric
variants or relabelling the old case would not change reasoning; replacing it
would damage replay. The other specific domain choices still need their own
three levels, so this does not complete the whole domain section.

All 64 a,b,d parameter triples were checked with independently solved SymPy
inequalities, accepted the half-closed answer and rejected both wrong endpoint
choices. Plot tests verify two excluded points, included c and ray direction;
replay for three seeds per new version, pooled reveal without symbolic rebuild,
three-level private selection and registry checks passed. Four backend suites
passed 74; Ruff, mypy, TypeScript and 7 frontend tests passed. The local build
passed with Vite large-chunk warning. At 390px, Basic and Advanced revealed with
no page/formula overflow or KaTeX errors; the intermediate level was generated
but its reveal was still loading when sampled and was covered by automated tests
and prior browser reviews. Advanced example (-inf,-1) U (4,5] was accepted by
the real local checker and the corresponding open-end version rejected. The
1280px view had no page overflow. FastAPI emitted a test-client deprecation
warning. These are self-reviews, not independent expert approval. Physical
devices, screen readers, production history/database and remaining type/levels
remain unverified. Assets: `%TEMP%\mathloop-analysis-local-20261116\dist-log-levels`,
launcher PID 27072. No push, Actions or deployment. Next: continue remaining
individual-family levels, coordination and recheck per owned batch.

## Square-root domain: three levels — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6938477557.
The Square-root domain preview choice now has Basic (one effective root
restriction with a positive denominator), Middle (the existing exponential of
a quadratic root) and Advanced (new sqrt((x-a)/(x+b))). The Advanced quotient
must be nonnegative and defined, giving (-infinity,-b) union [a,infinity): the
numerator zero is allowed and the denominator zero excluded. New immutable
`analysis-root-fraction-v1`, prefix ANRF, uses existing Task, RealSetAnswer,
registry and reveal/plot contracts. Existing generators, codes, replay and
production routing remain unchanged. Using only different numbers would not
change the method; replacing an existing version would risk history.

All 16 parameter pairs were checked against independently solved SymPy
inequalities. Tests cover both endpoint errors, exact answers and visual marks,
seed replay, pooled reveal without symbolic rebuilding, three private direct
selections and registry compatibility. Five backend suites passed 78 tests;
Ruff, mypy, TypeScript and 7 frontend tests passed; Vite reported its large
chunk warning. Browser review at 390px generated and revealed all three levels
with no observed page/formula overflow or KaTeX errors; the 1280px view had no
page overflow. The real checker rejected (-inf,-1) U (3,inf) and accepted the
same set with [3,inf). FastAPI emitted a test-client deprecation warning. These
are self-reviews, not independent expert approval. Physical devices, screen
readers, production history/database and remaining type/levels are unverified.
Assets: `%TEMP%\mathloop-analysis-local-20261116\dist-root-levels`, launcher
PID 25068. No push, Actions or deployment. Next: continue meaningful levels for
remaining named domain families after fresh ownership checks.

## Root in denominator: three levels — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6938539048.
Root in denominator now offers Basic 1/sqrt(x-a), Middle the existing root
quotient, and Advanced 1/sqrt((x-a)/(x+b)). The radicand of a denominator
square root must be strictly positive: Advanced excludes both -b and a and gives
(-infinity,-b) union (a,infinity). The two new immutable registered versions use
prefixes ANDRB and ANDRA and the existing Task, RealSetAnswer, replay, reveal and
plot contracts; old versions and permanent codes remain unchanged. Merely
changing parameters would not create these distinct methods, while replacing an
old version would risk history.

All 16 parameter pairs were checked against independently solved SymPy
inequalities; tests cover endpoint exclusions, answer checking, replay for three
seeds per version, pooled reveal without symbolic rebuild and private level
selection. Six backend suites passed 83; Ruff, mypy, TypeScript and 7 frontend
tests passed; Vite warned about large chunks. Browser review at 390px generated
and revealed all three levels without observed page/formula overflow or KaTeX
errors; 1280px had no page overflow. FastAPI emitted a test-client deprecation
warning. These are self-reviews, not independent expert approval. Physical
devices, screen readers, production history/database flows and other type/levels
remain unverified. Assets: `%TEMP%\mathloop-analysis-local-20261116\dist-denroot-levels`,
launcher PID 24212. No push, Actions or deployment. Next: continue remaining
named domain types after fresh ownership checks.

## Rational function domain: three levels — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6938596137.
The Rational function domain preview choice now has Basic with one original
denominator zero, Middle with two, and Advanced with three distinct zeros and
a cancelling factor. New immutable `analysis-rational-three-v1`, prefix ANRT,
uses x(x-a)/((x-a)(x+b)(x-c)), c=a+d>a. The domain excludes -b, a and c,
including a after cancellation. Existing Task, RealSetAnswer, registry and
reveal/plot contracts are reused; old versions/codes are unchanged. Changing
numbers alone would not add the cancellation reasoning, and replacing an old
version would risk history.

All 64 parameter triples were independently checked with SymPy denominator
roots and rational cancellation; tests cover all three excluded points, four
regions, missing-exclusion answers, replay for three seeds, pooled reveal and
private selection. Seven backend suites passed 87; Ruff, mypy, TypeScript and
7 frontend tests passed. A test initially compared structurally different but
equivalent SymPy forms and was corrected to compare their simplified difference.
Vite warned about large chunks. Browser review at 390px covered all three levels
with no observed page/formula overflow or KaTeX errors; desktop had no page
overflow. The actual checker rejected R excluding only -1 and 6 and accepted R
excluding -1, 4 and 6. FastAPI emitted a test-client deprecation warning. These
are self-reviews, not independent expert approval. Physical devices, screen
readers, production history/database and remaining type/levels are unverified.
Assets: `%TEMP%\mathloop-analysis-local-20261116\dist-rational-levels`, launcher
PID 18792. No push, Actions or deployment. Next: continue remaining named domain
families after fresh ownership checks.

## Arctangent of a fraction: three levels — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6938677498.
The Arctangent of a fraction preview choice now offers Basic using the existing
rational input, Middle using sqrt(b-x)/(x-a), and Advanced using
sqrt((x-a)/(x+b)). Arctangent accepts every real input, but its inner expression
must be defined. Middle intersects x<=b with x!=a; the relative positions of a
and b give a hole, an open endpoint, or no effective denominator exclusion.
Advanced requires the inner fraction nonnegative and defined. Two new immutable
registered versions use prefixes ANATM and ANATA and existing Task, RealSet,
reveal, plotting and replay contracts. Existing codes remain unchanged. Changing
numbers alone would not add these methods; modifying old versions would risk
history.

All 16 a,b pairs were checked against independently solved SymPy inequalities
and exact set operations. Tests cover all three Middle positions and open/closed
visual points, Advanced endpoint answers, replay, pooled reveal without symbolic
rebuild and private level selection. Eight backend suites passed 92 tests; after
the final type-only edit four focused arctangent tests passed again. Ruff, mypy,
TypeScript and 7 frontend tests passed. Browser review at 390px generated and
revealed all three levels without page/formula overflow or KaTeX errors; desktop
had no page overflow. Vite warned about large chunks, and FastAPI emitted a
test-client deprecation warning. These are self-reviews, not independent expert
approval. Physical devices, screen readers, production history/database and
remaining type/levels are unverified. Assets:
`%TEMP%\mathloop-analysis-local-20261116\dist-arctan-levels`, launcher PID 21104.
No push, Actions or deployment. Next: continue remaining named domain families
after fresh ownership checks.

## Piecewise domain: three levels — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6938750078.
Domain of a piecewise function now offers Basic with a square-root branch and a
polynomial branch, Middle with the polynomial replaced by a fraction with one
excluded input, and Advanced using the existing two-root family. The first two
require finding each branch domain and taking their union; Middle also keeps the
denominator hole. Two new immutable versions use ANPDB/ANPDM and the existing
Task, RealSetAnswer, registry, reveal and number-line contracts. The Advanced
version and all old codes remain unchanged. Repeated numbers alone would not
introduce the branch restriction and exclusion methods; replacing old versions
would risk history.

All 28 bounded parameter pairs per new level were checked independently at 20
rational sample points each. Tests check endpoints and hole, exact answers,
replay for three seeds per version, pooled reveal without symbolic rebuild and
private level selection. Four related backend suites passed 87; after a copy-only
fix the two new-family tests passed again. Ruff, format, mypy, TypeScript and 7
frontend tests passed. Browser review at 390px generated and revealed all three
levels with no observed page/formula overflow or KaTeX errors; desktop had no
page overflow. Vite warned about large chunks and FastAPI emitted a test-client
deprecation warning. These are self-reviews, not independent expert approval.
Physical devices, screen readers, production history/database and remaining
type/levels are unverified. Assets:
`%TEMP%\mathloop-analysis-local-20261116\dist-piecewise-levels`, launcher PID 10024.
No push, Actions or deployment. Next: continue remaining named domain families
after fresh ownership checks.

## Root over a quadratic: three levels — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6938832814.
Root over a quadratic now has Basic with the existing always-positive quadratic
denominator, Middle sqrt(a-x)/(x^2-b^2), and Advanced
sqrt((x-a)/(x+b))/(x^2-b^2). Both new cases intersect the root restriction with
the two quadratic denominator exclusions, whose placement relative to the root
boundary changes the answer. Two immutable versions use ANRQM/ANRQA through the
existing Task, RealSet, reveal, plot and replay contracts. Earlier versions and
codes are unchanged. Numerical scaling alone would not create the distinct
reasoning, and replacing an old version would risk history.

All 16 a,b pairs per new level were checked against SymPy set/inequality
operations and 25 independent half-integer sample points each. Six explicit
relative-position cases were accepted by the checker; tests cover graph endpoint
marks, replay, pooled reveal and private level selection. Three related backend
suites passed 88 tests; after revising displayed answers to interval unions the
three focused tests passed again. Ruff, format, mypy, TypeScript and 7 frontend
tests passed. Mobile browser review caught that a mathematically valid final
set-difference expression might not match the input format; it was replaced
with explicit unions and reviewed again. At 390px the selected examples had no
observed page/formula overflow or KaTeX errors; desktop had no page overflow.
Vite warned about large chunks, and FastAPI emitted a test-client deprecation
warning. These are self-reviews, not independent expert approval. Physical
devices, screen readers, production history/database and remaining type/levels
remain unverified. Assets:
`%TEMP%\mathloop-analysis-local-20261116\dist-rootquad-levels`, launcher PID 11280.
No push, Actions or deployment. Next: continue remaining named domain families
after fresh ownership checks.

## Arcsine of a linear expression: three levels — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6938937471.
Arcsine of a linear expression now offers Basic with the existing positive-slope
version, Middle with b-a*x and the reversed inequality, and Advanced with
arcsin(a*x-b)+sqrt(c-x), which intersects the arcsine interval with x<=c. The
intersection may be empty, a singleton or a closed interval. Two immutable
versions use ANASM/ANASA and existing Task, RealSet, registry, reveal and plot
contracts; old versions and codes remain unchanged. Changing only numeric values
would not teach inequality reversal or intersection; replacing an old version
would risk replay.

All 80 a,b,c combinations were checked against independent SymPy inequalities
and exact rational set intersections. Tests cover empty, singleton and interval
visuals, exact endpoint answers, replay, pooled reveal and private level
selection. Three related backend suites passed 90; after separating one teaching
step, the two focused tests passed again. Ruff, mypy, TypeScript and 7 frontend
tests passed. Browser review at 390px generated and revealed all three levels,
including empty and singleton cases, without observed page/formula overflow or
KaTeX errors; desktop had no page overflow. Expanded rules were inspected. Vite
warned about large chunks and FastAPI emitted a test-client deprecation warning.
These are self-reviews, not independent expert approval. Physical devices,
screen readers, production history/database and other type/levels remain
unverified. Assets: `%TEMP%\mathloop-analysis-local-20261116\dist-arcsin-affine-levels`,
launcher PID 8736. No push, Actions or deployment. Next: continue remaining named
domain families after fresh ownership checks.

## Fourth-power root domain: three levels — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6939044601.
Fourth-power root domain now offers Basic with the existing unshifted root,
Middle with sqrt(a^4-(x-b)^4), and Advanced with sqrt((a^4-x^4)/(x-b)). The
Advanced explanation analyses numerator and denominator signs and handles
b<a, b=a and b>a; numerator zeros are included when the denominator is nonzero.
Two immutable versions use ANQRM/ANQRA and the existing Task, RealSet, registry,
reveal and number-line contracts. Earlier versions/codes remain unchanged.
The translation and quotient sign analysis add transformations and cases beyond
numeric scaling; replacing an old version would risk history.

All 16 parameter pairs per new level were checked against independently solved
SymPy inequalities and 25 half-integer sample points. Tests cover all ordering
cases, exact answers and plot endpoints, replay for three seeds, pooled reveal
and private level selection. Three related backend suites passed 93; Ruff, mypy,
TypeScript and 7 frontend tests passed. Browser review at 390px generated and
revealed all three levels with expanded rules and no page/formula overflow or
KaTeX errors; desktop had no page overflow. Vite warned about large chunks and
FastAPI emitted a test-client deprecation warning. These are self-reviews, not
independent expert approval. Physical devices, screen readers, production
history/database and remaining type/levels are unverified. Assets:
`%TEMP%\mathloop-analysis-local-20261116\dist-quartic-levels`, launcher PID 11484.
No push, Actions or deployment. Next: continue remaining named domain families
after fresh ownership checks.

## Arccotangent domain: three levels — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6939139739.
The former affine-only preview choice is now Arccotangent domain with Basic
(existing affine input), Middle (a fraction with a denominator exclusion), and
Advanced (a square root of a fraction). Arccotangent accepts every real input,
but its inner expression must be real and defined. Two immutable registered
versions use ANACM/ANACA and existing Task, RealSet, reveal, plot and replay
contracts; earlier versions and codes remain unchanged. Broadening the label
keeps Basic selectable while permitting meaningful structural levels. Parameter
scaling alone would not add the required methods.

All 16 parameter pairs were checked against independently solved SymPy
inequalities and exact exclusions. Tests cover included/excluded answers, replay,
pooled reveal and private level selection. Three related backend suites passed
96; the first combined run hit the local-preview rate limit because tests shared
a request window. A test-only fixture now clears the window between tests; the
running service limit is unchanged. Ruff, format, mypy, TypeScript and 7 frontend
tests passed. Browser review at 390px generated and revealed all three levels
without observed page/formula overflow or KaTeX errors; desktop had no page
overflow. Vite warned about large chunks and FastAPI emitted a test-client
deprecation warning. These are self-reviews, not independent expert approval.
Physical devices, screen readers, production history/database and remaining
type/levels are unverified. Assets:
`%TEMP%\mathloop-analysis-local-20261116\dist-arccot-levels`, launcher PID 9300.
No push, Actions or deployment. Next: continue remaining named domain families
after fresh ownership checks.

## Fraction with possible cancellation: three levels — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6939226983.
The Fraction with a possible cancellation choice now offers Basic with one
original denominator zero, Middle with two original denominator zeros and a
cancelled factor, and Advanced with three zeros and a cancelled factor. The new
immutable `analysis-cancel-domain-middle-v1`, prefix ANCAM, reuses existing Task,
RealSet, registry, reveal and number-line contracts; the Basic/Advanced existing
versions and all earlier codes remain unchanged. The progressively factored
forms add exclusions and cancellation rather than merely changing numbers.

All 16 a,b pairs were checked using independent SymPy denominator roots and
cancellation. Tests cover missing exclusions, exact answers, replay for three
seeds, pooled reveal without symbolic rebuilding and private level selection.
Three related backend suites passed 98; Ruff, mypy, TypeScript and 7 frontend
tests passed. Browser review at 390px generated and revealed all three levels
without observed page/formula overflow or KaTeX errors; desktop had no page
overflow. Vite warned about large chunks and FastAPI emitted a test-client
deprecation warning. These are self-reviews, not independent expert approval.
Physical devices, screen readers, production history/database and remaining
type/levels are unverified. Assets:
`%TEMP%\mathloop-analysis-local-20261116\dist-cancel-levels`, launcher PID 33736.
No push, Actions or deployment. Next: continue arcsine/arccosine square domain
levels after fresh ownership checks.

## Inverse square domain levels and local section review — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6939285025.
Resumption: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6955011509.
Both Arcsine of a square and Arccosine of a square now offer Basic, Middle and
Advanced in the isolated preview. Basic bounds the square of a shifted input;
Middle retains each old frozen generator; Advanced intersects the old input
domain with an additional square-root condition. The arcsine case retains the
nonpositive branch, while arccosine retains the interval up to the shift. Four
new immutable registered versions use ANISB/ANISA/ANICB/ANICA. The existing
Task, RealSet, registry, reveal and number-line contracts are reused and old
codes remain unchanged. Changing numeric values alone would not introduce the
extra intersection; replacing old generators would risk history.

All 24 a/variant combinations for each inverse function were checked against
SymPy inequalities or exact set intersections; tests cover radical endpoint
answers and plot positions, replay, pooled reveal without symbolic rebuilding,
and all six private level selections. Three related backend suites passed 104.
After the last UI simplification, the wider 15-suite domain run passed 130 tests;
a further integration test verified all 14 visible domain choices at all three
levels, including generation, private fields and revealed visual (42 cases).
The isolated engine-code suite passed 9 tests. A separate much broader code-opening
suite was intentionally interrupted at 19 percent and is not claimed as passing.
Ruff, format, mypy, TypeScript and 7 frontend tests passed. Browser review at
390px generated and revealed both families at all levels with expanded rules,
no observed page/formula overflow or KaTeX errors, and no graph before reveal;
desktop had no page overflow. The real checker rejected the open endpoint and
accepted [1-sqrt(1/2),1]. Vite warned about large chunks; FastAPI emitted a
TestClient deprecation warning. These are self-reviews, not independent expert
approval. Physical devices, screen readers, full production history/database,
parameter-classification types and signed-in production navigation remain
unverified or incomplete. The preview is an isolated, account-free local tool,
not production delivery. All 14 shown domain choices have three selectable
levels in this preview; this is not a claim of all 112 target exercise types.
Assets: `%TEMP%\mathloop-analysis-local-20261116\dist-domain-review`, launcher
PID 8944. Tailscale port 8085 returned HTTP 200. No push, Actions or deployment.
Next: preserve and review the consolidated diff; coordinate the still-owned
signed-in sidebar, production catalogue/API and any missing parameter cases
before expanding into those shared areas.

## Logarithm values — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6956168443.
The existing four logarithm-value families now have short, parameter-derived
reveal steps with expandable rules and a labelled logarithm graph. Basic selects
product/quotient laws, Middle selects change-of-base or rational exponents, and
Advanced selects a ratio of logarithm differences. Each method follows the given
expression and uses the inverse relation log_B(B^r)=r; the graph shows the given
base and its point (B,1). The existing engine, answer checker, renderer and plot
are reused. Existing generator versions, codes, historical steps and the answer
privacy boundary are unchanged; only the authorized reveal supplies the new
explanation. Retaining the old three generic lines would omit transformations;
a separate generator platform would duplicate existing contracts.

The four families were independently compared with exact SymPy logarithm
calculations across all 64 a,b,c combinations and both relevant parity cases;
answers and graph base points were checked. Tests cover replay for three seeds,
private direct selection at all levels and pooled reveal without symbolic
rebuilding. Four focused tests passed; Ruff, format, mypy, TypeScript and 7
frontend tests passed. At 390px all three levels and expanded rules were checked,
with no observed page/formula overflow or KaTeX errors and no graph before
reveal; the graph screenshot showed visible axes, curve and labelled point.
Desktop had no page overflow. Vite warned about large chunks; FastAPI emitted a
TestClient deprecation warning. These are self-reviews, not independent expert
approval. Physical devices, screen readers, authenticated history/database,
logarithmic equations and inequalities remain unverified or incomplete. The
account-free local preview uses `%TEMP%\mathloop-analysis-local-20261116\dist-log-values`,
launcher PID 5824. No push, Actions or deployment. Next: check ownership and
claim logarithmic equations as a separate batch; then inequalities and a final
cross-section review.

## Logarithmic equations — 2026-11-17

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6956319566.
Basic keeps the existing power equation, Middle the difference of two logs,
and Advanced the quadratic-input equation. Each now has short reveal-time
steps, expandable rules, original-domain checks and a solution number line.
For the Advanced equation, exact integer comparisons decide which quadratic
candidates satisfy x>a; the transformed equality then proves the other original
logarithm input positive. Negative discriminants show an empty solution set.
Frozen generators, codes, answer checker, history and private reveal remain
unchanged. Reusing the engine and existing plots preserves those contracts;
retaining generic three-line steps would omit candidate/domain reasoning.

All 384 parameter combinations were checked for Basic and Middle against exact
power/fraction algebra; all 64 quadratic parameter triples were compared with
exact SymPy roots, including negative discriminants and rejected candidates.
Tests cover replay, private selection and pooled reveal without symbolic rebuild.
Nine focused logarithm tests passed, as did Ruff, mypy, TypeScript and 7
frontend tests. Browser review at 390px covered all levels with expanded rules,
no observed page/formula overflow or KaTeX errors and no solution graph before
reveal; desktop had no page overflow. The real checker rejected a singleton and
accepted the empty set for a no-root example. Vite warned about large chunks;
FastAPI emitted a TestClient deprecation warning. These are self-reviews, not
independent expert approval. Physical devices, screen readers, authenticated
history/database and logarithmic inequalities remain unverified or incomplete.
Preview assets: `%TEMP%\mathloop-analysis-local-20261116\dist-log-equations`,
launcher PID 17616. No push, Actions or deployment. Next: claim and implement
logarithmic inequalities, then perform a section-wide review.

## Logarithmic inequalities and section review — 2026-11-17

Claims: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6956466173
and https://github.com/whatvlad/mathloop/issues/314#issuecomment-6956623597.
The existing three logarithmic-inequality families now have concise reveal-time
steps, expandable rules, original-domain checks and hatched solution number
lines. Basic distinguishes increasing and decreasing bases; Middle handles
positive, zero and negative linear coefficients; Advanced rewrites a reciprocal
base and intersects the resulting bound with the original domain. Empty sets and
strict open endpoints are shown accurately. Three directly selectable levels use
the existing frozen versions, RealSetAnswer, codes, replay and private reveal.
Reusing these contracts preserves history; keeping generic old steps would omit
essential domain and inequality-reversal reasoning.

All 384 bounded parameter combinations per family were checked at 25 rational
sample points using independent exact sign comparisons. Tests also compare graph
endpoints and ray direction against the generator's exact sets, check empty sets
and endpoint errors, replay, private selection and pooled reveal without symbolic
rebuilding. A review found repeated axis labels on an interval of width below
0.01; a focused test failed first, then the existing number-line renderer gained
adaptive tick precision and the test passed. The corrected 390px browser example
showed distinct ticks 2, 2.0005, 2.001, a hatched region and two open points;
the real checker rejected [2,2499/1249) and accepted (2,2499/1249).

The final five-suite backend run covering all logarithm reveals, domain-reveal
regression and the local preview passed 117 tests. The quadratic candidate test
was rerun after adding explicit coverage of zero discriminant and two-solution
cases; it passed. Ruff, format, mypy, TypeScript and 8 frontend tests passed.
Browser checks at 390px covered each logarithm type and level, expanded rules,
empty and nonempty solutions, no observed page/formula overflow or KaTeX errors,
and no solution graph before reveal; desktop had no page overflow. Vite warned
about large chunks; FastAPI emitted a TestClient deprecation warning. These are
self-reviews, not independent expert approval. Physical devices, screen readers,
full production history/database and signed-in production navigation remain
unverified or incomplete. The account-free local preview is not a production
release; exponential families and the broader 112-type curriculum remain outside
this logarithm batch. Assets:
`%TEMP%\mathloop-analysis-local-20261116\dist-log-final`, launcher PID 27424.
No push, Actions or deployment. Next: preserve and review the consolidated diff;
coordinate the other agent's signed-in sidebar and production catalogue/API
ownership before integrating the approved content into the authenticated flow.

## Exponential equations and inequalities — 2026-11-17

Claims: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6958314381,
https://github.com/whatvlad/mathloop/issues/314#issuecomment-6958401095 and
https://github.com/whatvlad/mathloop/issues/314#issuecomment-6958452490.
The owner requested the next topic. The isolated Analysis preview now selects
Exponential equations and Exponential inequalities directly, each with Basic,
Middle and Advanced. The seven existing immutable generator versions, permanent
codes, answer types and replay remain in use. Equation methods are equal bases,
logarithms for different bases, and positive exponential substitution. The
zero-coefficient mixed-base case gives no solution; repeated substitution roots
are shown once. Inequality methods are product laws, decreasing reciprocal base
with the original denominator restriction, and positive substitution (including
a reciprocal or rational expression). All steps are short and complete, with
expandable rules and labelled solution number lines. Inequality rays and intervals
use the existing hatched region and open-endpoint markers. These transformations
are reversible under the stated positivity/domain conditions.

Alternatives considered: leave the generic historical steps, create new generator
versions, or extend the existing reveal and selection path. Generic steps omit
teaching detail; new versions add history and compatibility cost without changing
the underlying exercise. The existing frozen versions with parameter-derived
reveal steps preserve their contracts and make method differences explicit. The
preview is still a local account-free interface, not the authenticated production
catalogue. The original expression is shown before reveal; solution marks appear
only after the student requests the solution.

Review found the real-set checker could return inconclusive for equivalent
logarithmic singleton and interval endpoints. The existing checker now compares
exact endpoints when necessary using SymPy simplification, retaining open/closed
endpoints and the existing result semantics. A full earlier test run detected a
regression for the Reals singleton type; the comparison now uses the interval's
start/end properties, and the full relevant suite passed after correction.
The actual bounded preview checker accepted an equivalent logarithmic boundary
and rejected the same interval with an included boundary. A separate sweep tested
192 logarithmic answer expressions across all 64 bounded parameter combinations
for mixed-base equations, substitution equations and product inequalities; all
were accepted. Symbolic generator sets and plotted points were compared for all
384 bounded equation parameter combinations per family; 64 combinations per
inequality family were compared against original expressions at 17 half-integer
sample positions, excluding poles and exact boundaries. Replay and pooled reveal
for all seven versions were checked without symbolic rebuilding in the reveal.
These checks corroborate the calculations but are not independent expert review.

The final seven-suite backend run passed 122 tests, including existing answer
checking and logarithmic regressions. Ruff and format checks passed; mypy found
no issues in five touched runtime files. TypeScript and 8 frontend tests passed.
In a 390px browser all six type/level combinations generated and revealed without
observed page overflow or KaTeX errors; a final mobile/desktop recheck confirmed
the solution graph is absent before reveal, appears afterward, and expandable
rules work. The Tailscale preview returned HTTP 200. Vite warned about large
chunks and TestClient about its HTTP client deprecation. Physical devices,
screen readers, full production database/history, authenticated navigation,
other real-set expression shapes and universal equivalence remain unverified.
The shared symbolic checker is protected by the existing bounded worker; no
claim is made that every mathematically equivalent expression is decided.

Assets: `%TEMP%\mathloop-analysis-local-20261116\dist-exponential`, launcher PID
17472. No push, GitHub Actions or deployment. Next: review and coordinate the
consolidated unpublished diff and signed-in integration; choose the next topic
only after checking the current queue and ownership. No topic outside this
batch is represented as complete by these results.

## Standalone function range — 2026-11-17

Claims: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6962500722
and https://github.com/whatvlad/mathloop/issues/314#issuecomment-6962627063.
The isolated preview now offers Range of a function at three directly selectable
levels. Basic finds the range of a shifted parabola on the real line; Middle
uses a restricted interval with an excluded extreme; Advanced joins two disjoint
piecewise branch ranges and checks an upper value attained at the included right
endpoint even though it is also approached at an excluded left endpoint. The
specified function and its graph are visible in the statement. Reveal steps
explain the vertex, endpoint attainment, continuity and union, with expandable
rules and a hatched y-number-line. The labelled branch curves and endpoints use
existing plot contracts and controls; open and filled points distinguish status.

The prior audit found inverse problems with an embedded range component, but no
standalone range objective. Reusing those inverse prompts would change the requested
answer contract. Three small immutable registered versions with unique codes and
the existing RealSetAnswer and reveal/UI contracts provide the direct objective
while preserving old generators and replay. For Middle, the squared distance from
the vertex is below the excluded larger endpoint distance; continuity supplies
the intermediate values. For Advanced, the first branch is increasing; the
second has its minimum at its included vertex and its maximum at the included
right endpoint. These methods use only first-year elementary function properties.
No broad claim is made that these three families cover all possible functions.

Tests compared exact sets for 21 shift/size structures at all three levels;
independent constructive substitution checked Middle and Advanced sample values,
excluded bounds and the included upper endpoint across all 84 shift/size/vertex
combinations. The checks do not use SymPy function_range as an endpoint oracle.
Replay and equivalent/counterexample answer checks cover all levels; the actual
bounded preview worker accepted a correct advanced union and rejected the same
answer with its final endpoint excluded. The five-suite backend regression run
passed 184 tests; the added real-worker test passed separately. Ruff, formatting,
mypy for four runtime files, TypeScript and nine frontend tests passed. These
calculations and tests corroborate the results; they are not independent expert
approval or a proof for every input accepted by the shared checker.

The first 390px inspection found overlapping graph labels and a number-line
explanation that said x values for a y axis. Short endpoint labels and a shared
axis-aware description fixed both; a failing frontend test preceded the latter
fix. Reinspection showed the given graph before reveal, the range only after
reveal, y-specific hatching, distinct interval controls and no observed overflow
or KaTeX errors at 390px and 1440px. Tailscale returned HTTP 200. Vite warned
about large chunks and FastAPI TestClient about an HTTP client deprecation.
Physical devices, screen readers, authenticated production navigation,
database/history integration, and the larger range curriculum remain unverified.

Preview assets: `%TEMP%\mathloop-analysis-local-20261116\dist-range-final`;
launcher PID 11356. Issue #314 remains In Progress. No push, Actions or deployment.
Next: review the consolidated unpublished changes and coordinate production
integration with current ownership; select further Topic 01 work only after
checking the queue and the owner's direction.

## Range families follow-up — 2026-11-18

The range topic now includes two additional selectable families, each with three
levels: absolute-value ranges and composed ranges. Existing shifted-quadratic and
piecewise versions and their permanent codes were retained. Absolute values use
whole-line, closed-interval and punctured-vertex domains; their minima distinguish
attainment from a limit. Composition levels track the output of |x| through a
shifted square or square root, including a restricted interval. Each prompt shows
the given graph; requested solutions show concise transformations, an expandable
absolute-value rule and the range on a hatched y-number-line.

Review fixed several issues found while iterating: a mistaken expected interval
in the new mathematical test; composition minimum formulas; missing import/type
annotations; duplicate reveal-function definitions; and frontend/backend family
selection wiring. The tests now compare exact range sets over 105 combinations
for each added family, plus the existing range coverage. Private preview tests
exercise all six new selections and confirm the solution visual only appears on
reveal. The real UI was inspected at 390 px for all six combinations: given graph
and revealed range present, no horizontal overflow or KaTeX errors observed.

The focused backend regression passed 187 tests. Ruff, formatting, mypy, the
frontend focused tests and TypeScript passed. Vite warns that existing bundles
exceed 500 kB; FastAPI TestClient warns about its HTTP client. These are internal
reviews and calculations, not independent expert approval. Physical devices,
screen readers, authenticated production navigation and database/history remain
unverified. Tailscale preview URL remains http://lp.taile4307f.ts.net:8085/practice.
No push, GitHub Actions or deployment. Next: continue the remaining requested
range type work in 01.03 (restricted quadratic/composition variants), after
checking ownership and updating the claim; then review the complete range topic.

## 2026-11-23 — Claude with Codex: range endpoint fix and logarithm-of-a-fraction levels

Owner direction: Claude continues #314 in this worktree together with Codex
(Codex reviewed read-only through a2a-link); no TASK CLAIM comment, push, CI or
deployment. Owner threshold for interval answers: at each level across 50 seeds,
at least 40% with a closed finite endpoint and 40% with an open finite endpoint.

Range fix: the Advanced absolute-value task `|x-h|+k` on `[h-n,h) U (h,h+n]`
attains `k+n` at both outer endpoints, so its range is `(k,k+n]`, not
`(k,k+n)`. Generator, reveal and test now agree; a preview checker test accepts
`(k,k+n]` and rejects `(k,k+n)` and `[k,k+n]`. The Middle reveal no longer cites
`f(h+n)`, which lies outside `[h-n,h+1]`.

Logarithm of a fraction (`domain-log-ratio`): the previous Basic gave only
`(a,inf)` and Middle only `(-inf,a) U (b,inf)`, so no seed produced a bounded
`(a,b)` or a closed endpoint. New frozen versions (old codes still replay):

- `analysis-log-fraction-basic-v2` (ANLB-2): one sign chart of a linear quotient
  in four forms (two bounded, two outside, including the reciprocal). A strict
  log condition cannot produce a closed endpoint, so Basic is open-only by design.
- `analysis-log-fraction-middle-v1` (ANLM-1): the log condition intersected with
  one square root; the root cuts a part (closed endpoint), coincides with the
  excluded log endpoint, or removes a whole part.
- `analysis-log-fraction-advanced-v2` (ANLA-2): composition per 01.02 L3:
  `sqrt(log(q))` needs `q >= 1` (closed midpoint or a whole ray), and `1/log(q)`
  removes the point where `q = 1` (none for outside forms).

Measured on seeds 0-49: Basic 0% closed / 100% open (46% unions); Middle and
Advanced 74% closed / 100% open. Tests compare every parameter combination with
SymPy's independent inequality solving, check the checker with exact and
one-endpoint-flipped answers, the reveal number-line paths, arrows and included
points, zero/pole and removal wording, and LaTeX command spacing.

Codex reviews (three rounds) found and Claude fixed: preview still on old
versions, Advanced repeating the Middle method, duplicate forms 2/3, a `p/q>0`
rule on a `>=0` step, a skipped sign analysis, a contradictory removal sentence
and `D_log` in plain text. Final round: all resolved. Browser checks at 375 px
over 50 generated problems (all levels) found no KaTeX errors; long
equivalences now break onto two lines and the inline statement formula no
longer shows a vertical scrollbar (`.pl-geometry-given` padding). Local checks:
123 focused backend tests, ruff, format, mypy (backend), frontend tsc and the
two affected Vitest files passed. Not checked: physical devices, screen
readers, signed-in navigation, database history and the database test suite.
Next: owner review in the preview; then the remaining 01.03 range work.

## 2026-11-23 — Claude: range topic (01.03) v2

Codex's read-only review of the nine v1 range versions found correct answer sets
but several display defects: unbounded y-number-line rays started below the
range and lacked the endpoint mark (absolute L1, composed L1-L2); the absolute
L2 prompt graph marked the wrong endpoints; reveals used undefined h, q, F and
showed `(x-0)`, `|x-0|`, `+(-3)`, `sqrt(4)`. Each type/level also had a single
shape (for example Basic was always a parabola with `[k,inf)`).

Instead of patching v1, the preview now serves v2 versions (v1 stays registered
only for replay of unpublished local codes; remove v1 before any merge if no
code was ever issued outside this branch):

- `analysis-function-range-1-v2`: shifted parabola up/down, square root,
  exponential (open end, horizontal asymptote) and reciprocal (`R\{k}`).
- `analysis-function-range-3-v2`: two branches whose images leave a gap, touch
  (one branch supplies the value the other misses) or overlap; the first branch
  increases or decreases.
- `analysis_range_compose.py`: one engine `f = F(u)`, `u = |x-h|` or `(x-h)^2`,
  monotone `F` (u+k, k-u, sqrt(u+c^2)+k, log(u+1)+k, 1/(u+c)+k, e^(-u)+k,
  k-sqrt(u+c^2), k-1/(u+c)) on R, one interval (vertex inside, half-open,
  vertex outside) or two pieces (punctured, separated, mixed). It serves
  absolute L1-L3, function L2 and composed L1-L3 as v2. Reveal: inner set with
  attained or approached ends per piece, monotone outer (order kept or reversed),
  end values and limits, the range on a y-number-line.

Checks: the leveled versions match SymPy `function_range` on every grid
combination. For the composed engine SymPy's `function_range` was wrong on
half-open domains with equal end distances, so tests use an independent grid:
every 1/32 float sample lies in the answer; exact values at the allowed integers
(where all extremes occur) decide which ends are attained; excluded ends are
approached by the samples. Checker, statement formatting, reveal LaTeX,
number-line marks and path geometry are tested. At 375 px, 60 generated
problems across the three range types and the log-fraction type showed no
overflow and no KaTeX errors (piecewise conditions now read `x in [a,b)`;
narrow bounded ranges get a zoomed y-number-line). Codex hit its usage limit
(until 05:13) before reviewing v2; that review is still pending.

### 2026-11-23 — Codex review of range v2 (read-only, two passes)

- Composed reveal: each mapped image row now starts with its own `u\in[..]:` interval, so separate images of a union domain no longer read as contradictory claims about y.
- Outer monotonicity rules for sqrt, log, 1/t, -sqrt, -1/t use the outer argument t (with its positivity condition) instead of u, so no rule implies log 0 or 1/0.
- Advanced piecewise reveal: the first branch "approaches c but this branch never reaches it" replaces "the value c at x = h is excluded" (x = h belongs to the second branch).
- Checks: 58 range/preview tests passed, ruff, format and mypy clean.

### 2026-11-23 — delegated review and unbounded graph repair

The owner authorized trying A2A delegation. Claude completed a read-only review
of the active 01.03 range work. Its most important finding was that prompts on
the whole real line showed sampled curves ending inside the visible window,
which made an unbounded graph look bounded. It also found that uniform sampling
could miss the exact vertex on restricted intervals. Claude changed no files
and did not run tests or inspect the browser; this is independent agent review,
not human expert approval.

Before editing, I posted and re-read a narrow TASK CLAIM ADDENDUM on Issue #314.
The source worktree branch and origin/main have the claimed base SHA
`e0585cdf32339509deeda616492bbd8312dbe4cd`. Its configured Git remote is named
`whatvlad/practiceloop`, while the task Issue is under `whatvlad/mathloop`.
That discrepancy is recorded on the Issue. I did not change remotes or publish.

In `analysis_range_compose_solution.py`, full-real-domain absolute-value and
square graphs now split at the exact vertex. Each branch gets an outward arrow;
the exact vertex is sampled and marked as included. A finite horizontal limit
is drawn as a labelled dashed path using the existing renderer's untinted
secondary-path style. The finite-limit explanation also covers the negative
reciprocal outer function. Existing versions and answer contracts are unchanged.

The mathematical reason is direct: for symmetric `u=|x-h|` or `u=(x-h)^2`,
the extremum occurs at `x=h`; on the real domain both tails continue without
bound. For reciprocal and exponential outer functions the tails can approach a
finite horizontal limit that they do not attain. Tests cover reciprocal,
exponential and negative-reciprocal asymptotes, outward direction at each
branch, and an exact included vertex missed by the former interval sampling.

Alternatives considered: changing the shared plot schema and renderer to add a
dedicated dashed-path field would make the style explicit, but it would expand
this batch into shared visualization contracts. The existing renderer already
uses an untinted secondary path as dashed, so the implementation reuses that
supported behavior and documents the ordering dependency. A fixed-size plot
window remains appropriate because arrows now signal continuation and the
asymptote shows the finite limit.

Verification: both new regressions failed first on the old behavior. The complete
composed-range test file passed (6 tests); Ruff and mypy passed; the existing
Plot2dView tests passed (8 tests). I directly inspected the current worktree's
local preview at 390 px: an exponential composition showed two outward arrows,
a dashed asymptote, an included vertex and no horizontal overflow; the reveal
showed the range on the y-number-line. The first mobile view placed the long
"Vertex x = ..." label over a branch, so it now shows only the concise x
coordinate; a failing focused regression was added before that change. DOM
inspection confirmed the asymptote's dash style, and the browser reported no
console errors after correcting the temporary preview shell's asset base. This
browser inspection and the test
calculations are internal evidence, not independent expert approval.

Current local-only preview: http://127.0.0.1:8087/practice (Vite source server
on port 5191 supplies the frontend; this preview is not exposed through Tailscale).

Before moving to another topic, I checked all nine public preview selections
(three range families at Basic, Middle and Advanced) through the live local
preview API. Every generation returned HTTP 200 with a prompt graph; every
solution reveal returned HTTP 200 with steps and a visual. The mobile page had
no console errors or horizontal overflow. Work stops here at 01.03; this is
evidence for the current range batch, not a claim that every site route is
error-free.

Unverified: physical devices and screen readers; authenticated production
navigation and stored-history replay; whether the dashed secondary-path style
should become explicit in the shared visual contract. No push, hosted Actions,
deployment or Tailscale configuration change. The Issue remains In Progress.
Next: review the remaining 01.03 range variants and close any mathematical,
answer-checking, solution or visualization gaps before starting another topic.

## 2026-11-25 — Tailscale preview restored and checked

Tailscale 1.104.5 is active. The prior port 8085 route pointed to an unavailable
port 5190, so I changed only that tailnet-only Serve route to the current local
Analysis preview on 8087. I added a second tailnet-only Serve route on 8086 for
the frontend source server at 5191. Both local servers remain bound to loopback.
Vite's host allowlist contains only `lp.taile4307f.ts.net`, and its CORS origin
is restricted to the preview page on port 8085. The temporary shell and Vite
config live under the Codex visualization folder, outside the project worktree.

The working preview is http://lp.taile4307f.ts.net:8085/practice. The Windows
host reached it through MagicDNS with HTTP 200. The active iPhone was reachable
by Tailscale ping through DERP relay `waw`; a direct peer connection was not
established. Through the tailnet URL, all nine Range selections (three families
at Basic, Middle and Advanced) generated HTTP 200 prompts with graphs, and every
solution reveal returned HTTP 200 with steps and a visual. At 390 px the page
had no horizontal overflow and the browser reported zero errors or warnings.
The composed Middle sample was also generated and its solution opened in the
browser. This verifies the preview from the host through MagicDNS; the owner
should still open the link on the iPhone to confirm their own client experience.

No Analysis source files, generator codes or project settings changed in this
step. Tailscale Serve now uses ports 8085 and 8086 until stopped or reconfigured.
The project remains at 01.03; do not start another topic before the remaining
range review is complete and the owner has the working preview.

## 2026-11-25 — Topic 01 subtopic groups and tailnet repair

The owner requested grouped subtopics and one shared three-level vocabulary.
The scope was claimed in Issue #314 before editing (comment 7151612909), then
the issue comments and Project Queue were re-read. Issue #314 remains In Progress
at Order 1. The work is limited to the local Topic 01 preview; no signed-in
sidebar or production route changed.

In the local “Functions and sequences” tree, the 17 currently offered exercise
choices are now organized by objective: Function ranges; Algebraic and
logarithmic domains; Inverse trigonometric domains; and Piecewise and
mixed-domain practice. Every existing choice remains directly selectable.
Each of these individual range/domain choices uses the same Basic, Middle and
Advanced options. The existing topic-level mixed practice remains on its
historical five-level catalogue scale. I did not relabel or collapse those
levels: the audit has not established that they map onto the new 3-level task
specification, and preserving the existing route avoids hiding historical
content. Therefore, this batch does not claim that the legacy mixed-practice
selector is unified; its scale needs a separately evidence-based mapping.

Approach rationale: grouping by the required mathematical object and method
keeps ranges, algebraic/logarithmic restrictions, inverse-trigonometric
restrictions, and piecewise/mixed domains distinct. A flat list preserves
discoverability but does not solve the long-list problem. Separate pages add
navigation steps and can obscure direct choice. The nested native disclosure
pattern is already used by the preview and remains keyboard-operable. The
algebraic/logarithmic group avoids a one-item logarithm subgroup. The exercise
names and generators were not changed.

Independent review: Claude Code, requested through the A2A MCP, inspected the
uncommitted frontend files, preview backend mapping and relevant catalogue and
audit rows without editing. Claude confirmed the group membership totals 17
choices (3 + 7 + 5 + 2) and identified the legacy five-level mixed-practice
conflict, repeated generator families behind some labels, and a test that had
clicked hidden items in closed disclosures. The test now opens each disclosure
before choosing its exercise. This is a code review, not a claim that Claude
verified the mathematics or approved readiness.

The Tailscale page initially rendered but the API endpoint returned the Vite
HTML fallback instead of JSON. The browser request and the unrecognized Vite
proxy path reproduced the cause; the local backend endpoint itself returned
HTTP 200 JSON. I added `/analysis-preview` to the temporary Vite proxy and
corrected its allowed preview origin to port 8086. The temporary config remains
outside the repository. Via `http://lp.taile4307f.ts.net:8086/local-analysis-preview.html`,
the API now returns JSON, the Topic 01 tree loads, and a logarithm-of-a-fraction
problem and its revealed solution were inspected at 390 px. The visible groups
fit without horizontal overflow. This verifies the Windows host's tailnet path,
not the physical iPhone client.

Verification: the new grouping test first failed because the groups were
absent, then the focused preview test file passed (2 tests). TypeScript
`tsc --noEmit` passed. The test asserts all 17 current labels exactly once and
checks the shared three level names. The mobile browser reported no console
errors after the proxy repair. These checks establish menu structure and one
representative solution flow; they do not establish completeness of all 17
types' solutions, all checker variants, physical-device behavior or production
navigation. No push, hosted Actions, deployment or generator changes occurred.

## Latest batch — Logarithm of a fraction solution

Scope was limited to the reveal-time solutions for the selectable Logarithm of a fraction task at Basic, Middle and Advanced. Existing generator versions, problem codes, answer contracts, history, API, and answer privacy were preserved.

The solution uses a sign chart at the numerator zero and denominator pole, then intersects the logarithm domain with any additional root or outer-function condition. This method directly follows the definitions of a real logarithm, square root, and reciprocal. I considered writing only the final interval set, but retained the intermediate sign cases, solved inequalities, endpoint explanations, and expandable rule cards because learners need to see why each part is kept or removed. The final number line hatches only the resulting domain and marks only its actual boundaries. For sign-chart samples, integers are selected whenever an interval contains one; a fractional sample remains when the interval contains no integer.

Corrections from review: the Middle solution now distinguishes a zero logarithm argument from a denominator pole when explaining the unchanged endpoint. The Advanced logarithm rule states the condition for any base greater than 1. Number-line captions distinguish open and filled points without promising that every result has an included endpoint.

Evidence: all 14 focused tests passed. The exact-set oracle checks all 768 declared parameter combinations against separately solved SymPy inequalities; the generator/visual checks cover 50 seeds per level, and the answer checker accepts exact sets and rejects a changed endpoint on 12 seeds per version. Ruff, Ruff format check, and mypy on the solution module passed. Claude Code independently reviewed the final code read-only and by hand: it confirmed the Middle endpoint correction, the logarithm rule, visual boundary points, and the sign logic; it did not run tests or edit files. This is independent code/math review, not universal expert approval.

The Tailscale preview at `http://lp.taile4307f.ts.net:8086/local-analysis-preview.html` generated an Advanced example and revealed its steps and number-line visual. At a 390 px viewport, document width was 375 px; there was no horizontal overflow. The browser reported no console errors or warnings, and generation plus solution reveal returned HTTP 200. The physical iPhone display, screen-reader behavior, full authenticated application flow, all 768 rendered explanations, and a Linux worker were not checked.

The frozen generator's Advanced sign chart can still show fractions in narrow intervals where integers are unavailable; the sample remains strictly inside the interval. No generator redesign or difficulty remapping was made under this solution-only claim. No push, hosted Actions or deployment occurred.

Next: reread Issue #314 and the project queue, then publish a separate task claim before auditing another exercise type or changing generator difficulty structures. Keep the preview active on the tailnet.

### Topic 01.02 implementation follow-up: Root in denominator — 2026-11-25

The selector already exposes Basic, Middle, and Advanced, so this batch did not change the generator, UI, permanent codes, history, checker, or access boundary. The reveal already uses the correct method: intersect the nonnegative numerator radicand condition with the strictly positive denominator radicand condition. Concise interval-only output was considered, but it would hide why the numerator endpoint is included and the denominator endpoint is open.

Claude Code's read-only hand calculation independently confirmed the three level sets and exposed a wording gap in the Advanced explanation. At the zero of the outer denominator's numerator, the radicand is zero and the full denominator is therefore zero; the reveal now states that this point is excluded. It also states that the inner fraction is undefined at its pole. The regression checks both exclusions for all 16 parameter pairs. This is mathematical code review, not a claim of external expert approval. No outside source was needed: the domain follows directly from the real square-root and quotient definitions; finite parameter cases were enumerated independently.

Verification: 43 focused tests passed, including all Middle parameter pairs, answer checking, replay/pooling and the new Advanced wording regression. Ruff, format and module-scoped mypy passed on the solution and test modules. In the Tailscale Playwright preview, Middle was selected and its six-step reveal plus number-line figure were present at a 390 px viewport; the document width was 375 px. Problem generation and solution reveal returned HTTP 200, and no console errors were observed. Physical-device layout, accessibility, full authenticated flow, Linux runtime, and all natural-domain exercise types remain unverified. No push, hosted Actions or deployment occurred.

### Topic 01.02 assessment correction: Logarithm of a ratio — 2026-11-25

The F97 assessment overstated a solution gap. The current reveal for `elementary-domain-log-ratio-v1` already requires a positive quotient, lists the positive/positive and negative/negative cases, intersects each pair of inequalities, identifies the numerator zero and denominator pole as excluded, and shows the final unbounded union on a number line. The mathematics follows the definition of a real logarithm and the sign rule for a quotient; these direct cases fit this linear-over-linear argument. A sign chart is a valid alternative, but it is not needed to make these cases complete.

Claude Code's read-only independent review confirmed the domain and all existing reveal steps, and found three teaching gaps: the strict ordering `-b<a` was implicit in both intersections, the expandable quotient rule did not state the equivalence, and the critical-point steps did not explicitly say “exclude”. It also observed that the route test checked only the final visual. The solution now explains these facts compactly, and the route test compares the full solution payload with all expected steps. The same-sign cases are more direct than a separate sign chart for this linear quotient; no outside source was needed beyond the definitions of the real logarithm and quotient.

Verification: four focused tests passed. They independently solve all 16 declared `(a,b)` combinations with SymPy, compare the generator answer, assert each reveal step and open endpoints, check replay and accepted/rejected boundary answers, and verify that the entire reveal payload is served. Ruff, format and module-scoped mypy passed. In the Tailscale mobile preview, a Middle mixed-domain problem with `log((x-3)/(x+4))` showed the explicit exclusions, ordering fact, expandable quotient rule and number-line visual at 390 px; document width was 375 px, solution returned HTTP 200, and there were no console errors.

F97 is recorded as partial review, not ready. Its legacy version is selectable only through Middle mixed-domain practice; the direct “Logarithm of a fraction” selector maps to distinct Basic/Middle/Advanced versions and was not changed. Claude read but did not run tests or edit files. The full authenticated flow, physical-device rendering, accessibility, Linux execution, all target levels and publication readiness remain unverified. The corrections are local and uncommitted, not on `main`; no push, hosted Actions or deployment occurred.

### Topic 01.02 implementation follow-up: Exponential of a square root (F98) — 2026-11-25

The F98 reveal now separates the outer exponential from the inner square root. It says that the exponential accepts every real input, so only the root imposes a restriction; its square-root rule says zero is allowed and negative radicands are not real. The full interval-isolation steps remain: square inequality, symmetric bound, translation and closed interval. This is preferable to a derivative argument, which does not determine the real domain and is unnecessary here.

The graph y-range now contains the radicand at both ends of its displayed x-range and the maximum `b²`, with margin. Claude Code independently derived the domain and flagged the old rule-card mismatch and possible curve clipping. A new test first failed on the old plot bound, then passed after correction. Exact SymPy checks cover all 16 parameter pairs; reveal tests verify the separated rules, complete payload, endpoints and graph bounds. Claude did not run tests or edit files.

The current topic catalogue registers this legacy family among Level 3 choices, while the local direct preview maps it at Level 2. This is evidence of inconsistent exposure, not authorization to relabel the generator; the distinction remains unassessed. F98 is partial review, not ready. Full authenticated production flow, physical-device rendering, accessibility, Linux runtime and curriculum-level equivalence remain unverified. No push, Actions or deployment occurred.

### Topic 01.02 implementation follow-up: Arcsine of a linear expression (F99) — 2026-11-25

F99 preserves Basic, Middle and Advanced mappings, generator versions, parameter ranges, permanent codes, history, answer checking and the private-answer reveal boundary. Coefficient 1 is now written as `x`, and the no-op division step is omitted. Advanced adds a separate square-root condition; its reveal now explicitly intersects `[(b-1)/a,(b+1)/a]` with `(-infinity,c]`. The final interval, singleton or empty set matches that intersection, and the last step keeps the number-line visual.

The method is direct: the arcsine input lies in `[-1,1]`, the affine input is monotone because `a>0`, and the square root requires `x≤c`. Basic/Advanced add `b` and divide by positive `a`; Middle subtracts `b`, multiplies by `-1` and reverses both inequality signs, then divides by `a`. A sign chart is not useful for these monotone restrictions. Claude Code's read-only review verified the directions and exact boundaries, then identified the missing Advanced explanation and thin leveled payload/boundary coverage. A second pass caught `sqrt(0-x)` at `c=0`; the statement and root step now use `sqrt(-x)` and `-x`. Interval point labels show numeric values, including fractions, in Middle and Advanced; the intersection rule card uses the actual interval bounds, and the empty number-line trace reaches the right axis boundary. The Middle generator answers are compared with an independent SymPy inequality solution for all 16 distinct `(a,b)` pairs; the test's unused `c` loop repeats each pair five times. Two hand-checked Middle render/replay examples also verify all transformation lines, final set, accepted and open-endpoint answers, and plotted point labels, positions and paths; one has a `1/3` endpoint. Six hand-calculated Advanced fixtures cover an empty set, two singleton cases (including `c=0`), clipped intervals with integer and fractional endpoints, and an uncut interval. The fixtures check rendered payload/replay, correct and incorrect answers (including an excluded open endpoint), exact solution inequalities and graph labels/positions. Claude did not edit files or run tests; this is read-only review evidence, not outside expert approval.

Verification: 88 focused tests passed and 37 unrelated cases were deselected across the arcsine family, domain solutions, denominator-root regression and local-preview routes. Middle has independent SymPy comparisons; Advanced uses six explicit hand-calculated cases, not a claim of exhaustive independent verification. Generator-consistent render/replay coverage includes `a=1` and `a>1` at the leveled routes. Ruff, format check and solution-module mypy passed. At a 390 px Tailscale preview viewport, all three levels were selectable and their solutions revealed; document width was 375 px, and the Advanced singleton appeared as `{1}` with its number-line point. A separate preview request displayed `sqrt(-x)` for `c=0` and revealed the empty intersection. API generation and solution requests returned HTTP 200; no browser console errors appeared. One existing Starlette/httpx test deprecation warning remains.

Still unverified: physical-device layout, accessibility/screen readers, authenticated production flow, Linux runtime, all UI-rendered parameter cases, and overall target-level readiness. F99 remains partial review, not ready. Basic and Middle each solve one inverse-trigonometric domain condition; Advanced intersects it with a square-root condition. This work does not establish that the three difficulty variants meet the target matrix's intended progression. No push, hosted Actions or deployment occurred.

Next: continue with the next single Topic 01 exercise type. Re-read Issue #314, Project order, and active file claims before making edits. Keep the preview available at `http://lp.taile4307f.ts.net:8086/local-analysis-preview.html`.


### Topic 01.05 implementation follow-up: Inverse of a shifted quadratic (F106) — 2026-11-25

F106 extends the existing local Analysis preview and reveal engine for the frozen `elementary-inverse-quadratic-branch-v1` task. The prompt now shows only the given half-line branch. The reveal derives the lower bound `-b`, proves attainment for every `y≥-b` by constructing `x=a±sqrt(y+b)` on the correct branch, solves for both roots and uses the original domain to select one. It then swaps variables, states inverse domain and range, and checks both inverse identities. This is the direct range/inverse method; derivatives are unnecessary. A generic unrestricted parabola would be incorrect because it is not one-to-one; the given half-line is essential.

The revealed 2D plot adds the inverse branch and dashed `y=x` reference only when the inverse formula is introduced, after the branch-sign step. A separate number line marks the included range endpoint and ray. The graph description names both exact vertices; optional coordinate labels remain toggleable rather than overprinting the right-branch curves, because the shared Plot2d contract has no per-point label positioning. The y=x reference is dashed, using the renderer’s existing untoned odd-path style. Existing validated Plot2d and number-line contracts are reused. The frozen generator, permanent code, checker contract, history and access boundary remain unchanged. The preview selector maps only the existing legacy level 3 and states that one difficulty is available; it does not imply a Basic/Middle/Advanced progression. Standalone range selection and three-level coverage are separate remaining gaps.

Claude Code's final read-only review checked the changed files for mathematics, teaching sequence, staging, mobile/accessibility and compatibility. It independently derived the range construction and inverse identities. Claude made no edits and ran no tests; its later code-only checks caught mobile label/curve overlap and an inaccessible line distinction. The dashed reference, shorter coordinate labels, and visible coordinate description address those findings without changing the shared visual contract. This is corroborating code review, not expert sign-off. Local focused tests cover both half-line parities, all 32 declared `(a,b,parity)` combinations, range endpoint, plotted vertices/paths, preview/reveal separation, correct and wrong branch answer checking, and the response's private-answer boundary. Backend focused preview/solution suite: 49 passed (one existing Starlette/httpx deprecation warning); legacy inverse-quadratic regressions: 2 passed. Frontend focused suite: 2 passed; `tsc --noEmit`, Ruff, formatting and module-scoped mypy passed.

Playwright review at 390 px showed prompt and solution charts, the inverse/domain-range derivation, and no horizontal overflow (document width 375 px). Browser console had zero errors or warnings. Physical-device layout, screen-reader behavior, authenticated production flow and Linux runtime remain unverified. F106 remains partial review, not ready; the full target-level equivalence is not established. No push, hosted Actions or deployment occurred. Local Tailscale preview: `http://lp.taile4307f.ts.net:8086/local-analysis-preview.html`.

Next: F107 is the current claimed batch. After its local review is recorded, continue with only the next owned exercise type; re-read Issue #314, project order and active file claims before claiming it.

### Topic 01.05 implementation follow-up: Inverse of a restricted semicircle (F107) — 2026-11-25

The local reveal expands the frozen `elementary-inverse-semicircle-branch-v1` tuple into seven short steps: state the given branch and domain; bound the range and evaluate both endpoints; construct a valid original input for every proposed output; solve the equation; choose the negative root from `x≤0`; state the inverse and swap domain/range; verify both inverse identities. For `f(x)=b−sqrt(a²−x²)` on `[-a,0]`, strict decrease follows because `x₁<x₂≤0` gives `x₁²>x₂²`; hence the radicand and square root increase while `f` decreases. The exact range is `[b−a,b]`; the witness `x=−sqrt(a²−(b−y)²)` lies in `[-a,0]` for each `b−a≤y≤b`. Solving gives the negative branch because the original input is nonpositive. This direct algebraic and constructive method uses the stated domain; an unrestricted semicircle is not one-to-one, and derivatives are unnecessary.

The prompt shows the given quarter-circle arc and its included endpoints only. The reveal adds the inverse reflection and dashed `y=x`, followed by a hatched, closed interval for the inverse domain. Plot bounds now follow the actual data span plus one unit of margin, so small arcs use more of the mobile plot. The number-line x-axis says `x (domain of inverse)`; its neutral y-axis is marked `0`. Existing Plot2d and number-line components are reused. The one available version is exposed as `Advanced` (the local preview's three-level scale uses internal level 3); this does not claim that Basic and Middle variants exist. The permanent generator version, code, history, checker contract, privacy boundary and production solution remain unchanged. A standalone range selector and a real three-level generator progression are separate gaps. Endpoint coordinates remain on the given graph to identify its closed endpoints; this makes the two endpoint outputs visible, but does not establish that intermediate values occur or which inverse branch to select.

Verification: 59 focused tests passed across the semicircle and quadratic inverse solutions and local preview routes. SymPy checks compare the generated inverse expression and both sets for all 16 `(a,b)` pairs, with endpoint and interior membership cases; route checks cover the problem/reveal boundary, correct negative and incorrect positive branches, and reject unavailable levels. The frontend selector tests passed (2); TypeScript, Ruff, Ruff format check and module-scoped mypy passed. At 390 px, the Tailscale preview generated the task and revealed all seven steps plus the three plots; document width was 375 px, and topic/generation/reveal requests returned HTTP 200 with no browser console errors. The plot includes visible axes, labels, endpoint coordinates, and the dashed reflection reference.

Claude Code completed a read-only A2A review of the actual changed files and the frozen generator, without running tests or editing. It found and documented a reversed monotonicity sentence, a proof-order issue, inconsistent symbolic/concrete notation, oversized plot windows, an unclear number-line label, and a test seed that did not control the desired parameters. The solution text now states that the square root increases and the function decreases; range attainment uses an intermediate `t=b−y` before deriving the inverse formula; the first expandable rule defines the general form while subsequent steps use concrete values; plot bounds fit the data; the axis label identifies inverse inputs; and tests force `a=1,b=4` and exercise the negative lower range endpoint through the route. The endpoint-coordinate choice is retained to identify the included endpoints in the given graph, with the acknowledged teaching trade-off recorded above. Claude's second pass confirmed both inverse identities, endpoint inclusions and the corrected explanations, and found no new serious issues. It noted that two test assertions were too loose; those now compare the concrete explanation strings exactly. These are corroborating code/math reviews, not universal expert approval.

After those corrections, the focused backend suite passed 59 tests (one existing Starlette/httpx deprecation warning). Frontend selector tests passed (2); TypeScript, Ruff, Ruff format check and scoped mypy passed. Playwright at 390 px showed the new seven-step derivation and all three plots at 375 px document width; at 1280 px, document width was 1265 px. Tailscale topic/generate/reveal requests returned HTTP 200; there were no browser console errors or warnings. Physical-device rendering, screen-reader behavior, authenticated production flow, Linux execution, and every equivalent answer spelling remain unverified. No push, hosted Actions or deployment occurred.

Next: finish the available read-only review, then take only the next single exercise type after checking Issue #314, project order and claims. Keep the local preview available at `http://lp.taile4307f.ts.net:8086/local-analysis-preview.html`.

### Topic 01.04 implementation follow-up: Function composition (F108) — 2026-11-25

F108 is one local-preview exercise type, not a completed topic. The direct selector exposes a Basic composition. Its four-step reveal explains order, substitution, expansion and why the domain stays `R`, with expandable rules. The statement graph shows only the given inner function; the reveal overlays the composite and marks both vertices. The algebra uses direct substitution because the outer function is affine. A multi-composition exercise would change the task and checker; a new generator would change permanent codes. Reusing the frozen generator, checker and plot/solution components is the best-supported fit for current compatibility constraints. Coefficient 1 is omitted only in the worked algebra; the statement/generator remain frozen.

Claude Code's read-only first pass confirmed the derivation, domain, deterministic record handling, privacy boundary and route mapping. It flagged the mobile equation, plot sampling, vertices, redundant formula and test gaps. Those findings were addressed: step 2 now uses two centered lines, the curves use 0.1 sampling, the reveal marks both vertices, the rule explains the composition mapping without repeating step 1, and tests include all parameter triples, equivalent checker input and malformed/mismatched records. Claude's second pass is pending. The Playwright screenshot at 390 CSS px shows all four steps without clipping or page overflow; both graph curves and their vertices are visible. Generation and solution requests returned 200; browser console errors: none.

Verification so far: 65 focused backend tests passed (one existing Starlette/httpx deprecation warning); frontend selector tests passed (3); TypeScript, Ruff, Ruff format and scoped mypy passed. These local tests and calculations are corroboration, not independent expert approval. The 112-type source matrix remains a specification. The selector's Basic mapping is preview-only; mixed practice still has legacy level-2 exposure. AM1/8 source-item association, authenticated production behavior, physical-device and assistive-technology rendering, Linux runtime, all difficulty levels and release readiness are unverified. No push, hosted Actions or deployment occurred.

Next: complete Claude's read-only second pass, rerun any affected checks, then re-read Issue #314, project Order and live claims before selecting exactly one next exercise type. Keep the local preview available at `http://lp.taile4307f.ts.net:8086/local-analysis-preview.html`.

F108 record correction — 2026-11-25: The second Claude read-only pass found that a=1 presentation and wrong-answer rejection needed literal tests. They were added, then a third read-only pass confirmed them and found no blocker. Its only remaining notes are cosmetic label spacing in the tightest theoretical parameter case and the frozen statement's `1x` notation. The final backend rerun passed 66 tests, replacing the earlier 65-test intermediate count. Final local Playwright verification at 390 px found no document overflow, complete two-line substitution, and successful topic/generation/reveal requests with no console errors.

### F109 local completion update — Range on a specified domain, Basic — 2026-11-25

Current owned type/level: Topic 01.03, Range on a specified domain, Level 1 Basic. No Level 2/3 or other exercise type was edited. The direct selector maps to `analysis-function-range-1-v2`; Level 2/3 generators remain outside this claim. The implementation reuses the frozen generator and real-set checker, preserving codes, history, answer privacy and compatibility.

The solution handles shifted up/down parabolas, a root, an exponential and a reciprocal. It establishes the bound or excluded value, shows the derived vertex/minimum or asymptote at the corresponding step, constructs an input for every allowed output, and ends with an interval/set and number line. Direct algebra and witness substitution fit these elementary functions; derivatives add work without improving the range proof, and a graph alone cannot establish every output. Alternatives considered were a derivative argument, graph-only explanation, or a new generator/checker. They are less supported by the existing forms and risk unnecessary contract/code changes.

Read-only Claude Code review checked the five range sets, witness substitutions, reveal order, checker/version validation and open/closed number-line endpoints. It identified missing arrows at unbounded curve starts, invisible symbolic `h,k` in explanations, logarithm notation, and redundant zero-shift parentheses. These were fixed: exponential/reciprocal curves now split into directional paths, reciprocal edges are pinned to the frame, explanations use actual shifts, `ln` is explicit, and `x^2` is shown when the shift is zero. The targeted arrow and hint tests failed before these corrections. Latest focused tests: 62 passed; Ruff, format and mypy (242 source files) pass. One existing Starlette/httpx deprecation warning remains. Exact-set checks compare Basic outputs with SymPy `function_range`; witness tests substitute the chosen input for all five forms.

The Tailscale URL remains `http://lp.taile4307f.ts.net:8086/local-analysis-preview.html`. An earlier 390 px check reported no overflow, four solution steps, no console errors, and HTTP 200 generation/reveal calls. That browser check predates the final arrow/text corrections. The backend was serving from PID 39464 on 127.0.0.1:8087; a scoped restart command was rejected by the local execution policy, so the preview may still show old backend output. Latest exponential/reciprocal UI appearance is not verified. Claude's final read-only pass found no new material issue after neutral prompt labels and the path-order fix; its minor suggestion to assert curve identity and order is now covered by tests.

Residual limits: AM1/13 provenance and the wording difference between the target “specified domain” and the Basic generator's natural-domain prompt are recorded for follow-up. Levels 2/3 remain incomplete/unassessed. Physical-device and screen-reader behavior, authenticated production, Linux execution and release readiness were not checked. This is local-only work; no push, Actions, deployment or merge occurred.

**Next:** F109 review and verification are now recorded in Issue #314 comment 7157650111. The task-level claim is local-complete, but the parent Issue remains In Progress and unmerged. Re-read the current Issue comments, project order and task protocol before claiming Topic 01.03 Level 2 (Middle), because the shared range-level generator currently exposes levels 1 and 3 only. Keep the local preview link available and disclose its backend staleness until refreshed.

### F110 — Topic 01.03 Range on a specified domain, Middle — 2026-11-25

The active Level 2 direct mapping is `analysis-function-range-2-v2` (`ComposedRange("function", 2)`); legacy v1 was excluded after tracing the route. Only the Middle solution and its preview assertion changed. The four possible images of `u=(x-h)^2` are: `[0,max(a,b)^2]` on `[h-a,h+b]`; `[0,max(a,b)^2]` on `(h-a,h+b]`, with the top open iff `a>b`; `[1,(b+1)^2]` on `[h+1,h+1+b]`; and `(1,(a+1)^2]` on `[h-1-a,h-1)`. The outer map `u+k` preserves endpoints; `k-u` reverses them and their inclusion. The first solution step now reveals the graph and active vertex/nearest-endpoint marker, with an expandable rule; the final step retains the number line.

Why this method fits: image of the square is determined by nearest/farthest points to the vertex, with endpoint inclusion deciding whether extrema are attained; continuity fills intermediate values. Derivatives add no useful information here. Solving separately for x for every y is a valid alternative but creates longer casework. Reusing the active v2 generator and existing graph/solution engine preserves answer codes, checking, history and privacy while addressing missing explanation/visual reveal. These are the best-supported changes under the existing engine constraints, not a claim of universal optimality.

Verification: focused tests passed 54/54; Ruff and format checks passed. Claude Code read-only review found no material issues but ran no tests; it checked the mathematical cases and graph claims. The latest preview was not browser-checked. Tailscale remains `http://lp.taile4307f.ts.net:8086/local-analysis-preview.html`; attempted backend restart was blocked by local execution policy and may leave stale output. Earlier route smoke test predates F110 corrections. No push, CI, Actions or deploy. Source alignment, physical-device/accessibility, production auth and Linux runtime remain unverified. A separate audit script issue remains: `analysis_curriculum_assessments.csv` has a UTF-8 BOM while the script reads plain UTF-8, causing `KeyError: assessment_id`; this F110 test run does not rely on that script.

Issue #314 is open, Order 1, In Progress. No open PRs. F110's read-only Claude review task ID: `fa6b609acdbd`.

**Next:** Re-read Issue #314, project order/status, current claims and task protocol. Then claim only Topic 01.03 Level 3 Advanced for the same Range type; keep the other topics untouched. The older `Next` line earlier in this handoff is superseded by this entry.

### F111 — Topic 01.03 Range on a specified domain, Advanced — 2026-11-25

Active type/version: `analysis-function-range-3-v2` via `RangeLevel(3)`. The generator and direct selector already existed; this slice improves only the solution and graph staging. The full given piecewise graph remains in the statement. Solution steps show the first branch alone, then the second branch alone, each with its included/excluded endpoints; the last step shows the complete union on the y-number-line. Branch-only reveal graphs avoid an overlap case where the first branch's open limit and the second branch's filled endpoint share coordinates.

Mathematical images: first branch `[k-2,k)` if rising, `(k-2,k]` if falling. Let `c2=k+1`, `k`, or `k-1` for GAP, TOUCH, OVERLAP. The quadratic branch is `[c2,c2+1]`. Resulting unions: GAP rising `[k-2,k) ∪ [k+1,k+2]`, falling `(k-2,k] ∪ [k+1,k+2]`; TOUCH rising `[k-2,k+1]`, falling `(k-2,k+1]`; OVERLAP rising `[k-2,k]`, falling `(k-2,k]`.

The method follows branch images and endpoint attainment, then takes their union; continuity of the quadratic fills each interval. Derivatives add no useful reasoning here. Solving branch inequalities is a realistic alternative but longer. This keeps the explanation aligned with the existing engine and covers why a gap is missing, a touch point joins the images, or an overlap covers the limit. It is the best-supported option under the current constraints, not a universal-optimality claim.

Claude first identified two problems: inaccurate rising TOUCH wording and an obscured pair of coincident endpoints in rising OVERLAP. Both are corrected: the minimum is shown at `x=h+1`; the branch-specific solution graph isolates the open endpoint, then shows the included endpoint in the next step. It also reviewed GAP wording. The final read-only pass found no material findings; it did not run tests or render the page.

Verification: all 11 `test_analysis_range_levels.py` tests pass; 3 targeted math, graph and preview-route checks pass; Ruff, formatting and targeted mypy pass. Coverage includes both orientations of all three branch configurations and two translated parameter pairs. Browser appearance of the final change remains unverified. Tailscale link `http://lp.taile4307f.ts.net:8086/local-analysis-preview.html` may show stale service output because the attempted backend restart was rejected by local execution policy. Source provenance/readiness, screen reader/physical device, production auth, Linux runtime and release remain unverified. CSV keeps candidate coverage and unassessed readiness until source alignment is confirmed. No push, Actions, deployment or merge occurred.

Issue #314 remains open, Order 1, In Progress. F111 final read-only review task ID: `d9fc66328193`.

**Next:** Topic 01.03 now has local candidate work at Basic, Middle and Advanced for Range on a specified domain; readiness remains unassessed. Re-read Issue/project and claims before selecting the next single exercise type. Continue with Range with absolute value as a separate selectable type under Topic 01.03, starting with Basic only; do not start another type in parallel.

### F112 — Topic 01.03 `Range with absolute value`, Basic — 2026-11-25

Scope correction: target matrix topic 01.04 means Function composition. `Range with absolute value` is a selectable exercise type within Topic 01.03, `Range on the specified domain`, and this Basic absolute-value form maps to the Topic 01.03 Level 1 elementary graph variant. Only the 01.03 Level 1 coverage row is updated.

Active route/version: `analysis-absolute-range-1-v2` (`ComposedRange("absolute", 1)`). Let `u=|x-h|`. It is nonnegative, and every `u≥0` is attained by `x=h+u`; its minimum 0 occurs at x=h. `F(u)=u+k` is increasing and gives `[k,∞)`. `F(u)=k-u` is decreasing and gives `(-∞,k]`. The existing solution already mapped interval ends correctly. It now explains the witness rule and, after the outer-map direction is stated, reveals an active `Minimum` or `Maximum` marker at `(h,k)`. The statement graph leaves that derived point unmarked. The final line labels the closed endpoint and uses an arrow for continuation. Caption says the two branches continue beyond the frame.

Why this method fits: absolute value's definition proves nonnegativity and the input `x=h+u` proves that no nonnegative values are missing. Monotonicity of the outer translation/reflection maps that full interval. Derivatives add no useful work. Reading the V graph is a valid alternative, but the witness provides a short algebraic proof of every output. Reusing the v2 generator, answer contract, solution and visual engine is the best-supported option under the current constraints; it is not a universal-optimality claim.

Verification: all 9 tests in `backend/tests/test_analysis_range_compose.py` pass; the private direct-preview route test for absolute/composed ranges passes; targeted test for both outer directions and translated parameters passes after the final caption adjustment. Ruff, format and targeted mypy pass. Claude Code read-only review `7c38314365bf` found no material findings before the last caption-only correction; it ran no tests or UI render and is corroborating review, not expert approval. No external source is needed for the absolute value witness or interval map; the exact generator result and both PLUS/MINUS tests corroborate it. Tailscale UI was not re-inspected due the blocked backend restart, so latest graph appearance is unverified. Source provenance/association, screen readers/physical devices, authenticated production, Linux runtime and release readiness remain unverified. Readiness stays unassessed. No push, hosted Actions, deployment or merge occurred.

Issue #314 remains open, Order 1, In Progress. F112 claim 7159050558 was corrected by issue comment 7159245865 to Topic 01.03 Level 1. F112 local review complete; next: re-read shared state and claim only the Middle level of the same selectable exercise type, if that is the next target from the queue.

### F113 — Topic 01.03 `Range with absolute value`, Middle — 2026-11-25

F113 implements and verifies only the Middle level for the existing selectable absolute-value range type (`analysis-absolute-range-2-v2`). Four domain placements and both outer maps are covered. The method computes the nearest/farthest values of `|x-h|`, tracks whether extremal domain endpoints are included, and maps the result through `u+k` or `k-u`. Prompt points remain given-only; the first solution step reveals the vertex or nearest endpoint and all farthest endpoints, with labels and open/closed status. A caption pluralization issue on tied farthest endpoints was found by Claude read-only review and corrected with a test assertion.

The 24-case generator sweep covers interval placement × outer map × three endpoint-distance pairs, exact sets, marker labels/inclusion and final number line. `backend/tests/test_analysis_range_compose.py`: 10 passed; local preview route test: 1 passed; Ruff, format and targeted mypy passed. Claude task `adac06d66429` corroborated formulas and no F110 regression, but did not run checks or render UI. Browser rendering remains unverified; backend refresh was blocked by local execution policy. Candidate coverage remains unassessed pending source provenance and release review. No push, Actions, deployment or merge.

**Next:** Re-read Issue #314, project order/status and claims. If still available, claim only `Range with absolute value`, Level 3 Advanced under Topic 01.03; do not start another type in parallel.

### F114 — Topic 01.03 `Range with absolute value`, Advanced — 2026-11-25

F114 adds a staged inner-value visualization for the existing active `analysis-absolute-range-3-v2` type/level. The statement shows the original graph and two-piece domain. The first solution step now gives a separately labelled number line for `u=|x-h|`; the next maps each interval using PLUS or MINUS; the final step still shows the exact y-range. Domain endpoints keep their inclusion state, including the gap `(1,2]` in domain case 2. Same-coordinate open graph markers at `x=h` are merged, and the allowed singleton interval in domain case 1 appears once as an included point.

The inner-set ranges for domain cases 0–3 are respectively `(0,max(a,b)]`, `[1,max(a+1,b)]`, `(0,1] ∪ (2,a+2]`, and `(0,max(a,b))`. MINUS reverses interval order without changing inclusion. The method makes the union/gap reasoning visible before the outer map; plotting alone or repeated absolute-value inequality cases are realistic but less clear under this engine. This reuse of the current generator/version and visual system is the best-supported option under current constraints, not universal optimality.

Tests: combined `test_analysis_range_compose.py` and private local preview route check: 12 passed. The 72-case sweep includes all four domain placements, both outer maps and every left/right distance pair in `{1,2,3}²`, with exact endpoint sets, open/closed points, accessibility labels and final range. Ruff, format and targeted mypy pass. Playwright inspected the live selector and statement at 375 px; this type has Basic/Middle/Advanced. Live solution visualization after the backend change remains unverified because local execution policy blocked the backend restart. Claude read-only review verified the mathematics, but found path-label, open-point description and symbolic-title issues, which were fixed and tested. It also found an unused generated `right` value in v2 domain case 2 and a possible singleton in case 1; the singleton graph is handled. V2 generator parameters were not altered so existing problem codes keep their mapping; a generator version/selection correction is a separate follow-up. The final Claude read-only review (`35e00065d134`) found no material findings after the title fix and plot revalidation; it did not run checks or render the UI. No push, Actions, deployment or merge.

**Next:** collect Claude's final read-only review, fix any concrete issue and repeat checks. Then post F114 local completion to Issue #314, reread shared claims and project state, and select only the next single exercise type or a separately claimed versioned generator follow-up.

### F115 — Topic 01.03 `Range of a composition`, Basic difficulty — 2026-11-25

F115 improves only active `analysis-composed-range-1-v2`. The selector still calls this difficulty Basic. The supplied matrix places composition content under 01.03 Level 2, so only that coverage row was updated; this is the target-content classification, while Basic is the difficulty relative to this selectable exercise type. No readiness or AM1/13 source association is inferred.

Set `u=|x-h|` or `u=(x-h)^2`. Both have exact image `[0,∞)` on the real line: use `x=h+u` or `x=h+sqrt(u)` to attain any u≥0. Root and log maps are increasing and give respectively `[k+c,∞)` and `[k,∞)`; `k-sqrt(u+c²)` is decreasing and gives `(-∞,k-c]`. The solution now proves these witnesses, hides the vertex in the statement, explains monotonicity, reveals the minimum/maximum after that explanation, maps the finite end and limit, and ends with a number line. Graph-only reading and derivatives were considered; neither provides a clearer or more direct proof here. Existing v2 generator and answer/visual engine are reused.

Claude's read-only first pass found the graph reveal was one step early and the prompt caption mentioned nonexistent filled points. Both were corrected. It then found no math/sequence/isolation defects; its only remaining evidence note was resolved by adding the actual semicircle formula source to CSV. Claude ran no tests/browser. Verification: `test_analysis_range_compose.py` plus direct preview route test: 13 passed; Ruff, formatting and targeted mypy pass. The seed sweep covers both inner forms, all outer forms and positive/negative shifts; it checks witnesses, exact mapped end and limit, staged point reveal, plot validation and answer line. Tailscale backend refresh remains blocked by local execution policy, so latest F115 solution appearance is unverified. No push, Actions, deployment or merge.

**Next:** Post the Middle-level local completion to Issue #314 and reread Issue/Project state. If still available, claim only `Range of a composition`, Advanced, with its concrete solution/test/coverage/handoff files before editing; finish all three difficulties for this one type before starting another type.

### Topic 01.03 `Range of a composition`, Middle difficulty (implementation batch 116) — 2026-11-25

This batch improves only active `analysis-composed-range-2-v2`. It is the Middle difficulty of this selectable exercise type; the matrix places composition content under 01.03 Level 2. Readiness and AM1/13 provenance remain unassessed. Its F116 coordination label is distinct from the assessment-matrix F116 ID, which refers to an inverse-exponential task.

For `u=|x-h|` and `u=(x-h)^2`, the real-line image is `[0,∞)`, with witnesses `x=h+u` and `x=h+sqrt(u)`. `1/(u+c)+k` and `e^-u+k` decrease to the unattained limit `k` from their attained maxima, yielding `(k,k+1/c]` and `(k,k+1]`; `k-1/(u+c)` increases to the unattained limit `k` from its attained minimum, yielding `[k-1/c,k)`. Positivity `c≥1` is part of the generator constraints. Derivatives and visual estimation are realistic alternatives, but the image witness, monotonicity and endpoint limits directly prove the range. Existing v2 generator, answer checker and plot framework are the best-supported reuse under stable codes/history; this is not a universal-optimality claim.

The prompt hides derived extrema/asymptotes. First prove the inner image, then apply monotonicity and reveal only the attained extremum. In the endpoint/limit step, show the mapping and limit before revealing the horizontal asymptote; finish with the exact interval on a number line. Claude read-only source review found the old prompt-path test stale and noted the early asymptote; both findings were fixed and the final review was requested. Checks: 14 focused generator and direct preview-route tests passed; Ruff, formatting, targeted mypy and `git diff --check` passed. Claude did not run tests or browser. Updated live solution view remains unverified because local policy rejected the Tailscale preview backend restart. Source provenance, accessibility, production auth, Linux runtime and release remain unverified. No push, Actions, deployment or merge.

**Next:** After the Middle-level Issue update/state reread, claim `Range of a composition`, Advanced only. Complete the three levels of this type before moving to another type.

### Topic 01.03 `Range of a composition`, Advanced difficulty (implementation batch 117) — 2026-11-25

This batch improves only active `analysis-composed-range-3-v2`. The matrix places composition under Topic 01.03 Level 2; this is the Advanced difficulty of the selectable type. Readiness and AM1/13 source-item provenance remain unassessed. The local batch number is distinct from assessment-matrix F117, which identifies a shifted-log inverse task.

For `a=left`, `b=right`, the inner absolute-value images in domains 0–3 are `[0,max(a,b)]`; `[0,max(a,b)]` for `b≥a` and `[0,a)` for `a>b`; `[1,1+b]`; and `(1,1+a]`. For the square inner function, square these distance endpoints. A tied farthest distance is attained if at least one endpoint belongs to the domain. The solution explains continuity, reveals a separate `u` number line before the outer map, then reveals only attained extrema after monotonicity, maps exact endpoints and ends with the answer interval. The prompt's graph shows only the given function/domain.

Method: nearest/farthest distance and endpoint inclusion determine the exact inner interval; continuity gives every value between its ends; each configured outer function is monotone, so its endpoint map proves the range. Derivative calculations and graph-only estimation were considered; they add work or cannot establish open/closed bounds. Reuse the v2 generator and solution/visual pipeline to preserve codes and history. This is the best-supported option under constraints, not a universal-optimality claim.

Tests: focused range suite plus direct private preview route: 16 passed. Advanced tests compare exact intervals against explicit mapped bounds across both inner forms, six configured outer maps and all four domain placements; they also check inner number-line endpoint markers. Tied endpoints are tested both when both are included and when only the right endpoint is included. The first tie test failed because an excluded farthest endpoint was marked active; it now checks only included extrema. Ruff, format, targeted mypy and `git diff --check` pass. Claude read-only review found an outdated coverage row and an unconfigured tie-test map; both were corrected. The follow-up found no remaining material issue. Claude ran no tests/UI. Live solution rendering is unverified because local policy rejected the Tailscale backend restart. Screen-reader/mobile view, source alignment, production authentication, Linux runtime and release readiness remain unverified. No push, Actions, deployment or merge.

**Next:** Finish Claude's read-only review, address material findings, rerun the focused checks, and post the local completion to Issue #314. Then reread the Issue and Project; continue in Topic 01.03 with the next single selectable type after checking the target-coverage inventory.

### Topic 01.04 `Function composition`, Basic/Middle/Advanced — 2026-11-25

The Topic 01.04 follow-up is complete locally at all three selectable difficulties. Basic keeps the frozen `analysis1-composition-v1`; Middle uses the registered reciprocal-square and root-power templates; Advanced adds `elementary-composition-three-function-v1` under a separate EFDD provider, kept outside the AM1/8 source-provider list and ordinary topic pool. The production reveal dispatcher and the no-account preview both use the complete staged composition solution. Existing answer contracts and problem codes remain in place. Matrix coverage remains candidate/unassessed until source-item alignment and release evidence exist.

Basic solves one composition and its domain. Middle asks for FF, FG, GF and GG, with every formula and exact domain in a fixed order. The solution substitutes the full inner expression, simplifies, and propagates the input restrictions. It retains exclusions even when simplification removes a factor and justifies square-root conditions. Advanced uses `h(x)=x²-c`, `g(u)=√(bu)`, `f(v)=1/(v-d)`, and `q=√(c+d²/b)`. The domain is `(-∞,-q) ∪ (-q,-√c] ∪ [√c,q) ∪ (q,∞)`: the root boundaries are included; reciprocal poles are excluded. This domain-propagation method fits the nested functions and directly explains each endpoint. Expanding and solving the radical equation and relying on a graph alone were considered; both obscure which function creates each restriction. The existing registry, tuple checker, solution and visual contracts are the best-supported option under the stable-code and privacy constraints, not a universal-optimality claim.

Claude's final source-only review found no material findings. Its staging nit was fixed: the constructed Advanced graph, which already shows excluded inputs, now appears after the step that solves for the poles. A follow-up source review confirmed both the new placement and its regression assertion. Claude confirmed the exact Advanced domain, Middle formulas/domains, private-answer routing and provider isolation; it did not run tests or browser checks and is corroborating review, not expert approval. Local evidence: 69 focused backend tests pass; the new EFDD version replays all 3 pinned golden cases; 12 focused frontend tests and TypeScript typecheck pass; Ruff, format, configured targeted mypy and `git diff --check` pass. Browser preview through `http://lp.taile4307f.ts.net:8086/local-analysis-preview.html` generated Middle and Advanced tasks and opened their staged solutions at a 390 × 844 viewport; the Advanced displayed intervals match the exact poles and root boundary. Old console history includes 404s from abandoned port 5190, not the active route. Full-registry golden completeness remains blocked by other uncommitted versions lacking fixtures. The repository scripts audit separately fails because the assessment CSV has a UTF-8 BOM. AM1/8 source alignment, authenticated production, accessibility on physical devices, Linux runtime and release readiness remain unverified. No push, Actions, deployment or merge occurred.

**Next:** Issue #314 is still OPEN. A fresh read of the Issue confirms the Function composition expansion claim remains the latest task claim. However, `gh project item-list 1 --owner whatvlad --format json` returned 30 items and no #314/Analysis audit item; the only active ordered item shown was an unrelated launch issue at Order 12. Do not guess the next queue task or claim another batch until the accountable human reconciles #314's missing queue entry and its Order/Status. Keep the other topics unchanged.

### Topic 01.06 implementation follow-up: Trigonometric equations, Basic — 2026-11-26

Correction to the prior queue note: the first 30-item project-board response was truncated. A full `gh project item-list ... --limit 200` read confirmed Issue #314 is Order 1 and In Progress; no issue-order change was needed. The batch claim was posted to Issue #314 as comment 7181211890 and the Issue/queue were reread before implementation.

Only the Basic difficulty of the new direct `Trigonometric equations` type was added. Middle and Advanced are not claimed complete. The exact family is `sin(bx+aπ/6)=c` or `cos(bx+aπ/6)=c`, with `a,b∈{1,2,3,4}` and `c∈{±1/2,±√2/2,±√3/2}`. Principal inverse values and symmetry produce two branches; affine conversion gives `T=2π/b`, and reduction gives the exact base set in `[0,T)`. The target choices rule out zero/tangent degeneracies. The existing periodic-set checker, immutable code/replay system and private solution route were reused. The prompt graph reveals no answer points; the staged reveal adds intersections in the u graph and then the x base-cell graph. The solution has six short stages and one expandable inverse/symmetry rule.

**Verification:** focused backend tests, 12 passed; exact new-version golden replay, 4 passed; frontend preview tests, 4 passed; frontend typecheck passed. Exhaustive math coverage checks all 192 parameter combinations, exact roots and one-period repetition, wrong-period/missing-root rejection, all solution plot validators, readable inverse notation, b=1 formatting and private reveal isolation. Ruff, format, targeted mypy and `git diff --check` pass. The full golden registry remains noisy from earlier uncommitted generator versions and was not treated as a trig regression. The coverage row maps only the Basic candidate; source-item mapping/readiness remain unassessed.

Claude's read-only source review found no mathematical, answer-boundary or replay bugs. It identified raw LaTeX in explanatory prose, inverse names rendered as italic products in math, b=1 clutter, code-like target labels, the period disclosed in the question, and mixed exact/decimal plot coordinates. These were corrected. The review agent did not run checks or use a browser and could not view Git diffs; this is corroborating source review, not independent expert approval.

Playwright inspected the local no-account preview at 390 × 844: the exercise is selectable as Basic, generation succeeds, the given graph has no solution points, the solution reveals intersections in the u graph then the x/pi base cell, and the expandable principal-value rule renders as readable prose. Step 4 shows plain π notation. A stale pre-existing API on 8087 correctly rejected the new type; an isolated local preview was started on `http://127.0.0.1:5192/local-analysis-preview.html` with its API on 8088, both bound to loopback. The old service was not stopped. No push, hosted Actions, deployment or merge occurred.

**Limitations:** AM1/10 source-item alignment, physical-device/accessibility behavior, authenticated production, Linux runtime and release readiness remain unverified.

### Local sync and Tailscale preview — 2026-11-26

The Analysis worktree is on `codex/analysis-curriculum-audit` at `e0585cdf32339509deeda616492bbd8312dbe4cd`. GitHub's `main` branch, read through the authenticated GitHub MCP, is the same SHA; there are no incoming commits to merge. The current Analysis work is still an uncommitted local diff. No commit, push, GitHub Actions run, public deployment, or merge was made. The user requested local tests only; keep hosted CI disabled.

A separate tailnet-only preview is available at `http://lp.taile4307f.ts.net:8087/local-analysis-preview.html`. Tailscale Serve maps port 8087 to the isolated Vite preview on `127.0.0.1:5193`; its `/analysis-preview` proxy reaches the local private-answer API on `127.0.0.1:8088`. The Vite override and logs are ignored local files under `C:\Code\studix\.local\analysis-preview`; the allowed host is only `lp.taile4307f.ts.net`. Existing Tailscale routes 8080–8086 were preserved. The link was verified from the tailnet: HTML and the trigonometric generation endpoint returned HTTP 200. Playwright opened the trigonometric exercise, generated a Basic problem, showed the staged solution, and checked at 390 × 844; browser console had zero errors.

Local verification: `python scripts/pre-push.py --no-db` passed Ruff, formatting and mypy. Frontend lint passed when excluding the untracked generated `frontend/dist-analysis-preview` artifact; typecheck passed; 73 frontend test files / 959 tests passed; production build passed with the existing warning about chunks above 500 KB. The full local backend suite stopped at 868 passed / 34 skipped / 1491 deselected and one failure: `test_record_variables_are_read_and_validated`. For seed 199 the current deterministic record is `analysis2-multivariable-arctangent-laplacian-v1` (`MVCK`), and `input_variables()` returns `None`, while that test expects `r`/`theta`. This code path is unchanged in the local diff, but a clean-main test was not run; whether the failure predates this branch remains unverified. The database portion of pre-push could not run: Windows reports no installed WSL distributions, and the pre-push database step hung while invoking the WSL path. It was interrupted; no database result is claimed.

GitHub CLI in this execution environment still reports invalid stored credentials, and Project v2 membership/order for Issue #314 remains unresolved. Do not push or start Actions. Before a future GitHub publication, reconcile the issue queue, triage the backend failure, rerun local checks, review the exact diff, then obtain the required explicit push approval.

**Next:** keep the tailnet-only preview running for the user. No public server release is authorized by this local preview. If the user later asks for GitHub publication, prepare the publishable diff and local verification first, then request approval before pushing.

### Repository correction and Issue split — 2026-11-26

The canonical repository is `https://github.com/whatvlad/mathloop`; the local `origin` now points there. Use the implementation queue owned by `whatvlad`, Project #1, with explicit commands such as `gh project item-list 1 --owner whatvlad --format json`. The authenticated CLI may select the wrong owner when invoked interactively without `--owner`. Current queue read: #314 Order 1 / In Progress; #315 Order 2 / In Progress; both remain open.

The exact scope is physically separated. #314 retains 20 paths: audit/classification documents and tooling, the public curriculum page and tests, and `frontend/src/data/analysisGroups.ts`, which the page imports. #315 has a dedicated branch `codex/analysis-topic-runtime` in `C:/Code/studix/.local/analysis-runtime-315`, based on `e0585cdf32339509deeda616492bbd8312dbe4cd`; its runtime commit contains 91 paths. It depends on #314 for `analysisGroups.ts`. A local, unstaged mirror of that module remains in the #315 worktree for preview only. The 99 generated files under `frontend/dist-analysis-preview/` are excluded. #232 remains the separate source-sheet coverage programme.

The local Analysis selector now presents exactly Basic, Middle and Advanced. For a topic offering four native engine levels, these map to 1/3/4; for five, to 1/3/5. Exercise-specific three-level generators continue to use 1/2/3. This preserves the existing engine validation contract and avoids changing other subjects. A focused test failed on the old four-choice UI, then passed after the mapping change.

Local evidence collected before isolating the patch: 342 targeted Analysis backend tests passed; all 73 frontend test files / 960 tests passed; frontend typecheck, ESLint (excluding generated preview assets), production build, backend Ruff/format/mypy pre-push checks (`--no-db`) and staged diff checks passed. The build retains the existing warning for chunks over 500 kB. Playwright on the dedicated local preview `http://127.0.0.1:5194/local-analysis-preview.html` verified three labels, native level 3 for Middle, native level 5 for Advanced trigonometry, loaded fonts and no horizontal overflow at 390 px; browser errors/warnings were zero after the local Vite allowlist correction. The preview API runs locally on port 8088. Port 5192 still points to the old worktree and is no longer the correct preview link; Tailscale routes were not changed.

Limitations remain: the complete backend suite previously stopped after 868 passes at `test_record_variables_are_read_and_validated`; a clean-main comparison is unverified. Database tests were not run in this Windows context because WSL was unavailable. Source alignment/readiness remains in #314/#232, and no independent human review, hosted Actions, push, PR, merge or deployment has occurred.

**Current:** #315 is committed locally as `0d95014af8c121e3fc9388e1cf8b6f92a9149727` on `codex/analysis-topic-runtime`, based on `e0585cdf32339509deeda616492bbd8312dbe4cd`. The commit contains 91 runtime paths and has `[skip ci]` in its message. It is not pushed. Its one untracked `analysisGroups.ts` file is a read-only preview mirror owned by #314. The #314 worktree retains its 20 audit/navigation paths, including the catalogue dependency, and has no staged runtime files.

**Next:** finish the #314 audit/navigation batch on `codex/analysis-curriculum-audit`. Before publishing #315, obtain the required explicit push approval, then push `codex/analysis-topic-runtime` and open a draft PR using `.github/pull_request_template.md`. Do not start hosted Actions; GitHub documents that skipped `push`/`pull_request` checks remain Pending and that `[skip ci]` does not suppress `pull_request_target` workflows. The repository currently has no workflow using `pull_request_target`; current branch protection/required-check settings still need a fresh check before any merge. Keep using the local preview at `http://127.0.0.1:5194/local-analysis-preview.html` for #315.

### Public Analysis curriculum catalogue — 2026-11-28

The owner confirmed the #314 catalogue slice. The existing worktree is on `codex/analysis-curriculum-audit` at base `e0585cdf32339509deeda616492bbd8312dbe4cd`; its public curriculum page now imports the #314-owned `frontend/src/data/analysisGroups.ts`. The group “Functions, logic and elementary transformations” lists the four existing Topic 01 routes in the recommended order. The original `Functions and sequences` route appears once. Other Analysis curriculum sections remain visible, with the former overlapping section heading renamed to “Analysis I: limits and differential calculus”; preparation topics and the triple-integral route remain reachable. No progress locks or new exercise routes were added.

This grouping fits the served curriculum because the four links are existing Topic 01/preparation routes, while later Analysis topics remain in their existing sections. Reusing the Algebra group data shape and current route builder is the best-supported implementation under the no-new-route/no-runtime-change constraint. A flat ungrouped list would not match the requested Algebra-style hierarchy; duplicating `Functions and sequences` under both the group and old section would create duplicate selection. The latter was removed from the old section while preserving its existing route.

Local verification on this worktree: `npm test -- src/pages/CurriculumPage.test.tsx` passed (3 tests); `npm run typecheck` passed; targeted ESLint passed for `CurriculumPage.tsx`, its test and `analysisGroups.ts`. Playwright inspected `/practice` as a guest at 390 × 844: the four Analysis links were visible when the group opened, all Analysis section links remained present including `triple-integrals`, and the console had no errors or warnings. This is local self-review plus automated corroboration, not independent expert approval. Authenticated practice, production deployment and physical-device/screen-reader behavior remain unverified.

The Issue's latest claim still assigns this catalogue module to #314 at Order 1 / In Progress, with #315 separate and dependent on it; no open PR was observed. The GitHub CLI in this environment reports invalid stored credentials, so the Project v2 board could not be reread this turn. The verified source changes remain uncommitted in the #314 worktree; no push, PR, Actions run or deployment occurred.

**Next:** keep `analysisGroups.ts`, `CurriculumPage.tsx`, its focused test and the English handoff with #314. Reconcile Project access before any future claim/order change. The user-facing guest catalogue preview is now available through Tailscale at `http://lp.taile4307f.ts.net:8090/practice`; Serve is tailnet-only and maps port 8090 to the loopback Vite preview on 5176. The prior routes 8080–8089 are unchanged. Obtain explicit approval before any push and report the full diff and local verification first.

### Resumed #314 verification — 2026-11-29

Owner authorized prerequisite work for #316. Renewed TASK CLAIM: 7262393629; re-read it and confirmed Project Order 1 / In Progress. No competing claim or open PR was observed.

Fresh CurriculumPage tests: 3 passed. Audit initially failed before running tests: UTF-8 BOM in assessments.csv changed the first CSV column name. Updated the audit script and test readers to use utf-8-sig, which accepts both BOM and plain UTF-8. This preserves all assessment data and avoids depending on the editor's encoding choice.

After the encoding repair, 37 audit tests ran: 33 passed, 4 failed. Remaining discrepancies concern domain/inverse-trigonometric assessment status (partial_review versus solution_gap) and range/composition target status (candidate versus contract_gap). Do not change these assertions solely to obtain a pass. Compare the recorded evidence with accepted-main and #315 runtime versions before reconciling the audit's baseline and follow-up findings.

Next: reconcile those four semantic discrepancies, rerun the focused audit suite and review the report/CSV consistency. #314 is not complete. No push, PR, Actions, merge or deployment was performed. No independent reviewer approval is claimed.

### Audit regression corrections — 2026-11-29

Reconciled the four failing audit tests with the recorded follow-up findings. Root-quotient, log-ratio, affine-arcsine and exponential-root findings are partial reviews, with explicit remaining limitations; older inverse and square-arcsine/arccosine gaps remain gaps. Standalone range v2 and three-function composition are candidate implementations on #315, not shipped coverage. Added assertions for exact candidate versions, unassessed readiness, excluded ordinary-pool exposure and unreconciled level mapping. Added an explicit main-versus-runtime-branch evidence boundary to the audit report.

Fresh verification: all 37 audit tests passed; Ruff check and format passed; pre-push Ruff, format and mypy passed. Database verification was explicitly skipped by pre-push (environment unavailable), not passed. Frontend typecheck passed, CurriculumPage 3 tests passed, production build passed with the existing >500 kB chunk warning. git diff --check passed for tracked changes.

Review: this change repairs evidence classification and encoding without changing mathematical generators or learner UI. Specific status assertions preserve known gaps and prevent candidate status being mistaken for release readiness. Source code registration and recorded per-family evidence corroborate the updated candidate distinctions; no independent expert sign-off is claimed. The broader audit package still needs final completeness/reproducibility review before #314 can close; #315, #294 and #316 remain open. No push or deployment performed.

### Audit inventory reproducibility and completeness — 2026-11-29

The final artifact review found three stale `related_targets` / `scope_basis` cells in `analysis_curriculum_inventory.csv` after crosswalk corrections. The audit script is the existing inventory source of truth and writes to stdout; the CSV had not been refreshed after those corrections. Added a regression test that compares the checked-in inventory with generated output while normalizing platform line endings, then regenerated the inventory from the current registry and crosswalk. Two fresh script runs produced identical output; SHA-256 of generated bytes: `f68c0c23f3596e58771d672af9e991e99f0ee77688e0a6e75227797afee0c69b`.

Completeness checks: inventory 947 choice occurrences (945 served, two hidden historical) across 878 served versions; crosswalk matches all 112 type IDs in the handoff at each of three levels (336 unique rows, no duplicate type-level keys or blank core fields). Statuses: 208 candidate, 69 contract gap, 52 not located, six solution gap, one scope decision. All target readiness remains `unassessed`. Assessments have 132 unique records for 115 declared choices; all 12 served SelfReview choices are explicitly assessed, and assessment/inventory references resolve both ways. Finding kinds: 33 scope-only, 47 partial review, 12 SelfReview retention, 30 solution gaps, 10 answer-contract gaps. One target-linked integral choice also retains the separate second-kind scope decision.

The report's aggregate counts and source-provenance wording now match the CSVs. The change is limited to the audit regression, regenerated CSV and English audit record; no generator or learner UI changed. Local verification: focused audit suite 38 passed (including four subtests); Ruff check and format passed for the inventory script/tests; `scripts/pre-push.py --no-db` passed Ruff, format and mypy. Database tests were skipped, not passed. `git diff --check` passed for tracked changes. The test first failed on stale generated content after normalizing line endings, then passed after regeneration. Two fresh inventory runs were byte-identical and matched the regenerated CSV. These checks prove dataset linkage/reproducibility, not type readiness or production behavior. No independent external review, push, PR, hosted Actions, merge or deployment occurred.

Current queue remains #314 Order 1 / In Progress, #315 Order 2 / In Progress, #294 Order 15 / In Progress, and #316 Todo / Order 16. #314's artifact consistency review is complete, but target readiness remains unassessed and its publication/merge requirements are not satisfied. Continue with the remaining #314 acceptance and release steps before #315/#294 and, only after those dependencies are complete, #316. Push approval is still required before any push.
