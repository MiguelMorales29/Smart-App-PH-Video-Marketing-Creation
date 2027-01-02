// Shot 07 (19.24 - 23.04s, f577-691, dur=114): "Hindi na need tumawag ng customers mo every time na mag-oorder."
// Old red phone rings then gets knocked spinning off left by the incoming tilted 3D phone. Customer points left at the phone.
import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { at, ease, live, mix } from '../../../kit/motion';
import { HeldPhone, Person, Prop, ScreenClip } from '../components/KitV3';
import { SurfaceGround, WarmWall, YellowStrip } from '../components/StageV3';

export const Shot07: React.FC = () => {
  const f = useCurrentFrame();
  // Impact on "tumawag" = 20.10s -> local 26
  const hitP = at(f, 22, 16, ease.back);
  const knockP = at(f, 25, 22, ease.in);
  const camX = mix(at(f, 22, 22, ease.out), 42, -16);
  const idle = live(f, { drift: 4, push: 0, roll: 0.25, seed: 77 });
  const ringVib = f < 25 ? Math.sin(f * 2.5) * 6 : 0;

  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: '#A24124' }}>
      <AbsoluteFill style={{ transform: `translate3d(${camX + idle.x}px, ${idle.y}px, 0) scale(${mix(at(f, 0, 114, ease.out), 1.04, 1.0)})` }}>
        <WarmWall tone="terracotta" />

        {/* Customer pointing LEFT toward the phone — 670px wide, waist hidden behind counter at y=1450 */}
        <Person
          name="girl-thumb-to-left"
          width={670}
          style={{
            left: mix(hitP, 590, 465),
            top: 668,
            zIndex: 20,
          }}
        />

        {/* Grounded counter covering waist */}
        <SurfaceGround kind="wood-counter" top={1450} zIndex={38} />

        {/* Old red telephone knocked spinning off frame left */}
        <div
          style={{
            position: 'absolute',
            left: mix(knockP, 120, -680),
            top: mix(knockP, 700, 390),
            width: 390,
            zIndex: 32,
            transform: `rotate(${ringVib - knockP * 145}deg) scale(${mix(knockP, 1.0, 0.72)})`,
            opacity: 1 - knockP * 0.85,
          }}
        >
          <Prop name="old-red-telephone" width={390} style={{ left: 0, top: 0 }} />
        </div>

        {/* Incoming tilted 3D phone running pick-item-add-to-basket */}
        <HeldPhone
          width={575}
          hold={null}
          tiltX={5}
          tiltY={mix(hitP, -30, 12)}
          tiltZ={mix(hitP, 10, -2)}
          style={{
            left: mix(hitP, 1160, 48),
            top: 280,
            zIndex: 34,
          }}
        >
          <ScreenClip clip="screens/customer-pick-item-add-to-basket.mp4" from={22} speed={0.85} loop />
        </HeldPhone>

        <Prop
          name="label-customer"
          width={290}
          style={{
            left: 690,
            top: 356,
            zIndex: 55,
            transform: 'rotate(2.5deg)',
          }}
        />
      </AbsoluteFill>

      <YellowStrip
        text="NO MORE CALLS"
        fontSize={36}
        rotate={2.1}
        delay={2}
        style={{ right: 64, top: 236 }}
      />
    </AbsoluteFill>
  );
};

