// Shot 19 (65.88 - 69.60s, f1976-2088, dur=112): "Pwede mo rin silang i-notify: 'Suki, paubos na ba ang tubig niyo?'"
// Smooth left->right pan from Owner writing Suki message to Customer's kitchen table beside almost-empty jug + alert card + girl pointing left.
import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { at, ease, live, mix } from '../../../kit/motion';
import { ASSET } from '../components/Chrome';
import { HeldPhone, Person, Prop, ScreenClip } from '../components/KitV3';
import { RebuiltLockScreen } from '../components/RebuiltScreens';
import { SurfaceGround, WarmWall, YellowStrip } from '../components/StageV3';

export const Shot19: React.FC = () => {
  const f = useCurrentFrame();
  // "Suki," = 67.54s -> local 50
  const panP = at(f, 38, 22, ease.inOut);
  const msgPop = at(f, 50, 13, ease.back);
  const stageX = mix(panP, 0, -1080);
  const idle = live(f, { drift: 4, push: 0, roll: 0.18, seed: 191 });

  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: '#1A2F5E' }}>
      <WarmWall tone={panP > 0.5 ? 'slate' : 'blue'} />

      {/* Wide 2160px panning world: Left half = Owner writing, Right half = Customer kitchen table */}
      <div
        style={{
          position: 'absolute',
          left: 0,
          top: 0,
          width: 2160,
          height: 1920,
          transform: `translate3d(${stageX + idle.x}px, ${idle.y}px, 0)`,
        }}
      >
        {/* Grounded kitchen table across the whole pan */}
        <SurfaceGround kind="kitchen-table" top={1445} zIndex={22} />

        {/* BEAT A (x: 0..1080): Owner phone writing Suki reminder */}
        <HeldPhone
          width={585}
          hold={null}
          tiltX={5}
          tiltY={10}
          tiltZ={-2}
          style={{ left: 245, top: 315, zIndex: 32 }}
        >
          <ScreenClip clip="screens/owner-write-suki-message.mp4" from={0} speed={1.5} />
        </HeldPhone>
        <Prop name="label-owner" width={265} style={{ left: 720, top: 235, zIndex: 52, transform: 'rotate(2deg)' }} />

        {/* BEAT B (x: 1080..2160): Customer's almost-empty jug + phone + girl pointing LEFT */}
        <div style={{ position: 'absolute', left: 1088, top: 830, width: 345, zIndex: 36, transform: 'rotate(-5deg)' }}>
          <Prop name="product-jug" width={345} style={{ left: 0, top: 0 }} />
          {/* Subtle animated low-water line near bottom to read clearly as almost empty */}
          <div
            style={{
              position: 'absolute',
              left: 60,
              top: 432 + Math.sin(f * 0.16) * 4,
              width: 225,
              height: 7,
              borderRadius: 99,
              background: 'rgba(195,242,255,0.85)',
              boxShadow: '0 0 14px rgba(100,210,255,0.8)',
            }}
          />
        </div>

        <Person
          name="girl-thumb-to-left"
          width={625}
          style={{ left: 1620, top: 685, zIndex: 24 }}
        />

        <HeldPhone
          width={470}
          hold={null}
          tiltX={5}
          tiltY={12}
          tiltZ={-2}
          style={{ left: 1295, top: 340, zIndex: 32 }}
        >
          <RebuiltLockScreen variant="customer-suki" hideAlert />
        </HeldPhone>

        <Prop name="label-customer" width={265} style={{ left: 1790, top: 235, zIndex: 52, transform: 'rotate(2deg)' }} />

        {/* Enlarged Suki alert card fills the empty middle of the phone screen cleanly ABOVE the jug */}
        {f >= 48 && (
          <div
            style={{
              position: 'absolute',
              left: 1125,
              top: 545,
              width: 650,
              zIndex: 62,
              background: '#FFFFFF',
              borderRadius: 28,
              padding: '22px 24px',
              boxShadow: '0 24px 52px rgba(0,0,0,0.48)',
              border: '5px solid #FFD60A',
              display: 'flex',
              alignItems: 'center',
              gap: 18,
              transform: `scale(${mix(msgPop, 0.35, 1)}) rotate(-1.4deg)`,
            }}
          >
            <img
              src={ASSET('icons/aqualinis-app-icon.png')}
              alt=""
              style={{ width: 78, height: 78, borderRadius: 20, objectFit: 'cover', flexShrink: 0 }}
            />
            <div style={{ flex: 1 }}>
              <div style={{ fontFamily: 'Inter Variable, sans-serif', fontWeight: 900, fontSize: 30, color: '#0B1324', lineHeight: 1.15 }}>
                Suki, paubos na ba ang tubig niyo?
              </div>
              <div style={{ fontFamily: 'Inter Variable, sans-serif', fontWeight: 600, fontSize: 22, color: '#334155', marginTop: 6 }}>
                Isang tap lang ang order. Ihahatid namin sa inyo.
              </div>
            </div>
          </div>
        )}
      </div>

      <YellowStrip
        text="SUKI REMINDER"
        fontSize={36}
        rotate={-2.0}
        delay={2}
        style={{ left: 60, top: 230 }}
      />
    </AbsoluteFill>
  );
};

