import React from 'react';
import {
  ASSET,
  C,
  CROP,
  CaptionBar,
  DeliveryMoto,
  FONT_HAND,
  FONT_INTER,
  LOGO_ASSET,
  Laptop3D,
  OwnerCharacter,
  PaperWall,
  Phone3D,
  SystemPill,
  TORN_CLIP_WIDE,
  TapeStrip,
  TapFinger,
  WaterGallon,
  YellowBox,
} from './components/Chrome';
import { RebuiltHomeScreen, RebuiltLockScreen, RebuiltPaymentStep } from './components/RebuiltScreens';

// Helper for full-bleed real screenshot inside a phone/laptop
const ScreenImg: React.FC<{ src: string; objectPosition?: string; objectFit?: 'cover' | 'contain'; bg?: string }> = ({
  src,
  objectPosition = 'top center',
  objectFit = 'cover',
  bg = '#FFFFFF',
}) => (
  <img
    src={src}
    alt=""
    style={{
      width: '100%',
      height: '100%',
      objectFit,
      objectPosition,
      backgroundColor: bg,
      display: 'block',
    }}
  />
);

// Helper to compute exact inner viewport width of Phone3D
const phoneInnerW = (w: number) => w - 2 * Math.max(8, Math.round(w * 0.028));

// ── SCENE 1: Manual pa rin? ──────────────────────────────────────────────────
export const Scene01: React.FC = () => (
  <PaperWall tone="red" variant="news">
    <YellowBox lines={['MAY WATER STATION', 'BUSINESS KA BA?']} fontSize={54} top={76} rotate={-1.8} />

    {/* Giant torn ruled notebook filling the middle */}
    <div
      style={{
        position: 'absolute',
        left: 56,
        top: 288,
        width: 896,
        height: 618,
        transform: 'rotate(-1.5deg)',
        filter: 'drop-shadow(0 20px 36px rgba(0,0,0,0.34))',
        zIndex: 15,
      }}
    >
      <div
        style={{
          width: '100%',
          height: '100%',
          backgroundColor: '#FFFDF4',
          clipPath: TORN_CLIP_WIDE,
          position: 'relative',
          padding: '38px 48px 34px 104px',
          boxSizing: 'border-box',
          borderLeft: '24px solid #C8372D',
        }}
      >
        {/* Ruled horizontal lines */}
        {Array.from({ length: 8 }).map((_, i) => (
          <div
            key={i}
            style={{
              position: 'absolute',
              left: 0,
              right: 0,
              top: 108 + i * 64,
              height: 2,
              backgroundColor: 'rgba(99, 149, 224, 0.55)',
            }}
          />
        ))}
        {/* Vertical red margin */}
        <div style={{ position: 'absolute', left: 78, top: 0, bottom: 0, width: 3, backgroundColor: 'rgba(220, 72, 60, 0.65)' }} />

        <div style={{ fontFamily: FONT_INTER, fontWeight: 800, fontSize: 38, color: '#0B1633', marginBottom: 10 }}>
          ORDERS — MANUAL LIST
        </div>

        {[
          ['Aling Nena', '2 gal', '₱60'],
          ['Mang Tonyo', '3 gal', '₱90'],
          ['Ate Joy', '2 gal (pending)', '₱60'],
          ['Rico', '1 gal + ice', '₱80'],
          ['Bagong suki', '4 gal', '₱120'],
          ['Trisha', '2 gal (utang?)', '???'],
        ].map(([name, qty, price], idx) => (
          <div
            key={name}
            style={{
              display: 'flex',
              justifyContent: 'space-between',
              alignItems: 'center',
              height: 64,
              fontFamily: FONT_HAND,
              fontWeight: 700,
              fontSize: 44,
              color: idx === 2 || idx === 5 ? '#C81E1E' : '#1E3A8A',
              textDecoration: idx === 2 ? 'line-through' : 'none',
              paddingRight: 20,
            }}
          >
            <span style={{ width: '48%' }}>{name}</span>
            <span style={{ width: '32%', fontSize: 38 }}>{qty}</span>
            <span style={{ width: '20%', textAlign: 'right' }}>{price}</span>
          </div>
        ))}

        {/* Big messy red X */}
        <svg viewBox="0 0 800 500" style={{ position: 'absolute', inset: 100, opacity: 0.72, pointerEvents: 'none' }}>
          <path d="M20 40 L740 440" stroke="#D9281E" strokeWidth="26" strokeLinecap="round" />
          <path d="M740 30 L30 430" stroke="#D9281E" strokeWidth="26" strokeLinecap="round" />
        </svg>
      </div>
    </div>

    <TapeStrip style={{ left: 100, top: 270 }} rotate={-14} width={140} />
    <TapeStrip style={{ right: 120, top: 266 }} rotate={12} width={140} />

    {/* Blue 5-gallon water jug splashing down on left (clear above caption bar) */}
    <WaterGallon
      width={275}
      level={0.86}
      splash
      style={{ position: 'absolute', left: 72, top: 928, transform: 'rotate(-7deg)', zIndex: 35 }}
    />

    {/* Owner character writing with BOTH full arms visible from shoulders (clear above caption bar) */}
    <OwnerCharacter
      pose="writing"
      mood="worry"
      width={410}
      style={{ position: 'absolute', right: 100, top: 882, zIndex: 42 }}
    />

    {/* Small torn paper callout */}
    <div
      style={{
        position: 'absolute',
        left: 96,
        top: 840,
        backgroundColor: '#FFFFFF',
        padding: '10px 24px',
        borderRadius: 10,
        transform: 'rotate(-5deg)',
        boxShadow: '0 10px 22px rgba(0,0,0,0.3)',
        fontFamily: FONT_INTER,
        fontWeight: 800,
        fontSize: 30,
        color: '#D9281E',
        zIndex: 50,
      }}
    >
      MANUAL PA RIN?
    </div>

    <CaptionBar text="May water station business ka ba? Manual pa rin ba ang workflow mo?" />
  </PaperWall>
);

// ── SCENE 2: POS & Sales Dashboard ───────────────────────────────────────────
export const Scene02: React.FC = () => (
  <PaperWall tone="slate" variant="grid">
    {/* Torn paper edge at top opening onto digital studio */}
    <div
      style={{
        position: 'absolute',
        left: -20,
        right: -20,
        top: -20,
        height: 290,
        backgroundColor: '#FFFDF5',
        clipPath: 'polygon(0 0, 100% 0, 100% 80%, 88% 92%, 75% 78%, 62% 94%, 49% 80%, 35% 96%, 22% 82%, 10% 94%, 0 82%)',
        boxShadow: '0 14px 32px rgba(0,0,0,0.45)',
        zIndex: 10,
      }}
    />

    <YellowBox lines={['MAY POS AT SALES', 'DASHBOARD KA NA']} fontSize={54} top={62} rotate={-1.4} />

    <SystemPill type="owner" size="lg" style={{ position: 'absolute', left: 58, top: 308 }} />

    {/* Back-right Laptop with CROPPED Sales Today card (no hour chart!) */}
    <Laptop3D width={560} tiltX={4} tiltY={-10} tiltZ={1.5} style={{ position: 'absolute', right: 64, top: 392, zIndex: 18 }}>
      <div style={{ width: '100%', height: '100%', display: 'flex', backgroundColor: '#F5F7FA', padding: 10, gap: 8, boxSizing: 'border-box' }}>
        <div style={{ flex: 1, borderRadius: 10, overflow: 'hidden', backgroundColor: '#FFFFFF', border: '1px solid #E2E8F0' }}>
          <ScreenImg src={CROP('sales-today-no-chart.png')} objectFit="contain" objectPosition="center" />
        </div>
        <div style={{ flex: 1, borderRadius: 10, overflow: 'hidden', backgroundColor: '#FFFFFF', border: '1px solid #E2E8F0' }}>
          <ScreenImg src={ASSET('dashboard/05-best-sellers-card.jpg')} objectFit="contain" objectPosition="center" />
        </div>
      </div>
    </Laptop3D>

    {/* Highlight callout badge for automatic total */}
    <div
      style={{
        position: 'absolute',
        right: 112,
        top: 822,
        backgroundColor: C.yellow,
        color: '#0A0D14',
        padding: '14px 28px',
        borderRadius: 14,
        border: '5px solid #FFFFFF',
        boxShadow: '0 14px 28px rgba(0,0,0,0.4)',
        transform: 'rotate(3deg)',
        zIndex: 48,
        textAlign: 'center',
      }}
    >
      <div style={{ fontSize: 20, fontWeight: 800, letterSpacing: '0.02em' }}>AUTO TOTAL</div>
      <div style={{ fontSize: 56, fontWeight: 900, lineHeight: 1.0, letterSpacing: '-0.03em' }}>₱390</div>
    </div>

    {/* Front-left big glossy 3D phone with REAL POS 2 items ₱390 */}
    <Phone3D
      width={392}
      tiltX={2}
      tiltY={9}
      tiltZ={-3}
      screenStatusBar={{ bg: '#FFFFFF', dark: true }}
      style={{ position: 'absolute', left: 66, top: 492, zIndex: 32 }}
    >
      <ScreenImg src={ASSET('dashboard/02-pos-2-items-390.jpg')} />
    </Phone3D>

    {/* Finger tapping Bigas/Family Week Pack */}
    <TapFinger x={252} y={848} scale={0.96} angle={-28} />

    {/* Recurring blue 5-gallon water jug (NOT ceramic pitcher!) */}
    <WaterGallon
      width={205}
      level={0.82}
      style={{ position: 'absolute', right: 132, top: 1004, transform: 'rotate(7deg)', zIndex: 25 }}
    />

    <CaptionBar text="May POS and sales dashboard ka na, kaya automatic na ang computation." />
  </PaperWall>
);

// ── SCENE 3: QR sa galon ─────────────────────────────────────────────────────
export const Scene03: React.FC = () => (
  <PaperWall tone="teal" variant="news">
    <YellowBox lines={['IDIKIT ANG QR', 'SA BAWAT GALON']} fontSize={56} top={76} rotate={1.4} />

    {/* Torn white paper arch behind hero gallon + phone */}
    <div
      style={{
        position: 'absolute',
        left: 34,
        right: 72,
        top: 325,
        height: 1020,
        backgroundColor: 'rgba(255,253,245,0.16)',
        borderRadius: 42,
        border: '3px dashed rgba(255,255,255,0.34)',
        zIndex: 8,
      }}
    />

    {/* Left: BIG blue 5-gallon water jug drained low + REAL AquaLinis QR taped on it */}
    <div style={{ position: 'absolute', left: 52, top: 455, zIndex: 28 }}>
      <WaterGallon width={410} level={0.18} qrSrc={CROP('aqualinis-qr.png')} />
      {/* Scan viewfinder corners around QR */}
      <svg
        width="260"
        height="260"
        viewBox="0 0 260 260"
        style={{ position: 'absolute', left: 75, top: 215, pointerEvents: 'none' }}
      >
        <path d="M8 54 V8 H54 M206 8 H252 V54 M252 206 V252 H206 M54 252 H8 V206" stroke="#FFD60A" strokeWidth="9" fill="none" strokeLinecap="round" strokeLinejoin="round" />
        <line x1="20" y1="130" x2="240" y2="130" stroke="#FFD60A" strokeWidth="4" opacity="0.85" />
      </svg>
    </div>

    {/* Label under jug */}
    <div
      style={{
        position: 'absolute',
        left: 98,
        top: 1098,
        backgroundColor: '#FFFFFF',
        padding: '10px 26px',
        borderRadius: 12,
        fontFamily: FONT_INTER,
        fontWeight: 800,
        fontSize: 28,
        color: '#0B1633',
        transform: 'rotate(-3deg)',
        boxShadow: '0 10px 22px rgba(0,0,0,0.28)',
        zIndex: 35,
      }}
    >
      PAUBOS NA? SCAN LANG!
    </div>

    {/* Dashed curved scan arrow connecting QR to phone */}
    <svg width="220" height="140" viewBox="0 0 220 140" style={{ position: 'absolute', left: 375, top: 530, zIndex: 32 }}>
      <path d="M12 108 Q98 14 202 58" stroke="#FFD60A" strokeWidth="10" strokeDasharray="16 12" fill="none" strokeLinecap="round" />
      <path d="M180 34 L206 59 L174 72" stroke="#FFD60A" strokeWidth="10" fill="none" strokeLinecap="round" strokeLinejoin="round" />
    </svg>

    {/* Right: big glossy 3D phone showing REAL 5-gallon refill screen */}
    <SystemPill type="customer" size="md" style={{ position: 'absolute', right: 112, top: 348 }} />
    <Phone3D
      width={408}
      tiltX={2}
      tiltY={-10}
      tiltZ={2.5}
      screenStatusBar={{ bg: '#8AAEC0', dark: false }}
      style={{ position: 'absolute', right: 98, top: 428, zIndex: 30 }}
    >
      <ScreenImg src={ASSET('customer/03-item-5-gallon-refill.jpg')} />
    </Phone3D>

    {/* Small share QR card peeking bottom-left */}
    <div
      style={{
        position: 'absolute',
        left: 72,
        top: 1185,
        width: 245,
        padding: 10,
        backgroundColor: '#FFFFFF',
        borderRadius: 14,
        boxShadow: '0 12px 24px rgba(0,0,0,0.32)',
        transform: 'rotate(-4deg)',
        zIndex: 34,
        display: 'flex',
        alignItems: 'center',
        gap: 10,
      }}
    >
      <img src={CROP('aqualinis-qr.png')} alt="" style={{ width: 62, height: 62, borderRadius: 6 }} />
      <div style={{ fontFamily: FONT_INTER }}>
        <div style={{ fontSize: 18, fontWeight: 800, color: '#0B1633' }}>Print QR</div>
        <div style={{ fontSize: 14, fontWeight: 600, color: '#475569' }}>Idikit sa galon</div>
      </div>
    </div>

    <CaptionBar text="I-print mo ang QR mo, at idikit sa bawat galon. Scan lang, order na." />
  </PaperWall>
);

// ── SCENE 4: App & Saved Address (Rebuilt Home Screen!) ──────────────────────
export const Scene04: React.FC = () => {
  const frontW = 416;
  const homeScale = phoneInnerW(frontW) / 310;
  return (
    <PaperWall tone="blue" variant="rays" rayColor="rgba(255,255,255,0.08)">
      <YellowBox lines={['INSTALL AS APP,', 'ISANG TAP LANG']} fontSize={56} top={74} rotate={-1.2} />

      <SystemPill type="customer" size="lg" style={{ position: 'absolute', left: 58, top: 318 }} />

      {/* Back-right phone showing REAL saved address screen */}
      <Phone3D
        width={376}
        tiltX={2}
        tiltY={-12}
        tiltZ={4}
        screenStatusBar={{ bg: '#95AEC2', dark: false }}
        style={{ position: 'absolute', right: 98, top: 432, zIndex: 20 }}
      >
        <ScreenImg src={ASSET('customer/04-saved-address.jpg')} />
      </Phone3D>

      {/* Arrow from tapped AquaLinis icon to saved address */}
      <div
        style={{
          position: 'absolute',
          right: 122,
          top: 1230,
          backgroundColor: '#FFFFFF',
          border: '4px solid #0C72C4',
          borderRadius: 16,
          padding: '10px 22px',
          fontFamily: FONT_INTER,
          fontWeight: 800,
          fontSize: 26,
          color: '#0B4DA8',
          boxShadow: '0 12px 24px rgba(0,0,0,0.28)',
          transform: 'rotate(2deg)',
          zIndex: 48,
        }}
      >
        ✓ Naka-save na address
      </div>

      {/* Front-left big glossy 3D phone with REBUILT Home Screen + AquaLinis icon */}
      <Phone3D width={frontW} tiltX={2} tiltY={8} tiltZ={-2.5} showIsland style={{ position: 'absolute', left: 62, top: 410, zIndex: 35 }}>
        <RebuiltHomeScreen scale={homeScale} />
      </Phone3D>

      {/* Finger positioned bottom-right of AquaLinis icon so the blue drop stays completely visible */}
      <TapFinger x={238} y={848} scale={0.92} angle={-34} rippleColor="rgba(255, 214, 10, 0.85)" />

      {/* Floating badge above/below */}
      <div
        style={{
          position: 'absolute',
          left: 88,
          top: 1300,
          backgroundColor: C.yellow,
          color: '#0A0D14',
          padding: '10px 24px',
          borderRadius: 12,
          border: '4px solid #FFFFFF',
          fontFamily: FONT_INTER,
          fontWeight: 800,
          fontSize: 26,
          boxShadow: '0 10px 22px rgba(0,0,0,0.32)',
          transform: 'rotate(-2.5deg)',
          zIndex: 48,
        }}
      >
        1 TAP · OPEN AGAD
      </div>

      <CaptionBar text="Pwede nilang i-install as an app. Naka-save na ang address, isang tap lang." />
    </PaperWall>
  );
};

// ── SCENE 5: Flexible Payment (Rebuilt Payment Step!) ────────────────────────
export const Scene05: React.FC = () => (
  <PaperWall tone="kraft" variant="news">
    <YellowBox lines={['FLEXIBLE ANG', 'PAYMENT METHODS']} fontSize={54} top={74} rotate={1.2} />

    <SystemPill type="customer" size="md" style={{ position: 'absolute', left: 56, top: 312 }} />

    {/* Left: Big glossy 3D phone with REBUILT Payment step (GCash, Maya, Bank transfer, COD) */}
    <Phone3D width={416} tiltX={2} tiltY={9} tiltZ={-2} style={{ position: 'absolute', left: 52, top: 392, zIndex: 32 }}>
      <RebuiltPaymentStep selected="gcash" />
    </Phone3D>
    <TapFinger x={392} y={596} scale={0.86} angle={-18} />

    {/* Right: 4 torn paper payment tickets flying toward owner */}
    <div style={{ position: 'absolute', right: 86, top: 368, display: 'flex', flexDirection: 'column', gap: 18, zIndex: 36 }}>
      {[
        { title: 'GCash', sub: 'Diretso sa ’yo', col: '#E6F2FF', ink: '#0056B3', rot: -3 },
        { title: 'Maya', sub: 'Diretso sa ’yo', col: '#E6FFF4', ink: '#007A48', rot: 2.5 },
        { title: 'Bank transfer', sub: 'Supported!', col: '#FFF8DC', ink: '#0B1633', rot: -2 },
        { title: 'COD', sub: 'Pay on delivery', col: '#FFFFFF', ink: '#0F766E', rot: 3 },
      ].map((tk) => (
        <div
          key={tk.title}
          style={{
            width: 412,
            backgroundColor: tk.col,
            padding: '15px 24px',
            borderRadius: 12,
            border: '4px solid #FFFFFF',
            clipPath: TORN_CLIP_WIDE,
            transform: `rotate(${tk.rot}deg)`,
            boxShadow: '0 12px 24px rgba(0,0,0,0.28)',
            display: 'flex',
            justifyContent: 'space-between',
            alignItems: 'center',
            gap: 14,
            boxSizing: 'border-box',
          }}
        >
          <span style={{ fontFamily: FONT_INTER, fontWeight: 900, fontSize: 27, color: tk.ink, whiteSpace: 'nowrap' }}>{tk.title}</span>
          <span style={{ fontFamily: FONT_INTER, fontWeight: 700, fontSize: 18, color: '#475569', whiteSpace: 'nowrap' }}>{tk.sub}</span>
        </div>
      ))}
    </div>

    {/* Small real receipt-upload card bottom right */}
    <div
      style={{
        position: 'absolute',
        right: 98,
        top: 860,
        width: 340,
        height: 410,
        borderRadius: 20,
        overflow: 'hidden',
        border: '5px solid #FFFFFF',
        boxShadow: '0 18px 34px rgba(0,0,0,0.34)',
        transform: 'rotate(2.5deg)',
        zIndex: 28,
        backgroundColor: '#FFFFFF',
      }}
    >
      <ScreenImg src={ASSET('customer/08-order-placed-send-receipt.jpg')} />
    </div>
    <TapeStrip style={{ right: 198, top: 842 }} rotate={-6} width={130} height={34} />

    <CaptionBar text="GCash, Maya, bank transfer, or COD. Diretso sa ’yo ang bayad." />
  </PaperWall>
);

// ── SCENE 6: Real-Time Alerts Split Scene (Rebuilt Lock Screens!) ────────────
export const Scene06: React.FC = () => (
  <div style={{ position: 'absolute', inset: 0, overflow: 'hidden', fontFamily: FONT_INTER }}>
    {/* Left half wall: Owner (navy) */}
    <div style={{ position: 'absolute', left: 0, top: 0, width: 540, height: 1920, overflow: 'hidden' }}>
      <PaperWall tone="navy" variant="grid" />
    </div>
    {/* Right half wall: Customer (teal) */}
    <div style={{ position: 'absolute', left: 540, top: 0, width: 540, height: 1920, overflow: 'hidden' }}>
      <PaperWall tone="teal" variant="news" />
    </div>

    {/* Vertical jagged torn white divider */}
    <div
      style={{
        position: 'absolute',
        left: 526,
        top: 0,
        bottom: 0,
        width: 28,
        backgroundColor: '#FFFDF5',
        clipPath: 'polygon(30% 0%, 82% 4%, 24% 10%, 78% 16%, 20% 24%, 86% 32%, 22% 40%, 80% 48%, 18% 56%, 84% 64%, 24% 72%, 82% 80%, 20% 88%, 84% 94%, 30% 100%, 0% 100%, 0% 0%)',
        boxShadow: '0 0 24px rgba(0,0,0,0.45)',
        zIndex: 18,
      }}
    />

    <YellowBox lines={['REAL-TIME ALERTS', 'SA INYONG DALAWA']} fontSize={52} top={70} rotate={-1.1} />

    {/* System labels */}
    <SystemPill type="owner" size="md" style={{ position: 'absolute', left: 108, top: 300 }} />
    <SystemPill type="customer" size="md" style={{ position: 'absolute', left: 598, top: 300 }} />

    {/* Background peeks of REAL orders board (desktop 08, NOT 07!) & customer on-the-way */}
    <div
      style={{
        position: 'absolute',
        left: 38,
        top: 1068,
        width: 468,
        height: 270,
        borderRadius: 16,
        overflow: 'hidden',
        border: '5px solid #FFFFFF',
        boxShadow: '0 16px 32px rgba(0,0,0,0.4)',
        transform: 'rotate(-2deg)',
        zIndex: 20,
      }}
    >
      <ScreenImg src={ASSET('dashboard/08-orders-board-desktop.jpg')} objectFit="cover" objectPosition="top center" />
    </div>

    <div
      style={{
        position: 'absolute',
        right: 92,
        top: 1068,
        width: 416,
        height: 270,
        borderRadius: 16,
        overflow: 'hidden',
        border: '5px solid #FFFFFF',
        boxShadow: '0 16px 32px rgba(0,0,0,0.4)',
        transform: 'rotate(2deg)',
        zIndex: 20,
      }}
    >
      <ScreenImg src={ASSET('customer/09-order-on-the-way.jpg')} objectFit="cover" objectPosition="top center" />
    </div>

    {/* LEFT: Owner Rebuilt Lock Screen + exact real alert text */}
    <Phone3D width={368} tiltX={2} tiltY={6} tiltZ={-2} style={{ position: 'absolute', left: 52, top: 374, zIndex: 30 }}>
      <RebuiltLockScreen variant="owner" />
    </Phone3D>

    {/* RIGHT: Customer Rebuilt Lock Screen + exact real alert text */}
    <Phone3D width={368} tiltX={2} tiltY={-6} tiltZ={2} style={{ position: 'absolute', left: 602, top: 374, zIndex: 30 }}>
      <RebuiltLockScreen variant="customer-ontheway" />
    </Phone3D>

    {/* Motorcycle with blue gallons crossing the tear between them */}
    <DeliveryMoto width={260} style={{ position: 'absolute', left: 392, top: 910, zIndex: 55 }} />

    <CaptionBar text="May bagong order? May notification ka agad. On the way? Kita rin ng customer." />
  </div>
);

// ── SCENE 7: Gawin mong tindahan ─────────────────────────────────────────────
export const Scene07: React.FC = () => {
  const products = [
    { src: ASSET('products/tube-ice.png'), label: 'Tube Ice', rot: -4 },
    { src: ASSET('products/bigas-5kg.jpg'), label: 'Bigas', rot: 2 },
    { src: ASSET('products/itlog-12pcs.jpg'), label: 'Itlog', rot: -2 },
    { src: ASSET('products/leche-flan.jpg'), label: 'Leche Flan', rot: 4 },
  ];
  return (
    <PaperWall tone="green" variant="rays" rayColor="rgba(255, 224, 90, 0.14)">
      <YellowBox lines={['GAWIN MONG', 'TINDAHAN']} fontSize={58} top={68} rotate={-1.5} />

      {/* Pop-up wooden store shelf strip across upper middle */}
      <div
        style={{
          position: 'absolute',
          left: 44,
          right: 78,
          top: 298,
          height: 292,
          backgroundColor: '#FFF7E0',
          borderRadius: 24,
          border: '6px solid #8A5226',
          boxShadow: '0 20px 40px rgba(0,0,0,0.34)',
          padding: '18px 22px 32px',
          boxSizing: 'border-box',
          zIndex: 22,
          display: 'flex',
          flexDirection: 'column',
          justifyContent: 'space-between',
        }}
      >
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 16 }}>
          {products.map((p) => (
            <div
              key={p.label}
              style={{
                flex: 1,
                backgroundColor: '#FFFFFF',
                borderRadius: 16,
                padding: 8,
                boxShadow: '0 10px 20px rgba(0,0,0,0.22)',
                border: '3px solid #E2E8F0',
                transform: `rotate(${p.rot}deg)`,
                textAlign: 'center',
              }}
            >
              <img
                src={p.src}
                alt={p.label}
                style={{ width: '100%', aspectRatio: '1/1', objectFit: 'cover', borderRadius: 10, display: 'block' }}
              />
              <div style={{ fontFamily: FONT_INTER, fontWeight: 800, fontSize: 21, color: '#0B1633', marginTop: 6 }}>
                {p.label}
              </div>
            </div>
          ))}
        </div>
        {/* Wooden shelf ledge */}
        <div style={{ position: 'absolute', left: -6, right: -6, bottom: 0, height: 22, borderRadius: '0 0 18px 18px', backgroundColor: '#8A5226' }} />
      </div>

      {/* Labels */}
      <SystemPill type="owner" size="sm" style={{ position: 'absolute', left: 112, top: 608 }} />
      <SystemPill type="customer" size="sm" style={{ position: 'absolute', left: 576, top: 608 }} />

      {/* Two side-by-side phones: real Products (dashboard) & real Groceries menu (customer), cleared above caption bar */}
      <Phone3D
        width={344}
        tiltX={2}
        tiltY={7}
        tiltZ={-2}
        screenStatusBar={{ bg: '#FFFFFF', dark: true }}
        style={{ position: 'absolute', left: 66, top: 666, zIndex: 30 }}
      >
        <ScreenImg src={ASSET('dashboard/09-products-with-groceries.jpg')} />
      </Phone3D>

      <Phone3D
        width={344}
        tiltX={2}
        tiltY={-7}
        tiltZ={2}
        screenStatusBar={{ bg: '#FFFFFF', dark: true }}
        style={{ position: 'absolute', left: 562, top: 666, zIndex: 30 }}
      >
        <ScreenImg src={ASSET('customer/05-menu-groceries.jpg')} />
      </Phone3D>

      {/* Center floating badge */}
      <div
        style={{
          position: 'absolute',
          left: 396,
          top: 868,
          backgroundColor: C.yellow,
          color: '#0A0D14',
          padding: '8px 18px',
          borderRadius: 999,
          border: '4px solid #FFFFFF',
          fontFamily: FONT_INTER,
          fontWeight: 900,
          fontSize: 20,
          boxShadow: '0 10px 22px rgba(0,0,0,0.34)',
          transform: 'rotate(-3deg)',
          zIndex: 55,
          whiteSpace: 'nowrap',
        }}
      >
        + DAGDAG ANYTIME
      </div>

      <CaptionBar text="Tube ice, bigas, itlog, pati homemade leche flan, pwede mong idagdag anytime." />
    </PaperWall>
  );
};

// ── SCENE 8: Digital Stamp Card + Suki Reminder ──────────────────────────────
export const Scene08: React.FC = () => (
  <PaperWall tone="purple" variant="news">
    <YellowBox lines={['DIGITAL STAMP CARD', '+ SUKI REMINDER']} fontSize={52} top={68} rotate={-1.2} />

    {/* Wooden kitchen table strip at bottom of scene */}
    <div
      style={{
        position: 'absolute',
        left: 0,
        right: 0,
        top: 1110,
        height: 430,
        background: 'linear-gradient(180deg, #B9834C 0%, #8A5828 100%)',
        borderTop: '8px solid #E2B882',
        boxShadow: '0 -12px 30px rgba(0,0,0,0.35)',
        zIndex: 10,
      }}
    />

    {/* Top-left: BIG strictly cropped Stamp Card ONLY (9 of 10 -> Free Tube Ice 2 kg!) */}
    <div
      style={{
        position: 'absolute',
        left: 46,
        top: 318,
        width: 492,
        backgroundColor: '#FFFFFF',
        borderRadius: 22,
        padding: 12,
        boxShadow: '0 22px 44px rgba(0,0,0,0.42)',
        transform: 'rotate(-2.2deg)',
        border: '5px solid #FFD60A',
        zIndex: 35,
      }}
    >
      <img
        src={CROP('stamp-card-only.png')}
        alt="Stamp card 9 of 10"
        style={{ width: '100%', display: 'block', borderRadius: 12 }}
      />
      <div
        style={{
          marginTop: 8,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          backgroundColor: '#EFF6FF',
          borderRadius: 12,
          padding: '8px 12px',
        }}
      >
        <div style={{ fontFamily: FONT_INTER, fontWeight: 800, fontSize: 20, color: '#0B4DA8' }}>
          10 STAMPS = FREE TUBE ICE
        </div>
        <img
          src={ASSET('products/tube-ice.png')}
          alt="Free Tube Ice"
          style={{ width: 48, height: 48, borderRadius: 10, objectFit: 'cover', border: '2px solid #FFFFFF' }}
        />
      </div>
    </div>

    {/* Lower-left: owner's real write-suki-message screen */}
    <SystemPill type="owner" size="sm" style={{ position: 'absolute', left: 58, top: 686 }} />
    <div
      style={{
        position: 'absolute',
        left: 52,
        top: 742,
        width: 392,
        height: 556,
        borderRadius: 24,
        overflow: 'hidden',
        border: '6px solid #FFFFFF',
        boxShadow: '0 20px 38px rgba(0,0,0,0.42)',
        transform: 'rotate(2deg)',
        zIndex: 28,
        backgroundColor: '#FFFFFF',
      }}
    >
      <ScreenImg src={ASSET('dashboard/13-write-suki-message.jpg')} />
    </div>

    {/* Almost-empty blue gallon sitting on kitchen table behind right phone */}
    <WaterGallon width={162} level={0.12} style={{ position: 'absolute', left: 454, top: 992, transform: 'rotate(-4deg)', zIndex: 26 }} />

    {/* Right-front: BIG Customer Rebuilt Lock Screen with exact suki alert */}
    <SystemPill type="customer" size="sm" style={{ position: 'absolute', left: 626, top: 416 }} />
    <Phone3D width={384} tiltX={2} tiltY={-8} tiltZ={2.5} style={{ position: 'absolute', left: 590, top: 478, zIndex: 38 }}>
      <RebuiltLockScreen variant="customer-suki" />
    </Phone3D>

    <CaptionBar text="Every order, may stamp. Pag napuno, free tube ice. Pwede mo rin silang i-notify." />
  </PaperWall>
);

// ── SCENE 9: ₱399 a month ────────────────────────────────────────────────────
export const Scene09: React.FC = () => (
  <PaperWall tone="blue" variant="rays" rayColor="rgba(255, 214, 10, 0.16)">
    {/* Giant Price Yellow Box */}
    <YellowBox lines={['FOR ONLY ₱399', 'A MONTH']} fontSize={74} top={74} rotate={-1.5} />

    {/* Feature strip underneath yellow box */}
    <div
      style={{
        position: 'absolute',
        top: 326,
        left: 0,
        right: 54,
        display: 'flex',
        justifyContent: 'center',
        zIndex: 55,
      }}
    >
      <div
        style={{
          backgroundColor: '#0B1633',
          color: '#FFFFFF',
          padding: '12px 34px',
          borderRadius: 999,
          border: '3px solid rgba(255,255,255,0.28)',
          fontFamily: FONT_INTER,
          fontWeight: 800,
          fontSize: 28,
          letterSpacing: '0.02em',
          boxShadow: '0 10px 24px rgba(0,0,0,0.34)',
        }}
      >
        POS  ·  SARILING WEBSITE  ·  APP
      </div>
    </div>

    {/* Left: 3D Laptop showing real dashboard home (hawak mo) */}
    <SystemPill type="owner" size="lg" style={{ position: 'absolute', left: 64, top: 422 }} />
    <Laptop3D width={608} tiltX={3} tiltY={10} tiltZ={-1.5} style={{ position: 'absolute', left: 46, top: 516, zIndex: 22 }}>
      <ScreenImg src={ASSET('dashboard/06-home-desktop-full.jpg')} objectFit="cover" objectPosition="top left" />
    </Laptop3D>

    {/* Right-front: 3D Phone showing real customer storefront (kita ng customer) */}
    <SystemPill type="customer" size="lg" style={{ position: 'absolute', left: 598, top: 440 }} />
    <Phone3D
      width={388}
      tiltX={2}
      tiltY={-10}
      tiltZ={2.5}
      screenStatusBar={{ bg: '#FFFFFF', dark: true }}
      style={{ position: 'absolute', left: 576, top: 528, zIndex: 35 }}
    >
      <ScreenImg src={ASSET('customer/01-home-open.jpg')} />
    </Phone3D>

    {/* Small torn paper Smart App PH badge bottom-left */}
    <div
      style={{
        position: 'absolute',
        left: 72,
        top: 1090,
        backgroundColor: '#FFFFFF',
        borderRadius: 999,
        padding: '14px 28px',
        display: 'flex',
        alignItems: 'center',
        gap: 14,
        boxShadow: '0 16px 32px rgba(0,0,0,0.36)',
        transform: 'rotate(-2deg)',
        zIndex: 42,
      }}
    >
      <img src={LOGO_ASSET()} alt="Smart App PH" style={{ width: 52, height: 52, borderRadius: 12 }} />
      <div style={{ fontFamily: FONT_INTER }}>
        <div style={{ fontSize: 28, fontWeight: 900, color: '#0B1633', lineHeight: 1.05 }}>Smart App PH</div>
        <div style={{ fontSize: 18, fontWeight: 700, color: '#0C72C4' }}>Isang system para sa lahat</div>
      </div>
    </div>

    <CaptionBar text="For only ₱399 a month, may POS ka na, plus sarili mong website at app." />
  </PaperWall>
);

// ── SCENE 10: CTA — I-comment ang SMART APP ──────────────────────────────────
export const Scene10: React.FC = () => (
  <PaperWall tone="red" variant="rays" rayColor="rgba(255, 214, 10, 0.16)">
    <YellowBox lines={['I-COMMENT ANG', 'SMART APP']} fontSize={66} top={70} rotate={-1.4} />

    {/* 7 DAYS FREE TRIAL sticker badge */}
    <div
      style={{
        position: 'absolute',
        left: 56,
        top: 320,
        backgroundColor: '#FFFFFF',
        color: '#0B1633',
        padding: '14px 30px',
        borderRadius: 16,
        border: '5px solid #0B1633',
        boxShadow: '0 12px 26px rgba(0,0,0,0.32)',
        transform: 'rotate(-3deg)',
        fontFamily: FONT_INTER,
        fontWeight: 900,
        fontSize: 32,
        zIndex: 55,
      }}
    >
      7 DAYS FREE TRIAL
    </div>

    {/* Smart App PH logo pill top-right */}
    <div
      style={{
        position: 'absolute',
        right: 92,
        top: 318,
        backgroundColor: '#FFFFFF',
        borderRadius: 999,
        padding: '10px 22px',
        display: 'flex',
        alignItems: 'center',
        gap: 10,
        boxShadow: '0 12px 24px rgba(0,0,0,0.30)',
        transform: 'rotate(2deg)',
        zIndex: 55,
      }}
    >
      <img src={LOGO_ASSET()} alt="Smart App PH" style={{ width: 42, height: 42, borderRadius: 10 }} />
      <span style={{ fontFamily: FONT_INTER, fontWeight: 900, fontSize: 24, color: '#0B1633' }}>Smart App PH</span>
    </div>

    {/* Closed manual notebook resting on counter bottom-left */}
    <div
      style={{
        position: 'absolute',
        left: 58,
        top: 968,
        width: 280,
        height: 112,
        backgroundColor: '#7A251D',
        borderRadius: 12,
        border: '5px solid #FFFFFF',
        transform: 'rotate(-8deg)',
        boxShadow: '0 14px 28px rgba(0,0,0,0.36)',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        color: '#FFF6D8',
        fontFamily: FONT_INTER,
        fontWeight: 800,
        fontSize: 24,
        zIndex: 25,
      }}
    >
      CLOSED · DONE!
    </div>

    {/* Owner from Scene 1 smiling with BOTH full arms from shoulders */}
    <OwnerCharacter
      pose="holding-phone"
      mood="happy"
      width={440}
      style={{ position: 'absolute', left: 52, top: 462, zIndex: 32 }}
    />

    {/* Phone in hand / right hero showcasing REAL customer storefront */}
    <SystemPill type="customer" size="sm" style={{ position: 'absolute', left: 580, top: 432 }} />
    <Phone3D
      width={356}
      tiltX={2}
      tiltY={-10}
      tiltZ={2.5}
      screenStatusBar={{ bg: '#FFFFFF', dark: true }}
      style={{ position: 'absolute', left: 564, top: 486, zIndex: 36 }}
    >
      <ScreenImg src={ASSET('customer/01-home-open.jpg')} />
    </Phone3D>

    {/* Mini dashboard peek bottom-left/center showing hawak mo too */}
    <SystemPill type="owner" size="sm" style={{ position: 'absolute', left: 74, top: 1094 }} />
    <div
      style={{
        position: 'absolute',
        left: 62,
        top: 1146,
        width: 392,
        height: 224,
        borderRadius: 16,
        overflow: 'hidden',
        border: '5px solid #FFFFFF',
        boxShadow: '0 16px 30px rgba(0,0,0,0.36)',
        transform: 'rotate(-2deg)',
        zIndex: 38,
      }}
    >
      <ScreenImg src={ASSET('dashboard/06-home-desktop-full.jpg')} objectFit="cover" objectPosition="top left" />
    </div>

    {/* Comment input box typing "SMART APP" */}
    <div
      style={{
        position: 'absolute',
        left: 486,
        top: 1272,
        width: 470,
        height: 92,
        borderRadius: 999,
        backgroundColor: '#FFFFFF',
        border: '5px solid #0B1633',
        boxShadow: '0 16px 32px rgba(0,0,0,0.38)',
        padding: '0 18px 0 30px',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'space-between',
        boxSizing: 'border-box',
        zIndex: 60,
      }}
    >
      <div style={{ fontFamily: FONT_INTER, fontWeight: 900, fontSize: 34, color: '#0B1633', display: 'flex', alignItems: 'center', gap: 4 }}>
        SMART APP
        <span style={{ display: 'inline-block', width: 4, height: 34, backgroundColor: '#0047FF' }} />
      </div>
      <div
        style={{
          backgroundColor: '#0047FF',
          color: '#FFFFFF',
          padding: '12px 24px',
          borderRadius: 999,
          fontFamily: FONT_INTER,
          fontWeight: 800,
          fontSize: 22,
        }}
      >
        Send
      </div>
    </div>

    <CaptionBar text="I-comment ang SMART APP o i-message kami. May 7 days Free Trial." />
  </PaperWall>
);

export const SCENES = [
  Scene01,
  Scene02,
  Scene03,
  Scene04,
  Scene05,
  Scene06,
  Scene07,
  Scene08,
  Scene09,
  Scene10,
];

