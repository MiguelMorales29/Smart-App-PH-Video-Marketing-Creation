import React from 'react';
import {useCurrentFrame} from 'remotion';
import {BRAND} from '../lib/brand';
import {clampedProgress, easeInCubic, easeOutBack, mulberry32} from '../lib/easing';
import {FONTS} from '../lib/typography';

export interface PaperStampCardProps {
  /** Number of stamped slots visible initially (0..10). */
  initialStamped?: number;
  /** Frame offsets (local to scene) when new stamps press onto subsequent slots. */
  stampAtFrames?: number[];
  /** Optional total slots shown as empty (e.g. 8 for the "8 empty vs 10 with 2 stamped" beat). */
  totalSlots?: number;
  title?: string;
  subtitle?: string;
  seed?: number;
  style?: React.CSSProperties;
}

/**
 * Physical paper loyalty card (default 10 slots).
 * Stamp press choreography:
 * - stamp drops 4 frames (easeInCubic)
 * - 2-frame squash on impact
 * - ink scales 0.9 -> 1.0 with slight deterministic random rotation
 * - card dips 3 px on impact
 *
 * Uses BRAND.stampRed (#C8102E) strictly for stamp ink only.
 */
export const PaperStampCard: React.FC<PaperStampCardProps> = ({
  initialStamped = 0,
  stampAtFrames = [],
  totalSlots = 10,
  title = 'KAPE CARD',
  subtitle = '10th cup = FREE',
  seed = 77,
  style,
}) => {
  const frame = useCurrentFrame();
  const rng = mulberry32(seed);
  const slotRotations = Array.from({length: 10}, () => -12 + rng() * 24);

  // Compute card dip (3 px) during any stamp impact window
  let cardDipY = 0;
  let cardSquash = 0;
  for (const sf of stampAtFrames) {
    if (frame >= sf + 4 && frame < sf + 6) {
      cardDipY = Math.max(cardDipY, 3);
      cardSquash = Math.max(cardSquash, 0.015);
    } else if (frame >= sf + 6 && frame < sf + 12) {
      const rec = clampedProgress(frame, sf + 6, 6);
      cardDipY = Math.max(cardDipY, 3 * (1 - easeOutBack(rec)));
    }
  }

  const cols = totalSlots === 8 ? 4 : 5;

  return (
    <div
      style={{
        width: 720,
        backgroundColor: BRAND.cream,
        border: `4px solid ${BRAND.creamLine}`,
        borderRadius: 28,
        padding: '32px 34px 36px',
        boxShadow: '0 18px 0 rgba(11, 19, 21, 0.22), 0 28px 48px rgba(0, 0, 0, 0.28)',
        transform: `translateY(${cardDipY.toFixed(2)}px) scaleY(${(1 - cardSquash).toFixed(4)})`,
        transformOrigin: 'center bottom',
        position: 'relative',
        boxSizing: 'border-box',
        ...style,
      }}
    >
      {/* Card header */}
      <div
        style={{
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'baseline',
          marginBottom: 24,
          borderBottom: `3px dashed ${BRAND.creamLine}`,
          paddingBottom: 14,
        }}
      >
        <span
          style={{
            fontFamily: FONTS.display,
            fontSize: 46,
            fontWeight: 800,
            color: BRAND.dark,
            letterSpacing: -1,
          }}
        >
          {title}
        </span>
        <span
          style={{
            fontFamily: FONTS.ui,
            fontSize: 30,
            fontWeight: 800,
            color: BRAND.teal,
          }}
        >
          {subtitle}
        </span>
      </div>

      {/* Slots grid */}
      <div
        style={{
          display: 'grid',
          gridTemplateColumns: `repeat(${cols}, 1fr)`,
          gap: 18,
        }}
      >
        {Array.from({length: totalSlots}).map((_, idx) => {
          const dynamicIndex = idx - initialStamped;
          const pressFrame =
            dynamicIndex >= 0 && dynamicIndex < stampAtFrames.length
              ? stampAtFrames[dynamicIndex]
              : null;

          const isInitial = idx < initialStamped;
          const isStamped = isInitial || (pressFrame !== null && frame >= pressFrame + 4);
          const isDropping = pressFrame !== null && frame >= pressFrame && frame < pressFrame + 4;

          let inkScale = 1;
          let dropY = 0;
          let dropOpacity = 0;
          if (pressFrame !== null && isStamped) {
            const inkT = clampedProgress(frame, pressFrame + 4, 6);
            inkScale = 0.9 + 0.1 * easeOutBack(inkT, 1.4);
          } else if (isDropping && pressFrame !== null) {
            const dropT = easeInCubic(clampedProgress(frame, pressFrame, 4));
            dropY = -120 * (1 - dropT);
            dropOpacity = 0.3 + 0.7 * dropT;
          }

          const isGift = idx === totalSlots - 1;
          return (
            <div
              key={idx}
              style={{
                width: '100%',
                aspectRatio: '1 / 1',
                borderRadius: '50%',
                border: `4px dashed ${isGift ? BRAND.amber : BRAND.sepiaMid}`,
                backgroundColor: isGift ? 'rgba(245, 158, 11, 0.14)' : 'rgba(217, 203, 176, 0.25)',
                position: 'relative',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
              }}
            >
              <span
                style={{
                  fontFamily: FONTS.ui,
                  fontSize: isGift ? 28 : 30,
                  fontWeight: 800,
                  color: isGift ? BRAND.amber : BRAND.sepiaMid,
                  opacity: isStamped ? 0.2 : 0.7,
                }}
              >
                {isGift ? 'FREE' : idx + 1}
              </span>

              {/* Ink impression (BRAND.stampRed used strictly as stamp ink) */}
              {isStamped && (
                <div
                  style={{
                    position: 'absolute',
                    inset: 6,
                    borderRadius: '50%',
                    border: `7px solid ${BRAND.stampRed}`,
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    transform: `rotate(${slotRotations[idx].toFixed(1)}deg) scale(${inkScale.toFixed(4)})`,
                    backgroundColor: 'rgba(200, 16, 46, 0.10)',
                  }}
                >
                  <span
                    style={{
                      fontFamily: FONTS.display,
                      fontSize: 34,
                      fontWeight: 800,
                      color: BRAND.stampRed,
                      letterSpacing: 1,
                    }}
                  >
                    ★
                  </span>
                </div>
              )}

              {/* Descending stamp mallet during 4-frame drop */}
              {isDropping && (
                <div
                  style={{
                    position: 'absolute',
                    inset: -8,
                    borderRadius: 16,
                    backgroundColor: BRAND.dark,
                    border: `4px solid ${BRAND.stampRed}`,
                    transform: `translateY(${dropY.toFixed(1)}px)`,
                    opacity: dropOpacity,
                    zIndex: 10,
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    color: BRAND.cream,
                    fontFamily: FONTS.ui,
                    fontSize: 22,
                    fontWeight: 800,
                  }}
                >
                  STAMP
                </div>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
};

