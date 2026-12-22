import React from 'react';
import {useCurrentFrame} from 'remotion';
import {BRAND} from '../lib/brand';
import {clampedProgress, easeOutBack, easeOutCubic} from '../lib/easing';
import {SafeClip, SafeImage} from './AssetPlaceholder';

export interface TapRipple {
  /** Normalized 0..1 coordinates inside the phone screen. */
  x: number;
  y: number;
  atFrame: number;
}

export interface PhoneFrameProps {
  /** Optional relative asset path inside `public/stamp-story/` (PNG or MP4). */
  src?: string;
  label?: string;
  isVideo?: boolean;
  startFrame?: number;
  width?: number;
  height?: number;
  tap?: TapRipple;
  /** Optional custom code-drawn content (e.g. AppStampCard teaser in B03). */
  children?: React.ReactNode;
  style?: React.CSSProperties;
}

/**
 * Generic unbranded smartphone frame (never copies Apple/Samsung branding)
 * with gentle eased tilt-in and optional tap ripple.
 */
export const PhoneFrame: React.FC<PhoneFrameProps> = ({
  src,
  label,
  isVideo = false,
  startFrame = 0,
  width = 490,
  height = 880,
  tap,
  children,
  style,
}) => {
  const frame = useCurrentFrame();
  const enterT = clampedProgress(frame, startFrame, 14);
  const eased = easeOutBack(enterT, 1.15);
  const tiltDeg = (1 - easeOutCubic(enterT)) * 6;
  const translateY = (1 - eased) * 70;

  let rippleNode: React.ReactNode = null;
  if (tap && frame >= tap.atFrame && frame <= tap.atFrame + 18) {
    const rt = easeOutCubic(clampedProgress(frame, tap.atFrame, 18));
    rippleNode = (
      <div
        style={{
          position: 'absolute',
          left: `${tap.x * 100}%`,
          top: `${tap.y * 100}%`,
          width: 110,
          height: 110,
          borderRadius: '50%',
          border: `6px solid ${BRAND.amber}`,
          backgroundColor: 'rgba(245, 158, 11, 0.22)',
          transform: `translate(-50%, -50%) scale(${(0.35 + rt * 1.15).toFixed(3)})`,
          opacity: (1 - rt).toFixed(3),
          pointerEvents: 'none',
          zIndex: 20,
        }}
      />
    );
  }

  return (
    <div
      style={{
        width,
        height,
        borderRadius: 56,
        backgroundColor: '#10181B',
        border: '10px solid #2A3940',
        padding: 18,
        boxSizing: 'border-box',
        boxShadow: '0 26px 60px rgba(0, 0, 0, 0.45)',
        transform: `perspective(1400px) translateY(${translateY.toFixed(1)}px) rotateY(${(-tiltDeg).toFixed(2)}deg) rotateX(${(tiltDeg * 0.4).toFixed(2)}deg)`,
        position: 'relative',
        ...style,
      }}
    >
      {/* Generic speaker slot */}
      <div
        style={{
          width: 110,
          height: 10,
          borderRadius: 999,
          backgroundColor: '#2A3940',
          margin: '4px auto 14px',
        }}
      />

      {/* Screen viewport */}
      <div
        style={{
          width: '100%',
          height: 'calc(100% - 34px)',
          borderRadius: 38,
          overflow: 'hidden',
          backgroundColor: BRAND.dark,
          position: 'relative',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
        }}
      >
        {children ? (
          children
        ) : isVideo && src ? (
          <SafeClip
            src={src}
            label={label ?? src}
            style={{width: '100%', height: '100%', objectFit: 'cover', borderRadius: 0}}
          />
        ) : (
          <SafeImage
            src={src ?? 'ui/stamp_card.png'}
            label={label ?? src ?? 'REAL UI CAPTURE'}
            accent={BRAND.tealLight}
            style={{width: '100%', height: '100%', borderRadius: 0}}
          />
        )}
        {rippleNode}
      </div>
    </div>
  );
};

