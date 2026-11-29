# Exercise types and three difficulty levels

This is the target matrix: 112 types and 336 level descriptions. It is not a
claim that all types are implemented or ready. Match the rows to existing
families first. Improve those families before creating any new implementation.
These document IDs are not permanent problem codes or final database IDs.

Use [the curriculum](02-CURRICULUM-AND-SCOPE.md) for source scope and prerequisites,
[the workflow](04-WORKFLOW-AND-ACCEPTANCE.md) for delivery, and
[the copy/visual guide](05-LANGUAGE-AND-VISUALS.md) for all new student content.

## How difficulty works

| Level | Meaning |
|---|---|
| 1: direct method | A recognizable form, one main method, explicit data and domain |
| 2: preparation and choice | Transform the input, choose the method, recover boundaries, or handle a meaningful case |
| 3: combination and analysis | Combine methods, model the problem, classify cases, handle parameters, or justify accuracy |

Do not increase difficulty merely by enlarging coefficients or adding repetitive
arithmetic. Keep the same learning objective. If the answer contract changes,
identify a clear variant or a separate type. There is no requirement to add a
parameter to every advanced task. Do not invent an advanced level for a type
that cannot support a meaningful distinction: refine or combine the type first.
Keep historical 1-5 difficulty values for old permanent codes unchanged.

All published topics, types, and levels stay immediately selectable. Advanced
prerequisites are recommendations. The early route must not silently depend on
later methods: L'Hopital belongs to 06 and Taylor to 12, with links back to limits.

## 01. Functions, logic, and elementary transformations

| ID | Type and full requested result | Level 1 | Level 2 | Level 3 |
|---|---|---|---|---|
| 01.01 | Logical formula: truth table | Two variables and basic operations | Implications and nested operations | Compare formulas using complete tables; identify a counter-assignment when needed |
| 01.02 | Domain | One root, logarithm, or denominator restriction | Intersect several restrictions | Composition, piecewise definition, or parameter; classify all cases |
| 01.03 | Range on the specified domain | Elementary graph with a shift | Absolute value, restricted interval, or composition | Piecewise branches, union of intervals, and attained endpoints |
| 01.04 | Function composition | Two simple functions | Nonlinear composition with its domain | Several nested functions and recovery of allowed inputs |
| 01.05 | Inverse on a specified interval | Affine function | Quadratic/root function with a selected branch | Nonlinear composition and the inverse's domain and range |
| 01.06 | Elementary equation: all solutions | One standard method | Substitution and admissibility check | Combined transformations, parameter, or several branches |
| 01.07 | Elementary inequality: complete solution set | One monotone transformation | Rational/logarithmic transformation with domain restrictions | Parameter, several critical points, and full classification |
| 01.08 | Transform a given graph | One translation, reflection, or scale | Two operations in the correct order | Absolute value of input/output and piecewise reconstruction |
| 01.09 | Even/odd/neither classification | Simple formula and symmetric domain | Composition or rational function | Piecewise definition/parameter; check the domain too |

Equation/inequality variants can be algebraic, exponential, logarithmic, or
trigonometric. Include the full periodic solution when the domain requires it.
Graph-answer types need a usable answer tool and checking. SelfReview alone
does not establish readiness. Type 01.01 must state whether it requests a table
or an equivalence classification; do not change the goal without telling the learner.

## 02. Numeric sequences

| ID | Type and full requested result | Level 1 | Level 2 | Level 3 |
|---|---|---|---|---|
| 02.01 | Limit of a rational/root sequence | Compare powers or use a finite limit | Rationalize and track leading terms | Parameter, oscillation, or different subsequence limits |
| 02.02 | Monotonicity and relevant index range | Sign of a simple difference | Transform a difference or ratio | Determine an eventual-monotonicity threshold or parameter cases |
| 02.03 | Bounds and exact supremum/infimum when requested | Standard geometric/rational form | Separate even and odd indices | Oscillating branches and attainment of bounds |
| 02.04 | Exponential limits and e | Standard e form | Transform to the standard form | Take logarithms and combine justified asymptotic transformations |

## 03. Function limits

| ID | Type and full requested result | Level 1 | Level 2 | Level 3 |
|---|---|---|---|---|
| 03.01 | Limit at a finite point | Substitute into a continuous expression | Cancel a factor or rationalize | Combine transformations and respect the local domain |
| 03.02 | Limit at infinity | Compare leading powers | Root differences and cancellation of leading terms | Compare logarithmic, power, and exponential growth or classify parameters |
| 03.03 | Standard special limits | One familiar form | Rescale the argument and handle composition | Combine forms or take logarithms of a variable power |
| 03.04 | One-sided limits and existence of a two-sided limit | Simple absolute value/sign | Piecewise function with two branches | Oscillation, infinite branches, and precise classification |
| 03.05 | Parameters for a specified limit or its existence | Remove one obstructing term | Match two branches | Classify finite, infinite, and nonexistent limits for all parameter cases |

L'Hopital is type 06.07, linked here. Taylor-based variants can be linked from
12. Neither is silently required for the basic route through 03.

## 04. Continuity and asymptotes

| ID | Type and full requested result | Level 1 | Level 2 | Level 3 |
|---|---|---|---|---|
| 04.01 | Continuity/discontinuity points and discontinuity type | Continuous forms on their domains | Removable discontinuity or jump | Several branches/parameter, values, and one-sided limits |
| 04.02 | All requested straight-line asymptotes | Vertical and horizontal asymptotes | Oblique asymptote and behavior near poles | Different asymptotes at the two infinities or parameter cases |
| 04.03 | Approximate root with error control | Bisection on a supplied interval | Find an interval and verify the assumptions | Justify accuracy/uniqueness and give a guaranteed error bound |

An excluded domain point need not be a vertical asymptote. State the stopping
rule or tolerance for approximation. A uniqueness argument must use already
known monotonicity or be marked as a later application of 06.

## 05. Single-variable derivatives and differentials

| ID | Type and full requested result | Level 1 | Level 2 | Level 3 |
|---|---|---|---|---|
| 05.01 | Derivative from its definition | Quadratic/simple polynomial | Fraction or root with increment transformations | Piecewise function at a joining point and differentiability conditions |
| 05.02 | Derivative of an explicit function | One table rule | Product, quotient, and chain rules | Variable power and logarithmic differentiation |
| 05.03 | Higher-order derivative | Second derivative | Repeated chain/product rules | An nth-order formula or family pattern |
| 05.04 | Implicit derivative | Simple regular equation | Several composite dependencies | Recover a branch/regularity conditions and find the derivative |
| 05.05 | Derivative of a parametric curve | Ratio of dy/dt to dx/dt | Second derivative with the correct rule | Recover point parameters and derivatives of its distinct branches |
| 05.06 | Differential and linear approximation | Given point and increment | Recover the increment from the condition | Linear approximation with a justified remainder estimate |

The requested derivative order and output must be explicit. Do not infer that
dividing by dx/dt is valid when it is zero; restrict or analyze the case properly.

## 06. Applications of derivatives

| ID | Type and full requested result | Level 1 | Level 2 | Level 3 |
|---|---|---|---|---|
| 06.01 | Tangent or normal line | Given point of contact | Parallel/perpendicular condition | All lines of the requested kind or lines through an external point |
| 06.02 | Monotonicity intervals | One simple derivative sign | Several critical points and poles | Parameter changes the interval structure |
| 06.03 | Local extrema | One nondegenerate critical point | Several points and sign changes | Repeated derivative roots or parameter cases |
| 06.04 | Largest/smallest value on a set | Closed interval and simple function | Interior candidates and boundaries | Open/unbounded set, supremum/infimum, and attainment |
| 06.05 | Convexity and inflection points | Simple second derivative | Poles and verification of a convexity change | Repeated zeros/parameter; distinguish candidates from actual inflections |
| 06.06 | Mean value theorem application | Verify hypotheses and find c | Several valid c values | Parameter and the full set of valid values |
| 06.07 | Limit using L'Hopital's rule | One valid 0/0 or infinity/infinity form | Transform the form or apply the rule repeatedly | Logarithms and combined methods with checked hypotheses |
| 06.08 | Applied optimization | Function and constraints supplied | Build the function from geometry or a word problem | Choose the model, handle parameters, and compare boundary/interior candidates |
| 06.09 | Rates of change and related rates | Differentiate a supplied motion law | Differentiate a relation between quantities | Recover the relation, signs, units, and valid physical regime |

Do not replace a selected goal with "investigate everything about the function".
Handle vertical/horizontal line cases where the tangent/normal contract needs them.

## 07. Indefinite integrals

| ID | Type and full requested result | Level 1 | Level 2 | Level 3 |
|---|---|---|---|---|
| 07.01 | Table-based antiderivative | Linearity and basic forms | Algebraic preparation | Hidden table form after several coordinated transformations |
| 07.02 | Substitution | Inner derivative is visible | Find the substitution | Successive substitutions with branch/domain control |
| 07.03 | Integration by parts | One choice of u and dv | Repeated parts or a returning integral | Combine with a preliminary substitution or identity |
| 07.04 | Rational function | Simple linear factors | Polynomial division and partial fractions | Repeated factors and irreducible quadratic blocks |
| 07.05 | Trigonometric integral | Simple power and identity | Power reduction or product transformation | Rationalizing trigonometric substitution |
| 07.06 | Choose and combine integration methods | Recognize a suitable method | Select the order of two methods | Combined form with domain and result checks |

Give the complete antiderivative with an arbitrary constant on the stated
connected interval. If an initial value specifies one antiderivative, identify
that variant explicitly and determine the constant.

## 08. Definite integrals and integral sums

| ID | Type and full requested result | Level 1 | Level 2 | Level 3 |
|---|---|---|---|---|
| 08.01 | Evaluate by the fundamental theorem of calculus | Simple antiderivative and finite bounds | Split at an absolute value or piecewise change | Parameter changes split points or the order of bounds |
| 08.02 | Definite integration by substitution | Explicit substitution and new bounds | Recover a suitable substitution | Combined substitution with necessary interval splitting |
| 08.03 | Definite integration by parts | One application | Repeated parts and boundary terms | Combine parts with substitution or symmetry |
| 08.04 | Limit of an integral sum | Recognize a uniform partition | Recover the function, step, and bounds | Nonuniform partition with explicit mesh control |

## 09. Applications of definite integrals

| ID | Type and full requested result | Level 1 | Level 2 | Level 3 |
|---|---|---|---|---|
| 09.01 | Plane area | One curve and an axis | Intersections of two curves | Several pieces, changing upper curve, or a choice of variable |
| 09.02 | Volume of revolution | Rotation about a coordinate axis | Washers/shells and an inner radius | Shifted axis and an efficient decomposition |
| 09.03 | Arc length | Simple integrable form | Parametric/polar description | Recover the segment parameters and combine methods |
| 09.04 | Surface area of revolution | Simple generating curve | Another axis or a parametric curve | Several pieces, correct radius, and valid interval |
| 09.05 | Average value | Known interval | Piecewise function | Parameter/interval determined by an additional condition |
| 09.06 | Work or mass of a one-dimensional object | Simple supplied density/force | Variable density/force and integral setup | Piecewise law and geometric/physical constraints |

Generate arc-length and surface examples with a supported evaluation method.
If the goal is integral setup only, say so. Do not ask for an elementary
antiderivative of an expression that has none in the supported class.

## 10. Improper integrals of the first kind

| ID | Type and full requested result | Level 1 | Level 2 | Level 3 |
|---|---|---|---|---|
| 10.01 | Evaluate a convergent improper integral | Power/exponential tail | Substitution or parts before taking the limit | Two infinite tails verified separately |
| 10.02 | Convergence by comparison | Familiar reference form | Direct or limit comparison | Competing terms and a justified reference choice |
| 10.03 | Convergence parameters | Power exponent | Logarithmic boundary case | Several parameter regimes and their boundaries |
| 10.04 | Geometric/physical application | Supplied tail model | Derive the integral from area/density | Relate convergence to the meaning of the physical quantity |

An ordinary integral over the whole real line requires both tails to converge.
Do not substitute a Cauchy principal value. Second-kind improper integrals are
not automatically approved by this first-kind programme point.

## 11. Numeric series

| ID | Type and full requested result | Level 1 | Level 2 | Level 3 |
|---|---|---|---|---|
| 11.01 | Formula for the partial sum S_n | Geometric/simple sum | Telescoping decomposition | Index shifts and composite cancellation |
| 11.02 | Necessary condition for convergence | Term limit is visibly nonzero | Transform the general term | Oscillating subsequences and parameter cases |
| 11.03 | Convergence of a positive-term series | Standard power/geometric series | Direct or limit comparison | Borderline logarithmic/parameter cases |
| 11.04 | Ratio and root tests | One test decides immediately | Prepare factorials/roots | Test value 1 is inconclusive; another method is required |
| 11.05 | Alternating series | Verify the alternating-series test | Distinguish absolute and conditional convergence | Nonstandard term magnitude and parameter cases |
| 11.06 | Sum of a convergent series | Geometric series | Telescoping | Combine known expansions and index shifts |

A zero term limit does not prove convergence. If the requested answer is a
classification, say so; the revealed solution supplies the reasoning. Checking
a final classification does not claim to grade a free-form proof.

## 12. Power series, Taylor, and Maclaurin

| ID | Type and full requested result | Level 1 | Level 2 | Level 3 |
|---|---|---|---|---|
| 12.01 | Radius and complete convergence interval | Simple coefficients | Shifted center and both endpoints | Different endpoint tests, parameters, and infinite-radius cases |
| 12.02 | Taylor expansion/polynomial of a specified order | Table function at zero | Another center or simple composition | Product, quotient, or combined expansions |
| 12.03 | Coefficient and power-series operations | Known expansion | Substitute, differentiate, or integrate a series | Combine operations and control where they are valid |
| 12.04 | Approximation with a specified error | Suitable expansion and bound supplied | Choose the number of terms | Select an expansion and justify the remainder/accuracy range |

A Taylor polynomial of order n can have degree less than n. Infinite
differentiability alone does not prove equality with a Taylor series. Check
interval endpoints separately. A radius alone is incomplete when the interval
is requested. Late-method prerequisites must be visible as recommendations.

## 13. Multivariable functions and domain geometry

| ID | Type and full requested result | Level 1 | Level 2 | Level 3 |
|---|---|---|---|---|
| 13.01 | Domain in R^2/R^3 | One restriction | Intersect restrictions and identify boundaries | Composition/parameter and several connected pieces |
| 13.02 | Level curves/surfaces and sections | Recognize a basic surface | Shifts, scales, and sections | Recover geometry from several conditions |
| 13.03 | Graph of a two-variable function | Standard surface | Transformed graph | Restricted domain and informative sections |
| 13.04 | Limit/continuity of a two-variable function | Substitute into a continuous function | Distinct path limits prove nonexistence | A bound valid for all approaches, for example in polar coordinates |

Agreement on two paths does not prove a multivariable limit. A three-input
function has a four-dimensional graph: show level surfaces/sections honestly.
13.04 is a justified supporting development of the basic multivariable concepts,
not a quoted separate course-card heading.

## 14. Partial derivatives, gradient, and differentials

| ID | Type and full requested result | Level 1 | Level 2 | Level 3 |
|---|---|---|---|---|
| 14.01 | Partial derivative in the specified variable | Polynomial | Product and composition | Implicit dependence or recovery of intermediate data |
| 14.02 | Higher/mixed partial derivatives | Second order | Several rules and differentiation order | Piecewise function at a special point, using the definition |
| 14.03 | Complete gradient | Components of a simple function at a point | Composite function | Regular implicitly defined function and recovery of its gradient |
| 14.04 | Derivative in a specified direction | Unit vector supplied | Normalize a non-unit vector | Recover the direction and gradient from further conditions |
| 14.05 | Direction of greatest increase/decrease | Supplied nonzero gradient | Compute the gradient and unit direction | Analyze a zero gradient and nonunique maximizing directions |
| 14.06 | Tangent plane or normal line | Explicit surface and point | Regular implicit surface | Recover a point/plane condition from several data |
| 14.07 | Total differential and linear approximation | Known increments | Recover increments and approximate | Justify an error bound on a specified region |

Check all gradient components, not only its norm. When grad F is zero, the
regular-level-surface theorem does not apply; that fact alone does not prove
that no tangent plane exists. Check the hypotheses for equality of mixed
partials. Directional derivatives use the explicitly stated direction convention.

## 15. Multivariable extrema

| ID | Type and full requested result | Level 1 | Level 2 | Level 3 |
|---|---|---|---|---|
| 15.01 | All stationary points | Linear system | Nonlinear system with several solutions | Parameter or special admissible branches |
| 15.02 | Classify local extrema | Nondegenerate quadratic form | Several points and Hessians | Zero Hessian determinant: use additional sign/higher-order analysis |
| 15.03 | Constrained extrema | One simple regular constraint | Several Lagrange candidates | Parameter/singular constraint points that need separate checks |
| 15.04 | Global extrema on a specified set | Rectangle or disk | Interior, edges, and corners | Composite region, different methods on its parts, and attainment |

A zero Hessian determinant makes that test inconclusive. It does not establish
the absence of an extremum. For more than two variables, use the appropriate
quadratic-form test, not a two-variable determinant shortcut.

## 16. Double integrals

| ID | Type and full requested result | Level 1 | Level 2 | Level 3 |
|---|---|---|---|---|
| 16.01 | Region and iterated-integral bounds | Rectangle | Normal region between curves | Split into several normal pieces |
| 16.02 | Cartesian evaluation | Separable integrand on a rectangle | Variable bounds | Region splitting/symmetry and combined methods |
| 16.03 | Change integration order | Triangular region | Curved boundaries | New order requires several pieces |
| 16.04 | Polar or another supplied coordinate change | Disk/sector and Jacobian r | Annulus and correct bounds | Complex region or a supplied nonlinear map with one-to-one checks |
| 16.05 | Area of a region | Simple explicit boundaries | Find boundaries from intersections | Split the region and select a coordinate change |
| 16.06 | Volume between surfaces | One surface over a plane region | Upper and lower surfaces | Recover the intersection region and split cases |
| 16.07 | Mass of a plate | Constant density | Variable density | Piecewise density/composite region |
| 16.08 | Center of mass of a plate | Uniform symmetric region | Nonuniform density and first moments | Composite plate, symmetry, and the full coordinate pair |
| 16.09 | Moment of inertia about a specified axis | Simple region and density | Coordinate change | Shifted/otherwise oriented axis and geometric setup |

General nonlinear changes are methodological development beyond the explicitly
named polar method. Record that basis. Confirm the map, absolute Jacobian,
boundary transformation, and any required partition.

## 17. Triple integrals: retained owner-approved extension

| ID | Type and full requested result | Level 1 | Level 2 | Level 3 |
|---|---|---|---|---|
| 17.01 | Solid and iterated-integral bounds | Rectangular box | Region between surfaces | Change order or split the projected region |
| 17.02 | Cartesian evaluation | Simple solid and integrand | Variable bounds | Composite region, symmetry, and combined methods |
| 17.03 | Cylindrical coordinates | Cylinder and Jacobian r | Cone/paraboloid with recovered bounds | Surface intersections, angular restrictions, and decomposition |
| 17.04 | Spherical coordinates | Ball with a stated angle convention | Shell/sector between cones | Ball intersected with a plane/cone; recover bounds geometrically |
| 17.05 | Volume of a solid | Explicit simple solid | Solid specified by several inequalities | Choose coordinates for intersecting surfaces |
| 17.06 | Mass of a solid | Constant density | Variable density | Composite solid/piecewise density |
| 17.07 | Center of mass of a solid | Uniform solid with symmetry | Three first moments and mass | Nonuniform/composite solid and the full coordinate triple |
| 17.08 | Moment of inertia of a solid | Coordinate axis and constant density | Cylindrical coordinates and variable density | Specified general axis: distance to the axis and integral setup |

For spherical coordinates use rho >= 0, theta as azimuth, and phi measured from
the positive z-axis, unless another convention is explicitly stated. The volume
Jacobian is rho^2 sin(phi). Match all bounds and notation to the chosen convention.
Physical density must be nonnegative. Spherical support is a target extension;
an existing triple-integral generator does not establish that it already exists.

For 16-17 use meaningful region/solid drawings, labelled axes, and useful 2D/3D
views. Distinguish a projection from a section. Reveal derived bounds and
partitions with the step that constructs them. Triple integrals are not an ODE
access requirement.

## 18. First-order ODEs

| ID | Type and full requested result | Level 1 | Level 2 | Level 3 |
|---|---|---|---|---|
| 18.01 | Separable equation | Direct separation | Transform and select a valid branch | Recover special constant solutions and solution domains |
| 18.02 | First-order linear equation | Constant coefficients | Variable coefficient and integrating factor | Composite forcing or preliminary reduction to linear form |
| 18.03 | First-order initial-value problem | Initial value at a simple point | Select the method and determine the constant | Branch, existence interval, and check of the original condition |
| 18.04 | First-order model | Model supplied; find its solution | Form a growth/cooling/balance model | Recover parameters from data and verify the physical regime |

Do not lose solutions by division. A general solution includes the required
arbitrary constant; an initial-value solution determines it. State the branch
and solution interval when relevant. Initial conditions do not imply uniqueness
without the needed hypotheses.

## 19. Second-order linear ODEs

| ID | Type and full requested result | Level 1 | Level 2 | Level 3 |
|---|---|---|---|---|
| 19.01 | General homogeneous solution | Distinct real characteristic roots | Repeated or complex roots | Parameter changes the root type; classify all cases |
| 19.02 | Nonhomogeneous equation | Simple nonresonant forcing | Resonance and the correct multiplier | Sum of forcings, overlaps, and combined methods |
| 19.03 | Second-order initial-value problem | Two initial values | Nonhomogeneous equation and two constants | Resonance/shifted initial point; verify both conditions |
| 19.04 | Oscillation model | Find motion from a supplied equation | Recover damping/forcing coefficients | Choose the model and interpret resonance/motion regime |

Characteristic-root and undetermined-coefficient variants use constant-coefficient
families unless another supported method is explicitly selected. This section
is a proposed methodological bridge, informed by MIT, to second-order equations
and Laplace. The course card explicitly calls for the Laplace solution of linear
first/second-order ODEs; it does not name all the methods above separately.

## 20. Laplace transforms

| ID | Type and full requested result | Level 1 | Level 2 | Level 3 |
|---|---|---|---|---|
| 20.01 | Transform from the definition | Constant/exponential | Polynomial or trigonometric function | Piecewise input and convergence control of the defining integral |
| 20.02 | Transform using tables and properties | Linearity and table | Shift in s and multiplication by t | Combine properties, signs/numerators, and the convergence region |
| 20.03 | Inverse transform | One table fraction | Partial fractions | Repeated/quadratic factors and combined shifts |
| 20.04 | Delayed/piecewise signals: methodological extension | Heaviside function defined in the statement and one delay | Form a representation from a piecewise graph | Several switches, consistent formulas, and the convergence region |
| 20.05 | First-order initial-value problem by Laplace | Simple forcing | Include the initial value and invert | Combined/delayed forcing and interval-by-interval checks |
| 20.06 | Second-order initial-value problem by Laplace | Two conditions and a simple fraction | Repeated poles or resonance | Composite forcing and complete piecewise recovery |

Use the stated one-sided transform on t >= 0. When convergence is requested,
check it as part of the answer. For complex s use Re(s); a real-s restriction
must be stated explicitly. Removable formula singularities are not actual poles.
Introduce Heaviside before use. This does not automatically add delta functions,
convolution, Fourier analysis, or distribution theory to the approved scope.

## 21. Mixed review and applications

Reuse the types above for computational, geometric, or applied practice sets.
Keep one goal on each card. Allow any published topic/type/level selection
immediately. Mixed review must not bypass publication/readiness rules or
double-weight a family because it appears in multiple representations.

## How to refine this matrix during implementation

1. Match each row and level to existing families, variants, and actual sources.
2. Verify the full requested result, mathematical restrictions, and checker.
3. Mark coverage honestly: ready, extend existing family, needs an answer/visual
   contract, or needs later development. A listed row is not a ready feature.
4. Check that level changes add reasoning without silently changing the goal.
5. Use the review/evidence template, fix findings, and repeat the relevant checks.
6. Keep a short row-level change log. Material scope changes need owner agreement;
   routine clarifications that preserve the goal need evidence, not repeated
   permission requests.
