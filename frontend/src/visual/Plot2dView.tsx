import { useId, useState } from 'react';
import type { Plot2dSpec } from './spec';
import { Axes } from './Axes';
import { linear, xTicks } from './plot';
import { useWidth } from './useWidth';

const TONE_COLORS = {
  given: 'var(--ink-muted)',
  'given-secondary': 'var(--accent)',
  'given-tertiary': 'var(--hl-pink)',
  active: 'var(--correct)',
  domain: 'var(--invalid)',
} as const;

/** Frozen parameter-derived geometry; toggles change visibility only. */
export function Plot2dView({ spec }: { spec: Plot2dSpec }) {
  const id = useId().replace(/:/g, '');
  const [ref, width] = useWidth<HTMLDivElement>();
  const [hidden, setHidden] = useState<Set<number>>(new Set());
  const [showLabels, setShowLabels] = useState(() => spec.points.some(point => point.tone !== undefined));
  const numberLine = spec.layout === 'number-line';
  const height = numberLine ? 150 : Math.max(240, Math.min(380, width * 0.6));
  const sx = linear(spec.x, [35, width - 20]);
  const sy = linear(numberLine ? [-1, 1] : spec.y, [height - 35, 20]);
  const layered = spec.paths.some(path => path.tone !== undefined);
  const shownHatching = numberLine && spec.paths.some((path, index) => path.tone === 'domain' && !hidden.has(index));
  const span = spec.x[1] - spec.x[0];
  const tickCount = Math.max(3, Math.round((width - 55) / (span < 0.01 ? 110 : 70)));
  const tickDigits = Math.min(12, Math.max(3, Math.ceil(-Math.log10(span)) + 2));
  const axisTicks = numberLine ? xTicks(spec.x[0], spec.x[1], tickCount).map(t => ({
    ...t,
    label: span < 0.01 ? String(Number(t.value.toFixed(tickDigits))).replace('-', '−') : t.label,
  })) : [];
  return <figure className={`pl-vis${layered ? ' pl-vis-layered' : ''}`} aria-labelledby={`${id}-title`}>
    <figcaption id={`${id}-title`} className="pl-label">{spec.title}</figcaption>
    <div ref={ref} className="pl-vis-plot"><svg width={width} height={height} viewBox={`0 0 ${width} ${height}`} role="img" aria-label={spec.description}>
      <defs><marker id={`${id}-arrow`} viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="currentColor" /></marker>
        {Object.entries(TONE_COLORS).map(([tone, color]) => <marker key={tone} id={`${id}-arrow-${tone}`} viewBox="0 0 10 10" refX="8" refY="5" markerWidth="10" markerHeight="10" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill={color} /></marker>)}
        {numberLine && <clipPath id={`${id}-plot`}><rect x="35" y="20" width={width - 55} height={height - 55} /></clipPath>}
        {numberLine && <pattern id={`${id}-hatch`} width="8" height="8" patternUnits="userSpaceOnUse"><path d="M-2 2 L2 -2 M0 8 L8 0 M6 10 L10 6" fill="none" stroke="var(--invalid)" strokeWidth="1.4" opacity="0.8" /></pattern>}
      </defs>
      {numberLine ? <g className="pl-vis-axes" data-number-line="true" aria-hidden="true">
        <line className="axis" x1="35" x2={width - 20} y1={sy(0)} y2={sy(0)} markerEnd={`url(#${id}-arrow)`} />
        {axisTicks.map(t => <g key={t.value}>
          <line className="axis" x1={sx(t.value)} x2={sx(t.value)} y1={sy(0) - 4} y2={sy(0) + 4} />
          <text x={sx(t.value)} y={sy(0) + 19} textAnchor="middle">{t.label}</text>
        </g>)}
      </g> : <Axes sx={sx} sy={sy} id={id} />}
      <g clipPath={`url(#${id}-plot)`}>
        {spec.paths.map((path, index) => {
          if (hidden.has(index)) return null;
          const positions = path.points.map(([x]) => sx(x));
          const left = Math.min(...positions); const right = Math.max(...positions);
          const values = path.points.map(([x]) => x);
          const leftOpen = spec.points.some(point => !point.included && point.x === Math.min(...values) && point.y === 0);
          const rightOpen = spec.points.some(point => !point.included && point.x === Math.max(...values) && point.y === 0);
          const slope = Math.min(12, (right - left) / 3);
          return <g key={index}>
            {numberLine && path.tone === 'domain' && <polygon data-domain-region="true" aria-hidden="true" points={`${left},${sy(0)} ${right},${sy(0)} ${right - (rightOpen ? slope : 0)},${sy(0) - 30} ${left + (leftOpen ? slope : 0)},${sy(0) - 30}`} fill={`url(#${id}-hatch)`} />}
            <path data-tone={path.tone} className={path.tone ? 'pl-vis-layer' : undefined} fill="none" stroke="currentColor" strokeWidth={index === 0 ? 2 : 1.5}
              strokeDasharray={!path.tone && index % 2 ? '5 3' : undefined} markerEnd={path.arrow ? `url(#${id}-arrow${path.tone ? `-${path.tone}` : ''})` : undefined}
              d={path.points.map(([x, y], i) => `${i ? 'L' : 'M'}${sx(x)},${sy(y)}`).join(' ') + (path.closed ? ' Z' : '')}><title>{path.label}</title></path>
          </g>;
        })}
        {spec.points.map((point, index) => <g key={index}><circle data-tone={point.tone} className={point.tone ? 'pl-vis-mark' : undefined} cx={sx(point.x)} cy={sy(point.y)} r="4" stroke="currentColor" fill={point.included ? 'currentColor' : 'var(--surface)'}>
          <title>{point.label}: ({point.x}, {point.y}), {point.included ? 'included' : 'excluded'}</title></circle>
          {showLabels && <text className={point.tone ? 'pl-vis-mark-label' : undefined} x={sx(point.x) + (point.labelOffset?.[0] ?? 7)} y={sy(point.y) + (point.labelOffset?.[1] ?? (numberLine ? -35 : -7))} fontSize="12" fill="currentColor">{point.label}</text>}</g>)}
      </g>
      <text x={width - 20} y={height - 6} textAnchor="end" fontSize="12" fill="currentColor">{spec.xLabel}</text>
      {!numberLine && <text x="8" y="14" fontSize="12" fill="currentColor">{spec.yLabel}</text>}
    </svg></div>
    <div className="pl-chips">{spec.paths.map((path, index) => <label key={index}><input type="checkbox" checked={!hidden.has(index)} onChange={() => setHidden(old => {
      const next = new Set(old); if (next.has(index)) next.delete(index); else next.add(index); return next;
    })} /> {path.tone && <span aria-hidden="true" className="pl-vis-key" data-tone={path.tone} />} {path.label}</label>)}</div>
    {spec.points.length > 0 && <label className="pl-vis-toggle"><input type="checkbox" checked={showLabels} onChange={event => setShowLabels(event.target.checked)} /> Show point labels</label>}
    <p className="pl-small">{spec.description}{shownHatching && ` Hatching marks allowed ${spec.xLabel} values.`}</p>
  </figure>;
}
