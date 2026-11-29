# Analysis Curriculum Audit Implementation Plan

> Execution is inline. Additional agents and direct cross-chat messages are not authorized.

**Goal:** Build a factual, reproducible audit and classification for Issue #314 before any runtime or navigation changes.

**Architecture:** Reuse the existing topic registry and source index as read-only evidence. Inventory each declared topic/level/generator choice and preserve its predicate and source-index links. Classify target types and levels separately; an unreviewed candidate is not a ready exercise.

**Tech stack:** Python 3.12, existing backend registry and source-index data, CSV and Markdown documentation.

**Spec:** docs/agents/handoffs/2026-11-13-analysis/00-START-HERE.md through 07-VERIFICATION.md.

**Current focus:** The owner directed topic-by-topic work. Continue only with Topic 01, functions, logic and elementary transformations. Earlier cross-topic notes remain historical evidence; do not expand other topics during this batch. Resumption notice: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6874003167.

## Global constraints

- Base: e0585cdf32339509deeda616492bbd8312dbe4cd; Issue #314 claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6865856377.
- Read existing application and source-index files; do not change runtime code, original source assets, shared contracts or other subjects.
- Keep the target matrix distinct from implementation, source scope distinct from readiness, and historical opening distinct from new issuance.
- Preserve preparation, triple integrals, permanent codes and open access to all published choices.
- Do not start Actions, push or deploy. Publish Issue coordination updates only.
- Do not infer a complete mathematical review or independent human approval from a generator count or source-index status.

## Review focus

1. A generator shared by two topics or levels must keep both choice records.
2. A predicate or internal template can split one generator into distinct mathematical objectives; inventory must make unresolved splits visible.
3. Historical hidden views and SelfReview answers must not be mistaken for ordinary checked practice.
4. Target levels require different reasoning and full answer contracts; legacy levels 1–5 cannot be mechanically relabelled.
5. Unmapped source scope and unverified correctness must remain explicit; no unresolved row may become ready by default.

## Task 1: Preserve inputs and establish baseline

**Files:** Copy the eight supplied Markdown handoff files into docs/agents/handoffs/2026-11-13-analysis/; maintain docs/agents/handoffs/2026-11-13-analysis-progress.md.

- [x] Verify the Issue claim, project order and active overlap after claiming.
- [x] Copy the eight Markdown files and compare their SHA-256 hashes to the supplied copies.
- [x] Run a narrow existing Analysis baseline check and record the result and environment; exact reproduction details remain to consolidate in the final handoff.

## Task 2: Inventory declared choices without inferring readiness

**Files:** scripts/audit_analysis_curriculum.py, scripts/tests/test_audit_analysis_curriculum.py, docs/architecture/analysis_curriculum_inventory.csv.

**Interfaces:** The inventory consumes existing Topic choices, registered generator metadata and the existing source index. It emits one record per declared choice, including topic, legacy difficulty, generator version, predicate, source references, answer metadata and an explicit unassessed status. A generator's internal variants remain unresolved until inspected.

- [x] Write meaningful tests for shared-version preservation, predicate representation, source-index provenance and unassessed readiness; watch new behavior checks fail first.
- [x] Implement the non-runtime inventory tool; run the tests and generate the CSV from the exact base.
- [x] Compare topic counts, distinct versions, shared bounded-integral choices and all twelve SelfReview entries with the existing registry. This does not certify all parameter variants.

## Task 3: Classify curriculum targets

**Files:** docs/architecture/analysis_curriculum_target_coverage.csv and docs/architecture/ANALYSIS_CURRICULUM_AUDIT.md.

- [x] Record every target type and each of its three stated levels, programme or extension basis, source-family candidates, evidence and an initial unresolved gap or supported finding.
- [ ] Continue inspecting actual source families, answer contracts and internal modes in small topic batches; the initial mappings are not exhaustive variant reviews.
- [x] Record the twelve SelfReview versions separately, triple-integral coordinate limitations, shared versions and historical views.
- [x] Trace ordinary, mixed, next-problem and worksheet issuance and the corresponding UI entry points. Record the observed boundaries and unverified browser behavior.

### Topic 01 focus after owner direction

- [x] Audit type 01.01's existing logic contracts, visible input and three target-level gaps; record a proposed bounded table-answer direction without changing runtime code.
- [ ] Finish type 01.02's domain families and level fit. All twelve elementary domain templates and the legacy endpoint choice have assessments; other families and piecewise cases need review, and the current set contract cannot check symbolic parameter endpoints.
- [ ] Finish type 01.03 source review. Two inverse tuples check the original range as inverse domain, but not as a standalone exercise; a prospective piecewise case and an independent endpoint-attainment regression are documented.
- [ ] Finish type 01.04 source review. The legacy and all four AM1/8 elementary choices have bounded assessments; a three-function example and its remaining contract/selection gap are documented.
- [ ] Finish type 01.05 source and readiness review. Six indexed elementary inverses and the legacy affine choice have bounded assessments; level placement, full solutions and authenticated interaction remain open.
- [ ] Finish type 01.06 source review. Three AM1/10 families are served in Algebra; two Analysis exponential choices and the periodic two-branch candidate have bounded assessments. Preserve Algebra access and the explicit canonical-input limitation.
- [ ] Finish type 01.07 source and readiness review. Algebra rational/squared-factor choices and Analysis logarithmic/periodic choices have bounded checks; symbolic parameter classification and selection remain open.
- [ ] Finish type 01.08 graph-contract review. Eight SelfReview choices have bounded mathematical checks; checked drawing, two-operation mode, detailed steps and accessible coordinates remain open.
- [ ] Finish type 01.09 source and readiness review. The legacy choice and six newer parity variants have bounded assessments; the both-even-and-odd zero function and a symbolic or piecewise level need an explicit future contract.
- [x] Record an initial evidence-based assessment for each of the nine Topic 01 types; this is not an exhaustive review of every choice or a readiness decision.
- [ ] Review all nine Topic 01 types and their three target levels against the remaining exact offered families, modes, answer contracts and source evidence.
- [ ] Record preparation material and SelfReview separately; preserve existing access, historical codes and other subjects.
- [ ] Check representative mathematics, equivalent/wrong/invalid answers, solutions and the available UI without treating samples as full readiness proof.
- [ ] Identify a concrete, separately coordinated catalogue/navigation or generator task only after the audit evidence and file-ownership checks support it.

### Initial Topic 01 navigation proposal

The local audit-only [visual mockup](../../agents/handoffs/2026-11-13-analysis-topic-01-preview.html)
illustrates this proposal. It is not connected to the application and cannot
start exercises. It uses the current site styles and shows no type or level as
implemented merely because the target list names it.

The current curriculum mixes functions with sequences and presents several
preparation areas separately. A small first slice can put the Topic 01 route
and its preparation material in the recommended order, retain links to the
existing practice areas and describe those links as mixed pools where that is
what they actually generate. Expected candidates are
`frontend/src/data/curriculum.ts`, `frontend/src/pages/CurriculumPage.tsx`
and the corresponding curriculum page tests. Inspect the sidebar and route
tests before finalizing the file list. Preserve other subjects, later topics,
the triple-integral link and legacy URLs. The new group must not promise a
specific type or level when its destination draws from a mixed pool. No
progress-based prerequisite gates may be introduced.

One reviewable draft of the group is:

```text
Functions, logic and elementary transformations
  Logic and propositions                    [Practice]
  Functions and sequences                   [Practice]
  Exponential and logarithmic equations     [Practice]
  Trigonometric functions and equations     [Practice]
```

These are the four actual served Analysis topic titles at the recorded base.
The links lead to their current topic pools, and the functions pool also
contains sequence exercises. The page must state that those are pools, not
claim that each 01.01–01.09 target or each target level is separately
selectable. Their present legacy difficulty sets are respectively 1–4, 1–5,
1–4 and 1–5; they are not evidence for the three target levels. Verify the
actual catalogue and access again at implementation time. Keep the existing
sequence route elsewhere so this presentation does not make sequence practice
look like a prerequisite or remove it from its existing location.

For a subsequent direct-selection slice, the present API exposes topic and
legacy difficulty, and limits `exerciseMode` to existing subject-specific
values. The UI also validates those values. A real selection for a particular
Analysis type/level may therefore need coordinated edits to the shared
catalogue, practice engine/API, `frontend/src/data/practice.ts`,
`frontend/src/pages/TopicPage.tsx`, tests and replay/worksheet paths. Do not
map the old 1–5 scale mechanically onto target levels 1–3, advertise missing
levels as implemented, duplicate private answers, alter old codes or change
other subjects' selection. The scope, specific family and version, stable
selection representation and generated-parameter/replay rules need a separate
Issue or authorized scope amendment and a new overlap check. #294 remains In
Progress on shared production selection and #232 coordinates Analysis families.

The navigation-only alternative is smaller and preserves current generation;
it does not satisfy direct type/level selection by itself. A visual relabel of
the existing mixed pool as nine individually selectable types would misstate
what is implemented. A separate generator platform would duplicate contracts
and threaten history. The next owned implementation should extend the existing
system incrementally and verify the actual generated goal, no progress locks,
existing routes, access, privacy, keyboard behavior and 390 px/desktop layouts.

### Claimed first Topic 01 public tree slice

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6903844563.
The owner requested the Algebra-style tree and immediate execution. Use the
existing `details` / `summary` / list markup and the same data shape as Algebra
on the public curriculum page. A different worktree has uncommitted changes in
`PracticeSidebar.tsx`; the signed-in tree is excluded until ownership is
resolved. Do not modify it or that worktree.

1. [x] Add a behavior test for the Analysis group. After choosing Mathematical
   Analysis, the first group contains links for the four served Topic 01
   topics with their original slugs. The existing Functions and sequences
   route occurs once; triple integrals and other existing Analysis links remain
   reachable. Existing Algebra and Probability tests must continue to pass.
2. [x] Run the focused test and observe the missing group fail. Add
   `frontend/src/data/analysisGroups.ts` with the four verified existing topic
   entries and use it on `CurriculumPage.tsx` with the same markup as Algebra.
   Move the existing combined Functions and sequences link out of its old
   presentation rather than duplicate it. Keep other Analysis sections in
   their current order and describe combined pools honestly.
3. [x] Re-run the focused tests and the existing page checks. Inspect the actual
   page at 390 px and desktop, including expansion and keyboard behavior.
   Record mathematical scope, UX and operational review, exact verification,
   unverified signed-in flow and next action. Preserve original task codes,
   generated mathematics, API/answer privacy and all other subjects.

The public slice uses four existing topic routes, not the unimplemented target
type selector. After moving the Functions and sequences link, the remaining
section heading is updated to describe its actual limits and differential
calculus entries; a test for that UI review finding failed before the fix and
passed afterwards. The guest link stores the selected topic before redirecting
to sign-in. A sanitized static build has no backend or local-preview endpoint;
it is for visual review, not a full authenticated practice test. No independent
reviewer has approved the change. Await the owner's answer about the occupied
signed-in sidebar file before expanding this claim.

### Prospective 01.01 generator scope — not claimed

The current audit Issue excludes these files. Before changing any of them,
confirm the responsible Issue and current ownership, particularly #294's
shared catalogue, API and test overlap; publish the claim and re-read shared
state. Keep the implementation in the existing engine and UI.

- Backend generator/registry: inspect `backend/app/engine/generators/elementary.py`, `_elementary_logic.py`, topic selection and code allocation. Preserve old versions and add an immutable version for a changed answer contract.
- Backend answer/input: extend the existing logic answer and bounded computational contract/parser in `backend/app/engine/answers/logic.py` and `backend/app/math_input/`; keep truth values and counterexamples private until reveal. Retain the existing string attempt and history contracts unless a separately reviewed change is necessary.
- Frontend: extend the existing descriptor parsing, structured answer component and solution rendering in `frontend/src/data/` and `frontend/src/components/`. Use semantic labelled cells, keyboard interaction and blank initial values; reuse existing tokens and components.
- Selection: coordinate the Analysis type selector and three published levels with the existing catalogue, `TopicPage`, ordinary/mixed/next and worksheet paths. Do not gate by solved counts; preserve other subjects and old links.
- Tests: first demonstrate failure for a complete table request. Independently verify all rows, equivalent and non-equivalent comparisons, every valid counter-assignment, wrong/incomplete/malformed cells, bounds and privacy; then test old-code replay, saved answers, worksheet and authenticated browser flows. Check phone-sized and desktop layouts, keyboard use and Linux worker limits.

The existing generic tuple and formula-answer alternatives do not supply a
complete, clearly editable two-column comparison table with a conditional
counterexample within their current bounds. A narrowly bounded table contract
reuses the existing engine, parser and API instead of creating a second system.
The precise schema, file list and remaining review evidence are implementation
decisions, not an approval to edit shared files.

## Task 3a: Preserve specific findings without overstating readiness

**Files:** `docs/architecture/analysis_curriculum_assessments.csv` and the claimed inventory, report, crosswalk, script, tests and handoff. Claim addendum: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6870571161.

- [x] Record exact-choice findings for the initial solution gaps, ODE contract gaps and twelve SelfReview decisions; preserve current access.
- [x] Join assessment references by topic, legacy difficulty and version, with behavior checks and a reproducible inventory.
- [ ] Extend the assessment only when specific variants and contracts have been examined; an empty reference is not a pass.

## Task 4: Review and hand off

**Files:** Update the audit report and progress handoff.

- [ ] Review the evidence from mathematical/teaching, UI/UX and DevOps perspectives. Record each actual finding, correction or explicit remaining gap.
- [ ] Run relevant local checks and inspect representative UI flows when the environment supports them. Distinguish skips, baseline failures and self-review from independent approval.
- [ ] Verify the complete diff, update the English handoff and publish an Issue status update with exact evidence and next action.
- [ ] Request publication approval only for a concrete locally reviewed diff; keep the Issue In Progress until repository completion requirements are met.

### Claimed first trigonometry solution presentation

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6922796119.
The owner clarified that the concern is long individual steps under
Trigonometric functions and equations. Start with the single current Basic
family `elementary-inverse-trig-values-v1` and both its sum and quotient forms.
Do not change other families, the generator, the answer contract or codes.

1. [x] Write failing tests that require separate principal-value evaluations,
   substitution, arithmetic and result, with expandable general rules. Cover
   all six inverse-sine inputs, all arccosine inputs, zero and negative angles,
   and both expression shapes. Check each transformation independently.
2. [x] Add a bounded reveal-time explanation helper for this exact frozen
   version and reuse the existing step/rule rendering. Keep stored private
   steps, historical replay and other versions intact. Adapt the isolated local
   preview to call the same helper only after solution reveal.
3. [x] Verify correct and wrong answers, public response privacy, replay and
   affected existing tests. Inspect Basic trigonometry on mobile and desktop,
   with keyboard expansion and no page overflow. Correct any findings and
   document the exact scope, evidence, unverified areas and next action.

The first phone review exposed invalid KaTeX in a rule and then a long rule
that needed horizontal scrolling. A focused assertion failed for each finding;
the rule was shortened and the displayed sum was split across lines. A final
common-denominator check also removed redundant `1` coefficients. The preview
uses the same bounded-fraction helper as the normal reveal path. Only the Basic
inverse-trigonometric value family has the revised explanation; other levels
and families remain to be addressed in later separately coordinated batches.

### Claimed next trigonometry solution: reduction of squares

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6923473441.
Apply the owner-confirmed presentation to `elementary-trig-linearization-square-v1`
at existing level 2. Use the appropriate power-reduction identity for sine or
cosine; show substitution, distribution and combined constants separately.
Keep the frozen generator, answer, code and stored steps unchanged.

1. [x] Add failing tests for both signs, all coefficient values and the
   complete ordered explanation, expandable identity and unchanged replay.
2. [x] Implement bounded reveal-time formatting and integrate it with the
   existing solution renderer. Add a direct selector for this existing family
   only in the isolated local preview, retaining mixed practice as the default.
3. [x] Independently check exact identities and answer outcomes, run focused
   tests and render the formulas. Inspect the preview at phone and desktop sizes,
   including keyboard details, privacy and compatibility with other families.
   Record source, review findings, evidence and remaining trigonometry work.

The teaching review found that the generic identity introduced `u` without
explicitly identifying the given angle. A focused test failed before adding a
separate short `u = ...` step. Existing Basic trigonometry remains available;
the level-2 selector provides the new reviewed family and keeps mixed practice.

### Claimed square-root domain with a parabola

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6925124926.
The owner supplied a parabola/inequality reference and asked for clear visual
explanations inspired by 3Blue1Brown. Work on the existing
`elementary-domain-exponential-root-v1` family at current level 3 only.

1. [x] Check that the existing family's domain is the closed interval between
   the two zeros of its downward-opening radicand; cover every parameter pair.
2. [x] Add short reveal-time steps, expandable rules and a bounded plot2d graph
   with labeled axes, a nonnegative arc, an interval and filled endpoints.
   Keep the frozen generator, answers, codes and stored solutions unchanged.
3. [x] Extend the existing plot contract with optional, validated layer tones;
   preserve legacy diagrams and add this family to the isolated preview selector.
4. [x] Check correct/incorrect interval input, privacy, replay, plot limits,
   prior families and keyboard interaction. Inspect light/dark desktop and phone
   layouts; fix the small mobile plot and overflowing formula found in review.
   Record independent calculations, sources, alternatives and open gaps in the
   Analysis progress handoff.

This family has exactly two distinct included endpoints. Other inequality and
domain cases, including strict bounds, zero-discriminant and no-root cases,
have not been revised in this visual batch. Recheck ownership before the next
topic/family; no push, Actions or deployment is authorized.

### Claimed domain region on a number line

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6925510317.
The owner clarified that the intended visual standard is the solution set or
domain itself; a quadratic and its parabola are only one possible example.
Use the representation appropriate to the dimension and problem. Continue with
the existing `elementary-domain-root-quotient-v1` family at current level 3.

1. [x] Record the general visual direction in the shared content style without
   asserting that every existing family already follows it.
2. [x] Independently check the numerator and denominator conditions and their
   half-open intersection for every supported parameter pair; add focused tests.
3. [x] Extend the existing bounded plot renderer with an optional number-line
   layout, short solution steps and explicitly open/closed endpoints. Preserve
   existing graphs, old codes, stored steps, answers and archive behavior.
4. [x] Add the single family to the isolated local selector, test answer and
   privacy paths, and inspect phone and desktop views, themes and keyboard use.
   Document sources, alternatives, evidence and remaining limitations.

Two- and three-dimensional region rendering is a future application of the
owner's direction; it is not implemented by this number-line batch. Recheck
Issue and file ownership before the next family. No push or deployment was
authorized.

### Claimed logarithm domain with two rays

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6930684851.
Continue the same domain topic with the existing
`elementary-domain-log-ratio-v1` family at current level 4. Show the positive
logarithm argument, excluded numerator/denominator zeros, both sign cases, and
the resulting two unbounded intervals on the existing number line.

1. [x] Add focused tests for all parameter pairs, exact endpoints, both signs,
   outward arrows, answer checking and old-code replay.
2. [x] Add short reveal-time steps and two open rays, using the current bounded
   plot format. Match each ray's arrowhead color to its semantic layer.
3. [x] Add this single family to the isolated level-4 preview selector while
   keeping the earlier examples and mixed practice.
4. [x] Run local mathematical, interface and operational checks; inspect the
   tailnet preview on phone and desktop. Fix a long mobile rule and record the
   precise evidence and remaining gaps in the English handoff.

Other domain and inequality families remain to be assessed individually.
Recheck shared ownership before further scope. No push, Actions or deployment
was authorized.

### Claimed hatching for solution intervals

Claim: https://github.com/whatvlad/mathloop/issues/314#issuecomment-6931030441.
The owner supplied a sketch with diagonal hatching over allowed number-line
regions and different endpoint inclusion. Apply that representation to the
already implemented number-line examples, without changing their mathematics.

1. [x] Add focused checks that the hatch follows each domain path, excludes
   the gap between disjoint rays and toggles with its corresponding layer.
2. [x] Draw a bounded SVG hatch strip above the existing number line, retaining
   open/closed endpoints, arrowheads, labels and the text explanation. Keep
   legacy and two-dimensional plot rendering unchanged.
3. [x] Inspect the actual local examples at phone and desktop sizes in light and
   dark themes, including privacy and keyboard controls. Run focused frontend
   and existing domain/replay/privacy checks; record limitations and next action.

The strip denotes one-dimensional x-values, not an extra spatial dimension.
This batch does not implement shading for general 2D/3D domains or update all
other exercise families. No push, Actions or deployment was authorized.
