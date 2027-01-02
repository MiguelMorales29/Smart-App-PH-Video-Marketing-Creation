// Shot 09 (26.16 - 30.00s, f785-900, dur=115): "Naka-save na ang address nila, kaya isang tap lang ang next order."
// Standing tilted 3D phone running saved-address-one-tap-order; address tag lifts off glass on "address" (f26), TapArm presses on "isang tap" (f68).
import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { MapPin, CheckCircle2 } from 'lucide-react';
import { at, ease, live, mix } from '../../../kit/motion';
import { HeldPhone, Prop, ScreenClip, TapArm } from '../components/KitV3';
import { SurfaceGround, TapRing, V3_FONT_EXP, WarmWall, YellowStrip } from '../components/StageV3';

export const Shot09: React.FC = () => {
  const f = useCurrentFrame();
  // "address" = 27.04s (local 26), "isang tap" = 28.10-28.42s (local 58-68)
  const tagP = at(f, 24, 14, ease.back);
  const armIn = at(f, 52, 14, ease.out);
  const tapAt = 68;
  const press = f >= tapAt && f <= tapAt + 10 ? Math.sin(((f - tapAt) / 10) * Math.PI) : 0;
  const checkP = at(f, tapAt + 4, 11, ease.back);
  const camP = at(f, 0, 115, ease.inOut);
  const idle = live(f, { drift: 4, push: 0, roll: 0.2, seed: 99 });

  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: '#1A2F5E' }}>
      <AbsoluteFill style={{ transform: `scale(${mix(camP, 1.02, 1.06)}) translate3d(${idle.x}px, ${mix(camP, 18, -12) + idle.y}px, 0)` }}>
        <WarmWall tone="slate" />
        <SurfaceGround kind="kitchen-table" top={1450} zIndex={26} />

        {/* Standing tilted 3D phone */}
        <HeldPhone
          width={580}
          hold={null}
          tiltX={mix(camP, 9, 2)}
          tiltY={mix(camP, 10, -8)}
          tiltZ={-2}
          style={{ left: 252, top: 325, zIndex: 32 }}
        >
          <ScreenClip clip="screens/customer-saved-address-one-tap-order.mp4" from={0} speed={1.25} />
        </HeldPhone>

        {/* Elevated saved-address paper tag lifted off the glass */}
        {f >= 22 && (
          <div
            style={{
              position: 'absolute',
              left: 42,
              top: mix(tagP, 700, 620),
              zIndex: 52,
              background: '#FFFDF6',
              borderRadius: 22,
              padding: '14px 22px',
              border: '5px solid #0C72C4',
              boxShadow: '0 20px 40px rgba(0,0,0,0.4)',
              display: 'flex',
              alignItems: 'center',
              gap: 12,
              transform: `scale(${mix(tagP, 0.72, 1)}) rotate(-3deg)`,
            }}
          >
            <MapPin size={34} color="#0C72C4" strokeWidth={2.6} />
            <div>
              <div style={{ fontFamily: V3_FONT_EXP, fontWeight: 900, fontSize: 22, color: '#0B1324' }}>
                SAVED ADDRESS
              </div>
              <div style={{ fontFamily: 'Inter Variable, sans-serif', fontWeight: 700, fontSize: 18, color: '#334155', marginTop: 2 }}>
                Ready for 1-tap order
              </div>
            </div>
          </div>
        )}

        {/* TapArm from lower-left presses "isang tap" */}
        {f >= 50 && (
          <>
            <TapRing x={545} y={1025} start={tapAt + 1} color="#FFD60A" size={142} />
            <TapArm
              who="girl"
              from="left"
              x={mix(armIn, 310, 545)}
              y={mix(armIn, 1260, 1025)}
              scale={0.76}
              press={press}
              style={{ zIndex: 60 }}
            />
          </>
        )}

        {/* Check badge confirming 1-tap order */}
        {f >= tapAt + 3 && (
          <div
            style={{
              position: 'absolute',
              left: 695,
              top: 840,
              zIndex: 64,
              background: '#16A34A',
              color: '#FFFFFF',
              border: '5px solid #FFFFFF',
              borderRadius: 999,
              padding: '12px 24px',
              display: 'flex',
              alignItems: 'center',
              gap: 10,
              fontFamily: V3_FONT_EXP,
              fontWeight: 900,
              fontSize: 28,
              boxShadow: '0 16px 32px rgba(0,0,0,0.4)',
              transform: `scale(${mix(checkP, 0.3, 1)}) rotate(4deg)`,
            }}
          >
            <CheckCircle2 size={32} color="#FFFFFF" strokeWidth={2.8} />
            1-TAP!
          </div>
        )}

        <Prop name="label-customer" width={280} style={{ left: 720, top: 270, zIndex: 54, transform: 'rotate(2deg)' }} />
      </AbsoluteFill>

      <YellowStrip
        text="1-TAP ORDER"
        fontSize={38}
        rotate={-1.4}
        delay={2}
        style={{ left: 265, top: 230 }}
      />
    </AbsoluteFill>
  );
};

