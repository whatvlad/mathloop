# Package verification and its limits

This is a documentation delivery. It changes no application source code,
generator, API, database, deployed asset, or release configuration.

## Planning checks already observed

The local authoring environment used Python 3.12 and SymPy 1.14.0.
The following authoring helpers are ignored local files, not dependencies for
the receiving agent. They are recorded so the observed commands are traceable.

| Command from the authoring worktree | Observed result |
|---|---|
| `.venv/Scripts/python.exe .local/check_analysis_plan.py` | Exit 0: 13 programme points, 30/30 hours per semester, 21 old topic entries mapped, two source PDFs verified, 20 target topics plus review, 112 type rows and 336 complete level descriptions |
| `.venv/Scripts/python.exe .local/check_analysis_curriculum_examples.py` | Exit 0: three two-sided limits, three volume integrals, and three Laplace transforms with convergence abscissae verified |

These checks validate structure and nine examples. They do not prove the
correctness, readiness, or clarity of every future exercise variant.

## Independently checked illustrative results

| Family | Level 1 | Level 2 | Level 3 |
|---|---|---|---|
| Limit | `lim(x->2)(x^2+3*x-1) = 9` | `lim(x->2)(x^2-4)/(x-2) = 4` | `lim(x->0)(sqrt(1+sin(x))-sqrt(1-sin(x)))/tan(2*x) = 1/2` |
| Volume | Unit cube: `1` | Nonnegative tetrahedron `x+y+z<=1`: `1/6` | Ball `x^2+y^2+z^2<=4` inside `z>=sqrt(x^2+y^2)`: `16*pi*(1-1/sqrt(2))/3` |
| Laplace | `exp(-t)` gives `1/(s+1)` | `t*exp(-t)` gives `1/(s+1)^2` | `H(t-1)*(t-1)*exp(-(t-1))` gives `exp(-s)/(s+1)^2` |

For all three Laplace examples the convergence half-plane is `Re(s)>-1`.
The examples are authoring checks, not a static student question bank.

## Package assembly checks

The delivery validation checks all eight English Markdown files, relative
Markdown links, 20 ordered topic sections plus review, all 112 type IDs and
336 nonempty level descriptions, agreement of IDs with the earlier matrix,
the required process/language policies, the two source PDF hashes, absence of
machine-specific file links in package Markdown, and ZIP/manifest integrity.
The process checks also cover the shared-style rule, pre-edit TASK CLAIM,
project-status update, post-claim re-read, simultaneous-claim handling, resumed
work, and the distinction between Issue coordination and GitHub Actions.
Observed command: `.venv/Scripts/python.exe .local/build_analysis_handoff.py`.
Result: exit 0; eight English Markdown files, 16 working relative links,
13 source programme points, 20 topics plus review, 112 matching type IDs,
336 complete level descriptions, two verified source PDFs, and an intact
11-file ZIP including its manifest. The local assembly log stores the final
archive path and SHA-256. Do not claim these checks as product tests.

## What still needs product verification

No implementation was produced for this package. No application test suite,
browser regression run, hosted CI, deploy, or production verification was run
for it. No independent external expert review has been obtained.

The receiving agent must run the relevant current-repository checks after each
implementation batch, inspect diverse UI examples, retain evidence, and follow
the completion rules in [the workflow](04-WORKFLOW-AND-ACCEPTANCE.md).
