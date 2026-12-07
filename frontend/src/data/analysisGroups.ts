import type { AlgebraGroup } from './algebraGroups';
import { CONTINUITY_SECTION, DERIVATIVE_APPLICATIONS_SECTION, DERIVATIVES_SECTION, SEQUENCES_SECTION } from './analysisExercises';

/** Topic 01 and section 02 use existing practice topics, whose exercise types are in analysisExercises. */
export const analysisGroups: AlgebraGroup[] = [
  { title: 'Functions, logic and elementary transformations', items: [
    { title: 'Logic and propositions', topic: 'logic-and-propositions', note: 'Selected problems' },
    { title: 'Functions and sequences', topic: 'functions-and-sequences', note: 'Chosen exercise types' },
    { title: 'Exponential and logarithmic equations', topic: 'exponential-and-logarithmic', note: 'Chosen exercise types' },
    { title: 'Trigonometric functions and equations', topic: 'trigonometric-functions', note: 'Chosen exercise types' },
  ] },
  // Section 02 types live in the Functions and sequences topic; `section` keeps them apart in the menus.
  { title: 'Numeric sequences', items: [
    { title: 'Limits, monotonicity and bounds', topic: 'functions-and-sequences', section: SEQUENCES_SECTION, note: 'Chosen exercise types' },
  ] },
  { title: 'Limits and continuity', items: [
    { title: 'Function limits', topic: 'limits-and-continuity', note: 'Chosen exercise types' },
    { title: 'Continuity and asymptotes', topic: 'limits-and-continuity', section: CONTINUITY_SECTION, note: 'Chosen exercise types' },
  ] },
  { title: 'Derivatives and differentials', items: [
    { title: 'Single-variable derivatives', topic: 'differential-calculus', section: DERIVATIVES_SECTION, note: 'Chosen exercise types' },
    { title: 'Derivative applications', topic: 'differential-calculus', section: DERIVATIVE_APPLICATIONS_SECTION, note: 'Chosen exercise types' },
  ] },
  // Section 07 types are offered in the Basic integrals topic.
  { title: 'Indefinite integrals', items: [
    { title: 'Indefinite integrals and their methods', topic: 'basic-integrals', note: 'Chosen exercise types' },
  ] },
];

export const ANALYSIS_AREA = 'mathematical-analysis';

const SHOWN_ANALYSIS_TOPICS = new Set(analysisGroups.flatMap(group => group.items.map(item => item.topic)));

/**
 * For now only the reworked Analysis topics of the local preview are listed. The other
 * Analysis topics still open from history, codes and shares, but navigation hides them.
 */
export function hiddenAnalysisTopic(topic: { area: string; slug: string }): boolean {
  return topic.area === ANALYSIS_AREA && !SHOWN_ANALYSIS_TOPICS.has(topic.slug);
}
