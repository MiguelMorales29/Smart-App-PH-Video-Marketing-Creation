// Shot 08 (23.04 - 26.16s, f691-785, dur=94): "Pwede rin nilang i-install ang water station mo as an app."
// Dive into tilted 3D phone: REAL-customer-get-the-app first, then customer-install-as-app from skip={48} + TapArm presses icon.
import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { at, ease, live, mix } from '../../../kit/motion';
import { HeldPhone, Prop, ScreenClip, TapArm } from '../components/KitV3';
import { SurfaceGround, TapRing, WarmWall, YellowStrip } from '../components/StageV3';

export const Shot08: React.FC = () => {
  const f = useCurrentFrame();
  // "water station mo as an app" = 24.50s -> local 44
  const installBeat = f >= 40;
  const tapStart = 66; // ~25.24s
  const press = f >= tapStart && f <= tapStart + 10 ? Math.sin(((f - tapStart) / 10) * Math.PI) : 0;
  const armIn = at(f, 52, 14, ease.out);
  const camP = at(f, 0, 94, ease.out);
  const idle = live(f, { drift: 4, push: 0, roll: 0.25, seed: 88 });

  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: '#16409B' }}>
      <AbsoluteFill style={{ transform: `scale(${mix(camP, 1.0, 1.08)}) translate3d(${idle.x}px, ${mix(camP, 12, -14) + idle.y}px, 0)` }}>
        <WarmWall tone="blue" />

        <SurfaceGround kind="navy-plinth" top={1450} zIndex={26} />

        {/* Big standing tilted 3D phone — pushed slightly down so top strip & pill breathe */}
        <HeldPhone
          width={580}
          hold={null}
          tiltX={mix(camP, 8, 3)}
          tiltY={mix(camP, -14, 7)}
          tiltZ={mix(camP, -3, 1)}
          style={{ left: 245, top: 325, zIndex: 32 }}
        >
          {!installBeat ? (
            <ScreenClip clip="recordings/REAL-customer-get-the-app.mp4" from={0} speed={1.5} />
          ) : (
            <ScreenClip clip="screens/customer-install-as-app.mp4" from={40} skip={48} speed={1.15} />
          )}
        </HeldPhone>

        {/* TapArm enters from lower-right and taps the AquaLinis icon */}
        {f >= 50 && (
          <>
            <TapRing x={695} y={735} start={tapStart + 2} color="#FFD60A" size={146} />
            <TapArm
              who="girl"
              from="right"
              x={mix(armIn, 880, 695)}
              y={mix(armIn, 1020, 735)}
              scale={0.74}
              press={press}
              style={{ zIndex: 62 }}
            />
          </>
        )}

        <Prop
          name="label-customer"
          width={275}
          style={{ left: 725, top: 230, zIndex: 54, transform: 'rotate(2.2deg)' }}
        />
      </AbsoluteFill>

      <YellowStrip
        text="SARILI MONG APP"
        fontSize={34}
        rotate={-2.0}
        delay={2}
        style={{ left: 56, top: 222 }}
      />
    </AbsoluteFill>
  );
};

