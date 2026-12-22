import React from 'react';
import {useCurrentFrame} from 'remotion';
import {BRAND} from '../lib/brand';
import {clampedProgress, easeInOutCubic, easeOutCubic} from '../lib/easing';
import {FONTS, strokeShadowStyle} from '../lib/typography';

export interface CountUpProps {
  from?: number;
  to: number;
  suffix?: string;
  prefix?: string;
  startFrame?: number;
  durationFrames?: number;
  decimals?: number;
  color?: string;
  fontSize?: number;
  style?: React.CSSProperties;
}

/** Tabular-nums eased counter (held steady after reaching `to`). */
export const CountUp: React.FC<CountUpProps> = ({
  from = 0,
  to,
  suffix = '',
  prefix = '',
  startFrame = 0,
  durationFrames = 24,
  decimals = 0,
  color = BRAND.amber,
  fontSize = 120,
  style,
}) => {
  const frame = useCurrentFrame();
  const t = easeOutCubic(clampedProgress(frame, startFrame, durationFrames));
  const value = from + (to - from) * t;

  return (
    <span
      style={{
        fontFamily: FONTS.display,
        fontSize,
        fontWeight: 800,
        lineHeight: 1.05,
        fontVariantNumeric: 'tabular-nums',
        color,
        ...strokeShadowStyle(BRAND.dark, 10),
        ...style,
      }}
    >
      {prefix}
      {value.toFixed(decimals)}
      {suffix}
    </span>
  );
};

export interface BarCompareProps {
  leftLabel?: string;
  leftPct?: number;
  rightLabel?: string;
  rightPct?: number;
  startFrame?: number;
  durationFrames?: number;
  style?: React.CSSProperties;
}

/** Eased vertical bar comparison (defaults: 19% vs 34% car-wash study). */
export const BarCompare: React.FC<BarCompareProps> = ({
  leftLabel = '8 EMPTY',
  leftPct = 19,
  rightLabel = '10 (2 FREE)',
  rightPct = 34,
  startFrame = 0,
  durationFrames = 26,
  style,
}) => {
  const frame = useCurrentFrame();
  const tLeft = easeInOutCubic(clampedProgress(frame, startFrame, durationFrames));
  const tRight = easeInOutCubic(clampedProgress(frame, startFrame + 8, durationFrames));
  const maxPct = 40; // visual ceiling keeps contrast clear

  const barMaxHeight = 280;
  const hLeft = Math.round((leftPct / maxPct) * barMaxHeight * tLeft);
  const hRight = Math.round((rightPct / maxPct) * barMaxHeight * tRight);

  return (
    <div
      style={{
        display: 'flex',
        alignItems: 'flex-end',
        justifyContent: 'center',
        gap: 52,
        height: barMaxHeight + 165,
        padding: '0 12px',
        ...style,
      }}
    >
      {/* Left bar (19%) */}
      <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 14, width: 240}}>
        <CountUp
          to={leftPct}
          suffix="%"
          startFrame={startFrame}
          durationFrames={durationFrames}
          color={BRAND.dark}
          fontSize={86}
          style={{WebkitTextStroke: '0px transparent', textShadow: 'none'}}
        />
        <div
          style={{
            width: 190,
            height: hLeft,
            backgroundColor: BRAND.surfaceAlt,
            borderRadius: '20px 20px 6px 6px',
            border: `4px solid ${BRAND.dark}`,
          }}
        />
        <span
          style={{
            fontFamily: FONTS.ui,
            fontSize: 38,
            fontWeight: 800,
            color: BRAND.dark,
            textAlign: 'center',
          }}
        >
          {leftLabel}
        </span>
      </div>

      {/* Right bar (34%) */}
      <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 14, width: 240}}>
        <CountUp
          to={rightPct}
          suffix="%"
          startFrame={startFrame + 8}
          durationFrames={durationFrames}
          color={BRAND.teal}
          fontSize={98}
          style={{WebkitTextStroke: '0px transparent', textShadow: 'none'}}
        />
        <div
          style={{
            width: 190,
            height: hRight,
            backgroundColor: BRAND.teal,
            borderRadius: '20px 20px 6px 6px',
            border: `4px solid ${BRAND.dark}`,
            boxShadow: `0 0 0 6px rgba(245, 158, 11, ${(tRight * 0.45).toFixed(3)})`,
          }}
        />
        <span
          style={{
            fontFamily: FONTS.ui,
            fontSize: 38,
            fontWeight: 800,
            color: BRAND.tealDark,
            textAlign: 'center',
          }}
        >
          {rightLabel}
        </span>
      </div>
    </div>
  );
};

export interface CitationTagProps {
  text?: string;
  style?: React.CSSProperties;
}

/** Crisp paper/mono citation badge (default: "Nunes & Drèze, 2006"). */
export const CitationTag: React.FC<CitationTagProps> = ({
  text = 'Nunes & Drèze, 2006',
  style,
}) => (
  <div
    style={{
      display: 'inline-flex',
      alignItems: 'center',
      gap: 12,
      backgroundColor: 'rgba(11, 19, 21, 0.88)',
      border: `3px solid ${BRAND.amber}`,
      borderRadius: 14,
      padding: '10px 22px',
      fontFamily: FONTS.ui,
      fontSize: 34,
      fontWeight: 700,
      color: BRAND.cream,
      letterSpacing: 0.4,
      ...style,
    }}
  >
    <span style={{color: BRAND.amber}}>STUDY</span>
    <span>{text}</span>
  </div>
);

