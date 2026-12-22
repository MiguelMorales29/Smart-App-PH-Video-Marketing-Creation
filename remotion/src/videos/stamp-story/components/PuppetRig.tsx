import React from 'react';
import {useCurrentFrame, useVideoConfig} from 'remotion';
import type {LineTiming, Speaker} from '../data/schema';
import {BRAND} from '../lib/brand';
import {clampedProgress, easeOutBack} from '../lib/easing';
import {SafeImage} from './AssetPlaceholder';

export type PuppetExpression = 'neutral' | 'happy' | 'shocked' | 'worried' | 'excited';
export type MouthShape = 'closed' | 'A' | 'E' | 'O' | 'MB';

export interface PuppetRigProps {
  character: Exclude<Speaker, 'narrator'>;
  name: string;
  lines: LineTiming[];
  expression?: PuppetExpression;
  /** Flip horizontally to face opposite speaker. */
  flipX?: boolean;
  scale?: number;
  emphasisFrames?: number[];
  style?: React.CSSProperties;
}

/** Map a word's dominant vowel/consonant at normalized progress to mouth shape. */
const mouthShapeFromWord = (word: string, t: number): MouthShape => {
  const clean = word.toLowerCase().replace(/[^a-z]/g, '');
  if (!clean) return 'closed';
  const idx = Math.min(clean.length - 1, Math.floor(t * clean.length));
  const ch = clean[idx];
  if (ch === 'm' || ch === 'b' || ch === 'p') return 'MB';
  if (ch === 'o' || ch === 'u') return 'O';
  if (ch === 'e' || ch === 'i') return 'E';
  if (ch === 'a') return 'A';
  // Fall back to first vowel inside the word so mouth visibly opens on syllables
  const m = clean.match(/[aeioumbp]/);
  if (!m) return 'A';
  const v = m[0];
  if (v === 'm' || v === 'b' || v === 'p') return 'MB';
  if (v === 'o' || v === 'u') return 'O';
  if (v === 'e' || v === 'i') return 'E';
  return 'A';
};

/**
 * PNG-part articulated puppet rig with pivots:
 * head, mouths (closed/A/E/O/MB), eyes (open/closed), torso, arms.
 * Idle breathing, blink every 2.5-4 s, head bob, squash/stretch on emphasis.
 */
export const PuppetRig: React.FC<PuppetRigProps> = ({
  character,
  name,
  lines,
  expression = 'neutral',
  flipX = false,
  scale = 1,
  emphasisFrames = [],
  style,
}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const nowSec = frame / fps;

  // Deterministic character seed offset so Bea & Joy don't breathe/blink in unison
  const seed = character === 'bea' ? 0 : 1.7;
  const accent = character === 'bea' ? BRAND.amber : BRAND.tealLight;

  // Idle breathing (smooth sine, never linear)
  const breath = Math.sin((frame / fps) * 2.1 + seed);
  const breatheScaleY = 1 + breath * 0.018;
  const breatheScaleX = 1 - breath * 0.009;

  // Blink cycle every ~3.2 s (2.5-4 s range), closed for 4 frames
  const blinkCycleFrames = Math.round((character === 'bea' ? 3.1 : 3.6) * fps);
  const blinkPhase = (frame + Math.round(seed * 20)) % blinkCycleFrames;
  const isBlinking = blinkPhase >= 0 && blinkPhase < 4;

  // Active word lookup for this speaker -> lip sync mouth shape
  let mouth: MouthShape = 'closed';
  let speaking = false;
  for (const line of lines) {
    if (line.speaker !== character) continue;
    for (const w of line.words) {
      if (nowSec >= w.start && nowSec <= w.end) {
        const t = (nowSec - w.start) / Math.max(0.05, w.end - w.start);
        mouth = mouthShapeFromWord(w.w, t);
        speaking = true;
        break;
      }
    }
    if (speaking) break;
  }

  // Head bob when speaking or subtle idle nod
  const headBob = speaking
    ? Math.sin((frame / fps) * 14 + seed) * 3.5
    : Math.sin((frame / fps) * 1.6 + seed) * 1.5;

  // Expression tilt / posture
  const exprTilt =
    expression === 'happy'
      ? -3
      : expression === 'excited'
      ? -5
      : expression === 'shocked'
      ? 4
      : expression === 'worried'
      ? 6
      : 0;

  // Squash & stretch on emphasis beats
  let squash = 0;
  for (const ef of emphasisFrames) {
    if (frame >= ef && frame < ef + 10) {
      const t = clampedProgress(frame, ef, 10);
      squash = Math.sin(t * Math.PI) * 0.08 * (1 - (1 - easeOutBack(t)) * 0.3);
    }
  }
  const armWave = speaking
    ? Math.sin((frame / fps) * 9 + seed) * 12
    : Math.sin((frame / fps) * 1.4 + seed) * 3;

  const base = `cutouts/${character}`;

  return (
    <div
      style={{
        position: 'relative',
        width: 300,
        height: 460,
        transformOrigin: 'center bottom',
        transform: `scale(${flipX ? -scale : scale}, ${scale}) scale(${(breatheScaleX + squash * 0.6).toFixed(4)}, ${(breatheScaleY - squash * 0.7).toFixed(4)})`,
        ...style,
      }}
    >
      {/* Back arm */}
      <div
        style={{
          position: 'absolute',
          left: 20,
          top: 215,
          width: 78,
          height: 150,
          transformOrigin: '60px 20px',
          transform: `rotate(${(-armWave * 0.6).toFixed(1)}deg)`,
        }}
      >
        <SafeImage
          src={`${base}/arm_left.png`}
          label="ARM L"
          accent={accent}
          transparent
          style={{width: '100%', height: '100%', borderRadius: 24}}
        />
      </div>

      {/* Torso */}
      <div
        style={{
          position: 'absolute',
          left: 72,
          top: 205,
          width: 156,
          height: 225,
        }}
      >
        <SafeImage
          src={`${base}/torso.png`}
          label={`${name}\n(${expression})`}
          accent={accent}
          tint={character === 'bea' ? '#2A2418' : '#102C2A'}
          style={{width: '100%', height: '100%', borderRadius: 28, transform: flipX ? 'scaleX(-1)' : undefined}}
        />
      </div>

      {/* Front arm */}
      <div
        style={{
          position: 'absolute',
          right: 20,
          top: 215,
          width: 78,
          height: 150,
          transformOrigin: '18px 20px',
          transform: `rotate(${(armWave * 0.9 - (expression === 'excited' ? 24 : 0)).toFixed(1)}deg)`,
        }}
      >
        <SafeImage
          src={`${base}/arm_right.png`}
          label="ARM R"
          accent={accent}
          transparent
          style={{width: '100%', height: '100%', borderRadius: 24}}
        />
      </div>

      {/* Head pivot group */}
      <div
        style={{
          position: 'absolute',
          left: 55,
          top: 12,
          width: 190,
          height: 198,
          transformOrigin: 'center bottom',
          transform: `translateY(${headBob.toFixed(1)}px) rotate(${exprTilt}deg)`,
        }}
      >
        <SafeImage
          src={`${base}/head.png`}
          label={`${name}\nHEAD`}
          accent={accent}
          tint={character === 'bea' ? '#362B1D' : '#143835'}
          style={{width: '100%', height: '100%', borderRadius: '50%'}}
        />

        {/* Eyes layer */}
        <div
          style={{
            position: 'absolute',
            left: 34,
            top: 64,
            width: 122,
            height: 36,
          }}
        >
          <SafeImage
            src={`${base}/${isBlinking ? 'eyes_closed' : 'eyes_open'}.png`}
            label={isBlinking ? '— —' : '• •'}
            accent={BRAND.text}
            transparent
            style={{width: '100%', height: '100%', padding: 2, borderRadius: 12}}
          />
        </div>

        {/* Mouth lip-sync layer */}
        <div
          style={{
            position: 'absolute',
            left: 58,
            top: 122,
            width: 74,
            height: 44,
          }}
        >
          <SafeImage
            src={`${base}/mouth_${mouth}.png`}
            label={`M:${mouth}`}
            accent={accent}
            transparent
            style={{width: '100%', height: '100%', padding: 2, borderRadius: 12}}
          />
        </div>
      </div>

      {/* Counter-flip label tag when mirrored */}
      <div
        style={{
          position: 'absolute',
          bottom: -2,
          left: '50%',
          transform: `translateX(-50%) scaleX(${flipX ? -1 : 1})`,
          backgroundColor: accent,
          color: BRAND.dark,
          fontSize: 24,
          fontWeight: 800,
          padding: '4px 14px',
          borderRadius: 999,
          whiteSpace: 'nowrap',
        }}
      >
        {name}
      </div>
    </div>
  );
};

