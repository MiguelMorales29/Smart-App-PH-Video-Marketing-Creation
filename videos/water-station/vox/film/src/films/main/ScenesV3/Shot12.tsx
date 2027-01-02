// Shot 12 (38.28 - 41.04s, f1148-1231, dur=83): "May bagong order? May notification ka agad."
// Beat A (f0-46): Dark phone on counter wakes & shakes, bell rings, enlarged alert bursts out, Ate Joy shocked.
// Beat B (f46-83): Phone switches to REAL-owner-orders-board scrolling live.
import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { at, ease, live, mix } from '../../../kit/motion';
import { ASSET } from '../components/Chrome';
import { HeldPhone, Person, Prop, ScreenClip } from '../components/KitV3';
import { RebuiltLockScreen } from '../components/RebuiltScreens';
import { SurfaceGround, WarmWall, YellowStrip } from '../components/StageV3';

export const Shot12: React.FC = () => {
  const f = useCurrentFrame();
  // "bagong order" = 38.54s (local 8), "notification" = 39.72s (local 43)
  const boardBeat = f >= 46;
  const alertP = at(f, 10, 14, ease.back);
  const bellP = at(f, 20, 16, ease.back);
  const vib = f >= 6 && f <= 30 ? Math.sin(f * 2.8) * 9 : 0;
  const camP = at(f, 0, 83, ease.out);
  const idle = live(f, { drift: 4, push: 0, roll: 0.25, seed: 121 });

  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: '#102044' }}>
      <AbsoluteFill style={{ transform: `scale(${mix(camP, 1.0, 1.08)}) translate3d(${idle.x}px, ${mix(camP, 16, -16) + idle.y}px, 0)` }}>
        <WarmWall tone="navy" />

        {/* Ate Joy shocked hands up behind counter — 670px wide, waist always tucked behind wood counter (y=1450) in BOTH beats */}
        <Person
          name="ate-shocked-hands-up"
          width={670}
          style={{ left: -55, top: 665, zIndex: 18 }}
        />

        <SurfaceGround kind="wood-counter" top={1450} zIndex={38} />

        {/* Right tilted 3D phone */}
        <HeldPhone
          width={555}
          hold={null}
          tiltX={5}
          tiltY={-11}
          tiltZ={2}
          style={{
            left: 448 + vib,
            top: 325,
            zIndex: 32,
          }}
        >
          {!boardBeat ? (
            <RebuiltLockScreen variant="owner" hideAlert />
          ) : (
            <ScreenClip clip="recordings/REAL-owner-orders-board.mp4" from={46} speed={2.6} />
          )}
        </HeldPhone>

        {/* Bell ringing cleanly above phone left shoulder */}
        {!boardBeat && f >= 16 && (
          <Prop
            name="bell"
            width={205}
            style={{
              left: 425,
              top: 350,
              zIndex: 52,
              transform: `scale(${mix(bellP, 0.3, 1.0)}) rotate(${Math.sin(f * 1.1) * 14}deg)`,
            }}
          />
        )}

        {/* Enlarged crisp notification alert sits BELOW Ate Joy's chin & above caption */}
        {!boardBeat && f >= 10 && (
          <div
            style={{
              position: 'absolute',
              left: 64,
              top: 1095,
              width: 900,
              zIndex: 62,
              background: '#FFFFFF',
              borderRadius: 28,
              padding: '24px 28px',
              boxShadow: '0 24px 52px rgba(0,0,0,0.48)',
              border: '5px solid #FFD60A',
              display: 'flex',
              alignItems: 'center',
              gap: 22,
              transform: `scale(${mix(alertP, 0.35, 1.0)}) rotate(-1.5deg)`,
            }}
          >
            <img
              src={ASSET('icons/smart-app-dashboard-icon.png')}
              alt=""
              style={{ width: 88, height: 88, borderRadius: 20, objectFit: 'cover', flexShrink: 0 }}
            />
            <div style={{ flex: 1 }}>
              <div style={{ fontFamily: 'Inter Variable, sans-serif', fontWeight: 900, fontSize: 34, color: '#0B1324', lineHeight: 1.15 }}>
                New order #022 · ₱120
              </div>
              <div style={{ fontFamily: 'Inter Variable, sans-serif', fontWeight: 600, fontSize: 27, color: '#334155', marginTop: 6 }}>
                Joy · Delivery. Open Orders to accept it.
              </div>
            </div>
          </div>
        )}

        <Prop name="label-owner" width={265} style={{ left: 730, top: 230, zIndex: 54, transform: 'rotate(2deg)' }} />
      </AbsoluteFill>

      <YellowStrip
        text="ALERT AGAD!"
        fontSize={36}
        rotate={-2.1}
        delay={2}
        style={{ left: 60, top: 228 }}
      />
    </AbsoluteFill>
  );
};

