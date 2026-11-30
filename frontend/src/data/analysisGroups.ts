import type { AlgebraGroup } from './algebraGroups';

/** Topic 01 uses existing practice topics, whose exercise types are in analysisExercises. */
export const analysisGroups: AlgebraGroup[] = [
  { title: 'Functions, logic and elementary transformations', items: [
    { title: 'Logic and propositions', topic: 'logic-and-propositions', note: 'Selected problems' },
    { title: 'Functions and sequences', topic: 'functions-and-sequences', note: 'Chosen exercise types' },
    { title: 'Exponential and logarithmic equations', topic: 'exponential-and-logarithmic', note: 'Chosen exercise types' },
    { title: 'Trigonometric functions and equations', topic: 'trigonometric-functions', note: 'Chosen exercise types' },
  ] },
  { title: 'Limits and continuity', items: [
    { title: 'Function limits', topic: 'limits-and-continuity', note: 'Chosen exercise types' },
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
