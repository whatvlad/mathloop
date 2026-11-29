# Implementation workflow and acceptance

> For agentic workers: use the applicable planning/execution skills available in
> your environment. Implement sequentially in small owned batches. Additional
> agents and cross-chat messages require explicit human authorization.

**Goal:** organize Analysis and improve its exercise types without replacing the
existing engine, weakening answer checks, or breaking the rest of MathLoop.

**Architecture:** one educational catalogue; private mapping to existing
families/variants; shared publication rules for all new-generation entry points;
separate preservation of historical code opening.

**Stack:** the existing Python/FastAPI/Pydantic backend and React/TypeScript UI.
No new service, database schema, dependency, or graphical engine is assumed.

**Specification:** [curriculum](02-CURRICULUM-AND-SCOPE.md),
[type matrix](03-TASK-TYPES-AND-LEVELS.md), and
[language/visual rules](05-LANGUAGE-AND-VISUALS.md).

## Two different orders

The curriculum order is the student's recommended learning sequence. GitHub
Project `Order` is the implementation work queue. Do not substitute one for
the other or start an unavailable Issue because its topic appears first here.
Within an authorized phase, work on the smallest coherent change first.

## One shared working style

Both agents use the same accepted source of truth: the current repository
instructions, owned Issue acceptance criteria, approved architecture, this
curriculum/type matrix, and the language/visual/evidence guides. Use the same
definitions of readiness and completion. Personal agent preferences do not
create a second standard.

- Follow existing code naming, module boundaries, formatter/linter settings,
  answer contracts, generator versioning, and test conventions.
- Reuse the same UI components, design tokens, spacing, type/level selectors,
  mathematical terms, color meanings, English copy style, and reveal behavior.
- Apply the same review/fix/recheck cycle and evidence template to both agents'
  work. Neither agent has a permanent frontend/backend role.
- Put a proposed shared contract or material design change in the owned Issue
  before editing its consumers. Coordinate affected owners and get any required
  scope decision; do not quietly introduce a competing catalogue or UI pattern.
- Reference existing decisions instead of copying them into divergent local
  specifications. If sources conflict, resolve the conflict with the accountable
  human and record the outcome in the Issue.

## Mandatory GitHub Issue claim before task edits

This applies to every task: code, generators, UI, tests, documentation, and a
resumed task. Each independent implementation task has an assigned GitHub Issue
or sub-Issue. One Issue has one active implementation agent and one accountable
human. A parent Issue does not reserve a whole subject against other owned tasks.

Use GitHub Issues/comments and the Implementation Queue project for these
notices. They are not GitHub Actions workflows. Do not add a workflow file,
dispatch a CI run, or push code merely to announce that work has started.
The owner's instruction authorizes required coordination comments and status
updates in assigned Issues; it does not authorize unrelated messages.

1. **Read before claiming.** Inspect the current Issue body, latest comments,
   project status/Order, linked PRs, dependencies, existing claims, and the
   expected files/contracts. Check related active Issues for overlapping files.
   Confirm availability with the accountable human as the repository requires;
   do not ask again if that confirmation already covers this exact task.
2. **Publish before editing.** Post a `TASK CLAIM` comment in the assigned Issue
   using the template in the evidence guide. Include a stable agent/session ID,
   accountable human, branch, full base SHA, scope, expected files, dependencies,
   overlap, and UTC start time. The owner must be identifiable even when both
   agents use the same GitHub account.
3. **Update the project.** Set that Issue's project Status to `In Progress`.
   Preserve the queue's Order and do not overwrite another owner's assignment.
   Use actual human GitHub accounts for assignees when the project uses them;
   do not invent GitHub accounts for model names.
4. **Re-read and verify.** Read the Issue/project back after posting. Check for
   another active or simultaneous claim, an ownership change, or an overlapping
   scope. A comment is not an atomic lock. If ownership or overlap conflicts,
   do not edit the conflicting files. Ask the accountable human to assign,
   split, or sequence that part; continue only independent read-only work.
5. **Keep the claim current.** Before expanding to shared files/contracts,
   update the expected-file list and check overlap again. On resumption, read
   the latest shared state and post a `TASK RESUMED` update before further edits.
   Do not assume an old local claim remains exclusive.
6. **Publish transitions.** Update the Issue at meaningful transitions: in
   progress, blocked with a concrete reason, locally verified, in review, or
   handed off. Link the actual branch/commit/PR and local evidence when available.
   Local readiness is not project `Done`; follow the merge/completion rules.
7. **Release explicitly.** Record a handoff/release of the claim and the files
   still affected before another agent takes over. A quiet or old timestamp
   alone is not permission to take an Issue or rewrite its branch. Do not close
   an Issue or set project `Done` before its completion criteria are satisfied.

If the correct Issue is missing, do read-only preparation and agree the Issue
and queue placement with the accountable human before task edits. If GitHub
cannot be read or the claim/status cannot be published and verified, explain
the exact limitation and do not claim exclusivity from a local file. A different
coordination method requires an explicit owner decision. This protocol reduces
collisions; it does not promise that separate chats synchronize automatically.

## Phase A: verify ownership and create a factual inventory

- [ ] Read current `AGENTS.md`, status/workflow/review documents, and the personal
  MathLoop task standard. Use a separate owned worktree/branch from accepted main.
- [ ] Run `git status --short --branch`, `git remote -v`, and
  `git fetch origin --prune`. Record the full base SHA and preserve unrelated work.
- [ ] Inspect Issues, PRs, dependencies, and the Implementation Queue:
  `gh project item-list 1 --owner whatvlad --format json`.
  The queue's `Order` field is authoritative. Confirm Issue availability and the
  accountable human before implementation. If access is missing, ask one
  consolidated question explaining what cannot be determined.
- [ ] Publish the assigned Issue's TASK CLAIM and set project Status to
  `In Progress`. Re-read Issue/project claims, confirm no active overlap, and
  record the claim comment URL before changing task files.
- [ ] Trace every served Analysis topic to its families, versions, current
  difficulty values, variant modes/predicates, weights, and answer contracts.
- [ ] Identify shared versions, historical views, SelfReview, existing plots,
  and ordinary/mixed/next/worksheet generation entry points.
- [ ] Refresh the observed 20 served topics / 878 offered versions / 12
  SelfReview snapshot. Do not encode snapshot counts as permanent runtime rules.

**Acceptance:** a reproducible inventory accounts for the actual base. Ownership,
overlap, and dependencies are known. No content-quality claims are inferred from
version counts. Record the task rationale and evidence before moving on.

## Phase B: approve and classify the curriculum

- [ ] Represent all 13 source points and EXT-TI in the 20-topic route plus review.
- [ ] Map each target type/level to existing families or a specific gap.
- [ ] Record source scope separately from readiness. A variant-level audit row
  includes `generator_version`, `variant_rule`, `current_topic`, `current_levels`,
  `course_id`, `section_id`, `type_id`, `target_level`, `source_ref`, `scope_basis`,
  `readiness`, `decision`, `reason`, and `evidence`.
- [ ] Use actual modes/predicates when one version spans different objectives.
  A single seed is evidence, not a classification rule.
- [ ] Use decisions such as retain, move, split view, add representation, improve,
  or exclude from new issuance. Preserve old code/history access.
- [ ] Retain triple integrals. Review all twelve SelfReview versions individually.
  Keep their mathematical topics; do not present an ungraded task as auto-checked.
- [ ] Mark justified methodological additions explicitly, including the
  second-order ODE bridge, general coordinate changes, and delayed signals.
  Do not attribute them word-for-word to the course cards.
- [ ] Resolve material scope changes with the owner as one concrete table. Do not
  reopen already confirmed preparation, triple-integral, or open-access decisions.

**Acceptance:** every offered variant has a scope/readiness decision and source;
every target type has a coverage or gap record. Duplicate representations do not
inflate random weights. It is acceptable for a type to remain in development.

## Phase C: connect one catalogue to the existing system

Candidate file responsibilities; verify actual paths and interfaces on your base:

| File / group | Responsibility |
|---|---|
| `docs/architecture/analysis-curriculum-audit.csv` | Private-to-runtime audit of versions/variants, decisions, and evidence |
| `backend/app/content/analysis_course.json` | Public IDs, names, order, descriptions, recommended prerequisites, and actual readiness |
| `backend/app/engine/topics/analysis_curriculum.py` | Private family/variant mapping and publication policy |
| `backend/app/engine/catalogue.py` | Minimal precomputed selection metadata where the existing pool needs it |
| `backend/app/engine/practice.py`, `backend/app/api/practice.py`, `backend/app/api/worksheets.py` | Consistent policy across new issuance |
| `backend/app/engine/opening.py`, `backend/app/api/codes.py` | Preserve historical problem opening |
| `frontend/src/data/analysisCourse.ts` | Typed consumption of the shared catalogue, not a second independent list |
| `PracticeSidebar.tsx`, `CurriculumPage.tsx`, `TopicPage.tsx`, `RandomPracticePage.tsx` | Consistent visible names, type selection, and availability |
| `curriculum.ts`, data/API types, existing practice helpers | Remove Analysis-only duplication and retain compatible links/state |

- [ ] Before editing a specific Issue, write a small executable plan with exact
  files, contracts, assertions, and local verification commands. Resolve API
  naming from the actual repository; this phase plan is not a new API specification.
- [ ] Write meaningful failing checks for the changed behavior, then make the
  smallest change that satisfies them. Avoid tests that just restate an array.
- [ ] Apply eligibility in ordinary practice, mixed practice, Generate next,
  and worksheets. Compute available levels/capacity after filtering.
- [ ] Share the catalogue across the sidebar, overview, type selector, and random
  practice. Keep algebra, geometry, and probability routes usable.
- [ ] Make all published choices accessible without prior solves, score, or
  history. A recommendation must not become a route/API restriction.
- [ ] Give a clear empty/not-ready result. Do not substitute a different type
  or use uncontrolled on-demand generation as a fallback.
- [ ] Keep old problem opening separate. Existing `ENGINE_TOPICS` participates
  in historical views and code validation; blindly removing topics or flipping
  `served=False` can break permanent codes.
- [ ] Keep versions, seeds, predicates, answers, and future solution data private.
  Do not execute strings from an audit file or request as code.

**Acceptance:** one consistent catalogue and server policy; no progress gates;
old links/codes/history work; no loss of other subject areas. Phase C does not
require all 112 target types to be implemented.

## Phase D: improve exercise families in small batches

After the first-stage catalogue acceptance, use separate owned tasks for two to
four related families at a time, subject to queue dependencies.

- [ ] Start from the existing family. Record its current limitations before
  changing it. Add a version only when the mathematical contract changes.
- [ ] Fill the exercise contract in the evidence template for each type/level.
- [ ] Vary meaningful structures and cases, not only coefficients. Validate
  domains and solvability; use bounded candidate rejection/retry. Keep diagnostic
  failures private and give the learner a clear retry state if the pool fails.
- [ ] Check the entire requested answer, including all components, branches,
  endpoints, constants, and initial data where applicable.
- [ ] Give a complete solution from the given data to the result. Include every
  significant transformation, its relevant rule, and why the method applies.
- [ ] Use the English copy/visual guide. Reveal solutions only on request through
  the authorized flow. Extend existing components instead of duplicating them.
- [ ] Independently verify representative diverse cases and critical boundary
  cases. Exercise equivalent, wrong, incomplete, and invalid answers.
- [ ] Inspect the full browser flow, not only unit tests: choose, generate,
  answer, check, reveal, save/reopen, reload, and next exercise where applicable.

**Acceptance:** the published type/level meets all requirements. A gap remains
unpublished with a concrete follow-up if it cannot be corrected in this batch.
Do not label a mathematically incomplete solution ready to meet a schedule.

## Required cycle after every meaningful batch

Use the following loop during A-C and for every family batch in D:

1. **State the goal and alternatives.** Choose a concrete result and measurable
   acceptance criteria. Identify realistic options and the simplest adequate one.
2. **Mathematics and teaching review.** Examine it as a doctoral-level
   mathematician teaching a first-year student. Check assumptions, domains, exact
   conclusions, all cases, derivations, prerequisites, and meaningful difficulty.
3. **Senior UI/UX review.** Check one clear goal per card, English copy, answer
   input, revealed steps, visual correspondences, axes, mobile layout, keyboard
   access, contrast, theme consistency, and freely selectable published choices.
4. **Senior DevOps review.** Check compatibility, version/history stability,
   runtime bounds, worker behavior, API/data privacy, dependencies, local build,
   environment assumptions, and recovery/rollback implications. Apply ordinary
   maintainable code design as part of implementation; do not add infrastructure
   merely to demonstrate this perspective.
5. **Fix and recheck.** Correct findings, rerun the affected checks, and inspect
   the affected UI. Record the iteration, evidence, and any residual limitation.
6. **Report the choice.** Explain why this is the best-supported option for this
   task's constraints, how the implementation serves it, and who/what corroborates
   that conclusion independently. Distinguish observed facts from inference.
7. **Close the batch only when criteria hold.** Repeat the loop while a blocking
   defect remains. Do not keep iterating for arbitrary cosmetic novelty once
   the checks pass. Unresolved out-of-scope issues get specific follow-ups and
   an honest readiness/release status.

One agent applying three perspectives is still one self-review. Do not describe
it as three independent experts. An additional agent is also not automatically
an external expert, and requires human authorization under the repository rules.

## Independent corroboration and the word "best"

For each work task and type/level change, use the evidence template. Address both
the mathematical method and the code implementation. Reference shared decisions
where appropriate, but record the task-specific reason and limitation.

| Claim | Appropriate corroboration | What does not prove it |
|---|---|---|
| A method is mathematically valid | A theorem with its hypotheses; independent derivation; substitution/differentiation; a relevant qualified reviewer | A course page merely listing the topic |
| Generated answers are correct | Independent checks on diverse and boundary cases, plus a reason the family construction is valid | Samples alone as proof of all possible inputs |
| The implementation is correct | Behavior tests, replay/compatibility checks, types/build, actual UI flow, independent code review if obtained | The same function computing its own expected result |
| The teaching is clear | Review by a calculus instructor; observed attempts by representative first-year students | The author saying it seems easy |
| The UI works well | Keyboard/mobile/theme checks; accessibility review; student task observations | A screenshot alone |
| Runtime/release behavior is safe | Measured local limits, isolation and privacy checks, an operations review, a verified recovery plan | A green build alone |

Name actual people/reviews only if they occurred and can be referenced. Otherwise
state the relevant source/check and name the kind of reviewer who could validate
the remaining claim. Lack of a human review must remain explicit. Do not contact
anyone, send work, or spawn reviewers without the needed instruction.

Say "best supported under these constraints" and show trade-offs. Do not promise
a universally optimal method or implementation. Put engineering comparisons and
reviewer evidence in development records, not in the student's exercise flow.
Within each revealed mathematical solution, explain why the selected method
applies and helps solve that particular instance.

## Phase E: local verification and readiness review

Minimum risk-based checks for affected flows:

- Source coverage/order, unique IDs, no unmapped offered variants, EXT-TI retained.
- A new student and a student with history have the same published choices.
  A direct link to a later topic/type/level does not need prior solves.
- Definite/indefinite, numeric/power series, function graph/triple integral,
  SelfReview/checked computation, and historical/new-code boundaries stay distinct.
- Ordinary/mixed/next/worksheet selection follows the same actual policy.
- Full/equivalent answers pass; incomplete/wrong/invalid answers do not.
- Private data is absent before authorized reveal. Reload and code reopening work.
- Mobile/desktop, light/dark themes, keyboard access, axes, and 2D/3D state work.
- Relevant backend/frontend tests, lint, format, types, and build pass locally.

Use current README commands and actual test names on the receiving branch.
Run the narrowest meaningful tests first. Local generator sweeps normally cap
at 50 seeds; reserve `MATHLOOP_SEEDS=1000` for a justified final check.
Run workers/database checks locally in the appropriate Linux environment.
Use a native Linux filesystem if mounted-path latency affects a hard time limit.
Compare unrelated failures against the base; report skips and limits accurately.
Before a future first push, run `python scripts/pre-push.py` as required by the
repository and report a database skip explicitly if it occurs.

## Phase F: owner review and any later release

This package authorizes no push, deployment, GitHub Actions run, or production
change. The owner's current preference is local verification without GitHub
Actions. Prepare the actual diff and evidence before asking for a future push.
Every push, including follow-ups, needs the required owner approval.

Report states separately: planned, in progress, locally verified, submitted,
merged, and live-verified. Do not call local readiness repository "Done".
Follow the active repository merge/Issue/project completion rules. If its
default hosted-CI gate conflicts with an owner-approved no-Actions release,
document and resolve the release policy with the accountable human before
publication; do not silently bypass checks or invent a passing CI run.

Only after an actually authorized merge perform the repository's Issue/project
completion steps, including the current `scripts/finish-issue.py` workflow.
Only after an authorized deployment report the exact release and verified site.

## Useful tools and skills

Discover the capabilities actually available to the receiving agent. Use all
that materially improve this task: repository search, source-index tools, GitHub
read access, official references, PDF extraction/rendering, independent symbolic
or numerical checks, existing tests, browser inspection, accessibility checks,
and architecture/design/debugging/review skills as applicable.

Read applicable skills before use. Prefer a sufficient connector/API/CLI to
screen automation. Use `rg` for ordinary code search; use optional Graphify only
for a question it helps answer, never as a runtime dependency. Prefer code-native
plots for mathematical geometry; do not use generated raster art as the source
of numerical truth. Do not install new tools or libraries merely because they
exist. Batch independent reads/checks where useful, keep dependent edits serial,
and keep evidence concise. Tool use never expands permissions or ownership.

## First-stage completion criteria

- [ ] All source points and the approved extension have clear visible places.
- [ ] Every currently offered variant has a documented scope/readiness decision.
- [ ] All target matrix rows have actual coverage or a specific recorded gap.
- [ ] One catalogue serves all Analysis selection screens and issuance paths.
- [ ] Published choices are open immediately; recommendations are advisory.
- [ ] Historical codes/history and other subject areas remain functional.
- [ ] Required local checks and representative UI review have evidence.
- [ ] Every implementation task has rationale, corroboration, and review records.
- [ ] Both agents use the same accepted style and contracts. Each task has a
  published Issue claim, current status, and a verified ownership/overlap check.
- [ ] Remaining content work is split into concrete, ordered, owned follow-ups.
- [ ] The handoff states the actual local/remote/release status without ambiguity.
