import React from 'react';
import { AbsoluteFill, staticFile, useCurrentFrame } from 'remotion';
import { ASSET, CROP, FONT_INTER, Phone3D, SystemPill } from './components/Chrome';
import { RebuiltLockScreen } from './components/RebuiltScreens';

const P2 = (name: string) => staticFile(`paper-v2/${name}`);

// ── Shared V2 Caption Pill (exact locked words, white on dark pill near y=1545) ──
const CaptionV2: React.FC<{ text: string }> = ({ text }) => (
  <div
    style={{
      position: 'absolute',
      top: 1518,
      left: 56,
      right: 98,
      display: 'flex',
      justifyContent: 'center',
      zIndex: 90,
    }}
  >
    <div
      style={{
        backgroundColor: 'rgba(12, 16, 26, 0.96)',
        color: '#FFFFFF',
        padding: '18px 34px',
        borderRadius: 999,
        border: '2.5px solid rgba(255,255,255,0.22)',
        boxShadow: '0 16px 34px rgba(0,0,0,0.48)',
        fontFamily: FONT_INTER,
        fontWeight: 800,
        fontSize: 38,
        lineHeight: 1.15,
        letterSpacing: '-0.02em',
        textAlign: 'center',
        whiteSpace: 'nowrap',
      }}
    >
      {text}
    </div>
  </div>
);

// ── Real Skia torn yellow strip with crisp black Inter ExtraBold (max 2 lines) ──
const TornYellowStrip: React.FC<{
  bgName: string;
  lines: [string] | [string, string];
  fontSize?: number;
  style?: React.CSSProperties;
}> = ({ bgName, lines, fontSize = 54, style }) => (
  <div style={{ position: 'absolute', zIndex: 75, ...style }}>
    <img src={P2(bgName)} alt="" style={{ width: '100%', display: 'block', filter: 'drop-shadow(0 16px 26px rgba(0,0,0,0.34))' }} />
    <div
      style={{
        position: 'absolute',
        inset: '14% 10%',
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center',
        justifyContent: 'center',
      }}
    >
      {lines.map((ln, i) => (
        <div
          key={i}
          style={{
            fontFamily: FONT_INTER,
            fontWeight: 800,
            fontSize,
            lineHeight: 1.0,
            letterSpacing: '-0.03em',
            color: '#0A0D14',
            whiteSpace: 'nowrap',
          }}
        >
          {ln}
        </div>
      ))}
    </div>
  </div>
);

// ── Enlarged pulled-out iOS notification card (ultra-readable at phone size!) ──
const PulledAlertCard: React.FC<{
  iconRel: string;
  title: string;
  body: string;
  style?: React.CSSProperties;
}> = ({ iconRel, title, body, style }) => (
  <div
    style={{
      position: 'absolute',
      backgroundColor: '#FFFFFF',
      borderRadius: 28,
      padding: '22px 26px',
      display: 'flex',
      alignItems: 'flex-start',
      gap: 18,
      border: '4px solid rgba(255,255,255,0.98)',
      boxShadow: '0 26px 56px rgba(0, 12, 36, 0.44), 0 0 0 4px rgba(255, 214, 10, 0.90)',
      fontFamily: FONT_INTER,
      zIndex: 70,
      ...style,
    }}
  >
    <img
      src={ASSET(iconRel)}
      alt=""
      style={{
        width: 72,
        height: 72,
        borderRadius: 18,
        objectFit: 'cover',
        flexShrink: 0,
        border: '2px solid rgba(0,0,0,0.08)',
        boxShadow: '0 4px 12px rgba(0,0,0,0.14)',
      }}
    />
    <div style={{ flex: 1, minWidth: 0 }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 10 }}>
        <div style={{ fontWeight: 900, fontSize: 30, lineHeight: 1.16, color: '#0B1324' }}>{title}</div>
        <span style={{ fontWeight: 600, fontSize: 22, color: '#64748B', flexShrink: 0, marginTop: 2 }}>now</span>
      </div>
      <div style={{ fontWeight: 600, fontSize: 26, lineHeight: 1.24, color: '#334155', marginTop: 8 }}>{body}</div>
    </div>
  </div>
);

// ═════════════════════════════════════════════════════════════════════════════
// SCENE 1 — Low-Angle Desk Chaos (Ate Joy buried behind ledger + crashing real gallon)
// ═════════════════════════════════════════════════════════════════════════════
export const Scene01V2: React.FC = () => (
  <AbsoluteFill style={{ overflow: 'hidden' }}>
    {/* Depth 1 & 2: Red halftone paper wall + real wooden desk with spilled puddle (fills bottom y=1320..1920!) */}
    <img src={P2('s01_world.png')} alt="" style={{ position: 'absolute', inset: 0, width: 1080, height: 1920 }} />

    {/* Depth 3A: Giant ruled torn spiral order notebook filling the frame behind Ate Joy */}
    <img
      src={P2('s01_giant_notebook.png')}
      alt=""
      style={{
        position: 'absolute',
        left: 36,
        top: 332,
        width: 970,
        transform: 'rotate(-2.2deg)',
        filter: 'drop-shadow(0 26px 42px rgba(0,0,0,0.38))',
        zIndex: 18,
      }}
    />

    {/* Yellow torn strip — upper-left angled, black Inter ExtraBold, 3 words */}
    <TornYellowStrip
      bgName="yellow_strip_s01.png"
      lines={['MANUAL PA RIN?']}
      fontSize={58}
      style={{ left: 32, top: 186, width: 650, transform: 'rotate(-4.5deg)' }}
    />

    {/* Depth 3B: Ate Joy (paper-kit, stressed & writing + ringing phone, real 5-finger hands!) */}
    <img
      src={P2('ate_01_writing.png')}
      alt="Ate Joy stressed writing"
      style={{
        position: 'absolute',
        left: 344,
        top: 716,
        width: 720,
        transform: 'rotate(2deg)',
        zIndex: 35,
      }}
    />

    {/* Depth 4A: HUGE crashing real halftone 5-gallon bottle + paper water splash! */}
    <img
      src={P2('s01_gallon_splash.png')}
      alt="Crashing water gallon"
      style={{
        position: 'absolute',
        left: -82,
        top: 842,
        width: 590,
        transform: 'rotate(-5deg)',
        filter: 'drop-shadow(0 24px 36px rgba(0,0,0,0.40))',
        zIndex: 42,
      }}
    />

    {/* Depth 4B: Close foreground flying torn order slips clipped by edges (unique text!) */}
    <img
      src={P2('s01_fg_slip_a.png')}
      alt=""
      style={{
        position: 'absolute',
        right: -52,
        top: 238,
        width: 340,
        transform: 'rotate(16deg)',
        filter: 'drop-shadow(0 18px 26px rgba(0,0,0,0.36))',
        zIndex: 55,
      }}
    />
    <img
      src={P2('s01_fg_slip_b.png')}
      alt=""
      style={{
        position: 'absolute',
        left: -46,
        top: 1648,
        width: 340,
        transform: 'rotate(-14deg)',
        filter: 'drop-shadow(0 18px 26px rgba(0,0,0,0.38))',
        zIndex: 55,
      }}
    />

    {/* Unique wet receipt sticker resting bottom-right on the wooden desk */}
    <div
      style={{
        position: 'absolute',
        right: -36,
        top: 1664,
        width: 320,
        padding: '18px 32px',
        backgroundColor: '#FFF8DC',
        border: '5px solid #FFFFFF',
        borderRadius: 10,
        boxShadow: '0 16px 26px rgba(0,0,0,0.36)',
        transform: 'rotate(8deg)',
        fontFamily: FONT_INTER,
        fontWeight: 900,
        fontSize: 30,
        color: '#B91C1C',
        zIndex: 52,
      }}
    >
      LITO · 5 GAL · ???
    </div>

    <CaptionV2 text="Manual pa rin ba ang workflow mo?" />
  </AbsoluteFill>
);

// ═════════════════════════════════════════════════════════════════════════════
// SCENE 6 — Diagonal Split, Low Street Angle (640 px Owner Phone + Kuya moto!)
// ═════════════════════════════════════════════════════════════════════════════
export const Scene06V2: React.FC = () => (
  <AbsoluteFill style={{ overflow: 'hidden' }}>
    {/* Depth 1 & 2: Navy station + teal doorway + diagonal jagged tear + real asphalt street bottom! */}
    <img src={P2('s06_world.png')} alt="" style={{ position: 'absolute', inset: 0, width: 1080, height: 1920 }} />

    {/* Yellow torn strip angled upper-center */}
    <TornYellowStrip
      bgName="yellow_strip_s06.png"
      lines={['MAY BAGONG ORDER!']}
      fontSize={52}
      style={{ left: 170, top: 186, width: 730, transform: 'rotate(-1.8deg)' }}
    />

    {/* System pills */}
    <SystemPill type="owner" size="md" style={{ position: 'absolute', left: 52, top: 344, zIndex: 72 }} />
    <SystemPill type="customer" size="sm" style={{ position: 'absolute', left: 616, top: 344, zIndex: 72 }} />

    {/* Depth 3A (Right): Customer smiling & waving beside her On the way phone */}
    <img
      src={P2('girl_02_waving.png')}
      alt="Customer smiling and waving"
      style={{
        position: 'absolute',
        left: 614,
        top: 394,
        width: 470,
        zIndex: 28,
      }}
    />

    {/* Right glossy mini-phone showing real 09-order-on-the-way.jpg ("Pay on delivery") */}
    <Phone3D
      width={290}
      tiltX={2}
      tiltY={-12}
      tiltZ={4}
      screenStatusBar={{ bg: '#FFFFFF', dark: true, time: '11:52' }}
      style={{ position: 'absolute', left: 730, top: 750, zIndex: 36 }}
    >
      <img
        src={ASSET('customer/09-order-on-the-way.jpg')}
        alt="Order on the way"
        style={{ width: '100%', height: '100%', objectFit: 'cover', objectPosition: 'top center' }}
      />
    </Phone3D>

    {/* Depth 3B (Left): Excited Ate Joy jumping behind her giant phone */}
    <img
      src={P2('ate_02_shocked.png')}
      alt="Ate Joy excited"
      style={{
        position: 'absolute',
        left: -26,
        top: 382,
        width: 440,
        transform: 'rotate(-4deg)',
        zIndex: 32,
      }}
    />

    {/* MAIN HERO PHONE — 640 px WIDE (exceeds 620 px rule!), thin titanium frame, glossy! */}
    <Phone3D
      width={636}
      tiltX={2}
      tiltY={7}
      tiltZ={-2}
      style={{ position: 'absolute', left: -24, top: 618, zIndex: 38 }}
    >
      <RebuiltLockScreen variant="owner" hideAlert />
    </Phone3D>

    {/* Small real Orders Board peek card overlapping lower-right of left side (desktop 08, NOT 07!) */}
    <div
      style={{
        position: 'absolute',
        left: 22,
        top: 1126,
        width: 472,
        height: 262,
        borderRadius: 16,
        overflow: 'hidden',
        border: '5px solid #FFFFFF',
        boxShadow: '0 18px 34px rgba(0,0,0,0.45)',
        transform: 'rotate(-2deg)',
        zIndex: 52,
      }}
    >
      <img
        src={ASSET('dashboard/08-orders-board-desktop.jpg')}
        alt="Orders board desktop"
        style={{ width: '100%', height: '100%', objectFit: 'cover', objectPosition: 'top left' }}
      />
    </div>

    {/* PULLED-OUT ENLARGED OWNER ALERT (exact app words, super readable even at thumbnail!) */}
    <PulledAlertCard
      iconRel="icons/smart-app-dashboard-icon.png"
      title="New order #022 · ₱120"
      body="Joy · Delivery. Open Orders to accept it."
      style={{ left: 38, top: 742, width: 642, transform: 'rotate(-2deg)' }}
    />

    {/* Compact Customer "On the way" alert card pulled out right */}
    <div
      style={{
        position: 'absolute',
        left: 632,
        top: 944,
        width: 400,
        backgroundColor: '#FFFFFF',
        borderRadius: 20,
        padding: '14px 16px',
        display: 'flex',
        alignItems: 'center',
        gap: 12,
        boxShadow: '0 18px 34px rgba(0,0,0,0.40)',
        border: '3px solid #0C72C4',
        transform: 'rotate(2.5deg)',
        fontFamily: FONT_INTER,
        zIndex: 56,
      }}
    >
      <img src={ASSET('icons/aqualinis-app-icon.png')} alt="" style={{ width: 46, height: 46, borderRadius: 12, flexShrink: 0 }} />
      <div style={{ minWidth: 0 }}>
        <div style={{ fontWeight: 800, fontSize: 18, color: '#0B1324', lineHeight: 1.15 }}>AquaLinis Water</div>
        <div style={{ fontWeight: 700, fontSize: 19, color: '#0C72C4', marginTop: 2 }}>Order #022 is on the way.</div>
      </div>
    </div>

    {/* Depth 4: Kuya on REAL detailed water-delivery motorcycle breaking onto the asphalt street! */}
    <img
      src={P2('kuya_motorcycle.png')}
      alt="Kuya on water delivery motorcycle"
      style={{
        position: 'absolute',
        left: 446,
        top: 1006,
        width: 604,
        transform: 'rotate(-2deg)',
        filter: 'drop-shadow(0 28px 36px rgba(0,0,0,0.52))',
        zIndex: 62,
      }}
    />

    {/* Speed lines on asphalt right behind Kuya */}
    <div style={{ position: 'absolute', left: 378, top: 1472, width: 120, height: 10, borderRadius: 99, backgroundColor: '#FFD60A', transform: 'rotate(-3deg)', zIndex: 58 }} />
    <div style={{ position: 'absolute', left: 342, top: 1496, width: 92, height: 7, borderRadius: 99, backgroundColor: 'rgba(255,255,255,0.75)', transform: 'rotate(-3deg)', zIndex: 58 }} />

    <CaptionV2 text="May notification ka agad." />
  </AbsoluteFill>
);

// ═════════════════════════════════════════════════════════════════════════════
// SCENE 8 — Close Table-Height Kitchen Macro (650 px Suki Phone + Low Gallon!)
// ═════════════════════════════════════════════════════════════════════════════
export const Scene08V2: React.FC = () => (
  <AbsoluteFill style={{ overflow: 'hidden' }}>
    {/* Depth 1 & 2: Sunlit kitchen window + FULL wooden kitchen table & woven runner down to y=1920! */}
    <img src={P2('s08_world.png')} alt="" style={{ position: 'absolute', inset: 0, width: 1080, height: 1920 }} />

    {/* Upper-left background: Owner's real Write news screen (hawak mo) */}
    <SystemPill type="owner" size="sm" style={{ position: 'absolute', left: 46, top: 198, zIndex: 52 }} />
    <div
      style={{
        position: 'absolute',
        left: 38,
        top: 256,
        width: 318,
        height: 430,
        borderRadius: 20,
        overflow: 'hidden',
        border: '5px solid #FFFFFF',
        boxShadow: '0 16px 32px rgba(0,0,0,0.34)',
        transform: 'rotate(-3.5deg)',
        backgroundColor: '#FFFFFF',
        zIndex: 24,
      }}
    >
      <img
        src={ASSET('dashboard/13-write-suki-message.jpg')}
        alt="Write suki message"
        style={{ width: '100%', height: '100%', objectFit: 'cover', objectPosition: 'bottom center' }}
      />
    </div>

    {/* Warm light glow cast from glowing phone onto kitchen table */}
    <div
      style={{
        position: 'absolute',
        left: 330,
        top: 760,
        width: 680,
        height: 480,
        borderRadius: '50%',
        background: 'radial-gradient(circle, rgba(186,230,253,0.48) 0%, transparent 70%)',
        pointerEvents: 'none',
        zIndex: 22,
      }}
    />

    {/* MAIN HERO PHONE — 650 px WIDE (exceeds 620 px rule!), customer lock screen glowing on kitchen table! */}
    <SystemPill type="customer" size="md" style={{ position: 'absolute', left: 492, top: 200, zIndex: 72 }} />
    <Phone3D
      width={650}
      tiltX={4}
      tiltY={-8}
      tiltZ={2}
      style={{ position: 'absolute', left: 374, top: 264, zIndex: 32 }}
    >
      <RebuiltLockScreen variant="customer-suki" hideAlert />
    </Phone3D>

    {/* PULLED-OUT ENLARGED SUKI REMINDER ALERT (exact locked words!) */}
    <PulledAlertCard
      iconRel="icons/aqualinis-app-icon.png"
      title="Suki, paubos na ba ang tubig niyo?"
      body="Isang tap lang ang order. Ihahatid namin sa inyo."
      style={{ left: 356, top: 534, width: 656, transform: 'rotate(1.6deg)' }}
    />

    {/* Yellow torn strip — MID-LEFT (different placement from Scenes 1 & 6!) */}
    <TornYellowStrip
      bgName="yellow_strip_s08.png"
      lines={['10 STAMPS = FREE ICE!']}
      fontSize={44}
      style={{ left: 24, top: 696, width: 618, transform: 'rotate(-2.5deg)' }}
    />

    {/* Depth 4A (Foreground Left, clipped by left edge): HUGE nearly-empty real halftone 5-gallon bottle! */}
    <img
      src={P2('s08_low_gallon.png')}
      alt="Nearly empty 5-gallon water bottle"
      style={{
        position: 'absolute',
        left: -94,
        top: 868,
        width: 486,
        transform: 'rotate(-4deg)',
        filter: 'drop-shadow(0 26px 40px rgba(0,0,0,0.42))',
        zIndex: 44,
      }}
    />

    {/* Strictly cropped REAL 9-of-10 Stamp Card leaning against the gallon */}
    <div
      style={{
        position: 'absolute',
        left: 118,
        top: 1094,
        width: 472,
        backgroundColor: '#FFFFFF',
        borderRadius: 20,
        padding: 10,
        border: '5px solid #FFD60A',
        boxShadow: '0 20px 38px rgba(0,0,0,0.40)',
        transform: 'rotate(-4deg)',
        zIndex: 54,
      }}
    >
      <img
        src={CROP('stamp-card-only.png')}
        alt="Stamp card 9 of 10"
        style={{ width: '100%', display: 'block', borderRadius: 12 }}
      />
    </div>

    {/* Real Tube Ice sticker resting on kitchen table beside stamp card (clear above caption!) */}
    <img
      src={P2('s08_tube_ice_sticker.png')}
      alt="Free Tube Ice prize"
      style={{
        position: 'absolute',
        left: 34,
        top: 1278,
        width: 222,
        transform: 'rotate(-7deg)',
        filter: 'drop-shadow(0 18px 28px rgba(0,0,0,0.38))',
        zIndex: 56,
      }}
    />

    {/* Depth 4B (Foreground Right): Customer grounded on the kitchen table reaching toward phone & stamp card! */}
    <img
      src={P2('girl_01_reaching.png')}
      alt="Customer reaching for glowing phone"
      style={{
        position: 'absolute',
        left: 568,
        top: 906,
        width: 610,
        transform: 'rotate(-4deg)',
        zIndex: 62,
      }}
    />

    <CaptionV2 text="“Suki, paubos na ba ang tubig niyo?”" />
  </AbsoluteFill>
);

const V2_SCENES = [Scene01V2, Scene06V2, Scene08V2];

export const FilmV2: React.FC = () => {
  const frame = useCurrentFrame();
  const idx = Math.min(V2_SCENES.length - 1, Math.max(0, frame));
  const Active = V2_SCENES[idx];
  return <Active />;
};

