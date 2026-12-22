import React from 'react';
import {
  AbsoluteFill,
  interpolate,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';

// Adapted from video-shotcraft recipe: `opening/spotlight-hero-card`
// Styled strictly in Smart App PH colors from STYLE_GUIDE.md / SmartAppReel:
// primary #0F766E, accent #F59E0B, background #0B1315, surface #132024, text #F8FAFC, muted #94A3B8.
const COLORS = {
  primary: '#0F766E',
  accent: '#F59E0B',
  background: '#0B1315',
  surface: '#132024',
  text: '#F8FAFC',
  muted: '#94A3B8',
};

const FONT_FAMILY =
  'Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif';

export const ShotCraftSpotlightTest: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();

  // Choreography (150 frames = 5s @ 30fps):
  // 0..24f  : Theater dim-down + spotlight locks onto hero sales card
  // 24..46f : Oblique tilt + hero card lifts off dashboard with slight overshoot
  // 46..98f : Gentle hover bob + two-lap SVG perimeter scan beam (accent + white core)
  // 98..120f: Card + Taglish callout reseat smoothly back onto grid plane
  // 120..150f: Clean hold frame
  const dimOpacity = interpolate(frame, [0, 18, 28], [0.18, 0.72, 0.84], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  const camProgress = interpolate(frame, [20, 42], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const camEased = 1 - Math.pow(1 - camProgress, 3);
  const rotY = interpolate(camEased, [0, 1], [0, -14]);
  const rotX = interpolate(camEased, [0, 1], [0, 8]);
  const zoom = interpolate(camEased, [0, 1], [0.95, 1.08]);

  const liftSpring = spring({
    frame: frame - 24,
    fps,
    config: {damping: 12, stiffness: 150},
  });
  const reseatProgress = interpolate(frame, [98, 120], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const reseatEased = 1 - Math.pow(1 - reseatProgress, 3);
  const bob =
    frame >= 46 && frame <= 98
      ? Math.sin(((frame - 46) / 36) * Math.PI * 2) * 8
      : 0;

  const lift = Math.max(0, liftSpring * (1 - reseatEased));
  const translateZ = lift * 95 + bob;
  const cardScale = 1 + lift * 0.06 - (frame >= 118 && frame <= 125 ? 0.008 : 0);

  // Two-lap SVG border scan beam (accent + white core)
  const lap1 = interpolate(frame, [52, 72], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const lap2 = interpolate(frame, [74, 98], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const lap1Alpha = frame >= 52 && frame <= 74 ? 1 : 0;
  const lap2Alpha = frame >= 74 && frame <= 102 ? 0.65 : 0;

  // Taglish annotation + accent highlight bar
  const noteIn = spring({
    frame: frame - 36,
    fps,
    config: {damping: 15, stiffness: 160},
  });
  const barScale = interpolate(frame, [48, 62], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  // Spotlight center travels briefly before locking onto hero card
  const spotY = interpolate(frame, [0, 12, 24], [32, 68, 48], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const spotX = interpolate(frame, [0, 12, 24], [26, 72, 50], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  const bgCards = [
    {label: 'Paper Notebook', value: 'Manual'},
    {label: 'Loose Receipts', value: '14 pcs'},
    {label: 'Pending Utang', value: '₱1,250'},
    {label: 'Stock Check', value: 'Missed'},
  ];

  return (
    <AbsoluteFill
      style={{
        backgroundColor: COLORS.background,
        fontFamily: FONT_FAMILY,
        color: COLORS.text,
        overflow: 'hidden',
      }}
    >
      {/* Safe top brand bar */}
      <div
        style={{
          position: 'absolute',
          top: 96,
          left: 72,
          right: 72,
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          zIndex: 20,
        }}
      >
        <span style={{fontSize: 30, fontWeight: 800, letterSpacing: '-0.02em'}}>
          Smart App PH
        </span>
        <span
          style={{
            fontSize: 22,
            fontWeight: 700,
            color: COLORS.accent,
            padding: '10px 20px',
            borderRadius: 999,
            border: `2px solid ${COLORS.primary}`,
            backgroundColor: COLORS.surface,
          }}
        >
          ShotCraft · Spotlight Card
        </span>
      </div>

      {/* Camera rig */}
      <AbsoluteFill
        style={{
          justifyContent: 'center',
          alignItems: 'center',
          perspective: 1200,
        }}
      >
        <div
          style={{
            width: 920,
            position: 'relative',
            transformStyle: 'preserve-3d',
            transform: `scale(${zoom}) rotateY(${rotY}deg) rotateX(${rotX}deg)`,
          }}
        >
          {/* Background grid of old manual workflows */}
          <div
            style={{
              display: 'grid',
              gridTemplateColumns: '1fr 1fr',
              gap: 24,
              marginBottom: 32,
              opacity: 1 - dimOpacity * 0.65,
            }}
          >
            {bgCards.map((item) => (
              <div
                key={item.label}
                style={{
                  backgroundColor: COLORS.surface,
                  borderRadius: 24,
                  padding: '26px 28px',
                  border: '1px solid rgba(248, 250, 252, 0.08)',
                }}
              >
                <div style={{fontSize: 22, color: COLORS.muted, fontWeight: 600}}>
                  {item.label}
                </div>
                <div style={{fontSize: 32, color: COLORS.text, fontWeight: 800, marginTop: 8}}>
                  {item.value}
                </div>
              </div>
            ))}
          </div>

          {/* Theater dim sheet below lifted hero card */}
          <div
            style={{
              position: 'relative',
              transformStyle: 'preserve-3d',
            }}
          >
            {/* Ghost slot left behind when card lifts */}
            <div
              style={{
                position: 'absolute',
                inset: 0,
                borderRadius: 36,
                border: `2px dashed ${COLORS.accent}`,
                backgroundColor: 'rgba(15, 118, 110, 0.08)',
                opacity: lift > 0.05 ? 0.9 : 0,
              }}
            />

            {/* Hero card */}
            <div
              style={{
                position: 'relative',
                borderRadius: 36,
                padding: '48px 46px',
                backgroundColor: COLORS.surface,
                border: `3px solid ${COLORS.primary}`,
                transform: `translateZ(${translateZ}px) scale(${cardScale})`,
                boxShadow:
                  lift > 0.05
                    ? `${-18 * lift}px ${34 * lift}px ${70 * lift}px rgba(0, 0, 0, 0.62)`
                    : '0 14px 36px rgba(0, 0, 0, 0.35)',
              }}
            >
              {/* Two-lap SVG border scan beam */}
              <svg
                viewBox="0 0 920 430"
                style={{
                  position: 'absolute',
                  inset: -3,
                  width: 'calc(100% + 6px)',
                  height: 'calc(100% + 6px)',
                  pointerEvents: 'none',
                }}
                preserveAspectRatio="none"
              >
                {lap1Alpha > 0 && (
                  <>
                    <rect
                      x="3"
                      y="3"
                      width="914"
                      height="424"
                      rx="36"
                      fill="none"
                      stroke={COLORS.accent}
                      strokeWidth="6"
                      pathLength="1"
                      strokeDasharray="0.18 1"
                      strokeDashoffset={1 - lap1}
                      opacity={lap1Alpha}
                    />
                    <rect
                      x="3"
                      y="3"
                      width="914"
                      height="424"
                      rx="36"
                      fill="none"
                      stroke={COLORS.text}
                      strokeWidth="2.5"
                      pathLength="1"
                      strokeDasharray="0.16 1"
                      strokeDashoffset={1 - lap1}
                      opacity={lap1Alpha}
                    />
                  </>
                )}
                {lap2Alpha > 0 && (
                  <rect
                    x="3"
                    y="3"
                    width="914"
                    height="424"
                    rx="36"
                    fill="none"
                    stroke={COLORS.accent}
                    strokeWidth="4"
                    pathLength="1"
                    strokeDasharray="0.14 1"
                    strokeDashoffset={1 - lap2}
                    opacity={lap2Alpha}
                  />
                )}
              </svg>

              <div
                style={{
                  display: 'flex',
                  justifyContent: 'space-between',
                  alignItems: 'center',
                }}
              >
                <span
                  style={{
                    fontSize: 24,
                    fontWeight: 700,
                    color: COLORS.accent,
                  }}
                >
                  Today&apos;s Sales · Live
                </span>
                <span
                  style={{
                    fontSize: 22,
                    fontWeight: 700,
                    color: COLORS.text,
                    backgroundColor: COLORS.primary,
                    padding: '8px 18px',
                    borderRadius: 999,
                  }}
                >
                  Auto-saved
                </span>
              </div>

              <div
                style={{
                  fontSize: 96,
                  fontWeight: 900,
                  letterSpacing: '-0.03em',
                  marginTop: 24,
                  color: COLORS.text,
                }}
              >
                ₱12,480
              </div>

              <div
                style={{
                  marginTop: 22,
                  display: 'flex',
                  gap: 32,
                  color: COLORS.muted,
                  fontSize: 28,
                  fontWeight: 600,
                }}
              >
                <span>64 orders</span>
                <span>·</span>
                <span style={{color: COLORS.accent}}>+28% vs kahapon</span>
              </div>
            </div>
          </div>

          {/* Grounded annotation (un-dimmed above theater layer) */}
          <div
            style={{
              marginTop: 54,
              opacity: noteIn,
              transform: `translateY(${interpolate(noteIn, [0, 1], [24, 0])}px)`,
            }}
          >
            <div style={{fontSize: 58, fontWeight: 800, lineHeight: 1.12, letterSpacing: '-0.025em'}}>
              Lahat ng benta mo,
              <br />
              <span style={{position: 'relative', display: 'inline-block', padding: '0 10px', marginLeft: -10}}>
                <span
                  style={{
                    position: 'absolute',
                    inset: '6px 0 4px',
                    backgroundColor: COLORS.accent,
                    borderRadius: 10,
                    transformOrigin: 'left center',
                    transform: `scaleX(${barScale})`,
                    zIndex: 0,
                  }}
                />
                <span
                  style={{
                    position: 'relative',
                    zIndex: 1,
                    color: barScale > 0.35 ? COLORS.background : COLORS.text,
                  }}
                >
                  isang tingin lang.
                </span>
              </span>
            </div>
            <div style={{marginTop: 20, fontSize: 30, color: COLORS.muted, fontWeight: 500}}>
              Walang papel. Walang manual na tally.
            </div>
          </div>
        </div>
      </AbsoluteFill>

      {/* Brief initial spotlight sweep mask */}
      {frame < 28 && (
        <AbsoluteFill
          style={{
            pointerEvents: 'none',
            background: `radial-gradient(circle at ${spotX}% ${spotY}%, transparent 18%, rgba(11, 19, 21, ${dimOpacity}) 56%)`,
          }}
        />
      )}
    </AbsoluteFill>
  );
};

