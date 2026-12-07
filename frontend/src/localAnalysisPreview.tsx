import { useEffect, useRef, useState } from 'react';
import { createRoot } from 'react-dom/client';
import '@fontsource/geist/400.css';
import '@fontsource/geist/600.css';
import '@fontsource/geist-mono/400.css';
import '@fontsource/instrument-serif/400.css';
import 'katex/dist/katex.min.css';
import './styles/tokens.css';
import './styles/components.css';
import './styles/app.css';
import './localAnalysisTree.css';
import { Logo } from './components/AppNav';
import { ProblemCard } from './components/ProblemCard';
import { ThemeToggle } from './components/ThemeToggle';
import { analysisExerciseGroups } from './data/analysisExercises';
import { analysisGroups } from './data/analysisGroups';
import { parseAnswerInput } from './data/answerInput';
import { difficultyLabel } from './data/difficultyLabels';
import type { AnswerInputSpec, CheckResult, Difficulty, SolutionStep } from './data/types';
import type { Plot2dSpec, VisualSpec } from './visual/spec';
import { startTheme } from './theme';

type PreviewTopic = { slug: string; levels: Difficulty[] };
type ExerciseChoice = { topic: string; level: Difficulty; type: 'trig-square' | 'trig-equations' | 'function-composition' | 'function-range' | 'absolute-range' | 'composed-range' | 'inverse-quadratic' | 'inverse-semicircle' | 'exp-equations' | 'exp-inequalities' | 'log-values' | 'log-equations' | 'log-inequalities' | 'domain-parabola' | 'domain-quotient' | 'domain-log-ratio' | 'domain-quartic' | 'domain-root-rational' | 'domain-rational' | 'domain-arcsin-affine' | 'domain-arctan-rational' | 'domain-arccos-square' | 'domain-arcsin-square' | 'domain-arccot-affine' | 'domain-quadratic-rational' | 'domain-mixed' | 'domain-piecewise' | 'sequence-limits' | 'sequence-monotonicity' | 'sequence-bounds' | 'sequence-e-limits' | 'limit-finite-point' | 'limit-infinity' | 'limit-standard' | 'limit-one-sided' | 'limit-parameters' | 'continuity-classification' | 'straight-line-asymptotes' | 'root-approximation' | 'derivative-definition' | 'explicit-derivative' | 'higher-order-derivative' | 'implicit-derivative' | 'parametric-derivative' | 'differential-approximation' | 'tangent-normal-line' | 'monotonicity-intervals' | 'local-extrema' | 'global-extrema' | 'convexity-inflections' | 'mean-value-theorem' | 'lhopital-limits' | 'applied-optimization' | 'related-rates'; title: string };
const EXERCISES: ExerciseChoice[] = [
  { topic: 'functions-and-sequences', level: 1, type: 'function-composition', title: 'Function composition' },
  { topic: 'functions-and-sequences', level: 1, type: 'function-range', title: 'Range of a function' },
  { topic: 'functions-and-sequences', level: 1, type: 'absolute-range', title: 'Range with absolute value' },
  { topic: 'functions-and-sequences', level: 1, type: 'composed-range', title: 'Range of a composition' },
  { topic: 'functions-and-sequences', level: 3, type: 'inverse-quadratic', title: 'Inverse of a shifted quadratic' },
  { topic: 'functions-and-sequences', level: 3, type: 'inverse-semicircle', title: 'Inverse of a restricted semicircle' },
  { topic: 'exponential-and-logarithmic', level: 1, type: 'exp-equations', title: 'Exponential equations' },
  { topic: 'exponential-and-logarithmic', level: 1, type: 'exp-inequalities', title: 'Exponential inequalities' },
  { topic: 'exponential-and-logarithmic', level: 1, type: 'log-values', title: 'Logarithm values' },
  { topic: 'exponential-and-logarithmic', level: 1, type: 'log-equations', title: 'Logarithmic equations' },
  { topic: 'exponential-and-logarithmic', level: 1, type: 'log-inequalities', title: 'Logarithmic inequalities' },
  { topic: 'functions-and-sequences', level: 1, type: 'domain-mixed', title: 'Domain practice' },
  { topic: 'functions-and-sequences', level: 1, type: 'domain-piecewise', title: 'Domain of a piecewise function' },
  { topic: 'functions-and-sequences', level: 1, type: 'domain-arccot-affine', title: 'Arccotangent domain' },
  { topic: 'functions-and-sequences', level: 1, type: 'domain-quadratic-rational', title: 'Fraction with a possible cancellation' },
  { topic: 'functions-and-sequences', level: 1, type: 'domain-arcsin-square', title: 'Arcsine of a square' },
  { topic: 'functions-and-sequences', level: 1, type: 'domain-arccos-square', title: 'Arccosine of a square' },
  { topic: 'functions-and-sequences', level: 1, type: 'domain-arctan-rational', title: 'Arctangent of a fraction' },
  { topic: 'functions-and-sequences', level: 1, type: 'domain-arcsin-affine', title: 'Arcsine of a linear expression' },
  { topic: 'functions-and-sequences', level: 1, type: 'domain-rational', title: 'Rational function domain' },
  { topic: 'functions-and-sequences', level: 1, type: 'domain-root-rational', title: 'Root over a quadratic' },
  { topic: 'functions-and-sequences', level: 1, type: 'domain-quartic', title: 'Fourth-power root domain' },
  { topic: 'functions-and-sequences', level: 1, type: 'domain-parabola', title: 'Square-root domain' },
  { topic: 'functions-and-sequences', level: 1, type: 'domain-quotient', title: 'Root in denominator' },
  { topic: 'functions-and-sequences', level: 1, type: 'domain-log-ratio', title: 'Logarithm of a fraction' },
  { topic: 'trigonometric-functions', level: 1, type: 'trig-equations', title: 'Trigonometric equations' },
  { topic: 'trigonometric-functions', level: 2, type: 'trig-square', title: 'Sine and cosine squares' },
  { topic: 'functions-and-sequences', level: 1, type: 'sequence-limits', title: 'Limit of a rational or root sequence' },
  { topic: 'functions-and-sequences', level: 1, type: 'sequence-monotonicity', title: 'Monotonicity and the index range' },
  { topic: 'functions-and-sequences', level: 1, type: 'sequence-bounds', title: 'Exact infimum and supremum' },
  { topic: 'functions-and-sequences', level: 1, type: 'sequence-e-limits', title: 'Exponential limits and e' },
  { topic: 'limits-and-continuity', level: 1, type: 'limit-finite-point', title: 'Limit at a finite point' },
  { topic: 'limits-and-continuity', level: 1, type: 'limit-infinity', title: 'Limit at infinity' },
  { topic: 'limits-and-continuity', level: 1, type: 'limit-standard', title: 'Standard special limits' },
  { topic: 'limits-and-continuity', level: 1, type: 'limit-one-sided', title: 'One-sided and two-sided limits' },
  { topic: 'limits-and-continuity', level: 1, type: 'limit-parameters', title: 'Parameter conditions for limits' },
  { topic: 'limits-and-continuity', level: 1, type: 'continuity-classification', title: 'Continuity and discontinuity' },
  { topic: 'limits-and-continuity', level: 1, type: 'straight-line-asymptotes', title: 'Straight-line asymptotes' },
  { topic: 'limits-and-continuity', level: 1, type: 'root-approximation', title: 'Approximate a root with an error bound' },
  { topic: 'differential-calculus', level: 1, type: 'derivative-definition', title: 'Derivative from its definition' },
  { topic: 'differential-calculus', level: 1, type: 'explicit-derivative', title: 'Derivative of an explicit function' },
  { topic: 'differential-calculus', level: 1, type: 'higher-order-derivative', title: 'Higher-order derivative' },
  { topic: 'differential-calculus', level: 1, type: 'implicit-derivative', title: 'Implicit derivative' },
  { topic: 'differential-calculus', level: 1, type: 'parametric-derivative', title: 'Derivative of a parametric curve' },
  { topic: 'differential-calculus', level: 1, type: 'differential-approximation', title: 'Differential and linear approximation' },
  { topic: 'differential-calculus', level: 1, type: 'tangent-normal-line', title: 'Tangent and normal lines' },
  { topic: 'differential-calculus', level: 1, type: 'monotonicity-intervals', title: 'Intervals of monotonicity' },
  { topic: 'differential-calculus', level: 1, type: 'local-extrema', title: 'Local extrema' },
  { topic: 'differential-calculus', level: 1, type: 'global-extrema', title: 'Largest and smallest values on a set' },
  { topic: 'differential-calculus', level: 1, type: 'convexity-inflections', title: 'Convexity and inflection points' },
  { topic: 'differential-calculus', level: 1, type: 'mean-value-theorem', title: 'Mean Value Theorem' },
  { topic: 'differential-calculus', level: 1, type: 'lhopital-limits', title: 'Limits using L’Hôpital’s rule' },
  { topic: 'differential-calculus', level: 1, type: 'applied-optimization', title: 'Applied optimization' },
  { topic: 'differential-calculus', level: 1, type: 'related-rates', title: 'Rates of change and related rates' },
];
type PreviewProblem = {
  id: string; topic: string; level: Difficulty; statement: string;
  answerInput?: AnswerInputSpec; selfReview?: boolean; promptVisual?: Plot2dSpec; statementVisual?: VisualSpec;
};

async function request(path: string, body?: object): Promise<Record<string, unknown>> {
  const response = await fetch(`/analysis-preview/${path}`, body === undefined ? undefined : {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body),
  });
  if (!response.ok) throw new Error('The local preview is unavailable. Please try again.');
  return await response.json() as Record<string, unknown>;
}

function LocalAnalysisProblem({ topic, choice }: { topic: PreviewTopic; choice: ExerciseChoice | null }) {
  const [level, setLevel] = useState<Difficulty>(choice?.level ?? topic.levels[0]);
  const [problem, setProblem] = useState<PreviewProblem | null>(null);
  const [answer, setAnswer] = useState('');
  const [result, setResult] = useState<CheckResult | null>(null);
  const [shownAnswer, setShownAnswer] = useState<string | null>(null);
  const [solution, setSolution] = useState<SolutionStep[] | null>(null);
  const [visual, setVisual] = useState<VisualSpec | null>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');
  const threeLevels = choice?.type === 'function-composition' || choice?.type === 'trig-equations' || choice?.type === 'trig-square' || choice?.type === 'inverse-quadratic' || choice?.type === 'inverse-semicircle' || (choice?.type.endsWith('range') ?? false) || (choice?.type.startsWith('domain-') ?? false) || (choice?.type.startsWith('log-') ?? false) || (choice?.type.startsWith('exp-') ?? false) || (choice?.type.startsWith('sequence-') ?? false) || (choice?.type.startsWith('limit-') ?? false) || choice?.type === 'continuity-classification' || choice?.type === 'straight-line-asymptotes' || choice?.type === 'root-approximation' || choice?.topic === 'differential-calculus';
  const normalizedTopicLevels = !choice && topic.levels.length >= 3
    ? [topic.levels[0], topic.levels[Math.ceil((topic.levels.length - 1) / 2)], topic.levels.at(-1)!]
    : null;
  const visibleLevel = normalizedTopicLevels
    ? (normalizedTopicLevels.indexOf(level) + 1) as Difficulty
    : level;
  const problemLevel = problem && normalizedTopicLevels
    ? (normalizedTopicLevels.indexOf(problem.level) + 1) as Difficulty
    : problem?.level;
  const pending = useRef(false);
  async function run(action: () => Promise<void>) {
    if (pending.current) return;
    pending.current = true; setBusy(true); setError('');
    try { await action(); }
    catch (failure) { setError(failure instanceof Error ? failure.message : 'The local preview is unavailable.'); }
    finally { pending.current = false; setBusy(false); }
  }
  async function next() {
    const data = await request('problems', { topic: topic.slug, level, ...(choice ? { exerciseType: choice.type } : {}) });
    if (typeof data.id !== 'string' || typeof data.statement !== 'string') throw new Error('The preview returned an invalid problem.');
    setProblem({ id: data.id, statement: data.statement, topic: topic.slug, level,
      answerInput: parseAnswerInput(data.answerInput), selfReview: data.selfReview === true,
      promptVisual: data.promptVisual as Plot2dSpec | undefined, statementVisual: data.statementVisual as VisualSpec | undefined });
    setAnswer(''); setResult(null); setShownAnswer(null); setSolution(null); setVisual(null);
  }
  return <section className="pl-wrap pl-mb-6" aria-label="Local Analysis practice">
    <h1>{choice?.title ?? analysisGroups[0].items.find(item => item.topic === topic.slug)?.title}</h1>
    <p className="pl-small pl-muted">Choose a current practice level. Problems and answers are not saved.</p>
    <label className="pl-label">Difficulty <select className="pl-input" value={visibleLevel} disabled={busy} onChange={event => { const selected = Number(event.target.value) as Difficulty; setLevel(normalizedTopicLevels ? normalizedTopicLevels[selected - 1] : selected); setProblem(null); setSolution(null); setShownAnswer(null); setResult(null); }}>
      {(threeLevels ? [1, 2, 3] as Difficulty[] : choice ? [choice.level] : normalizedTopicLevels ?? topic.levels).map((value, index) => <option value={normalizedTopicLevels ? index + 1 : value} key={value}>{threeLevels ? ['Basic', 'Middle', 'Advanced'][value - 1] : normalizedTopicLevels ? ['Basic', 'Middle', 'Advanced'][index] : `${value} · ${difficultyLabel(topic.slug, value)}`}</option>)}
    </select></label>
    {choice && !threeLevels && <p className="pl-small pl-muted">One difficulty is currently available for this exercise.</p>}
    {error && <p role="alert">{error}</p>}
    {!problem && <button type="button" className="pl-btn pl-btn--secondary" disabled={busy} onClick={() => void run(next)}>Generate problem</button>}
    {problem && <ProblemCard topic={problem.topic} difficulty={problemLevel ?? problem.level} difficultyScale={threeLevels || normalizedTopicLevels ? 3 : 5} problemLatex={problem.statement} wrapStatement
      answerInput={problem.answerInput} selfReview={problem.selfReview} promptVisual={problem.promptVisual} statementVisual={problem.statementVisual}
      answer={answer} onAnswerChange={value => { setAnswer(value); setResult(null); }} result={result} busy={busy}
      onCheck={() => void run(async () => {
        const data = await request(`problems/${problem.id}/check`, { answer });
        if (data.result !== 'correct' && data.result !== 'incorrect' && data.result !== 'invalid' && data.result !== 'missing_constant') throw new Error('Could not check the answer.');
        setResult(data.result);
      })}
      onShowAnswer={() => void run(async () => {
        const data = await request(`problems/${problem.id}/answer`, {});
        if (typeof data.answerLatex !== 'string') throw new Error('Invalid preview answer.');
        setShownAnswer(data.answerLatex);
      })}
      onShowSolution={() => void run(async () => {
        const data = await request(`problems/${problem.id}/solution`, {});
        if (!Array.isArray(data.steps)) throw new Error('Invalid preview solution.');
        setSolution(data.steps as SolutionStep[]); setVisual((data.visual as VisualSpec | undefined) ?? null);
      })}
      onNext={() => void run(next)} answerLatex={shownAnswer} solution={solution} visual={visual} />}
  </section>;
}

/** Separate local entry; it does not simulate a signed-in account. */
export function LocalAnalysisPreview() {
  const [topics, setTopics] = useState<PreviewTopic[]>([]);
  const [selected, setSelected] = useState('logic-and-propositions');
  const [choice, setChoice] = useState<ExerciseChoice | null>(null);
  const [menuOpen, setMenuOpen] = useState(false);
  const [error, setError] = useState('');
  useEffect(() => {
    let active = true;
    void request('topics').then(data => {
      if (!Array.isArray(data.items)) throw new Error('The local topic list is unavailable.');
      if (active) setTopics(data.items as PreviewTopic[]);
    }).catch(() => { if (active) setError('The local topic list is unavailable.'); });
    return () => { active = false; };
  }, []);
  const current = topics.find(topic => topic.slug === selected);
  const selectTopic = (slug: string, nextChoice: ExerciseChoice | null = null) => {
    setSelected(slug); setChoice(nextChoice); setMenuOpen(false);
    if (window.matchMedia?.('(max-width: 760px)').matches) requestAnimationFrame(() => {
      const content = document.querySelector<HTMLElement>('.pl-workspace-content');
      content?.focus({ preventScroll: true }); content?.scrollIntoView({ block: 'start' });
    });
  };
  return <div className="pl-page">
    <header className="pl-nav pl-nav--bare"><Logo to="/practice" /><ThemeToggle /></header>
    <div className="pl-wrap pl-api-notice"><p className="pl-small pl-muted">Local preview · No account required · Topics 01–06</p></div>
    <button type="button" className="pl-btn pl-btn--secondary pl-local-menu-toggle" aria-expanded={menuOpen} aria-controls="local-analysis-topics" onClick={() => setMenuOpen(!menuOpen)}>{menuOpen ? 'Close topics' : 'Choose topic'}</button>
    <div className="pl-workspace"><div id="local-analysis-topics" className={`pl-local-topic-panel${menuOpen ? ' is-open' : ''}`}>
      <aside className="pl-practice-sidebar is-open" aria-label="Practice topics"><div className="pl-sidebar-tree">
        <details open><summary>Mathematical Analysis</summary>
          {analysisGroups.map(group => <details className="pl-practice-sidebar-group" open key={group.title}>
            <summary>{group.title}</summary><ul>{group.items.map(item => {
              const available = topics.find(topic => topic.slug === item.topic);
              if (!available) return null;
              const exercises = EXERCISES.filter(exercise => exercise.topic === available.slug);
              const exerciseRow = (exercise: ExerciseChoice) => <li key={exercise.type}><button type="button" className="pl-sidebar-topic" aria-current={choice?.type === exercise.type ? 'page' : undefined} onClick={() => selectTopic(available.slug, exercise)}>{exercise.title}</button></li>;
              // Section 02 shares Functions and sequences: its entry lists only its own types, without mixed practice.
              if (item.section) {
                const sectionExercises = analysisExerciseGroups(available.slug, undefined, item.section)
                  .flatMap(group => group.exercises.flatMap(entry => exercises.filter(exercise => exercise.type === entry.slug)));
                return sectionExercises.length ? <li key={`${available.slug}:${item.section}`}><details className="pl-local-topic-group">
                  <summary>{item.title}</summary>
                  <ul>{sectionExercises.map(exerciseRow)}</ul>
                </details></li> : null;
              }
              return <li key={available.slug}>{exercises.length ? <details className="pl-local-topic-group">
                <summary>{item.title}</summary>
                <ul>
                  {available.slug === 'functions-and-sequences'
                    ? analysisExerciseGroups(available.slug, undefined, null).map(group => {
                      const groupExercises = group.exercises.flatMap(entry => exercises.filter(exercise => exercise.type === entry.slug));
                      return groupExercises.length ? <li key={group.title}><details className="pl-local-exercise-group">
                        <summary>{group.title}</summary>
                        <ul>{groupExercises.map(exerciseRow)}</ul>
                      </details></li> : null;
                    })
                    : available.slug === 'limits-and-continuity'
                      ? analysisExerciseGroups(available.slug, undefined, null).flatMap(group =>
                        group.exercises.flatMap(entry => exercises.filter(exercise => exercise.type === entry.slug))
                          .map(exerciseRow))
                    : exercises.map(exerciseRow)}
                </ul>
              </details> : <button type="button" className="pl-sidebar-topic" aria-current={selected === available.slug && !choice ? 'page' : undefined} onClick={() => selectTopic(available.slug)}>{item.title}</button>}</li>;
            })}</ul>
          </details>)}
        </details>
      </div></aside>
    </div><div className="pl-workspace-content" tabIndex={-1}>{error ? <p role="alert">{error}</p> : current ? <LocalAnalysisProblem key={`${current.slug}:${choice?.type ?? 'mixed'}`} topic={current} choice={choice} /> : <p role="status">Loading topics…</p>}</div></div>
  </div>;
}

const root = document.getElementById('root');
if (root) { startTheme(); createRoot(root).render(<LocalAnalysisPreview />); }
