import React from 'react';
import { Phone, MessageSquare, Camera, MapPin, Music, Calendar, Clock, FileText, Settings, Landmark, Banknote, Wifi, Battery, Signal } from 'lucide-react';
import { ASSET, FONT_INTER } from './Chrome';

// ── Shared iOS-style status bar (clean, original) ────────────────────────────
const StatusBar: React.FC<{ time?: string; dark?: boolean }> = ({ time = '9:41', dark = false }) => {
  const col = dark ? '#0F172A' : '#FFFFFF';
  return (
    <div
      style={{
        display: 'flex',
        justifyContent: 'space-between',
        alignItems: 'center',
        padding: '14px 20px 6px 22px',
        fontFamily: FONT_INTER,
        fontWeight: 700,
        fontSize: 13,
        color: col,
      }}
    >
      <span>{time}</span>
      <div style={{ display: 'flex', alignItems: 'center', gap: 5 }}>
        <Signal size={13} color={col} strokeWidth={2.5} />
        <Wifi size={13} color={col} strokeWidth={2.5} />
        <Battery size={15} color={col} strokeWidth={2.3} />
      </div>
    </div>
  );
};

// ── 1. REBUILT HOME SCREEN (Scene 4) ─────────────────────────────────────────
// iPhone-style layout: status bar, 4 icons/row, dock, soft blurred water-blue wallpaper.
// Simple original vector icons for other apps; REAL aqualinis-app-icon.png for AquaLinis.
const AppTile: React.FC<{
  label?: string;
  bg?: string;
  icon?: React.ReactNode;
  imgSrc?: string;
  highlight?: boolean;
  pressed?: boolean;
  size?: number;
}> = ({ label, bg, icon, imgSrc, highlight = false, pressed = false, size = 56 }) => (
  <div
    style={{
      display: 'flex',
      flexDirection: 'column',
      alignItems: 'center',
      gap: 5,
      transform: pressed ? 'scale(0.92)' : highlight ? 'scale(1.08)' : 'scale(1)',
    }}
  >
    <div
      style={{
        width: size,
        height: size,
        borderRadius: Math.round(size * 0.24),
        background: bg || '#FFFFFF',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        overflow: 'hidden',
        boxShadow: highlight
          ? '0 0 0 4px #FFD60A, 0 10px 24px rgba(0, 71, 255, 0.50)'
          : '0 4px 12px rgba(0, 24, 64, 0.20)',
      }}
    >
      {imgSrc ? (
        <img src={imgSrc} alt={label || 'App'} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
      ) : (
        icon
      )}
    </div>
    {label && (
      <span
        style={{
          fontFamily: FONT_INTER,
          fontWeight: highlight ? 800 : 600,
          fontSize: 11,
          color: '#FFFFFF',
          textShadow: '0 1px 4px rgba(0, 20, 60, 0.65)',
          whiteSpace: 'nowrap',
        }}
      >
        {label}
      </span>
    )}
  </div>
);

export const RebuiltHomeScreen: React.FC<{ scale?: number }> = ({ scale = 1 }) => {
  const w = 310;
  const h = Math.round(w * 2.045);
  return (
    <div
      style={{
        width: w,
        height: h,
        position: 'relative',
        transform: `scale(${scale})`,
        transformOrigin: 'top left',
        background:
          'radial-gradient(circle at 22% 18%, #63C5FF 0%, transparent 48%), radial-gradient(circle at 82% 62%, #2EA6F0 0%, transparent 52%), linear-gradient(165deg, #1E73D8 0%, #0A4EA8 52%, #072B6B 100%)',
        display: 'flex',
        flexDirection: 'column',
        justifyContent: 'space-between',
        fontFamily: FONT_INTER,
      }}
    >
      {/* Soft bokeh water circles */}
      <div
        style={{
          position: 'absolute',
          top: 90,
          left: -40,
          width: 180,
          height: 180,
          borderRadius: '50%',
          background: 'rgba(180, 236, 255, 0.22)',
          filter: 'blur(26px)',
        }}
      />
      <div
        style={{
          position: 'absolute',
          bottom: 140,
          right: -30,
          width: 190,
          height: 190,
          borderRadius: '50%',
          background: 'rgba(84, 210, 255, 0.24)',
          filter: 'blur(30px)',
        }}
      />

      <div style={{ position: 'relative', zIndex: 2 }}>
        <StatusBar time="9:41" />

        {/* Subtle weather/date pill at top */}
        <div
          style={{
            margin: '28px 18px 26px',
            padding: '14px 16px',
            borderRadius: 18,
            backgroundColor: 'rgba(255,255,255,0.20)',
            backdropFilter: 'blur(12px)',
            border: '1px solid rgba(255,255,255,0.28)',
            color: '#FFFFFF',
          }}
        >
          <div style={{ fontSize: 12, fontWeight: 600, opacity: 0.9 }}>Saturday · Manila</div>
          <div style={{ fontSize: 28, fontWeight: 800, letterSpacing: '-0.02em', marginTop: 2 }}>31°</div>
        </div>

        {/* 4 icons per row — simple original icons + real AquaLinis icon */}
        <div
          style={{
            display: 'grid',
            gridTemplateColumns: 'repeat(4, 1fr)',
            rowGap: 20,
            columnGap: 6,
            padding: '0 14px',
          }}
        >
          <AppTile
            label="Calendar"
            bg="#FFFFFF"
            icon={<Calendar size={28} color="#DC2626" strokeWidth={2.2} />}
          />
          <AppTile
            label="Maps"
            bg="linear-gradient(135deg, #34D399, #059669)"
            icon={<MapPin size={28} color="#FFFFFF" strokeWidth={2.2} />}
          />
          <AppTile
            label="Clock"
            bg="#1E293B"
            icon={<Clock size={28} color="#FFFFFF" strokeWidth={2.2} />}
          />
          <AppTile
            label="Notes"
            bg="linear-gradient(180deg, #FDE047, #F59E0B)"
            icon={<FileText size={26} color="#1F2937" strokeWidth={2.2} />}
          />

          <AppTile
            label="Music"
            bg="linear-gradient(135deg, #FB7185, #E11D48)"
            icon={<Music size={26} color="#FFFFFF" strokeWidth={2.2} />}
          />
          {/* Hero REAL AquaLinis icon */}
          <AppTile
            label="AquaLinis"
            imgSrc={ASSET('icons/aqualinis-app-icon.png')}
            highlight
            size={58}
          />
          <AppTile
            label="Settings"
            bg="linear-gradient(135deg, #94A3B8, #475569)"
            icon={<Settings size={28} color="#FFFFFF" strokeWidth={2.2} />}
          />
          <AppTile
            label="Photos"
            bg="linear-gradient(135deg, #38BDF8, #6366F1)"
            icon={<Camera size={26} color="#FFFFFF" strokeWidth={2.2} />}
          />
        </div>
      </div>

      {/* Bottom Dock */}
      <div style={{ position: 'relative', zIndex: 2, padding: '0 14px 18px' }}>
        <div
          style={{
            display: 'flex',
            justifyContent: 'space-around',
            alignItems: 'center',
            padding: '12px 10px',
            borderRadius: 24,
            backgroundColor: 'rgba(255,255,255,0.22)',
            border: '1px solid rgba(255,255,255,0.30)',
            backdropFilter: 'blur(14px)',
          }}
        >
          <AppTile size={50} bg="linear-gradient(135deg, #4ADE80, #16A34A)" icon={<Phone size={24} color="#FFFFFF" strokeWidth={2.2} />} />
          <AppTile size={50} bg="linear-gradient(135deg, #38BDF8, #0284C7)" icon={<MessageSquare size={24} color="#FFFFFF" strokeWidth={2.2} />} />
          <AppTile size={50} bg="linear-gradient(135deg, #E2E8F0, #94A3B8)" icon={<Camera size={24} color="#1E293B" strokeWidth={2.2} />} />
          <AppTile size={50} bg="linear-gradient(135deg, #F472B6, #DB2777)" icon={<Music size={24} color="#FFFFFF" strokeWidth={2.2} />} />
        </div>
        {/* Home indicator */}
        <div style={{ width: 108, height: 4, borderRadius: 99, backgroundColor: 'rgba(255,255,255,0.75)', margin: '10px auto 0' }} />
      </div>
    </div>
  );
};

// ── 2. REBUILT PAYMENT STEP (Scene 5) ────────────────────────────────────────
// Matches customer/06-checkout-cash-gcash-maya.jpg exactly in color, font, spacing.
// Order from locked script: GCash, Maya, Bank transfer (simple bank icon, NO account/name/QR!), Cash on delivery.
export const RebuiltPaymentStep: React.FC<{ selected?: 'gcash' | 'maya' | 'bank' | 'cod' }> = ({ selected = 'gcash' }) => {
  const rowStyle = (active: boolean): React.CSSProperties => ({
    display: 'flex',
    alignItems: 'center',
    justifyContent: 'space-between',
    padding: '13px 14px',
    borderRadius: 14,
    border: active ? '2px solid #0C72C4' : '1.5px solid #E2E8F0',
    backgroundColor: active ? '#F0F8FF' : '#FFFFFF',
  });
  const radio = (active: boolean) => (
    <div
      style={{
        width: 22,
        height: 22,
        borderRadius: '50%',
        border: active ? '6.5px solid #0C72C4' : '2px solid #CBD5E1',
        backgroundColor: '#FFFFFF',
        boxSizing: 'border-box',
        flexShrink: 0,
      }}
    />
  );

  return (
    <div
      style={{
        width: '100%',
        height: '100%',
        backgroundColor: '#EAF4FC',
        fontFamily: FONT_INTER,
        display: 'flex',
        flexDirection: 'column',
        color: '#0F172A',
      }}
    >
      <StatusBar time="9:41" dark />

      {/* App header matching 06-checkout */}
      <div
        style={{
          display: 'flex',
          alignItems: 'center',
          gap: 10,
          padding: '8px 16px 12px',
          backgroundColor: '#FFFFFF',
          borderBottom: '1px solid #E5EEF6',
        }}
      >
        <img
          src={ASSET('icons/aqualinis-app-icon.png')}
          alt="AquaLinis"
          style={{ width: 32, height: 32, borderRadius: 10, objectFit: 'cover' }}
        />
        <div style={{ minWidth: 0 }}>
          <div style={{ fontWeight: 800, fontSize: 13.5, color: '#0F172A', whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis' }}>
            AquaLinis Water Refilling St...
          </div>
          <div style={{ fontSize: 11, color: '#0C72C4', fontWeight: 600 }}>Checkout · Delivery</div>
        </div>
      </div>

      {/* Main white card */}
      <div style={{ padding: 14, flex: 1, display: 'flex', flexDirection: 'column', gap: 12 }}>
        <div
          style={{
            backgroundColor: '#FFFFFF',
            borderRadius: 20,
            padding: 16,
            border: '1px solid #DCE8F2',
            boxShadow: '0 6px 20px rgba(15, 40, 80, 0.06)',
            display: 'flex',
            flexDirection: 'column',
            gap: 10,
          }}
        >
          {/* Section heading with blue circle 3 */}
          <div style={{ display: 'flex', alignItems: 'center', gap: 10, marginBottom: 4 }}>
            <div
              style={{
                width: 28,
                height: 28,
                borderRadius: '50%',
                backgroundColor: '#0C72C4',
                color: '#FFFFFF',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                fontWeight: 800,
                fontSize: 14,
              }}
            >
              3
            </div>
            <div style={{ fontWeight: 800, fontSize: 17, color: '#0F172A' }}>Payment method</div>
          </div>

          {/* 1. GCash */}
          <div style={rowStyle(selected === 'gcash')}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
              <div
                style={{
                  width: 34,
                  height: 34,
                  borderRadius: '50%',
                  backgroundColor: '#E6F2FF',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                  fontWeight: 900,
                  fontSize: 15,
                  color: '#007DFE',
                }}
              >
                G
              </div>
              <span style={{ fontWeight: 700, fontSize: 14.5 }}>GCash</span>
              <span
                style={{
                  fontSize: 10,
                  fontWeight: 700,
                  backgroundColor: '#D6ECFF',
                  color: '#0C5CA8',
                  padding: '3px 8px',
                  borderRadius: 999,
                }}
              >
                Recommended
              </span>
            </div>
            {radio(selected === 'gcash')}
          </div>

          {/* 2. Maya */}
          <div style={rowStyle(selected === 'maya')}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
              <div
                style={{
                  width: 34,
                  height: 34,
                  borderRadius: '50%',
                  backgroundColor: '#E6FFF4',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                  fontWeight: 800,
                  fontSize: 9.5,
                  color: '#00A862',
                  letterSpacing: '-0.02em',
                }}
              >
                maya
              </div>
              <span style={{ fontWeight: 700, fontSize: 14.5 }}>Maya</span>
            </div>
            {radio(selected === 'maya')}
          </div>

          {/* 3. Bank transfer — simple bank building icon ONLY (no account number, bank name, or QR!) */}
          <div style={rowStyle(selected === 'bank')}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
              <div
                style={{
                  width: 34,
                  height: 34,
                  borderRadius: '50%',
                  backgroundColor: '#EFF6FF',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                }}
              >
                <Landmark size={18} color="#0C5CA8" strokeWidth={2.2} />
              </div>
              <span style={{ fontWeight: 700, fontSize: 14.5 }}>Bank transfer</span>
            </div>
            {radio(selected === 'bank')}
          </div>

          {/* 4. Cash on delivery */}
          <div style={rowStyle(selected === 'cod')}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
              <div
                style={{
                  width: 34,
                  height: 34,
                  borderRadius: '50%',
                  backgroundColor: '#ECFDF5',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                }}
              >
                <Banknote size={18} color="#0F766E" strokeWidth={2.2} />
              </div>
              <span style={{ fontWeight: 700, fontSize: 14.5 }}>Cash on delivery</span>
            </div>
            {radio(selected === 'cod')}
          </div>

          {/* Amount to pay summary box */}
          <div
            style={{
              backgroundColor: '#F3F8FC',
              borderRadius: 14,
              padding: '12px 14px',
              marginTop: 4,
            }}
          >
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <span style={{ fontWeight: 700, fontSize: 13.5, color: '#1E293B' }}>Amount to pay</span>
              <span style={{ fontWeight: 800, fontSize: 20, color: '#0F172A' }}>₱390</span>
            </div>
            <div style={{ fontSize: 11, color: '#64748B', marginTop: 6, lineHeight: 1.35 }}>
              Place your order first, then send your payment screenshot directly to the shop.
            </div>
          </div>
        </div>

        {/* Sticky bottom Place order button */}
        <div
          style={{
            marginTop: 'auto',
            backgroundColor: '#FFFFFF',
            borderRadius: 16,
            padding: '12px 14px',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
            border: '1px solid #DCE8F2',
          }}
        >
          <div>
            <div style={{ fontSize: 10.5, color: '#64748B', fontWeight: 600 }}>Total</div>
            <div style={{ fontSize: 18, fontWeight: 800, color: '#0F172A' }}>₱390</div>
          </div>
          <div
            style={{
              backgroundColor: '#0C72C4',
              color: '#FFFFFF',
              padding: '12px 24px',
              borderRadius: 999,
              fontWeight: 800,
              fontSize: 14,
            }}
          >
            Place order
          </div>
        </div>
      </div>
    </div>
  );
};

// ── 3. REBUILT LOCK SCREEN & ALERTS (Scenes 6 & 8) ───────────────────────────
// Exact real app alert wording from PROPOSAL.md (`0075b17`).
const ALERT_DATA = {
  owner: {
    time: '11:45',
    date: 'Saturday, 2 January',
    icon: 'icons/smart-app-dashboard-icon.png',
    title: 'New order #022 · ₱120',
    body: 'Joy · Delivery. Open Orders to accept it.',
    bg: 'radial-gradient(circle at 20% 20%, #3B82F6 0%, transparent 50%), linear-gradient(170deg, #1E3A8A 0%, #0F172A 100%)',
    darkClock: false,
  },
  'customer-ontheway': {
    time: '11:52',
    date: 'Saturday, 2 January',
    icon: 'icons/aqualinis-app-icon.png',
    title: 'AquaLinis Water Refilling Station',
    body: 'Order #022 is on the way.',
    bg: 'radial-gradient(circle at 75% 18%, #7DD3FC 0%, transparent 52%), linear-gradient(170deg, #0E74C2 0%, #0A3B7A 100%)',
    darkClock: false,
  },
  'customer-suki': {
    time: '4:08',
    date: 'Saturday, 2 January',
    icon: 'icons/aqualinis-app-icon.png',
    title: 'Suki, paubos na ba ang tubig niyo?',
    body: 'Isang tap lang ang order. Ihahatid namin sa inyo.',
    bg: 'linear-gradient(180deg, #E8F1FD 0%, #C7DDFB 52%, #9EC3F5 100%)',
    darkClock: true,
  },
} as const;

export const RebuiltLockScreen: React.FC<{
  variant: keyof typeof ALERT_DATA;
  /** Hide the inline card when an enlarged pulled-out alert floats off the glass */
  hideAlert?: boolean;
}> = ({ variant, hideAlert = false }) => {
  const a = ALERT_DATA[variant];
  const ink = a.darkClock ? '#1E293B' : '#FFFFFF';
  return (
    <div
      style={{
        width: '100%',
        height: '100%',
        background: a.bg,
        fontFamily: FONT_INTER,
        display: 'flex',
        flexDirection: 'column',
        position: 'relative',
      }}
    >
      <StatusBar time={a.time} dark={a.darkClock} />

      {/* Big lock screen clock */}
      <div style={{ textAlign: 'center', marginTop: 34, color: ink }}>
        <div style={{ fontSize: 13.5, fontWeight: 600, opacity: 0.9 }}>{a.date}</div>
        <div style={{ fontSize: 66, fontWeight: 700, letterSpacing: '-0.03em', lineHeight: 1.05, marginTop: 2 }}>
          {a.time}
        </div>
      </div>

      {/* Big, readable iPhone-style notification card (matching 14-suki-notification-iphone.jpg shape) */}
      {!hideAlert && (
      <div style={{ padding: '0 14px', marginTop: 36 }}>
        <div
          style={{
            backgroundColor: a.darkClock ? 'rgba(255,255,255,0.96)' : 'rgba(255,255,255,0.96)',
            borderRadius: 20,
            padding: '15px 15px',
            boxShadow: '0 16px 36px rgba(0, 12, 36, 0.32)',
            display: 'flex',
            alignItems: 'flex-start',
            gap: 12,
            border: '1px solid rgba(255,255,255,0.8)',
          }}
        >
          <img
            src={ASSET(a.icon)}
            alt="App"
            style={{
              width: 44,
              height: 44,
              borderRadius: 11,
              objectFit: 'cover',
              flexShrink: 0,
              boxShadow: '0 2px 8px rgba(0,0,0,0.12)',
              border: '1px solid rgba(0,0,0,0.06)',
            }}
          />
          <div style={{ flex: 1, minWidth: 0 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 6 }}>
              <div
                style={{
                  fontWeight: 800,
                  fontSize: 13.5,
                  lineHeight: 1.24,
                  color: '#0F172A',
                }}
              >
                {a.title}
              </div>
              <span style={{ fontSize: 11.5, color: '#64748B', fontWeight: 500, flexShrink: 0 }}>now</span>
            </div>
            <div
              style={{
                fontWeight: 500,
                fontSize: 12.5,
                lineHeight: 1.32,
                color: '#334155',
                marginTop: 4,
              }}
            >
              {a.body}
            </div>
          </div>
        </div>
      </div>
      )}

      {/* Home bar */}
      <div style={{ marginTop: 'auto', paddingBottom: 14, display: 'flex', justifyContent: 'center' }}>
        <div
          style={{
            width: 110,
            height: 4.5,
            borderRadius: 99,
            backgroundColor: a.darkClock ? 'rgba(15,23,42,0.45)' : 'rgba(255,255,255,0.75)',
          }}
        />
      </div>
    </div>
  );
};

