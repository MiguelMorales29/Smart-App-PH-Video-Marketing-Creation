import React from 'react';
import { staticFile } from 'remotion';
import '@fontsource-variable/inter';
import '@fontsource-variable/caveat';

// ── Shared Palette & Fonts ───────────────────────────────────────────────────
export const C = {
  red: '#E8431E',
  redDot: '#C93112',
  navy: '#0D1E42',
  navyDot: '#081430',
  teal: '#097367',
  tealDot: '#06574E',
  kraft: '#C99A62',
  kraftDot: '#A87843',
  blue: '#1645E6',
  blueDot: '#0D2FB5',
  green: '#127D3B',
  greenDot: '#0B5E2A',
  purple: '#5B25C9',
  purpleDot: '#4216A1',
  slate: '#132138',
  slateDot: '#0C1628',
  yellow: '#FFD60A',
  ink: '#0B1324',
  paper: '#FFFDF5',
  paperWarm: '#FFF6D8',
  mint: '#2DE8B3',
  brandBlue: '#0047FF',
  darkPill: 'rgba(13, 17, 26, 0.94)',
};

export const FONT_INTER = "'Inter Variable', 'Inter', -apple-system, BlinkMacSystemFont, sans-serif";
export const FONT_HAND = "'Caveat Variable', 'Caveat', cursive";

// ── Torn Paper Wall (never a plain flat color) ───────────────────────────────
const WALL_COLORS = {
  red: [C.red, C.redDot],
  navy: [C.navy, C.navyDot],
  teal: [C.teal, C.tealDot],
  kraft: [C.kraft, C.kraftDot],
  blue: [C.blue, C.blueDot],
  green: [C.green, C.greenDot],
  purple: [C.purple, C.purpleDot],
  slate: [C.slate, C.slateDot],
} as const;

export const PaperWall: React.FC<{
  tone: keyof typeof WALL_COLORS;
  variant?: 'news' | 'rays' | 'grid';
  rayColor?: string;
  children?: React.ReactNode;
}> = ({ tone, variant = 'news', rayColor = 'rgba(255, 224, 90, 0.16)', children }) => {
  const [base, dot] = WALL_COLORS[tone];
  return (
    <div
      style={{
        position: 'absolute',
        inset: 0,
        backgroundColor: base,
        overflow: 'hidden',
        fontFamily: FONT_INTER,
      }}
    >
      {/* Halftone dot gradient from bottom */}
      <div
        style={{
          position: 'absolute',
          inset: 0,
          backgroundImage: `radial-gradient(${dot} 32%, transparent 33%)`,
          backgroundSize: '26px 26px',
          backgroundPosition: '0 0, 13px 13px',
          opacity: 0.72,
          maskImage: 'linear-gradient(to bottom, rgba(0,0,0,0.12) 0%, rgba(0,0,0,0.28) 45%, rgba(0,0,0,0.95) 100%)',
          WebkitMaskImage: 'linear-gradient(to bottom, rgba(0,0,0,0.12) 0%, rgba(0,0,0,0.28) 45%, rgba(0,0,0,0.95) 100%)',
        }}
      />

      {/* Rays variant */}
      {variant === 'rays' && (
        <div
          style={{
            position: 'absolute',
            left: '50%',
            top: '50%',
            width: 2400,
            height: 2400,
            transform: 'translate(-50%, -50%)',
            background: `repeating-conic-gradient(from 0deg, ${rayColor} 0deg 10deg, transparent 10deg 22deg)`,
          }}
        />
      )}

      {/* Subtle grid variant */}
      {variant === 'grid' && (
        <div
          style={{
            position: 'absolute',
            inset: 0,
            backgroundImage:
              'linear-gradient(rgba(255,255,255,0.06) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,0.06) 1px, transparent 1px)',
            backgroundSize: '44px 44px',
          }}
        />
      )}

      {/* Subtle newsprint columns texture so walls feel editorial */}
      {variant === 'news' && (
        <svg
          width="1080"
          height="1920"
          viewBox="0 0 1080 1920"
          style={{ position: 'absolute', inset: 0, opacity: 0.08, transform: 'rotate(-3deg) scale(1.08)' }}
        >
          {Array.from({ length: 4 }).map((_, col) =>
            Array.from({ length: 48 }).map((__, row) => {
              const w = ((col * 17 + row * 31) % 7 === 0 ? 110 : 210);
              return (
                <rect
                  key={`${col}-${row}`}
                  x={40 + col * 265}
                  y={40 + row * 40}
                  width={w}
                  height={9}
                  rx={2}
                  fill="#000000"
                />
              );
            }),
          )}
        </svg>
      )}

      {/* Subtle paper fiber grain */}
      <svg width="0" height="0" style={{ position: 'absolute' }}>
        <defs>
          <filter id="ws-paper-grain">
            <feTurbulence type="fractalNoise" baseFrequency="0.78" numOctaves="3" seed="7" />
            <feColorMatrix type="saturate" values="0" />
            <feComponentTransfer>
              <feFuncA type="linear" slope="0.065" />
            </feComponentTransfer>
          </filter>
        </defs>
      </svg>
      <div
        style={{
          position: 'absolute',
          inset: 0,
          filter: 'url(#ws-paper-grain)',
          pointerEvents: 'none',
        }}
      />

      {/* Soft top-edge paper rim vignette */}
      <div
        style={{
          position: 'absolute',
          inset: 0,
          background: 'radial-gradient(ellipse at 50% 42%, transparent 48%, rgba(0,0,0,0.22) 100%)',
          pointerEvents: 'none',
        }}
      />

      {children}
    </div>
  );
};

// ── Torn Paper Clip Path helper ──────────────────────────────────────────────
export const TORN_CLIP_WIDE =
  'polygon(0% 4%, 3% 0%, 9% 3%, 16% 0%, 24% 4%, 32% 1%, 41% 3%, 50% 0%, 59% 4%, 68% 1%, 77% 3%, 86% 0%, 94% 3%, 100% 1%, 99% 25%, 100% 50%, 99% 78%, 100% 98%, 92% 100%, 84% 96%, 75% 100%, 66% 97%, 56% 100%, 47% 96%, 38% 100%, 28% 97%, 19% 100%, 10% 96%, 2% 100%, 0% 95%, 1% 65%, 0% 35%)';

// ── Tape Strip ───────────────────────────────────────────────────────────────
export const TapeStrip: React.FC<{
  style?: React.CSSProperties;
  width?: number;
  height?: number;
  rotate?: number;
}> = ({ style, width = 148, height = 42, rotate = -4 }) => (
  <div
    style={{
      position: 'absolute',
      width,
      height,
      background: 'linear-gradient(135deg, rgba(255,244,186,0.92), rgba(246,229,145,0.88))',
      boxShadow: '0 4px 10px rgba(0,0,0,0.22)',
      borderLeft: '2px dashed rgba(200,180,90,0.45)',
      borderRight: '2px dashed rgba(200,180,90,0.45)',
      transform: `rotate(${rotate}deg)`,
      zIndex: 40,
      ...style,
    }}
  />
);

// ── Yellow Box (Juan's rule: black Inter ExtraBold on bright yellow, max 2 lines) ──
export const YellowBox: React.FC<{
  lines: [string] | [string, string];
  fontSize?: number;
  top?: number;
  rotate?: number;
}> = ({ lines, fontSize = 54, top = 74, rotate = -1.6 }) => (
  <div
    style={{
      position: 'absolute',
      top,
      left: 0,
      right: 0,
      display: 'flex',
      flexDirection: 'column',
      alignItems: 'center',
      zIndex: 60,
      paddingLeft: 44,
      paddingRight: 44,
    }}
  >
    <div
      style={{
        background: '#FFFFFF',
        padding: '8px',
        transform: `rotate(${rotate}deg)`,
        boxShadow: '0 14px 32px rgba(0,0,0,0.30)',
        borderRadius: 10,
      }}
    >
      <div
        style={{
          background: C.yellow,
          padding: '16px 36px',
          borderRadius: 6,
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          gap: 2,
        }}
      >
        {lines.map((line, i) => (
          <div
            key={i}
            style={{
              fontFamily: FONT_INTER,
              fontWeight: 800,
              fontSize,
              lineHeight: 1.04,
              letterSpacing: '-0.03em',
              color: '#0A0D14',
              textAlign: 'center',
              whiteSpace: 'nowrap',
            }}
          >
            {line}
          </div>
        ))}
      </div>
    </div>
  </div>
);

// ── System Label Pill ("kita ng customer" / "hawak mo") ──────────────────────
export const SystemPill: React.FC<{
  type: 'customer' | 'owner';
  style?: React.CSSProperties;
  size?: 'sm' | 'md' | 'lg';
}> = ({ type, style, size = 'md' }) => {
  const isOwner = type === 'owner';
  const fs = size === 'sm' ? 24 : size === 'lg' ? 32 : 28;
  const px = size === 'sm' ? 20 : size === 'lg' ? 30 : 24;
  const py = size === 'sm' ? 8 : size === 'lg' ? 12 : 10;
  return (
    <div
      style={{
        display: 'inline-flex',
        alignItems: 'center',
        gap: 10,
        padding: `${py}px ${px}px`,
        borderRadius: 999,
        backgroundColor: isOwner ? '#0F1F44' : '#FFFFFF',
        color: isOwner ? '#2DE8B3' : '#0B4DA8',
        border: isOwner ? '3px solid #2DE8B3' : '3px solid #0B4DA8',
        boxShadow: '0 8px 20px rgba(0,0,0,0.28)',
        fontFamily: FONT_INTER,
        fontWeight: 800,
        fontSize: fs,
        letterSpacing: '-0.01em',
        whiteSpace: 'nowrap',
        zIndex: 55,
        ...style,
      }}
    >
      <span
        style={{
          width: 12,
          height: 12,
          borderRadius: '50%',
          backgroundColor: isOwner ? '#2DE8B3' : '#0C72C4',
          flexShrink: 0,
        }}
      />
      {isOwner ? 'hawak mo' : 'kita ng customer'}
    </div>
  );
};

// ── Caption Pill (Juan's rule: white on dark pill, centered, NO blue/mint highlights, above bottom fifth) ──
export const CaptionBar: React.FC<{ text: string; bottom?: number }> = ({ text, bottom = 410 }) => (
  <div
    style={{
      position: 'absolute',
      bottom,
      left: 48,
      right: 96, // stays clear of far right edge (x < 984)
      display: 'flex',
      justifyContent: 'center',
      zIndex: 80,
    }}
  >
    <div
      style={{
        backgroundColor: C.darkPill,
        color: '#FFFFFF',
        padding: '16px 32px',
        borderRadius: 22,
        border: '2px solid rgba(255,255,255,0.16)',
        boxShadow: '0 14px 36px rgba(0,0,0,0.45)',
        fontFamily: FONT_INTER,
        fontWeight: 800,
        fontSize: 34,
        lineHeight: 1.24,
        letterSpacing: '-0.015em',
        textAlign: 'center',
        maxWidth: 890,
      }}
    >
      {text}
    </div>
  </div>
);

// ── Glossy 3D-Styled Phone Frame ─────────────────────────────────────────────
export const Phone3D: React.FC<{
  width: number;
  tiltX?: number;
  tiltY?: number;
  tiltZ?: number;
  style?: React.CSSProperties;
  children: React.ReactNode;
  showIsland?: boolean;
  frameColor?: string;
  /** Optional clean status bar inset for browser-cropped screenshots so Dynamic Island never clips app headers */
  screenStatusBar?: { bg?: string; dark?: boolean; time?: string };
}> = ({
  width,
  tiltX = 0,
  tiltY = 0,
  tiltZ = 0,
  style,
  children,
  showIsland = true,
  frameColor = '#1E2430',
  screenStatusBar,
}) => {
  const height = Math.round(width * 2.045);
  const bezel = Math.max(8, Math.round(width * 0.028));
  const outerR = Math.round(width * 0.13);
  const innerR = outerR - bezel + 2;
  const islandH = Math.round(width * 0.068);
  const islandTop = Math.max(8, Math.round(width * 0.025));
  const statusH = screenStatusBar ? islandTop + islandH + 8 : 0;
  const statusInk = screenStatusBar?.dark ? '#0F172A' : '#FFFFFF';
  const edgeOffsetX = tiltY < 0 ? 10 : tiltY > 0 ? -10 : 6;
  return (
    <div
      style={{
        width,
        height,
        position: 'relative',
        perspective: 1400,
        transformStyle: 'preserve-3d',
        transform: `perspective(1400px) rotateX(${tiltX}deg) rotateY(${tiltY}deg) rotateZ(${tiltZ}deg)`,
        ...style,
      }}
    >
      {/* 3D titanium extrusion side edge */}
      <div
        style={{
          position: 'absolute',
          inset: 0,
          borderRadius: outerR,
          background: 'linear-gradient(145deg, #5B6478 0%, #242A36 55%, #0C0F16 100%)',
          transform: `translate(${edgeOffsetX}px, 10px)`,
          boxShadow: '0 32px 64px rgba(0,0,0,0.48), 0 12px 22px rgba(0,0,0,0.34)',
        }}
      />
      {/* Main thin titanium bezel */}
      <div
        style={{
          position: 'relative',
          width: '100%',
          height: '100%',
          borderRadius: outerR,
          backgroundColor: frameColor,
          padding: bezel,
          boxSizing: 'border-box',
          border: '2px solid rgba(255,255,255,0.28)',
          overflow: 'hidden',
        }}
      >
        {/* Screen viewport */}
        <div
          style={{
            position: 'relative',
            width: '100%',
            height: '100%',
            borderRadius: innerR,
            backgroundColor: screenStatusBar?.bg || '#FFFFFF',
            overflow: 'hidden',
            display: 'flex',
            flexDirection: 'column',
          }}
        >
          {screenStatusBar && (
            <div
              style={{
                height: statusH,
                flexShrink: 0,
                backgroundColor: screenStatusBar.bg || '#FFFFFF',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'space-between',
                padding: '0 22px',
                fontFamily: FONT_INTER,
                fontWeight: 700,
                fontSize: Math.max(12, Math.round(width * 0.036)),
                color: statusInk,
                zIndex: 20,
              }}
            >
              <span>{screenStatusBar.time || '9:41'}</span>
              <span style={{ letterSpacing: 2, fontSize: Math.max(10, Math.round(width * 0.028)) }}>●●●</span>
            </div>
          )}
          <div style={{ position: 'relative', flex: 1, minHeight: 0, width: '100%' }}>
            {children}
          </div>
          {/* Dynamic island */}
          {showIsland && (
            <div
              style={{
                position: 'absolute',
                top: islandTop,
                left: '50%',
                transform: 'translateX(-50%)',
                width: Math.round(width * 0.27),
                height: islandH,
                borderRadius: 999,
                backgroundColor: '#0A0C10',
                zIndex: 30,
                boxShadow: '0 1px 4px rgba(0,0,0,0.35)',
              }}
            />
          )}
          {/* Subtle diagonal glass sheen */}
          <div
            style={{
              position: 'absolute',
              inset: 0,
              background:
                'linear-gradient(118deg, rgba(255,255,255,0.20) 0%, rgba(255,255,255,0.03) 34%, transparent 56%)',
              pointerEvents: 'none',
              zIndex: 25,
            }}
          />
        </div>
      </div>
    </div>
  );
};

// ── Glossy 3D-Styled Laptop Frame ────────────────────────────────────────────
export const Laptop3D: React.FC<{
  width: number;
  tiltX?: number;
  tiltY?: number;
  tiltZ?: number;
  style?: React.CSSProperties;
  children: React.ReactNode;
}> = ({ width, tiltX = 0, tiltY = 0, tiltZ = 0, style, children }) => {
  const screenH = Math.round(width * 0.62);
  const deckH = Math.round(width * 0.055);
  return (
    <div
      style={{
        width,
        position: 'relative',
        transform: `perspective(1500px) rotateX(${tiltX}deg) rotateY(${tiltY}deg) rotateZ(${tiltZ}deg)`,
        transformStyle: 'preserve-3d',
        ...style,
      }}
    >
      {/* Lid */}
      <div
        style={{
          width: '92%',
          margin: '0 auto',
          height: screenH,
          backgroundColor: '#1B2230',
          borderRadius: '18px 18px 6px 6px',
          padding: 10,
          boxSizing: 'border-box',
          border: '2px solid rgba(255,255,255,0.25)',
          boxShadow: '0 26px 56px rgba(0,0,0,0.42)',
          position: 'relative',
        }}
      >
        <div
          style={{
            width: 8,
            height: 8,
            borderRadius: '50%',
            backgroundColor: '#3A4458',
            position: 'absolute',
            top: 3,
            left: '50%',
            transform: 'translateX(-50%)',
          }}
        />
        <div
          style={{
            width: '100%',
            height: '100%',
            borderRadius: 10,
            overflow: 'hidden',
            backgroundColor: '#FFFFFF',
            position: 'relative',
          }}
        >
          {children}
          <div
            style={{
              position: 'absolute',
              inset: 0,
              background: 'linear-gradient(115deg, rgba(255,255,255,0.16) 0%, transparent 44%)',
              pointerEvents: 'none',
            }}
          />
        </div>
      </div>
      {/* Metallic base deck */}
      <div
        style={{
          width: '100%',
          height: deckH,
          borderRadius: '4px 4px 18px 18px',
          background: 'linear-gradient(180deg, #D5DAE4 0%, #98A1B3 55%, #656E80 100%)',
          boxShadow: '0 20px 36px rgba(0,0,0,0.38)',
          position: 'relative',
          marginTop: -2,
        }}
      >
        <div
          style={{
            position: 'absolute',
            top: 0,
            left: '50%',
            transform: 'translateX(-50%)',
            width: '22%',
            height: 7,
            borderRadius: '0 0 8px 8px',
            backgroundColor: '#7B8497',
          }}
        />
      </div>
    </div>
  );
};

// ── Tap Finger + Ripple ──────────────────────────────────────────────────────
export const TapFinger: React.FC<{
  x: number;
  y: number;
  scale?: number;
  angle?: number;
  rippleColor?: string;
}> = ({ x, y, scale = 1, angle = -24, rippleColor = 'rgba(0, 122, 255, 0.55)' }) => (
  <div
    style={{
      position: 'absolute',
      left: x,
      top: y,
      zIndex: 70,
      pointerEvents: 'none',
      transform: `translate(-24px, -22px) scale(${scale})`,
    }}
  >
    {/* Tap ripple circles */}
    <div
      style={{
        position: 'absolute',
        left: -18,
        top: -18,
        width: 86,
        height: 86,
        borderRadius: '50%',
        border: `4px solid ${rippleColor}`,
        background: 'rgba(255,255,255,0.22)',
      }}
    />
    <div
      style={{
        position: 'absolute',
        left: -34,
        top: -34,
        width: 118,
        height: 118,
        borderRadius: '50%',
        border: `2px dashed ${rippleColor}`,
      }}
    />
    {/* Crisp illustrated hand pointing */}
    <svg
      width="118"
      height="136"
      viewBox="0 0 118 136"
      style={{
        transform: `rotate(${angle}deg)`,
        transformOrigin: '24px 20px',
        filter: 'drop-shadow(0 12px 18px rgba(0,0,0,0.34))',
      }}
    >
      {/* Index finger */}
      <path
        d="M18 14 C18 4 36 4 36 14 L36 62 L52 60 C60 60 64 66 64 74 L68 74 C76 74 80 80 80 88 L82 88 C90 88 94 96 92 108 C90 122 76 130 56 130 C32 130 18 118 16 96 L12 72 C10 62 16 56 20 56 Z"
        fill="#E5A97C"
        stroke="#8B5330"
        strokeWidth="3.5"
        strokeLinejoin="round"
      />
      {/* Fingernail */}
      <rect x="21" y="10" width="12" height="12" rx="5" fill="#F7D5BA" />
      {/* Knuckle highlight */}
      <path d="M22 44 H32 M44 64 L44 82 M60 72 L60 88 M76 84 L76 98" stroke="#B6764C" strokeWidth="2.5" strokeLinecap="round" />
    </svg>
  </div>
);

// ── Original Illustrated Blue 5-Gallon Water Gallon ─────────────────────────
export const WaterGallon: React.FC<{
  width: number;
  level?: number; // 0..1 water fullness
  qrSrc?: string;
  splash?: boolean;
  style?: React.CSSProperties;
}> = ({ width, level = 0.78, qrSrc, splash = false, style }) => {
  const height = Math.round(width * 1.48);
  const waterTop = Math.round(135 + (1 - level) * 195);
  return (
    <div style={{ width, height, position: 'relative', ...style }}>
      <svg
        width={width}
        height={height}
        viewBox="0 0 260 385"
        style={{ overflow: 'visible', filter: 'drop-shadow(0 20px 30px rgba(0,0,0,0.34))' }}
      >
        <defs>
          <clipPath id={`jug-clip-${Math.round(level * 100)}`}>
            <path d="M98 62 L162 62 L162 92 C214 106 232 132 232 168 L232 344 C232 364 214 374 184 374 L76 374 C46 374 28 364 28 344 L28 168 C28 132 46 106 98 92 Z" />
          </clipPath>
          <linearGradient id="jug-shell" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0%" stopColor="#9EDBFF" stopOpacity="0.88" />
            <stop offset="28%" stopColor="#58B8F8" stopOpacity="0.72" />
            <stop offset="72%" stopColor="#1D7FE0" stopOpacity="0.82" />
            <stop offset="100%" stopColor="#0C4AA6" stopOpacity="0.95" />
          </linearGradient>
          <linearGradient id="jug-water" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#35C5FF" stopOpacity="0.95" />
            <stop offset="100%" stopColor="#0A58CC" stopOpacity="0.98" />
          </linearGradient>
        </defs>

        {/* Splash droplets for Scene 1 */}
        {splash && (
          <g fill="#7AD8FF" stroke="#FFFFFF" strokeWidth="3">
            <path d="M18 332 Q-26 300 -18 268 Q10 296 34 328 Z" />
            <path d="M242 332 Q288 296 278 262 Q252 292 226 326 Z" />
            <circle cx="-12" cy="236" r="14" />
            <circle cx="272" cy="228" r="16" />
            <circle cx="14" cy="212" r="9" />
            <circle cx="250" cy="202" r="10" />
            <ellipse cx="130" cy="378" rx="145" ry="18" fill="#5BC8FF" fillOpacity="0.6" stroke="none" />
          </g>
        )}

        {/* White sticker outline */}
        <path
          d="M96 58 L164 58 L164 88 C218 102 238 130 238 168 L238 346 C238 368 218 380 184 380 L76 380 C42 380 22 368 22 346 L22 168 C22 130 42 102 96 88 Z"
          fill="#FFFFFF"
        />

        {/* Plastic jug body */}
        <path
          d="M98 62 L162 62 L162 92 C214 106 232 132 232 168 L232 344 C232 364 214 374 184 374 L76 374 C46 374 28 364 28 344 L28 168 C28 132 46 106 98 92 Z"
          fill="url(#jug-shell)"
          stroke="#0A3B8E"
          strokeWidth="4"
        />

        {/* Water fill inside */}
        <g clipPath={`url(#jug-clip-${Math.round(level * 100)})`}>
          <rect x="20" y={waterTop} width="220" height="280" fill="url(#jug-water)" />
          <path
            d={`M20 ${waterTop} Q80 ${waterTop - 12} 130 ${waterTop} T240 ${waterTop} L240 ${waterTop + 18} L20 ${waterTop + 18} Z`}
            fill="#A8EAFF"
            opacity="0.78"
          />
          {/* Classic gallon ribs */}
          {[190, 250, 310].map((ry) => (
            <rect key={ry} x="24" y={ry} width="212" height="12" rx="6" fill="#0A3B8E" opacity="0.16" />
          ))}
        </g>

        {/* Built-in side handle cutout */}
        <rect x="190" y="132" width="22" height="58" rx="11" fill="#E8F6FF" opacity="0.55" stroke="#0A3B8E" strokeWidth="3" />

        {/* Glossy vertical highlight */}
        <rect x="52" y="128" width="18" height="218" rx="9" fill="#FFFFFF" opacity="0.45" />
        <rect x="76" y="140" width="6" height="190" rx="3" fill="#FFFFFF" opacity="0.30" />

        {/* Cap & collar */}
        <rect x="92" y="24" width="76" height="38" rx="10" fill="#0066D6" stroke="#FFFFFF" strokeWidth="5" />
        <rect x="86" y="54" width="88" height="14" rx="5" fill="#0A45A3" />
        <rect x="102" y="31" width="14" height="22" rx="4" fill="#63B8FF" opacity="0.6" />
      </svg>

      {/* Optional taped real QR sticker on the jug */}
      {qrSrc && (
        <div
          style={{
            position: 'absolute',
            left: '50%',
            top: '56%',
            width: Math.round(width * 0.56),
            transform: 'translate(-50%, -50%) rotate(-3deg)',
            backgroundColor: '#FFFFFF',
            padding: 8,
            borderRadius: 10,
            boxShadow: '0 8px 18px rgba(0,0,0,0.32)',
            border: '2px solid #0B4DA8',
          }}
        >
          <img
            src={qrSrc}
            alt="AquaLinis QR"
            style={{ width: '100%', display: 'block', borderRadius: 4 }}
          />
          <div
            style={{
              textAlign: 'center',
              fontFamily: FONT_INTER,
              fontWeight: 800,
              fontSize: Math.max(12, Math.round(width * 0.055)),
              color: '#0B1633',
              marginTop: 4,
              letterSpacing: '0.02em',
            }}
          >
            SCAN TO ORDER
          </div>
          <div
            style={{
              position: 'absolute',
              top: -10,
              left: '50%',
              transform: 'translateX(-50%) rotate(4deg)',
              width: Math.round(width * 0.28),
              height: 16,
              backgroundColor: 'rgba(255,240,165,0.92)',
              boxShadow: '0 2px 4px rgba(0,0,0,0.18)',
            }}
          />
        </div>
      )}
    </div>
  );
};

// ── Original Illustrated Owner Character (BOTH full arms starting from shoulders!) ──
export const OwnerCharacter: React.FC<{
  pose: 'writing' | 'holding-phone' | 'receiving';
  mood?: 'worry' | 'happy' | 'focused';
  width?: number;
  style?: React.CSSProperties;
}> = ({ pose, mood = 'happy', width = 420, style }) => {
  const height = Math.round(width * 1.12);
  return (
    <svg
      width={width}
      height={height}
      viewBox="0 0 420 470"
      style={{ overflow: 'visible', filter: 'drop-shadow(0 16px 26px rgba(0,0,0,0.30))', ...style }}
    >
      {/* Back hair */}
      <ellipse cx="210" cy="112" rx="74" ry="70" fill="#231614" />
      <circle cx="210" cy="44" r="32" fill="#231614" />

      {/* Torso (polo/apron) */}
      <path
        d="M112 248 C116 208 152 192 210 192 C268 192 304 208 308 248 L322 440 L98 440 Z"
        fill="#0F766E"
        stroke="#083D39"
        strokeWidth="4"
      />
      {/* Crisp white apron */}
      <path d="M148 258 L272 258 L286 440 L134 440 Z" fill="#FFFFFF" stroke="#D1D5DB" strokeWidth="3" />
      <path d="M164 204 L164 264 M256 204 L256 264" stroke="#FFFFFF" strokeWidth="14" strokeLinecap="round" />
      {/* Tiny water drop badge on apron */}
      <path d="M210 296 C210 296 196 318 196 328 A14 14 0 0 0 224 328 C224 318 210 296 210 296 Z" fill="#0C72C4" />

      {/* Neck */}
      <rect x="184" y="160" width="52" height="44" rx="14" fill="#BA7B4E" />

      {/* Face */}
      <ellipse cx="144" cy="118" rx="14" ry="20" fill="#D49566" />
      <ellipse cx="276" cy="118" rx="14" ry="20" fill="#D49566" />
      <circle cx="144" cy="142" r="7" fill="none" stroke="#FFD60A" strokeWidth="4" />
      <circle cx="276" cy="142" r="7" fill="none" stroke="#FFD60A" strokeWidth="4" />
      <path
        d="M148 106 C148 64 176 46 210 46 C244 46 272 64 272 106 C274 150 256 178 210 178 C164 178 146 150 148 106 Z"
        fill="#D49566"
        stroke="#9B5F36"
        strokeWidth="3"
      />
      {/* Bangs + red polka headband */}
      <path d="M146 102 C148 60 178 40 210 40 C244 40 272 60 274 102 C250 82 228 78 210 86 C192 78 170 82 146 102 Z" fill="#231614" />
      <path d="M146 84 C164 56 256 56 274 84 C252 72 168 72 146 84 Z" fill="#E8331A" stroke="#B71E0C" strokeWidth="2" />
      {[176, 200, 224, 248].map((px) => (
        <circle key={px} cx={px} cy={66} r="4" fill="#FFFFFF" />
      ))}

      {/* Cheeks */}
      <ellipse cx="174" cy="134" rx="12" ry="7" fill="#E0624C" opacity="0.38" />
      <ellipse cx="246" cy="134" rx="12" ry="7" fill="#E0624C" opacity="0.38" />

      {/* Eyes */}
      <ellipse cx="184" cy="116" rx="11" ry="12" fill="#FFFFFF" />
      <ellipse cx="236" cy="116" rx="11" ry="12" fill="#FFFFFF" />
      <circle cx={pose === 'writing' ? 186 : 184} cy={pose === 'writing' ? 119 : 115} r="6.5" fill="#1D120F" />
      <circle cx={pose === 'writing' ? 238 : 236} cy={pose === 'writing' ? 119 : 115} r="6.5" fill="#1D120F" />
      <circle cx="182" cy="112" r="2.2" fill="#FFFFFF" />
      <circle cx="234" cy="112" r="2.2" fill="#FFFFFF" />

      {/* Eyebrows */}
      {mood === 'worry' ? (
        <>
          <path d="M168 96 Q184 90 198 100" stroke="#231614" strokeWidth="6" fill="none" strokeLinecap="round" />
          <path d="M222 100 Q236 90 252 96" stroke="#231614" strokeWidth="6" fill="none" strokeLinecap="round" />
        </>
      ) : (
        <>
          <path d="M168 96 Q184 88 198 95" stroke="#231614" strokeWidth="6" fill="none" strokeLinecap="round" />
          <path d="M222 95 Q236 88 252 96" stroke="#231614" strokeWidth="6" fill="none" strokeLinecap="round" />
        </>
      )}

      {/* Nose & Mouth */}
      <path d="M210 116 Q204 134 214 136" stroke="#9B5F36" strokeWidth="4" fill="none" strokeLinecap="round" />
      {mood === 'happy' && (
        <path d="M188 148 Q210 172 232 148 Z" fill="#FFFFFF" stroke="#7A2820" strokeWidth="4" strokeLinejoin="round" />
      )}
      {mood === 'worry' && (
        <path d="M192 158 Q210 144 228 158" stroke="#7A2820" strokeWidth="5.5" fill="none" strokeLinecap="round" />
      )}
      {mood === 'focused' && (
        <path d="M194 154 Q210 151 226 155" stroke="#7A2820" strokeWidth="5" fill="none" strokeLinecap="round" />
      )}

      {/* BOTH FULL ARMS starting naturally from shoulder sockets (118,228) and (302,228) */}
      {pose === 'writing' && (
        <>
          {/* Left arm resting down-forward holding notebook steady */}
          <path d="M126 226 C78 242 52 292 78 346 C88 364 118 370 138 358 L146 328 C126 322 108 310 110 292 C112 272 132 256 144 246 Z" fill="#D49566" stroke="#8B5330" strokeWidth="4" strokeLinejoin="round" />
          {/* Left sleeve */}
          <path d="M124 210 C96 220 82 246 82 272 L132 276 L142 222 Z" fill="#0F766E" stroke="#083D39" strokeWidth="4" />
          <ellipse cx="144" cy="342" rx="22" ry="18" fill="#D49566" stroke="#8B5330" strokeWidth="3.5" />

          {/* Right arm reaching across holding a ballpoint pen */}
          <path d="M294 226 C348 240 368 294 334 348 C316 374 282 378 258 364 L268 332 C292 332 308 318 308 296 C308 274 288 258 276 246 Z" fill="#D49566" stroke="#8B5330" strokeWidth="4" strokeLinejoin="round" />
          {/* Right sleeve */}
          <path d="M296 210 C324 220 338 246 338 272 L288 276 L278 222 Z" fill="#0F766E" stroke="#083D39" strokeWidth="4" />
          {/* Blue pen + right hand */}
          <g transform="translate(248 342) rotate(-32)">
            <rect x="-56" y="-7" width="84" height="14" rx="5" fill="#0047FF" stroke="#082475" strokeWidth="2.5" />
            <polygon points="-56,-7 -74,0 -56,7" fill="#FDE68A" stroke="#082475" strokeWidth="2" />
            <ellipse cx="8" cy="2" rx="22" ry="18" fill="#D49566" stroke="#8B5330" strokeWidth="3.5" />
          </g>
        </>
      )}

      {pose === 'holding-phone' && (
        <>
          {/* Left arm resting down at side/on closed notebook */}
          <path d="M126 226 C72 248 56 312 86 368 C98 388 128 388 144 374 L148 344 C126 342 112 324 112 298 C112 276 128 258 142 248 Z" fill="#D49566" stroke="#8B5330" strokeWidth="4" strokeLinejoin="round" />
          <path d="M124 210 C94 220 78 250 78 278 L130 280 L142 222 Z" fill="#0F766E" stroke="#083D39" strokeWidth="4" />
          <ellipse cx="144" cy="364" rx="22" ry="18" fill="#D49566" stroke="#8B5330" strokeWidth="3.5" />

          {/* Right arm bent UP holding phone toward viewer */}
          <path d="M294 224 C346 238 382 282 372 332 C364 362 338 368 318 352 L314 316 C332 312 340 296 334 278 C326 258 300 248 282 242 Z" fill="#D49566" stroke="#8B5330" strokeWidth="4" strokeLinejoin="round" />
          <path d="M296 210 C324 220 342 248 346 276 L296 280 L278 222 Z" fill="#0F766E" stroke="#083D39" strokeWidth="4" />
          <ellipse cx="332" cy="296" rx="22" ry="20" fill="#D49566" stroke="#8B5330" strokeWidth="3.5" />
        </>
      )}

      {pose === 'receiving' && (
        <>
          {/* Left arm relaxed down */}
          <path d="M126 226 C80 250 72 326 92 386 L128 384 C118 334 120 278 144 252 Z" fill="#D49566" stroke="#8B5330" strokeWidth="4" />
          <path d="M124 210 C94 220 82 248 82 274 L132 276 L142 222 Z" fill="#0F766E" stroke="#083D39" strokeWidth="4" />
          {/* Right arm stretched OUT with open palm catching tickets */}
          <path d="M292 224 C334 230 374 218 398 198 L408 232 C376 260 326 270 282 256 Z" fill="#D49566" stroke="#8B5330" strokeWidth="4" strokeLinejoin="round" />
          <path d="M294 210 C320 214 342 226 350 248 L302 264 L278 222 Z" fill="#0F766E" stroke="#083D39" strokeWidth="4" />
          <ellipse cx="404" cy="212" rx="26" ry="18" transform="rotate(-18 404 212)" fill="#D49566" stroke="#8B5330" strokeWidth="3.5" />
        </>
      )}
    </svg>
  );
};

// ── Delivery Motorcycle Carrying Two Blue 5-Gallon Jugs (Scene 6) ────────────
export const DeliveryMoto: React.FC<{ width?: number; style?: React.CSSProperties }> = ({ width = 260, style }) => (
  <svg
    width={width}
    height={Math.round(width * 0.78)}
    viewBox="0 0 260 202"
    style={{ overflow: 'visible', filter: 'drop-shadow(0 16px 24px rgba(0,0,0,0.38))', ...style }}
  >
    {/* White sticker border glow */}
    <g stroke="#FFFFFF" strokeWidth="10" strokeLinejoin="round" fill="#FFFFFF">
      <circle cx="62" cy="156" r="34" />
      <circle cx="204" cy="156" r="34" />
      <path d="M40 120 L146 120 L174 88 L216 98 L216 146 L52 146 Z" />
      <rect x="24" y="42" width="46" height="68" rx="8" />
      <rect x="76" y="42" width="46" height="68" rx="8" />
    </g>

    {/* Rack + two blue gallons */}
    <rect x="18" y="102" width="110" height="12" rx="4" fill="#334155" />
    <g>
      <rect x="26" y="44" width="42" height="60" rx="8" fill="#1D7FE0" stroke="#0A3B8E" strokeWidth="3" />
      <rect x="38" y="34" width="18" height="12" rx="3" fill="#0A45A3" />
      <rect x="32" y="54" width="7" height="38" rx="3" fill="#FFFFFF" opacity="0.45" />
      <rect x="78" y="44" width="42" height="60" rx="8" fill="#35A9FF" stroke="#0A3B8E" strokeWidth="3" />
      <rect x="90" y="34" width="18" height="12" rx="3" fill="#0A45A3" />
      <rect x="84" y="54" width="7" height="38" rx="3" fill="#FFFFFF" opacity="0.45" />
    </g>

    {/* Rider silhouette */}
    <circle cx="146" cy="54" r="20" fill="#0047FF" stroke="#082475" strokeWidth="3" />
    <rect x="148" y="48" width="18" height="10" rx="4" fill="#BAE6FD" />
    <path d="M124 114 C122 86 134 74 152 74 C166 74 176 86 178 114 Z" fill="#0F766E" stroke="#083D39" strokeWidth="3" />
    <path d="M162 84 L194 94" stroke="#D49566" strokeWidth="9" strokeLinecap="round" />

    {/* Bike body & wheels */}
    <path d="M40 120 L150 120 L176 92 L212 100 L212 146 L52 146 Z" fill="#E8431E" stroke="#7A1D0A" strokeWidth="3" strokeLinejoin="round" />
    <rect x="184" y="76" width="16" height="26" rx="4" fill="#1E293B" />
    <circle cx="212" cy="108" r="7" fill="#FFD60A" />
    <circle cx="62" cy="156" r="32" fill="#1E293B" />
    <circle cx="62" cy="156" r="16" fill="#CBD5E1" />
    <circle cx="204" cy="156" r="32" fill="#1E293B" />
    <circle cx="204" cy="156" r="16" fill="#CBD5E1" />
    {/* Motion streaks */}
    <path d="M-26 98 H8 M-38 124 H2 M-18 150 H14" stroke="#FFD60A" strokeWidth="6" strokeLinecap="round" />
  </svg>
);

export const ASSET = (rel: string) => staticFile(`assets/${rel}`);
export const CROP = (rel: string) => staticFile(`crops/${rel}`);
export const PAPER_ASSET = (rel: string) => staticFile(`paper/${rel}`);
export const LOGO_ASSET = () => staticFile('smartapp-logo.png');

