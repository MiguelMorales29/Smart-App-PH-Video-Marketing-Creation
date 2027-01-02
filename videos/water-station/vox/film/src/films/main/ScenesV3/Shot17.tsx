// Shot 17 (58.44 - 61.96s, f1753-1859, dur=106): "Para bumalik ang customers mo, may digital stamp card ka rin."
// Customer waves behind counter; on "digital stamp card" (60.14s -> local 51), her HeldPhone rises in front showing stamp-card-fills.
import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { at, ease, live, mix } from '../../../kit/motion';
import { HeldPhone, Person, Prop, ScreenClip } from '../components/KitV3';
import { SurfaceGround, WarmWall, YellowStrip } from '../components/StageV3';

export const Shot17: React.FC = () => {
  const f = useCurrentFrame();
  // "digital stamp card" = 60.14s -> local 51
  const phoneP = at(f, 38, 16, ease.back);
  const girlIn = at(f, 0, 14, ease.out);
  const camP = at(f, 0, 106, ease.out);
  const idle = live(f, { drift: 4, push: 0, roll: 0.2, seed: 171 });

  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: '#A24124' }}>
      <AbsoluteFill style={{ transform: `scale(${mix(camP, 1.0, 1.05)}) translate3d(${idle.x}px, ${mix(camP, 18, -14) + idle.y}px, 0)` }}>
        <WarmWall tone="terracotta" />

        {/* Customer waving cheerfully — 670px wide, waist hidden behind counter */}
        <Person
          name="girl-waving"
          width={670}
          style={{
            left: mix(phoneP, mix(girlIn, -180, 205), -20),
            top: 660,
            zIndex: 20,
          }}
        />

        <SurfaceGround kind="wood-counter" top={1450} zIndex={42} />

        {/* Girl's HeldPhone rises in front showing digital stamp card filling */}
        {f >= 32 && (
          <HeldPhone
            width={565}
            tiltX={5}
            tiltY={mix(phoneP, -22, -10)}
            tiltZ={mix(phoneP, 8, -2)}
            hold={{ who: 'girl', thumb: 'left' }}
            style={{
              left: mix(phoneP, 420, 415),
              top: mix(phoneP, 1300, 295),
              zIndex: 34,
            }}
          >
            <ScreenClip clip="screens/customer-stamp-card-fills.mp4" from={38} speed={1.15} />
          </HeldPhone>
        )}

        <Prop name="label-customer" width={275} style={{ left: 695, top: 230, zIndex: 55, transform: 'rotate(2deg)' }} />
      </AbsoluteFill>

      <YellowStrip
        text="DIGITAL STAMP CARD"
        fontSize={32}
        rotate={-2.0}
        delay={2}
        style={{ left: 56, top: 228 }}
      />
    </AbsoluteFill>
  );
};

