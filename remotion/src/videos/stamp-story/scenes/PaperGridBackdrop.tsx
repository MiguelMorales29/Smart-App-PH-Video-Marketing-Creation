import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {BRAND} from '../lib/brand';

export interface PaperGridBackdropProps {
  /** Subtle warm parallax drift so no background ever looks frozen > 3s. */
  drift?: boolean;
  tint?: string;
  children?: React.ReactNode;
}

/**
 * Style #9 Paper-Grid Collage backdrop: warm cream graph paper with gentle paper vignette.
 */
export const PaperGridBackdrop: React.FC<PaperGridBackdropProps> = ({
  drift = true,
  tint = BRAND.cream,
  children,
}) => {
  const frame = useCurrentFrame();
  const ox = drift ? Math.sin(frame * 0.025) * 14 : 0;
  const oy = drift ? Math.cos(frame * 0.02) * 10 : 0;

  return (
    <AbsoluteFill
      style={{
        backgroundColor: tint,
        overflow: 'hidden',
      }}
    >
      {/* Subtle graph-paper grid */}
      <AbsoluteFill
        style={{
          transform: `translate(${ox.toFixed(1)}px, ${oy.toFixed(1)}px) scale(1.06)`,
          backgroundImage: `
            linear-gradient(to right, rgba(11, 19, 21, 0.07) 2px, transparent 2px),
            linear-gradient(to bottom, rgba(11, 19, 21, 0.07) 2px, transparent 2px),
            linear-gradient(to right, rgba(15, 118, 110, 0.06) 1px, transparent 1px),
            linear-gradient(to bottom, rgba(15, 118, 110, 0.06) 1px, transparent 1px)
          `,
          backgroundSize: '120px 120px, 120px 120px, 30px 30px, 30px 30px',
        }}
      />
      {/* Warm paper edge vignette */}
      <AbsoluteFill
        style={{
          background:
            'radial-gradient(circle at 50% 42%, transparent 45%, rgba(11, 19, 21, 0.14) 100%)',
          pointerEvents: 'none',
        }}
      />
      {children}
    </AbsoluteFill>
  );
};

