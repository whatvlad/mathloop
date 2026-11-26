// @vitest-environment jsdom
import { act } from 'react';
import { createRoot } from 'react-dom/client';
import { expect, it } from 'vitest';
import { parseVisual, type Plot2dSpec } from './spec';
import { Plot2dView } from './Plot2dView';

const spec: Plot2dSpec = { kind: 'plot2d', version: 1, title: 'Tangent', description: 'The curve and its tangent at the contact point.',
  x: [-1, 3], y: [-2, 6], xLabel: 'x', yLabel: 'height', paths: [{ label: 'Tangent', points: [[0, 0], [2, 4]], closed: false, arrow: true }],
  points: [{ label: 'Contact', x: 1, y: 2, included: false }] };

it('validates bounded geometry and strips unrelated private fields', () => {
  expect(parseVisual({ ...spec, expected: 999 })).toEqual(spec);
  for (const bad of [{ ...spec, x: [1, 1] }, { ...spec, title: '<script>' }, { ...spec, paths: Array(9).fill(spec.paths[0]) },
    { ...spec, points: [{ ...spec.points[0], y: Infinity }] }, { ...spec, paths: [{ ...spec.paths[0], closed: 'false' }] }]) expect(parseVisual(bad)).toBeUndefined();
});

it('accepts distinct labelled colors for three given curves and deliberate marker label offsets', () => {
  const colored = parseVisual({
    ...spec,
    paths: [
      { ...spec.paths[0], tone: 'given' },
      { ...spec.paths[0], label: 'Given g', tone: 'given-secondary' },
      { ...spec.paths[0], label: 'Given h', tone: 'given-tertiary' },
    ],
    points: [{ ...spec.points[0], labelOffset: [7, -42] }],
  });
  expect(colored?.kind).toBe('plot2d');
  if (colored?.kind !== 'plot2d') return;
  expect(colored.paths.map(path => path.tone)).toEqual(['given', 'given-secondary', 'given-tertiary']);
  expect(colored.points[0].labelOffset).toEqual([7, -42]);
});

it('renders accessible parameter geometry with explicit endpoint closure and visibility controls', () => {
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  const element = document.createElement('div'); document.body.append(element); const root = createRoot(element);
  try {
    act(() => root.render(<Plot2dView spec={spec} />));
    expect(element.querySelector('svg')!.getAttribute('aria-label')).toBe(spec.description);
    expect(element.querySelector('circle')!.getAttribute('fill')).toBe('var(--surface)');
    expect(element.querySelector('path[marker-end]')).not.toBeNull();
    expect(element.querySelector('circle title')!.textContent).toContain('Contact: (1, 2), excluded');
    expect([...element.querySelectorAll('text')].some(node => node.textContent === 'Contact')).toBe(false);
    act(() => element.querySelectorAll<HTMLInputElement>('input[type=checkbox]')[1].click());
    expect([...element.querySelectorAll('text')].some(node => node.textContent === 'Contact')).toBe(true);
    act(() => element.querySelector<HTMLInputElement>('input[type=checkbox]')!.click());
    expect(element.querySelector('path[marker-end]')).toBeNull();
    expect(element.textContent).toContain('height');
  } finally { act(() => root.unmount()); element.remove(); }
});

it('validates and displays semantic plot layers with labelled closed endpoints', () => {
  const colored = { ...spec, paths: [
    { ...spec.paths[0], label: 'Radicand graph', tone: 'given' },
    { ...spec.paths[0], label: 'Radicand is nonnegative', tone: 'active', arrow: false },
    { ...spec.paths[0], label: 'Allowed x values', tone: 'domain', arrow: false },
  ], points: [{ ...spec.points[0], label: '1', included: true, tone: 'domain' }] };
  const validated = parseVisual(colored) as Plot2dSpec;
  expect(validated.paths.map(path => path.tone)).toEqual(['given', 'active', 'domain']);
  expect(parseVisual({ ...colored, paths: [{ ...colored.paths[0], tone: 'invalid' }] })).toBeUndefined();
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  const element = document.createElement('div'); document.body.append(element); const root = createRoot(element);
  try {
    act(() => root.render(<Plot2dView spec={validated} />));
    expect(element.querySelector('figure.pl-vis-layered')).not.toBeNull();
    expect(element.querySelector('[data-domain-region]')).toBeNull();
    expect(element.querySelector('path[data-tone="active"]')).not.toBeNull();
    expect(element.querySelector('circle[data-tone="domain"]')?.getAttribute('fill')).toBe('currentColor');
    expect([...element.querySelectorAll('text')].some(node => node.textContent === '1')).toBe(true);
    expect(element.textContent).toContain('Allowed x values');
    const layers = element.querySelectorAll<HTMLInputElement>('input[type=checkbox]');
    act(() => layers[1].click());
    expect(element.querySelector('path[data-tone="active"]')).toBeNull();
  } finally { act(() => root.unmount()); element.remove(); }
});

it('renders an interval as a number line with distinct open and closed endpoints', () => {
  const line = { ...spec, layout: 'number-line', title: 'Domain', description: 'The open point is excluded and the filled point is included.',
    x: [-3, 4], y: [-1, 1], paths: [{ label: 'Allowed x values', points: [[-2, 0], [3, 0]], closed: false, arrow: false, tone: 'domain' }],
    points: [{ label: '-2', x: -2, y: 0, included: false, tone: 'domain' }, { label: '3', x: 3, y: 0, included: true, tone: 'domain' }] };
  const validated = parseVisual(line) as Plot2dSpec;
  expect(validated.layout).toBe('number-line');
  expect(parseVisual({ ...line, layout: 'other' })).toBeUndefined();
  expect(parseVisual({ ...line, points: [{ ...line.points[0], y: 0.5 }] })).toBeUndefined();
  expect(parseVisual({ ...line, paths: [{ ...line.paths[0], points: [[-2, 0], [3, 0.5]] }] })).toBeUndefined();
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  const element = document.createElement('div'); document.body.append(element); const root = createRoot(element);
  try {
    act(() => root.render(<Plot2dView spec={validated} />));
    expect(element.querySelector('[data-number-line]')).not.toBeNull();
    expect(element.querySelectorAll('circle[data-tone="domain"]')[0].getAttribute('fill')).toBe('var(--surface)');
    expect(element.querySelectorAll('circle[data-tone="domain"]')[1].getAttribute('fill')).toBe('currentColor');
    expect(element.querySelector('.pl-vis-axes .grid')).toBeNull();
    expect(element.textContent).toContain('The open point is excluded');
    const region = element.querySelector<SVGPolygonElement>('polygon[data-domain-region]')!;
    const x = (value: number) => 35 + ((value + 3) / 7) * (640 - 55);
    const corners = region.getAttribute('points')!.split(' ').map(p => p.split(',').map(Number));
    expect(corners[0][0]).toBeCloseTo(x(-2));
    expect(corners[1][0]).toBeCloseTo(x(3));
    expect(corners[3][0]).toBeGreaterThan(corners[0][0]);
    expect(corners[2][0]).toBeCloseTo(corners[1][0]);
    expect(element.querySelector('pattern path')).not.toBeNull();
    expect(element.textContent).toContain('Hatching marks allowed x values');
    act(() => element.querySelector<HTMLInputElement>('input[type=checkbox]')!.click());
    expect(element.querySelector('[data-domain-region]')).toBeNull();
    expect(element.querySelector('path[data-tone="domain"]')).toBeNull();
    expect(element.textContent).not.toContain('Hatching marks allowed x values');
  } finally { act(() => root.unmount()); element.remove(); }
});

it('colors arrows on the two solution rays and points them outwards', () => {
  const line = { ...spec, layout: 'number-line', x: [-4, 5], y: [-1, 1], paths: [
    { label: 'Left ray', points: [[-2, 0], [-3.75, 0]], closed: false, arrow: true, tone: 'domain' },
    { label: 'Right ray', points: [[3, 0], [4.75, 0]], closed: false, arrow: true, tone: 'domain' },
  ], points: [{ label: '-2', x: -2, y: 0, included: false, tone: 'domain' }, { label: '3', x: 3, y: 0, included: true, tone: 'domain' }] };
  const validated = parseVisual(line) as Plot2dSpec;
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  const element = document.createElement('div'); document.body.append(element); const root = createRoot(element);
  try {
    act(() => root.render(<Plot2dView spec={validated} />));
    const paths = [...element.querySelectorAll('path[data-tone="domain"]')];
    expect(paths).toHaveLength(2);
    const endpoints = element.querySelectorAll('circle[data-tone="domain"]');
    expect(endpoints[0].getAttribute('fill')).toBe('var(--surface)');
    expect(endpoints[1].getAttribute('fill')).toBe('currentColor');
    for (const path of paths) {
      const id = path.getAttribute('marker-end')!.slice(5, -1);
      expect(element.querySelector(`[id="${id}"] path`)?.getAttribute('fill')).toBe('var(--invalid)');
    }
    expect(validated.paths[0].points[1][0]).toBeLessThan(validated.paths[0].points[0][0]);
    expect(validated.paths[1].points[1][0]).toBeGreaterThan(validated.paths[1].points[0][0]);
    const regions = [...element.querySelectorAll<SVGPolygonElement>('polygon[data-domain-region]')];
    expect(regions).toHaveLength(2);
    const leftCorners = regions[0].getAttribute('points')!.split(' ').map(p => p.split(',').map(Number));
    const rightCorners = regions[1].getAttribute('points')!.split(' ').map(p => p.split(',').map(Number));
    expect(leftCorners[1][0]).toBeLessThan(rightCorners[0][0]);
    expect(leftCorners[2][0]).toBeLessThan(leftCorners[1][0]);
    act(() => element.querySelector<HTMLInputElement>('input[type=checkbox]')!.click());
    expect(element.querySelectorAll('polygon[data-domain-region]')).toHaveLength(1);
  } finally { act(() => root.unmount()); element.remove(); }
});

it('keeps hatch patterns separate when a solution contains multiple number lines', () => {
  const line: Plot2dSpec = { ...spec, layout: 'number-line',
    paths: [{ label: 'Allowed x values', points: [[0, 0], [2, 0]], closed: false, arrow: false, tone: 'domain' }], points: [] };
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  const element = document.createElement('div'); document.body.append(element); const root = createRoot(element);
  try {
    act(() => root.render(<><Plot2dView spec={line} /><Plot2dView spec={line} /></>));
    const figures = [...element.querySelectorAll('figure')];
    const ids = figures.map(figure => figure.querySelector('pattern')!.id);
    expect(new Set(ids).size).toBe(2);
    figures.forEach((figure, index) => expect(figure.querySelector('[data-domain-region]')!.getAttribute('fill')).toBe(`url(#${ids[index]})`));
  } finally { act(() => root.unmount()); element.remove(); }
});

it('keeps number-line ticks distinct for a narrow interval', () => {
  const line: Plot2dSpec = { ...spec, layout: 'number-line', x: [1.998969, 2.003093], y: [-1, 1],
    paths: [{ label: 'Solutions', points: [[2, 0], [971 / 485, 0]], closed: false, arrow: false, tone: 'domain' }],
    points: [{ label: 'L', x: 2, y: 0, included: false, tone: 'domain' }, { label: 'R', x: 971 / 485, y: 0, included: false, tone: 'domain' }] };
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  const element = document.createElement('div'); document.body.append(element); const root = createRoot(element);
  try {
    act(() => root.render(<Plot2dView spec={line} />));
    const labels = [...element.querySelectorAll('[data-number-line] text')].map(node => node.textContent);
    expect(labels.length).toBeGreaterThan(1);
    expect(new Set(labels).size).toBe(labels.length);
  } finally { act(() => root.unmount()); element.remove(); }
});

it('describes hatching using the actual number-line variable', () => {
  const line = { ...spec, layout: 'number-line', xLabel: 'y', x: [-1, 3], y: [-1, 1], paths: [{ label: 'Range', points: [[0, 0], [2, 0]], closed: false, arrow: false, tone: 'domain' }], points: [] };
  const validated = parseVisual(line) as Plot2dSpec;
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  const element = document.createElement('div'); document.body.append(element); const root = createRoot(element);
  try {
    act(() => root.render(<Plot2dView spec={validated} />));
    expect(element.textContent).toContain('Hatching marks allowed y values');
  } finally { act(() => root.unmount()); element.remove(); }
});
