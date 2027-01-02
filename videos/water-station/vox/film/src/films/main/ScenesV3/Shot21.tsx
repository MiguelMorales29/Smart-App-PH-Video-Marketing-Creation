// Shot 21 (75.14 - 77.92s, f2254-2338, dur=84): "Gusto mo ng ganitong system para sa water station mo?"
// Ate Joy proudly behind the water station counter; her HeldPhone swings forward big toward us showing the live full shop.
import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { at, ease, live, mix } from '../../../kit/motion';
import { HeldPhone, Person, Prop, ScreenClip } from '../components/KitV3';
import { StallFront, SurfaceGround, WarmWall, YellowStrip } from '../components/StageV3';

export const Shot21: React.FC = () => {
  const f = useCurrentFrame();
  const phoneP = at(f, 4, 18, ease.back);
  const camP = at(f, 0, 84, ease.out);
  const idle = live(f, { drift: 4, push: 0, roll: 0.2, seed: 211 });

  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: '#16409B' }}>
      <AbsoluteFill style={{ transform: `scale(${mix(camP, 1.0, 1.07)}) translate3d(${idle.x}px, ${mix(camP, 16, -12) + idle.y}px, 0)` }}>
        <WarmWall tone="blue" />

        {/* Warm cream stall interior back wall */}
        <Prop name="stall-water-station-back" width={1100} style={{ left: -10, top: 530, zIndex: 10 }} />

        <StallFront variant="water" width={1140} left={-30} awningTop={330} counterTop={1175} zAwning={28} zCounter={38} />
        <SurfaceGround kind="tile-counter" top={1488} zIndex={20} />

        {/* Ate Joy smiling proudly behind counter */}
        <Person
          name="ate-hands-on-hips-happy"
          width={620}
          style={{ left: -12, top: 615, zIndex: 22 }}
        />

        {/* Hero tilted 3D phone held out IN FRONT of the red counter (zIndex 44 > zCounter 38) */}
        <HeldPhone
          width={560}
          tiltX={5}
          tiltY={mix(phoneP, -22, -10)}
          tiltZ={mix(phoneP, 8, -2)}
          hold={{ who: 'ate', thumb: 'right' }}
          style={{
            left: mix(phoneP, 1140, 425),
            top: mix(phoneP, 420, 330),
            zIndex: 44,
          }}
        >
          <ScreenClip clip="screens/customer-full-shop-scroll.mp4" from={0} speed={1.15} loop />
        </HeldPhone>
      </AbsoluteFill>

      <YellowStrip
        text="PARA SA STATION MO"
        fontSize={32}
        rotate={2.0}
        delay={2}
        style={{ right: 56, top: 220 }}
      />
    </AbsoluteFill>
  );
};

