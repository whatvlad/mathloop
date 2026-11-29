# MathLoop Analysis: start here

Prepared on 2026-11-13 for the project owners and Vlad's agent.

## The goal

Create a coherent Mathematical Analysis course in the existing MathLoop site.
Keep the preparation topics. Continue through calculus, multiple integrals,
differential equations, and the Laplace transform. Keep triple integrals.
Provide varied exercise types and three meaningful difficulty levels per type.
Improve the existing generators, checking, solutions, and visual tools.

The course order is a study recommendation. Every published topic, type, and
level is available immediately. Do not use progress locks or required scores.

The website language stays English. Exercise statements and solutions use the
project's approximately 80% ASD-STE100-inspired style. This is a plain, natural
teaching style, not a formal STE compliance claim. Mathematical precision is
mandatory. See [the language and visual guide](05-LANGUAGE-AND-VISUALS.md).

## Read these files in order

| File | Purpose |
|---|---|
| [01-HANDOFF.md](01-HANDOFF.md) | Exact delivery state, repository baseline, limits, and next action |
| [02-CURRICULUM-AND-SCOPE.md](02-CURRICULUM-AND-SCOPE.md) | Topic order, prerequisites, sources, existing content, and design decision |
| [03-TASK-TYPES-AND-LEVELS.md](03-TASK-TYPES-AND-LEVELS.md) | 112 target exercise types and all 336 difficulty descriptions |
| [04-WORKFLOW-AND-ACCEPTANCE.md](04-WORKFLOW-AND-ACCEPTANCE.md) | Implementation sequence and the required review/fix/recheck cycle |
| [05-LANGUAGE-AND-VISUALS.md](05-LANGUAGE-AND-VISUALS.md) | English copy, mathematical terms, drawings, colors, and interaction |
| [06-REVIEW-AND-EVIDENCE-TEMPLATES.md](06-REVIEW-AND-EVIDENCE-TEMPLATES.md) | Task rationale, exercise contract, evidence, and review records |
| [07-VERIFICATION.md](07-VERIFICATION.md) | Checks performed on this package and checks still required for the product |

The shareable ZIP also contains the two original course cards in `sources/` and
a `CHECKSUMS.sha256` manifest. The Markdown files do not require the earlier
Russian planning documents or access to the original conversation.

## Non-negotiable delivery rules

1. Work in the existing repository, on an owned branch/worktree. Preserve all
   unrelated work and all existing subjects.
2. Check the current project instructions and the GitHub Implementation Queue.
   Confirm Issue ownership with the accountable human before implementation.
   Before any task edits, publish a TASK CLAIM in the assigned GitHub Issue,
   update its project status, and re-read active claims to check for overlap.
   Follow the claim protocol in the workflow, including on resumed work.
3. Start with curriculum classification and catalogue consistency. Do not begin
   by generating 112 new families or deleting existing mathematics.
4. Reuse the existing engine, registry, Task/Answer contracts, UI, and plot tools.
5. Review each small batch as a doctoral-level mathematician, a senior UI/UX
   designer, and a senior DevOps engineer. Include the teacher's view of a
   first-year learner. These are review perspectives, not claimed credentials
   or separate reviewers.
6. Fix findings and repeat the relevant checks until the batch meets its
   acceptance criteria. Keep a record of each iteration.
7. For every implementation task and every exercise-type change, explain why
   the selected solution fits the goal better than the realistic alternatives.
   State who or what can corroborate it independently. Do not invent proof,
   expert approval, user studies, or universal optimality.
8. Discover and use all available tools and skills that are useful for the task.
   Tool availability does not grant publication or messaging permission.
9. Run relevant tests locally. Do not push, deploy, or start GitHub Actions
   under this handoff. Obtain the required approval for the concrete reviewed
   change before any future push.
10. Use English for shared handoffs and product content. Speak with the
    accountable human in their preferred language. Follow an explicit language
    preference; otherwise use the language of their current conversation.
11. Both agents follow the same accepted specifications, code patterns, UI
    components/tokens, mathematical terminology, copy style, review cycle,
    evidence format, and completion criteria. Do not create an agent-specific
    alternative style or catalogue. Coordinate shared changes before editing.

Task-start notices use GitHub Issues and the Implementation Queue project, not
GitHub Actions workflows. The owner requests these coordination comments and
status updates for assigned work. This does not authorize CI, push, deployment,
direct messages, or automatic cross-chat communication.

## Copyable instruction for the receiving agent

> Read this complete package and the current repository instructions before
> implementation. Treat the curriculum matrix as a target specification, not
> proof that all exercise types already exist. First confirm the actual source
> commit, active work, queue order, dependencies, and ownership. Then carry out
> the GitHub Issue claim protocol before editing and use the same accepted style
> as the other agent. Carry out the first authorized phase in small batches.
> Apply the mathematics, teaching,
> UI/UX, and DevOps review cycle after each batch. Record the rationale, exact
> local evidence, independent corroboration, remaining uncertainty, and next
> action. Keep the website in English and apply the language guide to all new
> statements and solutions. Communicate with your owner in their preferred
> language. Do not ask them to repeat information this package already answers.
> Publish the required coordination updates in the assigned Issue. This package
> is not authorization to push, deploy, send direct messages to another agent,
> or change the scope without the applicable owner's instruction.
