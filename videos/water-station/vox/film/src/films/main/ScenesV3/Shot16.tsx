// Shot 16 (55.26 - 58.44s, f1658-1753, dur=95): "Kaya sa isang delivery, mas marami silang mabibili sa 'yo."
// Kuya on left pointing RIGHT toward the tilted 3D customer phone scrolling Groceries.
import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { at, ease, live, mix } from '../../../kit/motion';
import { HeldPhone, Person, Prop, ScreenClip } from '../components/KitV3';
import { SurfaceGround, WarmWall, YellowStrip } from '../components/StageV3';

export const Shot16: React.FC = () => {
  const f = useCurrentFrame();
  const camP = at(f, 0, 95, ease.out);
  const idle = live(f, { drift: 4, push: 0, roll: 0.2, seed: 161 });
  const kuyaIn = at(f, 0, 14, ease.out);

  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: '#16409B' }}>
      <AbsoluteFill style={{ transform: `scale(${mix(camP, 1.0, 1.06)}) translate3d(${idle.x}px, ${mix(camP, 22, -14) + idle.y}px, 0)` }}>
        <WarmWall tone="blue" />

        {/* Kuya pointing RIGHT — 660px wide, waist hidden cleanly behind wood counter */}
        <Person
          name="kuya-thumb-to-right"
          width={660}
          style={{
            left: mix(kuyaIn, -180, -48),
            top: 668,
            zIndex: 22,
          }}
        />

        <SurfaceGround kind="wood-counter" top={1450} zIndex={38} />

        {/* Tilted 3D phone scrolling down to Groceries — shifted down so yellow strip clears bezel */}
        <HeldPhone
          width={550}
          hold={null}
          tiltX={5}
          tiltY={-12}
          tiltZ={2}
          style={{ left: 462, top: 340, zIndex: 32 }}
        >
          <ScreenClip clip="screens/customer-menu-with-groceries-scroll.mp4" from={0} speed={1.2} />
        </HeldPhone>

        <Prop name="label-customer" width={270} style={{ left: 60, top: 365, zIndex: 52, transform: 'rotate(-2.5deg)' }} />
      </AbsoluteFill>

      <YellowStrip
        text="1 DELIVERY, MORE!"
        fontSize={34}
        rotate={-1.8}
        delay={2}
        style={{ left: 56, top: 226 }}
      />
    </AbsoluteFill>
  );
};

