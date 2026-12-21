import React from 'react';
import {
  AbsoluteFill,
  Img,
  OffthreadVideo,
  Sequence,
  interpolate,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';
import {z} from 'zod';
import {zColor} from '@remotion/zod-types';

export const smartAppReelSchema = z.object({
  // Brand & theme colors
  brandName: z.string(),
  primaryColor: zColor(),
  accentColor: zColor(),
  backgroundColor: zColor(),
  surfaceColor: zColor(),
  textColor: zColor(),
  mutedTextColor: zColor(),

  // Hook section (0s - 3s)
  hookBadge: z.string(),
  hookTitle: z.string(),
  hookSubtitle: z.string(),

  // B-roll slot (3s - 12s)
  brollLabel: z.string(),
  brollSrc: z.string(),
  brollType: z.enum(['placeholder', 'video', 'image']),
  brollCaptionLine1: z.string(),
  brollCaptionLine2: z.string(),
  brollCaptionHighlight: z.string(),

  // Taglish caption bar
  captionSpeaker: z.string(),
  captionText: z.string(),

  // CTA outro (12s - 15s)
  ctaTitle: z.string(),
  ctaSubtitle: z.string(),
  ctaButtonText: z.string(),
  ctaHandle: z.string(),
});

export type SmartAppReelProps = z.infer<typeof smartAppReelSchema>;

export const defaultSmartAppReelProps: SmartAppReelProps = {
  brandName: 'Smart App PH',
  primaryColor: '#0F766E',
  accentColor: '#F59E0B',
  backgroundColor: '#0B1315',
  surfaceColor: '#132024',
  textColor: '#F8FAFC',
  mutedTextColor: '#94A3B8',

  hookBadge: 'Para sa mga shop owner',
  hookTitle: 'Hirap ka pa rin ba sa manual na listahan ng benta?',
  hookSubtitle: 'Tingnan kung paano mas mabilis i-track ang tindahan mo sa isang app.',

  brollLabel: 'B-ROLL SLOT — Drop shop demo clip or screenshot here',
  brollSrc: '',
  brollType: 'placeholder',
  brollCaptionLine1: 'Bawat benta at stock,',
  brollCaptionLine2: 'real-time na nakikita',
  brollCaptionHighlight: 'sa phone mo.',

  captionSpeaker: 'Smart App PH',
  captionText: 'Hindi na kailangan ng papel at calculator — tap lang, recorded agad ang benta at kita mo!',

  ctaTitle: 'Subukan na ang Smart App PH',
  ctaSubtitle: 'Mas organized na tindahan, mas malinaw na kita araw-araw.',
  ctaButtonText: 'Message us to start',
  ctaHandle: '@smartappph',
};

const FONT_FAMILY =
  'Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif';

const HookScene: React.FC<SmartAppReelProps> = ({
  brandName,
  primaryColor,
  accentColor,
  surfaceColor,
  textColor,
  mutedTextColor,
  hookBadge,
  hookTitle,
  hookSubtitle,
}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();

  const badgeIn = spring({frame, fps, config: {damping: 16, stiffness: 180}});
  const titleIn = spring({frame: frame - 4, fps, config: {damping: 14, stiffness: 150}});
  const subIn = spring({frame: frame - 12, fps, config: {damping: 16, stiffness: 140}});
  const fadeOut = interpolate(frame, [78, 90], [1, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill
      style={{
        padding: '180px 72px 260px',
        justifyContent: 'center',
        alignItems: 'flex-start',
        opacity: fadeOut,
      }}
    >
      <div
        style={{
          display: 'inline-flex',
          alignItems: 'center',
          gap: 14,
          padding: '14px 26px',
          borderRadius: 999,
          backgroundColor: surfaceColor,
          border: `2px solid ${primaryColor}`,
          color: accentColor,
          fontSize: 30,
          fontWeight: 700,
          marginBottom: 42,
          transform: `translateY(${interpolate(badgeIn, [0, 1], [24, 0])}px)`,
          opacity: badgeIn,
        }}
      >
        <span
          style={{
            width: 14,
            height: 14,
            borderRadius: '50%',
            backgroundColor: accentColor,
          }}
        />
        {hookBadge}
      </div>

      <h1
        style={{
          margin: 0,
          color: textColor,
          fontSize: 84,
          lineHeight: 1.08,
          fontWeight: 800,
          letterSpacing: '-0.03em',
          transform: `translateY(${interpolate(titleIn, [0, 1], [36, 0])}px)`,
          opacity: titleIn,
        }}
      >
        {hookTitle}
      </h1>

      <div
        style={{
          width: 140,
          height: 10,
          borderRadius: 999,
          backgroundColor: accentColor,
          marginTop: 40,
          marginBottom: 34,
          transform: `scaleX(${titleIn})`,
          transformOrigin: 'left center',
        }}
      />

      <p
        style={{
          margin: 0,
          color: mutedTextColor,
          fontSize: 40,
          lineHeight: 1.35,
          fontWeight: 500,
          transform: `translateY(${interpolate(subIn, [0, 1], [24, 0])}px)`,
          opacity: subIn,
        }}
      >
        {hookSubtitle}
      </p>

      <div
        style={{
          position: 'absolute',
          top: 96,
          left: 72,
          color: textColor,
          fontSize: 32,
          fontWeight: 700,
          opacity: 0.9,
        }}
      >
        {brandName}
      </div>
    </AbsoluteFill>
  );
};

const BrollScene: React.FC<SmartAppReelProps> = ({
  brandName,
  primaryColor,
  accentColor,
  surfaceColor,
  textColor,
  mutedTextColor,
  brollLabel,
  brollSrc,
  brollType,
  brollCaptionLine1,
  brollCaptionLine2,
  brollCaptionHighlight,
}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();

  const cardIn = spring({frame, fps, config: {damping: 16, stiffness: 150}});
  const textIn = spring({frame: frame - 8, fps, config: {damping: 16, stiffness: 140}});
  const zoom = interpolate(frame, [0, 270], [1, 1.04], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const fadeOut = interpolate(frame, [255, 270], [1, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill
      style={{
        padding: '150px 64px 370px',
        justifyContent: 'space-between',
        opacity: fadeOut,
      }}
    >
      <div
        style={{
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          color: textColor,
          fontSize: 30,
          fontWeight: 700,
          opacity: cardIn,
        }}
      >
        <span>{brandName}</span>
        <span
          style={{
            padding: '10px 22px',
            borderRadius: 999,
            backgroundColor: primaryColor,
            fontSize: 24,
            fontWeight: 700,
          }}
        >
          App Demo
        </span>
      </div>

      {/* B-roll media slot */}
      <div
        style={{
          position: 'relative',
          width: '100%',
          height: 980,
          borderRadius: 40,
          overflow: 'hidden',
          backgroundColor: surfaceColor,
          border: `3px solid ${primaryColor}`,
          transform: `scale(${interpolate(cardIn, [0, 1], [0.95, 1])})`,
          opacity: cardIn,
          display: 'flex',
          justifyContent: 'center',
          alignItems: 'center',
        }}
      >
        {brollType === 'video' && brollSrc ? (
          <OffthreadVideo
            src={brollSrc}
            style={{
              width: '100%',
              height: '100%',
              objectFit: 'cover',
              transform: `scale(${zoom})`,
            }}
          />
        ) : brollType === 'image' && brollSrc ? (
          <Img
            src={brollSrc}
            style={{
              width: '100%',
              height: '100%',
              objectFit: 'cover',
              transform: `scale(${zoom})`,
            }}
          />
        ) : (
          <div
            style={{
              width: '100%',
              height: '100%',
              padding: 56,
              display: 'flex',
              flexDirection: 'column',
              justifyContent: 'space-between',
              boxSizing: 'border-box',
              background: `linear-gradient(160deg, ${surfaceColor} 0%, #0E1B1E 100%)`,
            }}
          >
            <div
              style={{
                display: 'inline-flex',
                alignSelf: 'flex-start',
                padding: '12px 22px',
                borderRadius: 16,
                border: `2px dashed ${accentColor}`,
                color: accentColor,
                fontSize: 24,
                fontWeight: 700,
              }}
            >
              {brollLabel}
            </div>

            <div style={{display: 'flex', flexDirection: 'column', gap: 22}}>
              {[
                {label: 'Benta Ngayon', value: '₱4,850'},
                {label: 'Orders Completed', value: '27'},
                {label: 'Low-Stock Alerts', value: '3 items'},
              ].map((row, idx) => {
                const rowIn = spring({
                  frame: frame - 14 - idx * 8,
                  fps,
                  config: {damping: 16, stiffness: 160},
                });
                return (
                  <div
                    key={row.label}
                    style={{
                      display: 'flex',
                      justifyContent: 'space-between',
                      alignItems: 'center',
                      padding: '28px 32px',
                      borderRadius: 24,
                      backgroundColor: '#0B1315',
                      border: '1px solid rgba(248, 250, 252, 0.1)',
                      transform: `translateY(${interpolate(rowIn, [0, 1], [20, 0])}px)`,
                      opacity: rowIn,
                    }}
                  >
                    <span style={{color: mutedTextColor, fontSize: 30, fontWeight: 600}}>
                      {row.label}
                    </span>
                    <span style={{color: textColor, fontSize: 40, fontWeight: 800}}>
                      {row.value}
                    </span>
                  </div>
                );
              })}
            </div>

            <div style={{color: mutedTextColor, fontSize: 24, fontWeight: 500}}>
              Sample layout — pass brollSrc + brollType (&quot;video&quot; | &quot;image&quot;) to swap in footage.
            </div>
          </div>
        )}
      </div>

      {/* Headline callout under b-roll */}
      <div
        style={{
          transform: `translateY(${interpolate(textIn, [0, 1], [24, 0])}px)`,
          opacity: textIn,
          marginTop: 28,
        }}
      >
        <div
          style={{
            color: textColor,
            fontSize: 54,
            lineHeight: 1.15,
            fontWeight: 800,
            letterSpacing: '-0.02em',
          }}
        >
          {brollCaptionLine1}
          <br />
          {brollCaptionLine2}{' '}
          <span style={{color: accentColor}}>{brollCaptionHighlight}</span>
        </div>
      </div>
    </AbsoluteFill>
  );
};

const TaglishCaptionBar: React.FC<SmartAppReelProps> = ({
  primaryColor,
  accentColor,
  surfaceColor,
  textColor,
  captionSpeaker,
  captionText,
}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();

  const barIn = spring({frame: frame - 18, fps, config: {damping: 16, stiffness: 170}});
  const barOut = interpolate(frame, [345, 360], [1, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  if (frame < 18 || frame > 360) {
    return null;
  }

  return (
    <div
      style={{
        position: 'absolute',
        left: 56,
        right: 56,
        bottom: 180,
        padding: '26px 34px',
        borderRadius: 28,
        backgroundColor: surfaceColor,
        borderLeft: `10px solid ${accentColor}`,
        borderTop: `1px solid ${primaryColor}`,
        borderRight: `1px solid ${primaryColor}`,
        borderBottom: `1px solid ${primaryColor}`,
        boxShadow: '0 20px 50px rgba(0, 0, 0, 0.45)',
        transform: `translateY(${interpolate(barIn, [0, 1], [28, 0])}px)`,
        opacity: barIn * barOut,
      }}
    >
      <div
        style={{
          color: accentColor,
          fontSize: 22,
          fontWeight: 700,
          marginBottom: 8,
        }}
      >
        {captionSpeaker}
      </div>
      <div
        style={{
          color: textColor,
          fontSize: 34,
          lineHeight: 1.32,
          fontWeight: 700,
        }}
      >
        {captionText}
      </div>
    </div>
  );
};

const CtaOutroScene: React.FC<SmartAppReelProps> = ({
  brandName,
  primaryColor,
  accentColor,
  textColor,
  mutedTextColor,
  ctaTitle,
  ctaSubtitle,
  ctaButtonText,
  ctaHandle,
}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();

  const enter = spring({frame, fps, config: {damping: 14, stiffness: 150}});
  const btnIn = spring({frame: frame - 12, fps, config: {damping: 12, stiffness: 170}});

  return (
    <AbsoluteFill
      style={{
        padding: '180px 72px 260px',
        justifyContent: 'center',
        alignItems: 'center',
        textAlign: 'center',
      }}
    >
      <div
        style={{
          width: 112,
          height: 112,
          borderRadius: 32,
          backgroundColor: primaryColor,
          border: `4px solid ${accentColor}`,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          color: textColor,
          fontSize: 48,
          fontWeight: 900,
          marginBottom: 44,
          transform: `scale(${enter})`,
        }}
      >
        SA
      </div>

      <h2
        style={{
          margin: 0,
          color: textColor,
          fontSize: 78,
          lineHeight: 1.08,
          fontWeight: 800,
          letterSpacing: '-0.03em',
          transform: `translateY(${interpolate(enter, [0, 1], [32, 0])}px)`,
          opacity: enter,
        }}
      >
        {ctaTitle}
      </h2>

      <p
        style={{
          margin: '30px 0 54px',
          color: mutedTextColor,
          fontSize: 38,
          lineHeight: 1.35,
          maxWidth: 820,
          transform: `translateY(${interpolate(enter, [0, 1], [20, 0])}px)`,
          opacity: enter,
        }}
      >
        {ctaSubtitle}
      </p>

      <div
        style={{
          padding: '28px 56px',
          borderRadius: 999,
          backgroundColor: accentColor,
          color: '#0B1315',
          fontSize: 40,
          fontWeight: 800,
          transform: `scale(${btnIn})`,
          opacity: btnIn,
        }}
      >
        {ctaButtonText}
      </div>

      <div
        style={{
          marginTop: 34,
          color: textColor,
          fontSize: 32,
          fontWeight: 600,
          opacity: btnIn * 0.85,
        }}
      >
        {brandName} · {ctaHandle}
      </div>
    </AbsoluteFill>
  );
};

export const SmartAppReel: React.FC<SmartAppReelProps> = (props) => {
  const frame = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();

  const progress = interpolate(frame, [0, durationInFrames - 1], [0, 100], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill
      style={{
        backgroundColor: props.backgroundColor,
        fontFamily: FONT_FAMILY,
        color: props.textColor,
      }}
    >
      {/* Top progress bar */}
      <div
        style={{
          position: 'absolute',
          top: 56,
          left: 56,
          right: 56,
          height: 8,
          borderRadius: 999,
          backgroundColor: 'rgba(248, 250, 252, 0.14)',
          overflow: 'hidden',
          zIndex: 10,
        }}
      >
        <div
          style={{
            width: `${progress}%`,
            height: '100%',
            backgroundColor: props.accentColor,
            borderRadius: 999,
          }}
        />
      </div>

      {/* Hook: 0s - 3s (frames 0..89) */}
      <Sequence from={0} durationInFrames={90}>
        <HookScene {...props} />
      </Sequence>

      {/* B-roll: 3s - 12s (frames 90..359) */}
      <Sequence from={90} durationInFrames={270}>
        <BrollScene {...props} />
      </Sequence>

      {/* Persistent Taglish caption bar across hook end + b-roll */}
      <TaglishCaptionBar {...props} />

      {/* CTA Outro: 12s - 15s (frames 360..449) */}
      <Sequence from={360} durationInFrames={90}>
        <CtaOutroScene {...props} />
      </Sequence>
    </AbsoluteFill>
  );
};

