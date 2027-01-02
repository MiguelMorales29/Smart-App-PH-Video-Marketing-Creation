// Shot 04 (8.28 - 12.94s, f248-388, dur=140): "May POS and sales dashboard ka na, kaya automatic na ang computation."
// Phone swings left, ₱390 pops off the glass; on "automatic" (11.12s -> local f85), Tablet3D slides in with sales scrolling + live count-up + excited Ate Joy.
import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { at, ease, live, mix } from '../../../kit/motion';
import { HeldPhone, Person, Prop, ScreenClip } from '../components/KitV3';
import { SurfaceGround, Tablet3D, V3_FONT_EXP, WarmWall, YellowStrip } from '../components/StageV3';

export const Shot04: React.FC = () => {
  const f = useCurrentFrame();
  // "automatic" = 11.12s -> global 334 -> local 86
  const tabP = at(f, 70, 18, ease.back);
  const swingP = at(f, 66, 18, ease.inOut);
  const pop390 = at(f, 12, 14, ease.back);
  const countP = at(f, 84, 38, ease.out);
  const countVal = Math.round(mix(countP, 390, 7700));
  const idle = live(f, { drift: 5, push: 0, roll: 0.25, seed: 44 });

  // Lateral pan left -> right as tablet enters
  const camX = mix(swingP, 0, -56);

  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: '#16409B' }}>
      <AbsoluteFill style={{ transform: `translate3d(${camX + idle.x}px, ${idle.y}px, 0) scale(${mix(at(f, 0, 140, ease.out), 1.04, 1.0)})` }}>
        <WarmWall tone="blue" />

        {/* Ate Joy excited behind wood counter — waist hidden cleanly behind counter */}
        <Person
          name="ate-both-hands-up-excited"
          width={620}
          style={{
            left: mix(swingP, 480, -18),
            top: 720,
            zIndex: 18,
            opacity: mix(at(f, 0, 10, ease.out), 0, 1),
          }}
        />

        {/* Standing tilted POS phone swings left when tablet arrives */}
        <HeldPhone
          width={490}
          hold={null}
          tiltX={4}
          tiltY={14}
          tiltZ={-3}
          style={{
            left: mix(swingP, 110, -240),
            top: 335,
            zIndex: 28,
            opacity: mix(swingP, 1, 0.35),
            transform: `scale(${mix(swingP, 1, 0.72)})`,
          }}
        >
          <ScreenClip clip="screens/owner-pos-ring-up.mp4" from={0} />
        </HeldPhone>

        {/* ₱390 pops off the POS glass */}
        {f < 82 && (
          <div
            style={{
              position: 'absolute',
              left: 340,
              top: mix(pop390, 820, 650),
              zIndex: 52,
              background: '#FFD60A',
              color: '#0B1324',
              fontFamily: V3_FONT_EXP,
              fontWeight: 900,
              fontSize: 64,
              padding: '16px 32px',
              borderRadius: 22,
              border: '6px solid #FFFFFF',
              boxShadow: '0 18px 36px rgba(0,0,0,0.38)',
              transform: `scale(${mix(pop390, 0.4, 1.0)}) rotate(-5deg)`,
              opacity: mix(at(f, 66, 12, ease.in), 1, 0),
            }}
          >
            ₱390
          </div>
        )}

        {/* REAL Owner Home & Sales Tablet slides in on "automatic" */}
        <Tablet3D
          width={620}
          tiltX={4}
          tiltY={mix(tabP, 26, -8)}
          tiltZ={mix(tabP, 6, 1.5)}
          style={{
            left: mix(tabP, 1180, 415),
            top: 430,
            zIndex: 34,
          }}
        >
          <ScreenClip clip="recordings/REAL-owner-home-and-sales-tablet.mp4" from={70} skip={40} speed={1.6} />
        </Tablet3D>

        {/* Big live automatic computation total */}
        {f >= 78 && (
          <div
            style={{
              position: 'absolute',
              left: 112,
              top: 1090,
              zIndex: 56,
              background: '#0B1324',
              color: '#FFD60A',
              border: '5px solid #FFFFFF',
              borderRadius: 24,
              padding: '14px 28px',
              fontFamily: V3_FONT_EXP,
              fontWeight: 900,
              fontSize: 52,
              fontVariantNumeric: 'tabular-nums',
              boxShadow: '0 16px 34px rgba(0,0,0,0.42)',
              transform: `scale(${mix(at(f, 78, 10, ease.back), 0.7, 1)}) rotate(-2deg)`,
            }}
          >
            ₱{countVal.toLocaleString('en-US')}
          </div>
        )}

        {/* Grounded wood counter */}
        <SurfaceGround kind="wood-counter" top={1450} zIndex={42} />

        {/* Owner pill */}
        <Prop name="label-owner" width={275} style={{ left: 660, top: 342, zIndex: 58, transform: 'rotate(2deg)' }} />
      </AbsoluteFill>

      <YellowStrip
        text="AUTO COMPUTE"
        fontSize={36}
        rotate={-1.6}
        delay={4}
        style={{ left: 260, top: 236 }}
      />
    </AbsoluteFill>
  );
};

