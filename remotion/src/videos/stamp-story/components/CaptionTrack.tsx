import React, {useMemo} from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion';
import type {LineTiming, Speaker, WordTiming} from '../data/schema';
import {BRAND} from '../lib/brand';
import {clampedProgress, easeOutBack} from '../lib/easing';
import {CAPTION_BOTTOM, SAFE} from '../lib/safeZone';
import {TYPE, contrastBoxStyle, strokeShadowStyle} from '../lib/typography';

export interface CaptionChunk {
  speaker: Speaker;
  words: WordTiming[];
  start: number;
  end: number;
}

const SPEAKER_COLOR: Record<Speaker, string> = {
  narrator: BRAND.text,
  bea: BRAND.amber,
  joy: BRAND.tealLight,
};

const SPEAKER_LABEL: Record<Speaker, string> = {
  narrator: 'NARRATOR',
  bea: 'BEA',
  joy: 'ATE JOY',
};

/**
 * Splits every line's words into deterministic chunks of 1-3 words (never >3 words)
 * keeping natural Taglish readability (~24 chars/line max).
 */
export const buildCaptionChunks = (lines: LineTiming[]): CaptionChunk[] => {
  const chunks: CaptionChunk[] = [];
  for (const line of lines) {
    let i = 0;
    while (i < line.words.length) {
      const w0 = line.words[i];
      const w1 = line.words[i + 1];
      const w2 = line.words[i + 2];
      let count = 1;
      if (w1 && `${w0.w} ${w1.w}`.length <= 22) {
        count = 2;
        if (w2 && `${w0.w} ${w1.w} ${w2.w}`.length <= 24) {
          count = 3;
        }
      }
      // Avoid stranding a single trailing word if 4 words remain: split 2+2 instead of 3+1
      if (line.words.length - i === 4 && count === 3) {
        count = 2;
      }
      const slice = line.words.slice(i, i + count);
      chunks.push({
        speaker: line.speaker,
        words: slice,
        start: slice[0].start,
        end: slice[slice.length - 1].end,
      });
      i += count;
    }
  }
  return chunks;
};

export interface CaptionTrackProps {
  lines: LineTiming[];
}

/**
 * Word-level Taglish captions:
 * - 1-3 words per chunk
 * - Active word amber with 6% scale pop (eased)
 * - Bottom anchored at y = 1248 (SAFE.bottom), clear of right icon rail
 * - Speaker colour tag: narrator white, bea amber, joy teal
 */
export const CaptionTrack: React.FC<CaptionTrackProps> = ({lines}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const nowSec = frame / fps;

  const chunks = useMemo(() => buildCaptionChunks(lines), [lines]);
  const active = chunks.find((c) => nowSec >= c.start - 0.04 && nowSec <= c.end + 0.14);

  if (!active) return null;

  const chunkStartFrame = Math.round(active.start * fps);
  const enterT = clampedProgress(frame, chunkStartFrame - 1, 6);
  const enterY = (1 - easeOutBack(enterT, 1.3)) * 18;
  const enterOpacity = Math.min(1, enterT * 1.6);

  const speakerColor = SPEAKER_COLOR[active.speaker];
  const fullText = active.words.map((x) => x.w).join(' ');

  return (
    <AbsoluteFill style={{pointerEvents: 'none', zIndex: 800}}>
      <div
        style={{
          position: 'absolute',
          left: SAFE.left,
          right: 1080 - SAFE.right, // centred in the frame; this low band sits under the icon rail
          bottom: 1920 - CAPTION_BOTTOM, // low, above the FB profile/description band
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          gap: 10,
          transform: `translateY(${enterY.toFixed(2)}px)`,
          opacity: enterOpacity,
        }}
      >
        {/* Speaker pill for the skit voices only (the narrator needs no tag) */}
        {active.speaker !== 'narrator' && (
        <div
          style={{
            display: 'inline-flex',
            alignItems: 'center',
            gap: 10,
            backgroundColor: 'rgba(11, 19, 21, 0.88)',
            borderRadius: 999,
            padding: '6px 18px',
            border: `2px solid ${speakerColor}`,
          }}
        >
          <span
            style={{
              width: 14,
              height: 14,
              borderRadius: '50%',
              backgroundColor: speakerColor,
              display: 'inline-block',
            }}
          />
          <span
            style={{
              ...TYPE.label,
              fontSize: 30,
              fontWeight: 800,
              color: speakerColor,
              letterSpacing: 1.4,
            }}
          >
            {SPEAKER_LABEL[active.speaker]}
          </span>
        </div>
        )}

        {/* Word-level caption box */}
        <div
          aria-label={fullText}
          style={{
            ...contrastBoxStyle('14px 28px'),
            border: '2px solid rgba(248, 250, 252, 0.14)',
            maxWidth: '100%',
            display: 'flex',
            flexWrap: 'wrap',
            justifyContent: 'center',
            alignItems: 'baseline',
            columnGap: 18,
            rowGap: 6,
            textAlign: 'center',
          }}
        >
          {active.words.map((word, idx) => {
            const isActive = nowSec >= word.start - 0.02 && nowSec <= word.end + 0.06;
            const wordStartFrame = Math.round(word.start * fps);
            const popT = clampedProgress(frame, wordStartFrame, 5);
            const popScale = isActive ? 1 + 0.06 * easeOutBack(popT, 1.4) : 1;
            const color = isActive ? BRAND.amber : BRAND.text;
            return (
              <span
                key={`${word.w}-${idx}`}
                style={{
                  ...TYPE.caption,
                  color,
                  display: 'inline-block',
                  transform: `scale(${popScale.toFixed(4)})`,
                  transformOrigin: 'center bottom',
                  ...strokeShadowStyle(BRAND.dark, 8),
                }}
              >
                {word.w}
              </span>
            );
          })}
        </div>
      </div>
    </AbsoluteFill>
  );
};

