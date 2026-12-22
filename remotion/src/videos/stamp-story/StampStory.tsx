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
import {AppStampCard} from './components/AppStampCard';
import {CaptionTrack} from './components/CaptionTrack';
import {CommentCTA} from './components/CommentCTA';
import {BarCompare, CitationTag} from './components/DataBits';
import {MarkerSweep, SlamIn, StampIn} from './components/KineticText';
import {PhoneFrame} from './components/PhoneFrame';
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

/* ----------------------------------------------------------- talking busts */

type Who = 'bea' | 'joy';
const MOUTHS = ['A', 'E', 'O', 'A', 'MB'];

/** Character bust: lip flaps through mouth heads while their line plays, expression faces otherwise. */
const Bust: React.FC<{
  who: Who;
  lines: LineTiming[];
  beatStart: number;
  faces: {from: number; face: string}[];
  x: number;
  y: number;
  width: number;
  flip?: boolean;
  enterAt?: number;
}> = ({who, lines, beatStart, faces, x, y, width, flip = false, enterAt = 0}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = beatStart + frame / fps;
  const line = lines.find((l) => l.speaker === who && t >= l.start - 0.05 && t <= l.end + 0.05);
  let file: string;
  if (line) {
    const wi = line.words.findIndex((w) => t >= w.start && t < w.end);
    file =
      wi >= 0
        ? `cutouts/${who}/head_mouth_${MOUTHS[(wi + Math.floor(frame / 3)) % MOUTHS.length]}.png`
        : `cutouts/${who}/head_mouth_closed.png`;
  } else {
    const active = [...faces].reverse().find((f) => t >= f.from) ?? faces[0];
    file = `cutouts/${who}/${active.face}.png`;
  }
  const talking = Boolean(line);
  const s = spring({frame: frame - enterAt, fps, config: {damping: 12, stiffness: 140}});
  const enterX = interpolate(s, [0, 1], [flip ? 700 : -700, 0]);
  const bob = talking ? Math.sin(frame / 2.2) * 5 : Math.sin(frame / 16) * 3;
  const scale = talking ? 1.05 : 0.97;
  return (
    <div
      style={{
        position: 'absolute',
        left: x,
        top: y,
        width,
        height: width * 1.2,
        transform: `translate(${enterX.toFixed(1)}px, ${bob.toFixed(1)}px) scale(${scale})`,
        transformOrigin: 'center bottom',
        filter: talking ? 'drop-shadow(0 18px 20px rgba(0,0,0,0.35))' : 'brightness(0.9) drop-shadow(0 10px 14px rgba(0,0,0,0.25))',
      }}
    >
      <Img
        src={src(file)}
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'contain',
          objectPosition: 'center bottom',
          transform: flip ? 'scaleX(-1)' : undefined,
        }}
      />
      <div
        style={{
          position: 'absolute',
          left: '50%',
          bottom: -22,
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
        }}
      >
        {who === 'bea' ? 'BEA' : 'ATE JOY'}
      </div>
    </div>
  );
};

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

/** B03: preview of the payoff: the app card fills up. */
const TeaserScene: React.FC<SceneProps> = () => {
  const frame = useCurrentFrame();
  const stamps = frame < 20 ? 2 : Math.min(9, 2 + Math.floor((frame - 20) / 7));
  return (
    <AbsoluteFill style={{backgroundColor: BRAND.surface}}>
      <SafeStage style={{justifyContent: 'flex-start', paddingTop: 10, gap: 22, paddingRight: 60}}>
        <Tag at={0} bg={BRAND.tealLight}>
          SA DULO: PARA SA TINDAHAN MO
        </Tag>
        <PhoneFrame startFrame={0} width={580} height={780}>
          <div style={{padding: 26, width: '100%'}}>
            <AppStampCard stamps={stamps} total={10} shopName="Tasa ni Joy" rewardLabel="Free Iced Latte" />
          </div>
        </PhoneFrame>
      </SafeStage>
    </AbsoluteFill>
  );
};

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
        <div style={{transform: 'scale(1.75)', margin: '150px 0'}}>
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

/** Coffee street set: golden plate, the cart, clouds and steam. */
const StreetSet: React.FC<{cartAt?: number; children?: React.ReactNode; dim?: number}> = ({cartAt = 0, children, dim = 0}) => (
  <AbsoluteFill>
    <Plate file="plates/street_golden.jpg" zoomTo={1.06} panY={-10} dim={dim} />
    <Drift file="cutouts/fx/cloud_02.png" y={300} width={300} speed={0.35} startX={-80} opacity={0.85} />
    <Drift file="cutouts/fx/cloud_04.png" y={420} width={170} speed={0.25} startX={640} opacity={0.85} />
    <Cutout file="cutouts/coffee_cart.png" at={cartAt} width={720} x={200} y={560} from="right" float={0} />
    <Drift file="cutouts/fx/steam_02.png" y={700} width={60} speed={0} startX={620} opacity={0.75} />
    {children}
  </AbsoluteFill>
);

/** B08: we move to the street corner. */
const StreetRevealScene: React.FC<SceneProps> = () => (
  <StreetSet cartAt={6}>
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

/** B09: the laundry skit. */
const ShopSkitScene: React.FC<SceneProps> = ({beatStart, lines, durationFrames}) => {
  const frame = useCurrentFrame();
  const fWash = cueFrame('nilabhan', beatStart) - 6;
  const fWashEnd = Math.min(durationFrames, fWash + 60);
  const fZero = cueFrame('zero', beatStart);
  const fBulsa = cueFrame('bulsa', beatStart);
  return (
    <AbsoluteFill>
      <StreetSet dim={0.15}>
        <Cutout file="cutouts/props/card_paper_soggy.png" at={fBulsa} width={300} x={70} y={430} rotate={-10} />
        <Bust
          who="bea"
          lines={lines}
          beatStart={beatStart}
          x={40}
          y={640}
          width={440}
          faces={[
            {from: 0, face: 'face_laugh'},
            {from: CUES.bulsa - 0.2, face: 'face_worried'},
            {from: CUES.washEnd, face: 'face_tired'},
          ]}
        />
        <Bust
          who="joy"
          lines={lines}
          beatStart={beatStart}
          x={420}
          y={640}
          width={420}
          flip
          enterAt={4}
          faces={[
            {from: 0, face: 'face_smile'},
            {from: CUES.washEnd, face: 'face_laugh'},
            {from: CUES.zero + 0.6, face: 'face_sympathetic'},
          ]}
        />
        <SafeStage style={{justifyContent: 'flex-start', paddingTop: 0}}>
          <Tag at={0}>9/10 NA SI BEA</Tag>
        </SafeStage>
        {frame >= fZero && (
          <div style={{position: 'absolute', top: SAFE.top + 90, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
            <StampIn startFrame={fZero} color={BRAND.stampRed} borderColor={BRAND.stampRed}>
              BALIK SA ZERO
            </StampIn>
          </div>
        )}
      </StreetSet>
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
          <PaperCard width={760} soggy stamped={4} />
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

/** B11: the card lives on the phone, welcome stamp, endowed progress built in. */
const AppScreensScene: React.FC<SceneProps> = ({beatStart}) => {
  const frame = useCurrentFrame();
  const fWelcome = cueFrame('welcome', beatStart);
  const fTrick = cueFrame('trick', beatStart);
  const stamps = frame < fWelcome ? 0 : frame < fTrick ? 1 : 2;
  return (
    <AbsoluteFill style={{background: `linear-gradient(170deg, ${BRAND.tealDark} 0%, ${BRAND.dark} 100%)`}}>
      <Drift file="cutouts/fx/sparkle_03.png" y={420} width={90} speed={0.3} startX={90} />
      <Drift file="cutouts/fx/sparkle_04.png" y={900} width={90} speed={-0.25} startX={780} />
      <SafeStage style={{justifyContent: 'flex-start', paddingTop: 4, gap: 18, paddingRight: 60}}>
        <Tag at={0}>SMART APP PH</Tag>
        <PhoneFrame startFrame={0} width={570} height={720}>
          <div style={{padding: 22, width: '100%', display: 'flex', flexDirection: 'column', gap: 18}}>
            <AppStampCard stamps={stamps} total={10} shopName="Tasa ni Joy" rewardLabel="Free Iced Latte" />
            {frame >= fWelcome && (
              <div
                style={{
                  ...contrastBoxStyle('12px 16px'),
                  border: `3px solid ${BRAND.amber}`,
                  fontFamily: FONTS.ui,
                  fontWeight: 800,
                  fontSize: 28,
                  color: BRAND.amber,
                  textAlign: 'center',
                }}
              >
                Welcome stamp! +1
              </div>
            )}
          </div>
        </PhoneFrame>
        <Tag at={fTrick} bg={BRAND.cream}>
          ENDOWED PROGRESS: BUILT-IN
        </Tag>
      </SafeStage>
    </AbsoluteFill>
  );
};

/** B12: push notification, 9 of 10. */
const PushScene: React.FC<SceneProps> = ({beatStart}) => {
  const frame = useCurrentFrame();
  const fPush = cueFrame('push', beatStart);
  const fIsa = cueFrame('isa', beatStart);
  const drop = easeOutBack(clampedProgress(frame, fPush, 10), 1.4);
  return (
    <AbsoluteFill style={{background: `linear-gradient(170deg, ${BRAND.surface} 0%, ${BRAND.dark} 100%)`}}>
      <SafeStage style={{justifyContent: 'flex-start', paddingTop: 0, gap: 20, paddingRight: 40}}>
        <div style={{height: 150, width: 800, position: 'relative'}}>
          {frame >= fPush && (
            <div
              style={{
                position: 'absolute',
                inset: 0,
                ...contrastBoxStyle('18px 24px'),
                border: `4px solid ${BRAND.amber}`,
                transform: `translateY(${((1 - drop) * -260).toFixed(1)}px)`,
                display: 'flex',
                alignItems: 'center',
                gap: 18,
              }}
            >
              <Img src={src('cutouts/props/cup_stamp_01.png')} style={{width: 90}} />
              <div>
                <div style={{fontFamily: FONTS.ui, fontSize: 28, fontWeight: 800, color: BRAND.amber}}>SMART APP PH · Tasa ni Joy</div>
                <div style={{fontFamily: FONTS.ui, fontSize: 38, fontWeight: 800, color: BRAND.text}}>Order done · +1 stamp, 9 of 10</div>
              </div>
            </div>
          )}
        </div>
        <PhoneFrame startFrame={0} width={520} height={560}>
          <div style={{padding: 20, width: '100%'}}>
            <AppStampCard stamps={frame < fPush ? 8 : 9} total={10} shopName="Tasa ni Joy" rewardLabel="Free Iced Latte" />
          </div>
        </PhoneFrame>
        <Headline at={fIsa} size={110} color={BRAND.amber} rotate={-3}>
          ISA NA LANG!
        </Headline>
      </SafeStage>
    </AbsoluteFill>
  );
};

/** B13: payoff, 10/10 and the free latte. */
const CONFETTI = ['confetti_01', 'confetti_02', 'confetti_03', 'confetti_04', 'confetti_05', 'confetti_06'];
const PayoffScene: React.FC<SceneProps> = ({beatStart, lines, durationFrames}) => {
  const fTen = cueFrame('ten', beatStart);
  const fHand = cueFrame('handoff', beatStart);
  const fHandEnd = Math.min(durationFrames, cueFrame('handoffEnd', beatStart));
  return (
    <AbsoluteFill>
      <StreetSet>
        <Bust who="bea" lines={lines} beatStart={beatStart} x={40} y={640} width={440} faces={[{from: 0, face: 'face_laugh'}]} />
        <Bust who="joy" lines={lines} beatStart={beatStart} x={420} y={640} width={420} flip faces={[{from: 0, face: 'face_laugh'}]} />
        {CONFETTI.map((c, i) => (
          <Cutout
            key={c}
            file={`cutouts/fx/${c}.png`}
            at={fTen + i * 2}
            width={90 + (i % 3) * 20}
            x={80 + i * 130}
            y={450 + (i % 2) * 110}
            from="drop"
            rotate={i * 23}
          />
        ))}
        <SafeStage style={{justifyContent: 'flex-start', paddingTop: 20}}>
          <Headline at={fTen} size={150} color={BRAND.amber}>
            10/10!
          </Headline>
        </SafeStage>
      </StreetSet>
      <ClipInsert file="clips/handoff.mp4" from={fHand} to={fHandEnd} label="LIBRENG ICED LATTE" />
    </AbsoluteFill>
  );
};

/** B14: owner view: who is almost there and who went quiet. */
const MEMBERS = [
  {name: 'Bea', stamps: 9, group: 'almost'},
  {name: 'Marco', stamps: 8, group: 'almost'},
  {name: 'Liza', stamps: 9, group: 'almost'},
  {name: 'Paolo', stamps: 3, group: 'quiet'},
  {name: 'Jen', stamps: 5, group: 'quiet'},
];
const OwnerScene: React.FC<SceneProps> = ({beatStart}) => {
  const frame = useCurrentFrame();
  const fAlmost = cueFrame('almost', beatStart);
  const fQuiet = cueFrame('quiet', beatStart);
  const tab = frame < fQuiet ? 'almost' : 'quiet';
  const shown = frame >= fAlmost;
  return (
    <AbsoluteFill style={{background: `linear-gradient(170deg, ${BRAND.tealDark} 0%, ${BRAND.dark} 100%)`}}>
      <Cutout file="cutouts/joy/face_smile.png" at={2} width={220} x={700} y={330} rotate={5} />
      <SafeStage style={{justifyContent: 'flex-start', paddingTop: 10, gap: 18, paddingRight: 60}}>
        <Tag at={0} bg={BRAND.tealLight}>
          VIEW NI ATE JOY: MEMBERS
        </Tag>
        <PhoneFrame startFrame={0} width={570} height={760}>
          <div style={{padding: 24, width: '100%', display: 'flex', flexDirection: 'column', gap: 16}}>
            <div style={{display: 'flex', gap: 10}}>
              {(['almost', 'quiet'] as const).map((k) => (
                <div
                  key={k}
                  style={{
                    fontFamily: FONTS.ui,
                    fontWeight: 800,
                    fontSize: 26,
                    padding: '8px 18px',
                    borderRadius: 999,
                    backgroundColor: tab === k && shown ? BRAND.amber : BRAND.surfaceAlt,
                    color: tab === k && shown ? BRAND.dark : BRAND.textMuted,
                  }}
                >
                  {k === 'almost' ? 'Almost' : 'Quiet'}
                </div>
              ))}
            </div>
            {MEMBERS.filter((m) => m.group === tab).map((m, i) => (
              <div
                key={m.name}
                style={{
                  display: 'flex',
                  justifyContent: 'space-between',
                  alignItems: 'center',
                  backgroundColor: BRAND.surfaceAlt,
                  borderRadius: 18,
                  padding: '14px 18px',
                  opacity: clampedProgress(frame, (tab === 'almost' ? 4 : fQuiet) + i * 4, 6),
                }}
              >
                <span style={{fontFamily: FONTS.ui, fontWeight: 800, fontSize: 30, color: BRAND.text}}>{m.name}</span>
                <span style={{fontFamily: FONTS.ui, fontWeight: 800, fontSize: 24, color: tab === 'almost' ? BRAND.amber : BRAND.textMuted}}>
                  {tab === 'almost' ? `${m.stamps}/10` : 'No order in 30 days'}
                </span>
              </div>
            ))}
          </div>
        </PhoneFrame>
      </SafeStage>
    </AbsoluteFill>
  );
};

/** B15: call to action. */
const CTAScene: React.FC<SceneProps> = ({beatStart}) => {
  const frame = useCurrentFrame();
  const fComment = cueFrame('comment', beatStart);
  const f14 = cueFrame('days14', beatStart);
  return (
    <AbsoluteFill style={{backgroundColor: BRAND.dark}}>
      <Drift file="cutouts/fx/sparkle_01.png" y={1020} width={100} speed={0.3} startX={90} />
      <Drift file="cutouts/fx/sparkle_02.png" y={1000} width={110} speed={-0.2} startX={700} />
      <SafeStage style={{gap: 18, paddingRight: 90, justifyContent: 'flex-start', paddingTop: 20}}>
        <Headline at={0} size={92} color={BRAND.cream}>
          GUSTO MO NITO
          <br />
          SA TINDAHAN MO?
        </Headline>
        <div style={{transform: 'scale(1.15)', margin: '20px 0'}}>
          <CommentCTA startFrame={Math.max(0, fComment - 4)} />
        </div>
        <Headline at={f14} size={84} color={BRAND.tealLight}>
          14 DAYS FREE
        </Headline>
      </SafeStage>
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
