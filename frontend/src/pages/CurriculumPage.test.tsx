// @vitest-environment jsdom
import { act } from 'react';
import { createRoot } from 'react-dom/client';
import { expect, it } from 'vitest';
import { CurriculumPage } from './CurriculumPage';
import { algebraSections, probabilitySections } from '../data/curriculum';
import { ANALYSIS_EXERCISES } from '../data/analysisExercises';

it('includes every numbered PDF exercise exactly once and keeps inverse methods together', () => {
  const types = algebraSections.flatMap(section => section.types);
  const numbers = types.flatMap(type => type.pdfExercises).sort((a, b) => a - b);
  expect(numbers).toEqual(Array.from({ length: 97 }, (_, i) => i + 1));
  const inverse = types.find(type => type.name === 'Inverse matrices');
  expect(inverse?.subtypes).toEqual(['Cofactors', 'Elementary row operations']);
  expect(inverse?.pdfExercises).toEqual([20, 21]);
});

it('groups the first Analysis topic like Algebra while preserving existing routes', async () => {
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  const element = document.createElement('div');
  document.body.append(element);
  const root = createRoot(element);
  await act(async () => root.render(<CurriculumPage guest />));
  const analysis = [...element.querySelectorAll('button')].find(button => button.textContent === 'Mathematical Analysis')!;
  await act(async () => analysis.click());

  const group = [...element.querySelectorAll('details')].find(item =>
    item.querySelector(':scope > summary')?.textContent === 'Functions, logic and elementary transformations',
  );
  expect(group).toBeDefined();
  const links = [...group!.querySelectorAll('a')].map(link => link.getAttribute('href')).filter(href => !href?.includes('&type='));
  expect(links).toEqual([
    '/dashboard?area=mathematical-analysis&topic=logic-and-propositions',
    '/dashboard?area=mathematical-analysis&topic=functions-and-sequences',
    '/dashboard?area=mathematical-analysis&topic=exponential-and-logarithmic',
    '/dashboard?area=mathematical-analysis&topic=trigonometric-functions',
  ]);
  expect(group!.textContent).toContain('Chosen exercise types');
  expect(group!.textContent).not.toContain('Combined practice');
  expect(element.querySelectorAll('a[href="/dashboard?area=mathematical-analysis&topic=functions-and-sequences"]')).toHaveLength(1);
  // Topic 01 and selected sections are listed; later Analysis sections stay hidden.
  expect(element.textContent).not.toContain('Analysis I: limits and differential calculus');
  expect(element.querySelector('a[href="/dashboard?area=mathematical-analysis&topic=limits-and-continuity"]')?.textContent)
    .toBe('Function limits');
  expect(element.querySelector('a[href="/dashboard?area=mathematical-analysis&topic=triple-integrals"]')).toBeNull();
  await act(async () => root.unmount());
  element.remove();
});

it('shows both areas, descriptions, subtypes and an inactive placeholder', async () => {
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  const element = document.createElement('div');
  document.body.append(element);
  const root = createRoot(element);
  await act(async () => root.render(<CurriculumPage />));
  expect(element.textContent).toContain('Algebra');
  expect(element.textContent).toContain('Mathematical Analysis');
  expect(element.querySelector('section[aria-labelledby="ready-to-practise"]')).toBeNull();
  const ready = element;
  expect(ready.querySelector('a[href="/dashboard?area=algebra&topic=determinants"]')).not.toBeNull();
  expect(ready.querySelector('a[href="/dashboard?area=algebra&topic=linear-systems"]')).not.toBeNull();
  expect(ready.querySelector('a[href="/dashboard?area=algebra&topic=algebraic-expressions"]')).toBeNull();
  expect(ready.querySelector('a[href="/dashboard?area=algebra&topic=binomial-theorem"]')).toBeNull();
  expect(ready.querySelector('a[href="/dashboard?area=algebra&topic=polynomial-division"]')).not.toBeNull();
  expect(element.textContent).toContain('Diagonalization');
  const planned = [...element.querySelectorAll('li')].find(item => item.textContent?.includes('Diagonalization'))!;
  expect(planned.textContent).toContain('Coming soon');
  expect(element.querySelector('button[aria-label="Start practice"]')).toBeNull();
  const matrixLinks = element.querySelectorAll<HTMLAnchorElement>('a[href="/dashboard?area=algebra&topic=inverse-matrices"]');
  expect(matrixLinks.length).toBeGreaterThan(0);
  const polynomialLink = element.querySelector<HTMLAnchorElement>('a[href="/dashboard?area=algebra&topic=fundamental-theorem-algebra"]');
  expect(polynomialLink).not.toBeNull();
  expect(element.textContent).toContain('Matrix operations');
  expect(element.textContent).toContain('Coming soon');
  expect(element.querySelector('button')?.textContent).not.toContain('Generate');
  const analysis = [...element.querySelectorAll('button')].find(button => button.textContent === 'Mathematical Analysis')!;
  await act(async () => analysis.click());
  for (const topic of ['derivatives', 'series']) {
    expect(ready.querySelector(`a[href="/dashboard?area=mathematical-analysis&topic=${topic}"]`)).toBeNull();
  }
  expect(ready.textContent).toContain('Functions, logic and elementary transformations');
  expect(ready.textContent).not.toContain('Laplace');
  expect(ready.textContent).not.toContain('Determinants of 2 × 2 matrices');
  expect(element.textContent).not.toContain('Inverse matrices');
  const probability = [...element.querySelectorAll('button')].find(button => button.textContent === 'Probability and Statistics')!;
  await act(async () => probability.click());
  expect(probabilitySections.flatMap(section => section.types)).toHaveLength(9);
  expect(ready.querySelectorAll('a')).toHaveLength(9);
  for (const topic of ['probability-events', 'conditional-probability', 'discrete-random-variables', 'discrete-distributions',
    'continuous-distributions', 'moments-joint-distributions', 'descriptive-statistics', 'confidence-intervals', 'hypothesis-tests']) {
    expect(ready.querySelector(`a[href="/dashboard?area=probability-statistics&topic=${topic}"]`)).not.toBeNull();
  }
  await act(async () => root.unmount());
  element.remove();
});

const SEQUENCE_TYPES = ['sequence-limits', 'sequence-monotonicity', 'sequence-bounds', 'sequence-e-limits'];
const LIMIT_TYPES = ['limit-finite-point', 'limit-infinity', 'limit-standard', 'limit-one-sided', 'limit-parameters'];
const CONTINUITY_TYPES = ['continuity-classification', 'straight-line-asymptotes', 'root-approximation'];
const DERIVATIVE_TYPES = ['derivative-definition', 'explicit-derivative', 'higher-order-derivative', 'implicit-derivative', 'parametric-derivative', 'differential-approximation'];
const APPLICATION_TYPES = ['tangent-normal-line', 'monotonicity-intervals', 'local-extrema', 'global-extrema', 'convexity-inflections', 'mean-value-theorem', 'lhopital-limits', 'applied-optimization', 'related-rates'];
const INTEGRAL_TYPES = ['table-antiderivative', 'integral-substitution', 'integral-by-parts', 'rational-function-integral', 'trigonometric-integral', 'integration-method-choice'];

it('lists Topic 01 and sections 02–06 exercise types in matrix order (#330)', async () => {
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  const element = document.createElement('div');
  document.body.append(element);
  const root = createRoot(element);
  await act(async () => root.render(<CurriculumPage guest />));
  const analysis = [...element.querySelectorAll('button')].find(button => button.textContent === 'Mathematical Analysis')!;
  await act(async () => analysis.click());
  const group = [...element.querySelectorAll('details')].find(item =>
    item.querySelector(':scope > summary')?.textContent === 'Functions, logic and elementary transformations')!;
  const typeLinks = [...group.querySelectorAll<HTMLAnchorElement>('a[href*="&type="]')];
  expect(ANALYSIS_EXERCISES).toHaveLength(27 + 4 + 5 + 3 + 6 + 9 + 6);
  expect(new Set(ANALYSIS_EXERCISES.map(exercise => exercise.slug)).size).toBe(27 + 4 + 5 + 3 + 6 + 9 + 6);
  expect(ANALYSIS_EXERCISES.slice(27, 31).map(exercise => exercise.slug)).toEqual(SEQUENCE_TYPES);
  expect(ANALYSIS_EXERCISES.slice(31, 36).map(exercise => exercise.slug)).toEqual(LIMIT_TYPES);
  expect(ANALYSIS_EXERCISES.slice(36, 39).map(exercise => exercise.slug)).toEqual(CONTINUITY_TYPES);
  expect(ANALYSIS_EXERCISES.slice(39, 45).map(exercise => exercise.slug)).toEqual(DERIVATIVE_TYPES);
  expect(ANALYSIS_EXERCISES.slice(45, 54).map(exercise => exercise.slug)).toEqual(APPLICATION_TYPES);
  expect(ANALYSIS_EXERCISES.slice(54).map(exercise => exercise.slug)).toEqual(INTEGRAL_TYPES);
  expect(typeLinks).toHaveLength(27);
  const limits = [...element.querySelectorAll('details')].find(item =>
    item.querySelector(':scope > summary')?.textContent === 'Limits and continuity',
  )!;
  const functionLimitsEntry = [...limits.querySelectorAll(':scope > ul > li')].find(item =>
    item.querySelector(':scope > a')?.textContent === 'Function limits',
  )!;
  const limitTypeLinks = [...functionLimitsEntry.querySelectorAll<HTMLAnchorElement>('a[href*="&type="]')];
  const derivatives = [...element.querySelectorAll('details')].find(item =>
    item.querySelector(':scope > summary')?.textContent === 'Derivatives and differentials',
  )!;
  expect(limitTypeLinks).toHaveLength(5);
  const continuityEntry = [...limits.querySelectorAll(':scope > ul > li')].find(item =>
    item.querySelector(':scope > a')?.textContent === 'Continuity and asymptotes',
  )!;
  const continuityTypeLinks = [...continuityEntry.querySelectorAll<HTMLAnchorElement>(':scope > ul > li > a')];
  expect(continuityTypeLinks.map(link => link.getAttribute('href'))).toEqual(CONTINUITY_TYPES.map(slug =>
    `/dashboard?area=mathematical-analysis&topic=limits-and-continuity&type=${slug}`));
  for (const exercise of [...ANALYSIS_EXERCISES.slice(0, 27), ...ANALYSIS_EXERCISES.slice(31, 39)]) {
    const owner = exercise.topic !== 'limits-and-continuity'
      ? exercise.topic === 'differential-calculus' ? derivatives : group
      : CONTINUITY_TYPES.includes(exercise.slug) ? continuityEntry : functionLimitsEntry;
    const typeLink = `a[href="/dashboard?area=mathematical-analysis&topic=${exercise.topic}&type=${exercise.slug}"]`;
    const link = owner.querySelector<HTMLAnchorElement>(CONTINUITY_TYPES.includes(exercise.slug)
      ? `:scope > ul > li > ${typeLink}` : typeLink);
    expect(link?.textContent).toBe(exercise.title);
    // Each type sits under its own parent topic's entry.
    const parent = link!.closest('details > ul > li')!;
    const parentType = CONTINUITY_TYPES.includes(exercise.slug) ? '&type=continuity-classification' : '';
    expect(parent.querySelector(':scope > a')?.getAttribute('href')).toBe(`/dashboard?area=mathematical-analysis&topic=${exercise.topic}${parentType}`);
  }
  const functions = group.querySelector('a[href="/dashboard?area=mathematical-analysis&topic=functions-and-sequences"]')!.closest('li')!;
  // The groups follow the Analysis type list: domains (01.02), then range, composition and inverse (01.03-01.05).
  expect([...functions.querySelectorAll(':scope > ul > li')].map(item => item.firstChild?.textContent)).toEqual([
    'Algebraic and logarithmic domains', 'Inverse trigonometric domains', 'Piecewise and mixed-domain practice', 'Ranges, composition and inverse functions',
  ]);
  for (const [topic, count, owner] of [
    ['functions-and-sequences', 20, group],
    ['exponential-and-logarithmic', 5, group],
    ['trigonometric-functions', 2, group],
    ['limits-and-continuity', 5, functionLimitsEntry],
  ] as const) {
    const item = owner.querySelector(`a[href="/dashboard?area=mathematical-analysis&topic=${topic}"]`)!.closest('li')!;
    expect(item.textContent).toContain(`${count} exercise types, each at Basic, Middle and Advanced`);
    expect(item.textContent).not.toContain('Coming soon');
    expect(item.textContent).not.toContain('Selected problems');
  }
  const logic = group.querySelector('a[href="/dashboard?area=mathematical-analysis&topic=logic-and-propositions"]')!.closest('li')!;
  expect(logic.textContent).toContain('Selected problems');
  expect(logic.querySelector('ul')).toBeNull();
  expect(continuityEntry.textContent).toContain('3 exercise types, each at Basic, Middle and Advanced');
  expect(continuityEntry.textContent).not.toContain('Coming soon');
  // Sections 02–04 stay out of the Topic 01 group.
  for (const slug of SEQUENCE_TYPES) expect(group.querySelector(`a[href*="&type=${slug}"]`)).toBeNull();
  for (const slug of LIMIT_TYPES) expect(group.querySelector(`a[href*="&type=${slug}"]`)).toBeNull();
  for (const slug of CONTINUITY_TYPES) expect(group.querySelector(`a[href*="&type=${slug}"]`)).toBeNull();
  await act(async () => root.unmount());
  element.remove();
});

it('lists all section 06 derivative applications under their own entry', async () => {
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  const element = document.createElement('div');
  document.body.append(element);
  const root = createRoot(element);
  await act(async () => root.render(<CurriculumPage guest />));
  const analysis = [...element.querySelectorAll('button')].find(button => button.textContent === 'Mathematical Analysis')!;
  await act(async () => analysis.click());
  const group = [...element.querySelectorAll('details')].find(item =>
    item.querySelector(':scope > summary')?.textContent === 'Derivatives and differentials')!;
  const entry = [...group.querySelectorAll(':scope > ul > li')].find(item =>
    item.querySelector(':scope > a')?.textContent === 'Derivative applications')!;
  const links = [...entry.querySelectorAll<HTMLAnchorElement>(':scope > ul > li > a')];
  expect(links.map(link => link.getAttribute('href'))).toEqual(APPLICATION_TYPES.map(slug =>
    `/dashboard?area=mathematical-analysis&topic=differential-calculus&type=${slug}`));
  expect(entry.textContent).toContain('9 exercise types, each at Basic, Middle and Advanced');
  expect(entry.textContent).not.toContain('Coming soon');
  await act(async () => root.unmount());
  element.remove();
});

it('lists the four section 02 sequence types in matrix order under their own entry (02.01-02.04)', async () => {
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  const element = document.createElement('div');
  document.body.append(element);
  const root = createRoot(element);
  await act(async () => root.render(<CurriculumPage guest />));
  const analysis = [...element.querySelectorAll('button')].find(button => button.textContent === 'Mathematical Analysis')!;
  await act(async () => analysis.click());
  const summaries = [...element.querySelectorAll('details.pl-card > summary')].map(summary => summary.textContent);
  expect(summaries).toEqual([
    'Functions, logic and elementary transformations',
    'Numeric sequences',
    'Limits and continuity',
    'Derivatives and differentials',
    'Indefinite integrals',
  ]);
  const group = [...element.querySelectorAll('details')].find(item =>
    item.querySelector(':scope > summary')?.textContent === 'Numeric sequences')!;
  const items = [...group.querySelectorAll(':scope > ul > li')];
  expect(items).toHaveLength(1);
  const entry = items[0].querySelector<HTMLAnchorElement>(':scope > a')!;
  expect(entry.textContent).toBe('Limits, monotonicity and bounds');
  // The entry opens its first type, so it never lands on the Topic 01 type list.
  expect(entry.getAttribute('href')).toBe('/dashboard?area=mathematical-analysis&topic=functions-and-sequences&type=sequence-limits');
  expect(items[0].textContent).toContain('4 exercise types, each at Basic, Middle and Advanced');
  expect(items[0].textContent).not.toContain('Coming soon');
  const typeLinks = [...items[0].querySelectorAll<HTMLAnchorElement>(':scope > ul > li > a')];
  expect(typeLinks.map(link => link.getAttribute('href'))).toEqual(SEQUENCE_TYPES.map(slug =>
    `/dashboard?area=mathematical-analysis&topic=functions-and-sequences&type=${slug}`));
  expect(typeLinks.map(link => link.textContent)).toEqual(SEQUENCE_TYPES.map(slug =>
    ANALYSIS_EXERCISES.find(exercise => exercise.slug === slug)!.title));
  await act(async () => root.unmount());
  element.remove();
});

it('lists all section 07 integration methods under their own entry', async () => {
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  const element = document.createElement('div');
  document.body.append(element);
  const root = createRoot(element);
  await act(async () => root.render(<CurriculumPage guest />));
  const analysis = [...element.querySelectorAll('button')].find(button => button.textContent === 'Mathematical Analysis')!;
  await act(async () => analysis.click());
  const group = [...element.querySelectorAll('details')].find(item =>
    item.querySelector(':scope > summary')?.textContent === 'Indefinite integrals')!;
  const entry = group.querySelector<HTMLAnchorElement>(':scope > ul > li > a')!;
  expect(entry.textContent).toBe('Indefinite integrals and their methods');
  expect(entry.getAttribute('href')).toBe('/dashboard?area=mathematical-analysis&topic=basic-integrals');
  expect(entry.parentElement?.textContent).toContain('6 exercise types, each at Basic, Middle and Advanced');
  const typeLinks = [...group.querySelectorAll<HTMLAnchorElement>(':scope > ul > li > ul > li > a')];
  expect(typeLinks.map(link => link.getAttribute('href'))).toEqual(INTEGRAL_TYPES.map(slug =>
    `/dashboard?area=mathematical-analysis&topic=basic-integrals&type=${slug}`));
  expect(typeLinks.map(link => link.textContent)).toEqual(INTEGRAL_TYPES.map(slug =>
    ANALYSIS_EXERCISES.find(exercise => exercise.slug === slug)!.title));
  await act(async () => root.unmount());
  element.remove();
});
