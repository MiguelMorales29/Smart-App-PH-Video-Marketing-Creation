// Shot 20 (69.60 - 75.14s, f2088-2254, dur=166): "For only ₱399 a month, may POS ka na, plus sarili mong website at app."
// Monumental ₱399 rises like a building; Tablet3D (POS/sales) swings in left on "POS"; Phone3D (website/app) swings in right on "website at app".
import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { at, ease, live, mix } from '../../../kit/motion';
import { HeldPhone, Prop, ScreenClip } from '../components/KitV3';
import { SurfaceGround, Tablet3D, V3_FONT_EXP, WarmWall } from '../components/StageV3';

export const Shot20: React.FC = () => {
  const f = useCurrentFrame();
  // "₱399" = 70.31s (local 21), "POS" = 72.08s (local 74), "website at app" = 74.10s (local 135 -> start entering at 106)
  const priceP = at(f, 4, 22, ease.back);
  const tabP = at(f, 62, 18, ease.back);
  const phoneP = at(f, 102, 18, ease.back);
  const camP = at(f, 0, 166, ease.out);
  const idle = live(f, { drift: 4, push: 0, roll: 0.2, seed: 201 });

  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: '#102044' }}>
      <AbsoluteFill style={{ transform: `scale(${mix(camP, 1.08, 1.0)}) translate3d(${idle.x}px, ${mix(camP, 26, -12) + idle.y}px, 0)` }}>
        <WarmWall tone="navy" />
        <SurfaceGround kind="navy-plinth" top={1450} zIndex={18} />

        {/* Monumental ₱399 rising like a building */}
        <div
          style={{
            position: 'absolute',
            left: 0,
            right: 0,
            top: mix(priceP, 580, 232),
            display: 'flex',
            flexDirection: 'column',
            alignItems: 'center',
            zIndex: 28,
            transform: `scale(${mix(priceP, 0.72, 1.0)})`,
          }}
        >
          <div
            style={{
              fontFamily: V3_FONT_EXP,
              fontWeight: 900,
              fontSize: 196,
              lineHeight: 0.92,
              letterSpacing: '-0.04em',
              color: '#FFD60A',
              textShadow: '0 18px 42px rgba(0,0,0,0.52)',
            }}
          >
            ₱399
          </div>
          <div
            style={{
              marginTop: 10,
              background: '#FFFFFF',
              color: '#0B1324',
              fontFamily: V3_FONT_EXP,
              fontWeight: 900,
              fontSize: 34,
              padding: '8px 28px',
              borderRadius: 999,
              boxShadow: '0 12px 28px rgba(0,0,0,0.38)',
            }}
          >
            A MONTH
          </div>
        </div>

        {/* Left: Owner Tablet3D (POS & Sales Dashboard) swings in on "POS" */}
        {f >= 58 && (
          <>
            <Tablet3D
              width={530}
              tiltX={5}
              tiltY={mix(tabP, 28, 12)}
              tiltZ={-3}
              style={{
                left: mix(tabP, -600, 32),
                top: 635,
                zIndex: 32,
              }}
            >
              <ScreenClip clip="recordings/REAL-owner-home-and-sales-tablet.mp4" from={62} skip={40} speed={1.5} />
            </Tablet3D>
            <Prop
              name="label-owner"
              width={255}
              style={{ left: mix(tabP, -360, 125), top: 560, zIndex: 48, transform: 'rotate(-2deg)' }}
            />
          </>
        )}

        {/* Right: Customer website & app phone swings in */}
        {f >= 98 && (
          <>
            <HeldPhone
              width={440}
              hold={null}
              tiltX={5}
              tiltY={mix(phoneP, -28, -12)}
              tiltZ={3}
              style={{
                left: mix(phoneP, 1140, 585),
                top: 590,
                zIndex: 38,
              }}
            >
              <ScreenClip clip="screens/customer-full-shop-scroll.mp4" from={102} speed={1.15} loop />
            </HeldPhone>
            <Prop
              name="label-customer"
              width={255}
              style={{ left: mix(phoneP, 1160, 685), top: 518, zIndex: 52, transform: 'rotate(2deg)' }}
            />
          </>
        )}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

