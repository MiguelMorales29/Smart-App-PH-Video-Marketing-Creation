import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import type {TransitionPresentation, TransitionPresentationComponentProps} from '@remotion/transitions';
import type {TransitionType} from '../data/schema';
import {BRAND} from '../lib/brand';
import {clampedProgress, easeInOutCubic, easeOutCubic} from '../lib/easing';

/**
 * Eased wrapper around a beat's entry transition.
 * Use @remotion/transitions presentations (`tornPaperPresentation`, `whipPanPresentation`)
 * when sequencing via `<TransitionSeries>`, and `<TransitionEnvelope>` when driving
 * transitions directly from `timings.json` beat start frames.
 */
export interface TransitionEnvelopeProps {
  type: TransitionType;
  beatStartFrame: number;
  children: React.ReactNode;
}

const JAGGED_PAPER_EDGE =
  'polygon(0% 0%, 100% 0%, 96% 6%, 100% 13%, 95% 21%, 100% 29%, 96% 38%, 100% 46%, 95% 55%, 100% 63%, 96% 72%, 100% 80%, 95% 89%, 100% 95%, 97% 100%, 0% 100%)';

export const TransitionEnvelope: React.FC<TransitionEnvelopeProps> = ({
  type,
  beatStartFrame,
  children,
}) => {
  const frame = useCurrentFrame();
  const local = frame - beatStartFrame;

  if (type === 'hardCut') {
    return <AbsoluteFill>{children}</AbsoluteFill>;
  }

  if (type === 'flashFrame') {
    const showFlash = local >= 0 && local < 2;
    return (
      <AbsoluteFill>
        {children}
        {showFlash && <AbsoluteFill style={{backgroundColor: BRAND.cream, zIndex: 700}} />}
      </AbsoluteFill>
    );
  }

  if (type === 'whipPan') {
    // 6-frame eased whip-pan with directional motion blur
    const t = easeOutCubic(clampedProgress(local, 0, 6));
    const tx = (1 - t) * 420;
    const blur = (1 - t) * 18;
    return (
      <AbsoluteFill
        style={{
          transform: `translateX(${tx.toFixed(1)}px) scale(${(1 + (1 - t) * 0.05).toFixed(4)})`,
          filter: blur > 0.4 ? `blur(${blur.toFixed(1)}px)` : undefined,
        }}
      >
        {children}
      </AbsoluteFill>
    );
  }

  if (type === 'punchZoom') {
    const t = easeOutCubic(clampedProgress(local, 0, 8));
    const scale = 1.18 - 0.18 * t;
    return (
      <AbsoluteFill
        style={{
          transform: `scale(${scale.toFixed(4)})`,
          transformOrigin: 'center center',
        }}
      >
        {children}
      </AbsoluteFill>
    );
  }

  if (type === 'tornPaperWipe') {
    const t = easeInOutCubic(clampedProgress(local, 0, 12));
    const tx = (1 - t) * -108;
    return (
      <AbsoluteFill style={{overflow: 'hidden'}}>
        <AbsoluteFill
          style={{
            transform: `translateX(${tx.toFixed(2)}%)`,
            clipPath: t < 0.99 ? JAGGED_PAPER_EDGE : undefined,
          }}
        >
          {children}
        </AbsoluteFill>
        {t < 0.99 && (
          <div
            style={{
              position: 'absolute',
              top: 0,
              bottom: 0,
              left: `${(t * 100).toFixed(1)}%`,
              width: 18,
              backgroundColor: BRAND.cream,
              opacity: 0.95,
              transform: 'translateX(-50%)',
              pointerEvents: 'none',
            }}
          />
        )}
      </AbsoluteFill>
    );
  }

  if (type === 'inkSplatReveal') {
    const t = easeOutCubic(clampedProgress(local, 0, 10));
    const radius = t * 145;
    return (
      <AbsoluteFill
        style={{
          clipPath: t < 0.99 ? `circle(${radius.toFixed(1)}% at 50% 45%)` : undefined,
        }}
      >
        {children}
      </AbsoluteFill>
    );
  }

  if (type === 'rewindWipe') {
    const t = easeInOutCubic(clampedProgress(local, 0, 10));
    return (
      <AbsoluteFill>
        {children}
        {t < 1 && (
          <AbsoluteFill
            style={{
              backgroundImage:
                'repeating-linear-gradient(0deg, rgba(255,247,230,0.18) 0px, rgba(255,247,230,0.18) 4px, transparent 4px, transparent 14px)',
              transform: `translateY(${((1 - t) * 80).toFixed(1)}px)`,
              opacity: (1 - t) * 0.85,
              pointerEvents: 'none',
            }}
          />
        )}
      </AbsoluteFill>
    );
  }

  // matchCut helper: subtle 4-frame scale settle bridging shared subject framing
  const mt = easeOutCubic(clampedProgress(local, 0, 4));
  return (
    <AbsoluteFill
      style={{
        transform: `scale(${(1.04 - 0.04 * mt).toFixed(4)})`,
      }}
    >
      {children}
    </AbsoluteFill>
  );
};

/** Helper for @remotion/transitions: torn paper wipe custom presentation. */
const TornPaperComp: React.FC<TransitionPresentationComponentProps<Record<string, unknown>>> = ({
  children,
  presentationDirection,
  presentationProgress,
}) => {
  const eased = easeInOutCubic(presentationProgress);
  if (presentationDirection === 'exiting') {
    return <AbsoluteFill style={{opacity: 1 - eased * 0.15}}>{children}</AbsoluteFill>;
  }
  return (
    <AbsoluteFill
      style={{
        transform: `translateX(${((1 - eased) * -100).toFixed(2)}%)`,
        clipPath: JAGGED_PAPER_EDGE,
      }}
    >
      {children}
    </AbsoluteFill>
  );
};

export const tornPaperWipe = (): TransitionPresentation<Record<string, unknown>> => ({
  component: TornPaperComp,
  props: {},
});

/** Helper for @remotion/transitions: 6-frame whip pan presentation. */
const WhipPanComp: React.FC<TransitionPresentationComponentProps<Record<string, unknown>>> = ({
  children,
  presentationDirection,
  presentationProgress,
}) => {
  const eased = easeOutCubic(presentationProgress);
  const offset = presentationDirection === 'entering' ? (1 - eased) * 100 : -eased * 100;
  const blur = Math.sin(presentationProgress * Math.PI) * 14;
  return (
    <AbsoluteFill
      style={{
        transform: `translateX(${offset.toFixed(2)}%)`,
        filter: blur > 0.4 ? `blur(${blur.toFixed(1)}px)` : undefined,
      }}
    >
      {children}
    </AbsoluteFill>
  );
};

export const whipPan = (): TransitionPresentation<Record<string, unknown>> => ({
  component: WhipPanComp,
  props: {},
});

/** Standalone match-cut framing helper (aligns outgoing and incoming center point). */
export const matchCutOffset = (
  fromCenter: {x: number; y: number},
  toCenter: {x: number; y: number},
  progress: number,
) => {
  const t = easeInOutCubic(progress);
  return {
    x: fromCenter.x + (toCenter.x - fromCenter.x) * t,
    y: fromCenter.y + (toCenter.y - fromCenter.y) * t,
  };
};

