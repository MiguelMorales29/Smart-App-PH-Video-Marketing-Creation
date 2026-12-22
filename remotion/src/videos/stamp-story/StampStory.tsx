import React from 'react';
import {AbsoluteFill, Sequence, useCurrentFrame, useVideoConfig} from 'remotion';
import {SfxTrack} from './audio/SfxTrack';
import {AppStampCard} from './components/AppStampCard';
import {SafeClip, SafeImage} from './components/AssetPlaceholder';
import {CaptionTrack} from './components/CaptionTrack';
import {CommentCTA} from './components/CommentCTA';
import {BarCompare, CitationTag, CountUp} from './components/DataBits';
import {MarkerSweep, SlamIn, StampIn} from './components/KineticText';
import {PaperStampCard} from './components/PaperStampCard';
import {ParallaxRig} from './components/ParallaxRig';
import {PhoneFrame} from './components/PhoneFrame';
import {PuppetRig} from './components/PuppetRig';
import {SafeZoneOverlay} from './components/SafeZoneOverlay';
import {TransitionEnvelope} from './components/TransitionKit';
import type {BeatTiming, LineTiming, StampStoryProps} from './data/schema';
import timingsRaw from './data/timings.json';
import {BRAND, VIDEO} from './lib/brand';
import {clampedProgress, easeInOutCubic, easeOutBack, easeOutCubic} from './lib/easing';
import {SAFE, SAFE_CONTENT} from './lib/safeZone';
import {FONTS, TYPE, contrastBoxStyle, strokeShadowStyle} from './lib/typography';
import {PaperGridBackdrop} from './scenes/PaperGridBackdrop';

export const defaultStampStoryTimings = timingsRaw as StampStoryProps['timings'];

export const defaultStampStoryProps: StampStoryProps = {
  showSafeZone: true,
  profile: 'facebook',
  timings: defaultStampStoryTimings,
};

/**
 * Shared layout container anchored strictly inside SAFE bounds so text, faces,
 * and key cards never slip under the top bar, caption zone, or right icon rail.
 */
const SafeStage: React.FC<{
  children: React.ReactNode;
  style?: React.CSSProperties;
}> = ({children, style}) => (
  <div
    style={{
      position: 'absolute',
      top: SAFE.top,
      left: SAFE.left,
      width: SAFE_CONTENT.width,
      height: SAFE_CONTENT.height - 230, // leaves clean headroom for bottom-anchored CaptionTrack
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

/**
 * B01 / B15 shared visual frame so B15 loops seamlessly into B01 frame 0.
 * Frame 0 is composed & crisp (poster frame — never black).
 */
const HookSlapScene: React.FC<{isLoopEnd?: boolean; durationFrames: number}> = ({
  isLoopEnd = false,
  durationFrames,
}) => {
  const frame = useCurrentFrame();
  // On B01, card lands briskly with eased back-overshoot; on B15, settles to exact B01 pose
  const slapT = clampedProgress(frame, 0, isLoopEnd ? 18 : 8);
  const slapY = isLoopEnd
    ? -60 * (1 - easeOutBack(slapT, 1.3))
    : 22 * (1 - easeOutCubic(slapT));
  const subtlePulse = isLoopEnd
    ? 1 + 0.02 * Math.sin(easeInOutCubic(clampedProgress(frame, Math.max(0, durationFrames - 20), 20)) * Math.PI)
    : 1 + 0.025 * Math.sin(easeInOutCubic(clampedProgress(frame, 20, Math.max(1, durationFrames - 20))) * Math.PI);

  return (
    <PaperGridBackdrop>
      <SafeStage style={{gap: 28, justifyContent: 'flex-start', paddingTop: 20}}>
        <div
          style={{
            transform: `translateY(${slapY.toFixed(1)}px) rotate(${isLoopEnd ? -1.5 : -2}deg) scale(${subtlePulse.toFixed(4)})`,
          }}
        >
          <PaperStampCard
            initialStamped={0}
            stampAtFrames={isLoopEnd ? [6, 21] : [6, 21]}
            title="KAPE CARD"
            subtitle="2 FREE STAMPS"
            seed={11}
            style={{width: 680}}
          />
        </div>

        {/* Hand cutout placeholder at upper-right card corner (clear of LIBRE? & ICONS) */}
        <div
          style={{
            position: 'absolute',
            right: 40,
            top: 280,
            width: 220,
            height: 130,
            transform: `translateY(${(slapY * 1.4).toFixed(1)}px) rotate(12deg)`,
            pointerEvents: 'none',
          }}
        >
          <SafeImage
            src="cutouts/hand_card_slam.png"
            label="HAND CUTOUT"
            accent={BRAND.teal}
            transparent
            style={{width: '100%', height: '100%'}}
          />
        </div>

        <SlamIn startFrame={isLoopEnd ? 18 : 12} variant="hook" color={BRAND.amber}>
          LIBRE?
        </SlamIn>
      </SafeStage>
    </PaperGridBackdrop>
  );
};

const PsychologyScene: React.FC = () => {
  const frame = useCurrentFrame();
  const scale = 1 + 0.03 * Math.sin(easeInOutCubic(clampedProgress(frame, 10, 44)) * Math.PI);
  return (
    <AbsoluteFill style={{backgroundColor: BRAND.dark}}>
      <SafeStage style={{gap: 24, transform: `scale(${scale.toFixed(4)})`}}>
        <SlamIn startFrame={0} variant="keyword" color={BRAND.cream}>
          <MarkerSweep startFrame={6} durationFrames={12} barColor={BRAND.amber} textColor={BRAND.dark}>
            PSYCHOLOGY
          </MarkerSweep>
        </SlamIn>
        <SlamIn startFrame={14} variant="hook" color={BRAND.amber}>
          &apos;YAN.
        </SlamIn>
      </SafeStage>
    </AbsoluteFill>
  );
};

const TeaserScene: React.FC = () => {
  const frame = useCurrentFrame();
  // Quick zoom nudge inside teaser window so nothing sits still
  const camScale = 0.96 + 0.06 * easeInOutCubic(clampedProgress(frame, 0, 90));
  const showTeaserCard = frame < 36 || frame >= 52;
  return (
    <AbsoluteFill style={{backgroundColor: BRAND.surface}}>
      <SafeStage style={{transform: `scale(${camScale.toFixed(4)})`, justifyContent: 'flex-start', paddingTop: 10, paddingRight: 80}}>
        <div
          style={{
            ...contrastBoxStyle('10px 24px'),
            marginBottom: 18,
            border: `2px solid ${BRAND.tealLight}`,
          }}
        >
          <span style={{...TYPE.label, fontSize: 38, color: BRAND.amber}}>
            {showTeaserCard ? 'PREVIEW: SMART APP PH' : 'REWINDING...'}
          </span>
        </div>
        <PhoneFrame startFrame={0} width={440} height={630}>
          <div style={{padding: 20, width: '100%'}}>
            <AppStampCard stamps={frame < 18 ? 2 : frame < 52 ? 9 : 10} total={10} />
          </div>
        </PhoneFrame>
      </SafeStage>
    </AbsoluteFill>
  );
};

const CarwashStudyScene: React.FC = () => {
  const frame = useCurrentFrame();
  const dotReveal = Math.floor(easeOutCubic(clampedProgress(frame, 30, 155)) * 300);

  return (
    <ParallaxRig
      backgroundColor={BRAND.sepiaBg}
      filter="sepia(0.55) contrast(1.06)"
      layers={[
        {src: 'plates/carwash_sky_sepia.png', z: 4.0, label: 'CARWASH SKY (SEPIA)', tint: '#33281C', accent: BRAND.sepiaLight, transparent: false},
        {src: 'plates/carwash_street_sepia.png', z: 2.0, label: '2006 CAR WASH STREET', tint: 'rgba(62,49,35,0.55)', accent: BRAND.sepiaLight},
        {src: 'plates/carwash_sign_sepia.png', z: 1.15, label: 'FG SIGN / CURB', tint: 'rgba(42,33,23,0.45)', accent: BRAND.amber},
      ]}
      keyframes={[
        {frame: 0, x: 0, y: 0, zoom: 1.0},
        {frame: 105, x: 26, y: -12, zoom: 1.08},
        {frame: 210, x: -18, y: -22, zoom: 1.16},
      ]}
    >
      <SafeStage style={{justifyContent: 'space-between', paddingTop: 18, paddingBottom: 16, paddingRight: 80}}>
        <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 18}}>
          <CitationTag text="Nunes & Drèze, 2006" />
          <SlamIn startFrame={12} variant="keyword" color={BRAND.cream}>
            300 CUSTOMERS
          </SlamIn>
        </div>

        {/* 300-dot grid (20 × 15) representing study participants */}
        <div
          style={{
            ...contrastBoxStyle('18px 20px'),
            border: `3px solid ${BRAND.amber}`,
            display: 'grid',
            gridTemplateColumns: 'repeat(20, 1fr)',
            gap: 9,
            width: 640,
          }}
        >
          {Array.from({length: 300}).map((_, i) => {
            const lit = i < dotReveal;
            const highlight = i < Math.round(dotReveal * 0.34);
            return (
              <div
                key={i}
                style={{
                  width: 18,
                  height: 18,
                  borderRadius: '50%',
                  backgroundColor: lit
                    ? highlight
                      ? BRAND.amber
                      : BRAND.sepiaLight
                    : 'rgba(216, 197, 165, 0.2)',
                }}
              />
            );
          })}
        </div>
      </SafeStage>
    </ParallaxRig>
  );
};

const TwoCardsScene: React.FC = () => {
  const frame = useCurrentFrame();
  const topX = -80 * (1 - easeOutBack(clampedProgress(frame, 0, 12), 1.2));
  const botX = 80 * (1 - easeOutBack(clampedProgress(frame, 18, 12), 1.2));
  const badgeT = easeOutBack(clampedProgress(frame, 60, 12), 1.5);
  const pulse = 1 + 0.015 * Math.sin(easeInOutCubic(clampedProgress(frame, 80, 90)) * Math.PI);

  return (
    <PaperGridBackdrop>
      <SafeStage style={{gap: 12, justifyContent: 'flex-start', paddingTop: 8, paddingRight: 80}}>
        {/* Explicit fixed-height wrapper avoids unscaled flex box overflow */}
        <div style={{width: 450, height: 290, display: 'flex', justifyContent: 'center', alignItems: 'flex-start'}}>
          <div style={{transform: `translateX(${topX.toFixed(1)}px) scale(0.60)`, transformOrigin: 'center top'}}>
            <PaperStampCard
              totalSlots={8}
              initialStamped={0}
              title="GROUP A"
              subtitle="8 EMPTY SLOTS"
              seed={22}
            />
          </div>
        </div>

        {/* Center reveal badge */}
        <div
          style={{
            transform: `scale(${((0.5 + 0.5 * badgeT) * pulse).toFixed(4)})`,
            opacity: badgeT,
            backgroundColor: BRAND.dark,
            color: BRAND.amber,
            fontFamily: FONTS.display,
            fontSize: 70,
            fontWeight: 800,
            padding: '8px 34px',
            borderRadius: 22,
            border: `4px solid ${BRAND.amber}`,
            zIndex: 5,
          }}
        >
          8 = 8
        </div>

        {/* Card B: 10 slots with 2 already stamped */}
        <div style={{width: 450, height: 255, display: 'flex', justifyContent: 'center', alignItems: 'flex-start'}}>
          <div style={{transform: `translateX(${botX.toFixed(1)}px) scale(0.60)`, transformOrigin: 'center top'}}>
            <PaperStampCard
              totalSlots={10}
              initialStamped={2}
              stampAtFrames={[]}
              title="GROUP B"
              subtitle="2 PRE-STAMPED"
              seed={33}
            />
          </div>
        </div>
      </SafeStage>
    </PaperGridBackdrop>
  );
};

const BarCompareScene: React.FC = () => (
  <PaperGridBackdrop>
    <SafeStage style={{gap: 18, justifyContent: 'flex-start', paddingTop: 14, paddingRight: 100}}>
      <CitationTag text="Nunes & Drèze, 2006" />
      <BarCompare leftLabel="8 EMPTY" leftPct={19} rightLabel="10 (2 FREE)" rightPct={34} startFrame={12} durationFrames={30} />
      <div style={{marginTop: -12}}>
        <SlamIn startFrame={64} variant="keyword" color={BRAND.teal}>
          <MarkerSweep startFrame={68} durationFrames={12} barColor={BRAND.amber} textColor={BRAND.dark}>
            HALOS DOBLE!
          </MarkerSweep>
        </SlamIn>
      </div>
    </SafeStage>
  </PaperGridBackdrop>
);

const EndowedProgressScene: React.FC<{lines: LineTiming[]}> = ({lines}) => {
  const frame = useCurrentFrame();
  // Progress starts at 20%, eases all the way to 100%
  const runT = easeInOutCubic(clampedProgress(frame, 18, 86));
  const pct = 20 + 80 * runT;
  const trackWidth = 650;
  const runnerX = (pct / 100) * (trackWidth - 130);

  return (
    <PaperGridBackdrop>
      <SafeStage style={{gap: 20, justifyContent: 'center', paddingRight: 96}}>
        <SlamIn startFrame={0} variant="keyword" color={BRAND.dark} strokeColor={BRAND.cream}>
          <MarkerSweep startFrame={4} durationFrames={12} barColor={BRAND.amber} textColor={BRAND.dark}>
            ENDOWED
          </MarkerSweep>{' '}
          PROGRESS
        </SlamIn>

        {/* Clean stacked runner lane directly atop the progress track */}
        <div style={{position: 'relative', width: trackWidth, height: 250}}>
          <div
            style={{
              position: 'absolute',
              left: runnerX - 55,
              bottom: -10 - Math.abs(Math.sin(frame * 0.38)) * 18,
              transform: 'scale(0.55)',
              transformOrigin: 'center bottom',
            }}
          >
            <PuppetRig character="bea" name="BEA" lines={lines} expression="excited" />
          </div>
        </div>

        {/* Progress track */}
        <div
          style={{
            position: 'relative',
            width: trackWidth,
            height: 76,
            backgroundColor: BRAND.surface,
            borderRadius: 999,
            border: `5px solid ${BRAND.dark}`,
            overflow: 'hidden',
          }}
        >
          <div
            style={{
              height: '100%',
              width: `${pct.toFixed(1)}%`,
              backgroundColor: BRAND.teal,
              borderRadius: 999,
              borderRight: `6px solid ${BRAND.amber}`,
            }}
          />
          <div
            style={{
              position: 'absolute',
              inset: 0,
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              fontFamily: FONTS.display,
              fontSize: 42,
              fontWeight: 800,
              color: BRAND.text,
            }}
          >
            {Math.round(pct)}%
          </div>
        </div>

        {/* Progress readout */}
        <div style={{...TYPE.label, fontSize: 38, color: BRAND.tealDark}}>
          {pct >= 99 ? 'DONE!' : '20% HEAD START'}
        </div>
      </SafeStage>
    </PaperGridBackdrop>
  );
};

const StreetRevealScene: React.FC = () => (
  <ParallaxRig
    backgroundColor={BRAND.tealDark}
    layers={[
      {src: 'plates/coffee_sky_color.png', z: 4.0, label: 'SUNLIT SKY (COLOR)', tint: '#0F4C5C', accent: BRAND.amber, transparent: false},
      {src: 'plates/coffee_cart_mid.png', z: 1.6, label: "ATE JOY'S COFFEE CART", tint: 'rgba(15,118,110,0.45)', accent: BRAND.cream},
      {src: 'plates/coffee_street_fg.png', z: 1.1, label: 'FG STREET CURB / CUPS', tint: 'rgba(11,19,21,0.35)', accent: BRAND.amber},
    ]}
    drifting={[
      {src: 'cutouts/steam_01.png', label: 'STEAM 1', speedX: 1.2, y: 640, width: 220, height: 150, opacity: 0.5},
      {src: 'cutouts/cloud_01.png', label: 'CLOUD 1', speedX: 0.65, y: 310, width: 320, height: 130, opacity: 0.55},
    ]}
    keyframes={[
      {frame: 0, x: -30, y: 0, zoom: 1.0},
      {frame: 90, x: 24, y: -16, zoom: 1.09},
    ]}
  >
    <SafeStage>
      <SlamIn startFrame={10} variant="keyword" color={BRAND.cream}>
        KAPE CART NI ATE JOY
      </SlamIn>
    </SafeStage>
  </ParallaxRig>
);

const ShopSkitScene: React.FC<{lines: LineTiming[]}> = ({lines}) => {
  const frame = useCurrentFrame();
  // MatchCut 1.5 s (45 frames) B-roll insert at ~39.5 s (local frame 165..210)
  const showWashClip = frame >= 165 && frame < 210;

  return (
    <ParallaxRig
      backgroundColor={BRAND.tealDark}
      layers={[
        {src: 'plates/coffee_sky_color.png', z: 4.0, label: 'COFFEE SKY', tint: '#123A42', accent: BRAND.amber, transparent: false},
        {src: 'plates/coffee_cart_mid.png', z: 1.8, label: 'COFFEE CART', tint: 'rgba(15,118,110,0.42)', accent: BRAND.cream},
      ]}
      drifting={[
        {src: 'cutouts/steam_01.png', label: 'STEAM', speedX: 0.9, y: 580, width: 210, height: 140, opacity: 0.45},
      ]}
      keyframes={[
        {frame: 0, x: 0, y: 0, zoom: 1.0},
        {frame: 180, x: 18, y: -10, zoom: 1.06},
        {frame: 360, x: -12, y: -14, zoom: 1.03},
      ]}
    >
      <SafeStage style={{justifyContent: 'space-between', paddingTop: 12}}>
        {/* Top counter badge */}
        <div
          style={{
            ...contrastBoxStyle('12px 26px'),
            border: `3px solid ${frame > 240 ? BRAND.stampRed : BRAND.amber}`,
          }}
        >
          <span
            style={{
              fontFamily: FONTS.display,
              fontSize: 64,
              fontWeight: 800,
              color: frame > 240 ? BRAND.amber : BRAND.cream,
              fontVariantNumeric: 'tabular-nums',
            }}
          >
            {frame > 240 ? '9/10 → 0/10' : '9/10 STAMPS'}
          </span>
        </div>

        {/* Two talking puppets positioned clear of right icon rail */}
        <div
          style={{
            width: '100%',
            display: 'flex',
            justifyContent: 'space-around',
            alignItems: 'flex-end',
            paddingRight: 110, // stay clear of iconRail x=860
          }}
        >
          <PuppetRig
            character="bea"
            name="BEA"
            lines={lines}
            expression={frame > 210 ? 'worried' : 'happy'}
            scale={0.76}
            emphasisFrames={[18, 250]}
          />
          <PuppetRig
            character="joy"
            name="ATE JOY"
            lines={lines}
            expression={frame > 180 ? 'shocked' : 'neutral'}
            flipX
            scale={0.76}
            emphasisFrames={[180, 290]}
          />
        </div>
      </SafeStage>

      {showWashClip && (
        <AbsoluteFill style={{backgroundColor: 'rgba(11,19,21,0.55)', alignItems: 'center', justifyContent: 'center', zIndex: 40}}>
          <SafeClip
            src="clips/wash.mp4"
            label="CUP WASH · MATCH CUT"
            style={{width: 720, height: 680, marginBottom: 320}}
          />
        </AbsoluteFill>
      )}
    </ParallaxRig>
  );
};

const ThreeCardsScene: React.FC = () => {
  const frame = useCurrentFrame();
  // 5 s total (150 frames): 3 cards ~1.67 s (50 frames) each with whip-pan offset
  const idx = frame < 50 ? 0 : frame < 100 ? 1 : 2;
  const local = frame % 50;
  const panT = easeOutBack(clampedProgress(local, 0, 8), 1.35);
  const items = [
    {word: 'NAWALA', sub: 'Naiwan sa ibang bag', color: BRAND.amber},
    {word: 'NABASA', sub: 'Ulan o natapon kape', color: BRAND.tealLight},
    {word: 'NAPEKE', sub: 'Pareho ang stamp ink', color: BRAND.cream},
  ];
  const cur = items[idx];
  const tx = (1 - panT) * 380;

  return (
    <PaperGridBackdrop>
      <SafeStage style={{gap: 24, paddingRight: 110}}>
        <div
          style={{
            transform: `translateX(${tx.toFixed(1)}px) rotate(${idx % 2 === 0 ? -3 : 3}deg)`,
            backgroundColor: BRAND.dark,
            border: `6px solid ${cur.color}`,
            borderRadius: 32,
            padding: '48px 36px',
            width: 600,
            textAlign: 'center',
            boxShadow: '0 22px 0 rgba(11, 19, 21, 0.25)',
          }}
        >
          <StampIn startFrame={idx * 50 + 4} color={BRAND.stampRed} borderColor={BRAND.stampRed}>
            {cur.word}
          </StampIn>
          <div style={{...TYPE.label, fontSize: 44, color: BRAND.text, marginTop: 28}}>
            {cur.sub}
          </div>
        </div>
      </SafeStage>
    </PaperGridBackdrop>
  );
};

const AppScreensScene: React.FC = () => {
  const frame = useCurrentFrame();
  // 13 s (390 frames) cycling 3 real screens
  const stage = frame < 130 ? 0 : frame < 260 ? 1 : 2;
  const screens = [
    {src: 'ui/stamp_card.png', label: 'REAL UI:\nSTAMP CARD'},
    {src: 'ui/welcome_stamp.png', label: 'REAL UI:\nWELCOME STAMP'},
    {src: 'ui/push_9_of_10.png', label: 'PUSH:\n"+1 stamp, 9 of 10"'},
  ];
  const cur = screens[stage];
  const screenZoom = 1 + 0.045 * easeInOutCubic(clampedProgress(frame % 130, 0, 125));

  return (
    <AbsoluteFill style={{backgroundColor: BRAND.dark}}>
      <SafeStage style={{justifyContent: 'flex-start', paddingTop: 6, gap: 14, paddingRight: 96}}>
        <div style={{...TYPE.label, fontSize: 40, color: BRAND.amber, textAlign: 'center'}}>
          {stage === 0 ? 'DIGITAL STAMP CARD' : stage === 1 ? '2 WELCOME STAMPS' : '+1 STAMP · 9 OF 10'}
        </div>
        <div style={{transform: `scale(${screenZoom.toFixed(4)})`}}>
          <PhoneFrame
            src={cur.src}
            label={cur.label}
            startFrame={stage * 130}
            width={430}
            height={630}
            tap={{x: 0.5, y: 0.62, atFrame: stage * 130 + 36}}
          />
        </div>
      </SafeStage>
    </AbsoluteFill>
  );
};

const OwnerDashboardScene: React.FC = () => {
  const frame = useCurrentFrame();
  const stage = frame < 90 ? 0 : frame < 165 ? 1 : 2;
  const screens = [
    {src: 'ui/owner_dashboard.png', label: 'REAL UI:\nOWNER DASHBOARD', chip: 'DASHBOARD'},
    {src: 'ui/members_almost.png', label: 'FILTER:\nALMOST (8–9/10)', chip: 'ALMOST'},
    {src: 'ui/members_quiet.png', label: 'FILTER:\nQUIET (INACTIVE)', chip: 'QUIET'},
  ];
  const cur = screens[stage];
  const localSpan = stage === 0 ? 90 : 75;
  const localStart = stage === 0 ? 0 : stage === 1 ? 90 : 165;
  const screenZoom = 1 + 0.04 * easeInOutCubic(clampedProgress(frame, localStart, localSpan));

  return (
    <AbsoluteFill style={{backgroundColor: BRAND.surface}}>
      <SafeStage style={{justifyContent: 'flex-start', paddingTop: 6, gap: 16, paddingRight: 96}}>
        <div style={{display: 'flex', gap: 14}}>
          {['DASHBOARD', 'ALMOST', 'QUIET'].map((chip, i) => (
            <div
              key={chip}
              style={{
                fontFamily: FONTS.ui,
                fontSize: 30,
                fontWeight: 800,
                padding: '8px 20px',
                borderRadius: 999,
                backgroundColor: i === stage ? BRAND.amber : BRAND.dark,
                color: i === stage ? BRAND.dark : BRAND.textMuted,
                border: `2px solid ${i === stage ? BRAND.amber : BRAND.teal}`,
              }}
            >
              {chip}
            </div>
          ))}
        </div>
        <div style={{transform: `scale(${screenZoom.toFixed(4)})`}}>
          <PhoneFrame
            src={cur.src}
            label={cur.label}
            startFrame={0}
            width={430}
            height={610}
            tap={{x: iToTapX(stage), y: 0.24, atFrame: stage === 0 ? 30 : stage === 1 ? 105 : 180}}
          />
        </div>
      </SafeStage>
    </AbsoluteFill>
  );
};

const iToTapX = (stage: number) => (stage === 0 ? 0.5 : stage === 1 ? 0.35 : 0.7);

const SkitCallbackScene: React.FC<{lines: LineTiming[]}> = ({lines}) => {
  const frame = useCurrentFrame();
  // 7 s (210 frames): callback skit + push + 1.5 s handoff clip
  const showPush = frame >= 60 && frame < 145;
  const showHandoff = frame >= 150 && frame < 195;

  return (
    <ParallaxRig
      backgroundColor={BRAND.tealDark}
      layers={[
        {src: 'plates/coffee_sky_color.png', z: 4.0, label: 'COFFEE SKY', tint: '#0F4C5C', accent: BRAND.amber, transparent: false},
        {src: 'plates/coffee_cart_mid.png', z: 1.6, label: 'COFFEE CART', tint: 'rgba(15,118,110,0.45)', accent: BRAND.cream},
      ]}
      keyframes={[
        {frame: 0, x: 0, y: 0, zoom: 1.0},
        {frame: 210, x: 16, y: -14, zoom: 1.07},
      ]}
    >
      <SafeStage style={{justifyContent: 'space-between', paddingTop: 12}}>
        <SlamIn startFrame={4} variant="keyword" color={BRAND.amber}>
          10/10!
        </SlamIn>

        <div
          style={{
            width: '100%',
            display: 'flex',
            justifyContent: 'space-around',
            alignItems: 'flex-end',
            paddingRight: 110,
          }}
        >
          <PuppetRig character="bea" name="BEA" lines={lines} expression="excited" scale={0.76} emphasisFrames={[10, 70]} />
          <PuppetRig character="joy" name="ATE JOY" lines={lines} expression="happy" flipX scale={0.76} emphasisFrames={[16, 120]} />
        </div>
      </SafeStage>

      {showPush && (
        <div
          style={{
            position: 'absolute',
            top: SAFE.top + 104,
            left: SAFE.left + 12,
            width: 680,
            ...contrastBoxStyle('14px 22px'),
            border: `4px solid ${BRAND.amber}`,
            zIndex: 50,
            display: 'flex',
            alignItems: 'center',
            gap: 16,
          }}
        >
          <span style={{fontSize: 48}}>☕</span>
          <div>
            <div style={{fontFamily: FONTS.ui, fontSize: 28, fontWeight: 800, color: BRAND.amber}}>
              SMART APP PH
            </div>
            <div style={{fontFamily: FONTS.ui, fontSize: 38, fontWeight: 800, color: BRAND.text}}>
              Your free Iced Latte is ready
            </div>
          </div>
        </div>
      )}

      {showHandoff && (
        <AbsoluteFill style={{backgroundColor: 'rgba(11,19,21,0.5)', alignItems: 'center', justifyContent: 'center', zIndex: 60}}>
          <SafeClip
            src="clips/handoff.mp4"
            label="ICED LATTE HANDOFF · 1.5s"
            style={{width: 720, height: 640, marginBottom: 320}}
          />
        </AbsoluteFill>
      )}
    </ParallaxRig>
  );
};

const CTAScene: React.FC = () => (
  <AbsoluteFill style={{backgroundColor: BRAND.dark}}>
    <SafeStage style={{gap: 18, justifyContent: 'center', paddingRight: 100}}>
      <div style={{width: 320, height: 90}}>
        <SafeImage
          src="cutouts/smartapp_logo.png"
          label="SMART APP PH LOGO"
          accent={BRAND.amber}
          tint={BRAND.surface}
          style={{width: '100%', height: '100%', borderRadius: 24}}
        />
      </div>
      <CommentCTA startFrame={8} />
      <CountUp to={14} suffix=" DAYS FREE" startFrame={30} durationFrames={20} fontSize={58} color={BRAND.tealLight} />
    </SafeStage>
  </AbsoluteFill>
);

const renderBeat = (beat: BeatTiming, durationFrames: number, lines: LineTiming[]) => {
  switch (beat.scene) {
    case 'hook':
      return <HookSlapScene durationFrames={durationFrames} />;
    case 'psychology':
      return <PsychologyScene />;
    case 'teaser':
      return <TeaserScene />;
    case 'carwash_study':
      return <CarwashStudyScene />;
    case 'two_cards':
      return <TwoCardsScene />;
    case 'bar_compare':
      return <BarCompareScene />;
    case 'endowed_progress':
      return <EndowedProgressScene lines={lines} />;
    case 'street_reveal':
      return <StreetRevealScene />;
    case 'shop_skit':
      return <ShopSkitScene lines={lines} />;
    case 'three_cards':
      return <ThreeCardsScene />;
    case 'app_screens':
      return <AppScreensScene />;
    case 'owner_dashboard':
      return <OwnerDashboardScene />;
    case 'skit_callback':
      return <SkitCallbackScene lines={lines} />;
    case 'cta':
      return <CTAScene />;
    case 'loop_end':
      return <HookSlapScene isLoopEnd durationFrames={durationFrames} />;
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

export const calculateStampStoryMetadata = async ({
  props,
}: {
  props: StampStoryProps;
}) => {
  const fps = props.timings?.fps || VIDEO.fps;
  const beats = props.timings?.beats ?? [];
  const totalSec = beats.length > 0 ? Math.max(...beats.map((b) => b.end)) : 0;
  const computed = totalSec > 0 ? Math.round(totalSec * fps) : VIDEO.fallbackDurationFrames;
  const durationInFrames = Math.min(VIDEO.maxDurationFrames, Math.max(1, computed));
  return {
    fps,
    durationInFrames,
    width: VIDEO.width,
    height: VIDEO.height,
  };
};

export const StampStory: React.FC<StampStoryProps> = ({showSafeZone, profile, timings}) => {
  const {fps} = useVideoConfig();

  return (
    <AbsoluteFill style={{backgroundColor: BRAND.dark}}>
      {timings.beats.map((beat) => {
        const from = Math.round(beat.start * fps);
        const durationInFrames = Math.max(1, Math.round((beat.end - beat.start) * fps));
        return (
          <Sequence key={beat.id} from={from} durationInFrames={durationInFrames} name={`${beat.id} ${beat.scene}`}>
            <TransitionEnvelope type={beat.transitionIn} beatStartFrame={0}>
              {renderBeat(beat, durationInFrames, timings.lines)}
            </TransitionEnvelope>
          </Sequence>
        );
      })}

      {/* Word-level Taglish captions anchored at y = 1248 */}
      <CaptionTrack lines={timings.lines} />

      {/* Audio: VO (1.0), ducked music (0.12/0.30, 6-frame ramps), per-beat SFX */}
      <SfxTrack timings={timings} />

      {/* Studio-only Safe Zone guide — strictly suppressed in final renders */}
      <SafeZoneOverlay showSafeZone={showSafeZone} profile={profile} />
    </AbsoluteFill>
  );
};

