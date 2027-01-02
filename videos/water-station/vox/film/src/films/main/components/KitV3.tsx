// Ready pieces for variant 2, round 3. Everything lives in public/v3 (from variant-2-pack.zip, never committed).
// Use these in place of paper_rig.py people and still screenshots.
import React from 'react';
import { Freeze, Img, Loop, OffthreadVideo, staticFile, useCurrentFrame } from 'remotion';
import timing from '../../../../../voice2-timing.json';
import { Phone3D } from './Chrome';

const lastIndex = <T,>(a: readonly T[], ok: (v: T) => boolean) => a.reduce((n, v, i) => (ok(v) ? i : n), -1);
export const V3 = (p: string) => staticFile(`v3/${p}`);

/** Every app clip: size and length in 30 fps frames. */
export const CLIPS = {
  'recordings/REAL-customer-get-the-app.mp4': { w: 1080, h: 2346, frames: 162 },
  'recordings/REAL-customer-order-status-live-top.mp4': { w: 1080, h: 1210, frames: 492 },
  'recordings/REAL-customer-products-scroll.mp4': { w: 1080, h: 2346, frames: 96 },
  'recordings/REAL-customer-send-receipt-photo.mp4': { w: 1080, h: 2346, frames: 246 },
  'recordings/REAL-owner-check-payment-photo.mp4': { w: 1080, h: 2346, frames: 339 },
  'recordings/REAL-owner-home-and-sales-tablet.mp4': { w: 1200, h: 1718, frames: 381 },
  'recordings/REAL-owner-orders-board.mp4': { w: 1080, h: 2346, frames: 465 },
  'screens/customer-full-shop-scroll.mp4': { w: 1080, h: 2268, frames: 102 },
  'screens/customer-install-as-app.mp4': { w: 1080, h: 2268, frames: 116 },
  'screens/customer-menu-with-groceries-scroll.mp4': { w: 1080, h: 2268, frames: 121 },
  'screens/customer-payment-options.mp4': { w: 1080, h: 2268, frames: 180 },
  'screens/customer-pick-item-add-to-basket.mp4': { w: 1080, h: 2268, frames: 67 },
  'screens/customer-saved-address-one-tap-order.mp4': { w: 1080, h: 2268, frames: 144 },
  'screens/customer-scan-then-shop-opens.mp4': { w: 1080, h: 2268, frames: 70 },
  'screens/customer-stamp-card-fills.mp4': { w: 1080, h: 2268, frames: 75 },
  'screens/owner-add-groceries-to-menu.mp4': { w: 1080, h: 2268, frames: 94 },
  'screens/owner-pos-ring-up.mp4': { w: 1080, h: 2268, frames: 52 },
  'screens/owner-write-suki-message.mp4': { w: 1080, h: 2268, frames: 68 },
} as const;
export type ClipName = keyof typeof CLIPS;

/** A moving app screen. Plays from `from` (shot-local frame inside a Sequence), skips `skip` clip frames, then holds its last frame (or loops if `loop`). */
export const ScreenClip: React.FC<{
  clip: ClipName;
  from?: number;
  skip?: number;
  speed?: number;
  loop?: boolean;
  objectFit?: 'cover' | 'contain';
  objectPosition?: string;
  style?: React.CSSProperties;
}> = ({
  clip,
  from = 0,
  skip = 0,
  speed = 1,
  loop = false,
  objectFit = 'cover',
  objectPosition = 'top',
  style,
}) => {
  const frame = useCurrentFrame();
  const last = Math.max(1, CLIPS[clip].frames - 2);
  const raw = (frame - from) * speed + skip;
  const at = loop
    ? Math.round((((raw - skip) % Math.max(1, last - skip)) + Math.max(1, last - skip)) % Math.max(1, last - skip) + skip)
    : Math.round(Math.min(last, Math.max(0, raw)));
  return (
    <Freeze frame={at}>
      <OffthreadVideo
        muted
        src={V3(clip)}
        style={{ width: '100%', height: '100%', objectFit, objectPosition, ...style }}
      />
    </Freeze>
  );
};

/** The 3D phone, held by a real paper hand. The hand sits in the same tilt as the phone, so it never slides off.
 *  hold = null for a standing phone. The arm image ends below the phone: keep its end outside the picture or behind a table. */
export const HeldPhone: React.FC<{
  width: number;
  tiltX?: number;
  tiltY?: number;
  tiltZ?: number;
  hold?: { who: 'girl' | 'ate'; thumb: 'left' | 'right' } | null;
  showIsland?: boolean;
  screenStatusBar?: { bg?: string; dark?: boolean; time?: string };
  frameColor?: string;
  children: React.ReactNode;
  style?: React.CSSProperties;
}> = ({
  width,
  tiltX = 0,
  tiltY = 0,
  tiltZ = 0,
  hold = null,
  showIsland = true,
  screenStatusBar,
  frameColor,
  children,
  style,
}) => {
  const k = width / 640;
  const height = Math.round(width * 2.045);
  const layer: React.CSSProperties = {
    position: 'absolute',
    width: 1400 * k,
    height: 2100 * k,
    left: width / 2 - 700 * k,
    top: height / 2 - 900 * k,
    maxWidth: 'none',
    pointerEvents: 'none',
  };
  const src = (n: string) => V3(`props/phone-hold-${hold?.who}-thumb-${hold?.thumb}-${n}.png`);
  const baseTransform = `perspective(1400px) rotateX(${tiltX}deg) rotateY(${tiltY}deg) rotateZ(${tiltZ}deg)`;
  const { transform: extraTransform, ...restStyle } = style ?? {};
  return (
    <div
      style={{
        position: 'absolute',
        width,
        height,
        transformStyle: 'preserve-3d',
        ...restStyle,
        transform: extraTransform ? `${extraTransform} ${baseTransform}` : baseTransform,
      }}
    >
      {hold && <Img src={src('1-behind-phone')} style={layer} />}
      <Phone3D
        width={width}
        showIsland={showIsland}
        screenStatusBar={screenStatusBar}
        frameColor={frameColor}
      >
        {children}
      </Phone3D>
      {hold && <Img src={src('2-fingers-over-phone')} style={layer} />}
    </div>
  );
};

export type PersonName =
  | 'ate-both-hands-up-excited' | 'ate-hands-on-hips-happy' | 'ate-shocked-hands-up' | 'ate-talking-wave' | 'ate-thumb-to-left' | 'ate-thumb-to-right' | 'ate-worried-hand-up' | 'ate-worried-hands-on-hips'
  | 'girl-hands-on-hips-happy' | 'girl-shocked-hands-up' | 'girl-thumb-to-left' | 'girl-waving' | 'girl-worried'
  | 'kuya-hands-on-hips-happy' | 'kuya-thumb-to-right' | 'kuya-waving' | 'kuya-motorcycle-riding-left';

/** A moving person (blinks, sways, moves the hands), 1000x1200, 4 second loop. They are cut flat at the waist:
 *  always put a table, counter, phone or card over the bottom edge. */
export const Person: React.FC<{ name: PersonName; width: number; style?: React.CSSProperties }> = ({ name, width, style }) => (
  <div style={{ position: 'absolute', width, height: width * 1.2, pointerEvents: 'none', ...style }}>
    <Loop durationInFrames={120}>
      <OffthreadVideo muted transparent src={V3(`people/${name}.webm`)} style={{ width: '100%', height: '100%' }} />
    </Loop>
  </div>
);

/** A loose cut-out with its shadow. */
export const Prop: React.FC<{ name: string; width: number; style?: React.CSSProperties }> = ({ name, width, style }) => (
  <Img src={V3(`props/${name}.png`)} style={{ position: 'absolute', width, maxWidth: 'none', ...style }} />
);

/** Our own arm that taps. x, y = where the finger tip touches. from = the side it comes from. press 0..1 = pressed down. */
export const TapArm: React.FC<{
  who: 'girl' | 'ate';
  from: 'left' | 'right';
  x: number;
  y: number;
  scale?: number;
  press?: number;
  style?: React.CSSProperties;
}> = ({ who, from, x, y, scale = 1, press = 0, style }) => {
  const tipX = from === 'left' ? 1135 : 268;
  const tipY = 104;
  const back = 22 * (1 - press) * scale;
  return (
    <Prop
      name={`finger-tap-${who}-from-lower-${from}`}
      width={1400 * scale}
      style={{
        left: x - tipX * scale + (from === 'left' ? -back : back),
        top: y - tipY * scale + back,
        pointerEvents: 'none',
        ...style,
      }}
    />
  );
};

/** Captions on the voice, exact locked script. The word being said is yellow, later words are dim.
 *  Stays inside x 60..905 below y 1060 and above y 1455. Mount ONCE at the top level of FilmV3. */
export const VoiceCaption: React.FC<{ bottom?: number }> = ({ bottom = 472 }) => {
  const t = useCurrentFrame() / 30;
  const i = Math.max(0, lastIndex(timing.lines, (l) => l.start - 0.07 <= t));
  const words = timing.lines[i].words as unknown as [string, number][];
  const now = lastIndex(words, ([, s]) => s - 0.05 <= t);
  const fullLen = words.map(([w]) => w).join(' ').length;
  const size = Math.min(54, Math.max(34, 1340 / Math.max(14, fullLen) + 14));
  return (
    <div
      style={{
        position: 'absolute',
        bottom,
        left: 60,
        right: 175,
        display: 'flex',
        justifyContent: 'center',
        zIndex: 90,
        pointerEvents: 'none',
      }}
    >
      <div
        style={{
          background: 'rgba(12,16,26,0.95)',
          padding: '15px 28px',
          borderRadius: 26,
          maxWidth: 830,
          textAlign: 'center',
          fontFamily: "'Archivo V3', 'Inter Variable', sans-serif",
          fontSize: size,
          lineHeight: 1.12,
          letterSpacing: '0.005em',
          boxShadow: '0 14px 32px rgba(0,0,0,0.44)',
          border: '2px solid rgba(255,255,255,0.14)',
        }}
      >
        {words.map(([w], n) => (
          <span
            key={n}
            style={{
              color: n === now ? '#FFD60A' : n < now ? '#FFFFFF' : 'rgba(255,255,255,0.48)',
            }}
          >
            {w}{' '}
          </span>
        ))}
      </div>
    </div>
  );
};
