# HANDOFF: Mathematical Analysis curriculum and delivery process

Agent: Codex, transferring a local planning package through the human owner.

Accountable human: Bohdan for this request. Vlad must confirm the accountable
human and implementation owner for the receiving Issue.

Issue / PR: No implementation Issue claimed and no PR created for this package.

Branch: `codex/analysis-curriculum-plan`

Base commit: `e0585cdf32339509deeda616492bbd8312dbe4cd`

Head commit: `e0585cdf32339509deeda616492bbd8312dbe4cd`

Observed origin/main: `e0585cdf32339509deeda616492bbd8312dbe4cd`, after fetching
on 2026-11-13. Recheck this on receipt; it is not a permanent deployment claim.

Repository: the observed origin is `https://github.com/whatvlad/practiceloop.git`.
Earlier repository links can use the `whatvlad/mathloop` name. Verify the actual
remote; do not create or assume a second application.

Current status: Local documentation prepared. Application implementation,
curriculum rollout, push, and deployment have not started for this plan.

## Scope

Transfer a self-contained English plan for reorganizing Analysis and then
improving its existing exercise families. Retain preparation and triple
integrals. Keep all published content selectable without progress gates.
Preserve the site's other subjects, history, and permanent problem codes.

The full goal, target types, and acceptance process are in this package.
No details from the earlier chat are required to understand them.

## Files changed

This package lives at `docs/agents/handoffs/2026-11-13-analysis/` and consists of
eight numbered Markdown files. The shareable ZIP adds two unchanged source PDFs
and a checksum manifest. The source PDFs and ZIP are local delivery artifacts,
not new application or runtime dependencies.

Three earlier local draft files also exist:

- `docs/superpowers/specs/2026-11-13-analysis-curriculum-design.md`
- `docs/superpowers/specs/2026-11-13-analysis-topic-types-and-levels.md`
- `docs/superpowers/plans/2026-11-13-analysis-curriculum-stage-1.md`

They are the Russian planning provenance. This package carries the English
working specification and the newer language/process requirements. Do not use
an older instruction to remove triple integrals or lock topics by progress.

## Completed work

- Identified the two course cards and recorded their real course order.
- Audited the current catalogue structure at the base commit.
- Defined 20 subject topics plus a mixed-review mode.
- Specified 112 target types, with three difficulty descriptions each.
- Defined a shared-catalogue approach over the current engine.
- Defined the iterative quality cycle and independent-evidence requirements.
- Defined English product copy and owner-language communication separately.
- Added the approximately 80% STE-inspired writing and visual rules.
- Added the owner's requirement for a shared agent style and a published
  GitHub Issue claim before starting or resuming task edits, with overlap checks.

## Verification commands and exact results

See [07-VERIFICATION.md](07-VERIFICATION.md) for the delivery checks and their
observed results. Do not treat package validation as application testing.

Read-only repository checks observed during preparation:

| Command | Observed result |
|---|---|
| `git fetch origin --prune` | Exit 0 |
| `git rev-parse HEAD` | Full head SHA shown above |
| `git rev-parse origin/main` | Same SHA as HEAD |
| `git rev-list --left-right --count HEAD...origin/main` | `0 0` |
| `gh issue list --limit 20 --search 'analysis in:title' --json number,title,state,url` | `[]`; a narrow title search, not a complete queue audit |
| `gh pr list --state open --limit 20 --json number,title,headRefName,url` | `[]` |

Checks not run and why: No application tests, production checks, or hosted CI
were run for this documentation-only handoff. The implementation queue order
has not been assigned by this package. No future Issue ownership is implied.

## Open findings and risks

- Existing versions are not the same thing as approved exercise types.
- Full mathematical/readiness review of all 878 offered versions is pending.
- Twelve SelfReview versions need individual decisions and cannot silently
  become automatically checked computational tasks.
- Existing Analysis test failures were reported during earlier work. Reproduce
  on the actual base and distinguish old failures from new regressions.
- Some narrow worker time limits behaved differently on Windows-mounted WSL
  paths. Verify on a native Linux filesystem when this affects measurements.
- All 112 type descriptions are targets, not a report of implemented coverage.
- No independent professor, student, accessibility, or operations review is
  claimed. Sources and reproducible checks have specific, limited evidential roles.

## Dependencies and potential overlap

Read `AGENTS.md`, `docs/agents/STATUS.md`, `docs/agents/WORKFLOW.md`, and the
current personal MathLoop task standard when available. Read the project
handoff/review protocol. The package includes the essential exercise rules for
portability, but it does not replace current repository ownership rules.

Shared catalogue/API files, the sidebar, curriculum overview, random practice,
worksheets, answer contracts, and permanent-code opening can overlap other work.
Check ownership before editing. Handle shared migrations and lockfiles serially.

## Uncommitted changes and recovery

The eight package documents and three earlier draft documents are local-only
and uncommitted at delivery. An unrelated untracked `.playwright-mcp/` directory
was present before this handoff. Preserve it. Do not clean the worktree blindly.

No commits or remote branches contain this new package yet. The ZIP is the
portable transfer. The receiving agent must not assume access to this computer,
local `.local/` scripts, SSH keys, browser sessions, or previous credentials.

Review status: Self-review from the required perspectives; no independent sign-off.

Merge status: Not submitted, not merged.

## Next concrete action

Read the package, fetch and inspect current repository state, inspect the
Implementation Queue by its `Order` field, and check ownership/dependencies.
Present the concrete first-phase scope and obtain the accountable human's
Issue-availability confirmation. Publish the required Issue claim, update project
status, and re-read active claims before editing. Then execute Phase A.
Do useful read-only investigation before asking for information already in the repo.

## Message for the other agent

> The owner wants a curriculum and exercise-quality improvement, not a new
> generator platform. Preserve preparation and triple integrals. Follow the
> explicit topic order, but keep every published type and level freely selectable.
> Start with audit and grouping. Reuse and improve existing families in later
> small batches. Iterate mathematics/teaching, UI/UX, and DevOps reviews, with
> specific reasons, local evidence, and honest independent corroboration for
> every task. All product text stays English in the specified STE-inspired style.
> Use the same accepted style as the other agent. Publish a TASK CLAIM in the
> assigned Issue before editing, update project status, and re-read active claims.
> Talk to your owner in their preferred language. Required Issue coordination is
> authorized for assigned work; push, deployment, direct cross-chat messaging,
> and additional agents are not authorized by this handoff.
