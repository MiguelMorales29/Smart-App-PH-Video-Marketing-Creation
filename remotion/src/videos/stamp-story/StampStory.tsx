import React from 'react';
import {
  AbsoluteFill,
  Img,
  OffthreadVideo,
  Sequence,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';
import {SfxTrack} from './audio/SfxTrack';
import {CaptionTrack} from './components/CaptionTrack';
import {CommentCTA} from './components/CommentCTA';
import {BarCompare, CitationTag} from './components/DataBits';
import {MarkerSweep, SlamIn, StampIn} from './components/KineticText';
import {SafeZoneOverlay} from './components/SafeZoneOverlay';
import {TransitionEnvelope} from './components/TransitionKit';
import {hasAsset} from './data/availableAssets';
import cuesRaw from './data/cues.json';
import type {BeatTiming, LineTiming, StampStoryProps} from './data/schema';
import timingsRaw from './data/timings.json';
import {BRAND, VIDEO} from './lib/brand';
import {clampedProgress, easeInOutCubic, easeOutBack, easeOutCubic} from './lib/easing';
import {SAFE, SAFE_CONTENT} from './lib/safeZone';
import {FONTS, contrastBoxStyle, strokeShadowStyle} from './lib/typography';
import {PaperGridBackdrop} from './scenes/PaperGridBackdrop';

export const defaultStampStoryTimings = timingsRaw as StampStoryProps['timings'];

export const defaultStampStoryProps: StampStoryProps = {
  showSafeZone: true,
  profile: 'facebook',
  timings: defaultStampStoryTimings,
};

/** Named moments in the voice track (absolute seconds), generated together with timings.json. */
type CueName = keyof typeof cuesRaw;
const CUES = cuesRaw as Record<CueName, number>;

const FPS = 30;
const src = (p: string) => staticFile(`stamp-story/${p}`);

/** Frame inside the current beat at which a named cue happens. */
const cueFrame = (name: CueName, beatStart: number) => Math.round((CUES[name] - beatStart) * FPS);

interface SceneProps {
  beatStart: number;
  durationFrames: number;
  lines: LineTiming[];
}

/* ------------------------------------------------------------------ helpers */

const SafeStage: React.FC<{children: React.ReactNode; style?: React.CSSProperties}> = ({children, style}) => (
  <div
    style={{
      position: 'absolute',
      top: SAFE.top,
      left: SAFE.left,
      width: SAFE_CONTENT.width,
      height: SAFE_CONTENT.height - 230,
      display: 'flex',
      flexDirection: 'column',
      alignItems: 'center',
      justifyContent: 'center',
      boxSizing: 'border-box',
      ...style,
    }}
  >
    {children}
  </div>
);

/** Cut-out PNG that enters with a springy overshoot and idles with a gentle float. */
const Cutout: React.FC<{
  file: string;
  at?: number;
  width: number;
  x: number;
  y: number;
  rotate?: number;
  float?: number;
  from?: 'pop' | 'drop' | 'left' | 'right';
}> = ({file, at = 0, width, x, y, rotate = 0, float = 6, from = 'pop'}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  if (frame < at || !hasAsset(file)) return null;
  const s = spring({frame: frame - at, fps, config: {damping: 11, stiffness: 160, mass: 0.7}});
  const bob = Math.sin((frame - at) / 14) * float;
  let tx = 0;
  let ty = 0;
  let sc = 1;
  if (from === 'pop') sc = interpolate(s, [0, 1], [0.2, 1]);
  if (from === 'drop') ty = interpolate(s, [0, 1], [-700, 0]);
  if (from === 'left') tx = interpolate(s, [0, 1], [-900, 0]);
  if (from === 'right') tx = interpolate(s, [0, 1], [900, 0]);
  return (
    <Img
      src={src(file)}
      style={{
        position: 'absolute',
        left: x,
        top: y,
        width,
        transform: `translate(${tx.toFixed(1)}px, ${(ty + bob).toFixed(1)}px) scale(${sc.toFixed(3)}) rotate(${rotate}deg)`,
        transformOrigin: 'center bottom',
        filter: 'drop-shadow(0 14px 18px rgba(0,0,0,0.28))',
      }}
    />
  );
};

/** Full-bleed plate with a slow Ken Burns push. */
const Plate: React.FC<{file: string; zoomTo?: number; panX?: number; panY?: number; filter?: string; dim?: number}> = ({
  file,
  zoomTo = 1.1,
  panX = 0,
  panY = -20,
  filter,
  dim = 0,
}) => {
  const frame = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const t = easeInOutCubic(clampedProgress(frame, 0, Math.max(30, Math.min(durationInFrames, 300))));
  const z = 1.02 + (zoomTo - 1.02) * t;
  return (
    <AbsoluteFill style={{overflow: 'hidden', backgroundColor: BRAND.dark}}>
      <Img
        src={src(file)}
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'cover',
          transform: `translate(${(panX * t).toFixed(1)}px, ${(panY * t).toFixed(1)}px) scale(${z.toFixed(4)})`,
          filter,
        }}
      />
      {dim > 0 && <AbsoluteFill style={{backgroundColor: `rgba(11,19,21,${dim})`}} />}
    </AbsoluteFill>
  );
};

/** Drifting clouds, steam or sparkles from the effects sheet. */
const Drift: React.FC<{file: string; y: number; width: number; speed: number; startX: number; opacity?: number}> = ({
  file,
  y,
  width,
  speed,
  startX,
  opacity = 0.9,
}) => {
  const frame = useCurrentFrame();
  return (
    <Img
      src={src(file)}
      style={{
        position: 'absolute',
        top: y + Math.sin(frame / 25) * 6,
        left: startX + frame * speed,
        width,
        opacity,
      }}
    />
  );
};

/** Paper stamp card from the real Tasa ni Joy card art, with ink stamps placed on its circles. */
const CIRCLES_X = [0.162, 0.331, 0.501, 0.67, 0.839];
const CIRCLES_Y = [0.505, 0.76];
const PaperCard: React.FC<{
  width: number;
  stamped?: number;
  stampAt?: number[];
  hideFrom?: number;
  soggy?: boolean;
}> = ({width, stamped = 0, stampAt = [], hideFrom, soggy = false}) => {
  const frame = useCurrentFrame();
  const aspect = soggy ? 604 / 944 : 592 / 940;
  const d = width * 0.134;
  const slots = Array.from({length: 10}, (_, i) => ({x: CIRCLES_X[i % 5], y: CIRCLES_Y[Math.floor(i / 5)]}));
  return (
    <div style={{position: 'relative', width, height: width * aspect}}>
      <Img
        src={src(soggy ? 'cutouts/props/card_paper_soggy.png' : 'cutouts/props/card_paper_clean.png')}
        style={{width: '100%', height: '100%', filter: 'drop-shadow(0 16px 22px rgba(0,0,0,0.3))'}}
      />
      {hideFrom !== undefined &&
        slots.slice(hideFrom).map((p, i) => (
          <div
            key={`h${i}`}
            style={{
              position: 'absolute',
              left: p.x * width - d * 0.7,
              top: p.y * width * aspect - d * 0.7,
              width: d * 1.4,
              height: d * 1.4,
              borderRadius: '50%',
              backgroundColor: '#F7ECD8',
            }}
          />
        ))}
      {slots.map((p, i) => {
        const at = i < stamped ? -100 : stampAt[i - stamped];
        if (at === undefined || frame < at) return null;
        const t = clampedProgress(frame, at, 6);
        const sc = 1.6 - 0.6 * easeOutBack(t, 1.6);
        return (
          <Img
            key={i}
            src={src(`cutouts/props/cup_stamp_0${(i % 3) + 1}.png`)}
            style={{
              position: 'absolute',
              left: p.x * width - d * 0.62,
              top: p.y * width * aspect - d * 0.62,
              width: d * 1.24,
              opacity: Math.min(1, t * 2),
              transform: `scale(${sc.toFixed(3)}) rotate(${((i * 37) % 20) - 10}deg)`,
            }}
          />
        );
      })}
    </div>
  );
};

/** Big headline that slams in on a cue frame. */
const Headline: React.FC<{at: number; children: React.ReactNode; size?: number; color?: string; rotate?: number}> = ({
  at,
  children,
  size = 120,
  color = BRAND.cream,
  rotate = -2,
}) => {
  const frame = useCurrentFrame();
  if (frame < at) return null;
  const t = clampedProgress(frame, at, 7);
  const sc = 1.5 - 0.5 * easeOutBack(t, 1.8);
  return (
    <div
      style={{
        fontFamily: FONTS.display,
        fontWeight: 800,
        fontSize: size,
        lineHeight: 1.02,
        letterSpacing: -2,
        color,
        textAlign: 'center',
        transform: `scale(${sc.toFixed(3)}) rotate(${rotate}deg)`,
        opacity: Math.min(1, t * 3),
        ...strokeShadowStyle(BRAND.dark, 12),
      }}
    >
      {children}
    </div>
  );
};

/** Small label chip in the UI font. */
const Tag: React.FC<{at: number; children: React.ReactNode; color?: string; bg?: string; size?: number}> = ({
  at,
  children,
  color = BRAND.dark,
  bg = BRAND.amber,
  size = 40,
}) => {
  const frame = useCurrentFrame();
  if (frame < at) return null;
  const t = easeOutBack(clampedProgress(frame, at, 8), 1.6);
  return (
    <div
      style={{
        fontFamily: FONTS.ui,
        fontWeight: 800,
        fontSize: size,
        color,
        backgroundColor: bg,
        padding: '10px 24px',
        borderRadius: 16,
        transform: `scale(${t.toFixed(3)}) rotate(-2deg)`,
        boxShadow: '0 8px 0 rgba(0,0,0,0.25)',
        whiteSpace: 'nowrap',
      }}
    >
      {children}
    </div>
  );
};

/* ------------------------------------------------------- actors and phone */

type Who = 'bea' | 'joy';
type Mood = 'normal' | 'happy' | 'sad';

/**
 * Full-body character in three-quarter view. Bea faces right (toward Ate Joy); Ate Joy is
 * mirrored so she faces left (toward Bea). Talking = quick bob and squash plus speech ticks.
 */
const Actor: React.FC<{
  who: Who;
  lines: LineTiming[];
  beatStart: number;
  x: number;
  bottom: number;
  height: number;
  moods?: {from: number; mood: Mood}[];
  enterAt?: number;
}> = ({who, lines, beatStart, x, bottom, height, moods = [], enterAt = 0}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = beatStart + frame / fps;
  const talking = lines.some((l) => l.speaker === who && t >= l.start - 0.05 && t <= l.end + 0.05);
  const mood = [...moods].reverse().find((m) => t >= m.from)?.mood ?? 'normal';
  const flip = who === 'joy';
  const width = height * (who === 'bea' ? 0.4 : 0.38);
  const s = spring({frame: frame - enterAt, fps, config: {damping: 12, stiffness: 140}});
  const enterX = interpolate(s, [0, 1], [flip ? 700 : -700, 0]);
  const bob = talking ? Math.abs(Math.sin(frame / 2.6)) * -10 : Math.sin(frame / 18) * 3;
  const squash = talking ? 1 + Math.sin(frame / 2.6) * 0.012 : 1;
  const hop = mood === 'happy' ? -Math.abs(Math.sin(frame / 5)) * 22 : 0;
  const slump = mood === 'sad' ? 14 : 0;
  const lean = mood === 'sad' ? (flip ? 3 : -3) : talking ? (flip ? -1.5 : 1.5) : 0;
  const headX = flip ? width * 0.3 : width * 0.7;
  return (
    <div
      style={{
        position: 'absolute',
        left: x,
        top: bottom - height,
        width,
        height,
        transform: `translate(${enterX.toFixed(1)}px, ${(bob + hop + slump).toFixed(1)}px) rotate(${lean}deg) scaleY(${squash.toFixed(4)})`,
        transformOrigin: 'center bottom',
      }}
    >
      <Img
        src={src(`cutouts/${who}/pose_three_quarter.png`)}
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'contain',
          objectPosition: 'center bottom',
          transform: flip ? 'scaleX(-1)' : undefined,
          filter: `drop-shadow(0 18px 20px rgba(0,0,0,0.35))${mood === 'sad' ? ' saturate(0.75) brightness(0.92)' : ''}`,
        }}
      />
      {talking && (
        <div style={{position: 'absolute', top: height * 0.06, left: flip ? headX - 120 : headX + 40, width: 80, height: 80}}>
          {[0, 1, 2].map((i) => {
            const on = (Math.floor(frame / 4) + i) % 3 !== 0;
            return (
              <div
                key={i}
                style={{
                  position: 'absolute',
                  left: flip ? 40 - i * 4 : i * 4,
                  top: i * 26,
                  width: 40 - Math.abs(1 - i) * 10,
                  height: 8,
                  borderRadius: 8,
                  backgroundColor: who === 'bea' ? BRAND.amber : BRAND.tealLight,
                  opacity: on ? 1 : 0.25,
                  transform: `rotate(${(flip ? 1 : -1) * (i - 1) * 28}deg)`,
                }}
              />
            );
          })}
        </div>
      )}
      <div
        style={{
          position: 'absolute',
          left: '50%',
          top: -46,
          transform: 'translateX(-50%)',
          fontFamily: FONTS.ui,
          fontWeight: 800,
          fontSize: 30,
          letterSpacing: 1.5,
          color: BRAND.dark,
          backgroundColor: who === 'bea' ? BRAND.amber : BRAND.tealLight,
          padding: '4px 16px',
          borderRadius: 999,
          whiteSpace: 'nowrap',
          boxShadow: '0 4px 0 rgba(0,0,0,0.25)',
        }}
      >
        {who === 'bea' ? 'BEA' : 'ATE JOY'}
      </div>
    </div>
  );
};

/** iPhone-style frame around a real 1170x2532 (3x) Smart App PH screenshot. */
const SHOT_RATIO = 2532 / 1170;
const IPhone: React.FC<{
  screen: string;
  width: number;
  x: number;
  y: number;
  statusBg?: string;
  tilt?: number;
  enterAt?: number;
  children?: React.ReactNode;
}> = ({screen, width, x, y, statusBg = '#EEE2CF', tilt = 0, enterAt = 0, children}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  if (frame < enterAt) return null;
  const s = spring({frame: frame - enterAt, fps, config: {damping: 13, stiffness: 150}});
  const bezel = Math.round(width * 0.04);
  const sw = width - bezel * 2;
  const statusH = Math.round(sw * 0.11);
  const sh = Math.round(sw * SHOT_RATIO) + statusH;
  const r = Math.round(width * 0.15);
  const fs = Math.round(sw * 0.045);
  return (
    <div
      style={{
        position: 'absolute',
        left: x,
        top: y,
        width,
        height: sh + bezel * 2,
        borderRadius: r,
        background: 'linear-gradient(145deg, #3A3F45 0%, #111417 45%, #2A2E33 100%)',
        padding: bezel,
        boxSizing: 'border-box',
        boxShadow: '0 40px 70px rgba(0,0,0,0.45), inset 0 0 0 3px #5B6168',
        transform: `translateY(${((1 - s) * 500).toFixed(1)}px) rotate(${tilt}deg) scale(${(0.9 + 0.1 * s).toFixed(4)})`,
        opacity: Math.min(1, s * 1.5),
      }}
    >
      {[0.18, 0.27, 0.36].map((top, i) => (
        <div key={i} style={{position: 'absolute', left: -6, top: sh * top, width: 6, height: i === 0 ? 40 : 70, borderRadius: 3, backgroundColor: '#2A2E33'}} />
      ))}
      <div style={{position: 'absolute', right: -6, top: sh * 0.28, width: 6, height: 100, borderRadius: 3, backgroundColor: '#2A2E33'}} />
      <div style={{position: 'relative', width: sw, height: sh, borderRadius: r - bezel, overflow: 'hidden', backgroundColor: statusBg}}>
        <div
          style={{
            height: statusH,
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
            padding: `0 ${Math.round(sw * 0.08)}px`,
            fontFamily: FONTS.ui,
            fontWeight: 800,
            fontSize: fs,
            color: '#111',
          }}
        >
          <span>9:41</span>
          <span style={{display: 'flex', gap: fs * 0.35, alignItems: 'flex-end'}}>
            {[0.35, 0.55, 0.75, 1].map((h, i) => (
              <span key={i} style={{width: fs * 0.22, height: fs * 0.75 * h, backgroundColor: '#111', borderRadius: 2}} />
            ))}
            <span style={{width: fs * 1.6, height: fs * 0.75, border: '2px solid #111', borderRadius: 4, marginLeft: fs * 0.3, padding: 1, boxSizing: 'border-box'}}>
              <span style={{display: 'block', width: '80%', height: '100%', backgroundColor: '#111', borderRadius: 2}} />
            </span>
          </span>
        </div>
        <div
          style={{
            position: 'absolute',
            top: Math.round(statusH * 0.18),
            left: '50%',
            transform: 'translateX(-50%)',
            width: sw * 0.3,
            height: statusH * 0.64,
            borderRadius: 999,
            backgroundColor: '#000',
          }}
        />
        <Img src={src(screen)} style={{display: 'block', width: sw, height: sh - statusH, objectFit: 'cover', objectPosition: 'top'}} />
        <div style={{position: 'absolute', left: 0, top: statusH, width: sw, height: sh - statusH}}>{children}</div>
      </div>
    </div>
  );
};

/** Tap ripple drawn inside a phone screen (x, y as fractions of the screenshot). */
const Tap: React.FC<{at: number; fx: number; fy: number; w: number}> = ({at, fx, fy, w}) => {
  const frame = useCurrentFrame();
  if (frame < at || frame > at + 18) return null;
  const t = clampedProgress(frame, at, 18);
  const d = w * 0.18 * (0.4 + t);
  return (
    <div
      style={{
        position: 'absolute',
        left: fx * w - d / 2,
        top: fy * w * SHOT_RATIO - d / 2,
        width: d,
        height: d,
        borderRadius: '50%',
        border: `6px solid ${BRAND.amber}`,
        backgroundColor: 'rgba(245,158,11,0.25)',
        opacity: 1 - t,
      }}
    />
  );
};

/** iOS-style notification banner that slides down inside the phone screen. */
const Notice: React.FC<{at: number; w: number; title: string; body: string}> = ({at, w, title, body}) => {
  const frame = useCurrentFrame();
  if (frame < at) return null;
  const d = easeOutBack(clampedProgress(frame, at, 10), 1.3);
  return (
    <div
      style={{
        position: 'absolute',
        left: w * 0.03,
        top: w * 0.02,
        width: w * 0.94,
        transform: `translateY(${((1 - d) * -220).toFixed(1)}px)`,
        backgroundColor: 'rgba(250,250,250,0.97)',
        borderRadius: w * 0.06,
        padding: `${w * 0.035}px ${w * 0.04}px`,
        boxSizing: 'border-box',
        display: 'flex',
        gap: w * 0.03,
        alignItems: 'center',
        boxShadow: '0 12px 30px rgba(0,0,0,0.3)',
        fontFamily: FONTS.ui,
      }}
    >
      <div style={{width: w * 0.12, height: w * 0.12, borderRadius: w * 0.03, backgroundColor: '#6F4E37', display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0}}>
        <span style={{color: '#fff', fontWeight: 800, fontSize: w * 0.045}}>KJ</span>
      </div>
      <div style={{flex: 1}}>
        <div style={{display: 'flex', justifyContent: 'space-between', fontSize: w * 0.034, color: '#666', fontWeight: 700}}>
          <span>KAPÉ JUAN COFFEE</span>
          <span>now</span>
        </div>
        <div style={{fontSize: w * 0.044, fontWeight: 800, color: '#111'}}>{title}</div>
        <div style={{fontSize: w * 0.04, fontWeight: 700, color: '#333'}}>{body}</div>
      </div>
    </div>
  );
};

/** Small honesty tag: these screens are the public demo shop. */
const DemoTag: React.FC<{at?: number}> = ({at = 0}) => (
  <Tag at={at} bg={BRAND.cream} size={30}>
    REAL APP · DEMO SHOP KAPÉ JUAN
  </Tag>
);

/** Full-screen generated video insert with a quick flash in. */
const ClipInsert: React.FC<{file: string; from: number; to: number; label?: string}> = ({file, from, to, label}) => {
  const frame = useCurrentFrame();
  if (frame < from || frame >= to || !hasAsset(file)) return null;
  return (
    <AbsoluteFill style={{zIndex: 40}}>
      <Sequence from={from} durationInFrames={Math.max(1, to - from)} layout="none">
        <OffthreadVideo src={src(file)} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      </Sequence>
      {frame - from < 2 && <AbsoluteFill style={{backgroundColor: BRAND.cream}} />}
      {label && (
        <div style={{position: 'absolute', top: SAFE.top + 20, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
          <Tag at={from + 3}>{label}</Tag>
        </div>
      )}
    </AbsoluteFill>
  );
};


/* ------------------------------------------------- animated explainer panels */

const PANEL = {x: 488, y: 392, w: 392};
const COFFEE = '#6F4E37';

/** Panel shell that slides in from the right beside the phone. */
const ExplainerPanel: React.FC<{at?: number; children: React.ReactNode; title: string; sub: string}> = ({
  at = 0,
  children,
  title,
  sub,
}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  if (frame < at) return null;
  const s = spring({frame: frame - at, fps, config: {damping: 14, stiffness: 140}});
  return (
    <div
      style={{
        position: 'absolute',
        left: PANEL.x,
        top: PANEL.y,
        width: PANEL.w,
        backgroundColor: BRAND.cream,
        borderRadius: 34,
        padding: '22px 22px 24px',
        boxSizing: 'border-box',
        boxShadow: '0 30px 60px rgba(0,0,0,0.4), inset 0 0 0 4px rgba(11,19,21,0.08)',
        transform: `translateX(${((1 - s) * 520).toFixed(1)}px) rotate(${((1 - s) * 6).toFixed(2)}deg)`,
        fontFamily: FONTS.ui,
        color: BRAND.dark,
      }}
    >
      <div style={{fontFamily: FONTS.display, fontWeight: 800, fontSize: 44, lineHeight: 1, letterSpacing: -1}}>{title}</div>
      <div style={{fontWeight: 800, fontSize: 21, color: '#7A6650', marginTop: 6, letterSpacing: 0.5}}>{sub}</div>
      <div style={{marginTop: 16}}>{children}</div>
    </div>
  );
};

interface TableStep {
  at: number;
  count: number;
  /** 0 = join, 1 = order, 2 = reward */
  rule?: number;
}

const RULES: {k: string; v: string}[] = [
  {k: 'JOIN', v: '+1 welcome stamp'},
  {k: 'ORDER ₱150+', v: '+1 stamp'},
  {k: '10 STAMPS', v: 'Libreng Suki Tumbler'},
];

/** Animated stamp table: stamps slam into a 2x5 grid, counter and bar follow, the active rule lights up. */
const StampTable: React.FC<{
  steps: TableStep[];
  at?: number;
  giftPulseFrom?: number;
  glowFirstFrom?: number;
  note?: {at: number; text: string; bg?: string};
}> = ({steps, at = 0, giftPulseFrom, glowFirstFrom, note}) => {
  const frame = useCurrentFrame();
  const cur = [...steps].reverse().find((st) => frame >= st.at) ?? steps[0];
  // frame at which stamp i lands
  const landAt = (i: number) => {
    let prev = 0;
    for (const st of steps) {
      if (st.count > i) return i < prev ? -1000 : st.at + (i - prev) * 6;
      prev = Math.max(prev, st.count);
    }
    return Infinity;
  };
  const shown = Array.from({length: 10}, (_, i) => frame >= landAt(i)).filter(Boolean).length;
  const lastChange = [...steps].reverse().find((st) => frame >= st.at)?.at ?? 0;
  const pop = 1 + 0.18 * (1 - easeOutCubic(clampedProgress(frame, lastChange + 2, 10)));
  const barT = easeOutCubic(clampedProgress(frame, lastChange, 14));
  const prevCount = (() => {
    const idx = steps.indexOf(cur);
    return idx > 0 ? steps[idx - 1].count : cur.count;
  })();
  const barW = (prevCount + (cur.count - prevCount) * barT) / 10;
  const cell = 58;
  const gap = 11;
  return (
    <ExplainerPanel at={at} title="STAMP CARD" sub="KAPÉ JUAN · 10 = 1 LIBRE">
      <div style={{display: 'grid', gridTemplateColumns: `repeat(5, ${cell}px)`, gap, justifyContent: 'center'}}>
        {Array.from({length: 10}, (_, i) => {
          const la = landAt(i);
          const filled = frame >= la;
          const t = filled ? clampedProgress(frame, la, 7) : 0;
          const sc = filled ? 1.9 - 0.9 * easeOutBack(t, 1.7) : 1;
          const isGift = i === 9;
          const giftPulse = isGift && giftPulseFrom !== undefined && frame >= giftPulseFrom && !filled;
          const pulse = giftPulse ? 1 + 0.12 * Math.abs(Math.sin((frame - giftPulseFrom) / 5)) : 1;
          const glow = i === 0 && glowFirstFrom !== undefined && frame >= glowFirstFrom;
          return (
            <div
              key={i}
              style={{
                position: 'relative',
                width: cell,
                height: cell,
                borderRadius: '50%',
                border: filled ? 'none' : `4px dashed ${giftPulse ? BRAND.amber : BRAND.creamLine}`,
                backgroundColor: giftPulse ? 'rgba(245,158,11,0.18)' : 'rgba(255,255,255,0.6)',
                boxSizing: 'border-box',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                transform: `scale(${pulse.toFixed(3)})`,
                boxShadow: glow ? `0 0 0 6px ${BRAND.amber}, 0 0 26px ${BRAND.amber}` : undefined,
              }}
            >
              {!filled && (
                <span style={{fontWeight: 800, fontSize: isGift ? 17 : 22, color: giftPulse ? '#B45309' : '#B9A88C'}}>
                  {isGift ? 'LIBRE' : i + 1}
                </span>
              )}
              {filled && (
                <div
                  style={{
                    position: 'absolute',
                    inset: 0,
                    borderRadius: '50%',
                    backgroundColor: COFFEE,
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    opacity: Math.min(1, t * 2.5),
                    transform: `scale(${sc.toFixed(3)}) rotate(${((i * 37) % 24) - 12}deg)`,
                    boxShadow: '0 5px 0 rgba(0,0,0,0.25)',
                  }}
                >
                  <Img src={src(`cutouts/props/cup_stamp_0${(i % 3) + 1}.png`)} style={{width: cell * 0.78, filter: 'brightness(0) invert(1)'}} />
                </div>
              )}
            </div>
          );
        })}
      </div>
      <div style={{display: 'flex', alignItems: 'baseline', justifyContent: 'center', gap: 10, marginTop: 14}}>
        <span
          style={{
            fontFamily: FONTS.display,
            fontWeight: 800,
            fontSize: 92,
            lineHeight: 1,
            color: COFFEE,
            display: 'inline-block',
            transform: `scale(${pop.toFixed(3)})`,
          }}
        >
          {shown}
        </span>
        <span style={{fontFamily: FONTS.display, fontWeight: 800, fontSize: 48, color: '#7A6650'}}>/ 10</span>
      </div>
      <div style={{height: 20, borderRadius: 999, backgroundColor: BRAND.creamLine, overflow: 'hidden', margin: '6px 4px 16px'}}>
        <div style={{width: `${(barW * 100).toFixed(2)}%`, height: '100%', borderRadius: 999, background: `linear-gradient(90deg, ${BRAND.amber}, ${COFFEE})`}} />
      </div>
      <div style={{display: 'flex', flexDirection: 'column', gap: 9}}>
        {RULES.map((r, i) => {
          const rowAt = at + 10 + i * 7;
          if (frame < rowAt) return <div key={r.k} style={{height: 58}} />;
          const rt = easeOutBack(clampedProgress(frame, rowAt, 8), 1.4);
          const on = cur.rule === i && frame >= cur.at;
          return (
            <div
              key={r.k}
              style={{
                height: 58,
                display: 'flex',
                alignItems: 'center',
                gap: 10,
                padding: '0 14px',
                borderRadius: 16,
                backgroundColor: on ? BRAND.amber : '#EFE3CC',
                opacity: on || cur.rule === undefined ? 1 : 0.55,
                transform: `translateX(${((1 - rt) * 60).toFixed(1)}px) scale(${on ? 1.04 : 1})`,
                boxShadow: on ? '0 6px 0 rgba(0,0,0,0.2)' : undefined,
              }}
            >
              <span style={{fontWeight: 800, fontSize: 21, whiteSpace: 'nowrap'}}>{r.k}</span>
              <span style={{fontWeight: 800, fontSize: 21, color: on ? BRAND.dark : '#7A6650'}}>→</span>
              <span style={{fontWeight: 700, fontSize: 20, lineHeight: 1.1}}>{r.v}</span>
            </div>
          );
        })}
      </div>
      {note && frame >= note.at && (
        <div style={{position: 'absolute', left: 0, right: 0, bottom: -64, display: 'flex', justifyContent: 'center'}}>
          <Tag at={note.at} bg={note.bg ?? BRAND.amber} size={30}>
            {note.text}
          </Tag>
        </div>
      )}
    </ExplainerPanel>
  );
};

/** Owner explainer: the two member groups the dashboard sorts for you. */
const BucketPanel: React.FC<{fAlmost: number; fQuiet: number}> = ({fAlmost, fQuiet}) => {
  const frame = useCurrentFrame();
  const active = frame >= fQuiet ? 1 : frame >= fAlmost ? 0 : -1;
  const buckets = [
    {name: 'ALMOST', n: 6, sub: '1 o 2 stamp na lang', filled: 9, color: BRAND.amber, chip: 'Paalala: malapit na!'},
    {name: 'QUIET', n: 9, sub: '30 araw nang walang order', filled: 5, color: BRAND.tealLight, chip: 'Send news: balik ka!'},
  ];
  return (
    <ExplainerPanel title="MEMBERS" sub="36 SUKI · AUTO-SORTED">
      <div style={{display: 'flex', flexDirection: 'column', gap: 16}}>
        {buckets.map((b, i) => {
          const on = active === i;
          const at = 8 + i * 8;
          if (frame < at) return <div key={b.name} style={{height: 250}} />;
          const t = easeOutBack(clampedProgress(frame, at, 9), 1.4);
          const onAt = i === 0 ? fAlmost : fQuiet;
          const onT = on ? easeOutBack(clampedProgress(frame, onAt, 8), 1.6) : 0;
          return (
            <div
              key={b.name}
              style={{
                height: 250,
                boxSizing: 'border-box',
                borderRadius: 24,
                padding: '16px 18px',
                backgroundColor: on ? '#FFFFFF' : '#EFE3CC',
                border: `5px solid ${on ? b.color : 'transparent'}`,
                opacity: active === -1 || on ? 1 : 0.5,
                transform: `translateX(${((1 - t) * 60).toFixed(1)}px) scale(${(1 + 0.05 * onT).toFixed(3)})`,
                boxShadow: on ? '0 14px 30px rgba(0,0,0,0.25)' : undefined,
              }}
            >
              <div style={{display: 'flex', alignItems: 'center', justifyContent: 'space-between'}}>
                <span style={{fontWeight: 800, fontSize: 26, backgroundColor: b.color, color: BRAND.dark, borderRadius: 999, padding: '4px 16px'}}>{b.name}</span>
                <span style={{fontFamily: FONTS.display, fontWeight: 800, fontSize: 64, lineHeight: 1, color: BRAND.dark}}>
                  {b.n}
                  <span style={{fontSize: 26, color: '#7A6650'}}> suki</span>
                </span>
              </div>
              <div style={{fontWeight: 800, fontSize: 22, marginTop: 6, color: '#5B4A38'}}>{b.sub}</div>
              <div style={{display: 'flex', gap: 6, marginTop: 12}}>
                {Array.from({length: 10}, (_, k) => (
                  <span
                    key={k}
                    style={{
                      width: 26,
                      height: 26,
                      borderRadius: '50%',
                      backgroundColor: k < b.filled ? COFFEE : 'transparent',
                      border: k < b.filled ? 'none' : `3px dashed ${BRAND.creamLine}`,
                      boxSizing: 'border-box',
                    }}
                  />
                ))}
              </div>
              {on && (
                <div style={{marginTop: 12, display: 'inline-block', fontWeight: 800, fontSize: 21, color: BRAND.text, backgroundColor: BRAND.dark, borderRadius: 999, padding: '6px 14px', opacity: Math.min(1, onT)}}>
                  {b.chip}
                </div>
              )}
            </div>
          );
        })}
      </div>
    </ExplainerPanel>
  );
};

/* ------------------------------------------------------------------- scenes */

/** B01 + B16: a hand slaps the card down and lifts off to show two free stamps. Frame 0 is the loop frame. */
const HookScene: React.FC<SceneProps & {loopEnd?: boolean}> = ({durationFrames, loopEnd = false}) => {
  const frame = useCurrentFrame();
  const handY = loopEnd
    ? interpolate(frame, [Math.max(0, durationFrames - 14), Math.max(1, durationFrames - 4)], [-1500, 0], {
        extrapolateLeft: 'clamp',
        extrapolateRight: 'clamp',
      })
    : interpolate(frame, [9, 20], [0, -1500], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const shake = !loopEnd && frame < 9 ? Math.sin(frame * 2.5) * 6 : 0;
  const handOnCard = loopEnd ? frame >= durationFrames - 5 : frame < 11;
  return (
    <AbsoluteFill>
      <Plate file="plates/street_golden.jpg" zoomTo={1.08} dim={0.45} filter="blur(6px)" />
      <SafeStage style={{paddingTop: 180}}>
        <div style={{transform: `translateX(${shake.toFixed(1)}px) rotate(-3deg)`, opacity: handOnCard ? 0 : 1}}>
          <PaperCard width={760} stamped={loopEnd ? 2 : 0} stampAt={loopEnd ? [] : [10, 16]} />
        </div>
      </SafeStage>
      <Img
        src={src('cutouts/hand_card_slam.png')}
        style={{
          position: 'absolute',
          left: 170,
          top: 420,
          width: 760,
          transform: `translateY(${handY.toFixed(1)}px) rotate(-4deg)`,
          filter: 'drop-shadow(0 30px 30px rgba(0,0,0,0.45))',
        }}
      />
      <div style={{position: 'absolute', top: SAFE.top + 10, left: SAFE.left, right: 1080 - SAFE.right, display: 'flex', justifyContent: 'center'}}>
        <Headline at={-8} size={128} color={BRAND.amber}>
          2 LIBRENG
          <br />
          STAMP?
        </Headline>
      </div>
    </AbsoluteFill>
  );
};

/** B02: "Hindi 'yan bait. Psychology 'yan." */
const PsychologyScene: React.FC<SceneProps> = ({beatStart}) => {
  const frame = useCurrentFrame();
  const fPsy = cueFrame('psychology', beatStart);
  const z = 1 + 0.04 * easeInOutCubic(clampedProgress(frame, 0, 110));
  return (
    <AbsoluteFill style={{backgroundColor: BRAND.dark}}>
      <Drift file="cutouts/fx/sparkle_01.png" y={360} width={110} speed={0.4} startX={120} opacity={0.8} />
      <Drift file="cutouts/fx/sparkle_02.png" y={980} width={130} speed={-0.3} startX={760} opacity={0.8} />
      <SafeStage style={{gap: 30, transform: `scale(${z.toFixed(4)})`}}>
        <Headline at={2} size={104} color={BRAND.cream} rotate={-3}>
          HINDI &apos;YAN
          <br />
          <span style={{color: BRAND.stampRed}}>BAIT.</span>
        </Headline>
        {frame >= fPsy && (
          <SlamIn startFrame={fPsy} variant="keyword" color={BRAND.cream}>
            <MarkerSweep startFrame={fPsy + 4} durationFrames={10} barColor={BRAND.amber} textColor={BRAND.dark}>
              PSYCHOLOGY
            </MarkerSweep>
          </SlamIn>
        )}
      </SafeStage>
      <Cutout file="cutouts/bea/face_determined.png" at={fPsy + 6} width={250} x={640} y={900} rotate={6} />
    </AbsoluteFill>
  );
};

/** B03: preview of the payoff: the real app card, one stamp to go. */
const TeaserScene: React.FC<SceneProps> = () => (
  <AbsoluteFill style={{background: `linear-gradient(170deg, ${BRAND.surface} 0%, ${BRAND.dark} 100%)`}}>
    <div style={{position: 'absolute', top: SAFE.top + 10, left: 0, right: 0, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 12}}>
      <Tag at={0} bg={BRAND.tealLight}>
        SA DULO: PARA SA TINDAHAN MO
      </Tag>
    </div>
    <IPhone screen="ui/kj_member_9of10.png" width={420} x={330} y={380} tilt={-3} />
  </AbsoluteFill>
);

/** B04: 2006 car wash study, sepia documentary look with a 300-dot grid. */
const CarwashScene: React.FC<SceneProps> = ({beatStart}) => {
  const frame = useCurrentFrame();
  const fCust = cueFrame('customers', beatStart);
  const dots = Math.floor(easeOutCubic(clampedProgress(frame, fCust, 40)) * 300);
  return (
    <AbsoluteFill>
      <Plate file="plates/carwash_sepia.jpg" zoomTo={1.14} panX={-30} panY={-40} filter="contrast(1.05)" />
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(42,33,23,0) 40%, rgba(42,33,23,0.75) 100%)'}} />
      <SafeStage style={{justifyContent: 'space-between', paddingTop: 10, paddingRight: 70}}>
        <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 14}}>
          <CitationTag text="Nunes & Drèze, 2006 · car wash study" />
          <Headline at={4} size={150} color={BRAND.cream}>
            2006
          </Headline>
        </div>
        {frame >= fCust && (
          <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 16}}>
            <div style={{...contrastBoxStyle('14px 20px'), display: 'grid', gridTemplateColumns: 'repeat(20, 22px)', gap: 7}}>
              {Array.from({length: 300}, (_, i) => (
                <div
                  key={i}
                  style={{width: 22, height: 22, borderRadius: '50%', backgroundColor: i < dots ? BRAND.amberLight : 'rgba(216,197,165,0.18)'}}
                />
              ))}
            </div>
            <Tag at={fCust + 6}>300 CUSTOMERS</Tag>
          </div>
        )}
      </SafeStage>
    </AbsoluteFill>
  );
};

const CardRow: React.FC<{at: number; label: string; sub: string; accent?: string; children: React.ReactNode}> = ({
  at,
  label,
  sub,
  accent = BRAND.stampRed,
  children,
}) => {
  const frame = useCurrentFrame();
  if (frame < at) return <div style={{width: 440, height: 340}} />;
  const s = easeOutBack(clampedProgress(frame, at, 10), 1.4);
  return (
    <div
      style={{
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center',
        gap: 6,
        transform: `translateX(${((1 - s) * -600).toFixed(1)}px)`,
      }}
    >
      <div style={{display: 'flex', gap: 14, alignItems: 'baseline'}}>
        <span style={{fontFamily: FONTS.display, fontWeight: 800, fontSize: 64, color: accent}}>{label}</span>
        <span style={{fontFamily: FONTS.ui, fontWeight: 800, fontSize: 30, color: BRAND.dark}}>{sub}</span>
      </div>
      {children}
    </div>
  );
};

/** B05: two cards, same 8 washes; card B starts with 2 free stamps. */
const TwoCardsScene: React.FC<SceneProps> = ({beatStart}) => {
  const fA = cueFrame('cardA', beatStart);
  const fB = cueFrame('cardB', beatStart);
  const f2 = cueFrame('twoStamps', beatStart);
  const f8 = cueFrame('same8', beatStart);
  return (
    <PaperGridBackdrop>
      <SafeStage style={{gap: 40, paddingRight: 20}}>
        <Headline at={0} size={84} color={BRAND.stampRed} rotate={-1}>
          2 LOYALTY CARDS
        </Headline>
        <div style={{display: 'flex', gap: 24, alignItems: 'flex-start'}}>
          <CardRow at={fA} label="A" sub="8 slots · 0 stamps">
            <PaperCard width={440} hideFrom={8} />
          </CardRow>
          <CardRow at={fB} label="B" sub="10 slots · 2 libre" accent={BRAND.teal}>
            <PaperCard width={440} stampAt={[f2, f2 + 5]} />
          </CardRow>
        </div>
        <Tag at={f8} bg={BRAND.dark} color={BRAND.amber} size={52}>
          PAREHO: 8 HUGAS PA
        </Tag>
      </SafeStage>
    </PaperGridBackdrop>
  );
};

/** B06: 19% vs 34%. */
const BarScene: React.FC<SceneProps> = ({beatStart}) => {
  const f19 = cueFrame('pct19', beatStart);
  const fDoble = cueFrame('doble', beatStart);
  return (
    <PaperGridBackdrop tint={BRAND.creamPaper}>
      <SafeStage style={{gap: 30, paddingRight: 60}}>
        <Tag at={0} bg={BRAND.dark} color={BRAND.cream}>
          ILAN ANG NAKATAPOS?
        </Tag>
        <div style={{transform: 'scale(1.6)', margin: '230px 0 150px'}}>
          <BarCompare leftLabel="Card A" leftPct={19} rightLabel="Card B (2 libre)" rightPct={34} startFrame={f19} durationFrames={70} />
        </div>
        <Headline at={fDoble} size={120} color={BRAND.stampRed} rotate={-4}>
          HALOS DOBLE!
        </Headline>
      </SafeStage>
    </PaperGridBackdrop>
  );
};

/** B07: endowed progress. */
const EndowedScene: React.FC<SceneProps> = ({beatStart}) => {
  const frame = useCurrentFrame();
  const fEnd = cueFrame('endowed', beatStart);
  const fTap = cueFrame('tapusin', beatStart);
  const fill = 0.2 + 0.7 * easeInOutCubic(clampedProgress(frame, fTap, 50));
  return (
    <AbsoluteFill style={{backgroundColor: BRAND.tealDark}}>
      <Drift file="cutouts/fx/cloud_01.png" y={330} width={360} speed={0.6} startX={-120} opacity={0.35} />
      <Drift file="cutouts/fx/cloud_03.png" y={760} width={240} speed={-0.5} startX={820} opacity={0.35} />
      <SafeStage style={{gap: 34, paddingRight: 60}}>
        <Headline at={0} size={96} color={BRAND.cream}>
          PAG FEEL MO
          <br />
          NAGSIMULA KA NA...
        </Headline>
        <div
          style={{
            width: 820,
            height: 90,
            borderRadius: 999,
            backgroundColor: 'rgba(0,0,0,0.35)',
            border: `5px solid ${BRAND.cream}`,
            overflow: 'hidden',
          }}
        >
          <div style={{width: `${(fill * 100).toFixed(1)}%`, height: '100%', backgroundColor: BRAND.amber}} />
        </div>
        {frame >= fEnd && (
          <SlamIn startFrame={fEnd} variant="keyword" color={BRAND.cream}>
            <MarkerSweep startFrame={fEnd + 3} durationFrames={10} barColor={BRAND.amber} textColor={BRAND.dark}>
              ENDOWED PROGRESS
            </MarkerSweep>
          </SlamIn>
        )}
      </SafeStage>
    </AbsoluteFill>
  );
};

/** Coffee street set: golden plate, the cart, clouds and steam. `behindCart` draws under the cart. */
const StreetSet: React.FC<{
  cartAt?: number;
  children?: React.ReactNode;
  behindCart?: React.ReactNode;
  dim?: number;
  cart?: {x: number; y: number; w: number};
}> = ({cartAt = 0, children, behindCart, dim = 0, cart = {x: 200, y: 560, w: 720}}) => (
  <AbsoluteFill>
    <Plate file="plates/street_golden.jpg" zoomTo={1.06} panY={-10} dim={dim} />
    <Drift file="cutouts/fx/cloud_02.png" y={300} width={300} speed={0.35} startX={-80} opacity={0.85} />
    <Drift file="cutouts/fx/cloud_04.png" y={420} width={170} speed={0.25} startX={640} opacity={0.85} />
    {behindCart}
    <Cutout file="cutouts/coffee_cart.png" at={cartAt} width={cart.w} x={cart.x} y={cart.y} from="right" float={0} />
    <Drift file="cutouts/fx/steam_02.png" y={cart.y + 140} width={60} speed={0} startX={cart.x + 420} opacity={0.75} />
    {children}
  </AbsoluteFill>
);

/** B08: we move to the street corner. */
const StreetRevealScene: React.FC<SceneProps> = () => (
  <StreetSet cartAt={6} cart={{x: 150, y: 640, w: 800}}>
    <SafeStage style={{justifyContent: 'flex-start', paddingTop: 30, gap: 16}}>
      <Headline at={4} size={110} color={BRAND.cream}>
        SA KANTO
      </Headline>
      <Tag at={14} bg={BRAND.tealLight}>
        TASA NI JOY · COFFEE CART
      </Tag>
    </SafeStage>
  </StreetSet>
);

/** Skit layout: Ate Joy behind her cart on the right, Bea on the left, facing each other. */
const SKIT_CART = {x: 400, y: 760, w: 680};
const SkitStage: React.FC<{
  beatStart: number;
  lines: LineTiming[];
  beaMoods?: {from: number; mood: Mood}[];
  joyMoods?: {from: number; mood: Mood}[];
  children?: React.ReactNode;
}> = ({beatStart, lines, beaMoods, joyMoods, children}) => (
  <StreetSet
    dim={0.1}
    cart={SKIT_CART}
    behindCart={<Actor who="joy" lines={lines} beatStart={beatStart} x={560} bottom={1360} height={900} moods={joyMoods} enterAt={4} />}
  >
    <Actor who="bea" lines={lines} beatStart={beatStart} x={70} bottom={1640} height={1080} moods={beaMoods} />
    {children}
  </StreetSet>
);

/** A paper card that pops in, soggy, with Bea's 9 stamps on it. */
const PopCard: React.FC<{at: number; x: number; y: number; width: number; rotate?: number; soggy?: boolean}> = ({
  at,
  x,
  y,
  width,
  rotate = -8,
  soggy = false,
}) => {
  const frame = useCurrentFrame();
  if (frame < at) return null;
  const sc = easeOutBack(clampedProgress(frame, at, 9), 1.5);
  return (
    <div style={{position: 'absolute', left: x, top: y, transform: `scale(${sc.toFixed(3)}) rotate(${rotate}deg)`}}>
      <PaperCard width={width} stamped={9} soggy={soggy} />
    </div>
  );
};

/** B09: the laundry skit. */
const ShopSkitScene: React.FC<SceneProps> = ({beatStart, lines, durationFrames}) => {
  const frame = useCurrentFrame();
  const fWash = cueFrame('nilabhan', beatStart) - 6;
  const fWashEnd = Math.min(durationFrames, fWash + 60);
  const fZero = cueFrame('zero', beatStart);
  return (
    <AbsoluteFill>
      <SkitStage
        beatStart={beatStart}
        lines={lines}
        beaMoods={[
          {from: 0, mood: 'happy'},
          {from: CUES.bulsa - 0.2, mood: 'normal'},
          {from: CUES.washEnd, mood: 'sad'},
        ]}
        joyMoods={[
          {from: 0, mood: 'normal'},
          {from: CUES.washEnd, mood: 'happy'},
          {from: CUES.zero + 0.6, mood: 'normal'},
        ]}
      >
        <PopCard at={4} x={90} y={SAFE.top + 90} width={330} rotate={-6} soggy={frame >= fWashEnd} />
        <div style={{position: 'absolute', top: SAFE.top + 10, left: 90}}>
          <Tag at={0}>9/10 NA SI BEA</Tag>
        </div>
        {frame >= fZero && (
          <div style={{position: 'absolute', top: SAFE.top + 330, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
            <StampIn startFrame={fZero} color={BRAND.stampRed} borderColor={BRAND.stampRed}>
              BALIK SA ZERO
            </StampIn>
          </div>
        )}
      </SkitStage>
      <ClipInsert file="clips/wash.mp4" from={fWash} to={fWashEnd} label="NILABHAN NI MAMA" />
    </AbsoluteFill>
  );
};

/** B10: paper problems. */
const PaperProblemsScene: React.FC<SceneProps> = ({beatStart}) => {
  const frame = useCurrentFrame();
  const words: {cue: CueName; text: string; bg: string}[] = [
    {cue: 'nawawala', text: 'NAWAWALA', bg: BRAND.stampRed},
    {cue: 'nababasa', text: 'NABABASA', bg: BRAND.teal},
    {cue: 'napepeke', text: 'NAPEPEKE', bg: BRAND.stampRed},
  ];
  const shake = Math.sin(frame * 1.3) * 3;
  return (
    <PaperGridBackdrop tint={BRAND.creamPaper}>
      <SafeStage style={{gap: 26, paddingRight: 60}}>
        <div style={{transform: `rotate(${(-6 + shake).toFixed(2)}deg)`}}>
          <PaperCard width={760} soggy stamped={9} />
        </div>
        <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 14}}>
          {words.map((w) => (
            <Tag key={w.text} at={cueFrame(w.cue, beatStart)} bg={w.bg} color={BRAND.cream} size={56}>
              {w.text}
            </Tag>
          ))}
        </div>
      </SafeStage>
    </PaperGridBackdrop>
  );
};

const PHONE_W = 430;
const phoneScreenW = (w: number) => w - Math.round(w * 0.04) * 2;

/** Split layout: the real app on the left, the animated explainer on the right. */
const SPLIT = {w: 400, x: 62, y: 380};

const TopTag: React.FC<{children: React.ReactNode; at?: number; bg?: string}> = ({children, at = 0, bg}) => (
  <div style={{position: 'absolute', top: SAFE.top - 10, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
    <Tag at={at} bg={bg}>
      {children}
    </Tag>
  </div>
);

/** Small honesty chip under the phone. */
const UnderPhone: React.FC<{children: React.ReactNode}> = ({children}) => (
  <div style={{position: 'absolute', top: 1262, left: SPLIT.x, width: SPLIT.w, display: 'flex', justifyContent: 'center'}}>
    <Tag at={6} bg={BRAND.cream} size={24}>
      {children}
    </Tag>
  </div>
);

/** B11: the real stamp card on the phone (join, welcome stamp), explained by the stamp table. */
const AppScreensScene: React.FC<SceneProps> = ({beatStart}) => {
  const frame = useCurrentFrame();
  const fWelcome = cueFrame('welcome', beatStart);
  const fTrick = cueFrame('trick', beatStart);
  const sw = phoneScreenW(SPLIT.w);
  const screen = frame < fWelcome + 18 ? 'ui/kj_guest_join.png' : 'ui/kj_member_3of10.png';
  return (
    <AbsoluteFill style={{background: `linear-gradient(170deg, ${BRAND.tealDark} 0%, ${BRAND.dark} 100%)`}}>
      <Drift file="cutouts/fx/sparkle_03.png" y={330} width={80} speed={0.3} startX={40} />
      <TopTag>NASA PHONE NA NG SUKI</TopTag>
      <IPhone screen={screen} width={SPLIT.w} x={SPLIT.x} y={SPLIT.y}>
        <Tap at={fWelcome} fx={0.5} fy={0.793} w={sw} />
      </IPhone>
      <UnderPhone>REAL APP · DEMO SHOP</UnderPhone>
      <StampTable
        at={6}
        steps={[
          {at: 0, count: 0},
          {at: fWelcome, count: 1, rule: 0},
          {at: fWelcome + 30, count: 3, rule: 1},
        ]}
        glowFirstFrom={fTrick}
        note={{at: fTrick, text: 'HINDI NA SA ZERO!'}}
      />
    </AbsoluteFill>
  );
};

/** B12: the real card at 9 of 10 and the push the customer gets, explained by the stamp table. */
const PushScene: React.FC<SceneProps> = ({beatStart}) => {
  const frame = useCurrentFrame();
  const fPush = cueFrame('push', beatStart);
  const fIsa = cueFrame('isa', beatStart);
  const sw = phoneScreenW(SPLIT.w);
  return (
    <AbsoluteFill style={{background: `linear-gradient(170deg, ${BRAND.surface} 0%, ${BRAND.dark} 100%)`}}>
      {frame < fIsa ? (
        <TopTag bg={BRAND.tealLight}>BAWAT ORDER, MAY STAMP</TopTag>
      ) : (
        <div style={{position: 'absolute', top: SAFE.top - 16, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
          <Headline at={fIsa} size={96} color={BRAND.amber} rotate={-3}>
            ISA NA LANG!
          </Headline>
        </div>
      )}
      <IPhone screen="ui/kj_member_9of10.png" width={SPLIT.w} x={SPLIT.x} y={SPLIT.y}>
        <Notice at={fPush} w={sw} title="Order #058 is done" body="+1 stamp, 9 of 10" />
      </IPhone>
      <UnderPhone>REAL APP · DEMO SHOP</UnderPhone>
      <StampTable
        steps={[
          {at: 0, count: 8, rule: 1},
          {at: fPush, count: 9, rule: 1},
          {at: fIsa, count: 9, rule: 2},
        ]}
        giftPulseFrom={fIsa}
      />
    </AbsoluteFill>
  );
};

/** B13: payoff, 10/10, the real reward screen and the free latte. */
const CONFETTI = ['confetti_01', 'confetti_02', 'confetti_03', 'confetti_04', 'confetti_05', 'confetti_06'];
const PayoffScene: React.FC<SceneProps> = ({beatStart, lines, durationFrames}) => {
  const frame = useCurrentFrame();
  const fTen = cueFrame('ten', beatStart);
  const fHand = cueFrame('handoff', beatStart);
  const fHandEnd = Math.min(durationFrames, cueFrame('handoffEnd', beatStart));
  return (
    <AbsoluteFill>
      <SkitStage beatStart={beatStart} lines={lines} beaMoods={[{from: 0, mood: 'happy'}]} joyMoods={[{from: 0, mood: 'happy'}]}>
        {CONFETTI.map((c, i) => (
          <Cutout
            key={c}
            file={`cutouts/fx/${c}.png`}
            at={fTen + i * 2}
            width={90 + (i % 3) * 20}
            x={80 + i * 140}
            y={450 + (i % 2) * 110}
            from="drop"
            rotate={i * 23}
          />
        ))}
        <div style={{position: 'absolute', top: SAFE.top, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
          <Headline at={fTen} size={140} color={BRAND.amber}>
            10/10!
          </Headline>
        </div>
        {frame >= fTen + 10 && frame < fHand && (
          <IPhone screen="ui/kj_reward_ready.png" width={300} x={700} y={460} tilt={6} enterAt={fTen + 10} />
        )}
      </SkitStage>
      <ClipInsert file="clips/handoff.mp4" from={fHand} to={fHandEnd} label="LIBRENG ICED LATTE" />
    </AbsoluteFill>
  );
};

/** B14: the real owner dashboard: who is almost there and who went quiet, sorted on the right. */
const OwnerScene: React.FC<SceneProps> = ({beatStart}) => {
  const frame = useCurrentFrame();
  const fAlmost = cueFrame('almost', beatStart);
  const fQuiet = cueFrame('quiet', beatStart);
  const quiet = frame >= fQuiet;
  return (
    <AbsoluteFill style={{background: `linear-gradient(170deg, ${BRAND.tealDark} 0%, ${BRAND.dark} 100%)`}}>
      <TopTag bg={BRAND.tealLight}>IKAW, ANG MAY-ARI</TopTag>
      <IPhone screen={quiet ? 'ui/kj_owner_quiet.png' : 'ui/kj_owner_almost.png'} width={SPLIT.w} x={SPLIT.x} y={SPLIT.y} statusBg="#FFFFFF" />
      <UnderPhone>REAL APP · OWNER VIEW (DEMO)</UnderPhone>
      <BucketPanel fAlmost={fAlmost} fQuiet={fQuiet} />
    </AbsoluteFill>
  );
};

/** B15: call to action with the real shop on an iPhone. */
const CTAScene: React.FC<SceneProps> = ({beatStart}) => {
  const fComment = cueFrame('comment', beatStart);
  return (
    <AbsoluteFill style={{backgroundColor: BRAND.dark}}>
      <Drift file="cutouts/fx/sparkle_01.png" y={560} width={100} speed={0.3} startX={60} />
      <Drift file="cutouts/fx/sparkle_02.png" y={760} width={110} speed={-0.2} startX={880} />
      <div style={{position: 'absolute', top: SAFE.top - 10, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
        <Headline at={0} size={88} color={BRAND.cream}>
          GUSTO MO NITO
          <br />
          SA TINDAHAN MO?
        </Headline>
      </div>
      <IPhone screen="ui/kj_member_3of10.png" width={360} x={360} y={480} tilt={-4} enterAt={2} />
      <div style={{position: 'absolute', top: 820, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
        <div style={{transform: 'scale(1.1)'}}>
          <CommentCTA startFrame={Math.max(0, fComment - 4)} />
        </div>
      </div>
    </AbsoluteFill>
  );
};

/* ------------------------------------------------------------- composition */

const renderBeat = (beat: BeatTiming, durationFrames: number, lines: LineTiming[]) => {
  const p: SceneProps = {beatStart: beat.start, durationFrames, lines};
  switch (beat.scene) {
    case 'hook':
      return <HookScene {...p} />;
    case 'psychology':
      return <PsychologyScene {...p} />;
    case 'teaser':
      return <TeaserScene {...p} />;
    case 'carwash_study':
      return <CarwashScene {...p} />;
    case 'two_cards':
      return <TwoCardsScene {...p} />;
    case 'bar_compare':
      return <BarScene {...p} />;
    case 'endowed_progress':
      return <EndowedScene {...p} />;
    case 'street_reveal':
      return <StreetRevealScene {...p} />;
    case 'shop_skit':
      return <ShopSkitScene {...p} />;
    case 'paper_problems':
      return <PaperProblemsScene {...p} />;
    case 'app_screens':
      return <AppScreensScene {...p} />;
    case 'push_notice':
      return <PushScene {...p} />;
    case 'skit_payoff':
      return <PayoffScene {...p} />;
    case 'owner_dashboard':
      return <OwnerScene {...p} />;
    case 'cta':
      return <CTAScene {...p} />;
    case 'loop_end':
      return <HookScene {...p} loopEnd />;
    default:
      return (
        <PaperGridBackdrop>
          <SafeStage>
            <SlamIn>{beat.scene.toUpperCase()}</SlamIn>
          </SafeStage>
        </PaperGridBackdrop>
      );
  }
};

export const calculateStampStoryMetadata = async ({props}: {props: StampStoryProps}) => {
  const fps = props.timings?.fps || VIDEO.fps;
  const beats = props.timings?.beats ?? [];
  const totalSec = beats.length > 0 ? Math.max(...beats.map((b) => b.end)) : 0;
  const computed = totalSec > 0 ? Math.round(totalSec * fps) : VIDEO.fallbackDurationFrames;
  const durationInFrames = Math.min(VIDEO.maxDurationFrames, Math.max(1, computed));
  return {fps, durationInFrames, width: VIDEO.width, height: VIDEO.height};
};

export const StampStory: React.FC<StampStoryProps> = ({showSafeZone, profile, timings}) => {
  const {fps} = useVideoConfig();
  return (
    <AbsoluteFill style={{backgroundColor: BRAND.dark}}>
      {timings.beats.map((beat) => {
        const from = Math.round(beat.start * fps);
        const durationInFrames = Math.max(1, Math.round(beat.end * fps) - from);
        return (
          <Sequence key={beat.id} from={from} durationInFrames={durationInFrames} name={`${beat.id} ${beat.scene}`}>
            <TransitionEnvelope type={beat.transitionIn} beatStartFrame={0}>
              {renderBeat(beat, durationInFrames, timings.lines)}
            </TransitionEnvelope>
          </Sequence>
        );
      })}
      <CaptionTrack lines={timings.lines} />
      <SfxTrack timings={timings} />
      <SafeZoneOverlay showSafeZone={showSafeZone} profile={profile} />
    </AbsoluteFill>
  );
};
