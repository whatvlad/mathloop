// @vitest-environment jsdom
import { act } from 'react';
import { createRoot } from 'react-dom/client';
import { expect, it, vi } from 'vitest';
import { LocalAnalysisPreview } from './localAnalysisPreview';

it('shows three named Analysis levels and maps them to supported topic levels', async () => {
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  const host = document.createElement('div');
  document.body.append(host);
  const root = createRoot(host);
  vi.stubGlobal('fetch', vi.fn(async (path: string, init?: RequestInit) => new Response(JSON.stringify(
    path.endsWith('/topics') ? { items: [
      { slug: 'logic-and-propositions', levels: [1, 2, 3, 4] },
      { slug: 'functions-and-sequences', levels: [1, 2, 3, 4, 5] },
    ] } : { id: 'test', statement: String.raw`\text{Calculate }1+2`, ...(init?.body ? JSON.parse(String(init.body)) : {}) },
  ), { status: 200 })));
  await act(async () => root.render(<LocalAnalysisPreview />));

  const chooseTopic = (name: string) => [...host.querySelectorAll('details.pl-local-topic-group')]
    .find(item => item.querySelector(':scope > summary')?.textContent === name)! as HTMLDetailsElement;
  const levels = () => host.querySelector<HTMLSelectElement>('select')!;
  const generate = async (label: string, expectedLevel: number, exerciseType?: string) => {
    await act(async () => {
      levels().value = label;
      levels().dispatchEvent(new Event('change', { bubbles: true }));
    });
    expect(host.querySelector('.pl-problem')).toBeNull();
    await act(async () => [...host.querySelectorAll('button')]
      .find(button => button.textContent?.includes('Generate problem'))!.click());
    expect(JSON.parse(String(vi.mocked(fetch).mock.calls.at(-1)![1]?.body))).toMatchObject({ level: expectedLevel, ...(exerciseType ? { exerciseType } : {}) });
    expect(host.querySelector('.pl-dots')?.getAttribute('aria-label')).toBe(`Difficulty ${Number(label)} of 3`);
  };

  await act(async () => [...host.querySelectorAll('button')]
    .find(button => button.textContent === 'Logic and propositions')!.click());
  expect([...levels().options].map(option => option.text)).toEqual(['Basic', 'Middle', 'Advanced']);
  await generate('1', 1);
  await generate('2', 3);
  await generate('3', 4);

  const functions = chooseTopic('Functions and sequences');
  await act(async () => (functions.querySelector(':scope > summary') as HTMLElement).click());
  const ranges = [...host.querySelectorAll('details.pl-local-exercise-group')]
    .find(item => item.querySelector(':scope > summary')?.textContent === 'Ranges, composition and inverse functions')! as HTMLDetailsElement;
  await act(async () => (ranges.querySelector(':scope > summary') as HTMLElement).click());
  await act(async () => [...host.querySelectorAll('button')]
    .find(button => button.textContent === 'Function composition')!.click());
  expect([...levels().options].map(option => option.text)).toEqual(['Basic', 'Middle', 'Advanced']);
  await generate('1', 1, 'function-composition');
  await generate('2', 2, 'function-composition');
  await generate('3', 3, 'function-composition');

  await act(async () => root.unmount());
  vi.unstubAllGlobals();
  host.remove();
});

it('keeps Mixed practice out of every Analysis topic submenu until it is added at the end', async () => {
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  const host = document.createElement('div');
  document.body.append(host);
  const root = createRoot(host);
  vi.stubGlobal('fetch', vi.fn(async () => new Response(JSON.stringify({ items: [
    { slug: 'logic-and-propositions', levels: [1, 2, 3, 4] },
    { slug: 'functions-and-sequences', levels: [1, 2, 3, 4, 5] },
    { slug: 'limits-and-continuity', levels: [1, 2, 3, 4, 5] },
  ] }), { status: 200 })));
  await act(async () => root.render(<LocalAnalysisPreview />));

  expect([...host.querySelectorAll('button')].filter(button => button.textContent === 'Mixed practice')).toHaveLength(0);

  await act(async () => root.unmount());
  vi.unstubAllGlobals();
  host.remove();
});

it('lists the section 02 sequence types in matrix order under their own entry and requests them by type', async () => {
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  const host = document.createElement('div');
  document.body.append(host);
  const root = createRoot(host);
  vi.stubGlobal('fetch', vi.fn(async (path: string, init?: RequestInit) => new Response(JSON.stringify(
    path.endsWith('/topics') ? { items: [{ slug: 'functions-and-sequences', levels: [1, 2, 3, 4, 5] }] }
      : { id: 'test', statement: String.raw`\text{Calculate }1+2`, ...(init?.body ? JSON.parse(String(init.body)) : {}) },
  ), { status: 200 })));
  await act(async () => root.render(<LocalAnalysisPreview />));

  const topicGroups = [...host.querySelectorAll('details.pl-local-topic-group')];
  expect(topicGroups.map(item => item.querySelector(':scope > summary')?.textContent)).toEqual([
    'Functions and sequences', 'Limits, monotonicity and bounds',
  ]);
  const sequences = topicGroups[1] as HTMLDetailsElement;
  expect(sequences.closest('details.pl-practice-sidebar-group')?.querySelector(':scope > summary')?.textContent).toBe('Numeric sequences');
  const buttons = [...sequences.querySelectorAll<HTMLButtonElement>(':scope > ul > li > button')];
  // No mixed practice here: the entry holds only the four types, in 02.01-02.04 order.
  expect(buttons.map(button => button.textContent)).toEqual([
    'Limit of a rational or root sequence', 'Monotonicity and the index range', 'Exact infimum and supremum', 'Exponential limits and e',
  ]);
  // Section 02 types stay out of the Topic 01 entry.
  expect(topicGroups[0].textContent).not.toContain('Exact infimum and supremum');

  await act(async () => (sequences.querySelector(':scope > summary') as HTMLElement).click());
  await act(async () => buttons[2].click());
  const levels = host.querySelector<HTMLSelectElement>('select')!;
  expect([...levels.options].map(option => option.text)).toEqual(['Basic', 'Middle', 'Advanced']);
  await act(async () => {
    levels.value = '3';
    levels.dispatchEvent(new Event('change', { bubbles: true }));
  });
  await act(async () => [...host.querySelectorAll('button')]
    .find(button => button.textContent?.includes('Generate problem'))!.click());
  expect(JSON.parse(String(vi.mocked(fetch).mock.calls.at(-1)![1]?.body)))
    .toEqual({ topic: 'functions-and-sequences', level: 3, exerciseType: 'sequence-bounds' });

  await act(async () => root.unmount());
  vi.unstubAllGlobals();
  host.remove();
});

it('shows Section 04 types only under continuity and asymptotes in the local preview', async () => {
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  const host = document.createElement('div');
  document.body.append(host);
  const root = createRoot(host);
  vi.stubGlobal('fetch', vi.fn(async (path: string) => new Response(JSON.stringify(
    path.endsWith('/topics')
      ? { items: [{ slug: 'limits-and-continuity', levels: [1, 2, 3, 4, 5] }] }
      : { id: 'test', statement: String.raw`\\text{Find a root}`, ...(path.endsWith('/problems') ? { topic: 'limits-and-continuity', level: 1 } : {}) },
  ), { status: 200 })));
  await act(async () => root.render(<LocalAnalysisPreview />));

  expect(host.textContent).toContain('Topics 01–07');
  const groups = [...host.querySelectorAll('details.pl-local-topic-group')];
  expect(groups.map(group => group.querySelector(':scope > summary')?.textContent)).toEqual([
    'Function limits', 'Continuity and asymptotes',
  ]);
  const functionTypes = [...groups[0].querySelectorAll<HTMLButtonElement>(':scope > ul > li > button')];
  const continuityTypes = [...groups[1].querySelectorAll<HTMLButtonElement>(':scope > ul > li > button')];
  expect(functionTypes).toHaveLength(5);
  expect(continuityTypes.map(button => button.textContent)).toEqual([
    'Continuity and discontinuity', 'Straight-line asymptotes', 'Approximate a root with an error bound',
  ]);
  expect(groups[0].textContent).not.toContain('Straight-line asymptotes');

  await act(async () => continuityTypes[2].click());
  expect([...host.querySelectorAll<HTMLOptionElement>('select option')].map(option => option.text)).toEqual(['Basic', 'Middle', 'Advanced']);
  await act(async () => [...host.querySelectorAll('button')]
    .find(button => button.textContent?.includes('Generate problem'))!.click());
  expect(JSON.parse(String(vi.mocked(fetch).mock.calls.at(-1)![1]?.body))).toMatchObject({
    topic: 'limits-and-continuity', level: 1, exerciseType: 'root-approximation',
  });

  await act(async () => root.unmount());
  vi.unstubAllGlobals();
  host.remove();
});

it('lists all Section 06 exercise types and requests a selected type in the local preview', async () => {
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  const host = document.createElement('div');
  document.body.append(host);
  const root = createRoot(host);
  vi.stubGlobal('fetch', vi.fn(async (path: string) => new Response(JSON.stringify(
    path.endsWith('/topics')
      ? { items: [{ slug: 'differential-calculus', levels: [1, 2, 3] }] }
      : { id: 'test', statement: String.raw`\\text{Find the tangent line}`, ...(path.endsWith('/problems') ? { topic: 'differential-calculus', level: 1 } : {}) },
  ), { status: 200 })));
  await act(async () => root.render(<LocalAnalysisPreview />));
  expect(host.textContent).toContain('Topics 01–07');

  const group = [...host.querySelectorAll('details.pl-local-topic-group')]
    .find(item => item.querySelector(':scope > summary')?.textContent === 'Derivative applications')! as HTMLDetailsElement;
  const types = [...group.querySelectorAll<HTMLButtonElement>(':scope > ul > li > button')];
  expect(types.map(button => button.textContent)).toEqual([
    'Tangent and normal lines', 'Intervals of monotonicity', 'Local extrema',
    'Largest and smallest values on a set', 'Convexity and inflection points', 'Mean Value Theorem',
    'Limits using L’Hôpital’s rule', 'Applied optimization', 'Rates of change and related rates',
  ]);
  await act(async () => types[0].click());
  expect([...host.querySelectorAll<HTMLOptionElement>('select option')].map(option => option.text))
    .toEqual(['Basic', 'Middle', 'Advanced']);
  await act(async () => [...host.querySelectorAll('button')]
    .find(button => button.textContent?.includes('Generate problem'))!.click());
  expect(JSON.parse(String(vi.mocked(fetch).mock.calls.at(-1)![1]?.body))).toMatchObject({
    topic: 'differential-calculus', level: 1, exerciseType: 'tangent-normal-line',
  });

  await act(async () => root.unmount());
  vi.unstubAllGlobals();
  host.remove();
});

it('lists all Section 07 exercise types and requests a selected type in the local preview', async () => {
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  const host = document.createElement('div');
  document.body.append(host);
  const root = createRoot(host);
  vi.stubGlobal('fetch', vi.fn(async (path: string) => new Response(JSON.stringify(
    path.endsWith('/topics')
      ? { items: [{ slug: 'basic-integrals', levels: [1, 2, 3] }] }
      : { id: 'test', statement: String.raw`\\int x\\,dx`, ...(path.endsWith('/problems') ? { topic: 'basic-integrals', level: 1 } : {}) },
  ), { status: 200 })));
  await act(async () => root.render(<LocalAnalysisPreview />));

  const group = [...host.querySelectorAll('details.pl-local-topic-group')]
    .find(item => item.querySelector(':scope > summary')?.textContent === 'Indefinite integrals and their methods')! as HTMLDetailsElement;
  const types = [...group.querySelectorAll<HTMLButtonElement>(':scope > ul > li > button')];
  expect(types.map(button => button.textContent)).toEqual([
    'Table-based antiderivative', 'Integration by substitution', 'Integration by parts',
    'Integral of a rational function', 'Trigonometric integral', 'Choosing and combining integration methods',
  ]);
  await act(async () => types[0].click());
  expect([...host.querySelectorAll<HTMLOptionElement>('select option')].map(option => option.text))
    .toEqual(['Basic', 'Middle', 'Advanced']);
  await act(async () => [...host.querySelectorAll('button')]
    .find(button => button.textContent?.includes('Generate problem'))!.click());
  expect(JSON.parse(String(vi.mocked(fetch).mock.calls.at(-1)![1]?.body))).toMatchObject({
    topic: 'basic-integrals', level: 1, exerciseType: 'table-antiderivative',
  });

  await act(async () => root.unmount());
  vi.unstubAllGlobals();
  host.remove();
});

it('groups every Functions and sequences exercise by mathematical objective', async () => {
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  const host = document.createElement('div');
  document.body.append(host);
  const root = createRoot(host);
  vi.stubGlobal('fetch', vi.fn(async () => new Response(JSON.stringify({ items: [
    { slug: 'functions-and-sequences', levels: [1, 2, 3, 4] },
  ] }), { status: 200 })));
  await act(async () => root.render(<LocalAnalysisPreview />));
  const topic = [...host.querySelectorAll('details.pl-local-topic-group')]
    .find(item => item.querySelector(':scope > summary')?.textContent === 'Functions and sequences')! as HTMLDetailsElement;
  await act(async () => (topic.querySelector(':scope > summary') as HTMLElement).click());

  const groups = [...host.querySelectorAll('details.pl-local-exercise-group')];
  expect(groups.map(group => group.querySelector(':scope > summary')?.textContent)).toEqual([
    'Algebraic and logarithmic domains',
    'Inverse trigonometric domains',
    'Piecewise and mixed-domain practice',
    'Ranges, composition and inverse functions',
  ]);
  const exerciseButtons = groups.flatMap(group => [...group.querySelectorAll(':scope > ul > li > button')]);
  expect(exerciseButtons).toHaveLength(20);
  expect(exerciseButtons.map(button => button.textContent).sort()).toEqual([
    'Arccosine of a square', 'Arccotangent domain', 'Arcsine of a linear expression', 'Arcsine of a square', 'Function composition',
    'Arctangent of a fraction', 'Domain of a piecewise function', 'Domain practice', 'Fraction with a possible cancellation',
    'Fourth-power root domain', 'Inverse of a shifted quadratic', 'Inverse of a restricted semicircle', 'Logarithm of a fraction', 'Range of a composition', 'Range of a function',
    'Range with absolute value', 'Rational function domain', 'Root in denominator', 'Root over a quadratic',
    'Square-root domain',
  ].sort());

  const algebraicDomains = groups[0] as HTMLDetailsElement;
  await act(async () => (algebraicDomains.querySelector(':scope > summary') as HTMLElement).click());
  await act(async () => [...algebraicDomains.querySelectorAll('button')].find(button => button.textContent === 'Logarithm of a fraction')!.click());
  expect([...host.querySelector<HTMLSelectElement>('select')!.options].map(option => option.text))
    .toEqual(['Basic', 'Middle', 'Advanced']);

  const rangesAndInverses = groups[3] as HTMLDetailsElement;
  await act(async () => (rangesAndInverses.querySelector(':scope > summary') as HTMLElement).click());
  await act(async () => [...rangesAndInverses.querySelectorAll('button')]
    .find(button => button.textContent === 'Inverse of a shifted quadratic')!.click());
  expect([...host.querySelector<HTMLSelectElement>('select')!.options].map(option => option.text))
    .toEqual(['Basic', 'Middle', 'Advanced']);
  await act(async () => [...rangesAndInverses.querySelectorAll('button')]
    .find(button => button.textContent === 'Inverse of a restricted semicircle')!.click());
  const semicircleLevel = host.querySelector<HTMLSelectElement>('select')!;
  expect([...host.querySelector<HTMLSelectElement>('select')!.options].map(option => option.text))
    .toEqual(['Basic', 'Middle', 'Advanced']);
  for (const level of ['1', '2', '3']) {
    await act(async () => { semicircleLevel.value = level; semicircleLevel.dispatchEvent(new Event('change', { bubbles: true })); });
    await act(async () => [...host.querySelectorAll('button')]
      .find(item => item.textContent === 'Generate problem')!.click());
    expect(JSON.parse(String(vi.mocked(fetch).mock.calls.at(-1)![1]?.body))).toMatchObject({
      topic: 'functions-and-sequences', level: Number(level), exerciseType: 'inverse-semicircle',
    });
  }

  await act(async () => root.unmount());
  vi.unstubAllGlobals();
  host.remove();
});

it('opens the Analysis tree and practices without an account', async () => {
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  const host = document.createElement('div');
  document.body.append(host);
  const root = createRoot(host);
  vi.stubGlobal('fetch', vi.fn(async (path: string) => new Response(JSON.stringify(
    path.endsWith('/topics') ? { items: [
      { slug: 'logic-and-propositions', levels: [1, 2, 3, 4] },
      { slug: 'functions-and-sequences', levels: [1, 2, 3, 4, 5] },
      { slug: 'exponential-and-logarithmic', levels: [1, 2, 3, 4] },
      { slug: 'trigonometric-functions', levels: [1, 2, 3, 4, 5] },
    ] } : path.endsWith('/problems') ? { id: 'test', statement: String.raw`\text{Calculate }1+2`, topic: 'logic-and-propositions', level: 1,
      promptVisual: { kind: 'plot2d', version: 1, title: 'Given graph', description: 'A given line.', x: [-1, 1], y: [-1, 1], xLabel: 'x', yLabel: 'y', paths: [], points: [] } }
      : path.endsWith('/answer') ? { answerLatex: '3' }
        : path.endsWith('/solution') ? { steps: [{ say: 'Add the numbers.', latex: '3' }] }
          : { result: 'incorrect' },
  ), { status: 200 })));
  await act(async () => root.render(<LocalAnalysisPreview />));
  expect(host.textContent).toContain('Functions, logic and elementary transformations');
  expect(host.textContent).toContain('Local preview');
  expect(host.textContent).not.toContain('Sign in');
  const button = (name: string) => [...host.querySelectorAll('button')].find(item => item.textContent?.includes(name))!;
  const topicGroup = (name: string) => [...host.querySelectorAll('details.pl-local-topic-group')].find(item => item.querySelector(':scope > summary')?.textContent === name)! as HTMLDetailsElement;
  const chooseExercise = async (name: string, groupName: string) => {
    const group = [...host.querySelectorAll('details.pl-local-exercise-group')]
      .find(item => item.querySelector(':scope > summary')?.textContent === groupName)! as HTMLDetailsElement;
    if (!group.open) await act(async () => (group.querySelector(':scope > summary') as HTMLElement).click());
    await act(async () => button(name).click());
  };
  const functions = topicGroup('Functions and sequences');
  expect(functions.open).toBe(false);
  await act(async () => functions.querySelector('summary')!.click());
  expect(functions.open).toBe(true);
  await chooseExercise('Logarithm of a fraction', 'Algebraic and logarithmic domains');
  expect(host.querySelector<HTMLSelectElement>('select')!.value).toBe('1');
  expect(host.querySelectorAll('select option')).toHaveLength(3);
  expect(host.textContent).not.toContain('Exercise type');
  await act(async () => button('Generate problem').click());
  expect(JSON.parse(String(vi.mocked(fetch).mock.calls.at(-1)![1]?.body))).toMatchObject({ topic: 'functions-and-sequences', level: 1, exerciseType: 'domain-log-ratio' });
  await act(async () => button('Logic and propositions').click());
  await act(async () => button('Generate problem').click());
  expect(host.querySelector('.pl-problem')).not.toBeNull();
  expect(host.querySelector('.pl-geometry-statement')?.textContent).toContain('Calculate');
  expect(host.textContent).toContain('Given graph');
  expect(host.textContent).not.toContain('Add the numbers.');
  await act(async () => button('Show solution').click());
  expect(host.textContent).toContain('Add the numbers.');
  await act(async () => (functions.querySelector('button') as HTMLButtonElement).click());
  expect(host.querySelector('.pl-problem')).toBeNull();
  expect([...host.querySelector<HTMLSelectElement>('select')!.options].map(option => option.text))
    .toEqual(['Basic', 'Middle', 'Advanced']);
  await chooseExercise('Square-root domain', 'Algebraic and logarithmic domains');
  await act(async () => button('Generate problem').click());
  expect(JSON.parse(String(vi.mocked(fetch).mock.calls.at(-1)![1]?.body))).toMatchObject({ topic: 'functions-and-sequences', level: 1, exerciseType: 'domain-parabola' });
  await chooseExercise('Root in denominator', 'Algebraic and logarithmic domains');
  await act(async () => button('Generate problem').click());
  expect(JSON.parse(String(vi.mocked(fetch).mock.calls.at(-1)![1]?.body))).toMatchObject({ topic: 'functions-and-sequences', level: 1, exerciseType: 'domain-quotient' });
  await chooseExercise('Logarithm of a fraction', 'Algebraic and logarithmic domains');
  await act(async () => button('Generate problem').click());
  expect(JSON.parse(String(vi.mocked(fetch).mock.calls.at(-1)![1]?.body))).toMatchObject({ topic: 'functions-and-sequences', level: 1, exerciseType: 'domain-log-ratio' });
  await chooseExercise('Domain practice', 'Piecewise and mixed-domain practice');
  const domainLevel = host.querySelector<HTMLSelectElement>('select')!;
  expect([...domainLevel.options].map(option => option.text)).toEqual(['Basic', 'Middle', 'Advanced']);
  await act(async () => button('Generate problem').click());
  expect(JSON.parse(String(vi.mocked(fetch).mock.calls.at(-1)![1]?.body))).toMatchObject({ level: 1, exerciseType: 'domain-mixed' });
  for (const level of ['2', '3']) {
    await act(async () => { domainLevel.value = level; domainLevel.dispatchEvent(new Event('change', { bubbles: true })); });
    expect(host.querySelector('.pl-problem')).toBeNull();
    await act(async () => button('Generate problem').click());
    expect(JSON.parse(String(vi.mocked(fetch).mock.calls.at(-1)![1]?.body))).toMatchObject({ level: Number(level), exerciseType: 'domain-mixed' });
  }
  for (const [name, group] of [
    ['Domain of a piecewise function', 'Piecewise and mixed-domain practice'], ['Arccotangent domain', 'Inverse trigonometric domains'],
    ['Fraction with a possible cancellation', 'Algebraic and logarithmic domains'], ['Arcsine of a square', 'Inverse trigonometric domains'],
    ['Arccosine of a square', 'Inverse trigonometric domains'], ['Arctangent of a fraction', 'Inverse trigonometric domains'],
    ['Arcsine of a linear expression', 'Inverse trigonometric domains'], ['Rational function domain', 'Algebraic and logarithmic domains'],
    ['Root over a quadratic', 'Algebraic and logarithmic domains'], ['Fourth-power root domain', 'Algebraic and logarithmic domains'],
    ['Square-root domain', 'Algebraic and logarithmic domains'], ['Root in denominator', 'Algebraic and logarithmic domains'],
    ['Logarithm of a fraction', 'Algebraic and logarithmic domains'],
  ]) {
    await chooseExercise(name, group);
    expect([...host.querySelector<HTMLSelectElement>('select')!.options].map(option => option.text))
      .toEqual(['Basic', 'Middle', 'Advanced']);
    expect(host.textContent).not.toContain('One difficulty is currently available');
  }
  await act(async () => button('Logarithm values').click());
  const logLevel = host.querySelector<HTMLSelectElement>('select')!;
  expect([...logLevel.options].map(option => option.text)).toEqual(['Basic', 'Middle', 'Advanced']);
  for (const level of ['1', '2', '3']) {
    await act(async () => { logLevel.value = level; logLevel.dispatchEvent(new Event('change', { bubbles: true })); });
    await act(async () => button('Generate problem').click());
    expect(JSON.parse(String(vi.mocked(fetch).mock.calls.at(-1)![1]?.body))).toMatchObject({ topic: 'exponential-and-logarithmic', level: Number(level), exerciseType: 'log-values' });
  }
  await act(async () => button('Logarithmic equations').click());
  const logEquationLevel = host.querySelector<HTMLSelectElement>('select')!;
  expect([...logEquationLevel.options].map(option => option.text)).toEqual(['Basic', 'Middle', 'Advanced']);
  for (const level of ['1', '2', '3']) {
    await act(async () => { logEquationLevel.value = level; logEquationLevel.dispatchEvent(new Event('change', { bubbles: true })); });
    await act(async () => button('Generate problem').click());
    expect(JSON.parse(String(vi.mocked(fetch).mock.calls.at(-1)![1]?.body))).toMatchObject({ topic: 'exponential-and-logarithmic', level: Number(level), exerciseType: 'log-equations' });
  }
  await act(async () => button('Logarithmic inequalities').click());
  const logInequalityLevel = host.querySelector<HTMLSelectElement>('select')!;
  expect([...logInequalityLevel.options].map(option => option.text)).toEqual(['Basic', 'Middle', 'Advanced']);
  for (const level of ['1', '2', '3']) {
    await act(async () => { logInequalityLevel.value = level; logInequalityLevel.dispatchEvent(new Event('change', { bubbles: true })); });
    await act(async () => button('Generate problem').click());
    expect(JSON.parse(String(vi.mocked(fetch).mock.calls.at(-1)![1]?.body))).toMatchObject({ topic: 'exponential-and-logarithmic', level: Number(level), exerciseType: 'log-inequalities' });
  }
  await chooseExercise('Range of a function', 'Ranges, composition and inverse functions');
  const rangeLevel = host.querySelector<HTMLSelectElement>('select')!;
  expect([...rangeLevel.options].map(option => option.text)).toEqual(['Basic', 'Middle', 'Advanced']);
  for (const level of ['1', '2', '3']) {
    await act(async () => { rangeLevel.value = level; rangeLevel.dispatchEvent(new Event('change', { bubbles: true })); });
    await act(async () => button('Generate problem').click());
    expect(JSON.parse(String(vi.mocked(fetch).mock.calls.at(-1)![1]?.body))).toMatchObject({ topic: 'functions-and-sequences', level: Number(level), exerciseType: 'function-range' });
  }
  for (const [name, type] of [['Range with absolute value', 'absolute-range'], ['Range of a composition', 'composed-range']]) {
    await chooseExercise(name, 'Ranges, composition and inverse functions');
    const select = host.querySelector<HTMLSelectElement>('select')!;
    expect([...select.options].map(option => option.text)).toEqual(['Basic', 'Middle', 'Advanced']);
    for (const level of ['1', '2', '3']) {
      await act(async () => { select.value = level; select.dispatchEvent(new Event('change', { bubbles: true })); });
      await act(async () => button('Generate problem').click());
      expect(JSON.parse(String(vi.mocked(fetch).mock.calls.at(-1)![1]?.body))).toMatchObject({ topic: 'functions-and-sequences', level: Number(level), exerciseType: type });
    }
  }
  await chooseExercise('Inverse of a shifted quadratic', 'Ranges, composition and inverse functions');
  const quadraticLevel = host.querySelector<HTMLSelectElement>('select')!;
  expect([...quadraticLevel.options].map(option => option.text)).toEqual(['Basic', 'Middle', 'Advanced']);
  for (const level of ['1', '2', '3']) {
    await act(async () => { quadraticLevel.value = level; quadraticLevel.dispatchEvent(new Event('change', { bubbles: true })); });
    await act(async () => button('Generate problem').click());
    expect(JSON.parse(String(vi.mocked(fetch).mock.calls.at(-1)![1]?.body))).toMatchObject({
      topic: 'functions-and-sequences', level: Number(level), exerciseType: 'inverse-quadratic',
    });
  }
  for (const [name, type] of [['Exponential equations', 'exp-equations'], ['Exponential inequalities', 'exp-inequalities']]) {
    await act(async () => button(name).click());
    const levelSelect = host.querySelector<HTMLSelectElement>('select')!;
    expect([...levelSelect.options].map(option => option.text)).toEqual(['Basic', 'Middle', 'Advanced']);
    for (const level of ['1', '2', '3']) {
      await act(async () => { levelSelect.value = level; levelSelect.dispatchEvent(new Event('change', { bubbles: true })); });
      await act(async () => button('Generate problem').click());
      expect(JSON.parse(String(vi.mocked(fetch).mock.calls.at(-1)![1]?.body))).toMatchObject({ topic: 'exponential-and-logarithmic', level: Number(level), exerciseType: type });
    }
  }
  await act(async () => button('Sine and cosine squares').click());
  const difficulty = [...host.querySelectorAll('label')].find(label => label.textContent?.startsWith('Difficulty'))!.querySelector('select')!;
  expect([...difficulty.options].map(option => option.text)).toEqual(['Basic', 'Middle', 'Advanced']);
  expect(difficulty.value).toBe('2');
  for (const level of ['1', '2', '3']) {
    await act(async () => { difficulty.value = level; difficulty.dispatchEvent(new Event('change', { bubbles: true })); });
    await act(async () => button('Generate problem').click());
    expect(JSON.parse(String(vi.mocked(fetch).mock.calls.at(-1)![1]?.body))).toMatchObject({ topic: 'trigonometric-functions', level: Number(level), exerciseType: 'trig-square' });
  }
  expect([...host.querySelectorAll('button')].filter(candidate => candidate.textContent === 'Mixed practice')).toHaveLength(0);
  await act(async () => root.unmount());
  vi.unstubAllGlobals();
  host.remove();
});

it('offers function composition at Basic, Middle and Advanced levels', async () => {
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  const host = document.createElement('div');
  document.body.append(host);
  const root = createRoot(host);
  vi.stubGlobal('fetch', vi.fn(async () => new Response(JSON.stringify({ items: [
    { slug: 'functions-and-sequences', levels: [1, 2, 3, 4, 5] },
  ] }), { status: 200 })));
  await act(async () => root.render(<LocalAnalysisPreview />));
  await act(async () => [...host.querySelectorAll('button')]
    .find(button => button.textContent === 'Choose topic')!.click());
  const topic = [...host.querySelectorAll('details.pl-local-topic-group')]
    .find(item => item.querySelector(':scope > summary')?.textContent === 'Functions and sequences')! as HTMLDetailsElement;
  await act(async () => (topic.querySelector(':scope > summary') as HTMLElement).click());
  const group = [...host.querySelectorAll('details.pl-local-exercise-group')]
    .find(item => item.querySelector(':scope > summary')?.textContent === 'Ranges, composition and inverse functions')! as HTMLDetailsElement;
  await act(async () => (group.querySelector(':scope > summary') as HTMLElement).click());
  await act(async () => [...group.querySelectorAll('button')]
    .find(button => button.textContent === 'Function composition')!.click());
  expect([...host.querySelector<HTMLSelectElement>('select')!.options].map(option => option.text))
    .toEqual(['Basic', 'Middle', 'Advanced']);
  expect(host.textContent).not.toContain('One difficulty is currently available for this exercise.');
  await act(async () => [...host.querySelectorAll('button')]
    .find(button => button.textContent === 'Generate problem')!.click());
  expect(JSON.parse(String(vi.mocked(fetch).mock.calls.at(-1)![1]?.body))).toMatchObject({
    topic: 'functions-and-sequences', level: 1, exerciseType: 'function-composition',
  });
  const select = host.querySelector<HTMLSelectElement>('select')!;
  await act(async () => {
    select.value = '2';
    select.dispatchEvent(new Event('change', { bubbles: true }));
  });
  await act(async () => [...host.querySelectorAll('button')]
    .find(button => button.textContent === 'Generate problem')!.click());
  expect(JSON.parse(String(vi.mocked(fetch).mock.calls.at(-1)![1]?.body))).toMatchObject({
    topic: 'functions-and-sequences', level: 2, exerciseType: 'function-composition',
  });
  await act(async () => {
    select.value = '3';
    select.dispatchEvent(new Event('change', { bubbles: true }));
  });
  await act(async () => [...host.querySelectorAll('button')]
    .find(button => button.textContent === 'Generate problem')!.click());
  expect(JSON.parse(String(vi.mocked(fetch).mock.calls.at(-1)![1]?.body))).toMatchObject({
    topic: 'functions-and-sequences', level: 3, exerciseType: 'function-composition',
  });
  await act(async () => root.unmount());
  vi.unstubAllGlobals();
  host.remove();
});

it('offers three difficulty levels for trigonometric equations', async () => {
  (globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
  const host = document.createElement('div');
  document.body.append(host);
  const root = createRoot(host);
  const clickButton = (name: string) => [...host.querySelectorAll('button')]
    .find(candidate => candidate.textContent === name)!.click();
  vi.stubGlobal('fetch', vi.fn(async (input: RequestInfo | URL) => {
    const url = String(input);
    return new Response(JSON.stringify(url.endsWith('/topics') ? { items: [
      { slug: 'trigonometric-functions', levels: [1, 2, 3, 4, 5] },
    ] } : {
      id: 'trig-basic',
      topic: 'trigonometric-functions',
      level: 1,
      statement: 'Solve a trigonometric equation.',
      promptVisual: { kind: 'plot2d', version: 1, title: 'Given function', description: 'Given curve and target.', x: [0, 1], y: [-1, 1], paths: [{ label: 'Given curve', points: [[0, 0], [1, 1]] }], points: [] },
    }), { status: 200 });
  }));
  await act(async () => root.render(<LocalAnalysisPreview />));
  await act(async () => clickButton('Choose topic'));
  const topic = [...host.querySelectorAll('details.pl-local-topic-group')]
    .find(item => item.querySelector(':scope > summary')?.textContent === 'Trigonometric functions and equations')! as HTMLDetailsElement;
  await act(async () => (topic.querySelector(':scope > summary') as HTMLElement).click());
  await act(async () => clickButton('Trigonometric equations'));
  const difficulty = [...host.querySelectorAll('label')]
    .find(label => label.textContent?.startsWith('Difficulty'))!.querySelector('select')!;
  expect([...difficulty.options].map(option => option.text)).toEqual(['Basic', 'Middle', 'Advanced']);
  await act(async () => {
    difficulty.value = '2';
    difficulty.dispatchEvent(new Event('change', { bubbles: true }));
  });
  await act(async () => clickButton('Generate problem'));
  expect(JSON.parse(String(vi.mocked(fetch).mock.calls.at(-1)![1]?.body))).toMatchObject({
    topic: 'trigonometric-functions', level: 2, exerciseType: 'trig-equations',
  });
  expect(host.querySelector('.pl-vis')).not.toBeNull();
  await act(async () => root.unmount());
  vi.unstubAllGlobals();
  host.remove();
});
