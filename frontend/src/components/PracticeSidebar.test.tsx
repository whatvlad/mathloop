// @vitest-environment jsdom
import { act } from 'react';
import { createRoot } from 'react-dom/client';
import { beforeEach, expect, it, vi } from 'vitest';
import { PracticeSidebar } from './PracticeSidebar';

const ALGEBRA_ONLY = {
  areas: [{ slug: 'algebra', name: 'Algebra', mixed: null }],
  topics: [{ slug: 'matrix-operations', name: 'Matrix operations', area: 'algebra', availableDifficulties: [1] }],
};
const mocked = vi.hoisted(() => ({ catalogue: null as unknown }));
vi.mock('../data/api', () => ({ getCatalogue: async () => mocked.catalogue }));
beforeEach(() => { mocked.catalogue = ALGEBRA_ONLY; });

it('links available topics and marks unavailable algebra topics', async () => {
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  const element = document.createElement('div');
  document.body.append(element);
  const root = createRoot(element);
  await act(async () => root.render(<PracticeSidebar />));
  expect(element.querySelector('a[href="/dashboard?area=algebra&topic=matrix-operations"]')).not.toBeNull();
  expect(element.textContent).toContain('Diagonalization');
  expect(element.textContent).toContain('Coming soon');
  expect(element.querySelector('a[href*="algebraic-expressions"]')).toBeNull();
  await act(async () => root.unmount());
  element.remove();
});

it('opens the determinant topic in local preview without navigating away', async () => {
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  const element = document.createElement('div'); document.body.append(element);
  const root = createRoot(element);
  const select = vi.fn();
  await act(async () => root.render(<PracticeSidebar preview={{
    areas: [{ slug: 'algebra', name: 'Algebra', mixed: null }],
    topics: [{ slug: 'determinants', name: 'Determinants', area: 'algebra', availableDifficulties: [1, 2, 3] }],
  }} onPreviewTopic={select} />));
  const button = [...element.querySelectorAll('button')].find(item => item.textContent === 'Determinants')!;
  await act(async () => button.click());
  expect(select).toHaveBeenCalledWith('determinants');
  await act(async () => root.unmount()); element.remove();
});

it('links each geometry section separately and marks only its current row', async () => {
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  window.history.replaceState(null, '', '/dashboard?area=algebra&topic=vectors&section=vector-operations');
  const element = document.createElement('div'); document.body.append(element);
  const root = createRoot(element);
  await act(async () => root.render(<PracticeSidebar preview={{
    areas: [{ slug: 'algebra', name: 'Algebra', mixed: null }],
    topics: [
      { slug: 'vectors', name: 'Vectors', area: 'algebra', availableDifficulties: [1, 2, 3] },
      { slug: 'lines-and-planes', name: 'Lines and planes', area: 'algebra', availableDifficulties: [1, 2, 3] },
    ],
  }} />));
  const links = [...element.querySelectorAll<HTMLAnchorElement>('a[href*="topic=vectors"], a[href*="topic=lines-and-planes"]')];
  expect(new Set(links.map(link => link.href)).size).toBe(6);
  expect(links.filter(link => link.getAttribute('aria-current') === 'page').map(link => link.textContent)).toEqual(['Vector operations']);
  expect(links.find(link => link.textContent === 'Projections and reflections')?.href).toContain('section=projections-and-reflections');
  await act(async () => root.unmount()); element.remove();
  window.history.replaceState(null, '', '/');
});

it('shows Analysis as the local preview tree: reworked topics and their types in list order, old topics hidden', async () => {
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  mocked.catalogue = {
    areas: [{ slug: 'algebra', name: 'Algebra', mixed: null }, { slug: 'mathematical-analysis', name: 'Mathematical Analysis', mixed: null }],
    topics: [
      { slug: 'basic-integrals', name: 'Basic integrals', area: 'mathematical-analysis', availableDifficulties: [1, 2],
        exercises: [
          { slug: 'table-antiderivative', levels: [1, 2, 3] }, { slug: 'integral-substitution', levels: [1, 2, 3] },
          { slug: 'integral-by-parts', levels: [1, 2, 3] }, { slug: 'rational-function-integral', levels: [1, 2, 3] },
          { slug: 'trigonometric-integral', levels: [1, 2, 3] }, { slug: 'integration-method-choice', levels: [1, 2, 3] },
        ] },
      { slug: 'series', name: 'Series', area: 'mathematical-analysis', availableDifficulties: [1] },
      { slug: 'trigonometric-functions', name: 'Trigonometric functions', area: 'mathematical-analysis', availableDifficulties: [1, 2],
        exercises: [{ slug: 'trig-square', levels: [1, 2, 3] }, { slug: 'trig-equations', levels: [1, 2, 3] }] },
      { slug: 'functions-and-sequences', name: 'Functions and sequences', area: 'mathematical-analysis', availableDifficulties: [1, 2, 3],
        exercises: [{ slug: 'function-range', levels: [1, 2, 3] }, { slug: 'domain-parabola', levels: [1, 2, 3] }] },
      { slug: 'logic-and-propositions', name: 'Logic and propositions', area: 'mathematical-analysis', availableDifficulties: [1, 2] },
    ],
  };
  window.history.replaceState(null, '', '/dashboard?area=mathematical-analysis&topic=functions-and-sequences&type=function-range');
  const element = document.createElement('div'); document.body.append(element);
  const root = createRoot(element);
  await act(async () => root.render(<PracticeSidebar />));
  const analysis = [...element.querySelectorAll('details')].find(item => item.querySelector(':scope > summary')?.textContent === 'Mathematical Analysis')!;
  // Topic 07 is now part of the tree; other old, not yet reworked topics remain hidden.
  expect(analysis.textContent).toContain('Indefinite integrals and their methods');
  expect(analysis.textContent).not.toContain('Series');
  expect([...analysis.querySelectorAll('summary')].map(summary => summary.textContent)).toEqual([
    'Mathematical Analysis', 'Functions, logic and elementary transformations',
    'Functions and sequences', 'Algebraic and logarithmic domains', 'Ranges, composition and inverse functions',
    'Trigonometric functions and equations', 'Indefinite integrals', 'Indefinite integrals and their methods',
  ]);
  const links = [...analysis.querySelectorAll<HTMLAnchorElement>('a')];
  expect(links.map(link => link.getAttribute('href'))).toEqual([
    '/dashboard?area=mathematical-analysis&topic=logic-and-propositions',
    '/dashboard?area=mathematical-analysis&topic=functions-and-sequences&type=domain-parabola',
    '/dashboard?area=mathematical-analysis&topic=functions-and-sequences&type=function-range',
    '/dashboard?area=mathematical-analysis&topic=trigonometric-functions&type=trig-equations',
    '/dashboard?area=mathematical-analysis&topic=trigonometric-functions&type=trig-square',
    '/dashboard?area=mathematical-analysis&topic=basic-integrals&type=table-antiderivative',
    '/dashboard?area=mathematical-analysis&topic=basic-integrals&type=integral-substitution',
    '/dashboard?area=mathematical-analysis&topic=basic-integrals&type=integral-by-parts',
    '/dashboard?area=mathematical-analysis&topic=basic-integrals&type=rational-function-integral',
    '/dashboard?area=mathematical-analysis&topic=basic-integrals&type=trigonometric-integral',
    '/dashboard?area=mathematical-analysis&topic=basic-integrals&type=integration-method-choice',
  ]);
  expect(links.filter(link => link.getAttribute('aria-current') === 'page').map(link => link.textContent)).toEqual(['Range of a function']);
  // The current type's folders are open.
  const current = links.find(link => link.textContent === 'Range of a function')!;
  expect((current.closest('details.pl-local-exercise-group') as HTMLDetailsElement).open).toBe(true);
  expect((current.closest('details.pl-local-topic-group') as HTMLDetailsElement).open).toBe(true);
  await act(async () => root.unmount()); element.remove();
  window.history.replaceState(null, '', '/');
});

it('lists the section 02 sequence types under their own entry in matrix order and opens only that entry', async () => {
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  mocked.catalogue = {
    areas: [{ slug: 'algebra', name: 'Algebra', mixed: null }, { slug: 'mathematical-analysis', name: 'Mathematical Analysis', mixed: null }],
    topics: [
      { slug: 'functions-and-sequences', name: 'Functions and sequences', area: 'mathematical-analysis', availableDifficulties: [1, 2, 3],
        exercises: ['sequence-e-limits', 'function-range', 'sequence-bounds', 'sequence-monotonicity', 'sequence-limits']
          .map(slug => ({ slug, levels: [1, 2, 3] })) },
    ],
  };
  window.history.replaceState(null, '', '/dashboard?area=mathematical-analysis&topic=functions-and-sequences&type=sequence-bounds');
  const element = document.createElement('div'); document.body.append(element);
  const root = createRoot(element);
  await act(async () => root.render(<PracticeSidebar />));
  const analysis = [...element.querySelectorAll('details')].find(item => item.querySelector(':scope > summary')?.textContent === 'Mathematical Analysis')!;
  expect([...analysis.querySelectorAll('summary')].map(summary => summary.textContent)).toEqual([
    'Mathematical Analysis', 'Functions, logic and elementary transformations',
    'Functions and sequences', 'Ranges, composition and inverse functions',
    'Numeric sequences', 'Limits, monotonicity and bounds',
  ]);
  const links = [...analysis.querySelectorAll<HTMLAnchorElement>('a')];
  expect(links.map(link => link.getAttribute('href'))).toEqual([
    'function-range', 'sequence-limits', 'sequence-monotonicity', 'sequence-bounds', 'sequence-e-limits',
  ].map(slug => `/dashboard?area=mathematical-analysis&topic=functions-and-sequences&type=${slug}`));
  expect(links.filter(link => link.getAttribute('aria-current') === 'page').map(link => link.textContent)).toEqual(['Exact infimum and supremum']);
  // Only the sequences entry holds the current type, so only it opens.
  const sequences = [...analysis.querySelectorAll<HTMLDetailsElement>('details.pl-local-topic-group')];
  expect(sequences.map(item => [item.querySelector(':scope > summary')?.textContent, item.open])).toEqual([
    ['Functions and sequences', false], ['Limits, monotonicity and bounds', true],
  ]);
  await act(async () => root.unmount()); element.remove();
  window.history.replaceState(null, '', '/');
});
