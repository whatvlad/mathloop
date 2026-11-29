# Task, exercise, and review records

Use concise records. Store them with the owned Issue/branch documentation.
Each implementation task and each changed exercise type/level needs a traceable
record. A shared decision can be referenced; explain the specific application.
For each generated instance, the revealed solution still explains why its
mathematical steps apply. Do not expose private review internals to the student.

## Required Issue start notice

Publish this in the assigned GitHub Issue before editing any task files.
Then set project Status to `In Progress` and read Issue/project state back to
check for conflicting or simultaneous claims. This is shared coordination,
not a GitHub Actions job and not a push.

```text
TASK CLAIM
Agent / stable session ID:
Accountable human:
Issue / sub-Issue URL:
Branch:
Full base commit:
UTC start time:
Scope and acceptance criteria:
Expected files / shared contracts:
Explicit exclusions:
Dependencies and active related Issues:
Overlap check and existing ownership confirmation:
Shared style/specification references:
Status: claimed / in progress
Next concrete action:
```

For later notices use `TASK RESUMED`, `TASK UPDATE`, or `TASK HANDOFF`, with the
current scope/files, status, evidence, and receiving owner when relevant.
Record the actual claim comment URL in the task record below. Re-read ownership
before resumed edits or scope expansion. Resolve conflicting claims with the
accountable human; a posted comment alone does not establish exclusive access.
Never include credentials or hidden student-answer data in a public Issue.

## Task decision and corroboration

```text
Task / Issue:
Accountable human / implementing agent:
Base SHA / branch / affected type IDs and levels:
Issue claim comment URL / UTC time / verified current ownership:
Expected files / overlap check / shared style references:
Goal and concrete acceptance criteria:

Existing behavior and evidence:
Options considered and actual trade-offs:
Selected mathematical method and why it fits:
Selected implementation and why it is the best-supported option here:
What is reused; what changes; compatibility effect:

External source and exact supporting theorem/section/reference:
Independent derivation or verification method:
Actual reviewer / review link, if one exists:
Who could validate the remaining claim (role; not invented approval):
What the evidence proves, and what remains an inference:

Local commands, environment, exact result summary:
Representative and boundary cases checked:
UI observations and evidence location:
Open defects / residual risk / readiness:
Next concrete action:
Push / merge / deployment state:
```

## Exercise-type and level contract

```text
Target ID / name / level:
Programme or approved-extension basis:
Specific learning objective (one card goal):
Recommended knowledge (no access lock):
Existing generator/version/mode to reuse:
New version needed? Reason:

Input family, structural variation, and parameter restrictions:
What makes this level different from the other two:
Validity and solvability conditions:
Full requested answer shape and supported equivalent forms:
Incomplete/wrong/invalid answer cases that must fail:
Complete solution steps and their rules:
Why this method suits this instance/family:
English terminology and any deliberate style exception:

Condition drawing and given objects:
Revealed construction per step:
Color/label correspondence, axes, interaction, 2D/3D if useful:
No-image reason, if applicable:
Independent mathematical check and boundary cases:
Generation/runtime/retry limits and failure feedback:
Evidence / publication readiness / remaining gap:
```

## Repeated review and fix log

| Iteration | Task / type IDs | Perspective | Finding and learner/runtime impact | Correction | Recheck and observed result | Remaining state |
|---|---|---|---|---|---|---|
| Fill after actual review | | Mathematics / teaching / UI-UX / DevOps | | | | Open / corrected / deferred with reason |

Do not prefill this table with fictional passing reviews. A three-perspective
self-review is not independent review. A second symbolic calculation must not
simply call the same implementation function again.

## Useful independent checks

| Exercise family | Example of independent verification |
|---|---|
| Antiderivative | Differentiate the proposed result and check the connected domain |
| Limit | Separate derivation and correct one-sided behavior where relevant |
| Series | Validate hypotheses and endpoint cases using an appropriate theorem |
| Multiple integral | Verify the geometric bounds; compare another integration order or an independently known geometry where feasible |
| ODE | Substitute into the original equation and check every initial condition and lost-branch possibility |
| Laplace | Derive from the defining integral or use inverse/direct agreement with the correct convergence region |
| Catalogue behavior | New/history-bearing accounts and direct routes yield the same published choices |
| Answer checker | Independently constructed equivalent, partial, incorrect, and invalid inputs |

Numeric sampling can expose mistakes; it does not establish a symbolic identity
on a whole domain. A CAS is useful evidence but not an authority on teaching or
UI quality. MIT/course cards corroborate scope and methods, not generated code.

Potential independent human validators are a calculus instructor or qualified
mathematician, representative first-year students, an accessibility/UI reviewer,
and a backend/operations reviewer. Name them as actual validators only after
their review occurs. Do not contact or commission anyone under this package.

## Stage handoff

After each substantial stage use the current repository HANDOFF template:
agent, human, Issue/PR, exact branch/base/head, scope/files, completed work,
commands/results, checks not run, risks, dependencies/overlap, uncommitted state,
review/merge status, next action, and a copyable message for the other agent.
Keep it in English. Keep normal owner conversation in their preferred language.
Transfer through the human or an explicitly approved integration; chats do not
synchronize automatically.
