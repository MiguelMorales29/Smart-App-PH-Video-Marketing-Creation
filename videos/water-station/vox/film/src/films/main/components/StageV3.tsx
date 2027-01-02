// Shared V3 stage, fonts, warm paper walls (NO dots/halftone, NO mint), grounded surfaces,
// torn yellow strips (Archivo Expanded Black), Tablet3D, TapRing, and vertical 1080x1920 transitions.
import React, { useEffect, useState } from 'react';
import { AbsoluteFill, continueRender, delayRender, staticFile, useCurrentFrame } from 'remotion';
import { at, ease, mix } from '../../../kit/motion';

export const V3_FONT_COND = "'Archivo V3', 'Inter Variable', sans-serif";
export const V3_FONT_EXP = "'Archivo Expanded', 'Inter Variable', sans-serif";

/** Loads Archivo Expanded Black and Condensed Black from public/v3/fonts so frame 0 uses exact faces. */
export const V3Fonts: React.FC = () => {
  const [handle] = useState(() => delayRender('Loading V3 Archivo fonts'));
  useEffect(() => {
    const condUrl = staticFile('v3/fonts/Archivo-CondBlack.ttf');
    const expUrl = staticFile('v3/fonts/Archivo-ExpandedBlack.ttf');
    const styleId = 'v3-archivo-font-faces';
    if (!document.getElementById(styleId)) {
      const el = document.createElement('style');
      el.id = styleId;
      el.textContent = `
        @font-face {
          font-family: 'Archivo V3';
          src: url('${condUrl}') format('truetype');
          font-weight: 900;
          font-style: normal;
          font-display: block;
        }
        @font-face {
          font-family: 'Archivo Expanded';
          src: url('${expUrl}') format('truetype');
          font-weight: 900;
          font-style: normal;
          font-display: block;
        }
      `;
      document.head.appendChild(el);
    }
    Promise.all([
      document.fonts.load("900 56px 'Archivo V3'"),
      document.fonts.load("900 56px 'Archivo Expanded'"),
    ])
      .catch(() => undefined)
      .finally(() => continueRender(handle));
  }, [handle]);
  return null;
};

// ── Warm paper/plaster walls (NO dots/circles, NO mint!) ──────────────────────
export type WallTone =
  | 'blue'
  | 'red'
  | 'cream'
  | 'kraft'
  | 'navy'
  | 'sky'
  | 'slate'
  | 'amber'
  | 'terracotta';

const WALL_STYLES: Record<WallTone, { bg: string; glow: string; grainOpacity: number }> = {
  blue: {
    bg: 'linear-gradient(168deg, #1F57C4 0%, #16409B 55%, #0E2B6E 100%)',
    glow: 'radial-gradient(ellipse at 50% 28%, rgba(125,196,255,0.28) 0%, transparent 58%)',
    grainOpacity: 0.085,
  },
  red: {
    bg: 'linear-gradient(165deg, #D94E2A 0%, #B8381A 55%, #82220D 100%)',
    glow: 'radial-gradient(ellipse at 32% 24%, rgba(255,204,130,0.26) 0%, transparent 58%)',
    grainOpacity: 0.09,
  },
  cream: {
    bg: 'linear-gradient(170deg, #FBF3E2 0%, #F0E1C6 58%, #DFC8A2 100%)',
    glow: 'radial-gradient(ellipse at 55% 22%, rgba(255,255,255,0.52) 0%, transparent 60%)',
    grainOpacity: 0.075,
  },
  kraft: {
    bg: 'linear-gradient(168deg, #CFA46F 0%, #B4844D 56%, #8C6033 100%)',
    glow: 'radial-gradient(ellipse at 40% 22%, rgba(255,232,188,0.28) 0%, transparent 58%)',
    grainOpacity: 0.1,
  },
  navy: {
    bg: 'linear-gradient(168deg, #1A2F5E 0%, #102044 55%, #09132A 100%)',
    glow: 'radial-gradient(ellipse at 52% 28%, rgba(92,162,255,0.24) 0%, transparent 58%)',
    grainOpacity: 0.07,
  },
  sky: {
    bg: 'linear-gradient(180deg, #62B7F0 0%, #99D5FA 52%, #CDEBFD 100%)',
    glow: 'radial-gradient(ellipse at 74% 16%, rgba(255,248,214,0.68) 0%, transparent 45%)',
    grainOpacity: 0.055,
  },
  slate: {
    bg: 'linear-gradient(168deg, #283A56 0%, #1A273D 55%, #101928 100%)',
    glow: 'radial-gradient(ellipse at 50% 30%, rgba(120,170,235,0.2) 0%, transparent 58%)',
    grainOpacity: 0.07,
  },
  amber: {
    bg: 'linear-gradient(168deg, #E89D2C 0%, #C87816 58%, #9A550B 100%)',
    glow: 'radial-gradient(ellipse at 35% 22%, rgba(255,240,180,0.34) 0%, transparent 56%)',
    grainOpacity: 0.085,
  },
  terracotta: {
    bg: 'linear-gradient(168deg, #C75D3A 0%, #A24124 58%, #732A14 100%)',
    glow: 'radial-gradient(ellipse at 65% 26%, rgba(255,212,158,0.24) 0%, transparent 56%)',
    grainOpacity: 0.09,
  },
};

// Tiny pre-baked 128x128 soft paper-fiber grain tile (zero dots; replaces slow SVG feTurbulence).
const PAPER_GRAIN_TILE = "url('data:image/jpeg;base64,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')";

export const WarmWall: React.FC<{
  tone: WallTone;
  children?: React.ReactNode;
}> = ({ tone, children }) => {
  const s = WALL_STYLES[tone];
  return (
    <div
      style={{
        position: 'absolute',
        left: -200,
        top: -200,
        width: 1480,
        height: 2320,
        background: s.bg,
        overflow: 'hidden',
      }}
    >
      <div style={{ position: 'absolute', inset: 0, background: s.glow }} />
      {/* Subtle architectural light bands (no circles/dots) */}
      <div
        style={{
          position: 'absolute',
          inset: 0,
          background:
            'linear-gradient(118deg, rgba(255,255,255,0.06) 0%, transparent 32%, transparent 64%, rgba(0,0,0,0.12) 100%)',
        }}
      />
      {/* Fast tiled paper fiber grain (soft, zero dots) */}
      <div
        style={{
          position: 'absolute',
          inset: 0,
          backgroundImage: PAPER_GRAIN_TILE,
          backgroundSize: '256px 256px',
          opacity: s.grainOpacity * 1.6,
          mixBlendMode: 'overlay',
          pointerEvents: 'none',
        }}
      />
      <div
        style={{
          position: 'absolute',
          inset: 0,
          background: 'radial-gradient(ellipse at 50% 45%, transparent 52%, rgba(0,0,0,0.22) 100%)',
          pointerEvents: 'none',
        }}
      />
      {children}
    </div>
  );
};

// ── Grounded bottom surfaces (oversized so camera moves never reveal empty edges) ──
export type SurfaceKind =
  | 'wood-counter'
  | 'kitchen-table'
  | 'asphalt'
  | 'tile-counter'
  | 'navy-plinth'
  | 'desk';

export const SurfaceGround: React.FC<{
  kind: SurfaceKind;
  top?: number;
  scrollX?: number;
  zIndex?: number;
}> = ({ kind, top = 1435, scrollX = 0, zIndex = 20 }) => {
  const base: React.CSSProperties = {
    position: 'absolute',
    left: -180,
    right: -180,
    top,
    height: 760,
    zIndex,
    pointerEvents: 'none',
  };

  if (kind === 'asphalt') {
    const dashOffset = ((scrollX % 220) + 220) % 220;
    return (
      <div style={{ ...base, background: 'linear-gradient(180deg, #3D434F 0%, #2B303A 35%, #1E222A 100%)', boxShadow: '0 -12px 26px rgba(0,0,0,0.28)' }}>
        {/* Sidewalk curb */}
        <div style={{ height: 34, background: 'linear-gradient(180deg, #DFD7C8 0%, #B8AE9B 100%)', borderBottom: '6px solid #7E7565' }} />
        {/* Moving yellow road dashes */}
        <div style={{ position: 'absolute', top: 158, left: -240, right: -240, display: 'flex', gap: 100, transform: `translateX(${dashOffset}px)` }}>
          {Array.from({ length: 14 }).map((_, i) => (
            <div key={i} style={{ width: 120, height: 18, borderRadius: 4, background: '#F4C430', opacity: 0.92, flexShrink: 0 }} />
          ))}
        </div>
        {/* Subtle horizontal asphalt wear streaks */}
        <div style={{ position: 'absolute', inset: '40px 0 0 0', background: 'repeating-linear-gradient(0deg, rgba(255,255,255,0.025) 0px, rgba(255,255,255,0.025) 3px, transparent 3px, transparent 16px)' }} />
      </div>
    );
  }

  if (kind === 'tile-counter') {
    return (
      <div style={{ ...base, background: 'linear-gradient(180deg, #F6F1E7 0%, #E7DFD0 34%, #CBBFA9 100%)', boxShadow: '0 -16px 34px rgba(0,0,0,0.28)' }}>
        <div style={{ height: 22, background: 'linear-gradient(180deg, #FFFFFF 0%, #D9CFC0 100%)', borderBottom: '4px solid #A89E8E' }} />
        <div
          style={{
            position: 'absolute',
            inset: '22px 0 0 0',
            backgroundImage:
              'linear-gradient(90deg, rgba(120,108,92,0.16) 2px, transparent 2px), linear-gradient(0deg, rgba(120,108,92,0.16) 2px, transparent 2px)',
            backgroundSize: '120px 105px',
          }}
        />
      </div>
    );
  }

  if (kind === 'navy-plinth') {
    return (
      <div style={{ ...base, background: 'linear-gradient(180deg, #1E325B 0%, #101E3A 28%, #070E1F 100%)', boxShadow: '0 -18px 40px rgba(0,0,0,0.42)' }}>
        <div style={{ height: 10, background: 'linear-gradient(90deg, #0E4DA8 0%, #58B8FF 50%, #0E4DA8 100%)', opacity: 0.8 }} />
        <div style={{ position: 'absolute', inset: '10px 0 0 0', background: 'linear-gradient(180deg, rgba(255,255,255,0.06) 0%, transparent 18%)' }} />
      </div>
    );
  }

  if (kind === 'kitchen-table') {
    return (
      <div style={{ ...base, background: 'linear-gradient(180deg, #D9AE7E 0%, #B88754 18%, #8F6034 62%, #6D4420 100%)', boxShadow: '0 -16px 36px rgba(0,0,0,0.34)' }}>
        {/* Table lip highlight */}
        <div style={{ height: 22, background: 'linear-gradient(180deg, #F0CEA0 0%, #C6935E 100%)', borderBottom: '4px solid #6E4722' }} />
        {/* Wood grain planks */}
        <div
          style={{
            position: 'absolute',
            inset: '22px 0 0 0',
            background:
              'repeating-linear-gradient(0deg, rgba(70,38,14,0.14) 0px, rgba(70,38,14,0.14) 3px, transparent 3px, transparent 36px), repeating-linear-gradient(90deg, rgba(255,236,204,0.08) 0px, rgba(255,236,204,0.08) 2px, transparent 2px, transparent 190px)',
          }}
        />
      </div>
    );
  }

  if (kind === 'desk') {
    return (
      <div style={{ ...base, background: 'linear-gradient(180deg, #8F5E34 0%, #6E4523 28%, #4F2F16 100%)', boxShadow: '0 -16px 36px rgba(0,0,0,0.38)' }}>
        <div style={{ height: 18, background: 'linear-gradient(180deg, #BA8554 0%, #86572F 100%)', borderBottom: '3px solid #3E230E' }} />
        <div style={{ position: 'absolute', inset: '18px 0 0 0', background: 'repeating-linear-gradient(0deg, rgba(35,18,6,0.16) 0px, rgba(35,18,6,0.16) 4px, transparent 4px, transparent 48px)' }} />
      </div>
    );
  }

  // wood-counter (default)
  return (
    <div style={{ ...base, background: 'linear-gradient(180deg, #C9915A 0%, #A9723F 14%, #7E5027 56%, #5B381A 100%)', boxShadow: '0 -16px 34px rgba(0,0,0,0.32)' }}>
      <div style={{ height: 24, background: 'linear-gradient(180deg, #E8B884 0%, #BD8550 100%)', borderBottom: '4px solid #5F3A1A' }} />
      <div
        style={{
          position: 'absolute',
          inset: '24px 0 0 0',
          background:
            'repeating-linear-gradient(90deg, rgba(60,30,10,0.15) 0px, rgba(60,30,10,0.15) 3px, transparent 3px, transparent 140px), repeating-linear-gradient(0deg, rgba(255,228,192,0.07) 0px, rgba(255,228,192,0.07) 2px, transparent 2px, transparent 42px)',
        }}
      />
    </div>
  );
};

// ── Torn Yellow Strip (Archivo Expanded Black, <= 4 words) ────────────────────
const TORN_STRIP_POLY =
  'polygon(1% 8%, 7% 2%, 14% 7%, 22% 1%, 31% 6%, 40% 2%, 50% 6%, 59% 1%, 69% 7%, 78% 2%, 87% 6%, 94% 1%, 99% 9%, 98% 36%, 100% 68%, 98% 94%, 91% 99%, 81% 94%, 72% 99%, 62% 95%, 52% 100%, 41% 94%, 31% 99%, 21% 94%, 11% 99%, 3% 93%, 1% 62%, 0% 34%)';

export const YellowStrip: React.FC<{
  text: string;
  fontSize?: number;
  rotate?: number;
  delay?: number;
  style?: React.CSSProperties;
}> = ({ text, fontSize = 40, rotate = -2.2, delay = 0, style }) => {
  const frame = useCurrentFrame();
  const p = at(frame, delay, 10, ease.back);
  const { transform: extraT, ...rest } = style ?? {};
  return (
    <div
      style={{
        position: 'absolute',
        zIndex: 68,
        filter: 'drop-shadow(0 10px 20px rgba(0,0,0,0.34))',
        opacity: Math.min(1, p * 1.4),
        transform: `${extraT ?? ''} rotate(${rotate}deg) translateY(${mix(p, -26, 0)}px) scale(${mix(p, 0.88, 1)})`,
        transformOrigin: 'center center',
        pointerEvents: 'none',
        ...rest,
      }}
    >
      {/* Crisp white torn paper backing */}
      <div style={{ background: '#FFFFFF', padding: '7px 9px', clipPath: TORN_STRIP_POLY }}>
        <div
          style={{
            background: '#FFD60A',
            padding: '13px 26px',
            clipPath: TORN_STRIP_POLY,
            fontFamily: V3_FONT_EXP,
            fontWeight: 900,
            fontSize,
            lineHeight: 1.05,
            letterSpacing: '-0.02em',
            color: '#0B1324',
            whiteSpace: 'nowrap',
            textAlign: 'center',
          }}
        >
          {text}
        </div>
      </div>
    </div>
  );
};

// ── Glossy 3D Tablet Frame (aspect 1200 / 1718 = 0.6985) ──────────────────────
export const Tablet3D: React.FC<{
  width: number;
  tiltX?: number;
  tiltY?: number;
  tiltZ?: number;
  style?: React.CSSProperties;
  children: React.ReactNode;
}> = ({ width, tiltX = 0, tiltY = 0, tiltZ = 0, style, children }) => {
  const height = Math.round(width * (1718 / 1200));
  const bezel = Math.max(12, Math.round(width * 0.032));
  const outerR = Math.round(width * 0.052);
  const innerR = outerR - bezel + 4;
  const edgeX = tiltY < 0 ? 10 : tiltY > 0 ? -10 : 6;
  const { transform: extraT, ...rest } = style ?? {};
  return (
    <div
      style={{
        position: 'absolute',
        width,
        height,
        transformStyle: 'preserve-3d',
        ...rest,
        transform: `${extraT ? `${extraT} ` : ''}perspective(1500px) rotateX(${tiltX}deg) rotateY(${tiltY}deg) rotateZ(${tiltZ}deg)`,
      }}
    >
      <div
        style={{
          position: 'absolute',
          inset: 0,
          borderRadius: outerR,
          background: 'linear-gradient(145deg, #5F687B 0%, #242A37 55%, #0D1018 100%)',
          transform: `translate(${edgeX}px, 10px)`,
          boxShadow: '0 30px 60px rgba(0,0,0,0.48), 0 12px 20px rgba(0,0,0,0.34)',
        }}
      />
      <div
        style={{
          position: 'relative',
          width: '100%',
          height: '100%',
          borderRadius: outerR,
          backgroundColor: '#1B212E',
          padding: bezel,
          boxSizing: 'border-box',
          border: '2px solid rgba(255,255,255,0.28)',
          overflow: 'hidden',
        }}
      >
        <div
          style={{
            position: 'relative',
            width: '100%',
            height: '100%',
            borderRadius: innerR,
            backgroundColor: '#FFFFFF',
            overflow: 'hidden',
          }}
        >
          {children}
          <div
            style={{
              position: 'absolute',
              inset: 0,
              background: 'linear-gradient(118deg, rgba(255,255,255,0.18) 0%, rgba(255,255,255,0.02) 34%, transparent 56%)',
              pointerEvents: 'none',
            }}
          />
        </div>
      </div>
    </div>
  );
};

// ── Expanding tap ring synced to TapArm ───────────────────────────────────────
export const TapRing: React.FC<{
  x: number;
  y: number;
  start: number;
  dur?: number;
  color?: string;
  size?: number;
}> = ({ x, y, start, dur = 16, color = '#FFD60A', size = 128 }) => {
  const frame = useCurrentFrame();
  if (frame < start || frame > start + dur) return null;
  const p = at(frame, start, dur, ease.out);
  return (
    <div
      style={{
        position: 'absolute',
        left: x - size / 2,
        top: y - size / 2,
        width: size,
        height: size,
        borderRadius: '50%',
        border: `8px solid ${color}`,
        background: 'rgba(255,255,255,0.22)',
        transform: `scale(${mix(p, 0.25, 1.35)})`,
        opacity: 1 - p,
        pointerEvents: 'none',
        zIndex: 75,
      }}
    />
  );
};

// ── Vertical-aware (1080x1920) transition overlays — NO plain fades ───────────
/** Draws the official stall prop in two aligned layers (awning above, counter below) so Ate Joy's
 *  full torso & face frame cleanly inside the window without shrinking her below 560 px wide. */
export const StallFront: React.FC<{
  variant: 'water' | 'tindahan';
  width?: number;
  left?: number;
  awningTop?: number;
  counterTop?: number;
  zAwning?: number;
  zCounter?: number;
}> = ({
  variant,
  width = 1140,
  left = -30,
  awningTop = 270,
  counterTop = 1090,
  zAwning = 32,
  zCounter = 38,
}) => {
  const name =
    variant === 'water'
      ? 'stall-water-station-front-counter.png'
      : 'stall-tubig-tindahan-front-counter.png';
  const h = Math.round(width * (1305 / 1471));
  const src = staticFile(`v3/props/${name}`);
  return (
    <>
      {/* Awning slice (top 33%) */}
      <div
        style={{
          position: 'absolute',
          left,
          top: awningTop,
          width,
          height: Math.round(h * 0.34),
          overflow: 'hidden',
          zIndex: zAwning,
          pointerEvents: 'none',
        }}
      >
        <img
          src={src}
          alt=""
          style={{ width, height: h, display: 'block', maxWidth: 'none' }}
        />
      </div>
      {/* Counter slice (bottom 38%, starting at 62% of image height) */}
      <div
        style={{
          position: 'absolute',
          left,
          top: counterTop,
          width,
          height: Math.round(h * 0.38),
          overflow: 'hidden',
          zIndex: zCounter,
          pointerEvents: 'none',
        }}
      >
        <img
          src={src}
          alt=""
          style={{
            width,
            height: h,
            display: 'block',
            maxWidth: 'none',
            transform: `translateY(-${Math.round(h * 0.62)}px)`,
          }}
        />
      </div>
    </>
  );
};

export const PaperTearWipe: React.FC<{ start: number; dur?: number; color?: string }> = ({
  start,
  dur = 14,
  color = '#FFF8E8',
}) => {
  const frame = useCurrentFrame();
  if (frame < start || frame >= start + dur) return null;
  const p = at(frame, start, dur, ease.inOut);
  const x = mix(p, -1260, 1260);
  return (
    <AbsoluteFill style={{ pointerEvents: 'none', zIndex: 82, overflow: 'hidden' }}>
      <div
        style={{
          position: 'absolute',
          top: -80,
          bottom: -80,
          left: x,
          width: 460,
          background: color,
          transform: 'skewX(-10deg)',
          clipPath: TORN_STRIP_POLY,
          boxShadow: '0 0 40px rgba(0,0,0,0.35)',
        }}
      />
    </AbsoluteFill>
  );
};

export const ForegroundSweep: React.FC<{
  start: number;
  dur?: number;
  color?: string;
  dir?: 'left' | 'right';
}> = ({ start, dur = 12, color = '#0D265C', dir = 'left' }) => {
  const frame = useCurrentFrame();
  if (frame < start || frame >= start + dur) return null;
  const p = at(frame, start, dur, ease.inOut);
  const x = dir === 'left' ? mix(p, 1180, -1480) : mix(p, -1480, 1180);
  return (
    <AbsoluteFill style={{ pointerEvents: 'none', zIndex: 82, overflow: 'hidden' }}>
      <div
        style={{
          position: 'absolute',
          top: -100,
          bottom: -100,
          left: x,
          width: 920,
          background: color,
          transform: `skewX(${dir === 'left' ? '-12deg' : '12deg'})`,
          boxShadow: '0 0 60px rgba(0,0,0,0.45)',
          opacity: 0.96,
        }}
      />
    </AbsoluteFill>
  );
};
