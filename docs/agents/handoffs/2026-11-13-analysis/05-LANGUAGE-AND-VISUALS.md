# English language and visual teaching guide

## Three separate language decisions

1. The website and new learner-facing content stay English.
2. Shared specifications, task records, and handoffs are written in English.
3. The agent talks to its accountable human in that person's preferred language.
   Use an explicit preference or the current conversation language. Do not force
   English or Russian because an older generic handoff template uses it.

The exercise-language rule applies to generated statements, prompts, hints,
solutions, rule explanations, diagram labels, feedback, and accessibility text.
It does not authorize a mass rewrite of unrelated subjects or historical codes.

## Approximately 80% ASD-STE100-inspired English

The owner requests clear technical English with a natural teaching voice.
Treat "80%" as an editorial direction, not a numeric word quota or a certified
compliance score. Preserve the core habits of STE and permit limited natural
phrasing that improves learning. Do not deliberately make one sentence in five
complex. Do not claim full ASD-STE100 compliance for this adapted profile.

The official standard combines writing rules and controlled vocabulary, with
provision for subject-specific technical nouns and verbs. Consult the official
[STE overview](https://www.asd-ste100.org/about_STE.html) and
[FAQ](https://www.asd-ste100.org/STE_faq.html). The project rules below are an
adaptation for mathematics education, not a replacement for the standard.

## Core writing rules

- Use familiar words, active voice, present tense where suitable, and direct
  instructions: "Find", "Choose", "Factor", "Substitute", "Differentiate".
- State the task before the explanation. Keep one main instruction or logical
  point per sentence. Put conditions next to the expression they restrict.
- As project review targets, aim for at most 20 words in procedural sentences
  and 25 in descriptive sentences. These are house targets, not an asserted
  quotation of every STE rule. Split a long sentence unless meaning suffers.
- Use one stable term for one concept. Keep a small project math glossary.
  Use conventional American English spelling in new content; keep proper names
  and established mathematical notation unchanged.
- Define symbols before use. State domains, index ranges, units, angle
  conventions, parameter assumptions, and requested accuracy where relevant.
- Keep negatives and exclusions explicit. State what an invalid operation would
  lose. Do not hide a mathematical restriction to make the prose shorter.
- Use short numbered steps and expandable detail for substantial transformations.
  A formula can carry precision; accompanying prose explains the reason.
- Avoid idioms, jokes, promotional language, dense noun chains, and unexplained
  abbreviations. Avoid "obviously", "trivially", and "just" when they dismiss a
  student's possible difficulty.

## Natural teaching allowances

Short phrases such as "We can now factor the numerator" or "This keeps the
same boundary" are acceptable when they clarify the reasoning. Use a brief
geometric explanation, a meaningful comparison, or a transition between steps.
Do not force a rigid maintenance-manual voice onto a mathematical argument.

Mathematical terms such as antiderivative, convergence, eigenvalue, Jacobian,
gradient, asymptote, and Laplace transform remain valid technical vocabulary.
Define them when first needed. Do not replace them with vague everyday words
for the sake of dictionary coverage.

Mathematical accuracy has no 20% relaxation. Preserve quantifiers, hypotheses,
if/only-if distinctions, endpoints, signs, dimensions, and all solution branches.
Distinguish limit, value, supremum, maximum, equality, and approximation.
State when a test is inconclusive. A readable false statement fails acceptance.

## Examples of the intended learner-facing style

**Statement:**

> Find the limit as x approaches 2. Give an exact answer.

**Solution step for `(x^2 - 4)/(x - 2)`:**

> Factor the numerator: x² − 4 = (x − 2)(x + 2).
> For x ≠ 2, cancel x − 2. The limit is therefore 4.

**Expandable reason:**

> A limit uses values near 2. The expression need not be defined at 2.

**Improper integral:**

> Study each infinite tail separately. Both tails must converge.

**Feedback:**

> Check the left endpoint. The ratio test does not decide convergence there.

**Weak wording to avoid:**

> Obviously, merely applying the requisite simplification yields the desired result.

The developer rationale for the first example can explain why factoring is the
shortest suitable method. That engineering/selection record does not become a
new learner-facing settings panel or an unnecessary claim of universal optimality.

## The solution contract

- One clearly requested goal per card; a full vector/set/family can be one goal.
- Give every significant transformation, not a jump from expression to result.
- Add the relevant rule or formula as expandable detail where useful.
- Explain why the selected method applies to the given instance.
- Check the complete requested answer, not a scalar proxy or internal mask.
- Accept supported equivalent forms with clear invalid-input feedback.
- Reveal solutions only on request through the existing authorized flow.

## Visual rules shared by all topics

Use the site's existing cards, controls, tokens, spacing, typography, plotting,
and reveal components. Extend them only for a demonstrated teaching need.
Keep the interface concise and consistent with the rest of MathLoop.

- The statement shows the given data and geometry. Do not draw a hidden result
  that the student is asked to find.
- Reveal each new construction together with its solution step. Match the
  construction's color to the corresponding expression or explanation.
- Keep earlier helpful constructions if they do not reduce readability. Allow
  them to be hidden or collapsed when needed.
- All coordinate plots have visible labelled axes. Preserve readable labels,
  tick marks, important points, and boundaries at useful scales on mobile.
- Use meaningful colors consistently. Also use labels, line styles, or symbols;
  color alone cannot carry the distinction. Check both light and dark themes.
- Permit useful rotation, zoom, coordinate inspection, and section selection.
  Keep keyboard access and text alternatives for meaningful visual content.
- Use 2D for planar reasoning. Offer 3D/2D switching for surfaces, sections,
  projections, and solids when the alternate view explains the same action.
  Label projections and sections accurately; they are different objects.
- Preserve selected objects and a useful view when switching. Do not require a
  mouse-only gesture for an essential operation.
- Parameter exploration must not silently change the checked problem. Keep a
  separate, clearly identified exploration example if its parameters are editable.
- Client-side hidden layers can leak future answers. Do not preload private
  solution objects merely to hide them visually until reveal.

## Visual plan by topic group

| Topics | Useful condition view | Step-linked explanation |
|---|---|---|
| 01-02 | Given function graph or discrete sequence points | Transformations, domains, bounds; do not treat sequence points as a continuous curve |
| 03-04 | Given branches, included/excluded points, useful local scale | Approach from each side, asymptotes, limiting behavior; pictures illustrate rather than prove |
| 05-06 | Curve and supplied point/geometric condition | Secant-to-tangent, normal, derivative signs, extrema candidates |
| 07-09 | Relevant boundaries and rotation axis | Strips, sums, substitutions, area sign, 3D rotation with 2D section |
| 10-12 | Given function or sequence/series data | Finite truncations, partial sums, approximating polynomial, error control; a plot is not a convergence proof |
| 13-15 | Surface, domain, supplied level/point | 3D surface and 2D contours/sections, gradient, tangent plane, extrema |
| 16-17 | Given region/solid and boundary surfaces | Projections/sections, strips/layers, integration order, coordinate changes |
| 18-20 | Initial data or supplied forcing | Direction fields, revealed solution curves, piecewise forcing and switching times |

A purely symbolic exercise can omit a picture when no diagram helps. Record
that reason. A graph-answer type needs a usable answer tool and meaningful
checking; a SelfReview card alone does not satisfy that requirement.

## Copy and visual acceptance pass

Read each representative statement and solution as a first-year learner.
Check the goal, terms, symbol definitions, restrictions, full reasoning, natural
English, visual timing, and independent readability without color. Inspect
different structures, levels, and boundary cases, not only one attractive seed.
Record long-sentence or glossary exceptions only when they affect clarity.
Readability tools can flag issues; they cannot certify mathematics or STE compliance.
