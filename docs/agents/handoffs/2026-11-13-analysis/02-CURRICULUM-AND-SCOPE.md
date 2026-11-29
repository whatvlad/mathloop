# Curriculum, scope, and the existing system

## Confirmed product decisions

- Learners start with school-level algebra and trigonometry.
- Keep functions, logic, and sequences as course preparation.
- Keep triple integrals as an owner-approved extension for future study.
- Show a recommended order and useful prerequisite links.
- Make all published topics, types, and difficulty levels available immediately.
- Use one clear exercise goal per card, with a type selector and three levels.
- Difficulty changes the reasoning, method, cases, or transformations.
- Continue the existing generators and UI. Preserve permanent codes and history.
- Keep English as the site language and apply the supplied copy/visual guide.

The 112 type contracts are the proposed target breakdown. They need mapping to
actual families and readiness evidence. They are not 112 new generators, 112
database topics, or a statement that all types currently meet the standard.

## Sources and their role

The two supplied PDFs are official course cards, not exercise collections.
Their attachment numbering is the reverse of the course order.

| Source | Identity | Use |
|---|---|---|
| SYL-A1 | Analiza matematyczna 1; `13EKA0-25S101O00111W/C`; elektronika, 2025/2026; original file `2-1ea82695-8a84-4fbb-aa7c-2e3719f21903.pdf` | Semester 1 programme, outcomes, and school-mathematics prerequisite |
| SYL-A2 | Analiza matematyczna 2; `13EKA0-25S102O00120W/C`; same subject cycle; original file `1-ede8c708-1011-4518-96e6-863722942cee.pdf` | Semester 2 programme and Analysis 1 prerequisite |

Both have five pages. The programme is on page 3; learning outcomes are on
pages 1-2 and prerequisites on page 4. The ZIP contains unchanged copies as
`sources/SYL-A1.pdf` and `sources/SYL-A2.pdf`.

| Copy | SHA-256 of the original file |
|---|---|
| `sources/SYL-A1.pdf` | `b42b86a826fd14b10620fc87b7d89159800e17249ce8579dc6ef7000116111d8` |
| `sources/SYL-A2.pdf` | `5e3e266a1f08053a5c3e776479aa0d8d8a8c2fc007af1f0ed21dba0aecf2d646` |

Existing exercise collections have different source IDs, including AM1/AM2A in
the repository's source index. Use their mathematical families and exercise
style to design parameterized variants. Record actual reference IDs during the
audit; do not invent exercise numbers or copy a static answer bank.

Read `docs/architecture/ANALYSIS_I.md`, `ANALYSIS_II.md`, and
`ANALYSIS_PDF_COVERAGE.md` for existing coverage. Use
`python scripts/source-index.py --issue <actual-issue-number>` for a scoped
source-index view. Do not load the entire large matrix without need.

Primary methodological references:

- [MIT 18.01SC syllabus](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/syllabus/): single-variable calculus, interpretation, and applications.
- [MIT 18.02SC syllabus](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/syllabus/): partial derivatives, optimization, double/triple integrals, and coordinates.
- [MIT 18.03SC course](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/): ODE families, forcing, Laplace transforms, and initial-value problems.
- [MIT 18.03 prerequisites](https://ocw.mit.edu/courses/18-03-differential-equations-spring-2010/pages/syllabus/): single-variable calculus precedes ODEs; multivariable calculus can run alongside.

MIT is a teaching reference, not proof of MathLoop's implementation or its
difficulty ratings. The three-level scale in this package is our proposal.
Do not import the complete MIT vector-calculus or differential-equations syllabus.

## Source programme backbone

The numbers are lecture hours / exercise hours from the course cards.
They are not random-practice weights or delivery estimates.

| Programme point | Content | Hours |
|---|---|---|
| SYL-A1.1 | Functions, logic, elementary functions, graphs, composition, inverse functions | 8 / 8 |
| SYL-A1.2 | Numeric sequences, bounds, monotonicity, limits, and e | 3 / 3 |
| SYL-A1.3 | Function limits, asymptotes, continuity, and approximate roots | 4 / 4 |
| SYL-A1.4 | Differential calculus, differentials, mean value theorem, L'Hopital, extrema, optimization | 7 / 7 |
| SYL-A1.5 | Indefinite integrals and methods | 4 / 4 |
| SYL-A1.6 | Definite integrals and geometric applications | 4 / 4 |
| SYL-A2.1 | Improper integrals of the first kind | 2 / 2 |
| SYL-A2.2 | Numeric series and convergence | 3 / 3 |
| SYL-A2.3 | Power series, Taylor, and Maclaurin | 2 / 2 |
| SYL-A2.4 | Multivariable differential calculus, geometry, and extrema | 8 / 8 |
| SYL-A2.5 | Double integrals, polar coordinates, and applications | 5 / 5 |
| SYL-A2.6 | First/second-order ODE concepts and Laplace solution of first/second-order linear ODEs | 6 / 6 |
| SYL-A2.7 | Selected applications or development of the preceding material | 4 / 4 |

Each semester totals 30 / 30 hours. Triple integrals are extension `EXT-TI`,
approved by the owner. Do not attribute invented source hours to this extension.
Other methodological extensions must be identified explicitly in the audit.

## Recommended visible topic order

| Order | Topic | Source basis | Recommended knowledge, never an access gate |
|---|---|---|---|
| 01 | Functions, logic, and elementary transformations | SYL-A1.1 | School algebra and trigonometry |
| 02 | Numeric sequences | SYL-A1.2 | 01 |
| 03 | Function limits | SYL-A1.3 | 01-02; later methods return here from 06 and 12 |
| 04 | Continuity and asymptotes | SYL-A1.3 | 03 |
| 05 | Single-variable derivatives and differentials | SYL-A1.4 | 01, 03-04 |
| 06 | Applications of derivatives | SYL-A1.4 | 05 |
| 07 | Indefinite integrals | SYL-A1.5 | 05, elementary transformations, partial fractions from algebra |
| 08 | Definite integrals and integral sums | SYL-A1.6 | 03, 07 |
| 09 | Applications of definite integrals | SYL-A1.6 | 06-08 and geometric modelling |
| 10 | Improper integrals of the first kind | SYL-A2.1 | 03, 07-08 |
| 11 | Numeric series | SYL-A2.2 | 02-03; 10 for the integral test |
| 12 | Power series, Taylor, and Maclaurin | SYL-A2.3 | 05, 11 |
| 13 | Multivariable functions and domain geometry | SYL-A2.4 | 01, 03-04, vectors and analytic geometry |
| 14 | Partial derivatives, gradient, and differentials | SYL-A2.4 | 05, 13, vectors and dot products |
| 15 | Multivariable extrema | SYL-A2.4 | 06, 14; matrices for the Hessian |
| 16 | Double integrals | SYL-A2.5 | 07-08, 13; 14 for general Jacobians |
| 17 | Triple integrals | EXT-TI; owner decision, MIT reference | 13, 16, coordinates and Jacobians |
| 18 | First-order ODEs | SYL-A2.6 | 05, 07-08 |
| 19 | Second-order linear ODEs | SYL-A2.6 with a methodological bridge | 05, 18; complex numbers for some families |
| 20 | Laplace transforms and ODEs | SYL-A2.6 | 07-08, 10, 18-19, partial fractions |
| 21 | Mixed review and applications | SYL-A2.7 | Depends on the selected types; selection remains open |

01-12 form the main single-variable route, 13-17 the multivariable route, and
18-20 the ODE/Laplace route. Menu order is not a claim that every previous topic
is a prerequisite. In particular, ODEs do not depend on triple integrals.
Keep the early limit route teachable without L'Hopital or Taylor.

## Snapshot of the existing implementation

Observed at the base commit, not a permanent constant:

- 21 registered Analysis topic definitions: 20 served, one historical hidden
  `indefinite-integrals` view.
- 878 unique offered generator versions across the 20 served topics; 879 if
  the hidden historical view is included.
- Twelve SelfReview versions in `functions-and-sequences`. They use
  `ReferenceAnswer`; ordinary automatic attempts return
  `409 self_review_required`. They are parameterized, not merely static tasks.
- Thirty-one offered version names containing `laplace` already exist inside
  `differential-equations`. This does not prove 31 ready target types.
- Analysis has different structures in `PracticeSidebar.tsx`, `curriculum.ts`,
  and `RandomPracticePage.tsx`. Catalogue order alone will not fix classification.
- Some bounded-integral versions appear both in a method topic and in
  `definite-integrals`. A version or old topic slug alone may not identify the
  requested learning objective; reuse existing modes and predicates.

## Mapping direction for old topics

| Current topic/view | Target direction |
|---|---|
| `logic-and-propositions` | 01 |
| `exponential-and-logarithmic` | 01, as elementary-function types |
| `trigonometric-functions` | 01 |
| `functions-and-sequences` | Split by meaning between 01 and 02; audit SelfReview |
| `limits-and-continuity` | 03-04; L'Hopital families belong to 06 with a cross-link |
| `derivatives`, `differential-calculus` | 05-06; series expansions go to 12 by content |
| `basic-integrals`, `substitution`, `integration-by-parts`, `rational-functions`, `trigonometric-integrals` | Methods in 07; bounded variants go to 08-09 by their statement |
| `definite-integrals` | 08-09; avoid duplicate random weighting |
| `improper-integrals` | 10; review first-kind scope |
| `series` | Separate 11 and 12 |
| `partial-derivatives`, `multivariable-functions` | 13-15, by the precise requested skill |
| `double-integrals` | 16 |
| `triple-integrals` | Retain as 17 / EXT-TI |
| `differential-equations` | Separate visible choices 18-20 |
| Historical `indefinite-integrals` | Preserve code opening; do not add a duplicate visible course |

## Chosen approach and why

Use one shared educational catalogue over the existing engine. Keep public
names, order, type IDs, level descriptions, and recommended prerequisites in
one source. Keep generator/version/variant mapping private on the server.

| Approach | Benefit | Cost / reason for the choice |
|---|---|---|
| Rename/reorder old topic strings only | Small initial diff | Leaves mixed objectives and independent UI lists; insufficient for the goal |
| Shared educational catalogue over the current engine | Consistent navigation, type choice, reuse, and compatibility | Requires a careful variant audit; selected because it fixes the actual classification problem |
| New parallel engine or deletion of old versions | A clean-looking new surface | Duplicates mathematics and threatens permanent-code history; rejected |

Do not expose generator versions, seeds, predicates, private answers, or future
solution data in public catalogue metadata. A hidden menu item is not a server
filter. Apply publication rules to ordinary practice, mixed practice, Generate
next, and worksheets. Keep historical opening separate from new eligibility.

Readiness and source scope are separate fields. Allowed source bases include
an explicit programme point, a justified supporting method, or an owner-approved
extension. Unknown or unready content does not enter new checked practice.
If found, second-kind improper integrals, Fourier, PDEs, and general line/surface
integrals require their own scope decision. Their presence is not asserted here.
