import type { Difficulty } from './types';

/**
 * Analysis exercise types for Topic 01 and sections 02–07 (#315, #316, #330, #331). Titles and grouping live here;
 * the server catalogue (`exercises` on GET /topics) decides which types and
 * levels a signed-in learner is offered.
 */
export const ANALYSIS_EXERCISES = [
  { slug: 'function-composition', topic: 'functions-and-sequences', title: 'Function composition' },
  { slug: 'function-range', topic: 'functions-and-sequences', title: 'Range of a function' },
  { slug: 'absolute-range', topic: 'functions-and-sequences', title: 'Range with absolute value' },
  { slug: 'composed-range', topic: 'functions-and-sequences', title: 'Range of a composition' },
  { slug: 'inverse-quadratic', topic: 'functions-and-sequences', title: 'Inverse of a shifted quadratic' },
  { slug: 'inverse-semicircle', topic: 'functions-and-sequences', title: 'Inverse of a restricted semicircle' },
  { slug: 'domain-mixed', topic: 'functions-and-sequences', title: 'Domain practice' },
  { slug: 'domain-piecewise', topic: 'functions-and-sequences', title: 'Domain of a piecewise function' },
  { slug: 'domain-arccot-affine', topic: 'functions-and-sequences', title: 'Arccotangent domain' },
  { slug: 'domain-quadratic-rational', topic: 'functions-and-sequences', title: 'Fraction with a possible cancellation' },
  { slug: 'domain-arcsin-square', topic: 'functions-and-sequences', title: 'Arcsine of a square' },
  { slug: 'domain-arccos-square', topic: 'functions-and-sequences', title: 'Arccosine of a square' },
  { slug: 'domain-arctan-rational', topic: 'functions-and-sequences', title: 'Arctangent of a fraction' },
  { slug: 'domain-arcsin-affine', topic: 'functions-and-sequences', title: 'Arcsine of a linear expression' },
  { slug: 'domain-rational', topic: 'functions-and-sequences', title: 'Rational function domain' },
  { slug: 'domain-root-rational', topic: 'functions-and-sequences', title: 'Root over a quadratic' },
  { slug: 'domain-quartic', topic: 'functions-and-sequences', title: 'Fourth-power root domain' },
  { slug: 'domain-parabola', topic: 'functions-and-sequences', title: 'Square-root domain' },
  { slug: 'domain-quotient', topic: 'functions-and-sequences', title: 'Root in denominator' },
  { slug: 'domain-log-ratio', topic: 'functions-and-sequences', title: 'Logarithm of a fraction' },
  { slug: 'exp-equations', topic: 'exponential-and-logarithmic', title: 'Exponential equations' },
  { slug: 'exp-inequalities', topic: 'exponential-and-logarithmic', title: 'Exponential inequalities' },
  { slug: 'log-values', topic: 'exponential-and-logarithmic', title: 'Logarithm values' },
  { slug: 'log-equations', topic: 'exponential-and-logarithmic', title: 'Logarithmic equations' },
  { slug: 'log-inequalities', topic: 'exponential-and-logarithmic', title: 'Logarithmic inequalities' },
  { slug: 'trig-equations', topic: 'trigonometric-functions', title: 'Trigonometric equations' },
  { slug: 'trig-square', topic: 'trigonometric-functions', title: 'Sine and cosine squares' },
  { slug: 'sequence-limits', topic: 'functions-and-sequences', title: 'Limit of a rational or root sequence' },
  { slug: 'sequence-monotonicity', topic: 'functions-and-sequences', title: 'Monotonicity and the index range' },
  { slug: 'sequence-bounds', topic: 'functions-and-sequences', title: 'Exact infimum and supremum' },
  { slug: 'sequence-e-limits', topic: 'functions-and-sequences', title: 'Exponential limits and e' },
  { slug: 'limit-finite-point', topic: 'limits-and-continuity', title: 'Limit at a finite point' },
  { slug: 'limit-infinity', topic: 'limits-and-continuity', title: 'Limit at infinity' },
  { slug: 'limit-standard', topic: 'limits-and-continuity', title: 'Standard special limits' },
  { slug: 'limit-one-sided', topic: 'limits-and-continuity', title: 'One-sided and two-sided limits' },
  { slug: 'limit-parameters', topic: 'limits-and-continuity', title: 'Parameter conditions for limits' },
  { slug: 'continuity-classification', topic: 'limits-and-continuity', title: 'Continuity and discontinuity' },
  { slug: 'straight-line-asymptotes', topic: 'limits-and-continuity', title: 'Straight-line asymptotes' },
  { slug: 'root-approximation', topic: 'limits-and-continuity', title: 'Approximate a root with an error bound' },
  { slug: 'derivative-definition', topic: 'differential-calculus', title: 'Derivative from its definition' },
  { slug: 'explicit-derivative', topic: 'differential-calculus', title: 'Derivative of an explicit function' },
  { slug: 'higher-order-derivative', topic: 'differential-calculus', title: 'Higher-order derivative' },
  { slug: 'implicit-derivative', topic: 'differential-calculus', title: 'Implicit derivative' },
  { slug: 'parametric-derivative', topic: 'differential-calculus', title: 'Derivative of a parametric curve' },
  { slug: 'differential-approximation', topic: 'differential-calculus', title: 'Differential and linear approximation' },
  { slug: 'tangent-normal-line', topic: 'differential-calculus', title: 'Tangent and normal lines' },
  { slug: 'monotonicity-intervals', topic: 'differential-calculus', title: 'Intervals of monotonicity' },
  { slug: 'local-extrema', topic: 'differential-calculus', title: 'Local extrema' },
  { slug: 'global-extrema', topic: 'differential-calculus', title: 'Largest and smallest values on a set' },
  { slug: 'convexity-inflections', topic: 'differential-calculus', title: 'Convexity and inflection points' },
  { slug: 'mean-value-theorem', topic: 'differential-calculus', title: 'Mean Value Theorem' },
  { slug: 'lhopital-limits', topic: 'differential-calculus', title: 'Limits using L’Hôpital’s rule' },
  { slug: 'applied-optimization', topic: 'differential-calculus', title: 'Applied optimization' },
  { slug: 'related-rates', topic: 'differential-calculus', title: 'Rates of change and related rates' },
  { slug: 'table-antiderivative', topic: 'basic-integrals', title: 'Table-based antiderivative' },
  { slug: 'integral-substitution', topic: 'basic-integrals', title: 'Integration by substitution' },
  { slug: 'integral-by-parts', topic: 'basic-integrals', title: 'Integration by parts' },
  { slug: 'rational-function-integral', topic: 'basic-integrals', title: 'Integral of a rational function' },
  { slug: 'trigonometric-integral', topic: 'basic-integrals', title: 'Trigonometric integral' },
  { slug: 'integration-method-choice', topic: 'basic-integrals', title: 'Choosing and combining integration methods' },
] as const;

export type AnalysisExercise = (typeof ANALYSIS_EXERCISES)[number];
export type AnalysisExerciseMode = AnalysisExercise['slug'];

/** The three levels a Topic 01 exercise type has; `difficulty` is the level. */
export const EXERCISE_LEVELS: readonly { level: Difficulty; name: string }[] = [
  { level: 1, name: 'Basic' },
  { level: 2, name: 'Middle' },
  { level: 3, name: 'Advanced' },
];
export const EXERCISE_LEVEL_NAMES = EXERCISE_LEVELS.map(entry => entry.name);

/** Section 02 (numeric sequences) shares the Functions and sequences topic but has its own menu entry. */
export const SEQUENCES_SECTION = 'sequences';
export const FUNCTION_LIMITS_SECTION = 'function-limits';
export const CONTINUITY_SECTION = 'continuity-asymptotes';
export const DERIVATIVES_SECTION = 'derivatives';
export const DERIVATIVE_APPLICATIONS_SECTION = 'derivative-applications';

/**
 * Functions and sequences is long, so its types are grouped. The groups follow the
 * Analysis type list (01.02 domain, 01.03 range, 01.04 composition, 01.05 inverse,
 * then section 02: 02.01 to 02.04); the local preview and the signed-in site share this order.
 */
const FUNCTIONS_GROUPS: readonly { title: string; section?: string; types: readonly AnalysisExerciseMode[] }[] = [
  { title: 'Algebraic and logarithmic domains', types: ['domain-parabola', 'domain-quartic', 'domain-root-rational', 'domain-quotient', 'domain-rational', 'domain-quadratic-rational', 'domain-log-ratio'] },
  { title: 'Inverse trigonometric domains', types: ['domain-arcsin-square', 'domain-arccos-square', 'domain-arctan-rational', 'domain-arccot-affine', 'domain-arcsin-affine'] },
  { title: 'Piecewise and mixed-domain practice', types: ['domain-piecewise', 'domain-mixed'] },
  { title: 'Ranges, composition and inverse functions', types: ['function-range', 'absolute-range', 'composed-range', 'function-composition', 'inverse-quadratic', 'inverse-semicircle'] },
  { title: 'Numeric sequences', section: SEQUENCES_SECTION, types: ['sequence-limits', 'sequence-monotonicity', 'sequence-bounds', 'sequence-e-limits'] },
];

const LIMITS_GROUPS: readonly { title: string; section: string; types: readonly AnalysisExerciseMode[] }[] = [
  { title: 'Function limits', section: FUNCTION_LIMITS_SECTION, types: ['limit-finite-point', 'limit-infinity', 'limit-standard', 'limit-one-sided', 'limit-parameters'] },
  { title: 'Continuity and asymptotes', section: CONTINUITY_SECTION, types: ['continuity-classification', 'straight-line-asymptotes', 'root-approximation'] },
];

const DERIVATIVE_GROUPS: readonly { title: string; section: string; types: readonly AnalysisExerciseMode[] }[] = [
  { title: 'Derivatives and differentials', section: DERIVATIVES_SECTION, types: ['derivative-definition', 'explicit-derivative', 'higher-order-derivative', 'implicit-derivative', 'parametric-derivative', 'differential-approximation'] },
  { title: 'Derivative applications', section: DERIVATIVE_APPLICATIONS_SECTION, types: ['tangent-normal-line', 'monotonicity-intervals', 'local-extrema', 'global-extrema', 'convexity-inflections', 'mean-value-theorem', 'lhopital-limits', 'applied-optimization', 'related-rates'] },
];

export function analysisExercise(slug: unknown): AnalysisExercise | undefined {
  return ANALYSIS_EXERCISES.find(exercise => exercise.slug === slug);
}

export function analysisExerciseModes(topic: string): AnalysisExerciseMode[] {
  return ANALYSIS_EXERCISES.filter(exercise => exercise.topic === topic).map(exercise => exercise.slug);
}

export function isAnalysisExerciseMode(topic: string, mode: unknown): mode is AnalysisExerciseMode {
  return analysisExercise(mode)?.topic === topic;
}

/**
 * The topic's types in display order, in titled groups for Functions and sequences
 * and one untitled group otherwise. `offered` limits them to the listed slugs.
 * `section` picks a menu entry: undefined keeps every group (the type picker),
 * null only the groups without a section, and a name that section's types, untitled.
 */
export function analysisExerciseGroups(topic: string, offered?: readonly string[], section?: string | null): { title?: string; exercises: AnalysisExercise[] }[] {
  const keep = (exercise: AnalysisExercise) => exercise.topic === topic && (!offered || offered.includes(exercise.slug));
  const groups = topic === 'functions-and-sequences'
    ? FUNCTIONS_GROUPS.filter(group => section === undefined || (group.section ?? null) === section)
      .map(group => ({ title: section ? undefined : group.title, exercises: group.types.map(slug => analysisExercise(slug)!).filter(keep) }))
    : topic === 'limits-and-continuity'
      ? LIMITS_GROUPS.filter(group => section === undefined || group.section === (section ?? FUNCTION_LIMITS_SECTION))
        .map(group => ({ title: section ? undefined : group.title, exercises: group.types.map(slug => analysisExercise(slug)!).filter(keep) }))
      : topic === 'differential-calculus'
        ? DERIVATIVE_GROUPS.filter(group => section === undefined || group.section === section)
          .map(group => ({ title: section ? undefined : group.title, exercises: group.types.map(slug => analysisExercise(slug)!).filter(keep) }))
        : section ? [] : [{ exercises: ANALYSIS_EXERCISES.filter(keep) }];
  return groups.filter(group => group.exercises.length > 0);
}

/** The `type=` URL parameter, which keeps the type across "Next problem" and reloads. */
export function exerciseTypeFromSearch(params: URLSearchParams): AnalysisExerciseMode | undefined {
  return analysisExercise(params.get('type'))?.slug;
}

export function exerciseTypeQuery(mode: AnalysisExerciseMode): string {
  return `&type=${encodeURIComponent(mode)}`;
}
