import React from 'react';
import {useCurrentFrame} from 'remotion';
import {BRAND} from '../lib/brand';
import {clampedProgress, easeOutBack, easeOutCubic} from '../lib/easing';
import {FONTS} from '../lib/typography';

export interface CommentCTAProps {
  keyword?: string;
  dmText?: string;
  subLine?: string;
  startFrame?: number;
  style?: React.CSSProperties;
}

/**
 * Generic unbranded comment bubble (not Facebook's UI) typing "SMART APP",
 * arrow to "I-DM namin ang link". Optional sub-line (empty by default: no offer text).
 */
export const CommentCTA: React.FC<CommentCTAProps> = ({
  keyword = 'SMART APP',
  dmText = 'I-DM namin ang link',
  subLine = '',
  startFrame = 0,
  style,
}) => {
  const frame = useCurrentFrame();
  const enterT = easeOutBack(clampedProgress(frame, startFrame, 10), 1.3);

  // Typewriter reveals 1 char every ~3 frames after frame +16
  const typeProgress = clampedProgress(frame, startFrame + 16, keyword.length * 3);
  const charsShown = Math.floor(typeProgress * keyword.length);
  const typed = keyword.slice(0, charsShown);
  const cursorVisible = frame % 16 < 9 && charsShown < keyword.length;

  const arrowT = easeOutCubic(clampedProgress(frame, startFrame + 48, 10));

  return (
    <div
      style={{
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center',
        gap: 18,
        width: '100%',
        transform: `scale(${(0.88 + 0.12 * enterT).toFixed(4)})`,
        opacity: Math.min(1, enterT * 1.4),
        ...style,
      }}
    >
      {/* Generic comment input bubble */}
      <div
        style={{
          width: 650,
          backgroundColor: BRAND.cream,
          border: `5px solid ${BRAND.dark}`,
          borderRadius: 36,
          padding: '18px 26px',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          boxShadow: '0 12px 0 rgba(11, 19, 21, 0.35)',
          boxSizing: 'border-box',
        }}
      >
        <div style={{display: 'flex', alignItems: 'center', gap: 18}}>
          <div
            style={{
              width: 58,
              height: 58,
              borderRadius: '50%',
              backgroundColor: BRAND.teal,
              color: BRAND.text,
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              fontFamily: FONTS.ui,
              fontSize: 28,
              fontWeight: 800,
            }}
          >
            SA
          </div>
          <span
            style={{
              fontFamily: FONTS.display,
              fontSize: 58,
              fontWeight: 800,
              color: BRAND.dark,
              letterSpacing: 1,
              minWidth: 320,
            }}
          >
            {typed || '\u00A0'}
            {cursorVisible && <span style={{color: BRAND.amber}}>|</span>}
          </span>
        </div>
        <div
          style={{
            backgroundColor: BRAND.teal,
            color: BRAND.text,
            fontFamily: FONTS.ui,
            fontSize: 30,
            fontWeight: 800,
            padding: '12px 22px',
            borderRadius: 999,
          }}
        >
          SEND
        </div>
      </div>

      {/* Arrow + DM promise */}
      <div
        style={{
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          gap: 10,
          opacity: arrowT,
          transform: `translateY(${((1 - arrowT) * 20).toFixed(1)}px)`,
        }}
      >
        <span
          style={{
            fontFamily: FONTS.display,
            fontSize: 72,
            color: BRAND.amber,
            lineHeight: 0.9,
          }}
        >
          ↓
        </span>
        <div
          style={{
            backgroundColor: BRAND.amber,
            color: BRAND.dark,
            fontFamily: FONTS.display,
            fontSize: 50,
            fontWeight: 800,
            padding: '14px 30px',
            borderRadius: 24,
            border: `4px solid ${BRAND.dark}`,
          }}
        >
          {dmText}
        </div>
      </div>

      {/* Optional sub-line (always held >=1.5 s when used) */}
      {subLine && (
      <div
        style={{
          fontFamily: FONTS.ui,
          fontSize: 34,
          fontWeight: 800,
          color: BRAND.text,
          backgroundColor: 'rgba(11, 19, 21, 0.88)',
          borderRadius: 20,
          padding: '10px 22px',
          border: `2px solid ${BRAND.tealLight}`,
          textAlign: 'center',
        }}
      >
        {subLine}
      </div>
      )}
    </div>
  );
};

