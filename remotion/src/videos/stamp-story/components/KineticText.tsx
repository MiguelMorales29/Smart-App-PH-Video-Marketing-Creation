import React from 'react';
import {useCurrentFrame} from 'remotion';
import {BRAND} from '../lib/brand';
import {clampedProgress, easeInOutCubic, easeOutBack, easeOutCubic} from '../lib/easing';
import {TYPE, strokeShadowStyle} from '../lib/typography';

export interface SlamInProps {
  children: React.ReactNode;
  startFrame?: number;
  durationFrames?: number;
  variant?: 'hook' | 'keyword' | 'label';
  color?: string;
  strokeColor?: string;
  style?: React.CSSProperties;
}

/** slamIn: scale 1.25 -> 1 with back-ease in 6 frames. */
export const SlamIn: React.FC<SlamInProps> = ({
  children,
  startFrame = 0,
  durationFrames = 6,
  variant = 'hook',
  color = BRAND.text,
  strokeColor = BRAND.dark,
  style,
}) => {
  const frame = useCurrentFrame();
  const t = clampedProgress(frame, startFrame, durationFrames);
  const eased = easeOutBack(t, 1.8);
  const scale = 1.25 - 0.25 * eased;
  const opacity = t <= 0 ? 0 : Math.min(1, easeOutCubic(t) * 1.4);

  return (
    <div
      style={{
        ...TYPE[variant],
        color,
        ...strokeShadowStyle(strokeColor, variant === 'label' ? 8 : 10),
        display: 'inline-block',
        transform: `scale(${scale.toFixed(4)})`,
        opacity,
        textAlign: 'center',
        ...style,
      }}
    >
      {children}
    </div>
  );
};

export interface MarkerSweepProps {
  children: React.ReactNode;
  startFrame?: number;
  durationFrames?: number;
  barColor?: string;
  textColor?: string;
  style?: React.CSSProperties;
}

/** markerSweep: animated amber highlighter bar behind 1-2 words. */
export const MarkerSweep: React.FC<MarkerSweepProps> = ({
  children,
  startFrame = 0,
  durationFrames = 12,
  barColor = BRAND.amber,
  textColor = BRAND.dark,
  style,
}) => {
  const frame = useCurrentFrame();
  const t = easeInOutCubic(clampedProgress(frame, startFrame, durationFrames));

  return (
    <span
      style={{
        position: 'relative',
        display: 'inline-block',
        padding: '4px 18px 6px',
        color: textColor,
        ...style,
      }}
    >
      <span
        style={{
          position: 'absolute',
          left: 0,
          right: 0,
          top: '12%',
          bottom: '4%',
          backgroundColor: barColor,
          borderRadius: 10,
          transformOrigin: 'left center',
          transform: `scaleX(${t.toFixed(4)}) rotate(-1.2deg)`,
          zIndex: 0,
        }}
      />
      <span style={{position: 'relative', zIndex: 1}}>{children}</span>
    </span>
  );
};

export interface StampInProps {
  children: React.ReactNode;
  startFrame?: number;
  durationFrames?: number;
  color?: string;
  borderColor?: string;
  style?: React.CSSProperties;
}

/** stampIn: rotate -8 deg to -3 deg with ink spread scale pop. */
export const StampIn: React.FC<StampInProps> = ({
  children,
  startFrame = 0,
  durationFrames = 8,
  color = BRAND.stampRed,
  borderColor = BRAND.stampRed,
  style,
}) => {
  const frame = useCurrentFrame();
  const t = clampedProgress(frame, startFrame, durationFrames);
  const eased = easeOutBack(t, 1.5);
  const rotate = -8 + 5 * easeOutCubic(t); // -8 -> -3 deg
  const scale = 1.35 - 0.35 * eased;
  const inkSpread = easeOutCubic(clampedProgress(frame, startFrame + 2, 10));
  const opacity = t <= 0 ? 0 : Math.min(1, easeOutCubic(t) * 1.5);

  return (
    <div
      style={{
        position: 'relative',
        display: 'inline-block',
        padding: '12px 26px',
        border: `8px solid ${borderColor}`,
        borderRadius: 14,
        color,
        ...TYPE.keyword,
        fontSize: 92,
        letterSpacing: 3,
        textTransform: 'uppercase',
        transform: `rotate(${rotate.toFixed(2)}deg) scale(${scale.toFixed(4)})`,
        opacity,
        backgroundColor: 'rgba(255, 247, 230, 0.08)',
        boxShadow: `0 0 0 ${(inkSpread * 5).toFixed(1)}px rgba(200, 16, 46, ${(0.22 * (1 - inkSpread * 0.65)).toFixed(3)})`,
        ...style,
      }}
    >
      {children}
    </div>
  );
};

